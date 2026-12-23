"""HINH SVG cho slide "di theo ray" (tai_lieu/slide_nguon/di_ray_viet.py goi). Chi doc ban ghi lo 27, khong dung game, khong goi nao.
QUY UOC VE (23/12 ~13:05): moi toa do tren hinh = DIEM XEP O (x, y + 4) = mep tren cua than (tuyen.py tinh theo tam than: tru 7,5 px doc).
Moi o co BA duong: trai (cach ke cot 3 px), phai (3 px), duoi (cach ke hang duoi 7,5 px). Khong co duong o mep tren. Chi ve khi o ben kia di duoc."""
import sys, os, glob, json
sys.dont_write_bytecode = True
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../..")); _cu = os.getcwd()
sys.path[:0] = [R + "/nao_pro/do", R + "/do_dac/thu_nua_o/di_ray"]; os.chdir(R + "/nao_pro/do")
import canh, tuyen
os.chdir(_cu)
LEN = 7.5; TOC = 333.0
M = dict(o="#262C3A", ke="#4A5468", tuong="#6E7689", thung="#A9743A", doc="#4FA3E8", ngang="#D77BE0", xanh="#7AE681", cam="#FF9F3F", vang="#FFD54A", do="#FF6B5E", trang="#F2F5FA", mo="#A9B3C6", nen="#1A1F2B", bom="#3D7BE0", bomdich="#8B46C8", chay="#C9443C")
_C = {}
def tran(t):
    if t not in _C: _C[t] = canh.Canh(glob.glob(R + "/do_dac/ban_ghi/20261223_%s_pro.jsonl.gz" % t)[0])
    return _C[t]
def doan(t, g0, g1): return tuyen.Doan(tran(t), g0, g1)
P_ = lambda x, y: (x, y - LEN)                       # tam than -> diem xep o

class Hinh:
    """khung cot c0..c0+n-1, hang r0..r0+m-1, p px hinh moi o"""
    def __init__(s, c0, r0, n, m, p): s.c0, s.r0, s.n, s.m, s.p = c0, r0, n, m, p; s.q = p / 40.0; s.L = []; s.W, s.H = n * p, m * p
    def X(s, x, y): return round((x - s.c0 * 40) * s.q, 2), round((y - s.r0 * 40) * s.q, 2)
    def them(s, z): s.L.append(z)
    def hcn(s, x, y, w, h, mau, duc=1, vien=None, day=2, dut="", bo=0): a, b = s.X(x, y); s.them('<rect x="%s" y="%s" width="%.2f" height="%.2f" rx="%s" fill="%s" fill-opacity="%s" %s/>' % (a, b, w * s.q, h * s.q, bo, mau, duc, 'stroke="%s" stroke-width="%s" %s' % (vien, day, 'stroke-dasharray="%s"' % dut if dut else "") if vien else ""))
    def chu(s, t, x, y, co=22, mau=None, dam=700, neo="middle"): a, b = s.X(x, y); s.them('<text x="%s" y="%.2f" font-size="%s" font-weight="%s" fill="%s" text-anchor="%s">%s</text>' % (a, b + co * .35, co, dam, mau or M["trang"], neo, t))
    def net(s, D, mau, day=3, dut="", duc=1): s.them('<polyline points="%s" fill="none" stroke="%s" stroke-width="%s" stroke-opacity="%s" stroke-linejoin="round" stroke-linecap="%s" %s/>' % (" ".join("%s,%s" % s.X(*d) for d in D), mau, day, duc, "butt" if dut else "round", 'stroke-dasharray="%s"' % dut if dut else ""))
    def cham(s, x, y, r, mau, vien=None, day=2, chu=None, co=18, mc="#141822"):
        a, b = s.X(x, y); s.them('<circle cx="%s" cy="%s" r="%s" fill="%s" %s/>' % (a, b, r, mau, 'stroke="%s" stroke-width="%s"' % (vien, day) if vien else ""))
        if chu is not None: s.chu(str(chu), x, y, co, mc, 800)
    def mui(s, x, y, h, mau="#FFFFFF", r=10):
        a, b = s.X(x, y); g = {(1, 0): 0, (0, 1): 90, (-1, 0): 180, (0, -1): 270}[h]; s.them('<polygon points="%s,0 -%s,-%s -%s,%s" fill="%s" stroke="#141822" stroke-width="1.5" transform="translate(%s %s) rotate(%s)"/>' % (r, r * .7, r * .85, r * .7, r * .85, mau, a, b, g))
    def san(s, D, i, duong=1.0, bom_con=True, chay=True, day=2.5, dich=True, tui=()):
        """nen: o, tuong, thung, bom, tia, ba duong moi o. duong = do dam cua cac duong (0 = khong ve)"""
        v = D.V[i]; f = D.san(i)[0]; bom = {(b[1], b[2]) for b in v["bong"]}
        for r in range(s.r0, s.r0 + s.m):
            for c in range(s.c0, s.c0 + s.n):
                if not (0 <= c < 15 and 0 <= r < 13): continue
                k = v["luoi"][r * 15 + c]; s.hcn(c * 40, r * 40, 40, 40, M["o"], 1, M["ke"], 1.5)
                if (c, r) in tui: s.hcn(c * 40, r * 40, 40, 40, *tui[(c, r)])
                if k == "1": s.hcn(c * 40 + 1.5, r * 40 + 1.5, 37, 37, M["tuong"], 1, "#8E96A8", 2, bo=4)
                if k == "2": s.hcn(c * 40 + 3, r * 40 + 3, 34, 34, M["thung"], 1, "#D39A58", 3, bo=4); s.net([(c * 40 + 4, r * 40 + 4), (c * 40 + 36, r * 40 + 36)], "#D39A58", 3); s.net([(c * 40 + 36, r * 40 + 4), (c * 40 + 4, r * 40 + 36)], "#D39A58", 3)
        if chay:
            for c, r in D.san(i)[1]:
                if s.trong(c, r): s.hcn(c * 40 + 4, r * 40 + 4, 32, 32, M["chay"], .62, bo=5)
        if duong:
            for c, r in f:
                if not s.trong(c, r): continue
                x, y = c * 40, r * 40
                if (c - 1, r) in f: s.net([(x + 3, y), (x + 3, y + 40)], M["doc"], day, duc=duong)
                if (c + 1, r) in f: s.net([(x + 37, y), (x + 37, y + 40)], M["doc"], day, duc=duong)
                if (c, r + 1) in f: s.net([(x, y + 32.5), (x + 40, y + 32.5)], M["ngang"], day, duc=duong)
        for b in v["bong"]:
            c, r = b[1], b[2]
            if s.trong(c, r): s.cham(c * 40 + 20, r * 40 + 20, 12.5 * s.q, M["bom"] if b[0] in D.C.minh else M["bomdich"], "#DCE6FF", 2.5, ("%.1f" % max(2.95 - (v["t"] - D.C.hien[b[0]]), 0)).replace(".", ",") if bom_con else None, max(13, 9.5 * s.q), "#FFFFFF")
        if dich:
            for n in v["nguoi"]:
                if n["minh"] or n.get("guc"): continue
                x, y = n["x2"], n["y2"] + 4
                if s.c0 * 40 + 8 < x < (s.c0 + s.n) * 40 - 8 and s.r0 * 40 + 8 < y < (s.r0 + s.m) * 40 - 8: s.cham(x, y, 11 * s.q, "#5A2530", M["do"], 3, "địch", max(11, 6.6 * s.q), "#FFD9D4")
    def trong(s, c, r): return s.c0 <= c < s.c0 + s.n and s.r0 <= r < s.r0 + s.m
    def than(s, x, y, mau, duc=.3, day=3, dut="", cham=True):
        """than nhan vat 32 x 15, (x, y) = diem xep o (mep tren, giua)"""
        s.hcn(x - 16, y, 32, 15, mau, duc, mau, day, dut, 2)
        if cham: s.cham(x, y, max(4, 1.1 * s.q), M["do"], "#FFFFFF", 1.5)
    def vet(s, V, K=None, day=7, mui=True, mau=None, min_mui=46, tranh=()):
        """V = [(x, y)] diem xep o; K[j] = True neu doan j nam tren duong"""
        s.net(V, "#10131B", day + 5); j = 0
        for j in range(1, len(V)):
            if V[j] != V[j - 1]: s.net(V[j - 1:j + 1], mau or (M["xanh"] if K is None or K[j - 1] else M["cam"]), day)
        if not mui: return
        Q = []
        for a, b in zip(V, V[1:]):
            dx, dy = b[0] - a[0], b[1] - a[1]
            if abs(dx) + abs(dy) < .05: continue
            h = ((1 if dx > 0 else -1), 0) if abs(dx) >= abs(dy) else (0, (1 if dy > 0 else -1))
            if Q and Q[-1][0] == h: Q[-1][2] = b
            else: Q.append([h, a, b])
        for h, a, b in Q:
            if (abs(b[0] - a[0]) + abs(b[1] - a[1])) * s.q >= min_mui:
                kc = lambda z: min([((z[0] - t[0]) ** 2 + (z[1] - t[1]) ** 2) ** .5 for t in tranh] + [14]); o = max(((a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u) for u in (.5, .4, .62, .28, .74)), key=kc); s.mui(*o, h, r=day * 1.35)
    def svg(s, them=""): return '<svg xmlns="http://www.w3.org/2000/svg" width="%.0f" height="%.0f" viewBox="0 0 %.0f %.0f" style="display:block;border-radius:8px;overflow:hidden" font-family="\'Be Vietnam Pro\',Arial,sans-serif" %s>%s</svg>' % (s.W, s.H, s.W, s.H, them, "".join(s.L))

def len_ray(V, bom=()):
    """tuyen cua tuyen.py (tam than, x tren duong ke) -> diem xep o, moi quang DOC nam tren duong trai / phai cua o. bom = [(x, y tam than, cot bom)]: quang do phai o ben cot do.
    Quay lai tren cung mot duong ke: doi ben; con lai: ben gan phia vua toi."""
    Q = [V[0]]
    for v in V[1:]:
        if v != Q[-1]: Q.append(v)
    G = [Q[0]]
    for a, b, c in zip(Q, Q[1:], Q[2:]):
        u, w = (b[0] - a[0], b[1] - a[1]), (c[0] - b[0], c[1] - b[1])
        if (u[0] > 0) - (u[0] < 0) != (w[0] > 0) - (w[0] < 0) or (u[1] > 0) - (u[1] < 0) != (w[1] > 0) - (w[1] < 0): G.append(b)
    G.append(Q[-1]); L = []; ben = None; truoc = None; kq = []
    for k, (a, b) in enumerate(zip(G, G[1:])):
        if a[0] == b[0] and a[0] % 40 == 0:
            e = None
            for x, y, c in bom:
                if x == a[0] and min(a[1], b[1]) - .1 <= y <= max(a[1], b[1]) + .1: e = 3 if c * 40 >= x else -3
            if e is None: e = -truoc[1] if truoc and truoc[0] == a[0] else (-3 if k and G[k - 1][0] < a[0] else 3)
            truoc = (a[0], e); L.append(((a[0] + e, a[1]), (b[0] + e, b[1])))
        else: L.append((a, b)); truoc = truoc if a[0] == b[0] else None
    for k, (a, b) in enumerate(L):
        if a[0] != b[0]:                                                    # quang NGANG: hai dau noi vao quang doc ke ben
            if k: a = (L[k - 1][1][0], a[1])
            if k + 1 < len(L): b = (L[k + 1][0][0], b[1])
        kq += [P_(*a), P_(*b)]
    return kq, [P_(*g) for g in G]

def hai_khung(so_, p=96):
    """doan 2 / 3: tra (svg trai, svg phai, so trai, so phai, giay cho, [cho re bi chan])"""
    t_, g0, g1, doi = {"2": ("095952", 84.1, 86.5, {6: (440, 330)}), "3": ("100621", 114.1, 116.5, {5: (480, 285)})}[so_]
    D = doan(t_, g0, g1); g0 = D.V[0]["gio"]; moc, _ = tuyen.lay_moc(D, json.load(open(R + "/do_dac/thu_nua_o/di_ray/dich%s.json" % so_)), g0, g1); RAY, ghi, diem = tuyen.tim(D, moc, doi); a, b = D.i(moc[0][0]), D.i(moc[-1][0])
    THAT = [(D.t[i], *D.M[i]) for i in range(a, b + 1)]; R0 = [(RAY[0][0] - 1e-3, *moc[0][1])] + RAY; S1, S2 = tuyen.so(D, THAT), tuyen.so(D, R0); cho = sum(z[1:] == w[1:] for z, w in zip(R0, R0[1:])) * tuyen.DT
    N, Hv = 9, 7; mx = (min(q[0] for q in D.M) + max(q[0] for q in D.M)) / 2; my = (min(q[1] for q in D.M) + max(q[1] for q in D.M)) / 2 - tuyen.THAN; c0 = int(min(max(round(mx / 40 - N / 2), 0), 15 - N)); r0 = int(min(max(round(my / 40 - Hv / 2), 0), 13 - Hv))
    cuoi = D.i(moc[-1][0]); H1, H2 = Hinh(c0, r0, N, Hv, p), Hinh(c0, r0, N, Hv, p)
    for h in (H1, H2): h.san(D, cuoi, .8, day=2)
    tr = [P_(*m[1]) for m in moc]; H1.vet([P_(*v[1:]) for v in THAT], S1[3], 6, tranh=tr)
    bom = [(d[0][0], d[0][1], m[3][0]) for m, d in zip(moc, diem) if m[2] == "bom"]; V, _ = len_ray([v[1:] for v in RAY], bom); d0 = P_(*moc[0][1]); H2.net([d0, V[0]], "#10131B", 11); H2.net([d0, V[0]], M["cam"], 6)
    def ve(d):                                                              # moc tren hinh: diem gan nhat cua tuyen
        d = P_(*d); L = []
        for u, w in zip(V, V[1:]):
            x = min(max(d[0], min(u[0], w[0])), max(u[0], w[0])); y = min(max(d[1], min(u[1], w[1])), max(u[1], w[1])); L.append(((x - d[0]) ** 2 + (y - d[1]) ** 2, x, y))
        return min(L)[1:]
    tp = [ve(d[0]) for d in diem]; H2.vet(V, None, 6, tranh=tp)
    chan = []; U = [v for k, v in enumerate(RAY) if k == 0 or v[1:] != RAY[k - 1][1:]]
    for u, v, w in zip(U, U[1:], U[2:]):
        if v[1] % 40 == 0 and v[2] % 40 == 0 and (v[1] - u[1]) * (w[1] - v[1]) + (v[2] - u[2]) * (w[2] - v[2]) == 0:
            gx, gy = int(v[1] // 40), int(v[2] // 40); f = D.san(D.i(v[0]))[0]
            if any(o not in f for o in ((gx - 1, gy - 1), (gx, gy - 1), (gx - 1, gy), (gx, gy))): chan.append((v[1], v[2]))
    for x, y in chan: H2.them('<circle cx="%s" cy="%s" r="25" fill="none" stroke="%s" stroke-width="4" stroke-dasharray="7 5"/>' % (*H2.X(*P_(x, y)), M["vang"]))
    for h, T in ((H1, tr), (H2, tp)):
        for j, (m, d) in enumerate(zip(moc, T)): h.cham(*d, 13, M["vang"] if m[2] == "bom" else M["trang"], "#141822", 2, j + 1, 16)
    return H1.svg(), H2.svg(), S1, S2, cho, chan
