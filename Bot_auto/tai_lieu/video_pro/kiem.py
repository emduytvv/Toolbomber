import random
from dl import *; from lib import *
random.seed(11);C=[]
for v,k,a,b,w,l in TRAN:
    n={'V1':14,'V2':12}.get(k,8)
    f,ts=nap(v);I=[i for i,t in enumerate(ts) if a<t<b and not(v=='v3' and 161.42<t<162.80)];C+=[(v,k,i) for i in random.sample(I,n)]
R=[]
for v,k,i in C:
    P,B,E,d=tat(v);t0_=nap(v)[1][i];i=int(np.argmin(abs(P['t']-t0_)));t=P['t'][i];im=anh(v,t)[0]
    for x in B:
        if x['t0']<=t<x['t1']:
            col=(0,0,255) if x['chu']=='A' else (255,0,255);X,Y=x['c']*40,40+x['r']*40
            cv2.rectangle(im,(X+2,Y+2),(X+38,Y+38),col,2);
            if x['dk']: cv2.putText(im,'DK',(X+8,Y+26),0,.5,(255,255,255),2)
    ti=d['TI'][i]>.5
    for r,c in zip(*np.where(ti)):
        if not any(x['c']==c and x['r']==r and x['t0']<=t<x['t1'] for x in B): cv2.circle(im,(c*40+20,r*40+60),4,(0,0,255),-1)
    for p,col in (('A',(255,255,255)),('B',(0,255,0))):
        x,y=P[p]['x'][i],P[p]['y'][i]
        if np.isfinite(x): cv2.drawMarker(im,(int(x),int(y+40)),col,cv2.MARKER_CROSS,26,3);cv2.putText(im,p,(int(x)+8,int(y)+36),0,.6,col,2)
    cv2.putText(im,'%s %.2f'%(k,t),(3,20),0,.8,(0,255,255),2);R.append(cv2.resize(im,None,fx=.62,fy=.62,interpolation=cv2.INTER_AREA))
print(len(R))
for j in range(0,len(R),18):
    q=R[j:j+18]
    while len(q)%6:q.append(q[0]*0)
    cv2.imwrite('kiem_%d.jpg'%(j//18),np.vstack([np.hstack(q[m:m+6]) for m in range(0,len(q),6)]),[1,88])
