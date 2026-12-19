from thu2 import *
class M3(Moi2):
    def __init__(s,ten,cong=None,**k): Moi2.__init__(s,ten,**k); s.cong=cong
    def ky(s,c,v,x):
        dt=v.gio[-1]+.075-c.t; g=s.L(c,v,dt); P=s.P(c,v,dt)
        if g<s.g and (s.cong is None or P<s.cong): return None
        return s.wg*g*5+s.wc*P,g
    def bam(s,c,v,p): return s.L(c,v,.075)>=s.g2 or s.cong is not None and s.P(c,v,.075)>=s.cong
if __name__=="__main__":
    fs=MH["train"][1::2]
    cham_(fs,[Cu(),M3("wc1 .08",g=.08,g2=.08),M3("wc2 .08",g=.08,g2=.08,wc=2),M3("wc4 .08",g=.08,g2=.08,wc=4),M3("wc2 .05/.12",g=.05,g2=.12,wc=2),M3("wc2 .12 hoac P .5",g=.12,g2=.12,wc=2,cong=.5),M3("wc2 .2 hoac P.5",g=.2,g2=.2,wc=2,cong=.5),M3("wc2 xet3",g=.08,g2=.08,wc=2,xet=3),M3("wc2 xet4",g=.08,g2=.08,wc=2,xet=4)])
