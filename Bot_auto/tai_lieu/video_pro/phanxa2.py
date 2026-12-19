# phan xa 2: xac suat tich luy da QUAY DAU / da ROI vung tia moi, sau khi bong dich hien, so voi nen
from dl import *
from phanxa import moc
rng=np.random.default_rng(5);OP={'L':'R','R':'L','F':'B','B':'F'};VE={'L':(-1,0),'R':(1,0),'F':(0,1),'B':(0,-1)}
def quay(P,p,t):
    d=P[p]['d'];ok=P[p]['ok'];o=[];h=[]
    for i in range(len(t)):
        if not ok[i]: continue
        if h and d[i]==h[-1][1]: h[-1][2]=t[i];continue
        h.append([t[i],d[i],t[i]])
    for i in range(1,len(h)):
        if h[i][1]==OP.get(h[i-1][1]) and h[i][0]-h[i-1][2]<.15: o.append(h[i][0])
        elif i>1 and h[i][1]==OP.get(h[i-2][1]) and h[i][0]-h[i-1][0]<.12: o.append(h[i][0])
    return np.array(o)
G={}
for v,k,a,b,w,l in TRAN:
    P,B,E,d=tat(v);t=P['t']
    for p in 'AB':
        Q=quay(P,p,t);x,y,dd=P[p]['x'],P[p]['y'],P[p]['d'];T0=[]
        for z in B:
            if z['chu']==p or not(a<z['t0']<b): continue
            i=np.searchsorted(t,z['t0'])
            if i+3>=len(t) or not np.isfinite(x[i]) or dd[i] not in VE: continue
            vx,vy=VE[dd[i]];dx,dy=(z['c']*40+20-x[i])/40,(z['r']*40+20-y[i])/40
            doc=dx*vx+dy*vy;ngang=abs(dx*vy)+abs(dy*vx)
            # dang chay ve phia bong hoac sap cat qua tia cua no
            if .3<doc<3.5 and ngang<4: T0.append(z['t0'])
        ok=np.where(np.isfinite(x)&(t>a)&(t<b)&(dd!='?'))[0];R=rng.choice(t[ok],2000)
        f=lambda T:[ (Q[np.searchsorted(Q,s)]-s if np.searchsorted(Q,s)<len(Q) else 9) for s in T]
        g=G.setdefault(v+p,[[],[]]);g[0]+=f(T0);g[1]+=f(R)
tb=[[],[]]
for q,(u,r) in G.items():
    c=[.1,.15,.2,.25,.3,.35,.4,.5,.6,.8];u=np.array(u);r=np.array(r);tb[0]+=list(u);tb[1]+=list(r)
    print(q,'n',len(u),'da quay dau sau (ms)',[int(1000*z) for z in c],'bong phia truoc',[round(100*float((u<z).mean())) for z in c],'nen',[round(100*float((r<z).mean())) for z in c])
u,r=map(np.array,tb);print('tong n',len(u),[round(100*float((u<z).mean())) for z in c],'nen',[round(100*float((r<z).mean())) for z in c])
