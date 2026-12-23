exec(open("/private/tmp/claude-501/s/072625228524/scratchpad/soi3/s/t2.py").read().split('print("A.')[0])
import random,collections
rd=random.Random(4); C=collections.Counter(); vd=[]
g=ray.TheoRay._mep
def dem(m,p,h,x,y):
    z=g(m,p,h,x,y); C["goi"]+=1; C["mep %d"%z]+=1
    dc,dr=VEC[h]; gx,gy=(p.x,y) if h<2 else (x,p.y); cho=lambda q:(gx-dc*q,gy-dr*q)
    dung=m.vung_yen([cho(z),cho(z)],1,m.now,p.roi,(.3,.3)); lo=m.vung_yen([cho(z),cho(z-9.5)],1,m.now,p.roi,(.3,.3)); nut=m.vung_yen([cho(0),cho(0)],1,m.now,p.roi,(.3,.3))
    con=(p.x-x)*dc+(p.y-y)*dr
    if not dung: C["  cho dung CHAY truoc gio roi"]+=1
    elif not lo: C["  cho dung yen nhung lo toi 9,5 px thi chay"]+=1; C["     mep=%d"%z]+=1
    if not nut: C["  chinh nut p cung chay"]+=1
    return z
src=open("fz6.py").read().split('if __name__==')[0]
g0=g; exec(src)
import collections
g=g0; ray.TheoRay._mep=staticmethod(dem)
for s in range(5000,5002): SNAP.clear(); chay2(s,bd=.056,kt=.03)
for k,v in C.items(): print(k,v)
