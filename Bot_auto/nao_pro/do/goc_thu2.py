from goc_thu import *
from functools import lru_cache
def tt_cu(r): return nen.TinhThe(r["now"], r["luoi"], r["me"][0], r["me"][1], r["v"], None, r["suc"], max(r["suat"], 1), {b[0]: (b[2], b[1], b[3]) for b in r["bom"]}, tia=r["tia"], dich=[])
def ket_tinh(l, bong, o, G, U, v):
    """địch ở giữa ô o: xác suất dính tăng thêm khi vùng U (gốc + nối) so với chỉ vùng gốc G; còn 0,3 s"""
    x, y = tam_px(o); a = vong_.p_dinh(vong_.giay_du(l, bong, o, x, y, v, U, 0, .3)); b = vong_.p_dinh(vong_.giay_du(l, bong, o, x, y, v, G, 0, .3)) if G >> o & 1 else .05
    return a - b
def V_goc(r, o, P, tt, bo_bom=True, toi=.002):
    """E[max_v] ~ tổng P(e) x max_v giá trị nếu địch ở e"""
    l = r["luoi"]; t = r["now"] + .5
    bong = {} if bo_bom else dict(tt.bong); tt2 = dataclasses.replace(tt, bong={k: b for k, b in bong.items() if k != o}, suat=3); ds = vong_.tim(tt2, goc=[(o, t)], toi_da=2, khien_sat=.33)
    if not ds: return 0.0
    G = vong_.phu(l, o, r["suc"]); best = {}; seen = set(); tv = sum(d[3] for d in r["dich"]) / len(r["dich"])
    for v in ds:
        if v.day in seen: continue
        seen.add(v.day); U = v.vung; bb = 1 << o
        for i in v.day: bb |= 1 << i
        for e, p in P.items():
            if p > toi and U >> e & 1 and not bb >> e & 1:
                k = ket_tinh(l, bb, e, G, U, tv)
                if k > best.get(e, 0): best[e] = k
    return sum(P[e] * k for e, k in best.items())
def f_V(giay, **k):
    def f(r):
        P = dai(r, giay); tt = tt_cu(r); return {o: V_goc(r, o, P, tt, **k) + LB * .2 * b for o, b, y, c in r["uv"]}
    return f
if __name__ == "__main__":
    random.seed(2); R = pickle.load(open(sys.argv[1], "rb")); random.shuffle(R); R = R[:260]
    danh_gia(R, "o bot DA chon", f_that); danh_gia(R, "chon bua", f_bua); danh_gia(R, "biet truoc", f_tien); danh_gia(R, "2.5 gan", f_dai(2.5, "gan")); danh_gia(R, "V 2.5", f_V(2.5)); danh_gia(R, "V 1.5", f_V(1.5)); danh_gia(R, "V 0.8", f_V(.8))
    # dia hinh thuan: V voi dich rai deu quanh ban kinh
