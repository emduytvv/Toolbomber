"""thử các cách chấm ô thả gốc.  python goc_thu.py DL.pkl"""
import sys, pickle, random, time; from ban_cham import *; from goc_dl import *
def phu_m(l, o, s): return vong_.phu(l, o, min(s, 14))
def dai(r, giay):
    """phân bố dài hạn từng địch (lan truyền theo từng bước 40 px, trạng thái ô + hướng) -> {ô: tổng xác suất x trọng số}"""
    l = r["luoi"]; ob = {b[0] for b in r["bom"]}; re_, qu, du, w, yen = vong_.DI; T = {}
    for id_, x, y, v, h in r["dich"]:
        g = r["gia"].get(id_, 1.0); st = {(o_cua(x, y), h): 1.0}; n = int(round(giay * v / 40 * HS))
        for _ in range(n):
            mo = {}
            for (o, h0), p in st.items():
                ds = [(a, j, 1.0 if a == h0 else qu if h0 is not None and a == h0 ^ 1 else re_) for a, j in BEN[o] if l[j] == "0"]; s = du + sum(z[2] for z in ds); mo[o, None] = mo.get((o, None), 0) + p * du / s
                for a, j, k in ds: mo[j, a] = mo.get((j, a), 0) + p * k / s
            st = {k: p for k, p in mo.items() if p > 1e-4}
        for (o, _), p in st.items(): T[o] = T.get(o, 0) + p * g
    return T
HS = .8
def danh_gia(R, ten, f, chon=None):
    """chọn ô điểm cao nhất (trừ nhẹ theo bước đi) -> Y trung bình, tỉ lệ ô chọn có Y >= 0,08"""
    tot = []; co = 0; dt = 0
    for r in R:
        t0 = time.perf_counter(); d = f(r); dt += time.perf_counter() - t0
        if not d: continue
        o = max(d, key=d.get); y = next((y for a, b, y, c in r["uv"] if a == o), 0); tot.append(y)
    print(f"{ten:44s} n {len(tot)} Y {sum(tot)/len(tot):.3f}  co loi ich {100*sum(y>=.08 for y in tot)/len(tot):.0f}%  Y>=.3 {100*sum(y>=.3 for y in tot)/len(tot):.0f}%  ms {1e3*dt/len(R):.1f}", flush=True)
LB = -.02
def f_that(r): return {r["o"]: 1.0} if any(o == r["o"] for o, *_ in r["uv"]) else {}
def f_bua(r): return {o: random.random() for o, b, y, c in r["uv"]}
def f_tien(r): return {o: y for o, b, y, c in r["uv"]}
def f_gan(r): return {o: -min(abs(x / 40 - .5 - o % 15) + abs(y_ / 40 - .5 - o // 15) for _, x, y_, _, _ in r["dich"]) for o, *_ in r["uv"]}
def gan_(r, k, dk=0):                                    # số ô đứng được quanh mỗi ô trong k bước
    if dk == 0: return None
def khoang_trong(l, o, k=3): return len(buoc(l, [o], k))
def f_dai(giay, kieu):
    def f(r):
        P = dai(r, giay); l = r["luoi"]; ra = {}; mo = {}
        for o, b, y, c in r["uv"]:
            m = phu_m(l, o, r["suc"]); s = 0.0
            for i, p in P.items():
                if kieu == "vung": s += p * (m >> i & 1)
                elif kieu == "gan": s += p / (1 + abs(i % 15 - o % 15) + abs(i // 15 - o // 15))
                elif kieu == "hep":
                    if i not in mo: mo[i] = 1 / khoang_trong(l, i, 2)
                    s += p * mo[i] * ((m >> i & 1) + .5 * any(m >> j & 1 for _, j in BEN[i]))
            ra[o] = s + LB * b
        return ra
    return f
if __name__ == "__main__":
    random.seed(2); R = pickle.load(open(sys.argv[1], "rb")); print(len(R), "luc mua"); danh_gia(R, "o bot DA chon", f_that); danh_gia(R, "chon bua", f_bua); danh_gia(R, "biet truoc tuong lai", f_tien); danh_gia(R, "gan dich nhat", f_gan)
    for g in (0.0, 1.0, 2.5):
        for k in ("vung", "gan", "hep"): danh_gia(R, f"phan bo sau {g}s, {k}", f_dai(g, k))
