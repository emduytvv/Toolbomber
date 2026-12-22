import sys,json,math
from collections import defaultdict
# loc.py FILE GOC MOI : tung do lech, ghep cap canh
D=[json.loads(l) for l in open(sys.argv[1])]; g,m=sys.argv[2:4]; T=set('152551 152905 153220 085249 085603 085916'.split())
if len(sys.argv)>4: T=None
K=lambda z:(z['lech'],z['tran'],z['g'],z['pt'])
B={K(z):z['X'] for z in D if z['co']==g}; N={K(z):z['X'] for z in D if z['co']==m}
G=defaultdict(list)
for k in B.keys()&N.keys():
    if T is None or k[1] in T: G[k[0]].append((B[k],N[k])); G['tat ca'].append((B[k],N[k]))
for l,P in sorted(G.items(),key=lambda z:str(z[0])):
    r=[]
    for q in ('t316','t316m','trung','qua','no','noi','v2','sat35','dat_phu'):
        d=[b.get(q,0)-a.get(q,0) for a,b in P]; s=math.sqrt(sum(z*z for z in d)); r.append('%s %d->%d (z %.1f)'%(q,sum(a.get(q,0) for a,_ in P),sum(b.get(q,0) for _,b in P),sum(d)/s if s else 0))
    print('lech',l,'canh',len(P),' | '.join(r))
