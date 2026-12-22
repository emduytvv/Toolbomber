"""do.py <tên>[+<tên2>]...: số đo theo NƯỚC THẬT + làn Radar từ ra/<tên>/*.pkl (chay.sh). Mỗi bàn (xk6 / tc15):
ket = % khung điều khiển não "ket"; vao_that = lệnh đưa thân từ ô không có nước trong 1 s tới sang ô có nước THẬT trong 0,15–1 s; dung_that = khung
không lệnh mà ô thân có nước thật trong 0,15–1 s; vào ô nguy / thân nguy hết đường = cửa an toàn (như do_phat_lai); bóng = số lần đặt;
Radar (trong 30 s sau mỗi lần bấm Radar của trận thật): phủ = tỉ lệ ô sắp có nước MỚI (0,3–1,5 s sau) đang có làn; chính xác = tỉ lệ ô làn có nước trong 3,2 s sau."""
import sys, pickle, glob, bisect
import os
S = os.path.dirname(os.path.abspath(__file__))
def nuoc_trong(ts, W, i, a, b):
    """tập ô có nước ở khung có t trong [ts[i]+a, ts[i]+b]"""
    t = ts[i]; j0 = bisect.bisect_left(ts, t + a); j1 = bisect.bisect_right(ts, t + b); s = set()
    for j in range(j0, j1): s |= W[j]
    return s
def mot(d):
    K = d["K"]; ts = [k["t"] for k in K]; W = [k["nuoc"] or set() for k in K]; tmax = ts[-1] if ts else 0
    m = dict(dk=0, ket=0, an=0, vao=0, nguy=0, nguy_ket=0, bong=0, vao_that=0, dung_that=0, lenh=0,
             rp_w=0, rp_hit=0, rc_l=0, rc_hit=0, r_khung=0, r_o=0, chi_o=0, chi_hit=0)
    win = [(b + 0.3, b + 30.0) for b in d["bam"]]
    for i, k in enumerate(K):
        t = k["t"]
        if k["dat"]: m["bong"] += 1
        if any(a <= t <= b for a, b in win) and t + 3.2 <= tmax:
            m["r_khung"] += 1; R = k["radar"]; m["r_o"] += len(R)
            nay = W[i]; sap = nuoc_trong(ts, W, i, 0.3, 1.5) - nay
            m["rp_w"] += len(sap); m["rp_hit"] += len(sap & R)
            sau = nuoc_trong(ts, W, i, 0.01, 3.2)
            m["rc_l"] += len(R); m["rc_hit"] += len(R & sau)
            C = k["chi"]; m["chi_o"] += len(C); m["chi_hit"] += len(C & sau)
        if not k["dk"] or k["kv"] or k["toi"] is None: continue
        m["dk"] += 1; m["ket"] += k["viec"] == "ket"
        g = k["goc"]
        if g is not None:
            if g["an"]: m["an"] += 1; m["vao"] += g["vao"]
            else: m["nguy"] += 1; m["nguy_ket"] += g["vao"]
        if t + 1.0 > tmax: continue
        o = (int(k["toi"][0]), int(k["toi"][1])); dd = k["h"] or (k["xung"][0] if k["xung"] else None)
        if dd is None:
            if o in nuoc_trong(ts, W, i, 0.15, 1.0): m["dung_that"] += 1
        else:
            m["lenh"] += 1
            n = (o[0] + dd[0], o[1] + dd[1])
            if o not in nuoc_trong(ts, W, i, 0.0, 1.0) and n in nuoc_trong(ts, W, i, 0.15, 1.0): m["vao_that"] += 1
    return m
def gop(ten, loc):
    T = {}
    for f in sorted(sum([glob.glob(f"{S}/ra/{x}/*.pkl") for x in ten.split("+")], [])):
        if loc not in f: continue
        m = mot(pickle.load(open(f, "rb")))
        for x, y in m.items(): T[x] = T.get(x, 0) + y
    if not T: return None
    return (f"{loc} ket {100*T['ket']/max(1,T['dk']):.2f}% | vao_that {T['vao_that']} dung_that {T['dung_that']} | vào ô nguy {T['vao']}/{T['an']} ({100*T['vao']/max(1,T['an']):.2f}%) "
            f"| thân nguy hết đường {T['nguy_ket']}/{T['nguy']} ({100*T['nguy_ket']/max(1,T['nguy']):.1f}%) | bóng {T['bong']} | Radar phủ {T['rp_hit']/max(1,T['rp_w']):.3f} chính xác {T['rc_hit']/max(1,T['rc_l']):.3f} "
            f"ô/khung {T['r_o']/max(1,T['r_khung']):.1f} | chỉ-Radar ô/khung {T['chi_o']/max(1,T['r_khung']):.1f} chính xác {T['chi_hit']/max(1,T['chi_o']):.3f}")
for ten in sys.argv[1:]:
    print("==", ten)
    for loc in ("xk6", "tc15"):
        s = gop(ten, loc)
        if s: print("  " + s)
