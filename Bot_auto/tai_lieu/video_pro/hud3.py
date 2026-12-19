# doc mon dang chon + so con lai moi khung (v3)
import cv2,sys,numpy as np,json
t0,t1=float(sys.argv[1]),float(sys.argv[2]);cv2.setNumThreads(1)
c=cv2.VideoCapture('../v3.mov');c.set(0,t0*1000);out=[]
IC={'sam':0.1,'radar':3.5,'phitieu':6.5,'khien':18.5,'kim':23.9,'dieukhien':27.5,'loxo':88.6}
def grab(t):
    c.set(0,t*1000);return c.read()[1]
def ic(f): return cv2.cvtColor(f[846:926,1140:1230],6)
def so(f): return cv2.cvtColor(f[890:935,1296:1336],6)
T={k:ic(grab(t)) for k,t in IC.items()}
N={'6':3.5,'5':25,'4':28 if 0 else 30.9,'3':30.98,'2':30.2,'1':0.1}
D={'1':so(grab(0.1)),'2':so(grab(30.3)),'3':so(grab(6.0)),'4':so(grab(25.6)),'5':so(grab(24.9)),'6':so(grab(3.5))}
if t0<1: cv2.imwrite('so.png',np.hstack(list(D.values())))
c.set(0,t0*1000)
p=None
while True:
    ok,f=c.read();t=c.get(0)/1000
    if not ok or t>=t1: break
    a=ic(f);k=min(T,key=lambda k:cv2.absdiff(a,T[k]).mean());e=cv2.absdiff(a,T[k]).mean()
    b=so(f);n=min(D,key=lambda n:cv2.absdiff(b,D[n]).mean())
    s=(k+n) if e<14 else '-'
    if s!=p: out.append((round(t,2),s));p=s
json.dump(out,open('h3_%05d.json'%int(t0),'w'))
