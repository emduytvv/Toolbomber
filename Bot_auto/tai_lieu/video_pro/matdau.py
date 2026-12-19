from dl import *; from lib import *
R=[]
for v,k,a,b,w,l in TRAN:
    P,B,E,d=tat(v);t=P['t']
    for p in 'AB':
        ok=P[p]['ok'];i=np.searchsorted(t,a);e=np.searchsorted(t,b+1)
        while i<e:
            if not ok[i]:
                j=i
                while j<len(t)-1 and not ok[j]: j+=1
                if t[j]-t[i]>.17 and i>0:
                    z=i-1
                    while z>0 and not ok[z]: z-=1
                    x,y=N_x=P[p]['x'][z],P[p]['y'][z]
                    row=[]
                    for u in np.linspace(t[i]-.05,t[j]+.03,5):
                        im=cv2.copyMakeBorder(anh(v,u)[0],60,60,60,60,0);X,Y=int(x)+60,int(y)+100
                        row.append(cv2.resize(im[max(0,Y-60):Y+60,max(0,X-60):X+60],(75,75)))
                    g=np.hstack(row);cv2.putText(g,'%s%s %.1f-%.1f'%(k,p,t[i],t[j]),(2,10),0,.36,(255,255,255),2);cv2.putText(g,'%s%s %.1f-%.1f'%(k,p,t[i],t[j]),(2,10),0,.36,(0,0,255),1);R.append(g)
                i=j
            i+=1
print(len(R));n=5
while len(R)%n:R.append(R[0]*0)
for q in range(0,len(R),100):
    z=R[q:q+100];cv2.imwrite('md%d.jpg'%(q//100),np.vstack([np.hstack(z[i:i+n]) for i in range(0,len(z),n)]),[1,90])
