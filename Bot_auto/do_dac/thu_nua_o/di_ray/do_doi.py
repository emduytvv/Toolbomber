"""CACH DOI tren ban ngau nhien (--tha: bot tu tha bom, co luat 25 px): do_doi.py DAU CUOI [--goc CAY]
nhip doi = LaiRay.cho khac None (doi_tia | o_dich) hoac ly_dung. In: % nhip doi dung yen (+-40 ms khong dich qua 1 px), % nhip doi o GIUA O (khong o tren vach nao trong khi o co vach), so dot LAC (dao chieu A-B-A trong 0,5 s ma ca dot nam trong 20 px), dinh"""
import sys, os, collections
G = sys.argv[sys.argv.index("--goc") + 1] if "--goc" in sys.argv else None; D = os.path.dirname(os.path.abspath(__file__)); d, c = int(sys.argv[1]), int(sys.argv[2])
sys.argv = ["x", "--tha"] + (["--goc", G] if G else []); sys.path.insert(0, D)
import thu_ngau_nhien as T, ray, lai_ray
C = collections.Counter(); W = [None]; Q = []; VD = []; g0 = ray.TheoRay.nhip; g1 = lai_ray.LaiRay.nhip
def gan(m, o, x, y):
    """(phim, diem tren vach, truc cua vach) cua cac vach dung duoc trong o"""
    ra = []
    for n in ray._DAY[o]:
        if ray.NO <= n < ray._G and m.co(n) in (1, 2):
            q = (ray.VT[n][0], y) if n < ray._N else (x, ray.VT[n][1]); d = (q[0] - x, q[1] - y)
            if abs(d[0]) + abs(d[1]) > 1: ra.append(((0 if d[0] > 0 else 1) if abs(d[0]) > abs(d[1]) else 2 if d[1] > 0 else 3, q, 1 if n < ray._N else 0))
    return ra
def n0(self, m, x, y, *a, **k): t = g0(self, m, x, y, *a, **k); W[0] = m; return t
def n1(self, t, x, y, giu, now, v):
    h = g1(self, t, x, y, giu, now, v); m = W[0]; doi = getattr(self, "cho", None) is not None or getattr(self, "ly_dung", None) is not None
    o = int((y + 4) // 40) * ray.COT + int(x // 40); vach = min([abs(ray.VT[n][0] - x) if n < ray._N else abs(ray.VT[n][1] - y) for n in ray._DAY[o] if ray.NO <= n < ray._G and m.co(n) in (1, 2)], default=0.)
    Q.append((now, x, y, h, doi, vach > 5.0, getattr(self, "cho", None), getattr(self, "ly_dung", None), vach > 5.0 and t is not None and any(m.vet(x, y, g, 8., m.the_gioi(now)[0])[-1] != (x, y) and any(max(abs(u - x), abs(w - y)) > 4 for u, w in m.vet(*q, a, 12., m.the_gioi(now)[0])[-1:]) and m.vung_yen([(x, y), q], 1, now, now + .3) for g, q, tr in gan(m, o, x, y) for a in (2 * tr, 2 * tr + 1)))); return h
ray.TheoRay.nhip = n0; lai_ray.LaiRay.nhip = n1
for s in range(d, c):
    Q.clear(); hit, _, _ = T.chay(s, bd=.056, kt=.03); C["dinh"] += bool(hit); hg = []; cuoi = -9.
    for k, (t, x, y, h, doi, giua, cho, ly, tranh) in enumerate(Q[:-1]):
        dt = Q[k + 1][0] - t; C["giay"] += dt; q = Q[max(k - 6, 0):k + 7]
        dung = all(abs(a[1] - x) + abs(a[2] - y) <= 1. for a in q if abs(a[0] - t) <= .04); C["dung yen"] += dt * dung
        if doi: C["doi"] += dt; C["doi: dung yen"] += dt * dung; C["doi: giua o"] += dt * giua; C["doi: giua o ma co vach yen toi duoc"] += dt * tranh; C["doi: ly " + str(ly or cho)] += dt
        dx, dy = Q[k + 1][1] - x, Q[k + 1][2] - y; g = None if abs(dx) + abs(dy) < .3 else (0 if dx > 0 else 1) if abs(dx) > abs(dy) else (2 if dy > 0 else 3)
        if g is not None and (not hg or hg[-1][1] != g): hg.append((t, g, x, y))
        if len(hg) > 2 and hg[-1][0] == t and hg[-1][1] == hg[-3][1] == hg[-2][1] ^ 1 and t - hg[-3][0] <= .5 and max(max(abs(a[2] - b[2]), abs(a[3] - b[3])) for a in hg[-3:] for b in hg[-3:]) <= 20.:
            C["lan lac"] += 1
            if t - cuoi > .3: C["dot lac"] += 1; VD.append((s, round(t, 2), round(x), round(y), cho))
            else: C["giay lac"] += t - cuoi
            cuoi = t
g = C["giay"]; w = C["doi"] or 1
print("%s canh %d-%d: %.0f giay, dinh %d canh | dung yen %.2f %% | doi %.1f %% thoi gian: dung yen %.1f %% cua no, giua o %.1f %% (trong do co vach yen toi duoc: %.1f %%) | lac: %d dot, %.1f giay, %d lan dao" % (G or "", d, c, g, C["dinh"], 100 * C["dung yen"] / g, 100 * w / g, 100 * C["doi: dung yen"] / w, 100 * C["doi: giua o"] / w, 100 * C["doi: giua o ma co vach yen toi duoc"] / w, C["dot lac"], C["giay lac"], C["lan lac"]), {k[7:]: "%.0f%%" % (100 * v / w) for k, v in C.items() if k.startswith("doi: ly")}, VD[:6])
