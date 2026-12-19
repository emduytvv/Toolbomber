from lib import *
im,_=anh('v3',175.95);im2,_=anh('v3',206.3)
cv2.imwrite('mt.png',cv2.resize(im[185:290,55:105],None,fx=6,fy=6,interpolation=cv2.INTER_NEAREST))
a=im[196:218,70:90];f,ts=nap('v3');X=[];inf=[]
for i in range(60,len(f),17):
    im=cv2.imread(f[i]);r=cv2.matchTemplate(im,a,cv2.TM_CCOEFF_NORMED);_,s,_,(x,y)=cv2.minMaxLoc(r)
    if s>.8 and 24<x+10<576 and y+36+58<560: X.append(im[y+22:y+22+75,x+10-24:x+10+24].reshape(-1));inf.append((ts[i],x+10,y+22,s))
X=np.float32(X);print(len(X));cv2.setRNGSeed(2);_,l,c=cv2.kmeans(X,20,None,(3,60,1),4,cv2.KMEANS_PP_CENTERS);l=l.ravel()
# in anh that gan tam cum nhat
R=[]
for k in range(20):
    I=np.where(l==k)[0];j=I[np.argmin(((X[I]-c[k])**2).sum(1))];g=X[j].reshape(75,48,3).astype(np.uint8).copy();cv2.putText(g,str(k),(0,72),0,.4,(255,255,255),1);R.append(np.vstack([c[k].reshape(75,48,3).astype(np.uint8),g]));print(k,len(I),inf[j])
cv2.imwrite('mt2.png',cv2.resize(np.vstack([np.hstack(R[:10]),np.hstack(R[10:])]),None,fx=3.4,fy=3.4))
import pickle
SP=pickle.load(open('sp.pkl','rb'))
for d,k in dict(F=1,B=4,L=6,R=13).items():
    t=c[k].reshape(75,48,3);t=cv2.copyMakeBorder(t,6,6,6,6,cv2.BORDER_REPLICATE); p,m=SP['v3B'][d];pd=(p.max(2)<105)&m
    best=None
    for y in range(0,87-58+1):
        for x in range(0,13):
            q=t[y:y+58,x:x+48].max(2)<105; s=(q&pd).sum()/((q|pd)[m]).sum()
            if best is None or s>best[0]: best=(s,x,y)
    s,x,y=best;print(d,k,round(float(s),2),x-6,y-6)
    SP['v3A'][d]=(t[y:y+58,x:x+48].astype(np.int16),m)
pickle.dump(SP,open('sp.pkl','wb'))
cv2.imwrite('sp3.png',cv2.resize(np.vstack([np.hstack([SP[q][d][0].astype(np.uint8) for d in 'FBLR']) for q in ('v3A','v3B')]),None,fx=3,fy=3))
