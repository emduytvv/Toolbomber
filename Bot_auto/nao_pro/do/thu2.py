import sys; import ban_cham as bc; from ban_cham import *; from bang_dinh import du; from thu1 import Moi
def h(d): return .05 if d is None else .9 if d<-.05 else .6 if d<0 else .45 if d<.1 else .2 if d<.2 else .16
def mask(s): return sum(1<<i for i in s)
class E_:                                             # dich gia o tam o
    pass
def loi(c_l,ob,e,o,U,xau,con):
    """tang kha nang dinh cua dich e dung o o khi vung la mat na U"""
    return du(c_l,o,e,U,xau,ob,con)
class S_(object):
    __slots__=("m",)
    def __init__(s,m): s.m=m
    def __contains__(s,i): return s.m>>i&1
def loi_ich(l,ob,ds,U,G,xau,con):
    """ds=[(e,o,p)] -> tong p*(h(co qua) - h(khong qua))"""
    a=0.0
    for e,o,p in ds:
        if not U>>o&1: continue
        d1=du(l,o,e,S_(U),xau,ob,con); d0=du(l,o,e,S_(G),xau,ob,con) if G>>o&1 else None
        a+=p*(h(d1)-h(d0))
    return a
class Moi2(Moi):
    def __init__(s,ten,g=.06,g2=.06,xet=6,wc=1.0,wg=1.0,toi_da=2,giu=.05,k1=0.0): Moi.__init__(s,ten,0,0,toi_da=toi_da); s.g=g; s.g2=g2; s.xet=xet; s.wc=wc; s.wg=wg; s.k1=k1
    def chuan(s,c): pass
    def L(s,c,v,dt):
        luc=c.t+dt; U=v.vung; G=v.vung&~v.moi; con=v.no-luc; xau={i for i,z in c.tia.items() if z>luc+.1}; ds=[]
        for e,pb in c.pb(min(max(dt,0),.6)):
            o0=o_cua(e[2],e[3])
            for o,p in pb.items():
                if p>.06: ds.append((e if o==o0 else (e[0],e[1],*tam_px(o),*e[4:]),o,p*c.gia[e[0]]))
        return loi_ich(c.m[2],c.ob|set(v.day),ds,U,G,xau,con)
    def re(s,c,v):
        dt=v.gio[-1]+.075-c.t; U=v.vung; moi=v.moi; r=0.0; l=c.m[2]
        for e,pb in c.pb(min(max(dt,0),.6)):
            for o,p in pb.items():
                if v.cuoi>>o&1: r+=p
                elif U>>o&1: r+=.5*p*sum(moi>>j&1 for _,j in BEN[o] if l[j]=="0")
        return r
    def ky(s,c,v,x):
        g=s.L(c,v,v.gio[-1]+.075-c.t)
        if g<s.g: return None
        return s.wg*g*5+s.wc*s.P(c,v,v.gio[-1]+.075-c.t)+s.k1*(len(v.day)==1),g
    def bam(s,c,v,p): return s.L(c,v,.075)>=s.g2
_dat=bc.dat; LI=[0.0]; 
def cham_(fs,kieu):
    """+ loi ich ky vong theo cho dung THAT luc hien"""
    for K in kieu:
        G=[0.0,0]
        def d(tr,v,bo,c,G=G):
            th=v.gio[-1]+.075; m=tr.mau(th); l=m[2]; bo2=bo|{b[0] for b in m[5] if b[3] and tr.B[b[0]][0]>v.gio[0]-.05}; xau={z[0] for z in m[6] if z[1]>0}; ob={b[1] for b in m[5] if b[0] not in bo2}|set(v.day)
            G[0]+=loi_ich(l,ob,[(e,o_cua(e[2],e[3]),1.0) for e in tr.dich(m)],v.vung,v.vung&~v.moi,xau,v.no-th); return _dat(tr,v,bo,c)
        bc.dat=d; T=bang(fs,[K]); n=T[0]["tha"]; print(f"      loi ich ky vong tong {G[0]:.1f} may dinh them, moi qua {G[0]/max(n,1):.3f}",flush=True)
    bc.dat=_dat
if __name__=="__main__":
    fs=MH["train"][::2] if len(sys.argv)<2 else MH[sys.argv[1]]
    cham_(fs,[Cu(),Moi("phu: .1 .1",.1,.1),Moi2("loi ich .04",.04,.04),Moi2("loi ich .08",.08,.08),Moi2("loi ich .12",.12,.12),Moi2("loi ich .08 xet 20",.08,.08,xet=20),Moi2("loi ich .08 wc0",.08,.08,wc=0),Moi2("loi ich 0",0.001,0.001),Moi2("day 1 .08",.08,.08,toi_da=1)])
