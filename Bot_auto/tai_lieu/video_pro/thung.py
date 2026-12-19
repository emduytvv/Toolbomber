# thung bi pha theo thoi gian: o nao doi han tu hinh dau tran sang hinh cuoi tran
from dl import TRAN; from lib import *; import json
out={}
for v,k,a,b,w,l in TRAN:
    f,ts=nap(v);ts=np.array(ts)
    def med(t0,t1,n=9): return np.median([cv2.imread(f[min(len(f)-1,np.searchsorted(ts,t))])[40:560].astype(np.int16) for t in np.linspace(t0,t1,n)],0)
    s=a; I=med(s,s+1.2);J=med(b-14,b,15)
    T=np.arange(s,b,.25);M=[]
    for t in T:
        im=cv2.imread(f[max(0,np.searchsorted(ts,t)-1)])[40:560].astype(np.int16)
        di=np.abs(im-I).mean(2).reshape(13,40,15,40).mean((1,3));dj=np.abs(im-J).mean(2).reshape(13,40,15,40).mean((1,3));M.append(np.stack([di,dj]))
    M=np.array(M);D=np.abs(I-J).mean(2).reshape(13,40,15,40).mean((1,3))
    C=[]
    for r in range(13):
        for c in range(15):
            if D[r,c]<18: continue
            g=M[:,1,r,c]<M[:,0,r,c]
            for i in range(len(T)):
                if g[i] and g[i:i+12].mean()>.7 and g[i:].mean()>.8: C.append((round(float(T[i]),2),c,r));break
    C.sort();out[k]=dict(s=float(a),thung=C)
    n=np.array([x[0]-a for x in C]);print(k,'tong mat',len(C),'theo giay 5,10,15,20,25,30,40,60:',[int((n<=x).sum()) for x in (5,10,15,20,25,30,40,60)])
json.dump(out,open('thung.json','w'))
