"""nhat mon khi than lech: mon mat trong luc than o gan nhat (cx, cy) cua o do"""
import pickle, sys, os, collections
D = os.path.dirname(os.path.abspath(__file__)); K = collections.defaultdict(lambda: [0, 0]); L = collections.defaultdict(lambda: [0, 0])
for t in sys.argv[1:]:
    V, P = pickle.load(open(f'{D}/v_{t}.pkl', 'rb')); gan = {}
    for a, b in zip(V, V[1:]):
        cu = set(a[6]); moi = set(b[6]); x, y = a[2], a[3]
        for d in cu:
            ex, ey = x - d[0] * 40 - 20, y - d[1] * 40 - 20
            if abs(ex) < 30 and abs(ey) < 34:
                g = gan.setdefault(d, [99, None, a[0]]); k = max(abs(ex) / 20, abs(ey + 4) / 20)      # chuan hoa quanh (x, y+4)
                if k < g[0]: g[0], g[1] = k, (ex, ey)
                g[2] = a[0]
        for d in list(gan):
            mat = d in cu and d not in moi
            if mat or a[0] - gan[d][2] > .3:
                g = gan.pop(d)
                if mat and a[0] - g[2] > .25: continue
                ex, ey = g[1]
                if abs(ey + 4) < 14: K[min(int(abs(ex) // 2 * 2), 28)][not mat] += 1
                if abs(ex) < 10: L[int((ey + 40) // 4 * 4 - 40)][not mat] += 1
print('lech NGANG (px): nhat / khong', {k: tuple(v) for k, v in sorted(K.items())}); print('lech DOC:', {k: tuple(v) for k, v in sorted(L.items())})
