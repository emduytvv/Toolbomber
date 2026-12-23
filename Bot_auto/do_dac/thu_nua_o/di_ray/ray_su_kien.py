"""bao nhieu su kien / giay lam tuyen phai tinh lai: bom moi hien, bom mat, luoi doi; dich cua nao doi (phat lai)"""
import pickle, sys, os, collections
D = os.path.dirname(os.path.abspath(__file__)); K = collections.Counter(); CH = collections.Counter(); T = 0.; T2 = 0.; dai = []
for t in sys.argv[1:]:
    V, P = pickle.load(open(f'{D}/v_{t}.pkl', 'rb')); N, W = pickle.load(open(f'{D}/s_{t}.pkl', 'rb'))
    for a, b in zip(V, V[1:]):
        if a[4].count('2') > 14 or b[0] - a[0] > .1: continue
        T += b[0] - a[0]; A, B = set(a[5]), set(b[5]); K['bom moi (nhip)'] += bool(B - A); K['bom mat (nhip)'] += bool(A - B); K['luoi doi'] += a[4] != b[4]; K['nhip co it nhat mot'] += bool(A ^ B) or a[4] != b[4]
    t0 = W[0][0]; bn = None
    for a, b in zip(W, W[1:]):
        if b[0] - a[0] > .1: t0 = b[0]; continue
        T2 += b[0] - a[0]
        if a[4] != b[4]: K['doi dich'] += 1; CH[f'{a[1]}>{b[1]}'] += 1; dai.append(b[0] - t0); t0 = b[0]; K['doi dich cung viec ' + str(a[1])] += a[1] == b[1]
        elif a[1] != b[1]: K['doi viec cung dich'] += 1
dai.sort(); print('%.0f s' % T, {k: '%.1f/s' % (v / T) for k, v in K.items()}); print('giu mot dich lau: giua %.3f s, p25 %.3f, p75 %.3f' % tuple(dai[int(len(dai) * p)] for p in (.5, .25, .75)), len(dai))
print(CH.most_common(12))
