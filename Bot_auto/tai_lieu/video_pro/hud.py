import cv2,sys,numpy as np,json
v,t0,t1=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]);cv2.setNumThreads(1)
c=cv2.VideoCapture('../%s.mov'%v);c.set(0,t0*1000);p=None;n=0;R=[];lt=-9
while True:
    ok,f=c.read();t=c.get(0)/1000
    if not ok or t>=t1: break
    n+=1
    if n%3: continue
    a=f[828:940,1120:1330];b=f[988:1044,390:820];g=np.hstack([cv2.resize(a,(105,56)),b])
    q=cv2.GaussianBlur(cv2.cvtColor(g,6),(5,5),0)
    if p is None or (cv2.absdiff(q,p)>28).mean()>.012:
        h=np.hstack([g,cv2.resize(f[122:160,1215:1325],(162,56))]);cv2.putText(h,'%.2f'%t,(0,11),0,.42,(0,255,255),1);R.append(h);p=q
cv2.imwrite('hud_%s_%05d.png'%(v,int(t0)),np.vstack(R));print(t0,len(R))
