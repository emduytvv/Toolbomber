"""(1) lech vuong goc khi giu MOT phim chay thang; (2) troi theo truc cu sau khi bam phim truc moi (re); (3) go mot nhip ngan: than di bao nhieu px. Pha danh + ca tran, toc 10"""
import pickle, sys, os, statistics as tk, bisect
D = os.path.dirname(os.path.abspath(__file__)); PH = {124: (1, 0), 123: (-1, 0), 125: (0, 1), 126: (0, -1)}
def q(a, p): a = sorted(a); return a[min(int(p * len(a)), len(a) - 1)] if a else float('nan')
troi = []; troi_n = []; re_ = {'doc->ngang': [], 'ngang->doc': []}; tre = []; go = {1: [], 2: [], 3: [], 4: []}; g2 = []
for t in sys.argv[1:]:
    V, P = pickle.load(open(f'{D}/v_{t}.pkl', 'rb')); tv = [v[0] for v in V]; P = [p for p in P if p[1] in PH]
    # chuoi phim dang hieu luc = phim bam sau cung con giu
    giu = []; E = []
    for tt, k, x in P:
        if x: giu = [a for a in giu if a != k] + [k]
        else: giu = [a for a in giu if a != k]
        h = giu[-1] if giu else None
        if not E or E[-1][1] != h: E.append((tt, h))
    def tai(tt): i = bisect.bisect_right(tv, tt) - 1; return V[i] if i >= 0 and tt - tv[i] < .05 else None
    for (t0, h0), (t1, h1), (t2, h2), (t3, h3) in zip(E, E[1:], E[2:], E[3:]):
        if h1 is None: continue
        a = tai(t1)
        if a is None or a[8] != 10: continue
        dx, dy = PH[h1]
        # (1) chay thang >= 0,12 s: tu 40 ms sau khi bam toi khi doi phim
        if t2 - t1 >= .13:
            i, j = bisect.bisect_left(tv, t1 + .045), bisect.bisect_right(tv, t2) - 1
            L = [(v[2], v[3]) for v in V[i:j + 1]]
            if len(L) > 5:
                doc = abs(L[-1][0] - L[0][0]) if dx else abs(L[-1][1] - L[0][1]); v_ = [p[1] if dx else p[0] for p in L]
                if doc >= 20: (troi_n if dx else troi).append(max(v_) - min(v_))
        # (2) re: phim cu vuong goc, giu cu >= 25 ms truoc do, phim moi giu >= 35 ms
        if h0 is not None and (PH[h0][0] == 0) != (dx == 0) and t1 - t0 >= .025 and t2 - t1 >= .035:
            b = tai(t1 + .035); ox, oy = PH[h0]
            truoc = tai(t1 - .02)
            if b and truoc and ((a[2] - truoc[2]) * ox + (a[3] - truoc[3]) * oy) > 3:      # dang that su chay theo phim cu
                re_['ngang->doc' if ox else 'doc->ngang'].append((b[2] - a[2]) * ox + (b[3] - a[3]) * oy)
        # (3) nhich: cung truc h0 == h2, chen phim h1 vuong goc giu d ms
        if h0 is not None and h2 == h0 and (PH[h0][0] == 0) != (dx == 0):
            b = tai(t2 + .035); d = t2 - t1
            if b and t3 - t2 >= .035: 
                k = 1 if d < .0125 else 2 if d < .021 else 3 if d < .029 else 4 if d < .038 else 0
                if k: go[k].append(abs((b[2] - a[2]) * dx + (b[3] - a[3]) * dy))
for n, a in (('chay DOC, lech ngang doi', troi), ('chay NGANG, lech doc doi', troi_n)): print(n, 'n', len(a), 'giua %.2f p90 %.2f p95 %.2f max %.2f | = 0: %.0f%%' % (q(a, .5), q(a, .9), q(a, .95), max(a), 100 * sum(x < .3 for x in a) / len(a)))
for n, a in re_.items():
    m = q(a, .5); print('re', n, 'n', len(a), 'troi them p10 %.1f giua %.1f p75 %.1f p90 %.1f p95 %.1f max %.1f' % (q(a, .1), m, q(a, .75), q(a, .9), q(a, .95), max(a)), '| trong +-2,4 quanh giua %.0f%%, +-5 %.0f%%' % (100 * sum(abs(x - m) <= 2.4 for x in a) / len(a), 100 * sum(abs(x - m) <= 5 for x in a) / len(a)), '| khong qua 2,4 ve phia xa %.0f%%' % (100 * sum(x - m <= 2.4 for x in a) / len(a)))
import collections, random
random.seed(1)
for n, a in re_.items():
    print(n, 'phan bo troi (px, lam tron 1 khung 2,8):', {k: '%.0f%%' % (100 * c / len(a)) for k, c in sorted(collections.Counter(round(x / 2.8) for x in a).items())})
    for nh in (2.7, 1.5):
        e = [x - nh + random.uniform(-1.39, 1.39) for x in a for _ in range(20)]
        print('   nham bu %.1f: |sai|<=2,4: %.0f%%  <=5: %.0f%%  | qua ve phia xa > 2,4: %.0f%%  thieu > 2,4: %.0f%%' % (nh, *(100 * sum(f(z) for z in e) / len(e) for f in (lambda z: abs(z) <= 2.4, lambda z: abs(z) <= 5, lambda z: z > 2.4, lambda z: z < -2.4))))
for n, nh in (('ngang->doc', 1.5), ('ngang->doc', 2.7)):
    e = [x - nh + random.uniform(-1.39, 1.39) for x in re_[n] for _ in range(20)]; m = len(e)
    print('duong doc co dinh, bu %.1f px, tinh theo huong dang chay toi: lech qua > 8,07: %.1f%% | > 3 (sang ben kia duong ke): %.1f%% | > 1 (chua chac o bom): %.0f%% | thieu > 2: %.0f%%' % (nh, *(100 * sum(f(z) for z in e) / m for f in (lambda z: z > 8.07, lambda z: z > 3, lambda z: z > 1, lambda z: z < -2))))
for k, a in go.items():
    if a: print('nhich giu ~%d nhip (8,3 ms) n %d: px p10 %.1f giua %.1f p90 %.1f' % (k, len(a), q(a, .1), q(a, .5), q(a, .9)))
