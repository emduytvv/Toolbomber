# tung qua bom: luc HIEN, nguoi co dang dung trong vung tia that cua no khong; canh bao = tia toi - luc hien; ket cuc
from dl import *; import io,contextlib,json
with contextlib.redirect_stdout(io.StringIO()):
    from hoso import DN
    from phoi import DINH
R=[]
for v,k,a,b,w,l in TRAN:
    P,B,E,d=tat(v);t=P['t'];D=DN[v]
    for z in B:
        if not(a<z['t1']<b+.6): continue
        i=np.searchsorted(t,z['t0']+.03)
        for p in 'AB':
            x,y=P[p]['x'],P[p]['y']
            if i>=len(t) or not np.isfinite(x[i]): continue
            c,r=int(x[i]//40),int(y[i]//40)
            if not(c==z['c'] or r==z['r']): continue
            n=max(abs(c-z['c']),abs(r-z['r']));ok=True;te=z['t1'];sc,sr=np.sign(c-z['c']),np.sign(r-z['r'])
            for q in range(1,n+1):
                L=[s for s,f in D.get((z['c']+int(sc)*q,z['r']+int(sr)*q),[]) if abs(s-z['t1'])<.45]
                if not L: ok=False;break
                te=L[0]
            if not ok: continue
            h=any(kk==k and pp==p and -.15<tt-te<.75 for kk,pp,tt in DINH)
            R.append(dict(k=k,p=p,t0=round(z['t0'],2),canh=te-z['t0'],cua='minh' if z['chu']==p else 'dich',dinh=h,cach=n))
bins=[0,.3,.45,.6,.8,1,1.5,2,3.2]
for c in ('dich','minh'):
    X=[r for r in R if r['cua']==c];print('bom cua',c,'hien ra luc nguoi dang trong vung tia that:',len(X),'| canh bao p10-90',np.percentile([r['canh'] for r in X],[10,25,50,75,90]).round(2))
    for u,z in zip(bins[:-1],bins[1:]):
        g=[r for r in X if u<=r['canh']<z]
        if g: print('    %.2f-%.2f s: %3d qua, dinh %d (%.0f%%)'%(u,z,len(g),sum(r['dinh'] for r in g),100*np.mean([r['dinh'] for r in g])))
json.dump(R,open('phoi2.json','w'),default=float)
