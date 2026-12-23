exec(open("/private/tmp/claude-501/s/072625228524/scratchpad/soi3/s/t2.py").read().split('print("A.')[0])
from ray import DO
print("1. tru ca 4 huong, chi con dung yen; cho dung chay sau 0,12 s")
kh=[(O(c,6),.05,.9) for c in range(15)]+[(O(c,5),.12,.9) for c in range(15)]; th=TheoRay(); t=th.nhip(mk(kh),260,220,None,None,tru={0,1,2,3}); print("  tt",th.tt,"tuyen",[(p.n,p.h) for p in t.d][:4])
print("2. HET vi tru, nhip sau khong tru con chay tuyen cuu?")
import random; rd=random.Random(3); n=xau=0; vd=None
for _ in range(4000):
    kh=[(rd.randrange(NO),a,a+.6) for a in [rd.uniform(-.1,.4) for _ in range(70)]]; nn=rd.randrange(ray._D,ray._G); x,y=VT[nn]; g=rd.choice((None,0,1,2,3))
    if chong(x,y,[o for o,a,b in kh if a<=0<=b])>=316: continue
    th=TheoRay(); m=mk(kh); t=th.nhip(m,x,y,g,None)
    if th.tt!="co" or not t.d: continue
    h=next((p.h for p in t.d if p.h is not None),None); tr={h}
    t=th.nhip(mk(kh),x,y,g,None,tru=tr)
    if th.tt!="het" or t is None: continue
    n+=1; t2=th.nhip(mk(kh,now=.0085),x,y,g,None); moi=TheoRay(); t3=moi.nhip(mk(kh,now=.0085),x,y,g,None)
    if th.tt=="het" and moi.tt=="co": xau+=1; vd=vd or (nn,g,tr)
print("  bao HET vi tru:",n,"| nhip sau (het tru) van HET ma hoi moi thi CO:",xau,vd)
print("3. DO trong doan thoat bi doi thanh None = 'da tim het'")
cu=ray.TRAN_THOAT; n=sai=0
for _ in range(300):
    kh=[(rd.randrange(NO),a,a+1.) for a in [rd.uniform(.3,1.2) for _ in range(130)]]; o=rd.randrange(NO); nn=rd.randrange(ray._D,ray._G); x,y=VT[nn]; m=mk(kh)
    if not m.nut_dich(o): continue
    a=m._het(m.tim_dan(m.nut_dich(o),x,y,None,bac=1,quay=True,tran=480))
    if a is None:
        ray.TRAN_THOAT=0; b=mk(kh); b=b._het(b.tim_dan(b.nut_dich(o),x,y,None,bac=1,quay=True)); ray.TRAN_THOAT=cu; n+=1; sai+=bool(b)
print("  None:",n,"| trong do tim khong tran lai CO tuyen:",sai)
