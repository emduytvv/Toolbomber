# phan xa: tu luc bong dich HIEN tren man hinh toi luc doi huong mat / dung / chay
from dl import *
rng=np.random.default_rng(3)
def moc(P,p,t):
    d=P[p]['d'];x,y=P[p]['x'],P[p]['y'];ok=P[p]['ok'];o=[];last=None;lt=None
    for i in range(len(t)):
        if not ok[i]: 
            if lt is not None and t[i]-lt>.2: last=None
            continue
        if last is not None and d[i]!=last: o.append(t[i])
        last=d[i];lt=t[i]
    # bat dau / dung chay
    sp=np.full(len(t),np.nan)
    for i in range(3,len(t)):
        j=np.searchsorted(t,t[i]-.07)
        if np.isfinite(x[i]+x[j]) and t[i]-t[j]<.14 and i>j: sp[i]=(abs(x[i]-x[j])+abs(y[i]-y[j]))/(t[i]-t[j])
    mv=None
    for i in range(len(t)):
        if np.isnan(sp[i]): mv=None;continue
        m=True if sp[i]>120 else (False if sp[i]<25 else mv)
        if mv is not None and m is not None and m!=mv: o.append(t[i]-.05)
        mv=m
    return np.array(sorted(o))
def surv(T0,M,mx=1.2):
    r=[]
    for a in T0:
        j=np.searchsorted(M,a+.001);r.append(M[j]-a if j<len(M) else 9)
    return np.array(r)
def haz(r,bins):
    h=[]
    for a,b in zip(bins[:-1],bins[1:]):
        n=(r>=a).sum();h.append(((r>=a)&(r<b)).sum()/max(n,1)/(b-a))
    return np.array(h)
bins=np.array([0,.05,.1,.15,.2,.25,.3,.35,.4,.5,.6,.8,1.0])
tong={}
for v,k,a,b,w,l in TRAN:
    P,B,E,d=tat(v);t=P['t']
    for p in 'AB':
        M=moc(P,p,t);x,y=P[p]['x'],P[p]['y'];T0=[];T1=[]
        for z in B:
            if z['chu']==p or not(a<z['t0']<b): continue
            i=np.searchsorted(t,z['t0'])
            if i+3>=len(t) or not np.isfinite(x[i]): continue
            dc,dr=abs(x[i]-z['c']*40-20)/40,abs(y[i]-z['r']*40-20)/40
            (T0 if (min(dc,dr)<1.1 and max(dc,dr)<=5) else T1).append(z['t0'])
        ok=np.isfinite(x)&(t>a)&(t<b);R0=rng.choice(t[ok],1500)
        tong.setdefault((v if v!='v3' else 'v3',p),[]).append((surv(T0,M),surv(T1,M),surv(R0,M)))
for q,L in tong.items():
    z=[np.concatenate([u[i] for u in L]) for i in range(3)]
    print(q,TEN[q[0]][q[1]],'bong de doa n=%d, khong de doa n=%d'%(len(z[0]),len(z[1])))
    print('   khoang (ms):     ',[int(1000*u) for u in bins[:-1]])
    for n,r in zip(('de doa','khac','nen ngau nhien'),z): print('   %-15s'%n,haz(r,bins).round(1).tolist(),'| trung vi lan doi huong dau %.0f ms'%(1000*np.median(r)))
