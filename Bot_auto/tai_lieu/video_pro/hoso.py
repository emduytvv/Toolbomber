# ho so tung ca nhot: bong trum, canh bao, so o an toan con toi kip theo thoi gian
from dl import *; from lib import *; from ca import NHOT; import json,io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from timing import dot_no
TH=json.load(open('thung.json'))
TR={k:(v,a,b) for v,k,a,b,w,l in TRAN}
_di={}
def duong(k):
    # o di duoc theo thoi gian: {o: t mo} (0 = luon mo)
    if k in _di: return _di[k]
    v,a,b=TR[k];P,B,E,d=tat(v);t=P['t'];G={}
    for p in 'AB':
        x,y=P[p]['x'],P[p]['y'];m=np.isfinite(x)&(t>a)&(t<b+1)
        for X,Y,T in zip(x[m],y[m],t[m]):
            c=(int(X//40),int(Y//40));G[c]=min(G.get(c,1e9),T)
    for z in B:
        if a-3<z['t0']<b: G[(z['c'],z['r'])]=min(G.get((z['c'],z['r']),1e9),z['t0'])
    for tt,c,r in TH[k]['thung']: G[(c,r)]=min(G.get((c,r),1e9),tt)
    # o nen trong ngay tu dau
    f,ts=nap(v);J=np.median([anh(v,u)[0][40:560].astype(np.int16) for u in np.linspace(b-12,b,9)],0)
    san=np.array({'v1':(22,110,178),'v2':(20,140,130),'v3':(30,125,190)}[v])
    for r in range(13):
        for c in range(15):
            g=J[r*40+6:r*40+34,c*40+6:c*40+34]
            if (np.abs(g-san).max(2)<45).mean()>.8 and (c,r) not in G: G[(c,r)]=a-5
    _di[k]=G;return G
def lo(k,p,te,tau,buoc=.12,xy=None):
    """so o an toan (khong co tia trong [te-.05,te+.45]) toi kip tu vi tri luc tau, biet truoc moi vu no that"""
    v,a,b=TR[k];P,B,E,d=tat(v);t=P['t'];D=DN[v];G=duong(k)
    i=int(np.argmin(abs(t-tau)));x,y=P[p]['x'][i],P[p]['y'][i]
    if not np.isfinite(x): return None
    s0=(int(x//40),int(y//40));cur={s0};T=tau;n=max(1,int(round((te-tau)/buoc)))
    for _ in range(n):
        T+=buoc;nx=set()
        for c in cur:
            for dc,dr in ((0,0),(1,0),(-1,0),(0,1),(0,-1)):
                q=(c[0]+dc,c[1]+dr)
                if q not in G or G[q]>T: continue
                if any(z['c']==q[0] and z['r']==q[1] and z['t0']<T<z['t1'] for z in B) and q!=c: continue
                if any(s-.03<T<e for s,e in D.get(q,[])): continue
                nx.add(q)
        cur=nx
        if not cur: return 0
    return len([c for c in cur if not any(s<te+.45 and e>te-.05 for s,e in D.get(c,[]))])
DN={}
for v in ('v1','v2','v3'): P,B,E,d=tat(v);globals()['_v']=v;DN[v]=dot_no(d,P['t'])
def hoso(k,p,th):
    v,a,b=TR[k];P,B,E,d=tat(v);t=P['t'];i=int(np.searchsorted(t,th))
    # vi tri cuoi thay truoc khi mat
    j=i
    while not np.isfinite(P[p]['x'][j]) or t[j]>th: j-=1
    x,y=P[p]['x'][j],P[p]['y'][j];c,r=int(x//40),int(y//40)
    # o tia gan nhat dinh nguoi
    best=None
    for (cc,rr),L in DN[v].items():
        for s,e in L:
            if s-.05<th<e+.15:
                dx,dy=x-cc*40-20,y-rr*40-20
                if abs(dx)<30 and abs(dy)<36:
                    m=max(abs(dx)/15,abs(dy)/20)
                    if best is None or m<best[0]: best=(m,cc,rr,dx,dy,s,e)
    if best is None: return dict(k=k,p=p,th=th,x=x,y=y,o=(c,r),loi='khong thay tia')
    _,cc,rr,dx,dy,s,e=best
    trum=[]
    for z in B:
        if abs(z['t1']-s)<.42 and (z['c']==cc or z['r']==rr):
            # tia lien tuc
            n=max(abs(z['c']-cc),abs(z['r']-rr));ok=True
            for q in range(1,n+1):
                o_=(z['c']+int(np.sign(cc-z['c']))*q,z['r']+int(np.sign(rr-z['r']))*q)
                if not any(s1<s+.2 and e1>s-.2 for s1,e1 in DN[v].get(o_,[])): ok=False
            if ok: trum.append(z)
    te=s;w=[dict(chu=TEN[v][z['chu']],cua='minh' if z['chu']==p else 'dich',o=(z['c'],z['r']),hien=round(te-z['t0'],2),song=round(z['song'],2),goc=z['goc'],dk=z['dk']) for z in trum]
    L={}
    for u in (2.5,2,1.5,1.25,1,.75,.5,.35,.25): L[u]=lo(k,p,te,te-u)
    return dict(k=k,p=p,ai=TEN[v][p],th=th,te=round(float(te),2),xy=(round(float(x)),round(float(y))),o=(c,r),tia=(cc,rr),lech=(round(float(dx)),round(float(dy))),trum=sorted(w,key=lambda z:z['hien']),lo=L)
if __name__=='__main__':
    O=[]
    for k,p,t in NHOT:
        h=hoso(k,p,t);O.append(h);print(k,h.get('ai',p),'dinh',t,'tia toi',h.get('te'),'o',h.get('o'),'tia o',h.get('tia'),'lech',h.get('lech'))
        for w in h.get('trum',[]): print('      ',w)
        print('       o an toan toi kip (giay truoc no: so o):',h.get('lo'))
    json.dump(O,open('hoso.json','w'),default=str)
