exec(open("/private/tmp/claude-501/s/072625228524/scratchpad/soi3/s/t2.py").read().split('print("A.')[0])
print("tru {3}: than dung NGAY tren nut giua o so voi lech 1 px")
kh=[(O(c,6),.05,.9) for c in range(15)]+[(O(c,5),.12,.9) for c in range(15)]
for x,y in ((260,220),(260,221.5),(261,220),(260,219)):
    for tr in ({3},{0},{3,2}):
        th=TheoRay(); la=lai_ray.LaiRay(); m=mk(kh); t=th.nhip(m,x,y,None,None,tru=tr); h=la.nhip(t,x,y,None,0.,V); print("  ",(x,y),"tru",tr,"tt",th.tt,th.ly,[(p.n,p.h) for p in t.d][:4],"phim",h)
import random
rd=random.Random(9); n=sai=0; vd=[]
for _ in range(3000):
    kh=[(rd.randrange(NO),a,a+.6) for a in [rd.uniform(.03,.5) for _ in range(80)]]; i=rd.randrange(NO); x,y=VT[i] if rd.random()<.5 else VT[rd.randrange(ray._D,ray._G)]; g=None
    th=TheoRay(); m=mk(kh); t=th.nhip(m,x,y,g,None)
    if th.tt!="co": continue
    h=next((p.h for p in t.d if p.h is not None),None)
    if h is None: continue
    t=th.nhip(mk(kh),x,y,g,None,tru={h}); 
    if th.tt!="het": continue
    n+=1
    # co loi song nao bat dau bang phim khac: thu bam tung phim con lai 1 nhip roi thoat
    m=mk(kh); ok=[q for q in range(4) if q!=h and m.vet_chong(x,y,g,q)<316 and (z:=m.phim_song(x,y,g,q)) is True]
    if ok: sai+=1; len(vd)<3 and vd.append((x,y,h,ok,th.ly,t and [(p.n,p.h) for p in t.d][:3]))
print("tt=het vi tru 1 phim:",n,"| trong do phim khac van song (phim_song True):",sai,vd)
