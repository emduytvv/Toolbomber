import cv2,sys,numpy as np
t0,t1=float(sys.argv[1]),float(sys.argv[2]);cv2.setNumThreads(1)
c=cv2.VideoCapture('../v3.mov');c.set(0,t0*1000);p=None;R=[];hold=0;last=None
while True:
    ok,f=c.read();t=c.get(0)/1000
    if not ok or t>=t1: break
    a=f[836:936,1130:1342]; q=cv2.GaussianBlur(cv2.cvtColor(a,6),(5,5),0)
    d=1 if p is None else max((cv2.absdiff(q,p)[:,:112]>30).mean()*1, (cv2.absdiff(q,p)[55:,112:]>45).mean()*4)
    if d>.05:
        h=cv2.resize(a,None,fx=.6,fy=.6);cv2.putText(h,'%.2f'%t,(66,14),0,.42,(0,255,255),1);R.append(h);p=q
np.save('h2_%05d.npy'%int(t0),np.array(R));print(t0,len(R))
