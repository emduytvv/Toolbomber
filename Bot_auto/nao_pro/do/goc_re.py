from goc_thu import *; import json, numpy as np
BG = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "goc_bang.json")))
re_, qu, du_, w_, yen = vong_.DI
_D = np.array([[next((j for g, j in BEN[i] if g == a), i) for a in range(4)] for i in range(195)])
class Luoi:
    """phần tính sẵn theo lưới: W[i, hướng tới, hướng đi], K[o] = giá trị từng ô địch với gốc ở o"""
    nho = {}
    def __new__(c, l):
        z = c.nho.get(l)
        if z is None:
            if len(c.nho) > 60: c.nho.clear()
            z = c.nho[l] = object.__new__(c); m = np.frombuffer(l.encode(), np.uint8) == 48; mo = np.zeros((195, 4), bool)
            for i in range(195):
                for g, j in BEN[i]: mo[i, g] = m[j]
            W = np.zeros((195, 5, 5)); W[:, :, 4] = du_
            for h in range(5):
                for a in range(4): W[:, h, a] = mo[:, a] * (1.0 if a == h else qu if h < 4 and a == h ^ 1 else re_)
            z.W = W / W.sum(2, keepdims=True); z.l = l; z.loi = mo.sum(1); z.m = m; z.K = {}
        return z
    def lan(z, ds, n):
        """ds = [(ô, hướng | None, trọng số)] -> tổng phân bố sau n bước 40 px"""
        p = np.zeros((195, 5))
        for o, h, g in ds: p[o, 4 if h is None else h] += g
        for _ in range(n):
            q = np.einsum("ih,iha->ia", p, z.W); p = np.zeros((195, 5)); p[:, 4] = q[:, 4]
            for a in range(4): np.add.at(p[:, a], _D[:, a], q[:, a])
        return p.sum(1)
    def gia(z, o, suc):
        k = z.K.get((o, suc))
        if k is None:
            G = vong_.phu(z.l, o, suc); v = np.zeros(195)
            for e in range(195):
                if z.m[e] and e != o:
                    d = abs(o % 15 - e % 15) + abs(o // 15 - e // 15)
                    if d <= 10: v[e] = BG[f"{G >> e & 1}{max(min(int(z.loi[e]), 4), 1)}"][min(d, 9) - 1]
            k = z.K[o, suc] = v
        return k
def f_re(giay=2.5, hs=.8, b_=LB * .2, mu=None):
    def f(r):
        z = Luoi(r["luoi"]); n = int(round(giay * sum(d[3] for d in r["dich"]) / len(r["dich"]) / 40 * hs)); p = z.lan([(o_cua(d[1], d[2]), d[4], r["gia"].get(d[0], 1)) for d in r["dich"]], n); return {o: float(p @ z.gia(o, min(r["suc"], 14))) + b_ * b for o, b, y, c in r["uv"]}
    return f
if __name__ == "__main__":
    random.seed(2); R = pickle.load(open(sys.argv[1], "rb")); print(len(R)); danh_gia(R, "o bot DA chon", f_that); danh_gia(R, "chon bua", f_bua); danh_gia(R, "2.5 gan", f_dai(2.5, "gan"))
    for g in (1.0, 1.75, 2.5, 3.2): danh_gia(R, f"bang {g}s", f_re(g))
    danh_gia(R, "bang 2.5 hs 1", f_re(2.5, 1.0)); danh_gia(R, "bang 2.5 hs .6", f_re(2.5, .6)); danh_gia(R, "bang 2.5, phat buoc .02", f_re(2.5, .8, -.02)); danh_gia(R, "bang 2.5 phat .05", f_re(2.5, .8, -.05))
