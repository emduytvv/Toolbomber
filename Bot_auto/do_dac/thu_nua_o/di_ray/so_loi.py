"""BANG CHUNG loi C = ban Python: moi lan Mang.tim_dan duoc goi thi chay CA HAI ban tren cung san, so tung bit (tuyen: nut, x, y, gio toi, gio roi, huong; cho, goc, bac, kd; so nut mo; so lan nhuong; moi_nut).
    so_loi.py ban GOC DAU CUOI "bd=.056 kt=.03" [--thung]    ban thu ngau nhien
    so_loi.py san GOC SO SAN.pkl..                            san tran that + san thu (bom gia, gap, now tuong lai, thung sap vo)
    so_loi.py canh THU_MUC_NAO TRAN                          canh tran that qua nao (canh.py)"""
import sys, os, collections
kieu, G = sys.argv[1:3]; G = os.path.abspath(G); G = G + "/Bot_auto" if kieu == "canh" else G; sys.path[:0] = [G + "/nao_pro", G + "/do_dac/thu_nua_o/di_ray"]; sys.dont_write_bytecode = True
import ray, ray_loi
L = ray.LOI_C; assert L is not None, ray_loi.LY_DO
C = collections.Counter(); VD = []; goc = ray.Mang.tim_dan; T = [0]; tim0 = ray_loi.tim
def tim1(*a, **k):
    z = yield from tim0(*a, **k); C["loi C tra ve cho Python (het bo nho tam)"] += z == "loi"; return z
ray_loi.tim = tim1
def chep(z): return ("T", z.bac, z.kd, z.cho, z.goc, z.bi, [(p.n, p.x, p.y, p.den, p.roi, p.h) for p in z.d]) if isinstance(z, ray.Tuyen) else repr(z)
def het(g):
    n = 0
    while True:
        try: next(g); n += 1
        except StopIteration as e: return e.value, n
def tim_dan(self, *a, **k):
    if T[0]: return (yield from goc(self, *a, **k))
    T[0] = 1; mn = k.get("moi_nut"); n0 = self.nut; kp = dict(k)
    try:
        if mn is not None: kp["moi_nut"] = dict(mn)
        ray.LOI_C = None; zp, np_ = het(goc(self, *a, **kp)); up = self.nut - n0; self.nut = n0
        ray.LOI_C = L; zc, nc = het(goc(self, *a, **k)); uc = self.nut - n0
    finally: T[0] = 0; ray.LOI_C = L
    C["lan tim"] += 1; C["  co tuyen" if isinstance(zc, ray.Tuyen) else "  DO" if zc is ray.DO else "  None / HET"] += 1; C["  san co thung sap vo / bom sap no"] += bool(self._de_vo); C["  san gap"] += bool(self.gap); C["  co bom duoi chan (san thu, vua tha)"] += bool(self.mien)
    if self._de_vo: C["  thung sap vo"] += any(self.vat[i] == 2 for i, _ in self._de_vo)
    if (chep(zc), nc, uc, kp.get("moi_nut")) != (chep(zp), np_, up, mn): C["KHAC"] += 1; luu(self, a, k, kp); VD.append((a, chep(zp), chep(zc), np_, nc, up, uc))
    for _ in range(nc): yield
    return zc
ray.Mang.tim_dan = tim_dan
HOP = []
def luu(m, a, k, kp):
    """cat canh khac nhau lai de dung lai: bien RA_KHAC = duong dan .pkl"""
    f = os.environ.get("RA_KHAC")
    if f: import pickle; HOP.append(({q: v for q, v in m.__dict__.items() if q in ("vat", "khoang", "mien", "_bom", "_de_vo", "now", "v", "tre_doi", "tre_dung", "phim_cu", "tru", "toc", "gap", "mo", "lua")}, a, {q: v for q, v in kp.items()})); pickle.dump(HOP, open(f, "wb"))
if kieu == "ban":
    d, c, kw = sys.argv[3:6]; sys.argv = ["x", d, c] + kw.split() + sys.argv[6:]
    import thu_ngau_nhien as t; kw = {k: float(v) for k, v in (z.split("=") for z in kw.split())}; kw["kmax"] = int(kw.get("kmax", 3))
    for s in range(int(d), int(c)): t.chay(s, **kw)
elif kieu == "san":
    n = int(sys.argv[3]); F = sys.argv[4:]; sys.argv = ["x"]; import kiem_api as ka
    for s, x, y, giu, cu, mien, vo, troi, hat in ka._nguon(n, 77, F): m = ray.Mang.tu_san(s, (), x, y, mien=mien, troi=troi, vo=vo); m.phim_cu = cu; ka._hoi(m, x, y, giu, hat); C["san gio tuong lai"] += troi == 0.
else:
    t = sys.argv[3]; os.environ.update(VA_VAT="1", RAY_BAT="1", RAY_VIEC="cho,mua", RAY_CUA="1"); os.chdir(G + "/nao_pro/do"); sys.path[:0] = [G + "/nao_pro/do"]; sys.argv = ["canh.py", t, "--buoc", "3", "--dai", "5"]
    import runpy; runpy.run_path("canh.py", run_name="__main__")
print(kieu, sys.argv[1:], dict(C), "KHAC", C["KHAC"], VD[:1])
