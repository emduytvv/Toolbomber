import json,sys
from collections import defaultdict,Counter
G=defaultdict(dict)
for l in open(sys.argv[1]):
    z=json.loads(l); c=z['co']; n='goc' if c=='that:{}' else 'co ra_chac' if 'ra_chac' in c else 'ba cong tac'; G[n][(z['lech'],z['tran'],round(z['g'],3),z['pt'])]=z
tt=lambda z:2 if z['X'].get('dinh') else 1 if z['X'].get('het') else 0
for n,g in G.items():
    for m in ('0','ca'):
        ks=[k for k in g if m=='ca' or k[0]==0]; c=Counter(tt(g[k]) for k in ks); print(n,'moc',m,len(ks),'dinh %d bi %d sach %d'%(c[2],c[1],c[0]))
        if n!='goc':
            x=[(k,tt(G['goc'][k]),tt(g[k]),g[k]['cx']) for k in ks if tt(g[k])>tt(G['goc'][k])]; t=[k for k in ks if tt(g[k])<tt(G['goc'][k])]
            print('   xau di',len(x),*x,sep='\n      ') if x else None; print('   tot len',len(t),t)
