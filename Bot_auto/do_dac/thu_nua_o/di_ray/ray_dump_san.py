"""phat lai tran lo 27 qua dung nao 76d4c56; moi ~0,1 s (pha danh) luu san + viec + duong de thu tim duong tren ray. Chi doc."""
import sys, os, glob, json, pickle, time
sys.path = [p for p in sys.path if p not in ('', '.')]; sys.dont_write_bytecode = True
R = '/Users/duy/Toolbomber/Bot_auto'; G, T, ra = sys.argv[1:4]
os.chdir(G + '/nao_pro/do'); sys.path[:0] = [G + '/nao_pro/do']
import canh, vong_pro
from duong import VEC
import duong
C = canh.Canh(glob.glob(R + '/do_dac/ban_ghi/20261223_%s_pro.jsonl.gz' % T)[0]); dk = canh.Phim(); N = []; TG = []
v = vong_pro.VongPro(dk, None, 'canh', lambda ten, **k: None, xem=True, tsp=vong_pro.doc_tsp()); nao = v.nao; L = C.lenh; kl = 0; cu = -9; W = []
for s in C.S:
    hn = s.get('huong_nhan'); hn = tuple(hn) if hn else None; dk.giu = dk.phim = next((h for h, a in enumerate(VEC) if a == hn), None); nao._khe_ly = '(khong qua loi)'
    while kl < len(L) and L[kl][0] <= s['t']:
        try: nao.cua.da_bam_space(L[kl][1], L[kl][0], 8)
        except Exception: pass
        kl += 1
    v.xu_ly(s, C.kb, ()); q = v.q; san = getattr(nao, 'san', None)
    if not q or san is None or san.luoi.count('2') > 14: continue
    W.append((s['t'], q.viec, nao._khe_ly, nao.kq.sach.get(q.dich) if nao.kq else None, q.dich))
    if s['t'] - cu < .1: continue
    cu = s['t']; m = nao.ban.minh; t0 = time.perf_counter(); kq = san.tim2(m.x, m.y); t1 = time.perf_counter(); TG.append(t1 - t0)
    kh = nao.kh
    N.append(dict(t=s['t'], gio=s['gio'], now=san.now, v=san.v, x=m.x, y=m.y, luoi=san.luoi, khoang=[tuple(map(tuple, k)) for k in san.khoang], bong=set(san.bong) | {z[0] for z in nao.cua.cho}, di=list(san.di), giu=dk.giu, viec=q.viec, dich=q.dich, sach=dict(kq.sach), duong=[tuple(p) if isinstance(p,(tuple,list)) else p for p in (q.duong or ())], kh=(kh['o'], kh['tha'], kh['k'], kh['no']) if kh else None, toi_noi=min((z[0] for k, z in kq.moi_nut() if kh and k >> 4 == kh['o']), default=None), may=[(n.vt, n.nhot, n.guc, n.song) for n in nao.ban.may]))
pickle.dump((N, W), open(ra, 'wb')); TG.sort(); print(T, len(N), len(W), 'tim2 ms giua %.2f p90 %.2f p99 %.2f' % tuple(1000 * TG[int(len(TG) * p)] for p in (.5, .9, .99)))
