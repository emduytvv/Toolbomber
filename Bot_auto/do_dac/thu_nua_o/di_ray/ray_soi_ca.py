import pickle, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ray_thu_ray as tr
D = os.path.dirname(os.path.abspath(__file__)); C = 15
kip = [0, 0, 0, 0]; tre = []; n_ = 0; re_ = []; doi = []
for t in ('095952', '100307', '100621'):
    N, W = pickle.load(open(f'{D}/s_{t}.pkl', 'rb'))
    for s in N:
        R = tr.Ray(s); som = R.tim(s['x'], s['y'], s['giu'], phat_o=.01, tre_re=.003); now = s['now']
        ok = [k for n, k in som.items() if 195 <= n < 557 and k[1] == len(R.nguy(n))]
        if not ok and s['sach'] and n_ < 8:
            n_ += 1; i = int(s['x'] // 40) + int((s['y'] + 4) // 40) * C; b = min((v, k) for k, v in s['sach'].items())
            print(t, s['gio'], 'x %.1f y %.1f lech (%.1f, %.1f) viec' % (s['x'], s['y'], s['x'] % 40 - 20, s['y'] - (i // C * 40 + 20)), s['viec'], 'o', i, 'San toi o sach', b[1], '%.3f' % (b[0] - now), 'nut ray toi duoc', len(som))
            for q in sorted({i, i - 1, i + 1, i - C, i + C, b[1]}):
                if 0 <= q < 195: print('    o', q, 'mo' if R.mo[q] else 'chan', [(round(a - now, 3), round(z - now, 3)) for a, z in s['khoang'][q]])
        kh = s['kh']
        if kh and s['viec'] == 'noi' and R.mo[kh[0]] and kh[1] > now:
            o, tha = kh[0], kh[1]; c, r = o % C, o // C; i = int(s['x'] // 40) + int((s['y'] + 4) // 40) * C
            if i == o: continue
            if s['toi_noi'] is None: continue
            tg = max(now, s['toi_noi'] - 15 / s['v']); z = tr.gio_tha(R, o); g = [z[0]] if z else []; kip[0] += 1
            kip[1] += tg <= tha + .005; kip[2] += bool(g) and min(g) <= tha + .005
            if g: doi.append(min(g) - tg)
            if g: re_.append(R.nut[z[1]][4])
            if g and min(g) > tha + .005 and tg <= tha + .005: tre.append(min(g) - tha)
doi.sort(); tre.sort(); print('NOI: nhip chua o o noi', kip[0], 'San kip', kip[1], 'ray kip', kip[2], '| ray cham hon San ms: p25 %.0f giua %.0f p75 %.0f p90 %.0f' % (1000 * doi[len(doi) // 4], 1000 * doi[len(doi) // 2], 1000 * doi[len(doi) * 3 // 4], 1000 * doi[int(.9 * len(doi))]), '| luc tre: n', len(tre), [round(1000 * x) for x in tre[::max(1, len(tre) // 10)]])
