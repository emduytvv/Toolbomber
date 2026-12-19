"""P(may dinh | giay du de ra) tai con = 0,30 s truoc MOI cum no; tach may vua thay qua moi (< 0,15 s) voi biet tu truoc"""
import sys,json; from ban_cham import *; from ai_dinh_f import dinh
BIN=[-9,-.25,-.15,-.05,.0,.05,.1,.15,.2,9]
def du(l,o,e,tat,xau,ob,con):
    """giay du neu chay ngay: con - quang toi o sach gan nhat / toc. tinh lech trong o"""
    if o not in tat: return None
    x,y=e[2],e[3]; v=max(33.3*e[4],120); cx,cy=tam_px(o); tot=9.0; thay={o}; hang=[(o,0,None)]
    while hang:
        i,b,h0=hang.pop(0)
        if b>6: continue
        for h,j in BEN[i]:
            if j in thay or l[j]!="0" or j in ob: continue
            thay.add(j); g=h if h0 is None else h0
            if j not in tat and j not in xau:
                le=(x-cx)*VEC[g][0]+(y-cy)*VEC[g][1]; tot=min(tot,max((b+1)*40-20-le,0)/v)
            elif j in tat: hang.append((j,b+1,g))
        if tot<(b*40-20)/v: break
    return con-tot
def lay(fs,con=.30):
    X=[]
    for f in fs:
        tr=Tr(f)
        for no,ids in gocs(tr):
            m=tr.mau(no-con); l=m[2]
            if m[1]<10 or m[3][9]: continue
            vg=set(); moi=set()
            for q in m[5]:
                if q[0] in ids:
                    z=phu(l,q[1],tr.B[q[0]][2] or 8); vg|=z
                    if m[0]-tr.B[q[0]][0]<.15: moi|=z
            cu=set()
            for q in m[5]:
                if q[0] in ids and m[0]-tr.B[q[0]][0]>=.15: cu|=phu(l,q[1],tr.B[q[0]][2] or 8)
            xau={z[0] for z in m[6] if z[1]>0}; ob={q[1] for q in m[5]}
            for e in tr.dich(m):
                o=o_cua(e[2],e[3]); h=dinh(tr,e[0],no)
                if o not in vg: X.append((None,False,h,o)); continue
                d0=du(l,o,e,vg,xau,ob,con); d1=du(l,o,e,cu,xau,ob,con) if o in cu else None
                X.append((d0,d1 is None or d1-d0>.05,h,o))
    return X
def in_(X,ten):
    print(ten,"ngoai",sum(x[2] for x in X if x[0] is None),"/",sum(x[0] is None for x in X)); ra={}
    for mo in (False,True):
        r=[]
        for a,b in zip(BIN,BIN[1:]):
            z=[x[2] for x in X if x[0] is not None and x[1]==mo and a<=x[0]<b]; r.append((sum(z),len(z)))
        print("   ","qua moi lam kho ra hon" if mo else "biet tu truoc       "," ".join(f"[{a},{b}) {u}/{n}={100*u/max(n,1):.0f}%" for a,b,(u,n) in zip(BIN,BIN[1:],r))); ra[str(mo)]=r
    return ra
if __name__=="__main__":
    r=in_(lay(MH["train"]),"TRAIN"); in_(lay(MH["test"]),"TEST"); n=0
