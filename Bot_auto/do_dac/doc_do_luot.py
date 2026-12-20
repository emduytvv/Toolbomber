"""ĐỌC KẾT QUẢ ĐO của do_dac/do_dinh_luot.py (21/12/2026). CHỈ ĐỌC các bản ghi _luot, không nối game, không nạp não.

    python do_dac/doc_do_luot.py do_dac/ban_ghi/<giờ>_luot.jsonl.gz [file khác ...] [--chi-tiet]
Gom sự kiện "do_luot" (kết quả), "do_luot_mo" (mở lượt, có tên phép đo), "do_luot_bo" (bỏ giữa chừng), "do_luot_cho" (chưa mở được vì sao), "do_luot_sau" (túi trừ món trễ, quả nối nổ riêng lúc nào) thành:
  1. mỗi file 1 dòng: mở / xong / bỏ (lý do) / lý do chờ nhiều nhất;
  2. mỗi PHÉP ĐO + KIỂU 1 bảng theo MỨC (số của lượt; riêng `noi` theo khoảng "hiện trước" THẬT, bước 0,05 s): số lượt, dính / không, độ lệch thật, diện tích chồng lớn nhất, thời gian (nhỏ nhất, p50, lớn nhất);
  3. mỗi bảng 1 dòng KẾT LUẬN. Lượt mà quả đích nổ lúc chưa đứng tới nơi (den_noi = false) bị loại khỏi bảng, đếm riêng.
--chi-tiet: in thêm từng lượt.
"""
import gzip, json, os, sys

MUC_TG = {"hang": ("tuoi_no", "bom nằm → nổ"), "cot": ("tuoi_no", "bom nằm → nổ"), "nemn": ("no_sau", "ném → đích nổ"), "nemd": ("no_sau", "ném → đích nổ"), "dk": ("no_sau", "Space → nổ"), "dkl": ("hien_no", "bóng hiện → nổ"),
          "noi": ("hien_truoc", "quả hai hiện → gốc nổ"), "dat": ("bom_len", "Space → bom hiện"), "datl": ("bom_len", "Space → bom hiện")}


def doc(f):
    """-> [sự kiện do_luot* của 1 file, theo thứ tự], mỗi cái thêm khoá "sk" và "file\""""
    ra = []; ten = os.path.basename(f)[:15]
    with gzip.open(f, "rt") as g:
        while True:
            try: d = g.readline()
            except (EOFError, OSError): break                                # file cắt giữa chừng: dùng phần đã có
            if not d: break
            if "do_luot" not in d: continue
            try: e = json.loads(d)
            except ValueError: continue
            if not str(e.get("sk", "")).startswith("do_luot"): continue
            e["file"] = ten; ra.append(e)
    return ra


def ghep(ds):
    """gắn tên phép đo (từ do_luot_mo ngay trước) + việc theo dõi sau lượt vào từng kết quả -> (kết quả, bỏ, mở, chờ)"""
    kq, bo, mo, cho = [], [], [], {}; phep = ""
    for e in ds:
        k = e["sk"]
        if k == "do_luot_mo": mo.append(e); phep = e.get("phep", "")
        elif k == "do_luot": e.setdefault("phep", phep); kq.append(e)
        elif k == "do_luot_bo": e.setdefault("phep", phep); bo.append(e)
        elif k == "do_luot_cho": cho[e.get("vi")] = cho.get(e.get("vi"), 0) + 1
        elif k == "do_luot_sau":
            goc = next((z for z in reversed(kq) if z["kieu"] == e.get("kieu") and z.get("so") == e.get("so") and z["file"] == e["file"] and abs(z.get("gio", 0) - e.get("gio", -99)) < 3.0), None)
            if goc is None: continue
            if e.get("viec") == "tui" and e.get("con") is not None: goc["tui_tru"] = e["truoc"] - e["con"]; goc["tui_tru_sau"] = e.get("sau")
            if e.get("viec") == "qua_noi": goc["no_rieng_sau"] = e.get("no_rieng_sau") if not e.get("con") else None
    return kq, bo, mo, cho


def pt(ds, p):
    ds = sorted(ds); return ds[min(int(len(ds) * p), len(ds) - 1)] if ds else None


def tg(ds):
    ds = [x for x in ds if x is not None]
    return "–" if not ds else f"{min(ds):.3f} / {pt(ds, .5):.3f} / {max(ds):.3f}"


def muc_cua(e):
    """mức của 1 lượt (hàng trong bảng) + số để xếp"""
    k = e["kieu"]; so = e.get("so", e.get("d")); so = [x for x in (so if isinstance(so, (list, tuple)) else [so]) if isinstance(x, (int, float))]      # bản ghi đầu 19/12: số nằm ở khoá "d", hoặc không có
    if not so and k != "noi": return ("(mặc định)" if k in ("dk", "dkl", "datl") else "(không ghi số)"), 0.0
    if k == "noi":
        h = e.get("hien_truoc")
        if h is None: return "quả hai không hiện", 9.0
        b = round(h / 0.05) * 0.05; return f"hiện trước {b:.2f} s (nhắm {so[0]:.2f})" if so else f"{b:.2f}", b
    if k in ("nemn", "nemd") and len(so) > 1: return f"lệch {so[0]:g}, giữ mặt {so[1]:.2f} s", so[0] + so[1] / 10
    if k in ("hang", "cot", "nemn", "nemd", "dai", "bang", "dinh"): return f"lệch {so[0]:g} px", so[0]
    return ":".join(f"{x:g}" for x in so), so[0] * 1000 + (so[1] if len(so) > 1 else 0)


def nguong(ds, khoa):
    """mức nhỏ nhất X sao cho mọi lượt có khoa >= X đều KHÔNG dính -> (X, số lượt >= X, dính dưới X, số lượt dưới X); None nếu lượt lệch nhiều nhất cũng dính / không có lượt"""
    ds = sorted((e[khoa], bool(e.get("dinh"))) for e in ds if e.get(khoa) is not None)
    if not ds or ds[-1][1]: return None
    i = len(ds)
    while i > 0 and not ds[i - 1][1]: i -= 1
    return ds[i][0], len(ds) - i, sum(d for _, d in ds[:i]), i


def bang(phep, kieu, ds, bo, chi_tiet):
    nhieu = [e for e in ds if e.get("nhieu")]
    hop = [e for e in ds if not e.get("nhieu") and e.get("den_noi") is not False and not e.get("khong_tha") and not e.get("sai_o")]
    loai = len(ds) - len(hop) - len(nhieu)
    tk, ten_tg = MUC_TG.get(kieu, ("no_sau", "bấm → nổ"))
    print(f"\n== {phep or '(không tên)'} · kiểu {kieu}: {len(ds)} lượt xong" + (f" · loại {len(nhieu)} lượt NHIỄU" if nhieu else "") + (f" ({loai} lượt loại: nổ lúc chưa tới nơi / không thả / sai ô)" if loai else "") + f", {len(bo)} lượt bỏ giữa chừng"
          + (" [" + ", ".join(f"{v} × {n}" for v, n in sorted(dem(b.get("vi") for b in bo).items(), key=lambda z: -z[1])) + "]" if bo else ""))
    if chi_tiet:
        for e in nhieu + [b for b in bo if b.get("nhieu")]:
            print(f"   NHIỄU {e.get('file', '')} giây {e.get('gio', '–')} {e.get('canh_bao', '')}")
    nhom = {}
    for e in hop: nhom.setdefault(muc_cua(e), []).append(e)
    print(f"   {'mức':34s} {'lượt':>4s} {'dính':>5s}  {'lệch thật (px)':15s} {'chồng lớn nhất':>14s}  {ten_tg} (nhỏ nhất / p50 / lớn nhất, giây)   thêm")
    for (ten, _), es in sorted(nhom.items(), key=lambda z: z[0][1]):
        lech = [e.get("lech", e.get("lech_bam")) for e in es if e.get("lech", e.get("lech_bam")) is not None]; ch = [e["chong"] for e in es if e.get("chong") is not None]; them = []
        if any(e.get("bom_la_bo_qua") for e in es):
            them.append(f"bom lạ bỏ qua {sum(e.get('bom_la_bo_qua', 0) for e in es)}")
        gan = sum(bool(e.get("bom_la_gan")) for e in es)
        if gan: them.append(f"{gan} lượt có bom lạ gần (không chạm theo ước tầm)")
        if kieu in ("nemn", "nemd"):
            them.append(f"đích nổ vì tiêu {sum(bool(e.get('trung')) for e in es)} / {len(es)}, thấy tiêu bay {sum(bool(e.get('tieu')) for e in es)}, túi trừ {[e.get('tui_tru') for e in es]}")
            gt = [e["giu_that"] for e in es if e.get("giu_that") is not None]
            if gt: them.append(f"giữ mặt thật {min(gt):.3f}–{max(gt):.3f} s")
        if kieu == "dk": them.append(f"Space đầu không kích {sum((e.get('lan_space') or 1) > 1 for e in es)} / {len(es)}; bóng hiện sau {tg([e.get('hien') for e in es])}")
        if kieu in ("dkl", "dat", "datl"): them.append("ô bom rơi (lệch so với ô đứng): " + ", ".join(f"{o} × {n}" for o, n in dem(tuple(e["lech_o"]) if e.get("lech_o") is not None else None for e in es).items()))
        if kieu == "dkl": them.append(f"hiện → Space {tg([e.get('cho_kich') for e in es])}")
        if kieu == "noi": them.append(f"nổ CÙNG gốc {sum(bool(e.get('cung')) for e in es)} / {len(es)}; nổ riêng sau {[e.get('no_rieng_sau') for e in es if not e.get('cung')]}")
        if kieu in ("luot", "goc", "gocdinh", "dinh"): them.append(f"bom đúng ô P {sum(tuple(e.get('o_bom') or ()) == tuple(e.get('P') or ()) for e in es)} / {len(es)}")
        print(f"   {ten:34s} {len(es):4d} {sum(bool(e.get('dinh')) for e in es):5d}  {(f'{min(lech):.1f} … {max(lech):.1f}' if lech else '–'):15s} {(f'{max(ch)} px²' if ch else '–'):>14s}  {tg([e.get(tk) for e in es])}   " + "; ".join(them))
        if chi_tiet:
            for e in es: print("      ", e["file"], f"giây {e.get('gio')}", {k: v for k, v in e.items() if k not in ("sk", "t", "file", "vet", "tia", "kieu", "phep", "gio", "P", "N")})
    print("   KẾT LUẬN: " + ket_luan(kieu, hop))


def dem(ds):
    ra = {}
    for x in ds: ra[x] = ra.get(x, 0) + 1
    return ra


def ket_luan(kieu, hop):
    n = len(hop); dinh = sum(bool(e.get("dinh")) for e in hop)
    if not n: return "chưa có lượt hợp lệ."
    if kieu in ("hang", "cot", "nemn", "nemd"):
        ten = {"hang": "tia NGANG chỉ ở hàng mình, lệch xuống", "cot": "tia DỌC chỉ ở cột mình, lệch ngang", "nemn": "ném NGANG, lệch xuống", "nemd": "ném DỌC, lệch ngang"}[kieu]; khoa = "lech" if kieu in ("hang", "cot") else "lech_bam"; x = nguong(hop, khoa)
        s = f"{ten}: " + (f"lượt lệch nhiều nhất vẫn dính ({dinh} / {n} dính)" if x is None else f"≥ {x[0]:g} px: 0 / {x[1]} dính" + (f"; dưới mức đó {x[2]} / {x[3]} dính" if x[3] else ""))
        if kieu in ("nemn", "nemd"):
            tr = [e for e in hop if e.get("trung")]; s += f"; đích nổ vì tiêu {len(tr)} / {n}" + (f", ném → nổ {tg([e.get('no_sau') for e in tr])} s" if tr else "")
            hut = [muc_cua(e)[0] for e in hop if not e.get("trung")]
            if hut: s += f"; HỤT ở: {', '.join(hut)}"
        return s + "."
    if kieu == "dk":
        ds = [e["no_sau_cuoi"] for e in hop if e.get("no_sau_cuoi") is not None]; xit = sum((e.get("lan_space") or 1) > 1 for e in hop)
        return f"Space → nổ (tính từ lần Space ăn): nhỏ nhất {min(ds):.3f}, p50 {pt(ds, .5):.3f}, p95 {pt(ds, .95):.3f} s ({len(ds)} lần); Space đầu KHÔNG kích {xit} / {n}; dính {dinh} / {n}." if ds else f"chưa lần nào nổ ({n} lượt)."
    if kieu == "dkl":
        dung = sum(tuple(e.get("lech_o") or (9, 9)) == (0, 0) for e in hop)
        return f"đặt lướt rồi kích ngay: bóng rơi đúng ô đang đứng {dung} / {n}, dính {dinh} / {n}, bóng hiện → nổ {tg([e.get('hien_no') for e in hop])} s, bấm → hiện {tg([e.get('hien') for e in hop])} s."
    if kieu == "noi":
        co = sorted((e["hien_truoc"], bool(e.get("cung"))) for e in hop if e.get("hien_truoc") is not None)
        if not co: return "quả hai chưa lần nào hiện trước khi gốc nổ."
        i = len(co)
        while i > 0 and co[i - 1][1]: i -= 1
        return (f"quả hai hiện trước ≥ {co[i][0]:.3f} s: nổ cùng {len(co) - i} / {len(co) - i}" if i < len(co) else "lượt hiện sớm nhất cũng KHÔNG nổ cùng") + (f"; hiện sát hơn: nổ cùng {sum(c for _, c in co[:i])} / {i}" if i else "") + f"; mình dính {dinh} / {n}."
    if kieu in ("dat", "datl"):
        dung = sum(tuple(e.get("lech_o") or (9, 9)) == (0, 0) for e in hop); duoi = [e["bam"][1] for e in hop if e.get("bam") and tuple(e.get("lech_o") or ()) == (0, 1)]; tai = [e["bam"][1] for e in hop if e.get("bam") and tuple(e.get("lech_o") or ()) == (0, 0)]
        return f"bom vào ô đang đứng {dung} / {n}" + (f"; vào ô đứng khi lệch xuống tới {max(tai):.1f} px" if tai else "") + (f"; rơi xuống ô DƯỚI từ lệch xuống {min(duoi):.1f} px" if duoi else "") + "."
    return f"dính {dinh} / {n}" + (f", bấm → nổ {tg([e.get('no_sau') for e in hop])} s" if any(e.get("no_sau") is not None for e in hop) else "") + "."


def main(av):
    chi_tiet = "--chi-tiet" in av; fs = [a for a in av if not a.startswith("--")]
    if not fs: print(__doc__); return 2
    KQ, BO = [], []
    print("FILE              mở  xong  bỏ   lý do bỏ / lý do chờ nhiều nhất")
    for f in fs:
        kq, bo, mo, cho = ghep(doc(f)); KQ += kq; BO += bo
        print(f"{os.path.basename(f)[:15]}  {len(mo):3d}  {len(kq):4d} {len(bo):3d}   bỏ: " + (", ".join(f"{v} × {n}" for v, n in dem(b.get("vi") for b in bo).items()) or "–") + " · chờ: " + (", ".join(f"{v} × {n}" for v, n in sorted(cho.items(), key=lambda z: -z[1])[:4]) or "–"))
    nhom = {}
    for e in KQ: nhom.setdefault((e.get("phep", ""), e["kieu"]), []).append(e)
    for e in BO: nhom.setdefault((e.get("phep", ""), e["kieu"]), [])
    for (phep, kieu), ds in sorted(nhom.items()): bang(phep, kieu, ds, [b for b in BO if (b.get("phep", ""), b["kieu"]) == (phep, kieu)], chi_tiet)
    sach = [e for e in KQ if not e.get("nhieu")]
    print(f"\nTỔNG: {len(KQ)} lượt xong, {len(BO)} lượt bỏ, loại {len(KQ)-len(sach)} lượt NHIỄU, dính {sum(bool(e.get('dinh')) for e in sach)} lượt, {len(fs)} file.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
