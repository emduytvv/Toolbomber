"""lien_mach.py (16/12/2026): CHỈ SỐ "LIỀN MẠCH" của di chuyển (luật 22 người dùng: di chuyển liên tục, gần như không đứng yên).
Chỉ đọc lenh.jsonl + quyet_dinh.txt của 1 thư mục trận (không cần ảnh, không cần game). cham_diem.py --tom_tat gọi `do(thu)`.

Định nghĩa (đo trên khung có vị trí THẬT, chưa gục):
  dung     khung "đứng": thân dịch < DUNG_DP ô (theo trục lớn nhất) trong ~DUNG_CUA s tới khung sau (tốc thường 5–8 ô/s)
  ly_do    mỗi khung đứng gán 1 nhãn (theo lệnh não gửi ở khung đó, xem `nhan()`); HOP_LE = nhãn có lý do chính đáng
           (nhốt bóng, bảng V, bác bước chạm tia, kẹt không đường né, chờ tại chỗ theo đường né, khung bấm đặt bóng); còn lại = khựng / đứng vô lý
  nha_bam  số lần NHẢ HẾT mũi tên rồi BẤM LẠI mũi tên trong < 0,5 s (mỗi lần = ~0,2 s khởi động lại = 1 cú khựng), quy ra / phút
  xung     số xung ngắn mũi tên (bấm-nhả 1 lần, `xung_tam`) / phút
  re_lien  số lần đổi mũi tên mà không nhả hết (rẽ liền mạch) / phút
  lang     quãng đứng liền >= 1 s: (giây đầu, dài, nhãn chính)
Chạy riêng: python cong_cu/lien_mach.py <thư mục trận> ... (in bảng)."""
import sys, os, json, re
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from chung.hang_so import LEN, XUONG, TRAI, PHAI, SPACE

MUI = {LEN, XUONG, TRAI, PHAI}
DUNG_DP = 0.12     # ô: dịch ít hơn chừng này trong cửa sổ = đứng (mũi tên nhấp nhô ±0,07)
DUNG_CUA = 0.2     # s: cửa sổ đo
NHA_BAM_S = 0.5    # s: nhả hết rồi bấm lại trong chừng này = 1 cú khựng
KHOI_DONG_S = 0.4  # s: giữ phím chưa tới chừng này mà chưa dịch = đang khởi động (p98 trễ khởi động 0,46 s)
HOP_LE = {"nhot", "bang_v", "bac_tia", "ket", "dat_bong", "dau_tran", "cho_tia"}
TEN = {"nhot": "bị nhốt", "bang_v": "bảng V / Kính", "bac_tia": "bác bước chạm tia", "ket": "kẹt không đường né", "dat_bong": "khung đặt bóng",
       "dau_tran": "1 s đầu trận", "cho_dat": "chờ đứng yên để đặt", "khoi_dong": "trễ khởi động (vừa bấm)", "huc": "giữ phím không nhích (húc)",
       "phanh_tam": "phanh tâm ô / chỗ rẽ", "toi_noi": "tới ô đích, nhả (DI_MUOT)", "xung_tam": "xung_tam (nhấp)", "can_tam": "căn tâm bỏ", "tha_khac": "thả phím khác (có đường)", "cho_tia": "chờ tại chỗ theo đường né (đợi tia qua)",
       "lac": "lắc trong ô", "day": "đẩy thùng", "cho_an_toan": "đứng ô an toàn chờ nổ", "khong_viec": "không có việc", "bam_khac": "bấm phím khác"}


def _doc_lenh(thu):
    kh, ky = [], []
    f = os.path.join(thu, "lenh.jsonl")
    if not os.path.exists(f): return kh, ky
    for s in open(f, errors="replace"):
        try: d = json.loads(s)
        except ValueError: continue
        ky += [e for e in (d.get("ky") or []) if len(e) >= 4]
        if d.get("loai") == "khung": kh.append(d)
    return kh, ky


def _doc_qd(thu):
    """{t (2 số): dict khung} + giờ gục (dòng chet đầu) + [(t, loại)] sự kiện"""
    q, t_chet, sk = {}, None, []
    f = os.path.join(thu, "quyet_dinh.txt")
    if not os.path.exists(f): return q, t_chet, sk
    for s in open(f, errors="replace"):
        s = s.strip()
        if s.startswith("{"):
            try: d = json.loads(s)
            except ValueError: continue
            if "toi" in d: q[round(d["t"], 2)] = d
            elif d.get("chet") and t_chet is None: t_chet = d.get("t")
        elif s and not s.startswith("#"):
            p = s.split(None, 2)
            try: sk.append((float(p[0]), p[1] if len(p) > 1 else "?"))
            except (ValueError, IndexError): pass
    return q, t_chet, sk


def nhan(k, qd, t_bam):
    """nhãn lý do cho 1 khung đứng. k: dòng lenh.jsonl; qd: dòng quyet_dinh cùng giờ (hoặc None); t_bam: giờ (ts) lần bấm mũi tên gần nhất"""
    viec = k.get("viec"); ly = k.get("ly_do") or ""; bam = [b[0] for b in (k.get("bam") or [])]
    if qd and qd.get("bb", 0) > 0.30: return "nhot"
    if viec == "kinh_soi" or ly == "bang_v": return "bang_v"
    if (k.get("t") or 0) < 1.0: return "dau_tran"
    if SPACE in bam or viec == "dat": return "dat_bong"
    day = (qd or {}).get("day") or k.get("day")
    if viec == "lac" or (day and day.get("pha") == "lac"): return "lac"
    if viec == "day" or day: return "day"
    if viec == "ket": return "ket"
    dio = (qd or {}).get("dio") or {}
    if k.get("huong") is not None:
        return "khoi_dong" if (t_bam is not None and k["tc1"] - t_bam <= KHOI_DONG_S) else "huc"
    if any(b in MUI for b in bam) or dio.get("ld") == "xung_tam": return "xung_tam"
    if dio.get("bac"): return "bac_tia"
    if ly == "tha_phim" or (k.get("dich") is not None):
        du = (qd or {}).get("duong") or []
        if not dio.get("ld") and du and list(du[0]) == list(k.get("o") or []): return "cho_tia"   # đường có bước CHỜ tại chỗ (BFS đợi tia qua)
        return {"phanh_tam": "phanh_tam", "can_tam_bo": "can_tam", "toi_noi": "toi_noi"}.get(dio.get("ld"), "tha_khac")
    if bam: return "bam_khac"
    m = k.get("muc")
    if isinstance(m, list) and m and m[0] == "dat" and k.get("o") == m[1]: return "cho_dat"
    if k.get("te") is not None: return "cho_an_toan"
    return "khong_viec"


def do(thu):
    """chỉ số liền mạch của 1 lượt nick. None nếu thiếu lenh.jsonl"""
    kh, ky = _doc_lenh(thu)
    if not kh: return None
    q, t_chet, sk = _doc_qd(thu)
    if t_chet is None:   # lần đầu thấy "chet" trong sự kiện chữ
        tc = [t for t, l in sk if l == "chet"]; t_chet = tc[0] if tc else None
    ok = [k for k in kh if k.get("p") and not k.get("doan") and not k.get("mat_dau") and k.get("t") is not None and (t_chet is None or k["t"] < t_chet - 0.5)]
    if len(ok) < 10: return None
    # giờ bấm mũi tên (giờ ts, cùng gốc với tc1): xuống của phím hướng (h) hoặc xung (b)
    ky = sorted(ky, key=lambda e: e[0])
    bam_ts = [e[0] for e in ky if e[1] in MUI and e[2] == 1]
    import bisect
    def bam_gan(ts):
        i = bisect.bisect_right(bam_ts, ts) - 1
        return bam_ts[i] if i >= 0 else None
    T = 0.0; dung = 0.0; theo = {}; lang = []; cur = None
    for i, k in enumerate(ok):
        if i + 1 >= len(ok): break
        dt = min(ok[i + 1]["t"] - k["t"], 0.3)
        j = i + 1
        while j < len(ok) and ok[j]["t"] < k["t"] + DUNG_CUA: j += 1
        if j >= len(ok) or ok[j]["t"] - k["t"] > DUNG_CUA + 0.25: continue
        T += dt
        p, p2 = k["p"], ok[j]["p"]
        if max(abs(p2[0] - p[0]), abs(p2[1] - p[1])) < DUNG_DP:
            lb = nhan(k, q.get(round(k["t"], 2)), bam_gan(k["tc1"]))
            dung += dt; theo[lb] = theo.get(lb, 0.0) + dt
            if cur is not None and k["t"] - cur["t1"] <= 0.35: cur["t1"] = k["t"] + dt; cur["nh"][lb] = cur["nh"].get(lb, 0.0) + dt
            else:
                if cur is not None and cur["t1"] - cur["t0"] >= 1.0: lang.append(cur)
                cur = {"t0": k["t"], "t1": k["t"] + dt, "nh": {lb: dt}}
    if cur is not None and cur["t1"] - cur["t0"] >= 1.0: lang.append(cur)
    # nhả hết rồi bấm lại, xung, rẽ liền (trên dòng phím, tới lúc gục)
    t_het = ok[-1]["tc1"]
    giu = set(); t_nha = None; nha_bam = xung = re_lien = 0
    for ts, code, xuong, loai in ky:
        if ts > t_het: break
        if code not in MUI: continue
        if loai == "b":
            if xuong:
                xung += 1
                if not giu and t_nha is not None and ts - t_nha < NHA_BAM_S: nha_bam += 1
            elif not giu: t_nha = ts
            continue
        if xuong:
            if giu and code not in giu: re_lien += 1
            if not giu and t_nha is not None and ts - t_nha < NHA_BAM_S: nha_bam += 1
            giu.add(code)
        else:
            giu.discard(code)
            if not giu: t_nha = ts
    phut = max(T, 1.0) / 60.0
    vo_ly = sum(s for lb, s in theo.items() if lb not in HOP_LE)
    lg = [(round(c["t0"], 1), round(c["t1"] - c["t0"], 1), max(c["nh"], key=c["nh"].get)) for c in lang]
    return {"T": round(T, 1), "dung_s": round(dung, 1), "dung_pct": round(100 * dung / max(T, 1e-9), 1), "vo_ly_pct": round(100 * vo_ly / max(T, 1e-9), 1),
            "theo": {lb: round(s, 1) for lb, s in sorted(theo.items(), key=lambda x: -x[1])},
            "nha_bam_phut": round(nha_bam / phut, 1), "xung_phut": round(xung / phut, 1), "re_lien_phut": round(re_lien / phut, 1),
            "lang_n": len(lg), "lang_s": round(sum(x[1] for x in lg), 1), "lang": lg}


def do_phim(thu):
    """17/12 chiều (luật 48, MOVE_LIEN): KHÔNG BAO GIỜ NHẢ HẾT PHÍM HƯỚNG. Trên lenh.jsonl (từ lúc điều khiển được tới 0,5 s trước gục):
      k0_pct      % khung mà SAU khung không giữ mũi tên nào (giu rỗng); khung bảng V (viec kinh_soi) đếm riêng (k0_v)
      nha_het_ph  số lần từ "đang giữ" sang "không giữ gì" (kể cả xung mũi tên = bấm rồi nhả) / phút
      d03         quãng đứng >= 0,3 s (như do()): nha_an / nha_nguy (có khung 0 phím) và ep_an / ep_nguy (giữ phím suốt: ép tường có chủ đích), / phút
    None nếu thiếu lenh.jsonl"""
    kh, ky = _doc_lenh(thu)
    if not kh: return None
    q, t_chet, sk = _doc_qd(thu)
    if t_chet is None:
        tc = [t for t, l in sk if l == "chet"]; t_chet = tc[0] if tc else None
    ds = [k for k in kh if k.get("t") is not None and k.get("t") >= 1.0 and (t_chet is None or k["t"] < t_chet - 0.5)]
    if len(ds) < 10: return None
    T = ds[-1]["t"] - ds[0]["t"]; ph = max(T, 1.0) / 60.0
    k0 = sum(1 for k in ds if not k.get("giu") and k.get("viec") != "kinh_soi"); k0v = sum(1 for k in ds if not k.get("giu") and k.get("viec") == "kinh_soi")
    t0, t1 = ds[0]["tc1"], ds[-1]["tc1"]
    nh = 0; giu = set()
    for ts, code, xuong, loai in sorted(ky, key=lambda e: e[0]):
        if code not in MUI: continue
        if loai == "b":
            if xuong and t0 <= ts <= t1 and not giu: nh += 1
            continue
        if xuong: giu.add(code)
        else:
            co = bool(giu); giu.discard(code)
            if co and not giu and t0 <= ts <= t1: nh += 1
    ok = [k for k in ds if k.get("p") and not k.get("doan") and not k.get("mat_dau")]
    d03 = {"nha_an": 0, "nha_nguy": 0, "ep_an": 0, "ep_nguy": 0}; cur = None; qs = []
    for i, k in enumerate(ok):
        j = i + 1
        while j < len(ok) and ok[j]["t"] < k["t"] + DUNG_CUA: j += 1
        if j >= len(ok) or ok[j]["t"] - k["t"] > DUNG_CUA + 0.25: continue
        p, p2 = k["p"], ok[j]["p"]
        if max(abs(p2[0] - p[0]), abs(p2[1] - p[1])) < DUNG_DP:
            if cur is not None and k["t"] - cur[1] <= 0.35: cur[1] = k["t"]; cur[2].append(k)
            else:
                if cur is not None: qs.append(cur)
                cur = [k["t"], k["t"], [k]]
        elif cur is not None: qs.append(cur); cur = None
    if cur is not None: qs.append(cur)
    for a, b, kk in qs:
        if b - a + DUNG_CUA < 0.3: continue
        ten = ("nha" if any(not k.get("giu") for k in kk) else "ep") + ("_nguy" if any(k.get("te") is not None for k in kk) else "_an")
        d03[ten] += 1
    return {"T": round(T, 1), "k0_pct": round(100 * k0 / len(ds), 2), "k0_v_pct": round(100 * k0v / len(ds), 2), "nha_het_ph": round(nh / ph, 1),
            **{"d03_" + x: round(n / ph, 2) for x, n in d03.items()}}


def dong_phim(ds, ten="cả lô"):
    """1 dòng Markdown "Giữ phím" (luật 48) cho tom_tat; ds = [do_phim(thu)]"""
    ds = [d for d in ds if d]
    if not ds: return f"- **Giữ phím** ({ten}): NA (thiếu lenh.jsonl)"
    T = sum(d["T"] for d in ds)
    w = lambda k: round(sum(d[k] * d["T"] for d in ds) / max(T, 1e-9), 2)
    return (f"- **Giữ phím** (luật 48, {ten}, {len(ds)} lượt, {T:.0f} s): khung KHÔNG giữ mũi tên nào {w('k0_pct')}% (+ bảng V {w('k0_v_pct')}%), "
            f"nhả hết {w('nha_het_ph')}/phút; dừng >= 0,3 s có nhả: an toàn {w('d03_nha_an')}/phút, nguy {w('d03_nha_nguy')}/phút; ép tường (giữ phím) an toàn {w('d03_ep_an')}/phút, nguy {w('d03_ep_nguy')}/phút")


def gop(ds):
    """gộp nhiều lượt: % theo tổng giây, / phút theo tổng phút"""
    ds = [d for d in ds if d]
    if not ds: return None
    T = sum(d["T"] for d in ds); ph = T / 60.0
    theo = {}
    for d in ds:
        for lb, s in d["theo"].items(): theo[lb] = theo.get(lb, 0.0) + s
    f = lambda k: round(sum(d[k] * d["T"] / 60.0 for d in ds) / max(ph, 1e-9), 1)
    return {"n": len(ds), "T": round(T, 1), "dung_pct": round(100 * sum(d["dung_s"] for d in ds) / max(T, 1e-9), 1),
            "vo_ly_pct": round(sum(d["vo_ly_pct"] * d["T"] for d in ds) / max(T, 1e-9), 1),
            "theo_pct": {lb: round(100 * s / max(T, 1e-9), 1) for lb, s in sorted(theo.items(), key=lambda x: -x[1])},
            "nha_bam_phut": f("nha_bam_phut"), "xung_phut": f("xung_phut"), "re_lien_phut": f("re_lien_phut"),
            "lang_phut": round(sum(d["lang_n"] for d in ds) / max(ph, 1e-9), 2), "lang_pct": round(100 * sum(d["lang_s"] for d in ds) / max(T, 1e-9), 1)}


def dong_tom_tat(g, ten="cả lô"):
    """1 dòng Markdown 'Liền mạch' cho tom_tat"""
    if not g: return f"- **Liền mạch** ({ten}): NA (thiếu lenh.jsonl)"
    top = ", ".join(f"{TEN.get(lb, lb)} {p}%" for lb, p in list(g["theo_pct"].items())[:5])
    return (f"- **Liền mạch** ({ten}, {g['n']} lượt, {g['T']:.0f} s): đứng {g['dung_pct']}% thời gian (vô lý {g['vo_ly_pct']}%), "
            f"nhả-rồi-bấm-lại < 0,5 s {g['nha_bam_phut']}/phút, xung {g['xung_phut']}/phút, rẽ liền {g['re_lien_phut']}/phút, "
            f"quãng đứng >= 1 s {g['lang_phut']}/phút ({g['lang_pct']}% thời gian). Đứng vì: {top}")


if __name__ == "__main__":
    ds = []
    for x in sys.argv[1:]:
        d = do(x.rstrip("/"))
        if d is None: print(x, "không đủ dữ liệu"); continue
        ds.append(d)
        print(f"{os.path.basename(x.rstrip('/'))}: T {d['T']} s, đứng {d['dung_pct']}% (vô lý {d['vo_ly_pct']}%), nhả-bấm {d['nha_bam_phut']}/ph, xung {d['xung_phut']}/ph, rẽ liền {d['re_lien_phut']}/ph, lặng {d['lang_n']} ({d['lang_s']} s)")
        print("   theo:", d["theo"])
        print("   lặng:", d["lang"][:12])
    print(dong_tom_tat(gop(ds)))
    print(dong_phim([do_phim(x.rstrip("/")) for x in sys.argv[1:]]))
    g = gop(ds)
    if g: print("   theo %:", g["theo_pct"])
