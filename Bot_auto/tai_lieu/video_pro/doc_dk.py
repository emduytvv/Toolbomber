# tim bong dieu khien (bong xanh co dai do-trang) moi o moi khung
from lib import *
import sys;cv2.setNumThreads(1)
v,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
f3,t3=nap('v3');T=[]
for i in range(len(t3)):
    if 146.15<=t3[i]<=146.56: T.append(o(cv2.imread(f3[i]),4,8).astype(np.int16))
g=np.zeros((40,40),bool);g[14:37,3:36]=1
# giu 5 mau khac nhau
K=[T[0]]
for t in T[1:]:
    if min(np.abs(t-k)[g].mean() for k in K)>14: K.append(t)
K=K[:6]
dai=np.zeros((40,40),bool);dai[18:38,3:36]=1
f,ts=nap(v);n=min(b,len(f))-a;S=np.zeros((n,13,15),np.float32)
for i in range(n):
    bd=cv2.imread(f[a+i])[40:560].astype(np.int16);X=bd.reshape(13,40,15,40,3).transpose(0,2,1,3,4).reshape(195,40,40,3)
    q=np.zeros(195)
    for k in K: q=np.maximum(q,(np.abs(X[:,dai]-k[dai]).max(2)<45).mean(1))
    S[i]=q.reshape(13,15)
np.savez_compressed('d_%s_%05d.npz'%(v,a),S=S);print(v,a,len(K),n)
