import sys
src=open("fz2.py").read().split('if __name__==')[0]
IN="""h=la.nhip(r,B.x,B.y,giu,t,V*toc)
        if A_<=t<=B_: print(round(t,3),giu,'->',h,'|',LOG[-6:],'doi',r.doi,'lui',r.lui,[(p.n,round(p.x),p.y,p.h,round(p.den-t,3),round(p.roi-t,3)) for p in r.d[:3]])
        LOG.clear()"""
src=src.replace("h=la.nhip(r,B.x,B.y,giu,t,V*toc)",IN); LOG=[]; A_,B_=float(sys.argv[2]),float(sys.argv[3]); exec(src)
def boc(f,ten):
    def g(self,*a):
        z=f(self,*a); LOG.append((ten,z)); return z
    return g
for ten in ('_nhip','_chay','_nhich_doi','_dung','_doi_phim'): setattr(lai_ray.LaiRay,ten,boc(getattr(lai_ray.LaiRay,ten),ten))
chay2(int(sys.argv[1]),bd=.056,kt=.03)
