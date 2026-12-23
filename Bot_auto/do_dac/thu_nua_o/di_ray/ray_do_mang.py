"""MANG RAY tren luoi that (pha danh, <= 14 thung), tinh theo thoi gian: canh co duong, giao diem du o, o khong co ray, thanh phan lien thong; + cho than dang dung"""
import pickle, collections, sys, os
D = os.path.dirname(os.path.abspath(__file__)); C, H = 15, 13; T = 0.; K = collections.Counter(); nho = {}
def tinh(mo):
    """mo = tuple 195 bool -> dict so"""
    m = lambda c, r: 0 <= c < C and 0 <= r < H and mo[r * C + c]
    V = {('d', c, r) for c in range(C - 1) for r in range(H) if m(c, r) and m(c + 1, r)}; N = {('n', c, r) for c in range(C) for r in range(H - 1) if m(c, r) and m(c, r + 1)}
    z = collections.Counter(); z['V'] = len(V); z['N'] = len(N)
    # mot canh "co the co" = it nhat mot trong hai o trong (di qua do duoc)
    z['Vco'] = sum(m(c, r) or m(c + 1, r) for c in range(C - 1) for r in range(H)); z['Nco'] = sum(m(c, r) or m(c, r + 1) for c in range(C) for r in range(H - 1))
    cha = {e: e for e in V | N}
    def goc(a):
        while cha[a] != a: cha[a] = cha[cha[a]]; a = cha[a]
        return a
    for c in range(C - 1):
        for r in range(H - 1):
            k = m(c, r) + m(c + 1, r) + m(c, r + 1) + m(c + 1, r + 1); z['g%d' % k] += 1
            if k == 4:
                es = [('d', c, r), ('d', c, r + 1), ('n', c, r), ('n', c + 1, r)]
                for e in es[1:]: cha[goc(e)] = goc(es[0])
    cum = collections.Counter(goc(e) for e in cha); lon = cum.most_common(1)[0][0] if cum else None; z['cum'] = len(cum); z['lon'] = cum[lon] if cum else 0
    # noi them qua giua o: hai canh cua cung mot o (o do trong) coi la noi duoc
    for r in range(H):
        for c in range(C):
            if not m(c, r): continue
            z['o'] += 1; es = [e for e in (('d', c - 1, r), ('d', c, r), ('n', c, r - 1), ('n', c, r)) if e in cha]
            if not es: z['o_khong_ray'] += 1
            if lon and any(goc(e) == lon for e in es): z['o_cham_lon'] += 1
            if not (('d', c - 1, r) in cha or ('d', c, r) in cha or ('n', c, r) in cha): z['o_khong_tha'] += 1     # khong co ray trai / phai / duoi: khong tha bom tu ray vao o nay duoc
    cha2 = dict(cha)
    def goc2(a):
        while cha2[a] != a: a = cha2[a]
        return a
    for r in range(H):
        for c in range(C):
            if m(c, r):
                es = [e for e in (('d', c - 1, r), ('d', c, r), ('n', c, r - 1), ('n', c, r)) if e in cha]
                for e in es[1:]: cha2[goc2(e)] = goc2(es[0])
    cum2 = collections.Counter(goc2(e) for e in cha2); z['lon2'] = max(cum2.values(), default=0); z['cum2'] = len(cum2)
    return z, cha
Z = collections.Counter(); O = collections.Counter()
for t in sys.argv[1:]:
    V, P = pickle.load(open(f'{D}/v_{t}.pkl', 'rb'))
    for a, b in zip(V, V[1:]):
        dt = b[0] - a[0]
        if a[4].count('2') > 14 or dt > .1: continue
        bom = set(a[5]); k = (a[4], frozenset(bom))
        if k not in nho: nho[k] = tinh(tuple(ch == '0' and i not in bom for i, ch in enumerate(a[4])))
        z, cha = nho[k]; T += dt
        for n, v in z.items(): Z[n] += v * dt
        # bot dang o o nao: co ray quanh o khong
        c, r = int(a[2] // 40), int((a[3] + 4) // 40); m = lambda c, r: 0 <= c < C and 0 <= r < H and a[4][r * C + c] == '0' and r * C + c not in bom
        O['co ray doc' if (m(c - 1, r) or m(c + 1, r)) else 'khong ray doc'] += dt; O['co ray ngang tren/duoi' if (m(c, r - 1) or m(c, r + 1)) else 'khong ray ngang'] += dt
        if not any((m(c - 1, r), m(c + 1, r), m(c, r - 1), m(c, r + 1))): O['khong ray nao'] += dt
print('giay pha danh %.0f, so ban khac nhau %d' % (T, len(nho))); z = {k: v / T for k, v in Z.items()}
print({k: round(v, 1) for k, v in sorted(z.items())})
print('canh doc co ray %.1f/182 = %.0f%% (trong canh it nhat 1 o trong: %.0f%%)' % (z['V'], 100 * z['V'] / 182, 100 * z['V'] / z['Vco'])); print('canh ngang %.1f/180 = %.0f%% (%.0f%%)' % (z['N'], 100 * z['N'] / 180, 100 * z['N'] / z['Nco']))
print('giao diem 4 o %.0f%%, 3 o %.0f%%, <=2 %.0f%%' % tuple(100 * x / 168 for x in (z['g4'], z['g3'], z.get('g0', 0) + z.get('g1', 0) + z['g2']))); print('cum lon nhat %.0f%% so canh; them noi qua giua o %.0f%%' % (100 * z['lon'] / (z['V'] + z['N']), 100 * z['lon2'] / (z['V'] + z['N'])))
print('o trong %.1f, khong ray nao %.1f%%, khong tha duoc tu ray %.1f%%, cham cum lon %.0f%%' % (z['o'], 100 * z.get('o_khong_ray', 0) / z['o'], 100 * z.get('o_khong_tha', 0) / z['o'], 100 * z['o_cham_lon'] / z['o'])); print({k: '%.1f%%' % (100 * v / T) for k, v in O.items()})
