"""ĐIỀU KIỆN ĐẠT CỐ ĐỊNH của 1 lô trận thật (ban_giao/hlm36.md mục 11; sửa theo review lô 6, 20/12/2026). CHỈ ĐỌC bản ghi (và ghi bản gọn gon_hlm36 cho do/loai_goc.py).

    python nao_pro/dat_lo.py 060434 060749        (tên trận = giờ trong tên bản ghi do_dac/ban_ghi/<ngày>_<giờ>_pro.jsonl.gz)

Mã thoát: 0 đạt hết · 1 có số KHÔNG đạt · 2 không số nào sai nhưng có số THIẾU MẪU (không kết luận được, không coi là đạt).
Mỗi trận in: thắng, máy chết, DÍNH, hết đường, Phi tiêu ăn / ném, rút; và MẠNG: trễ khứ hồi p50 / p95 (s["tre_mang"]), lệch hình / vị trí báo về p95, khoảng im gói dài nhất,
số lần máy chủ sửa vị trí, % giờ não coi là "dữ liệu cũ" (ngưỡng thong_so_pro.json["cu"]) -> trận SẠCH hay không (ngưỡng ["dat"]["sach"]). Trận mạng không sạch thì đừng lấy để xếp hạng bản code.

DÍNH (CHOT mục 4, 8) = số lần mình BỊ NHỐT + số lần mất KHIÊN TỰ ĐỘNG, đếm từ bộ nhớ trong bản ghi (không dựa lời bot khai):
  - bị nhốt: cờ nhốt của mình lên;
  - khiên tự động: cờ khiên lên (hoặc số ms khiên nhảy lên lúc đang có khiên) mà KHÔNG có khiên tay nào trong túi bị trừ quanh đó; đối chiếu với số Khiên tự động bị trừ trong túi
    (túi cập nhật trễ, SO_DO.md), lấy số lớn hơn. Khiên bật rồi 0,5 s sau vẫn bị nhốt thì là MỘT vụ.
Ghép lệnh của não (pro_don, pro_vong_tha) với ID bóng: bóng hiện đúng ô trong 0,25 s sau lệnh; trận mạng trễ (trễ p95 >= 0,1 s) thì nới thành p95 + 0,35 s (trần 1,5 s) vì bóng hiện muộn.
Số nào ghép được ít hơn dat.mau_min mẫu thì in THIẾU MẪU thay vì tỉ lệ.
Số đo: gốc múa được nối (do/loai_goc.py: có bóng mình khác hiện trong 0,9 s cuối), quả nối CUỐI hiện lúc gốc còn <= 0,35 s (dem_sat.py), quả cuối phủ máy mới (dem_phu.py)."""
import glob, gzip, json, os, re, subprocess, sys
D = os.path.dirname(os.path.abspath(__file__)); GOC = os.path.join(D, ".."); sys.path[:0] = [D, os.path.join(GOC, "nao")]; BG = os.path.join(GOC, "do_dac", "ban_ghi"); PY = sys.executable
KHIEN_TAY = ("shield", "shieldplus", "tshield")


def file_(t):
    ds = sorted(glob.glob(os.path.join(BG, f"2026*_{t}_pro.jsonl.gz")))
    if not ds: sys.exit(f"không thấy bản ghi của trận {t} trong {BG}")
    return ds[-1]


def pt(a, p): a = sorted(a); return a[min(int(len(a) * p), len(a) - 1)] if a else 0.0


def bang(f, cu):
    """số 1 trận từ bản ghi -> dict. cu = thong_so_pro.json["cu"] (ngưỡng dữ liệu cũ của não, để đếm % giờ trận bị coi là cũ)"""
    from doc import NguonPhatLai
    from duong import o_cua, BEN
    ev = [json.loads(l) for l in gzip.open(f, "rt") if '"sk"' in l[:60]]; nem = [e for e in ev if e["sk"] == "pro_mon" and e.get("kieu") == "nem"]
    rut = sum(e["sk"] == "pro_vong" and e.get("vi") == "rut" for e in ev); huy = sum(e["sk"] == "pro_rut_chac" and bool(e.get("huy")) for e in ev)
    ng = NguonPhatLai(f, 0); nhot_may = []; cu_may = {}; gio = 0.0; chet = set(); may = set()
    nhot = []; kh = []; tru_tay = []; auto = [None, 0]; me_cu = None; tay_cu = None                                # nhot / kh = [(giờ trận, t máy)] ; tru_tay = t máy lúc 1 khiên tay bị trừ
    tre = []; lech = []; goi = None; t_goi = None; so_goi = 0; im = 0.0; sua = [None, 0]; cu_den = -9.0; n_cu = n = 0
    while True:
        m = ng.lay()
        if m is None:
            if ng.het: break
            continue
        s = ng.s
        if s.get("man") != 4 or not s.get("nguoi"): continue
        me = next((x for x in s["nguoi"] if x["minh"]), None)
        for x in s["nguoi"]:
            if x["minh"]: continue
            may.add(x["id"])
            if x["guc"] or not x["song"]: chet.add(x["id"])
            if x["nhot"] and not cu_may.get(x["id"]): nhot_may.append((s["gio"], o_cua(x["x2"], x["y2"])))
            cu_may[x["id"]] = x["nhot"]
        if me is None or s.get("xong") or not 0.05 <= s["gio"] < 179.9: me_cu = None if me is None else me_cu; continue
        gio = s["gio"]; t = s["t"]; tui = s.get("tui") or {}
        a = tui.get("autoshield"); tay = sum(tui.get(k) or 0 for k in KHIEN_TAY) if tui else None
        if a is not None:
            if auto[0] is not None and a < auto[0]: auto[1] += auto[0] - a
            auto[0] = a
        if tay is not None:
            if tay_cu is not None and tay < tay_cu: tru_tay.append(t)
            tay_cu = tay
        if me_cu is not None and not me["guc"]:
            if me["nhot"] and not me_cu["nhot"]: nhot.append((gio, t))
            if me["khien"] and (not me_cu["khien"] or (me["khien_ms"] or 0) > (me_cu["khien_ms"] or 0) + 500): kh.append((gio, t))
        me_cu = me
        # ---- mạng
        if s.get("goi") != goi:
            if t_goi is not None and so_goi >= 2: im = max(im, t - t_goi)
            goi = s.get("goi"); t_goi = t; so_goi += 1
        tuoi = t - t_goi if so_goi >= 3 else 0.0; rtt = s.get("tre_mang") or 0.0; lc = 0.0 if me["nhot"] or me["guc"] else abs(me["x"] - me["x2"]) + abs(me["y"] - me["y2"])
        if s.get("tre_mang") is not None: tre.append(rtt)
        lech.append(lc); z = (s.get("sua_vt") or [0, 0])[1]
        if sua[0] is not None and z > sua[0]: sua[1] += z - sua[0]
        sua[0] = z; n += 1
        if rtt >= cu["tre_mang"] or tuoi >= cu["tuoi_goi"] or lc >= cu["lech_px"]: cu_den = t + cu["giu"]
        n_cu += t < cu_den
    kh_auto = [(g, t) for g, t in kh if not any(-1.0 <= z - t <= 1.5 for z in tru_tay)]                           # khiên lên mà không khiên tay nào bị trừ = khiên TỰ ĐỘNG
    kh_auto = [(g, t) for g, t in kh_auto if not any(0 <= z - t <= 0.5 for _, z in nhot)]                          # khử trùng: khiên bật rồi vẫn bị nhốt ngay = một vụ (tính ở phần nhốt)
    n_auto = max(len(kh_auto), auto[1]); an = 0
    for e in nem:
        v = set(e.get("vung") or ()); v |= {j for i in v for _, j in BEN[i]}
        an += any(0 <= g - e["gio"] <= 1.2 and o in v for g, o in nhot_may)
    return {"thang": len(may) > 0 and len(chet) >= len(may), "gio": round(gio, 1), "may_chet": len(chet), "nhot": [round(g, 2) for g, _ in nhot], "khien_auto": [round(g, 2) for g, _ in kh_auto], "tui_auto": auto[1], "dinh": len(nhot) + n_auto,
            "het_duong": sum(e["sk"] == "pro_het_duong" for e in ev), "tieu": (an, len(nem)), "rut": rut, "rut_huy": huy, "tre": (pt(tre, .5), pt(tre, .95)), "lech": pt(lech, .95), "im": im, "sua": sua[1], "cu_pt": 100.0 * n_cu / max(n, 1),
            "bot_khai": sum(e["sk"] == "dinh" for e in ev), "ban": next((e.get("ban") for e in ev if e["sk"] == "vao_tran" and e.get("ban")), None)}


def goc_noi(ten, cua):
    """(gốc múa được nối, gốc múa) của 1 trận theo do/loai_goc.py (cần bản gọn: tạo nếu chưa có / cũ hơn bản ghi)"""
    f = file_(ten); gon = os.path.join(BG, "gon_hlm36"); os.makedirs(gon, exist_ok=True); p = os.path.join(gon, ten + ".pkl")
    if not os.path.exists(p) or os.path.getmtime(p) < os.path.getmtime(f): subprocess.run([PY, "gon.py", gon, f], cwd=os.path.join(D, "do"), capture_output=True)
    lg = subprocess.run([PY, "loai_goc.py", ten], cwd=os.path.join(D, "do"), capture_output=True, text=True, env={**os.environ, "CUA_GHEP": str(cua)}).stdout
    m = re.search(r"ĐƯỢC NỐI.*?\s(\d+)\s+(\d+)%", lg); tong = re.search(r"goc mua (\d+)", lg); return (int(m.group(1)) if m else 0, int(tong.group(1)) if tong else 0)


def main(ten):
    import dem_sat, dem_phu
    tsp = json.load(open(os.path.join(D, "thong_so_pro.json"), encoding="utf-8")); c = tsp["dat"]; sach_c = c["sach"]; fs = [file_(t) for t in ten]; B = []; C = []; noi = n_goc = ph = n_ph = 0; lenh = 0
    for t, f in zip(ten, fs):
        z = bang(f, tsp["cu"]); B.append(z); sach = z["tre"][1] < sach_c["tre_p95"] and z["lech"] < sach_c["lech_p95"] and z["cu_pt"] < sach_c["cu_pt"]; z["sach"] = sach
        cua = 0.25 if z["tre"][1] < 0.1 else min(z["tre"][1] + 0.35, 1.5)
        print(f"{t}: {'THẮNG' if z['thang'] else 'không thắng'} (giây {z['gio']}), máy chết {z['may_chet']}, DÍNH {z['dinh']} (bị nhốt {len(z['nhot'])} lúc {z['nhot']}, mất khiên tự động {max(len(z['khien_auto']), z['tui_auto'])} lúc {z['khien_auto']}, túi trừ {z['tui_auto']}; bot tự khai {z['bot_khai']}), "
              f"hết đường {z['het_duong']}, Phi tiêu ăn / ném {z['tieu'][0]}/{z['tieu'][1]}, rút (bỏ vòng) {z['rut']}, rút huỷ vòng vì máy khoá {z['rut_huy']}")
        print(f"   MẠNG {'SẠCH' if sach else 'KHÔNG SẠCH (đừng lấy trận này xếp hạng bản code)'}: trễ khứ hồi p50 / p95 {z['tre'][0] * 1e3:.0f} / {z['tre'][1] * 1e3:.0f} ms, lệch vị trí p95 {z['lech']:.0f} px, im gói dài nhất {z['im']:.2f} s, máy chủ sửa vị trí {z['sua']} lần, não coi là dữ liệu cũ {z['cu_pt']:.1f} % giờ trận; cửa ghép lệnh với bóng {cua:.2f} s")
        a, cuoi = dem_sat.mot(f, cua); C += cuoi; p = dem_phu.mot(f, cua); ph += p[2]; n_ph += p[3]; lenh += p[4]; g = goc_noi(t, cua); noi += g[0]; n_goc += g[1]
    dinh = sum(z["dinh"] for z in B); hd = sum(z["het_duong"] for z in B); nem = sum(z["tieu"][1] for z in B); an = sum(z["tieu"][0] for z in B); C.sort(); tv = C[len(C) // 2] if C else 0.0; mm = c["mau_min"]
    kq = [("dính (bị nhốt + mất khiên tự động)", dinh == 0, None, f"{dinh}", "0"),
          ("hết đường cả lô", hd <= c["het_duong"], None, f"{hd}", f"<= {c['het_duong']}"),
          ("gốc múa được nối", n_goc and noi / n_goc >= c["goc_noi"], n_goc, f"{noi}/{n_goc}" + (f" = {100 * noi / n_goc:.1f} %" if n_goc else ""), f">= {c['goc_noi'] * 100:g} %"),
          ("quả cuối hiện lúc gốc còn <= 0,35 s", C and sum(w <= .35 for w in C) / len(C) >= c["sat"], len(C), f"{sum(w <= .35 for w in C)}/{len(C)}" + (f" = {100 * sum(w <= .35 for w in C) // len(C)} %, trung vị {tv:.2f} s" if C else "") + f" (lệnh nối {lenh})", f">= {c['sat'] * 100:g} %"),
          ("quả cuối phủ máy mới", n_ph and ph / n_ph >= c["phu_moi"], n_ph, f"{ph}/{n_ph}" + (f" = {100 * ph / n_ph:.1f} %" if n_ph else ""), f">= {c['phu_moi'] * 100:g} %"),
          ("Phi tiêu (ném ít hơn lô 5 hoặc có ăn)", nem < c["tieu_lo5"] or an > 0, None, f"ăn {an} / ném {nem}", f"ném < {c['tieu_lo5']} hoặc ăn > 0")]
    sai = thieu = False
    for ten_, ok, mau, chu, nguong in kq:
        if mau is not None and mau < mm: thieu = True; print(f"THIẾU MẪU {ten_}: {chu} (cần >= {mm} mẫu ghép được; ngưỡng {nguong})"); continue
        sai |= not ok; print(("ĐẠT " if ok else "SAI ") + f"{ten_}: {chu} (ngưỡng {nguong})")
    if not all(z["sach"] for z in B): print("LƯU Ý: có trận mạng KHÔNG SẠCH:", ", ".join(t for t, z in zip(ten, B) if not z["sach"]))
    return 1 if sai else 2 if thieu else 0


if __name__ == "__main__":
    if len(sys.argv) < 2: print(__doc__); sys.exit(2)
    sys.exit(main(sys.argv[1:]))
