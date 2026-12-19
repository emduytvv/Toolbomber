import sys; from ban_cham import *
class Moi(Cu):
    """P = tong xac suat co dich DUNG TRONG phan chi qua cuoi phu them, tru vung moi bom dang nam + tia, luc qua HIEN"""
    def __init__(s,ten,ng=.3,ng2=.2,xet=99,wp=0.0,wre=0.0,tru=True,giu=.1,toi_da=2,doi=.0): s.ten=ten; s.ng=ng; s.ng2=ng2; s.xet=xet; s.wp=wp; s.wre=wre; s.tru=tru; s.toi_da=toi_da; s.doi=doi
    def P(s,c,v,dt):
        luc=c.t+dt; kh=v.cuoi
        if s.tru: kh&=~c.khac(v,luc)
        if not kh: return 0.0
        q=1.0; tong=0.0
        for e,pb in c.pb(min(max(dt,0),.6)):
            p=sum(z for i,z in pb.items() if kh>>i&1); tong+=min(p,1)*c.gia[e[0]]; q*=1-min(p,1)
        return 1-q
    def chuan(s,c):
        if s.wre: Cu.chuan(s,c)
    def re(s,c,v): return 3*s.P(c,v,v.gio[-1]+.075-c.t)+(s.wre*Cu.re(s,c,v) if s.wre else 0)-s.doi*(v.gio[0]-c.t)
    def ky(s,c,v,x):
        P=s.P(c,v,v.gio[-1]+.075-c.t)
        if P<s.ng: return None
        if s.wp: x+=s.wp*min(sum(vong_.cham(c.tt,v).values()),1.5)
        return x,P
    def bam(s,c,v,p): return s.P(c,v,.075)>=s.ng2
if __name__=="__main__":
    d=MH; fs=[f for f in d["train"]]
    bang(fs,[Cu()]+[Moi(f"moi ng {a} {b}",a,b) for a,b in ((.0,.0),(.1,.05),(.1,.1),(.2,.1),(.2,.2),(.3,.2),(.3,.3),(.4,.3),(.5,.4))]+[Moi("moi .2 .2 KHONG tru vung khac",.2,.2,tru=False),Moi("moi .2 .2 day 1",.2,.2,toi_da=1)],True)
