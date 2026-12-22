import json,sys,math
from collections import Counter,defaultdict
D=[json.loads(l) for f in sys.argv[1:] for l in open(f)]
T={'that:{}':'goc','gio_than':'2-4','hen_khi':'5','khe_hang':'K','duong_co':'6'}
def ten(c): return 'goc' if c=='that:{}' else '+'.join(v for k,v in T.items() if k in c)
K=lambda z:(z['lech'],z['tran'],z['g'],z['pt']); G=defaultdict(dict)
for z in D: G[ten(z['co'])][K(z)]=z
B=G['goc']
for tr in ['*']+sorted({z['tran'] for z in D}):
    for c in G:
        ks=[k for k in B if k in G[c] and (tr=='*' or k[1]==tr)]
        if not ks: continue
        a=Counter();b=Counter();d=[]
        for k in ks: a.update(B[k]['X']); b.update(G[c][k]['X']); d.append(G[c][k]['X'].get('t316',0)-B[k]['X'].get('t316',0))
        s=math.sqrt(sum(q*q for q in d)); l=sorted({k[0] for k in ks})
        print(tr,'%-8s'%c,len(ks),'nua o %.1f'%(100*b['tren']/b['mau']),'| t316 %d (moi %d) z %.1f | trung %d'%(b['t316'],b['t316m'],sum(d)/s if s else 0,b['trung']),'| theo lech',[sum(G[c][k]['X'].get('t316',0) for k in ks if k[0]==q) for q in l],'| qua %d no %d noi %d v2 %d hen bam %d/%d lo %d dinh %d het %d'%(b['qua'],b['no'],b['noi'],b['v2'],b['v_bam'],b['v_n'],b['v_lo_gio'],b['dinh'],b['het']),'| mua dich:',' '.join('%s %d'%(k[7:],v) for k,v in b.most_common() if k[:7]=='b_dich:')[:200])
