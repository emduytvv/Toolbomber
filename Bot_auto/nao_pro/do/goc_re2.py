from goc_re import *
def f_re2(lay=0.0, **k):
    g = f_re(**k)
    def f(r):
        d = g(r); t = r["now"]
        for o, b, y, c in r["uv"]:
            no = t + b * 40 / r["v"] + .085 + NO
            if any(t + b * 40 / r["v"] < z[2] < no - .2 and phu_m(r["luoi"], z[0], z[1]) >> o & 1 for z in r["bom"]): d[o] = d[o] * lay if d[o] > 0 else d[o]
        return d
    return f
if __name__ == "__main__":
    R = pickle.load(open(sys.argv[1], "rb")); danh_gia(R, "bang 2.5", f_re(2.5)); 
    for l in (.6, .3, 0): danh_gia(R, f"+ trong vung bom truoc x{l}", f_re2(l))
    f = f_re2(.3); X = []; X2 = []
    for r in R:
        d = f(r); ys = {a: y for a, b, y, c in r["uv"]}; o = max(d, key=d.get); X.append((d[o], ys[o])); X2 += [(d[a], ys[a]) for a in random.sample(list(ys), min(4, len(ys)))]
        
    for ten, Z in (("o CHON tot nhat", X), ("o bat ky", X2)):
        Z.sort(); n = len(Z); print(ten, " ".join(f"[{Z[k*n//8][0]:.2f}] {sum(z[1] for z in Z[k*n//8:(k+1)*n//8])/(n//8):.2f}" for k in range(8)))
