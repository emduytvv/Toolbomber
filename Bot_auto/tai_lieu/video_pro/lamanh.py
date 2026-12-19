from lib import *; from ca import NHOT
def bang(v,t0,t1,n,cols,sc,out,mark=None):
    R=[]
    for t in np.linspace(t0,t1,n):
        im,tt=anh(v,max(t,0));im=cv2.resize(im[24:],None,fx=sc,fy=sc,interpolation=cv2.INTER_AREA);cv2.rectangle(im,(0,0),(62,13),(0,0,0),-1)
        cv2.putText(im,'%.2f'%tt,(2,11),0,.42,(0,0,255) if mark and abs(tt-mark)<.1 else (0,255,255),1);cv2.rectangle(im,(0,0),(im.shape[1]-1,im.shape[0]-1),(0,0,0),1);R.append(im)
    while len(R)%cols:R.append(R[0]*0)
    cv2.imwrite(out,np.vstack([np.hstack(R[i:i+cols]) for i in range(0,len(R),cols)]),[1,88])
if __name__=='__main__':
    for k,p,t in NHOT: bang(k[:2].lower(),t-5,t+.8,54,9,.42,'anh/nhot/%s_%s_%06.2f.jpg'%(k,p,t),t)
