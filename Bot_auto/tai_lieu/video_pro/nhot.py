from lib import *; import sys
cv2.setNumThreads(1)
v=sys.argv[1]
def tp(v,t,x,y):
    im,_=anh(v,t);return im[y-26:y+26,x-26:x+26]
im,_=anh('v3',54.44);cv2.imwrite('b1.png',im);
# tim tam bong trum bang mau: xanh nhat tron ~54px
T=[]
for (vv,t,x,y) in [('v3',54.44,347,432),('v3',149.0,245,333),('v1',106.9,177,446)]:
    T.append(cv2.resize(tp(vv,t,x,y),None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA))
if v=='xem': cv2.imwrite('b.png',cv2.resize(np.hstack(T),None,fx=6,fy=6));sys.exit()
f,ts=nap(v);o=[]
for i in range(0,len(f),2):
    g=cv2.resize(cv2.imread(f[i]),None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA);b=(0,0,0)
    r=np.max([cv2.matchTemplate(g,q,cv2.TM_CCOEFF_NORMED) for q in T],0)
    for _ in range(4):
        _,m,_,(x,y)=cv2.minMaxLoc(r)
        if m<.72: break
        o.append((ts[i],round(m,2),x*2+26,y*2+26));r[max(0,y-12):y+13,max(0,x-12):x+13]=-1
# gom
C=[]
for t,m,x,y in o:
    for c in C:
        if t-c[1]<.35 and abs(x-c[2])<16 and abs(y-c[3])<16: c[1]=t;c[2]=x;c[3]=y;c[4]+=1;c[5]=max(c[5],m);break
    else: C.append([t,t,x,y,1,m])
for c in C:
    if c[4]>=4: print(v,'%.2f-%.2f o(%d,%d) n%d %.2f'%(c[0],c[1],c[2]//40,(c[3]-40)//40,c[4],c[5]))
