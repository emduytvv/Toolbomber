src=open("fz6.py").read().split('if __name__==')[0]; exec(src)
import sys
from copy import copy
goc=TheoRay.nhip
def nhip(self,m,x,y,giu,dich,**k):
    t=goc(self,m,x,y,giu,dich,**k)
    if VA and t is not None and t.bac==2 and m.lua and not (t.bi or t.cuu):
        n=copy(m); n.khoang=[[(a+.04,b) for a,b in q if b>a+.04] if q else q for q in m.khoang]; n._tg={}; t.vet=lambda h:n.vet_chong(x,y,giu,h)
    return t
TheoRay.nhip=nhip
L=[int(z) for z in sys.argv[1].split(",")] if "," in sys.argv[1] else range(*map(int,sys.argv[1].split("-")))
R={}; doi=collections.Counter()
for VA in (False,True):
    globals()["VA"]=VA; n=0; s_=[]
    for s in L:
        SNAP.clear(); h,D,_=chay2(s,bd=.056,kt=.03); 
        if h: s_.append((s,len(h),max(z[3] for z in h)))
        if not VA:
            for z in SNAP:
                if z[2] is not None and z[2].bac==2 and z[8]=="co":
                    p=next((p.h for p in z[2].d[min(z[2].k,len(z[2].d)-1):] if p.h is not None),None); doi["nhip bac 2"]+=1; doi["  vet bac phim cua tuyen"]+=p is not None and z[1].vet_chong(z[3],z[4],z[5],p)>=316
    print("va",VA,"canh dinh",len(s_),s_)
print(dict(doi))
