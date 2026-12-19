# bang so a, b, c
from dl import *; import json,collections
TH=json.load(open('thung.json'));R={}
def q(a,ps=(10,25,50,75,90)): return [round(float(x),2) for x in np.percentile(a,ps)] if len(a) else []
# tam bong theo chuoi tia that
def tam(v,b,d):
    ts=d['ts'];i0=np.searchsorted(ts,b['t1']-.02);i1=np.searchsorted(ts,b['t1']+.42);H=(d['TI'][i0:i1]>.5).any(0);m=0
    for dc,dr in ((1,0),(-1,0),(0,1),(0,-1)):
        k=0;c,r=b['c']+dc,b['r']+dr
        while 0<=c<15 and 0<=r<13 and H[r,c]: k+=1;c+=dc;r+=dr
        m=max(m,k)
    return m
if __name__=='__main__':
  for v,k,a,b,w,l in TRAN:
    P,B,E,d=tat(v);t=P['t'];bd=BATDAU[k]
    print('=====',k,'song %.1f s'%(b-a),'thang',TEN[v][w])
    for p in 'AB':
        X=sorted([x for x in B if x['chu']==p and a-3<=x['t0']<=b],key=lambda x:x['t0']);t0=np.array([x['t0'] for x in X]);t1=np.array([x['t1'] for x in X])
        T=np.arange(a,b,.05);n=np.array([((t0<=u)&(t1>u)).sum() for u in T])
        cap=np.maximum.accumulate(n);ranh=n<cap
        g=np.diff(t0)
        tre=[t0[t0>y][0]-y for y in np.unique(t1.round(1)) if (t0>y).any()]
        print(' ',TEN[v][p],'%s'%('THANG' if p==w else 'THUA'),'| qua',len(X),'/phut %.0f'%(len(X)/(b-a)*60),'| cung luc tb %.1f max %d'%(n.mean(),n.max()),'| 0 bong %.0f%%'%(100*(n==0).mean()),'| con suat %.0f%%'%(100*ranh.mean()),'<=nua suat %.0f%%'%(100*(n<=cap/2).mean()),'| nhip dat p10..90',q(g),'| tre lap',q(tre))
        print('    qua dau sau bat dau %.1f s;'%(t0[0]-bd),'so qua toi giay 5/10/15/20/30/45/60:',[int((t0<=bd+s).sum()) for s in (5,10,15,20,30,45,60)],'suat toi da luc do:',[int(max([((t0<=u)&(t1>u)).sum() for u in t0[t0<=bd+s]] or [0])) for s in (5,10,15,20,30,45,60)])
        tm=[(x['t1'],tam(v,x,d)) for x in X if x['t1']<b];print('    tam dai nhat theo giay 5/10/15/20/30/45/60:',[int(np.percentile([y for u,y in tm if bd+s-6<u<=bd+s+2] or [0],90)) for s in (5,10,15,20,30,45,60)])
        lay=[x for x in X if x['t1']<b+1 and not x['goc']]
        print('    no lay %d/%d = %.0f%%'%(len(lay),len(X),100*len(lay)/len(X)),'song cua qua no lay (s)',q([x['song'] for x in lay]),'<0.3: %d <0.5: %d <1: %d'%tuple(sum(x['song']<s for x in lay) for s in (.3,.5,1)))
        x,y=P[p]['x'],P[p]['y'];i=(t>=a)&(t<b);sp=[]
        for j in np.where(i)[0]:
            m=np.searchsorted(t,t[j]+.2)
            if m<len(t) and np.isfinite(x[j]+x[m]) and t[m]-t[j]<.28: sp.append((t[j]-bd,(abs(x[m]-x[j])+abs(y[m]-y[j]))/(t[m]-t[j])))
        sp=np.array(sp);print('    toc p85 (px/s) giay 0-10,10-20,20-40,40+:',[int(np.percentile(sp[(sp[:,0]>=u)&(sp[:,0]<z),1],85)) if ((sp[:,0]>=u)&(sp[:,0]<z)).sum()>20 else None for u,z in ((0,10),(10,20),(20,40),(40,200))],'| dung yen (<40px/s) %.0f%%'%(100*(sp[:,1]<40).mean()))
    c=np.array([x[0]-bd for x in TH[k]['thung']]);print('  thung pha toi giay 5/10/15/20/25/30/40/60:',[int((c<=s).sum()) for s in (5,10,15,20,25,30,40,60)],'/',len(c))
