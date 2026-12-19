from lib import *
import sys
# gom sprite tu blob mau mu: (H lo,hi,S,V)
C={'v1A':('v1',(86,100),90,130),'v1B':('v1',(136,150),150,130),'v2A':('v2',(174,184),190,150),'v2B':('v2',(58,74),140,70),'v3B':('v3',(160,170),190,170)}
def blob(im,key):
    _,(a,b),s,vv=C[key];h=cv2.cvtColor(im,cv2.COLOR_BGR2HSV);H=h[...,0].astype(int);H=np.where(H<a-100,H+180,H) if b>180 else H
    m=((H>=a)&(H<=b)&(h[...,1]>=s)&(h[...,2]>=vv)).astype(np.uint8);m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8))
    n,l,st,ce=cv2.connectedComponentsWithStats(m);return [tuple(st[i]) for i in range(1,n) if 250<st[i][4]<1500 and 22<st[i][2]<60 and 18<st[i][3]<50]
if __name__=='__main__':
    rows=[];out={}
    for k in C:
        v=C[k][0];f,ts=nap(v);X=[];W=[]
        for i in range(0,len(f),9 if v=='v3' else 4):
            im=cv2.imread(f[i]);
            for x,y,w,h,a in blob(im,k):
                cx=x+w//2;y0=y-2
                if cx<24 or cx>576 or y0<0 or y0+58>560 : continue
                X.append(im[y0:y0+58,cx-24:cx+24].reshape(-1));W.append((w,h))
        X=np.float32(X);print(k,len(X),np.percentile(W,[10,50,90],axis=0).tolist());K=14
        cv2.setRNGSeed(1);_,l,c=cv2.kmeans(X,K,None,(3,60,1),4,cv2.KMEANS_PP_CENTERS);n=np.bincount(l.ravel(),minlength=K)
        c=c.reshape(K,58,48,3).astype(np.uint8);out[k]=c
        for j in range(K): cv2.putText(c[j],str(n[j]),(0,56),0,.35,(255,255,255),1)
        rows.append(np.hstack(list(c)))
    cv2.imwrite('sp.png',cv2.resize(np.vstack(rows),None,fx=2.6,fy=2.6))
