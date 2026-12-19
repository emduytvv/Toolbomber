# doc moi khung, bo trung, cat ban ve 600x520 (+40 px le tren), luu jpg + chi muc
import cv2,sys,json,os,numpy as np
v,t0,t1=sys.argv[1],float(sys.argv[2]),float(sys.argv[3])
B={'v1':(37,108,1040.5,978),'v2':(238,65,1288,975),'v3':(8,62,1058,972)}[v]
cv2.setNumThreads(1)
c=cv2.VideoCapture('../%s.mov'%v)
c.set(cv2.CAP_PROP_POS_MSEC,t0*1000)
x0,y0,x1,y1=B
M=cv2.getPerspectiveTransform(np.float32([[x0,y0],[x1,y0],[x1,y1],[x0,y1]]),np.float32([[0,40],[600,40],[600,560],[0,560]]))
prev=None;out=[]
os.makedirs('kh/'+v,exist_ok=True)
while True:
    ok,f=c.read()
    t=c.get(cv2.CAP_PROP_POS_MSEC)/1000
    if not ok or t>=t1: break
    if t<t0: continue
    b=cv2.warpPerspective(f,M,(600,560),flags=cv2.INTER_AREA)
    g=cv2.cvtColor(b,cv2.COLOR_BGR2GRAY)
    d=99 if prev is None else float((cv2.absdiff(g,prev)>18).mean())*1000
    if d>0.3:
        cv2.imwrite('kh/%s/%07d.jpg'%(v,round(t*1000)),b,[1,93]); out.append([round(t,4),round(d,2)]); prev=g
    else: out.append([round(t,4),-1])
json.dump(out,open('kh/%s_%05d.json'%(v,int(t0)),'w'))
