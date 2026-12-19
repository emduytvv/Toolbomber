import time; from thu3 import *; import importlib
V=vong_
class SX(Cu):
    """goi dung code san xuat mon/vong.Doan"""
    xet=3
    def __init__(s,ten="SAN XUAT",ic=0.0): s.ten=ten; s.T=[]; s.ic=ic
    def chuan(s,c): s.d=V.Doan(c.tt,c.gia); s.t0=time.perf_counter()
    def re(s,c,v): return s.d.so_bo(v)
    def ky(s,c,v,x):
        dt=s.d.dt(v); g=s.d.loi_ich(v,dt)
        if g<.08: return None
        gan=sum(abs(e[2]/40-.5-v.ra[0]%15)+abs(e[3]/40-.5-v.ra[0]//15)<=3 for e in c.dich); return 5*g+2*s.d.phu(v,dt)-s.ic*max(gan+1-v.so_ra,0),g
    def bam(s,c,v,p): return V.Doan(c.tt,c.gia).loi_ich(v,.075)>=.08
if __name__=="__main__":
    fs=MH["train"][1::2]; cham_(fs,[M3("ban thu wc2 .08 xet3",g=.08,g2=.08,wc=2,xet=3),SX(),SX("SX it_cua .3",.3),SX("SX it_cua .8",.8)])
    # thoi gian
    import random; tr=Tr("150437"); A=[];B=[]
    for no,ids in gocs(tr):
        bo={i for i in ids if tr.B[i][3] and no-tr.B[i][0]<.95}; c=Canh(tr,no-.8,bo,{}); ds=V.tim(c.tt,toi_da=2,khien_sat=.33) if c.suat>0 else []
        if not ds: continue
        t=time.perf_counter(); d=V.Doan(c.tt); z=sorted(ds,key=d.so_bo)[-3:]; t1=time.perf_counter()
        for v in z: d.loi_ich(v,d.dt(v)); d.phu(v,d.dt(v))
        A.append(t1-t); B.append(time.perf_counter()-t1)
    A.sort();B.sort(); print("ms loc: tv %.2f p95 %.2f | xet 3: tv %.2f p95 %.2f"%tuple(1e3*z for z in (A[len(A)//2],A[int(len(A)*.95)],B[len(B)//2],B[int(len(B)*.95)])))
