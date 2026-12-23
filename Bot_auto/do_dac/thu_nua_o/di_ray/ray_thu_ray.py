"""MAU THU tim duong tren mang ray (SIPP: nut x khe an toan), chay tren san that lo 27 (s_*.pkl do dump_san.py luu). Khong phai code nao.
Nut: D = giua canh DOC (ranh cot c|c+1, hang r), N = giua canh NGANG (ranh hang r|r+1, cot c), G = giao diem, O = giua o (chi de noi khi giao diem thieu o / diem dau).
Vung chay: D, N chi nguy khi CA HAI o cung chay; G nguy khi >= 3 / 4 o chay."""
import pickle, sys, os, time, collections, statistics as tk
from heapq import heappush, heappop
D_ = os.path.dirname(os.path.abspath(__file__)); C, H = 15, 13; NO = C * H; MAI = 1e18; INF = float('inf')
# chi so nut: 0..194 O; D: 195 + r*14 + c; N: 377 + r*15 + c; G: 557 + r*14 + c
iD = lambda c, r: 195 + r * 14 + c; iN = lambda c, r: 377 + r * 15 + c; iG = lambda c, r: 557 + r * 14 + c; TONG = 557 + 12 * 14
O4 = [None] * TONG; VT = [None] * TONG; KE = [[] for _ in range(TONG)]
for r in range(H):
    for c in range(C):
        O4[r * C + c] = (r * C + c,); VT[r * C + c] = (c * 40 + 20, r * 40 + 8.5)
        if c < 14: O4[iD(c, r)] = (r * C + c, r * C + c + 1); VT[iD(c, r)] = (c * 40 + 40, r * 40 + 8.5)
        if r < 12: O4[iN(c, r)] = (r * C + c, r * C + c + C); VT[iN(c, r)] = (c * 40 + 20, r * 40 + 28.5)
        if c < 14 and r < 12: i = r * C + c; O4[iG(c, r)] = (i, i + 1, i + C, i + C + 1); VT[iG(c, r)] = (c * 40 + 40, r * 40 + 28.5)
def noi(a, b):
    h = 0 if VT[b][0] > VT[a][0] else 1 if VT[b][0] < VT[a][0] else 2 if VT[b][1] > VT[a][1] else 3; KE[a].append((h, b)); KE[b].append((h ^ 1, a))
for r in range(H):
    for c in range(C):
        o = r * C + c
        if c < 14: noi(o, iD(c, r))
        if c > 0: noi(iD(c - 1, r), o)
        if r < 12: noi(o, iN(c, r))
        if r > 0: noi(iN(c, r - 1), o)
        if c < 14 and r < 12: noi(iD(c, r), iG(c, r)); noi(iG(c, r), iD(c, r + 1)); noi(iN(c, r), iG(c, r)); noi(iG(c, r), iN(c + 1, r))
_g = {}
def goc_(a, b):
    k = (a, b) if a < b else (b, a); z = _g.get(k)
    if z is None: z = _g[k] = next(w for _, w in KE[a] if w >= 557 and any(q == b for _, q in KE[w]))
    return z
def thang_(co, o, a):
    es = [w for _, w in KE[o]]; doi = next((w for w in es if w != a and (w < 377) == (a < 377)), None)
    if doi is None or not co[doi]: return False
    return not any(co[w] and co[goc_(a, w)] and co[goc_(doi, w)] for w in es if (w < 377) != (a < 377))
def giao(a, b):
    ra = []
    for x, y in a:
        for z, w in b:
            p, q = max(x, z), min(y, w)
            if p < q: ra.append((p, q))
    return ra
def gop(k):
    k.sort(); ra = []
    for a, b in k:
        if ra and a <= ra[-1][1] + .02: ra[-1] = (ra[-1][0], max(ra[-1][1], b))
        else: ra.append((a, b))
    return ra
class Ray:
    def __init__(self, s):
        self.s = s; kh = s['khoang']; self.v = s['v']; mo = [s['di'][i] and i not in s['bong'] for i in range(NO)]; self.mo = mo
        self.co = [all(mo[q] for q in O4[n]) for n in range(TONG)]; self.nho = {}; self.kh = kh
    def nguy(self, n):
        k = self.nho.get(n)
        if k is None:
            o = O4[n]; L = [self.kh[q] for q in o]
            if len(o) == 1: k = list(L[0])
            elif len(o) == 2: k = gop(giao(*L)) if L[0] and L[1] else []
            else:
                k = []
                if sum(map(bool, L)) >= 3:
                    a, b, c, d = L; ab, cd = giao(a, b), giao(c, d); k = gop(giao(ab, c) + giao(ab, d) + giao(cd, a) + giao(cd, b))
            self.nho[n] = k
        return k
    def sach_tu(self, n): k = self.nguy(n); return k[-1][1] if k else -MAI
    def tim(self, x, y, giu, phat_o=0.0, tre_re=0.0, dung=None):
        """-> {nut: (gio toi, cha, huong, so lan re)} theo (nut, khe). phat_o = giay cong khi qua giua o; tre_re = giay cong moi lan re"""
        s = self.s; v = self.v; now = s['now']; T = 20 / v; mien = {(b * C + a) for a in (int((x - 16) // 40), int((x + 16) // 40)) for b in (int((y + 4) // 40), int((y + 19) // 40)) if 0 <= a < C and 0 <= b < H}; du = .03; nut = {}; dong = []; co, mo = self.co, self.mo; c0 = min(max(int(x // 40), 0), 14); r0 = min(max(int((y + 4) // 40), 0), 12)
        def khe(n, t):
            for g, (a, b) in enumerate(self.nguy(n)):
                if t < a: return g, a
                if t <= b: return None, b
            return len(self.nguy(n)), INF
        def nap(n, g, t, gia, cha, h, re):
            k = (n, g); cu = nut.get(k)
            if cu is None or gia < cu[1] - 1e-9: nut[k] = (t, gia, cha, h, re); heappush(dong, (gia, n, g))
        o0 = r0 * C + c0; ds = [(n, h) for h, n in KE[o0]] + [(o0, None)]
        for n, h in list(ds):                                                       # giao diem quanh o
            if n >= 195: ds += [(m, h2) for h2, m in KE[n] if m >= 557]
        for n, h in {n: h for n, h in ds}.items():
            if not co[n] and not all(mo[z] or z in mien for z in O4[n]): continue
            p = VT[n]; q = abs(p[0] - x) + abs(p[1] - y); t = now + q / v; g, het = khe(n, t)
            dx, dy = p[0] - x, p[1] - y; h1 = (0 if dx > 0 else 1) if abs(dx) > abs(dy) else (2 if dy > 0 else 3)
            if g is not None: nap(n, g, t, t + (phat_o if n < 195 else 0) + (tre_re if min(abs(dx), abs(dy)) > 3 else 0), None, h1, 0)
        xong = set(); som = {}
        while dong:
            gia, n, g = heappop(dong)
            if (n, g) in xong: continue
            xong.add((n, g)); t, _, _, h0, re = nut[n, g]
            if n not in som: som[n] = (n, g)
            if dung and n in dung: return som
            K = self.nguy(n); het = K[g][0] if g < len(K) else INF
            for h, m in KE[n]:
                if not co[m]: continue
                if m < 195 or n < 195 and nut[n, g][2] is not None:
                    a9, o9 = (n, m) if m < 195 else (nut[n, g][2][0], n)      # canh vao, o giua
                    if m >= 195 and (m < 377) == (a9 < 377):                    # THANG qua giua o: chi khi hai ben deu khong vong duoc bang ray
                        if thang_(co, o9, a9): nap_ok = True
                        else: continue
                    elif m >= 195:
                        if co[goc_(a9, m)]: continue
                    elif not thang_(co, o9, a9) and not any((w < 377) != (a9 < 377) and co[w] and not co[goc_(a9, w)] for _, w in KE[m] if w != a9): continue
                elif 0:                                                   # vao giua o: chi de RE khi giao diem o goc do thieu o
                    continue_ = True
                    for h9, w in KE[m]:
                        if w != n and (w < 377) != (n < 377) and co[w] and not co[goc_(n, w)]: continue_ = False; break
                    if continue_: continue
                elif 0:                      # ra khoi giua o: chi sang canh vuong goc, dung goc bi thieu
                    tr_ = nut[n, g][2][0]
                    if (m < 377) == (tr_ < 377) or co[goc_(tr_, m)]: continue
                z1 = (.3 if n >= 557 else .88 if h > 1 else .75) * T; z2 = (.7 if m >= 557 else .12 if h > 1 else .25) * T
                Km = self.nguy(m); r_ = h0 is not None and h != h0; tr = tre_re if r_ else 0.
                for j in range(len(Km) + 1):
                    roi = t + tr
                    if j: roi = max(roi, Km[j - 1][1] - z2)
                    if roi + z1 + du > het: break
                    if roi > t + tr + 3.0: break
                    tt = roi + T
                    if j < len(Km) and tt + du >= Km[j][0]: continue
                    nap(m, j, tt, gia + (tt - t) + (phat_o if m < 195 else 0) , (n, g), h, re + r_)
                    if j == len(Km): break
        self.nut, self.som = nut, som; return som
    def duong(self, k):
        ra = []
        while k is not None: ra.append(k[0]); k = self.nut[k][2]
        return ra[::-1]
def gio_tha(R, d, khe0=False):
    """gio som nhat tha duoc bom vao o d tu ray: canh duoi (qua ranh cot 5 px), canh ben (vao tu duoi: ngay giao diem; tu tren: qua 10 px) + nhich 3 px -> (gio, khoa nut) | None"""
    c, r = d % C, d // C; L = []; som = R.som
    for n, k in ((iN(c, r) if r < 12 else 0, r < 12), (iD(c - 1, r) if c else 0, c > 0), (iD(c, r) if c < 14 else 0, c < 14)):
        if not k or n not in som: continue
        k = som[n]
        if khe0 and k[1]: continue
        t, _, cha, h, _ = R.nut[k]
        if cha is not None: t -= (15 if n >= 377 else (20 if h == 3 else 10 if h == 2 else 0)) / R.v
        L.append((t + (3 / R.v if n < 377 else 0), k))
    return min(L) if L else None
def q_(a, p): a = sorted(a); return a[min(int(p * len(a)), len(a) - 1)] if a else float('nan')
if __name__ == '__main__':
    NH = collections.defaultdict(list); tg2 = []; vd = []; tg = []; tre = []; K = collections.Counter(); px_o = []; re_ = []; thoat = []; sach_o = []; sach_r = []; dai = []; ca2 = collections.Counter()
    for t in sys.argv[1:]:
        N, W = pickle.load(open(f'{D_}/s_{t}.pkl', 'rb'))
        for s in N:
            t0 = time.perf_counter(); R = Ray(s); som = R.tim(s['x'], s['y'], s['giu'], phat_o=.01, tre_re=.003); tg.append(time.perf_counter() - t0); K['nhip'] += 1; now = s['now']
            # cho sach: o (nhu San) va canh ray
            mo_o = [i for i in range(NO) if R.mo[i]]; sach_o.append(sum(not any(b > now for a, b in s['khoang'][i]) for i in mo_o) / len(mo_o)); cr = [n for n in range(195, 557) if R.co[n]]; sach_r.append(sum(not R.nguy(n) for n in cr) / len(cr))
            tr = [(R.nut[k][0], k) for n, k in som.items() if 195 <= n < 557 and k[1] == len(R.nguy(n))]; to = min(s['sach'].values(), default=None)
            K['San khong co cho sach'] += to is None; K['ray khong co cho sach'] += not tr
            if not tr and to is not None: K['chi San co'] += 1; vd.append((s['gio'], t))
            if tr and to is None: K['chi ray co'] += 1
            if tr and to is not None: thoat.append(min(tr)[0] - to)
            d = s['dich']
            if d is None or d not in s['sach'] or not R.mo[d]: continue
            c, r = d % C, d // C; dd = [n for n, k in ((iN(c, r), r < 12), (iD(c - 1, r), c > 0), (iD(c, r), c < 14)) if k and R.co[n]]; z_ = gio_tha(R, d); ds = [z_] if z_ else []
            K['co dich'] += 1
            if not ds: K['ray khong toi dich'] += 1; continue
            tt, k = min(ds); xa = s['sach'][d] - now
            if xa < .12 or s['viec'] in ('noi', 'don'): continue
            tre.append(tt - max(now, s['sach'][d] - 15 / s['v'])); fx = abs((s['x'] + 20) % 40 - 20); fx = 20 - abs(s['x'] % 40 - 20); fy = abs((s['y'] + 11.5 + 20) % 40 - 20); nh = ('tren ray' if fx <= 5 or fy <= 2.4 else 'ngoai ray'); NH[nh].append(tre[-1]); NH['viec ' + str(s['viec'])].append(tre[-1]);
            P = R.duong(k); px_o.append(sum(n < 195 for n in P[1:])); re_.append(R.nut[k][4]); K['chuyen'] += 1; K['qua giua o'] += any(n < 195 for n in P[1:]); K['noi goc thieu o'] += sum(n < 195 for n in P[1:]); K['canh'] += len(P)
            t0 = time.perf_counter(); R2 = Ray(s); R2.tim(s['x'], s['y'], s['giu'], phat_o=.01, tre_re=.003, dung=set(dd)); tg2.append(time.perf_counter() - t0)
    print(dict(K)); print('mot lan tim ray (Python thuan) ms: giua %.2f p90 %.2f p99 %.2f' % tuple(1000 * q_(tg, p) for p in (.5, .9, .99)))
    print('   dung ngay khi toi dich: giua %.2f p90 %.2f p99 %.2f' % tuple(1000 * q_(tg2, p) for p in (.5, .9, .99)))
    print('toi dich (diem tha tren ray) tru gio San toi hop tha (tam - 15 px), ms: p10 %.0f giua %.0f p90 %.0f p95 %.0f | cham hon > 8 ms: %.0f%%, > 60 ms: %.0f%%' % (*(1000 * q_(tre, p) for p in (.1, .5, .9, .95)), 100 * sum(x > .0083 for x in tre) / len(tre), 100 * sum(x > .06 for x in tre) / len(tre)))
    print('toi cho sach gan nhat, ray - San, ms: p10 %.0f giua %.0f p90 %.0f' % tuple(1000 * q_(thoat, p) for p in (.1, .5, .9)), '| cham hon >8ms %.1f%%' % (100 * sum(x > .0083 for x in thoat) / len(thoat)))
    print('ti le cho sach hoan toan: o %.0f%%, canh ray %.0f%%' % (100 * tk.mean(sach_o), 100 * tk.mean(sach_r))); print('so lan re moi chuyen: giua %d p90 %d; chuyen phai qua giua o %.1f%%' % (q_(re_, .5), q_(re_, .9), 100 * K['qua giua o'] / K['chuyen']))
    print('vd chi San co:', vd[:12])
    for k, a in NH.items():
        if len(a) > 30: print('  ', k, len(a), 'giua %.0f p75 %.0f p90 %.0f ms | > 60 ms %.0f%%' % (*(1000 * q_(a, p) for p in (.5, .75, .9)), 100 * sum(x > .06 for x in a) / len(a)))
