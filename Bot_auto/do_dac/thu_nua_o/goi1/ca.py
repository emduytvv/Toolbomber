import json,sys
from collections import defaultdict
D=[json.loads(l) for f in sys.argv[1:] for l in open(f)]
T={'gio_than':'2-4','hen_khi':'5','khe_hang':'K','duong_co':'6'}
ten=lambda c:'goc' if c=='that:{}' else '+'.join(v for k,v in T.items() if k in c)
G=defaultdict(dict)
for z in D: G[ten(z['co'])][(z['lech'],z['tran'],round(z['g'],3),z['pt'])]=z
B=G['goc']
def tt(z): return 'DINH' if z['X'].get('dinh') else 'bi' if z['X'].get('het') else 'sach'
for c in G:
    n={'DINH':0,'bi':0,'sach':0}; xau=[];tot=[]
    for k,z in G[c].items():
        a=tt(z); n[a]+=1
        if k in B:
            b=tt(B[k]); r={'sach':0,'bi':1,'DINH':2}
            if r[a]>r[b]: xau.append((k[1:],b+'->'+a,z['cx']))
            if r[a]<r[b]: tot.append((k[1:],b+'->'+a))
    print('%-10s'%c,len(G[c]),n,'XAU DI',len(xau),xau,'TOT LEN',tot)
