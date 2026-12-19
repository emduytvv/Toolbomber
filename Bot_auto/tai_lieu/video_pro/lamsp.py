from sprite import *; import pickle
from theo import tim,vien,inl,PAD
# tai tao cum (cung hat giong) roi chon
PK={'v1A':dict(L=3,R=6,B=9,F=11),'v1B':dict(L=0,R=1,F=2,B=3),'v2A':dict(F=0,L=2,B=4,R=5),'v2B':dict(F=0,R=2,B=10,L=11),'v3B':dict(L=0,B=1,R=2,F=4)}
S={}
for ri,k in enumerate(C):
    v=C[k][0];f,ts=nap(v);X=[]
    for i in range(0,len(f),9 if v=='v3' else 4):
        im=cv2.imread(f[i])
        for x,y,w,h,a in blob(im,k):
            cx=x+w//2;y0=y-2
            if cx<24 or cx>576 or y0<0 or y0+58>560 : continue
            X.append(im[y0:y0+58,cx-24:cx+24].reshape(-1))
    X=np.float32(X);cv2.setRNGSeed(1);_,l,c=cv2.kmeans(X,14,None,(3,60,1),4,cv2.KMEANS_PP_CENTERS);l=l.ravel()
    S[k]={}
    for d,j in PK[k].items():
        Y=X[l==j]; med=np.median(Y,0).reshape(58,48,3); sd=np.median(np.abs(Y-np.median(Y,0)),0).reshape(58,48,3).max(2)
        S[k][d]=med.astype(np.int16)
san={'v1':(22,110,178),'v2':(20,140,130),'v3':(30,125,190)}
def mask(t,v):
    m=(np.abs(t-np.array(san[v])).max(2)>60).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((3,3),np.uint8)); m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); m[54:]=0; return m
R={k:{d:(t,mask(t,k[:2])) for d,t in S[k].items()} for k in S}
R['v3A']={}
for d,(t,m) in R['v3B'].items():
    h=cv2.cvtColor(t.astype(np.uint8),cv2.COLOR_BGR2HSV);s=(h[...,0]>140)&(h[...,1]>90);h[...,0][s]=21
    R['v3A'][d]=(cv2.cvtColor(h,cv2.COLOR_HSV2BGR).astype(np.int16),m)
# mo hat that cho F,B
for t,x,y,d in [(175.95,80,268,'F'),(206.3,540,140,'B')]:
    from lib import anh
    im,_=anh('v3',t); R['v3A'][d]=(im[y-38:y+20,x-24:x+24].astype(np.int16),R['v3A'][d][1])

f,ts=nap('v3');G={d:[] for d in 'FBLR'}
for i in range(60,len(f),25):
    im=vien(cv2.imread(f[i]));r=tim(im,R['v3A'])
    if r[0]>.62: G[r[3]].append(im[r[2]:r[2]+58,r[1]:r[1]+48].astype(np.float32))
print({d:len(g) for d,g in G.items()})
for d,g in G.items():
    print(d,len(g))
    if len(g)>5: t=np.median(g,0).astype(np.int16);R['v3A'][d]=(t,R['v3A'][d][1])
R={k:{d:(t,m.astype(bool)) for d,(t,m) in x.items()} for k,x in R.items()}
pickle.dump(R,open('sp.pkl','wb'))
cv2.imwrite('sp2.png',cv2.resize(np.vstack([np.hstack([np.hstack([R[k][d][0].astype(np.uint8),(R[k][d][0]*R[k][d][1][...,None]).astype(np.uint8)]) for d in 'FBLR']) for k in R]),None,fx=3,fy=3))
