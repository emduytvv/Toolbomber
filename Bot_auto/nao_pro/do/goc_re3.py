from goc_re2 import *
def f_ct(goc, he=1.6, tran=9, gm=0):
    g = f_re2(.3, b_=0)
    def f(r):
        d = g(r); return {o: min(d[o] * he, tran) / (b * 40 / r["v"] + goc) for o, b, y, c in r["uv"]}
    return f
def bc(R, ten, f):
    tot = 0; di = 0; n = 0
    for r in R:
        d = f(r); o = max(d, key=d.get); b, y = next((b, y) for a, b, y, c in r["uv"] if a == o); tot += y; di += b * 40 / r["v"]; n += 1
    print(f"{ten:34s} Y {tot/n:.3f} giay di toi {di/n:.2f}  Y/(di+0,5) {tot/(di+.5*n):.3f}")
if __name__ == "__main__":
    R = pickle.load(open(sys.argv[1], "rb")); bc(R, "bot da chon", lambda r: f_that(r) or f_bua(r))
    for goc in (.3, .6, 1.0, 1.5, 2.5, 5): bc(R, f"cong thuc goc={goc}", f_ct(goc))
    bc(R, "goc=.6 tran 1.5 he 2", f_ct(.6, 2, 1.5)); bc(R, "khong phat", f_re2(.3, b_=0))
