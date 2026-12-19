import cv2,sys,glob,numpy as np,os
# xem.py out cols scale v t v t ...  (luoi o)
out,cols,sc=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]);a=sys.argv[4:];R=[]
for v,t in zip(a[::2],a[1::2]):
    fs=sorted(glob.glob('kh/%s/*.jpg'%v)); ts=np.array([int(os.path.basename(f)[:-4]) for f in fs])/1000
    i=max(0,np.searchsorted(ts,float(t),side='right')-1);im=cv2.imread(fs[i])
    for x in range(0,601,40): cv2.line(im,(x,40),(x,560),(255,255,255),1)
    for y in range(40,561,40): cv2.line(im,(0,y),(600,y),(255,255,255),1)
    for x in range(15): cv2.putText(im,str(x),(x*40+14,36),0,0.4,(0,255,255),1)
    for y in range(13): cv2.putText(im,str(y),(1,y*40+54),0,0.4,(0,255,255),1)
    cv2.putText(im,'%s %.3f'%(v,ts[i]),(3,14),0,0.5,(0,255,255),1)
    R.append(cv2.resize(im,None,fx=sc,fy=sc,interpolation=cv2.INTER_AREA))
while len(R)%cols: R.append(np.zeros_like(R[0]))
cv2.imwrite(out,np.vstack([np.hstack(R[i:i+cols]) for i in range(0,len(R),cols)]),[1,90])
