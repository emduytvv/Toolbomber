from lib import *
S={'v1R':('v1',46.0,.5,[(6,7),(7,7)]),'v1C':('v1',46.0,.5,[(9,7),(8,8),(8,9)]),
'v2O':('v2',27.1,.5,[(10,5),(10,6),(10,7)]),'v2C':('v2',27.0,.5,[(12,11),(12,12)]),
'v3W':('v3',206.0,.6,[(4,3)]),'v3F':('v3',206.0,.6,[(4,4)]),'v3B':('v3',206.0,.6,[(11,3),(11,4)]),'v3G':('v3',17.9,.4,[(5,2),(5,3),(5,4)])}
out={};rows=[]
for k,(v,t,d,cs) in S.items():
    f,ts=nap(v);X=[]
    for i in range(len(ts)):
        if t<=ts[i]<=t+d:
            im=cv2.imread(f[i])
            for c,r in cs: X.append(o(im,c,r).copy())
    X=np.float32([x.reshape(-1) for x in X]); K=min(6,len(X))
    _,l,C=cv2.kmeans(X,K,None,(3,50,1),5,cv2.KMEANS_PP_CENTERS)
    out[k]=C.reshape(K,40,40,3).astype(np.uint8); print(k,len(X),np.bincount(l.ravel()))
    rows.append(np.hstack(list(out[k])+[np.zeros((40,40*(6-K),3),np.uint8)]+[x.reshape(40,40,3).astype(np.uint8) for x in X[:8]]+[np.zeros((40,40*max(0,8-len(X)),3),np.uint8)]))
np.savez('mau.npz',**out); cv2.imwrite('mau.png',cv2.resize(np.vstack(rows),None,fx=2.5,fy=2.5,interpolation=cv2.INTER_NEAREST))
