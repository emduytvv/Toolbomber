"""rut vet cua minh + phim + luoi + bom + do tu ban ghi (chi doc) -> pickle"""
import sys, os, json, pickle, hashlib
sys.path = [p for p in sys.path if p not in ('', '.')]
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../..'))
sys.path[:0] = [R + '/cham', R + '/do_dac']
import bang_diem as bd
for t in sys.argv[1:]:
    V = []; P = []
    for s, d in bd.mau(bd.file_(t), hashlib.sha256()):
        if 'phim' in d: P.append((d['t'], *d['phim'])); continue
        if 'sk' in d: continue
        if s.get('man') != 4 or s.get('xong') or not s.get('nguoi') or not s.get('luoi'): continue
        m = next((n for n in s['nguoi'] if n['minh']), None)
        if m is None or not m['song'] or m['guc'] or m['nhot']: continue
        if V and s['t'] == V[-1][0]: continue
        V.append((s['t'], s['gio'], m['x'], m['y'], s['luoi'], tuple(b[2] * 15 + b[1] for b in s.get('bong') or ()), tuple(tuple(q[:3]) for q in s.get('do') or ()), tuple((a[0], a[1]) for a in s.get('tia') or ()), m.get('toc')))
    pickle.dump((V, P), open(os.path.join(os.path.dirname(os.path.abspath(__file__)), f'v_{t}.pkl'), 'wb')); print(t, len(V), len(P), V[len(V)//2][2:4], V[len(V)//2][5:], P[:4])
