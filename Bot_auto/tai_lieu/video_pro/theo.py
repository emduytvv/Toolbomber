from lib import *
import sys,pickle
cv2.setNumThreads(1)
# tam than = (x giua, y = chan - 19); mau 48 x 58, goc tren trai = (cx-24, dinh mu-2)
HUONG='FBLR'  # F mat xuong, B quay len, L trai, R phai
def tai():
    return pickle.load(open('sp.pkl','rb'))
def inl(im,t,m,x,y):
    h,w=t.shape[:2]
    if x<0 or y<0 or x+w>im.shape[1] or y+h>im.shape[0]: return 0
    g=np.abs(im[y:y+h,x:x+w].astype(np.int16)-t).max(2)<48
    dk=m&(t.max(2)<105); hat=m&~dk
    a,b=float(g[dk].mean()),float(g[hat].mean())
    return .5*a+.5*b if min(a,b)>.42 else .5*min(a,b)
def tim(im,TP,box=None,loai=()):
    # tim o ti le 1/2 roi tinh chinh; tra (diem, x, y, huong)
    best=(0,0,0,'?')
    x0,y0,x1,y1=box if box else (0,0,im.shape[1],im.shape[0])
    x0-=x0%2;y0-=y0%2
    sub=im[y0:y1,x0:x1]
    if sub.shape[0]<62 or sub.shape[1]<52: return best
    sub=cv2.resize(sub[:sub.shape[0]//2*2,:sub.shape[1]//2*2],None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA).astype(np.float32)
    for d,(t,m) in TP.items():
        t2=cv2.resize(t.astype(np.float32),None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA);m2=(cv2.resize(m.astype(np.float32),None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA)>.7).astype(np.float32)
        r=cv2.matchTemplate(sub,t2,cv2.TM_SQDIFF,mask=np.repeat(m2[...,None],3,2))
        for _ in range(2 if box else 5):
            mv,_,(px,py),_=cv2.minMaxLoc(r)
            if mv>=1e17: break
            r[max(0,py-5):py+6,max(0,px-5):px+6]=1e18
            X,Y=px*2+x0,py*2+y0
            if any(abs(X-a)<14 and abs(Y-b)<14 for a,b in loai): continue
            s,X,Y=max((inl(im,t,m,X+i,Y+j),X+i,Y+j) for i in (-2,-1,0,1,2) for j in (-2,-1,0,1,2))
            if s>best[0]: best=(s,X,Y,d)
    return best
PAD=30
def vien(im): return cv2.copyMakeBorder(im,PAD,PAD,PAD,PAD,cv2.BORDER_CONSTANT,value=(170,90,20))
if __name__=='__main__':
    v,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);SP=tai();f,ts=nap(v);out=[]
    L={k:[] for k in 'AB'}
    if v=='v2': L=pickle.load(open('idle_v2.pkl','rb'))
    last={'A':None,'B':None}
    for i in range(a,min(b,len(f))):
        im=vien(cv2.imread(f[i]));row=[ts[i]]
        for p in 'AB':
            TP=SP[v+p];r=(0,0,0,'?')
            if last[p]: 
                x,y=last[p]; r=tim(im,TP,(max(0,x-35),max(0,y-35),min(660,x+83),min(620,y+93)),L[p])
            if r[0]<.64:
                q=tim(im,TP,None,L[p])
                if q[0]>r[0]+(.05 if last[p] else 0): r=q
            if r[0]>=.6: last[p]=(r[1],r[2])
            row+= [round(r[0],3),r[1]-PAD+24,r[2]-PAD,r[3]]
        out.append(row)
    pickle.dump(out,open('n_%s_%05d.pkl'%(v,a),'wb'))
