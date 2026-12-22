"""kiem_phu_bong.py: đo ĐỘ PHỦ BÓNG offline (16/12/2026, theo yêu cầu "não không thấy bóng gây tia"). Không chụp, không bấm.

Ý tưởng: mỗi vụ nổ thấy được trên ảnh (đoạn nước thẳng >= 4 ô, ô dọc / ngang) phải có bóng ở một ô thuộc đoạn đó ~3 s trước.
  1. `trich(thư mục trận)`: chạy lại NÃO (NaoNe, như cong_cu/phat_lai.py) trên ảnh đã ghi, ghi mỗi khung: bóng thô (bong_va_nuoc), nước thô,
     đồng hồ bóng của Ban (`thay`: ô -> t0) + ô "khối xanh" (bóng kiểu khác nhận bằng màu, chỉ để dựng nhãn). Lưu cache pickle trong
     du_lieu/cache_phu_bong/ (ngoài git; xoá đi là trích lại; ~45 s / trận, MÁY ĐANG CHẠY TRẬN THẬT thì chỉ 1–2 tiến trình).
  2. `vu_no(khung)`: gom đoạn nước thẳng (nối qua ô bóng nằm giữa) thành các VỤ NỔ: (giờ thấy đầu, đường, ô). Vụ nổ có ô trùng + giờ cách
     <= 0,7 s là một.
  3. `do_phu(khung, vu)`: mỗi vụ: bóng ứng viên = ô thuộc đoạn mà Ban nhận (thay) với giờ nhận <= giờ nổ − MUON_S; lớp "thấy ≥ 1,5 s" /
     "thấy muộn" (nhận sau) / "thô có, Ban bỏ" / "không thô" (không thấy). Ô có thể là bóng nếu có điểm bóng quanh: bóng thô, khối xanh, hoặc
     bóng đang bị che (người / mũ quanh ô).
Chạy: `.venv/bin/python train/kiem_tra/kiem_phu_bong.py [thư mục trận ...|--lo tu3,tu4,tu5] [--lai] [-v]`; in bảng theo lớp + % phủ.
Nhãn là SUY NGƯỢC từ nước, không phải đáp án thật: đủ để so TRƯỚC / SAU một bản sửa (cùng bộ trận, cùng cách đếm), không dùng làm số tuyệt đối."""
import sys, os, glob, pickle, time, json
K = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(K))   # gốc train/
import cv2, numpy as np
from chung import hang_so  # noqa: thêm ../cap vào sys.path
from chung.hang_so import GHI, DU_LIEU, COT, HANG

CACHE = os.path.join(DU_LIEU, os.environ.get("CACHE_PB", "cache_phu_bong"))   # CACHE_PB=ten_khac: cache riêng (vd so trước / sau)
MUON_S = 1.5   # bóng phải được Ban nhận trước giờ nổ ít nhất chừng này giây mới tính là "phủ"
LO = {"tu3": ["20261216_023440", "20261216_023744", "20261216_024058", "20261216_024413", "20261216_024728"],
      "tu4": ["20261216_030210", "20261216_030524", "20261216_030738", "20261216_031053", "20261216_031407"],
      "tu5": ["20261216_034019", "20261216_034315", "20261216_034607", "20261216_034857", "20261216_035117"]}


def thu_muc(lo):
    out = []
    for g in lo:
        for nick in ("bluee", "hlm36"):
            d = os.path.join(GHI, f"{g}_{nick}_tap_boss")
            if os.path.isdir(d): out.append(d)
    return out


def khoi_xanh(a):
    """ô có bóng KIỂU KHỐI (lego) xanh đậm (B > 180, 50 < G < 140, R < 90, >= 250 điểm ở lõi 32x32): bóng của skin khác, nhãn / thống kê thôi"""
    v = a[70:590, 20:620].astype(np.int16)
    m = ((v[..., 0] > 180) & (v[..., 1] > 50) & (v[..., 1] < 140) & (v[..., 2] < 90)).reshape(13, 40, 15, 40)[:, 4:36, :, 4:36].sum(axis=(1, 3))
    return {(int(c), int(r)) for r, c in zip(*np.nonzero(m >= 250))}


# ---------------------------------------------------------------- 1. trích
def trich(thu):
    """chạy lại não trên ảnh trận, trả danh sách khung [{t, bong, nuoc0, thay, ma, khoi, che}] (skip=True nếu não bỏ khung)"""
    from nao import nao as N
    from nao.nguy_hiem import Ban
    anh = sorted(glob.glob(os.path.join(thu, "*.jpg")) + glob.glob(os.path.join(thu, "*.png")), key=lambda x: os.path.basename(x)[:-4])
    la_dh = not thu.rstrip("/").endswith("_boss")
    nao = N.NaoNe(os.path.basename(thu.rstrip("/")), la_dh)
    cur, kq = {}, []
    ob, oc = N.bong_va_nuoc, Ban.cap_nhat
    def bvn(a, *args, **kw):
        r = ob(a, *args, **kw); cur["bong"] = [tuple(o) for o in r[0]]; cur["nuoc0"] = {tuple(o) for o in r[1]}; return r
    def cn(self, bong, t, nuoc=(), nuoc_tho=()):
        r = oc(self, bong, t, nuoc, nuoc_tho)
        cur["thay"] = dict(self.thay); cur["ma"] = dict(self.ma); cur["che"] = set(self.che_nguoi)
        return r
    N.bong_va_nuoc, Ban.cap_nhat = bvn, cn
    try:
        for p in anh:
            try: now = float(os.path.basename(p)[:-4])
            except ValueError: continue
            a = cv2.imread(p)
            if a is None: continue
            cur.clear()
            nao.buoc(a, now)
            if "thay" in cur: kq.append({"t": now, **cur, "khoi": khoi_xanh(a), "p": nao.p_hien})
            else: kq.append({"t": now, "skip": True})
    finally:
        N.bong_va_nuoc, Ban.cap_nhat = ob, oc
    return kq


def lay(thu, lai=False):
    """khung của trận (cache theo tên thư mục + PHIEN_BAN + dấu thời gian file code nhận diện / não: đổi code thì trích lại)"""
    os.makedirs(CACHE, exist_ok=True)
    ten = os.path.basename(thu.rstrip("/"))
    f = os.path.join(CACHE, ten + ".pkl")
    if os.path.exists(f) and not lai:
        try: return pickle.load(open(f, "rb"))
        except Exception: pass
    kq = trich(thu)
    pickle.dump(kq, open(f, "wb"))
    return kq


# ---------------------------------------------------------------- 2. vụ nổ
def doan_thang(w, bong):
    """các đoạn thẳng >= 3 ô trong tập nước w (nối qua ô bóng thô nằm lẻ giữa 2 ô nước): [(hướng 'H'|'V', đường, [ô...])]"""
    x = set(w) | {o for o in bong if ((o[0] - 1, o[1]) in w and (o[0] + 1, o[1]) in w) or ((o[0], o[1] - 1) in w and (o[0], o[1] + 1) in w)}
    for r in range(3, 7):   # hình tàu (cột 6–8, hàng 3–6) che nước: nối đoạn nước 2 bên tàu thành 1 đoạn
        if (5, r) in x and (9, r) in x: x |= {(c, r) for c in (6, 7, 8)}
    for c in (6, 7, 8):
        if (c, 2) in x and (c, 7) in x: x |= {(c, r) for r in (3, 4, 5, 6)}
    out = []
    for h, (dc, dr) in (("H", (1, 0)), ("V", (0, 1))):
        for o in x:
            if (o[0] - dc, o[1] - dr) in x: continue
            d = [o]
            while (d[-1][0] + dc, d[-1][1] + dr) in x: d.append((d[-1][0] + dc, d[-1][1] + dr))
            if len(d) >= DOAN_MIN: out.append((h, o[1] if h == "H" else o[0], d))
    return out


def vu_no(khung):
    """gom đoạn thẳng các khung thành vụ nổ: [{t, h, k, o:[ô]}] (t = khung thấy đầu; cùng hướng + đường + ô chồng nhau + cách <= 0,7 s là một vụ)"""
    vu = []
    for f in khung:
        if f.get("skip"): continue
        for h, k, d in doan_thang(f["nuoc0"], f["bong"]):
            S = set(d)
            gop = False
            for v in reversed(vu):
                if f["t"] - v["t1"] > 0.7: break
                if v["h"] == h and v["k"] == k and S & v["o"]:
                    v["o"] |= S; v["t1"] = f["t"]; gop = True; break
            if not gop: vu.append({"t": f["t"], "t1": f["t"], "h": h, "k": k, "o": set(S)})
    return vu


# ---------------------------------------------------------------- 3. độ phủ
GIO_MIN, GIO_MAX = 2.4, 3.9   # bóng thật: nổ sau lúc thấy đầu (t0) khoảng 2,85–3,3 s; tia hiện trên ảnh trễ thêm 0–0,6 s
DOAN_MIN = 4                   # đoạn nước thẳng tối thiểu (ô) tính là vụ nổ (3 ô: tia ghép / mảnh vỡ, nhiễu nhiều)


def do_phu(khung, vu):
    """mỗi vụ -> lớp: 'phu' (có ô thuộc đoạn mà Ban nhận từ >= MUON_S s trước nổ, t0 khớp giờ nổ), 'muon' (khớp nhưng nhận muộn hơn),
    'day' (không khớp giờ nhưng có bóng Ban đang giữ trên đoạn: dây chuyền, tính là được giải thích), 'tho' (thô thấy, Ban bỏ),
    'khoi' (chỉ khối xanh), 'khong' (không có gì). Trả [{vu, lop, o, nhan, t0}]"""
    nhan = {}; lich = []   # lich: [(t, {ô: (giờ nhận chuỗi, t0)})]
    for f in khung:
        if f.get("skip"): lich.append((f["t"], None)); continue
        nhan = {o: (nhan[o][0] if o in nhan else f["t"], t0) for o, t0 in f["thay"].items()}
        lich.append((f["t"], dict(nhan)))
    kq = []
    for v in vu:
        tn = v["t"]
        win = [(t, n, f) for (t, n), f in zip(lich, khung) if n is not None and tn - 4.0 <= t <= tn + 0.05]
        best = None; lop = "khong"; dc = None
        for o in v["o"]:
            for t, n, f in win:
                if o not in n: continue
                g, t0 = n[o]
                if GIO_MIN <= tn - t0 <= GIO_MAX:
                    if g <= tn - MUON_S: c = ("phu", g, o, t0)
                    else: c = ("muon", g, o, t0)
                    if best is None or (c[0] == "phu" and best[0] != "phu") or (c[0] == best[0] and g < best[1]): best = c
                elif 0.2 <= tn - t0 < GIO_MIN and dc is None: dc = (o, t0)
        if best: lop, o, g, t0 = best[0], best[2], best[1], best[3]
        elif dc: lop, o, g, t0 = "day", dc[0], None, dc[1]
        else:
            o = g = t0 = None
            if any(q in f["bong"] for q in v["o"] for t, n, f in win): lop = "tho"
            elif any(q in f["khoi"] for q in v["o"] for t, n, f in win): lop = "khoi"
        kq.append({"vu": v, "lop": lop, "o": o, "nhan": g, "t0": t0})
    return kq


def bong_gia(khung, vu):
    """BÓNG GIẢ: mỗi bóng Ban nhận (ô, t0) mà không có vụ nổ nào trên đường qua ô đó trong [t0 + 1,2 ; t0 + 4,2] s (tia ngắn < 4 ô vẫn tính giả: chỉ để so trước / sau).
    Trả (số bóng, số không giải thích được)"""
    tr = {}
    for f in khung:
        if f.get("skip"): continue
        for o, t0 in f["thay"].items(): tr[(o, round(t0, 2))] = 1
    ds = {}
    for v in vu:
        for o in v["o"]: ds.setdefault(o, []).append(v["t"])
    gia = 0
    for (o, t0) in tr:
        if not any(t0 + 1.2 <= tn <= t0 + 4.2 for tn in ds.get(o, ())): gia += 1
    return len(tr), gia


def tu_kiem():
    """kiểm đơn vị BONG_LE (Ban.cap_nhat): bóng chập chờn (thấy 43,32 43,48 rồi mất, lại thấy 44,39 44,54 ...) -> tắt: nhận muộn t0 reset; bật: nhận ở lần thấy thứ 4 với t0 = lần thấy đầu.
    Bóng giả thấy 1–2 lần lẻ tẻ không được nhận. Trả số mục hỏng."""
    from nao import nguy_hiem as NH
    loi = 0
    def chay(bat, ds):
        NH.BONG_LE = bat
        b = NH.Ban(); b.tam = 4; kq = {}
        for t, co in ds:
            b.cap_nhat([(12, 7)] if co else [], t, (), ())
            if (12, 7) in b.thay and "nhan" not in kq: kq["nhan"] = t; kq["t0"] = b.thay[(12, 7)]
        return kq
    luu = NH.BONG_LE
    try:
        chap = [(43.32, 1), (43.48, 1), (43.66, 0), (43.85, 0), (44.04, 0), (44.18, 0), (44.39, 1), (44.54, 1), (44.8, 1), (44.98, 1), (45.22, 1)]
        a = chay(False, chap); b = chay(True, chap)
        print(f"chập chờn: tắt nhận lúc {a.get('nhan')} (t0 {a.get('t0')}), bật nhận lúc {b.get('nhan')} (t0 {b.get('t0')})")
        if not (b.get("nhan") == 44.54 and abs(b["t0"] - 43.32) < 1e-6 and (a.get("nhan") is None or a["nhan"] > 44.39 and abs(a["t0"] - 44.39) < 1e-6)): loi += 1; print("  HỎNG: chập chờn")
        gia = [(10.0, 1), (10.2, 0), (10.4, 0), (10.6, 1), (10.8, 0), (11.0, 0), (11.2, 0), (14.0, 0)]
        g = chay(True, gia)
        print(f"giả (2 lần lẻ tẻ): bật nhận = {g.get('nhan')}")
        if g.get("nhan") is not None: loi += 1; print("  HỎNG: nhận bóng giả")
        lien = [(5.0, 1), (5.15, 1), (5.3, 1), (5.45, 1)]
        a = chay(False, lien); b = chay(True, lien)
        print(f"4 khung liền: tắt nhận {a.get('nhan')} t0 {a.get('t0')}, bật nhận {b.get('nhan')} t0 {b.get('t0')}")
        if a.get("nhan") != b.get("nhan") or a.get("t0") != b.get("t0"): loi += 1; print("  HỎNG: 4 khung liền đổi")
    finally: NH.BONG_LE = luu
    return loi


def chay(dsthu, lai=False, vb=False):
    tong = {"phu": 0, "muon": 0, "day": 0, "tho": 0, "khoi": 0, "khong": 0}
    chi_tiet = {}; gia_t = [0, 0]
    for thu in dsthu:
        ten = os.path.basename(thu.rstrip("/")); t0 = time.time()
        kh = lay(thu, lai)
        vu = vu_no(kh); r = do_phu(kh, vu)
        d = {k: 0 for k in tong}
        for x in r: d[x["lop"]] += 1; tong[x["lop"]] += 1
        chi_tiet[ten] = (d, r)
        nb, ng = bong_gia(kh, vu); gia_t[0] += nb; gia_t[1] += ng
        n = max(1, sum(d.values()))
        print(f"{ten}: vụ {sum(d.values()):3d}  phủ {d['phu']:3d} ({100 * d['phu'] / n:.0f}%)  muộn {d['muon']:3d}  dây {d['day']:3d}  thô-bỏ {d['tho']:3d}  khối {d['khoi']:3d}  không {d['khong']:3d}  ({time.time() - t0:.0f}s)", flush=True)
        if vb:
            for x in r:
                if x["lop"] != "phu": print(f"    {x['vu']['t']:.2f}s {x['vu']['h']}{x['vu']['k']} {x['lop']} ô {x['o']} nhận {x['nhan']}  đoạn {sorted(x['vu']['o'])}")
    n = max(1, sum(tong.values()))
    print(f"TỔNG: vụ {n}  phủ {tong['phu']} ({100 * tong['phu'] / n:.1f}%)  muộn {tong['muon']} ({100 * tong['muon'] / n:.1f}%)  dây {tong['day']}  thô-bỏ {tong['tho']}  khối {tong['khoi']}  không {tong['khong']} ({100 * tong['khong'] / n:.1f}%)")
    print(f"BÓNG NHẬN: {gia_t[0]}  không giải thích được bằng vụ nổ (giả / tia ngắn): {gia_t[1]} ({100 * gia_t[1] / max(1, gia_t[0]):.1f}%)")
    return tong, chi_tiet


if __name__ == "__main__":
    a = sys.argv[1:]
    if "--tu-kiem" in a: sys.exit(1 if tu_kiem() else 0)
    lai = "--lai" in a; vb = "-v" in a
    ds = []
    if "--lo" in a:
        for k in a[a.index("--lo") + 1].split(","): ds += thu_muc(LO[k])
    ds += [x for x in a if os.path.isdir(x)]
    if not ds: print(__doc__); sys.exit(2)
    chay(ds, lai, vb)
