# diem giong mau bong tung nguoi + phan tram mau tia moi o, moi khung
from lib import *
import sys
cv2.setNumThreads(1)
v,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
M=np.load('mau.npz')
CH={'v1':{'A':[('v1R',range(6))],'B':[('v1C',range(6))]},'v2':{'A':[('v2O',[1,4])],'B':[('v2C',[1,3,4,5])]},
 'v3':{'A':[('v3B',[0,2,3,5])],'B':[('v3W',[0,1,2,4]),('v3F',[0,1,2]),('v3G',range(6))]}}[v]
san={'v1':(22,110,178),'v2':(20,140,130),'v3':(30,125,190)}[v]
def mk(m):
    d=np.abs(m.astype(int)-np.array(san)).max(2)>55; d[:3]=0;d[38:]=0;d[:,:2]=0;d[:,38:]=0
    return cv2.erode(d.astype(np.uint8),np.ones((3,3)))>0
TP={p:[(M[k][i].astype(np.int16),mk(M[k][i])) for k,ix in L for i in ix] for p,L in CH.items()}
f,ts=nap(v); n=min(b,len(f))-a
S=np.zeros((n,2,13,15),np.float32);TI=np.zeros((n,13,15),np.float32);CO=np.zeros((n,13,15),np.float32)
for i in range(n):
    im=cv2.imread(f[a+i])
    bd=im[40:560].astype(np.int16)
    X=bd.reshape(13,40,15,40,3).transpose(0,2,1,3,4).reshape(195,40,40,3)
    for j,p in enumerate('AB'):
        best=np.zeros(195)
        for t,m in TP[p]:
            s=(np.abs(X[:,m]-t[m]).max(2)<48).mean(1); best=np.maximum(best,s)
        S[i,j]=best.reshape(13,15)
    B,G,R=X[...,0],X[...,1],X[...,2]
    c=(B>185)&(G>120)&(B-R>55)&(G-R>10)
    TI[i]=c.mean((1,2)).reshape(13,15)
    e=np.zeros((40,40),bool);e[:5,:]=e[-5:,:]=e[:,:5]=e[:,-5:]=1
    CO[i]=c[:,e].mean(1).reshape(13,15)
np.savez_compressed('o_%s_%05d.npz'%(v,a),S=S,TI=TI,CO=CO,ts=np.array(ts[a:a+n]))
