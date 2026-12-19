# du lieu chung: vi tri (da bu lech huong, noi khoang trong), bom, cum, tia
import numpy as np, pickle
from ng import N
from sukien import L
from cum import nap_bom
TRAN=[('v1','V1',3.4,105.5,'A','B'),('v2','V2',0,61.95,'A','B'),('v3','V3-1',0.3,50.65,'B','A'),('v3','V3-2',84.8,146.7,'A','B'),('v3','V3-3',156.4,193.4,'B','A'),('v3','V3-4',198.8,254.0,'B','A'),('v3','V3-5',281.3,348.5,'A','B')]
TEN={'v1':{'A':'xbin (xanh)','B':'Binker (tim)'},'v2':{'A':'SonTung (do)','B':'Crez18 (luc)'},'v3':{'A':'Prohok (vang)','B':'xVoGa (hong)'}}
LECH={'L':-3.5,'R':3.5,'F':0,'B':0}
def vitri(v):
    n=N(v);t=n['t'];o={'t':t}
    for p in 'AB':
        s=n[p]['s'];x=n[p]['x']-1+np.array([LECH.get(d,0) for d in n[p]['d']]);y=n[p]['y']-40+2+38
        ok=s>=.6
        # bo nhay xa
        idx=np.where(ok)[0];
        for a,b,c in zip(idx[:-2],idx[1:-1],idx[2:]):
            if np.hypot(x[b]-x[a],y[b]-y[a])>60 and np.hypot(x[c]-x[b],y[c]-y[b])>60 and t[c]-t[a]<.3: ok[b]=False
        idx=np.where(ok)[0];X=np.full(len(t),np.nan);Y=X.copy();X[ok]=x[ok];Y[ok]=y[ok]
        for a,b in zip(idx[:-1],idx[1:]):
            if 1<b-a and t[b]-t[a]<=.45 and np.hypot(x[b]-x[a],y[b]-y[a])<170:
                w=(t[a+1:b]-t[a])/(t[b]-t[a]);X[a+1:b]=x[a]+w*(x[b]-x[a]);Y[a+1:b]=y[a]+w*(y[b]-y[a])
        d=n[p]['d'].copy();d[~ok]='?'
        o[p]=dict(x=X,y=Y,d=d,ok=ok)
    return o
_c={}
def tat(v):
    if v not in _c:
        B,E=nap_bom(v);P=vitri(v)
        for b in B:
            if b['p']=='D':
                i=np.searchsorted(P['t'],b['t0']);q={}
                for p in 'AB':
                    w=slice(max(0,i-4),i+6);q[p]=np.nanmin(np.hypot(P[p]['x'][w]-b['c']*40-20,P[p]['y'][w]-b['r']*40-20)) if np.isfinite(P[p]['x'][w]).any() else 1e9
                b['chu']=min(q,key=q.get);b['dk']=True
            else: b['chu']=b['p'];b['dk']=False
        _c[v]=(P,B,E,L(v))
    return _c[v]
BATDAU={'V1':3.4,'V2':-1.5,'V3-1':0.0,'V3-2':83.3,'V3-3':152.6,'V3-4':197.1,'V3-5':281.2}  # luc duoc di chuyen (giay video); V2 la uoc
