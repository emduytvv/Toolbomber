import cv2,sys,glob,numpy as np,os
# sheet.py v t0 t1 n cols scale out
v,t0,t1,n,cols,sc,out=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]),float(sys.argv[6]),sys.argv[7]
fs=sorted(glob.glob('kh/%s/*.jpg'%v)); ts=np.array([int(os.path.basename(f)[:-4]) for f in fs])/1000
if n>0: idx=[max(0,np.searchsorted(ts,t,side='right')-1) for t in np.linspace(t0,t1,n)]
else: idx=[i for i in range(len(ts)) if t0<=ts[i]<=t1][::-n if n<0 else 1]
R=[]
for i in idx:
    im=cv2.resize(cv2.imread(fs[i]),None,fx=sc,fy=sc,interpolation=cv2.INTER_AREA)
    cv2.putText(im,'%.2f'%ts[i],(3,14),0,0.5,(0,0,0),3);cv2.putText(im,'%.2f'%ts[i],(3,14),0,0.5,(0,255,255),1)
    cv2.rectangle(im,(0,0),(im.shape[1]-1,im.shape[0]-1),(0,0,0),1);R.append(im)
while len(R)%cols: R.append(np.zeros_like(R[0]))
cv2.imwrite(out,np.vstack([np.hstack(R[i:i+cols]) for i in range(0,len(R),cols)]),[1,88])
