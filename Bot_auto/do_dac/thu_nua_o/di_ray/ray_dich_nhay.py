"""dich cua nao (phat lai lo 27): doi dich xa hon 1 o, quay lai dich cu, bo dich khi chua toi; hai duong co dinh doc / ngang: dung sai px"""
import pickle, sys, os, collections
D = os.path.dirname(os.path.abspath(__file__)); K = collections.Counter(); T = 0.; toi = []
kc = lambda a, b: abs(a % 15 - b % 15) + abs(a // 15 - b // 15)
for t in sys.argv[1:]:
    N, W = pickle.load(open(f'{D}/s_{t}.pkl', 'rb')); V, P = pickle.load(open(f'{D}/v_{t}.pkl', 'rb')); pos = {v[0]: v for v in V}; L = []
    for a, b in zip(W, W[1:]):
        if b[0] - a[0] > .1: continue
        T += b[0] - a[0]
        if a[4] == b[4] or a[4] is None or b[4] is None: continue
        v = pos.get(b[0]); K['doi dich'] += 1; o = None if v is None else int(v[2] // 40) + 15 * int((v[3] + 4) // 40)
        if o == a[4]: K['  vi da toi noi'] += 1; continue
        K['chua toi da doi'] += 1; K['  xa hon 1 o'] += kc(a[4], b[4]) > 1
        K['  quay lai dich bo trong 0,3 s truoc'] += any(b[0] - q < .3 and z == b[4] for q, z in L); L.append((b[0], a[4]))
        bom = K_ = None
        i = next((i for i, x in enumerate(V) if x[0] >= b[0]), None) if False else None
print('%.0f s' % T, {k: '%d = %.1f/s' % (v, v / T) for k, v in K.items()})
def A(x, y, cot=None, hang=None):
    ox = 32 if cot is None else max(0, min(x + 16, cot * 40 + 40) - max(x - 16, cot * 40)); oy = 15 if hang is None else max(0, min(y + 19, hang * 40 + 40) - max(y + 4, hang * 40)); return ox * oy
print('duong doc trai x = 40k-3: cot trai', A(37, 60, cot=0), 'cot phai', A(37, 60, cot=1), '| phai: ', A(43, 60, cot=0), A(43, 60, cot=1))
def bien(f, d):
    e = 0.
    while f(e) < 316 and e < 40: e += .01 * d if False else .01
    return e
print('dung sai duong trai: ve ben phai khi cot phai chay %.2f, ve ben trai khi cot trai chay %.2f' % (bien(lambda e: A(37 + e, 60, cot=1), 1), bien(lambda e: A(37 - e, 60, cot=0), 1)))
for l in (6.2, 7.1, 8.5, 9.9, 10.8, 14, 16, 18): y = 20 + l; print('ngang lech xuong %.1f: hang tren %d hang duoi %d, bom roi hang %s' % (l, A(20, y, hang=0), A(20, y, hang=1), 'tren' if y + 4 < 40 else 'duoi'))
print('ngang 8,5: xuong toi da khi hang duoi chay %.2f, len toi da khi hang tren chay %.2f' % (bien(lambda e: A(20, 28.5 + e, hang=1), 1), bien(lambda e: A(20, 28.5 - e, hang=0), 1)))
