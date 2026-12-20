"""BẢNG ĐIỂM nhiều thông số: so bản CŨ và bản MỚI đánh xen kẽ cùng buổi (người dùng chốt 20/12/2026 ~14:45). CHỈ ĐỌC bản ghi.
Thước + ngưỡng + quy tắc kết luận: cham/quy_tac.json. Claude chính giữ file này và quy_tac.json; agent viết code não KHÔNG được sửa.

    python cham/bang_diem.py --lo do_dac/ban_ghi/lo_<tên>.json          lô do nao_pro/danh_lo.py ghi (biết trận nào bản nào, tải máy)
    python cham/bang_diem.py --cu 060434 060749 --moi 232433 232748     tự chọn trận (tên = giờ trong tên bản ghi, hoặc đường dẫn file)
    python cham/bang_diem.py 060434 060749                              1 nhóm: chỉ in số, không kết luận
    thêm --tung-tran: in cả cột từng trận;  --json RA.json: ghi số ra file

Nguồn mỗi số (cột "nguồn"):
  BN   = đọc từ BỘ NHỚ game trong bản ghi (cờ nhốt / khiên / gục, túi đồ, bóng, tia, vị trí): tin được nhất
  BN+  = bộ nhớ, nhưng gán nguồn (bom ai, nổ ở đâu) bằng bộ mổ nao_pro/mo_tran.py (suy luận từ bộ nhớ; mã băm in cuối bảng)
  GH   = lệnh do bot tự ghi (pro_vong_tha, pro_mon) GHÉP với bóng thật hiện trong bộ nhớ (dem_sat / dem_phu / do/loai_goc)
  TK   = bot TỰ KHAI (sự kiện não ghi). Đổi điều kiện ghi sự kiện là đổi được số: chỉ để hiểu, không dùng để kết luận
Số nào bản ghi chưa đủ dữ liệu để tính thì để trống + ghi "cần" (không bịa).
Trận không sạch (cham/sach_mang.py) bị LOẠI khỏi số gộp (vẫn in ở phần điều kiện trận). Ít mẫu: THIẾU MẪU, không kết luận.
"""
import argparse, glob, hashlib, json, os, statistics, sys
D = os.path.dirname(os.path.abspath(__file__)); BA = os.path.join(D, ".."); NP = os.path.join(BA, "nao_pro"); BG = os.path.join(BA, "do_dac", "ban_ghi")
sys.path[:0] = [D, NP, os.path.join(BA, "nao")]
import sach_mang

TEN_MON = {"spring": "Lò xo", "tshield": "Khiên đội", "shield": "Khiên", "shieldplus": "Khiên Plus", "glue": "Keo dính", "remote": "Bóng điều khiển", "pin": "Đinh bẫy", "dart": "Phi tiêu",
           "ginseng": "Nhân sâm", "needle": "Kim", "needleplus": "Kim Plus", "cneedle": "Kim đôi", "drill": "Khoan", "radar": "Radar", "scanner": "Kính soi", "trap": "Bẫy chuột", "banana": "Vỏ chuối",
           "hbomb": "Bóng tàng hình", "autoshield": "Khiên tự động", "cautoshield": "Khiên tự động đôi", "sginseng": "Siêu nhân sâm"}
KHIEN_TAY = ("shield", "shieldplus", "tshield"); KIM = ("needle", "needleplus", "cneedle"); MON_DANH = {"dinh": "pin", "nem": "dart", "kip": "remote"}
DAU_TRAN = ("ginseng", "drill", "radar", "scanner", "sginseng"); BAY = ("glue", "trap", "banana", "hbomb")
CT = {"nhot": "nhốt được máy", "chi_khien": "chỉ bào khiên", "tu_dinh": "mình tự dính vì nó", "van_dinh": "nhảy xong vẫn dính", "het_trong_tia": "hết khiên khi còn trong tia", "chet_truoc_kim": "chết trước khi kịp Kim"}
BO_DO = ("mo_tran.py", "dat_lo.py", "dem_sat.py", "dem_phu.py", "do/loai_goc.py", "do/gon.py")      # bộ đo nằm trong nao_pro/ (agent sửa được về mặt kỹ thuật): in mã băm để biết có ai đổi


def bam(p): return hashlib.md5(open(p, "rb").read()).hexdigest()[:8] if os.path.exists(p) else "không có"


def file_(t):
    if os.path.exists(t): return t
    ds = sorted(glob.glob(os.path.join(BG, f"2026*_{t}_pro.jsonl.gz")))
    if not ds: sys.exit(f"không thấy bản ghi của trận {t} trong {BG}")
    return ds[-1]


def trong_tia(x, y, tia):
    """công thức dính tia của game (bo_nho/TOAN_BO.md mục 8): hộp [x-16, x+16] x [y+4, y+19] chồng ô tia >= 316 px²"""
    s = 0.0
    for c, r, *_ in tia:
        dx = min(x + 16, c * 40 + 40) - max(x - 16, c * 40); dy = min(y + 19, r * 40 + 40) - max(y + 4, r * 40)
        if dx > 0 and dy > 0: s += dx * dy
    return s >= 316


def doc_tho(f):
    """1 lượt đọc thô bản ghi (BỘ NHỚ): túi bị trừ, nhốt / khiên của mình, bom mình đang đếm, đứng yên, khiên đỡ tia"""
    o_do = []; ev = []; dung = []; tui_cu = None; me_cu = None; t_cu = None; gio = 0.0
    bom_s = 0.0; yen_s = 0.0; yen_dai = 0.0; yen_dang = 0.0; tong_s = 0.0
    khien = []; kh_dang = None; nhot = []; nh_dang = None
    for s, e in sach_mang.doc(f):
        if e is not None:
            if e.get("sk") == "vao_tran": o_do = [x for x in (e.get("o_do") or [])[:8]]
            if "sk" in e: ev.append((gio, e))
            continue
        if s.get("man") != 4 or not s.get("nguoi") or s.get("xong") or not 0.05 <= (s.get("gio") or 0) < 179.9: me_cu = None; t_cu = None; continue
        gio = s["gio"]; t = s["t"]; me = next((n for n in s["nguoi"] if n["minh"]), None); tui = s.get("tui") or {}
        if tui_cu is not None:
            for k, v in tui.items():
                if isinstance(v, int) and isinstance(tui_cu.get(k), int) and v < tui_cu[k]: dung.append((k, gio, t, tui_cu[k] - v))
        if tui: tui_cu = dict(tui)
        if me is None: continue
        dt = t - t_cu if t_cu is not None and 0 < t - t_cu < 0.5 else 0.0; t_cu = t; tong_s += dt
        if any(b[6] for b in s.get("bong") or ()): bom_s += dt                        # bóng có kiểu (skin) = bóng của mình (đấu máy: máy luôn kiểu rỗng)
        if me_cu is not None and not me["nhot"] and not me["guc"] and abs(me["x"] - me_cu["x"]) + abs(me["y"] - me_cu["y"]) < 0.5: yen_s += dt; yen_dang += dt; yen_dai = max(yen_dai, yen_dang)
        else: yen_dang = 0.0
        tt = trong_tia(me["x"], me["y"], s.get("tia") or ())
        if me["khien"] and kh_dang is None: kh_dang = {"gio": gio, "t": t, "do": False, "het_trong": False}
        if kh_dang is not None:
            if me["khien"]: kh_dang["do"] |= tt; kh_dang["cuoi_tt"] = tt
            else: kh_dang["het_trong"] = tt or kh_dang.get("cuoi_tt", False); kh_dang["t_het"] = t; khien.append(kh_dang); kh_dang = None
        if me["nhot"] and nh_dang is None and not me["guc"]: nh_dang = {"gio": gio, "t": t}
        if nh_dang is not None and (not me["nhot"] or me["guc"]): nh_dang["t_het"] = t; nh_dang["kq"] = "chet" if me["guc"] else "thoat"; nhot.append(nh_dang); nh_dang = None
        me_cu = me
    if kh_dang: khien.append(kh_dang)
    if nh_dang: nh_dang["kq"] = "het_tran"; nhot.append(nh_dang)
    for k in khien:                                                                 # khiên tay (túi khiên tay bị trừ quanh lúc bật) hay tự động (túi Khiên tự động bị trừ)
        k["tay"] = any(m in KHIEN_TAY and -1.0 <= t - k["t"] <= 1.5 for m, _, t, _ in dung); k["auto"] = any(m in ("autoshield", "cautoshield") and -1.0 <= t - k["t"] <= 1.5 for m, _, t, _ in dung)
    for n in nhot:
        n["kim"] = any(m in KIM and n["t"] - 0.1 <= t <= n.get("t_het", 9e9) + 0.7 for m, _, t, _ in dung)
    return {"o_do": o_do, "ev": ev, "dung": dung, "bom_pt": 100.0 * bom_s / max(tong_s, 1e-9), "yen_s": yen_s, "yen_dai": yen_dai, "tong_s": tong_s, "khien": khien, "nhot": nhot}


def mot_tran(f, qt):
    """số 1 trận -> {khoá: (kiểu, ...)}. kiểu: dem (n) · ti (a, b) · phut (n, phút) · ds [số] · chu (chữ)"""
    import mo_tran, dat_lo, dem_sat, dem_phu
    sm = sach_mang.mot(f, qt); cua = 0.25 if sm["tre_p95"] < 0.1 else min(sm["tre_p95"] + 0.35, 1.5)
    mt = mo_tran.MoTran(f); r = mt.tom_tat(); tho = doc_tho(f); z = dat_lo.bang(f, {"tre_mang": 99, "tuoi_goi": 999, "lech_px": 1e9, "giu": 0})
    sk = [d for _, d in mt.sk]; gio = mt.gio or 1.0; phut = gio / 60.0; S = {}
    minh_id = mt.ban.minh.id if mt.ban.minh else None
    # ---- kết quả
    chet_may = sorted(g for g, i in mt.chet if i != minh_id)
    S["thang"] = ("ti", int(z["thang"]), 1); S["may_chet_moi_tran"] = ("dem", len(chet_may)); S["minh_guc"] = ("ti", int(r["het"] == "minh_guc"), 1)
    S["giay_ha_may_dau"] = ("ds", chet_may[:1]); S["giay_thang"] = ("ds", [z["gio"]] if z["thang"] else [])
    # ---- tấn công (máy dính: bộ nhớ, gán nguồn bằng mo_tran)
    may = [d for d in mt.dinh if not d["minh"]]; cua_minh = ("minh", "chung", "moi")
    S["nhot_may_moi_phut"] = ("phut", sum(d["loai"] == "nhot" and d["nguon"] in cua_minh for d in may), phut)
    S["nhot_may_chi_bom_minh"] = ("phut", sum(d["loai"] == "nhot" and d["nguon"] == "minh" for d in may), phut)
    S["khien_may_bao_moi_phut"] = ("phut", sum(d["loai"] == "khien" and d["nguon"] in cua_minh for d in may), phut)
    nh = [d for d in may if d["loai"] == "nhot"]; ket = []
    for d in nh:
        c = next((g for g, i in mt.chet if i == d["ai"] and 0 <= g - d["gio"] <= 6.5), None)
        if c is not None: ket.append(c - d["gio"])
    S["nhot_den_chet_pt"] = ("ti", len(ket), len(nh)); S["nhot_den_chet_s"] = ("ds", ket)
    ch = [d for d in sk if d["sk"] == "pro_cham"]; S["cham_tu_khai"] = ("ti", sum(bool(d.get("chet")) for d in ch), sum(bool(d.get("nham")) for d in ch))
    # ---- nối bom
    try: a, cuoi = dem_sat.mot(f, cua)
    except Exception: cuoi = None
    S["qua_cuoi_sat_pt"] = ("ti", sum(w <= .35 for w in cuoi), len(cuoi)) if cuoi is not None else None; S["qua_cuoi_s"] = ("ds", cuoi or [])
    try: p = dem_phu.mot(f, cua); S["phu_may_pt"] = ("ti", p[2], p[3])
    except Exception: S["phu_may_pt"] = None
    try: g = dat_lo.goc_noi(os.path.basename(f)[9:15], cua); S["goc_noi_pt"] = ("ti", g[0], g[1])
    except Exception: S["goc_noi_pt"] = None
    vt = [d.get("k", 0) for d in sk if d["sk"] == "pro_vong_tha"]; dai = [k for n, k in enumerate(vt) if n + 1 == len(vt) or vt[n + 1] <= k]
    S["keo_1_2_3"] = ("chu", f"{sum(k <= 1 for k in dai)} / {sum(k == 2 for k in dai)} / {sum(k >= 3 for k in dai)}")
    # ---- giữ mạng
    S["dinh"] = ("dem", z["dinh"]); S["bi_nhot"] = ("dem", len(z["nhot"])); S["mat_khien_tu_dong"] = ("dem", max(len(z["khien_auto"]), z["tui_auto"]))
    md = [d for d in mt.dinh if d["minh"]]; S["dinh_vi_bom_minh"] = ("dem", sum(d["nguon"] == "minh" for d in md)); S["dinh_vi_bom_may"] = ("dem", sum(d["nguon"] in ("may", "chung", "moi") for d in md))
    S["het_duong"] = ("dem", z["het_duong"])
    S["kim_cuu"] = ("dem", sum(n["kim"] and n["kq"] == "thoat" for n in tho["nhot"])); S["thoat_khong_kim"] = ("dem", sum(not n["kim"] and n["kq"] == "thoat" for n in tho["nhot"]))
    S["pet_tu_khai"] = ("dem", sum(d["sk"] == "pro_thoat" and d.get("nho") == "pet" for d in sk))
    # ---- nhịp
    S["bom_dang_dem_pt"] = ("ds", [tho["bom_pt"]]); S["dung_yen_s"] = ("ds", [tho["yen_s"]]); S["dung_yen_dai_s"] = ("ds", [tho["yen_dai"]])
    dau_danh = min((d["gio"] for d in may if d["nguon"] in cua_minh), default=None); S["giay_dinh_may_dau"] = ("ds", [dau_danh] if dau_danh is not None else [])
    dd = min((g for g, e in tho["ev"] if e.get("sk") == "pro_don" and e.get("kieu") not in ("farm", None)), default=None); S["giay_don_dau_tu_khai"] = ("ds", [dd] if dd is not None else [])
    # ---- món: mọi món mang (ô 1-8) + mọi món túi bị trừ
    mon = {}; bm = mo_tran.bang_mon(mt)
    for k in dict.fromkeys(list(tho["o_do"]) + [m for m, *_ in tho["dung"]]):
        if not k or k in ("autoshield", "cautoshield"): continue
        lan = [(g, t) for m, g, t, n in tho["dung"] if m == k for _ in range(n)]; x = {"dung": len(lan), "gio": [round(g, 1) for g, _ in lan]}
        if k in MON_DANH.values():
            ds = [d for d in bm if MON_DANH.get(d["kieu"]) == k]
            x["don_tu_khai"] = len(ds); x["nhot"] = sum(any(t[1] == "nhot" for t in d["trung"]) for d in ds); x["chi_khien"] = sum(bool(d["trung"]) and not any(t[1] == "nhot" for t in d["trung"]) for d in ds)
            x["hieu_qua"] = x["nhot"] + x["chi_khien"]; x["phi"] = max(x["dung"] - x["hieu_qua"], 0)
            cum = {i for d in sk if d["sk"] == "pro_mon" and MON_DANH.get(d.get("kieu")) == k for i in d.get("cum") or ()}; x["tu_dinh"] = sum(bool(set(d["bong"]) & cum) for d in md)
            x["cach"] = "dùng = túi trừ (BN); đòn + trúng = pro_mon (TK) ghép máy dính trong vùng nổ (BN+); phí = dùng - có hiệu quả"
        elif k == "spring":
            vd = [g for g, t in lan if any(0 <= n["t"] - t <= 2.0 for n in tho["nhot"]) or any(m in ("autoshield", "cautoshield") and 0 <= tt - t <= 2.0 for m, _, tt, _ in tho["dung"])]
            x["hieu_qua"] = x["dung"] - len(vd); x["phi"] = None; x["van_dinh"] = len(vd)
            x["cach"] = "hiệu quả = nhảy xong 2 s không dính (BN). Thoát khi hết đường / đổi bên rồi nối: CẦN lý do nhảy (pro_lo_xo chỉ TK) + bộ chấm ô an toàn riêng"
        elif k in KHIEN_TAY:
            kt = [c for c in tho["khien"] if c["tay"] and any(m == k and -1.0 <= t - c["t"] <= 1.5 for m, _, t, _ in tho["dung"])]
            x["hieu_qua"] = sum(c["do"] for c in kt); x["phi"] = sum(not c["do"] for c in kt); x["het_trong_tia"] = sum(c["het_trong"] for c in kt)
            x["cach"] = "đỡ được = lúc khiên bật có tia chồng hộp nhân vật (BN, công thức dính của game); phí = bật mà không tia nào tới; hết khiên khi còn trong tia"
        elif k in KIM:
            x["hieu_qua"] = sum(n["kim"] and n["kq"] == "thoat" for n in tho["nhot"]); x["phi"] = max(x["dung"] - x["hieu_qua"], 0); x["chet_truoc_kim"] = sum(n["kq"] == "chet" and not n["kim"] for n in tho["nhot"])
            x["cach"] = "hiệu quả = bị nhốt, túi Kim trừ, rồi thoát (BN); chết trước khi kịp Kim = nhốt kết thúc bằng gục mà Kim chưa trừ"
        elif k in BAY:
            x["hieu_qua"] = None; x["phi"] = None
            if k == "glue": x["tu_dinh"] = sum(b[1] <= 3 < a[1] for a, b in zip(mt.toc_minh, mt.toc_minh[1:]))
            x["cach"] = "dùng (BN). Máy dính / trượt / bị bom ẩn nhốt: CẦN ghép chỗ đặt món với hiệu ứng trên từng máy (hàng đợi hiệu ứng 0x7bd310 có trong bản ghi 's.hieu_ung' nhưng chưa ghép)" + ("; tự giẫm Keo = tốc mình tụt <= 3 (BN)" if k == "glue" else "")
        elif k in DAU_TRAN:
            x["hieu_qua"] = None; x["phi"] = None; x["dau_tran"] = bool(lan and lan[0][0] < 5.0)
            x["cach"] = "dùng lúc nào (BN, giây trong trận); đủ đầu trận = lần đầu trước giây 5"
        else: x["hieu_qua"] = x["phi"] = None; x["cach"] = "chưa có cách chấm riêng"
        mon[k] = x
    S["mon"] = ("mon", mon); S["mon_khong_dung"] = ("chu", ", ".join(TEN_MON.get(k, k) for k in tho["o_do"] if k and mon.get(k, {}).get("dung", 0) == 0) or "không")
    S["_sach"] = sm; S["_gio"] = gio
    return S


# (nhóm, khoá, tên hiện, nguồn, tốt khi: "cao" / "thap" / None, ghi chú cần gì)
BANG = [
    ("KẾT QUẢ", "thang", "thắng", "BN", "cao", ""), ("KẾT QUẢ", "may_chet_moi_tran", "máy chết / trận", "BN", "cao", ""), ("KẾT QUẢ", "minh_guc", "mình gục", "BN", "thap", ""),
    ("KẾT QUẢ", "giay_ha_may_dau", "giây hạ máy đầu (trung vị)", "BN", "thap", ""), ("KẾT QUẢ", "giay_thang", "giây thắng (trung vị)", "BN", "thap", ""),
    ("TẤN CÔNG", "nhot_may_moi_phut", "máy bị nhốt có bom mình / phút", "BN+", "cao", ""), ("TẤN CÔNG", "nhot_may_chi_bom_minh", "  trong đó chỉ bom mình / phút", "BN+", "cao", ""),
    ("TẤN CÔNG", "khien_may_bao_moi_phut", "khiên máy bị bào (bom mình) / phút", "BN+", "cao", ""), ("TẤN CÔNG", "nhot_den_chet_pt", "máy bị nhốt -> chết (cơ hội chạm)", "BN", "cao", "chưa tách ai chạm (mình hay máy khác): cần vị trí mình lúc máy gục"),
    ("TẤN CÔNG", "nhot_den_chet_s", "từ nhốt tới chết (giây, trung vị)", "BN", "thap", ""), ("TẤN CÔNG", "cham_tu_khai", "chạm chết / chạm nhắm", "TK", "cao", ""),
    ("NỐI BOM", "goc_noi_pt", "gốc múa được nối", "GH", "cao", ""), ("NỐI BOM", "qua_cuoi_sat_pt", "quả cuối <= 0,35 s", "GH", "cao", ""), ("NỐI BOM", "qua_cuoi_s", "quả cuối còn (giây, trung vị)", "GH", "thap", ""),
    ("NỐI BOM", "phu_may_pt", "quả cuối trúng chỗ có máy", "GH", "cao", ""), ("NỐI BOM", "keo_1_2_3", "vòng nối 1 / 2 / >=3 quả", "TK", None, ""),
    ("GIỮ MẠNG", "dinh", "DÍNH (nhốt + mất khiên tự động)", "BN", "thap", ""), ("GIỮ MẠNG", "bi_nhot", "  bị nhốt", "BN", "thap", ""), ("GIỮ MẠNG", "mat_khien_tu_dong", "  mất khiên tự động", "BN", "thap", ""),
    ("GIỮ MẠNG", "dinh_vi_bom_minh", "dính vì bom mình", "BN+", "thap", ""), ("GIỮ MẠNG", "dinh_vi_bom_may", "dính có bom máy", "BN+", "thap", ""),
    ("GIỮ MẠNG", "het_duong", "hết đường", "TK", "thap", "đếm từ bộ nhớ CHƯA làm: cần bộ chấm ô an toàn độc lập với não"),
    ("GIỮ MẠNG", "kim_cuu", "Kim cứu (nhốt, Kim trừ, thoát)", "BN", None, ""), ("GIỮ MẠNG", "thoat_khong_kim", "thoát nhốt không trừ Kim (pet / hết giờ)", "BN", None, ""), ("GIỮ MẠNG", "pet_tu_khai", "pet cứu", "TK", None, ""),
    ("NHỊP", "bom_dang_dem_pt", "% thời gian có bom mình đang đếm", "BN", "cao", ""), ("NHỊP", "dung_yen_s", "đứng yên tổng (giây)", "BN", None, ""), ("NHỊP", "dung_yen_dai_s", "đứng yên lâu nhất (giây)", "BN", None, ""),
    ("NHỊP", "giay_dinh_may_dau", "giây máy dính bom mình lần đầu", "BN+", "thap", ""), ("NHỊP", "giay_don_dau_tu_khai", "giây đòn đầu (không farm)", "TK", "thap", ""),
]


def gop(ds):
    """[(kiểu, ...)] các trận -> (giá trị số | None, chữ, số mẫu)"""
    ds = [x for x in ds if x is not None]
    if not ds: return None, "—", 0
    k = ds[0][0]
    if k == "dem": n = [x[1] for x in ds]; v = sum(n) / len(n); return v, f"{sum(n)} ({v:.2f}/trận)", sum(n)      # số mẫu = số lần xảy ra
    if k == "ti": a = sum(x[1] for x in ds); b = sum(x[2] for x in ds); return (a / b if b else None), (f"{a}/{b} = {100 * a / b:.0f} %" if b else f"{a}/0"), b
    if k == "phut": a = sum(x[1] for x in ds); b = sum(x[2] for x in ds); return (a / b if b else None), (f"{a / b:.2f} ({a} lần / {b:.1f} phút)" if b else "—"), a
    if k == "ds": v = [y for x in ds for y in x[1]]; return (statistics.median(v) if v else None), (f"{statistics.median(v):.2f} (n {len(v)})" if v else "—"), len(v)
    if k == "chu": return None, " | ".join(x[1] for x in ds), len(ds)
    return None, "?", 0


def so_sanh(cu, moi, tot, qt, n_cu, n_moi):
    """-> chữ so sánh 1 dòng: TỐT LÊN / XẤU ĐI / ngang / THIẾU MẪU"""
    m = qt["mau"]["su_kien_min"]
    if cu[0] is None or moi[0] is None or tot is None: return ""
    if min(cu[2], moi[2]) < m: return "THIẾU MẪU"
    if cu[0] == 0 and moi[0] == 0: return "ngang"
    d = (moi[0] - cu[0]) / max(abs(cu[0]), 1e-9); r = qt["ket_luan"]["tan_cong"]["tot_len_tuong_doi"]
    if abs(d) < r: return "ngang"
    return "TỐT LÊN" if (d > 0) == (tot == "cao") else "XẤU ĐI"


def in_bang(nhom, qt, tung=False):
    """nhom: {"cu": [(tên, S)], "moi": [...]} hoặc {"": [...]}"""
    ten = list(nhom); rong = 46
    print(f"\n{'':{rong}} | " + " | ".join(f"{('BẢN ' + k.upper()) if k else 'GỘP':>30}" for k in ten) + " | nguồn | so sánh (mới so với cũ)")
    G = {}
    for nh, k, hien, ng, tot, can in BANG:
        g = [gop([S.get(k) for _, S in nhom[x] if S["_tinh"]]) for x in ten]; G[k] = g
        ss = so_sanh(g[0], g[1], tot, qt, len(nhom[ten[0]]), len(nhom[ten[1]])) if len(ten) == 2 else ""
        print(f"[{nh[:8]:8}] {hien[:35]:35} | " + " | ".join(f"{x[1][:30]:>30}" for x in g) + f" | {ng:5} | {ss}" + (f"   (cần: {can})" if can else ""))
        if tung:
            for x in ten: print(f"{'':{rong}}   {x or 'trận'}: " + ", ".join(f"{t}: {gop([S.get(k)])[1]}" for t, S in nhom[x]))
    print("\n[MÓN] mỗi món: dùng · có hiệu quả · tỉ lệ · phí (dùng mà không được gì) · chi tiết. Chỉ trận sạch.")
    mons = list(dict.fromkeys(k for x in ten for _, S in nhom[x] if S["_tinh"] for k in S["mon"][1]))
    for k in mons:
        dong = []
        for x in ten:
            ds = [S["mon"][1][k] for _, S in nhom[x] if S["_tinh"] and k in S["mon"][1]]
            if not ds: dong.append("—"); continue
            u = sum(d["dung"] for d in ds); h = [d["hieu_qua"] for d in ds if d.get("hieu_qua") is not None]; p = [d["phi"] for d in ds if d.get("phi") is not None]
            ct = {CT[c]: sum(d.get(c, 0) for d in ds) for c in CT if any(c in d for d in ds)}
            dau = [d["dau_tran"] for d in ds if "dau_tran" in d]; gi = [g for d in ds for g in d["gio"]][:12]
            s = f"dùng {u}" + (f" · hiệu quả {sum(h)}" + (f" ({100 * sum(h) // u} %)" if u else "") if h else " · hiệu quả —") + (f" · phí {sum(p)}" if p else "")
            s += "".join(f" · {c} {v}" for c, v in ct.items()) + (f" · đủ đầu trận {sum(dau)}/{len(dau)}" if dau else "") + (f" · giây {gi}" if k in DAU_TRAN and gi else "")
            dong.append(s)
        cach = next((S["mon"][1][k]["cach"] for x in ten for _, S in nhom[x] if k in S["mon"][1]), "")
        print(f"  {TEN_MON.get(k, k):16} | " + " | ".join(f"{'BẢN ' + x.upper() + ': ' if x else ''}{d}" for x, d in zip(ten, dong)) + f"\n  {'':16}   cách chấm: {cach}")
    print("  món mang mà cả trận không dùng: " + " | ".join(f"{x or 'gộp'}: " + "; ".join(f"{t}: {S['mon_khong_dung'][1]}" for t, S in nhom[x]) for x in ten))
    return G


def ket_luan(G, nhom, qt):
    c = qt["ket_luan"]; n = {x: sum(S["_sach"]["sach"] for _, S in nhom[x]) for x in nhom}; can = qt["mau"]["tran_sach_moi_ben"]
    print(f"\nKẾT LUẬN (máy tính theo cham/quy_tac.json; Claude chính đọc lại trước khi báo): trận sạch cũ {n['cu']}, mới {n['moi']}")
    if min(n.values()) < can: print(f"  THIẾU MẪU: cần >= {can} trận sạch mỗi bên. Chưa kết luận."); return 2
    xau = []
    for k, ng in (("dinh", "dinh_moi_tran_them_toi_da"), ("het_duong", "het_duong_moi_tran_them_toi_da")):
        a, b = G[k][0][0], G[k][1][0]
        if a is not None and b is not None and b - a > c["giu_mang"][ng]: xau.append(f"{k} {a:.2f} -> {b:.2f}/trận")
    tot = [k for k in c["tan_cong"]["so"] if so_sanh(G[k][0], G[k][1], "cao", qt, n["cu"], n["moi"]) == "TỐT LÊN"]
    thieu = [k for k in c["tan_cong"]["so"] if so_sanh(G[k][0], G[k][1], "cao", qt, n["cu"], n["moi"]) == "THIẾU MẪU"]
    print(f"  giữ mạng: {'XẤU ĐI (' + '; '.join(xau) + ')' if xau else 'không xấu đi'} (hết đường là số bot tự khai)")
    print(f"  tấn công tốt lên: {tot or 'không số nào'}" + (f"; thiếu mẫu: {thieu}" if thieu else ""))
    if xau: print("  => BỎ bản mới (giữ mạng xấu đi)"); return 1
    if tot: print("  => GIỮ bản mới (giữ mạng không xấu đi, có số tấn công tốt lên)"); return 0
    print("  => CHƯA ĐỦ để giữ (không số tấn công nào tốt lên rõ): đánh thêm lô hoặc xem nhóm khác để hiểu"); return 1


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); ap.add_argument("tran", nargs="*"); ap.add_argument("--lo"); ap.add_argument("--cu", nargs="*"); ap.add_argument("--moi", nargs="*")
    ap.add_argument("--tung-tran", action="store_true"); ap.add_argument("--json"); ap.add_argument("--ca-khong-sach", action="store_true", help="CHẨN ĐOÁN: tính cả trận không sạch vào số gộp (kết luận vẫn chỉ đếm trận sạch)"); a = ap.parse_args()
    qt = sach_mang.quy_tac(); tai = {}
    if a.lo:
        lo = json.load(open(a.lo, encoding="utf-8")); ds = {"cu": [], "moi": []}
        for t in lo["tran"]:
            if t.get("file"): ds[t["ban"]].append(os.path.join(BG, t["file"])); tai[t["file"]] = (t.get("tai_dau"), t.get("tai_cuoi"), t.get("dau_ban"))
        print(f"LÔ {lo.get('ten')}: bản cũ {lo.get('cu')}, bản mới {lo.get('moi')}, bắt đầu {lo.get('bat_dau')}")
    elif a.cu is not None or a.moi is not None: ds = {"cu": a.cu or [], "moi": a.moi or []}
    else: ds = {"": a.tran}
    if not any(ds.values()): print(__doc__); return 2
    nhom = {}
    for x, ts in ds.items():
        nhom[x] = []
        for t in ts:
            f = file_(t); print(f"... đang tính {os.path.basename(f)}", file=sys.stderr, flush=True); S = mot_tran(f, qt); S["_tinh"] = S["_sach"]["sach"] or a.ca_khong_sach; nhom[x].append((os.path.basename(f)[9:15], S))
    if a.ca_khong_sach: print("CHÚ Ý: --ca-khong-sach: số gộp có cả trận KHÔNG SẠCH (chỉ để chẩn đoán, không dùng để so bản)")
    print("\nĐIỀU KIỆN TRẬN (không sạch = bị loại khỏi số gộp):")
    for x in nhom:
        for t, S in nhom[x]:
            tt = tai.get(os.path.basename(file_(t)) if not os.path.exists(t) else os.path.basename(t))
            print(f"  {('bản ' + x) if x else ''} {t}: {S['_gio']:.0f} s, {sach_mang.chu(S['_sach'])}" + (f"; tải máy {tt[0]} -> {tt[1]}, dấu bản {tt[2]}" if tt else "; tải máy: không có (chỉ lô do danh_lo.py ghi mới có)"))
    G = in_bang(nhom, qt, a.tung_tran); ma = ket_luan(G, nhom, qt) if set(nhom) == {"cu", "moi"} else 0
    print(f"\nMã băm: quy_tac.json {bam(os.path.join(D, 'quy_tac.json'))}, bang_diem.py {bam(os.path.abspath(__file__))}, sach_mang.py {bam(os.path.join(D, 'sach_mang.py'))}; bộ đo trong nao_pro: " + ", ".join(f"{x} {bam(os.path.join(NP, x))}" for x in BO_DO))
    if a.json: json.dump({x: [(t, {k: v for k, v in S.items()}) for t, S in nhom[x]] for x in nhom}, open(a.json, "w"), ensure_ascii=False, default=str)
    return ma


if __name__ == "__main__":
    sys.exit(main())
