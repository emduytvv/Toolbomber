exec(open("/private/tmp/claude-501/s/072625228524/scratchpad/soi2/s/fz2.py").read().split('if __name__==')[0])
C=collections.Counter(); gc=ray.Mang.cuu; g=ray.TheoRay._loi_san_con; px=ray.TheoRay._phan_xa
def c(self,x,y,giu,mien=0.):
    C["cuu"]+=1; C["cuu ma tim du CO"]+=any(self._het(self.tim_dan(None,x,y,giu,bac=b,quay=True,khan=1)) is not None for b in (0,1,2)); return gc(self,x,y,giu,mien)
def f(self,m,x,y,giu):
    z=g(self,m,x,y,giu); C["dung loi san"]+=z is not None; return z
def h(self,m,x,y,giu):
    z=px(self,m,x,y,giu); C["phan xa"]+=1; C["phan xa None"]+=z is None; return z
ray.Mang.cuu=c; ray.TheoRay._loi_san_con=f; ray.TheoRay._phan_xa=h
for s in range(0,300): chay2(s,bd=.116,kt=.03)
print(dict(C))
