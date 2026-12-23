"""Tuyen MINH HOA theo ray cho mot doan tran that (khong goi nao moi). Dung boi ve.py.
Moi toa do o day la TAM THAN = (x, y + 11,5). Duong ke: x = 40c, y = 40r. Luoi 5 px, mot buoc 5 px = 0,015 s (333 px/s, toc giua do o lo 27)."""
import bisect, collections
THAN = 11.5; B = 5; TOC = 333.0; DT = B / TOC; RONG = 5.0      # RONG: coi la "tren duong" khi tam than cach duong ke <= 5 px
NGUONG = 250.0                                                # px2 chong len o chay; game dinh tu 316 (SO_DO muc L), chua le
GIU = .1                                                      # dich moi phai giu >= 0,1 s moi tinh la moc

class Doan:
    def __init__(s, C, g0, g1):
        s.C = C; s.V = [v for v in C.S if g0 - .05 <= v["gio"] <= g1 + .05 and any(n["minh"] for n in v["nguoi"])]; s.t = [v["t"] for v in s.V]; s.lech = s.V[0]["gio"] - s.t[0]
        s.M = [next((n["x"], n["y"] + THAN) for n in v["nguoi"] if n["minh"]) for v in s.V]; s.O = [None] * len(s.V)
    def i(s, t): return min(max(bisect.bisect_right(s.t, t) - 1, 0), len(s.V) - 1)
    def san(s, i):
        """(tap o di duoc, tap o dang chay) o mau i"""
        if s.O[i] is None:
            v = s.V[i]; bom = {(b[1], b[2]) for b in v["bong"]}; s.O[i] = ({(k % 15, k // 15) for k, z in enumerate(v["luoi"]) if z == "0"} - bom, {(z[0], z[1]) for z in v["tia"] if z[2] > 0})
        return s.O[i]
    def canh_o(s, x, y):
        """diem nam trong long mot canh -> hai o hai ben"""
        if x % 40 == 0 and y % 40: c, r = int(x // 40), int(y // 40); return (c - 1, r), (c, r)
        if y % 40 == 0 and x % 40: c, r = int(x // 40), int(y // 40); return (c, r - 1), (c, r)
    def dung_duoc(s, x, y, i): z = s.canh_o(x, y); return bool(z) and z[0] in s.san(i)[0] and z[1] in s.san(i)[0]

def chong(x, y, chay):
    S = 0.
    for c, r in chay: S += max(0., min(x + 16, c * 40 + 40) - max(x - 16, c * 40)) * max(0., min(y + 7.5, r * 40 + 40) - max(y - 7.5, r * 40))
    return S

def lay_moc(D, dich, g0, g1):
    """moc = dau, cuoi, moi Space, moi lan dich nao doi qua 1 o va giu >= GIU. -> ([(t, (x, y) that, ten, o bom | None)], so lan doi tho)"""
    kc = lambda a, b: abs(a % 15 - b % 15) + abs(a // 15 - b // 15); N = [n for n in dich if n["dich"] is not None and g0 - .1 <= n["gio"] <= g1]; ref = N[0]["dich"]; tho = 0; R = []; truoc = ref
    for k, n in enumerate(N):
        if n["gio"] >= g0 and kc(n["dich"], truoc) > 1: tho += 1
        truoc = n["dich"]
        if kc(n["dich"], ref) <= 1: continue
        sau = [m for m in N[k:] if m["t"] <= n["t"] + GIU]
        if N[-1]["t"] - n["t"] >= GIU and all(kc(m["dich"], n["dich"]) <= 1 for m in sau):
            ref = n["dich"]
            if n["gio"] > g0: R.append((n["t"], "dich", (ref % 15, ref // 15)))
    a, b = g0 - D.lech, g1 - D.lech
    R += [(t, "bom", (o % 15, o // 15) if isinstance(o, int) else tuple(o)) for t, o in D.C.lenh if a <= t <= b] + [(a, "dau", None), (b, "cuoi", None)]; R.sort(key=lambda z: z[0])
    R = [z for z in R if z[1] != "dich" or not any(w is not z and w[1] != "dich" and abs(w[0] - z[0]) < GIU for w in R)]      # doi dich sat (< 0,1 s) cho tha bom / dau / cuoi: gop vao moc do
    return [(t, D.M[D.i(t)], ten, o) for t, ten, o in R], tho

def keo(D, p, t, o_bom=None):
    """keo mot diem that ve diem luoi tren duong gan nhat, canh dung duoc o luc t (moc bom: canh phai ke o bom)"""
    i = D.i(t); x0, y0 = p; L = []
    for x in range(int(x0 // B) * B - 45, int(x0) + 50, B):
        for y in range(int(y0 // B) * B - 45, int(y0) + 50, B):
            if (x % 40 and y % 40) or not (0 < x < 600 and 0 < y < 520): continue
            if D.canh_o(x, y): ok = D.dung_duoc(x, y, i) and (o_bom is None or o_bom in D.canh_o(x, y))
            else: ok = o_bom is None and any(D.dung_duoc(x + a, y + b, i) for a, b in ((B, 0), (-B, 0), (0, B), (0, -B)))
            if ok: L.append((((x - x0) ** 2 + (y - y0) ** 2) ** .5, x, y))
    d, x, y = min(L); return (x, y), d

H = ((1, 0), (-1, 0), (0, 1), (0, -1))
def tim(D, moc, doi=None):
    """DP theo lop gio: toi moc som nhat co the (khong truoc gio moc that), trong do ngan nhat, roi it re nhat. -> (vet [(t, x, y)], ghi chu)"""
    diem = [keo(D, p, t, o if ten == "bom" else None) for t, p, ten, o in moc]
    for k, q in (doi or {}).items(): diem[k] = (q, ((q[0] - moc[k][1][0]) ** 2 + (q[1] - moc[k][1][1]) ** 2) ** .5)
    t = moc[0][0]; vet = [(t, *diem[0][0])]; h = None; ghi = []; rieng = None
    for k in range(1, len(moc)):
        dich, (tm, _, ten, o) = diem[k][0], moc[k]; T = {(*diem[k - 1][0], h): (0, 0, None)}; lop = [T]; tt = t; xong = None
        for _ in range(400):
            z = [(v[:2], q) for q, v in T.items() if q[:2] == dich]
            if z and tt >= tm - DT / 2: xong = min(z, key=lambda e: e[0])[1]; break
            i = D.i(tt); i2 = D.i(tt + DT); T2 = {}
            for (x, y, g), (dai, re, _) in T.items():
                for g2, (a, b) in ((g, (0, 0)), *enumerate(H)):
                    x2, y2 = x + a * B, y + b * B; dg = (a or b) and g is not None and g2 != g
                    if a or b:
                        nut = x % 40 == 0 and y % 40 == 0
                        if (x % 40 and b) or (y % 40 and a): continue                              # chi re o giao diem
                        if dg and not nut and dai: continue                                       # quay dau giua duong: chi o moc
                        g_ = (x + a * 2.5, y + b * 2.5)
                        if not D.dung_duoc(*g_, i2) and not (rieng and rieng[0] in D.canh_o(*g_) and tt < rieng[1] + .3): continue
                    if chong(x2, y2, D.san(i2)[1]) >= NGUONG: continue
                    q = (x2, y2, g2); v = (dai + (B if a or b else 0), re + bool(dg), (x, y, g))
                    if q not in T2 or v[:2] < T2[q][:2]: T2[q] = v
            T = T2; lop.append(T); tt += DT
            if not T: break
        if xong is None: ghi.append("KHONG TIM DUOC duong an toan toi moc %d (gio %.2f)" % (k, tm + D.lech)); return vet, ghi, diem
        q = xong; L = []
        for n in range(len(lop) - 1, 0, -1): L.append((t + n * DT, q[0], q[1])); q = lop[n][q][2]
        vet += L[::-1]; t = tt; h = xong[2]
        cho = sum(a[1:] == b[1:] for a, b in zip([(0, *diem[k - 1][0])] + L[::-1], L[::-1])) * DT; ghi.append("moc %d %s: di %d px, re %d, toi gio %.2f (that %.2f), cho %.2f s, keo lech %.1f px" % (k, ten, *lop[-1][xong][:2], tt + D.lech, tm + D.lech, cho, diem[k][1]))
        if ten == "bom": rieng = (o, tt)
    return vet, ghi, diem

def so(D, V):
    """V = [(t, x, y)] -> (quang duong px, so lan doi huong, % quang duong tren duong nang cao, [mau tung khuc: True = tren duong])
    tren duong = chay DOC trong 5 px quanh duong ke doc, hoac chay NGANG trong 5 px quanh duong ke ngang, hai o hai ben deu di duoc luc do"""
    dai = tren = 0.; h = None; doi = 0; K = []
    for (t, x, y), (t2, x2, y2) in zip(V, V[1:]):
        dx, dy = x2 - x, y2 - y; d = abs(dx) + abs(dy); i = D.i(t2); mx, my = (x + x2) / 2, (y + y2) / 2; ok = False
        if d < .05: K.append(K[-1] if K else None); continue
        if max(abs(dx), abs(dy)) >= .5:
            g = ("x", dx > 0) if abs(dx) >= abs(dy) else ("y", dy > 0)
            if h and g != h: doi += 1
            h = g
        for truc, a, q in (("y", abs(dy), mx), ("x", abs(dx), my)):
            ke = round(q / 40) * 40; p = (ke, my) if truc == "y" else (mx, ke)
            if a and abs(q - ke) <= RONG:
                if p[truc == "y"] % 40 == 0: p = (p[0] + (truc == "x") * .1, p[1] + (truc == "y") * .1)
                z = D.canh_o(*p); f = D.san(i)[0]
                if z and (z[0] in f or z[0] in {(b[1], b[2]) for b in D.V[i]["bong"] if b[0] in D.C.minh and D.V[i]["t"] - D.C.hien[b[0]] < .3}) and (z[1] in f or z[1] in {(b[1], b[2]) for b in D.V[i]["bong"] if b[0] in D.C.minh and D.V[i]["t"] - D.C.hien[b[0]] < .3}): tren += a; ok = ok or a >= d / 2
        dai += d; K.append(ok)
    return dai, doi, 100 * tren / max(dai, 1e-9), K
