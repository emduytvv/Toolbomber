"""(1) vua tha bom luc than vat hai cot (|lech ngang| >= 14): 0,12 s sau di duoc bao nhieu px, co bi keo ngang khong; (2) xac suat dap vao duong co dinh sau mot lan re"""
import pickle, sys, os, bisect, collections, random, io, contextlib
D = os.path.dirname(os.path.abspath(__file__)); PH = {124: 0, 123: 0, 125: 1, 126: 1}; R = collections.defaultdict(list)
for t in sys.argv[1:]:
    V, P = pickle.load(open(f'{D}/v_{t}.pkl', 'rb')); tv = [v[0] for v in V]; pk = [p for p in P if p[1] in PH and p[2]]; tp = [p[0] for p in pk]
    for a, b in zip(V, V[1:]):
        for o in set(b[5]) - set(a[5]):
            c, r = int(b[2] // 40), int((b[3] + 4) // 40); ex = b[2] - c * 40 - 20
            if o != r * 15 + c or b[8] != 10: continue
            j = bisect.bisect_right(tv, b[0] + .12) - 1; i = bisect.bisect_right(tp, b[0]) - 1
            if i < 0 or bisect.bisect_right(tp, b[0] + .12) - 1 != i: continue          # khong doi phim trong 0,12 s
            z = V[j]; dt = z[0] - b[0]
            if dt < .1: continue
            doc = PH[pk[i][1]]; di = abs(z[3] - b[3]) if doc else abs(z[2] - b[2]); ng = abs(z[2] - b[2]) if doc else abs(z[3] - b[3])
            R[('vat hai cot' if abs(ex) >= 14 else 'trong o', 'chay doc' if doc else 'chay ngang')].append((di / (333.8 * dt), ng))
for k, L in sorted(R.items()): L.sort(); print(k, 'n', len(L), 'di duoc / toi da: p10 %.2f giua %.2f | bi keo ngang > 3 px: %d' % (L[len(L) // 10][0], L[len(L) // 2][0], sum(z[1] > 3 for z in L)))
