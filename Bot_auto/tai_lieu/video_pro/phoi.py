# phoi nhiem: moi lan nguoi dang dung trong o SE co tia, luc qua bom phu o do hien ra -> canh bao bao lau, roi co dinh khong
from dl import *; import io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from hoso import DN
from ca import NHOT
import json
DINH=[(k,p,t) for k,p,t in NHOT if (k,p,t) not in [('V2','B',3.2),('V3-4','A',259.3),('V3-2','A',151.7)]]
R=[]
for v,k,a,b,w,l in TRAN:
    P,B,E,d=tat(v);t=P['t'];D=DN[v]
    for p in 'AB':
        x,y=P[p]['x'],P[p]['y']
        for e in E:
            bs=[B[i] for i in e['ds']]
            if not(a<e['t']<b+.6): continue
            # o phu boi tung bom trong cum
            phu={}
            for z in bs:
                for dc,dr in ((0,0),(1,0),(-1,0),(0,1),(0,-1)):
                    for n in range(0 if dc==dr==0 else 1,1 if dc==dr==0 else 12):
                        q=(z['c']+dc*n,z['r']+dr*n)
                        L=[s for s,f in D.get(q,[]) if abs(s-z['t1'])<.45]
                        if not L and n>0: break
                        te=L[0] if L else z['t1']
                        if q not in phu or z['t0']<phu[q][0]: phu[q]=(z['t0'],te,z)
            if not phu: continue
            # lan dau nguoi nam trong o da bi phu
            i0,i1=np.searchsorted(t,(min(u[0] for u in phu.values()),e['t']))
            for i in range(i0,i1):
                if not np.isfinite(x[i]): continue
                q=(int(x[i]//40),int(y[i]//40))
                if q in phu and phu[q][0]<=t[i]:
                    # chi lay khi bom phu vua hien luc nguoi dang dung do (bi dat vao), khong phai tu di vao
                    moi=t[i]-phu[q][0]<.09
                    h=any(kk==k and pp==p and -.15<tt-phu[q][1]<.75 for kk,pp,tt in DINH)
                    R.append(dict(k=k,p=p,t=round(float(t[i]),2),canh=float(phu[q][1]-t[i]),moi=bool(moi),cua='minh' if phu[q][2]['chu']==p else 'dich',dinh=h,o=q));break
json.dump(R,open('phoi.json','w'),default=str)
print('tong phoi',len(R),'dinh',sum(r['dinh'] for r in R))
bins=[0,.3,.45,.6,.8,1,1.5,2,3.2]
for ten,f in (('bom dich phu ngay cho dung',lambda r:r['moi'] and r['cua']=='dich'),('bom minh phu ngay cho dung',lambda r:r['moi'] and r['cua']=='minh'),('tu di vao o da bi phu',lambda r:not r['moi']),('tat ca',lambda r:True)):
    X=[r for r in R if f(r)];print(ten,len(X))
    for u,z in zip(bins[:-1],bins[1:]):
        g=[r for r in X if u<=r['canh']<z]
        if g: print('    canh bao %.2f-%.2f s: %3d lan, dinh %d (%.0f%%)'%(u,z,len(g),sum(r['dinh'] for r in g),100*np.mean([r['dinh'] for r in g])))
