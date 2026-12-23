"""moi lan dich doi khi chua toi: trong 30 ms truoc do ban co gi moi khong (bom moi / mat, luoi doi, tia moi)?  + ty le thoi gian co hen noi"""
import pickle, sys, os, collections, bisect
D = os.path.dirname(os.path.abspath(__file__)); K = collections.Counter(); n = 0; T = 0; VH = collections.Counter(); TK = 0.; kh = 0; Nn = 0; VK = collections.Counter()
kc = lambda a, b: abs(a % 15 - b % 15) + abs(a // 15 - b // 15)
for t in sys.argv[1:]:
    N, W = pickle.load(open(f'{D}/s_{t}.pkl', 'rb')); V, P = pickle.load(open(f'{D}/v_{t}.pkl', 'rb')); tv = [v[0] for v in V]; E = {'bom moi': [], 'bom mat': [], 'luoi': []}
    for a, b in zip(V, V[1:]):
        A, B = set(a[5]), set(b[5])
        if B - A: E['bom moi'].append(b[0])
        if A - B: E['bom mat'].append(b[0])
        if a[4] != b[4]: E['luoi'].append(b[0])
    def gan(ds, x, s=.03): i = bisect.bisect_right(ds, x) - 1; return i >= 0 and x - ds[i] <= s
    for a, b in zip(W, W[1:]):
        if b[0] - a[0] > .1: continue
        T += b[0] - a[0]
        if a[4] == b[4] or a[4] is None or b[4] is None: continue
        i = bisect.bisect_right(tv, b[0]) - 1; v = V[i]; o = int(v[2] // 40) + 15 * int((v[3] + 4) // 40)
        if o == a[4]: continue
        n += 1; g = [k for k, ds in E.items() if gan(ds, b[0])]; K[g[0] if g else 'ban khong doi gi'] += 1; VK[(a[1] == b[1], bool(g))] += 1
    Nn += len(N); kh += sum(bool(s['kh']) for s in N)
print(n, '%.1f/s' % (n / T), {k: '%.0f%%' % (100 * v / n) for k, v in K.items()}, '| (cung viec, co su kien):', dict(VK), '| co hen noi %.0f%% thoi gian' % (100 * kh / Nn))
