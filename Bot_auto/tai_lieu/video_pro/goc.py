# ria/goc + co hoi noi rong + so loi thoat nen + toc do giam so loi
from dl import *; import io,contextlib,collections
from dem import q
with contextlib.redirect_stdout(io.StringIO()):
    from hoso import DN,duong,lo
    import json
H=json.load(open('hoso.json'))
def vung(x,y):
    m=min(x/40,15-x/40);n=min(y/40,13-y/40);return m,n
S=collections.Counter();N=0;dat=0
for v,k,a,b,w,l in TRAN:
    P,B,E,d=tat(v);t=P['t'];bd=BATDAU[k];G=duong(k)
    for p in 'AB':
        o='B' if p=='A' else 'A'
        x,y=P[p]['x'],P[p]['y'];g=np.isfinite(x)&(t>bd+20)&(t<b)
        m=np.minimum(x/40,15-x/40);n=np.minimum(y/40,13-y/40)
        ria=((np.minimum(m,n)<3)&g).sum()/g.sum();sat=((np.minimum(m,n)<1.2)&g).sum()/g.sum();gocc=((m<3)&(n<3)&g).sum()/g.sum()
        X=[z for z in B if z['chu']==p];cnt=us=0;last=-9;sot=[]
        for i in np.where(g)[0][::2]:
            u=t[i];xo,yo=P[o]['x'][i],P[o]['y'][i]
            if not np.isfinite(xo) or u-last<1.2: continue
            mine=sum(z['t0']<=u<z['t1'] for z in X);cap=max([sum(z['t0']<=s['t0']<z['t1'] for z in X) for s in X if u-25<s['t0']<=u] or [0])
            if cap-mine<2: continue
            c,r=int(x[i]//40),int(y[i]//40);co,ro=int(xo//40),int(yo//40)
            def th(c1,r1,c2,r2,R0=7):
                if c1!=c2 and r1!=r2: return False
                z=max(abs(c1-c2),abs(r1-r2))
                return 0<z<=R0 and all((c1+int(np.sign(c2-c1))*h,r1+int(np.sign(r2-r1))*h) in G for h in range(1,z))
            sap=[z for z in B if z['goc'] and z['song']>1.9 and .45<z['t1']-u<1.0 and z['t0']<u]
            if not sap: continue
            ok=None
            for dc in range(-2,3):
                for dr in range(-2,3):
                    if abs(dc)+abs(dr)>2: continue
                    e=(c+dc,r+dr)
                    if e not in G or any((z['c'],z['r'])==e and z['t0']<u<z['t1'] for z in B): continue
                    for z in sap:
                        if (abs(dc)+abs(dr))*.12<z['t1']-u-.2 and th(*e,z['c'],z['r']) and th(*e,co,ro) and not th(z['c'],z['r'],co,ro): ok=(e,z)
            if ok:
                cnt+=1;last=u;z=ok[1]
                da=any(u-.05<=f['t0']<z['t1'] and f['cum']==z['cum'] for f in X);us+=da
                if not da: sot.append(round(float(u),1))
        print(k,TEN[v][p],'trong 3 o sat tuong %.0f%%, trong 1 o %.0f%%, goc 3x3 %.0f%%'%(100*ria,100*sat,100*gocc),'| co hoi noi (goc .45-1 s, <=2 buoc, dich thang hang, >=2 suat): %d, co noi %d, bo %d'%(cnt,us,cnt-us),sot[:12])
        N+=cnt;dat+=us
print('tong co hoi',N,'da noi',dat)
