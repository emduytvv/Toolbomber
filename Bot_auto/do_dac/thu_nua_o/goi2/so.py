"""so.py GOC.jsonl F.jsonl ... : ghep cap theo canh, moi moc rieng + gop"""
import json,sys,math
from collections import Counter,defaultdict
K=lambda z:(z['lech'],z['tran'],z['g'],z['pt'])
def doc(f):
    G=defaultdict(dict)
    for l in open(f): z=json.loads(l); G[z['co'].replace('that:','').replace('"','').replace('vong.','').replace('nua_o.dno.','').replace(': true','')][K(z)]=z
    return G
B=next(iter(doc(sys.argv[1]).values())); R=[('goc',B)]
for f in sys.argv[2:]:
    if '=' in f: n,f=f.split('='); 
    else: n=f.split('.')[0]
    for c,g in doc(f).items(): R.append((n+' '+c,g))
def dong(n,g,ks):
    X=Counter(); xau=[];tot=[]; sai=Counter()
    for k in ks:
        X.update(g[k]['X']); a=2*(g[k]['X'].get('dinh',0)>0)+(g[k]['X'].get('het',0)>0); b=2*(B[k]['X'].get('dinh',0)>0)+(B[k]['X'].get('het',0)>0)
        if a>b: xau.append((k[1],k[2],g[k]['cx']))
        if a<b: tot.append((k[1],k[2]))
        for q in('v2','t316'): sai[q]+=(g[k]['X'].get(q,0)-B[k]['X'].get(q,0))**2
    X0=Counter()
    for k in ks: X0.update(B[k]['X'])
    z=lambda q:(X[q]-X0[q])/math.sqrt(sai[q]) if sai[q] else 0
    v2n=sum(1 for k in ks for n_,t,q in g[k]['SK'] if n_=='pro_vong' and q['du']==2 and q['tha']>=1) if 'SK' in g[ks[0]] else -1
    print('%-34s n %d | nua o %.1f | dinh %d bi %d | trung %d (z %+.1f) | hen bam %d/%d = %.1f%% | v2 %d/%d (z %+.1f) | lo gio %d | sat %d/%d | goc noi %d/%d = %.0f%% | noi %d qua %d'%(n[:34],len(ks),100*X['tren']/X['mau'],X['dinh'],X['het'],X['t316'],z('t316'),X['v_bam'],X['v_n'],100*X['v_bam']/max(X['v_n'],1),X['v2'],v2n,z('v2'),X['v_lo_gio'],X['sat35'],X['sat'],X['goc_noi'],X['goc'],100*X['goc_noi']/max(X['goc'],1),X['noi'],X['qua']),'| p99 %.1f'%(sorted(g[k]['p99'] for k in ks if 'p99' in g[k])[-1] if any('p99' in g[k] for k in ks) else 0))
    if xau or tot: print('      xau di',xau,'| tot len',tot)
for n,g in R:
    ks=[k for k in B if k in g]
    if not ks: continue
    for l in sorted({k[0] for k in ks}): dong(n+' @%g'%l,g,[k for k in ks if k[0]==l])
    if len({k[0] for k in ks})>1: dong(n+' GOP',g,ks)
