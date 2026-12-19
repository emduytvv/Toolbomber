import json,numpy as np
VAN={'v1':[(3.0,105.6,'A')],'v2':[(0,62.1,'A')],'v3':[(0,57.2,'B'),(84.8,153.3,'A'),(156.3,194.0,'B'),(198.7,262.0,'B'),(279.5,352.5,'A')]}
def nap_bom(v):
    B=json.load(open('bom_%s.json'%v));B=[b for b in B if b['het']=='no' or b['t1']-b['t0']>.6]
    n=len(B);pa=list(range(n))
    def f(i):
        while pa[i]!=i:i=pa[i]
        return i
    for i in range(n):
        for j in range(i):
            a,b=B[i],B[j]
            if a['c']==b['c'] or a['r']==b['r']:
                k=abs(a['c']-b['c'])+abs(a['r']-b['r'])
                if 0<k<=10 and abs(a['t1']-b['t1'])<=.035*k+.08: pa[f(i)]=f(j)
    G={}
    for i in range(n): G.setdefault(f(i),[]).append(i)
    E=[]
    for g in G.values():
        t=min(B[i]['t1'] for i in g); c=[i for i in g if B[i]['t1']<=t+.07]; r=max(c,key=lambda i:B[i]['t1']-B[i]['t0'])
        E.append(dict(t=t,goc=r,ds=sorted(g,key=lambda i:B[i]['t0'])))
        for i in g: B[i]['cum']=len(E)-1;B[i]['goc']=(i==r);B[i]['song']=B[i]['t1']-B[i]['t0'];B[i]['i']=i
    return B,E
if __name__=='__main__':
    for v in ('v1','v2','v3'):
        B,E=nap_bom(v);print(v,len(B),'cum',len(E),'co',np.bincount([len(e['ds']) for e in E]).tolist())
        s=[B[e['goc']]['song'] for e in E];print(' song goc',np.histogram(s,[0,.3,.6,.9,1.2,1.5,1.8,2.1,2.3,2.5,2.7,2.9,3.1,9])[0].tolist())
        print(' goc som',[(round(e['t'],2),B[e['goc']]['p'],B[e['goc']]['c'],B[e['goc']]['r'],round(B[e['goc']]['song'],2),len(e['ds'])) for e in sorted(E,key=lambda e:e['t']) if B[e['goc']]['song']<1.9])
