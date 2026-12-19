"""mo hinh DI CHUYEN cua may: phan bo o sau dt giay. fit tren tran TRAIN"""
import sys; from chung import *; from math import log; import random
def phan_bo(l,ob,ng,x,y,v,h,dt,c):
    """{o: xac suat}. c=(a thang,b re,q quay,z dung,w nguy,s dung yen tiep)"""
    a,b_,q_,z,w,s=c; i=o_cua(x,y); cx,cy=tam_px(i); ra={}; q=v*dt
    def di(n,vao,con,p):
        # dang o tam o n, con lai `con` px
        if con<=0 or p<.01: ra[n]=ra.get(n,0)+p; return
        W=[]; tong=z*(w if n in ng else 1.0)
        for g,j in BEN[n]:
            if l[j]!="0" or j in ob: continue
            k=(a if g==vao else q_ if vao is not None and g==vao^1 else b_)*(w if j in ng else 1.0); W.append((g,j,k)); tong+=k
        if not W or tong<=0: ra[n]=ra.get(n,0)+p; return
        ra[n]=ra.get(n,0)+p*z*(w if n in ng else 1.0)/tong
        for g,j,k in W:
            if con<20: ra[n]=ra.get(n,0)+p*k/tong
            elif con<=40: ra[j]=ra.get(j,0)+p*k/tong
            else: di(j,g,con-40,p*k/tong)
    if h is None:
        st=s*(w if i in ng else 1.0); ra[i]=min(st,.98); di(i,None,q,1-ra[i]); return ra
    dc,dr=VEC[h]; e=(x-cx)*dc+(y-cy)*dr
    if e<=0: 
        if q<=-e: return {i:1.0}
        di(i,h,q+e,1.0); return ra
    j=next((j for g,j in BEN[i] if g==h),None)
    if j is None or l[j]!="0" or j in ob: di(i,h,max(q-e,0),1.0); return ra
    if q<20-e: return {i:1.0}
    if q<=40-e: return {j:1.0}
    di(j,h,q-(40-e),1.0); return ra
NO=2.975
def nguy(tr,m,han=1.6):
    """o se no trong `han` giay + tia dang chay: cai may thay duoc"""
    r={z[0] for z in m[6]}
    for b in m[5]:
        B=tr.B[b[0]]
        if B[0]+NO-m[0]<han: r|=phu(m[2],b[1],B[2] or 8)
    return r
def mau_fit(fs,dts=(.3,.45),cach=.35):
    X=[]
    for f in fs:
        tr=Tr(f); t=tr.T[0]+8
        while t<tr.T[-1]-1:
            m=tr.mau(t); ob={b[1] for b in m[5]}; ng=nguy(tr,m)
            for e in tr.dich(m):
                for dt in dts:
                    q=tr.mau(t+dt); e2=next((z for z in q[4] if z[0]==e[0]),None)
                    if e2 and not e2[6] and not e2[9] and abs(e2[2]-e[2])+abs(e2[3]-e[3])<40*4: X.append((m[2],ob,ng,e[2],e[3],max(33.3*e[4],120),H.get(e[5]),dt,o_cua(e2[2],e2[3])))
            t+=cach
    return X
def diem(X,c): return sum(log(max(phan_bo(*x[:8],c).get(x[8],0),.01)) for x in X)/len(X)
def fit(X,c=(1.0,.35,.15,.1,.3,.7)):
    best=diem(X,c); c=list(c)
    for vong_ in range(3):
        for k in range(1,6):
            for he in (.5,.7,.85,1.2,1.5,2.0):
                d=c[:]; d[k]*=he
                if k in(4,) and d[k]>1.5 or k==5 and d[k]>.98: continue
                z=diem(X,d)
                if z>best+1e-5: best,c=z,d
    return c,best
if __name__=="__main__":
    ds=sorted(os.path.basename(p)[:-4] for p in glob.glob(G+"*.pkl")); GIU={"150437","150751","232433","232748"}; con=[f for f in ds if f not in GIU]; train=con[::2]; test=con[1::2]+sorted(GIU); print("TRAIN",train,"\nTEST",test)
    random.seed(1); X=mau_fit(train); random.shuffle(X); Y=mau_fit(test); random.shuffle(Y); X1=X[:5000]; c,b=fit(X1); print("c",[round(z,3) for z in c],"train",round(b,3),"test",round(diem(Y[:8000],c),3))
    # so voi doan thang cu: ty le dung o
    def dung_thang(x):
        l,ob,ng,px,py,v,h,dt,o=x
        if h is None: return o_cua(px,py)==o
        m=(0,0,l,None,None,[(0,i) for i in ob]); return o_cua(*di_thang(m,(0,0,px,py,v/33.3,{0:"Right",1:"Left",2:"Down",3:"Up"}[h]),dt))==o
    for dt in (.3,.45):
        Z=[x for x in Y if x[7]==dt][:6000]; print("dt",dt,"n",len(Z),"doan thang dung",round(sum(map(dung_thang,Z))/len(Z),3),"mo hinh: o dinh dung",round(sum(max((p:=phan_bo(*x[:8],c)),key=p.get)==x[8] for x in Z)/len(Z),3),"p TB cua o that",round(sum(phan_bo(*x[:8],c).get(x[8],0) for x in Z)/len(Z),3))
    import json; json.dump(dict(c=c,train=train,test=test),open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"mh.json"),"w"))
