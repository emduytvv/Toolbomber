"""Phat lai tran that qua DUNG ban nao da danh (lo 27 = 76d4c56), ghi dich + viec + duong cua nao tung nhip trong mot doan. Chi doc, khong bam gi.
   PY dich.py CAY_NAO(thu muc Bot_auto cua 76d4c56) TRAN GIO_DAU GIO_CUOI RA.json"""
import sys, os, glob, json
sys.path = [p for p in sys.path if 'scratchpad' not in p]; sys.dont_write_bytecode = True
R = '/Users/duy/Toolbomber/Bot_auto'; G, T, g0, g1, ra = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4]), sys.argv[5]
os.chdir(G + '/nao_pro/do'); sys.path[:0] = [G + '/nao_pro/do']
import canh, vong_pro
from duong import VEC
C = canh.Canh(glob.glob(R + '/do_dac/ban_ghi/20261223_%s_pro.jsonl.gz' % T)[0]); dk = canh.Phim(); N = []
v = vong_pro.VongPro(dk, None, 'canh', lambda ten, **k: None, xem=True, tsp=vong_pro.doc_tsp()); nao = v.nao; L = C.lenh; kl = 0
for s in C.S:
    if s['gio'] > g1 + .1 and s['gio'] < 179: break
    hn = s.get('huong_nhan'); hn = tuple(hn) if hn else None; dk.giu = dk.phim = next((h for h, a in enumerate(VEC) if a == hn), None); nao._khe_ly = '(khong qua loi)'
    while kl < len(L) and L[kl][0] <= s['t']:
        try: nao.cua.da_bam_space(L[kl][1], L[kl][0], 8)
        except Exception: pass
        kl += 1
    v.xu_ly(s, C.kb, ()); q = v.q
    if g0 - .1 <= s['gio'] <= g1 + .1: N.append(dict(t=s['t'], gio=s['gio'], ly=nao._khe_ly, viec=q and q.viec, dich=q and q.dich, space=bool(q and q.space), duong=[list(p) if isinstance(p, tuple) else p for p in q.duong] if q else None))
json.dump(N, open(ra, 'w'), default=str); print(T, len(N))
