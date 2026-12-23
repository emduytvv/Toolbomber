exec(open("/private/tmp/claude-501/s/072625228524/scratchpad/soi3/s/t2.py").read().split('print("A.')[0])
import random
for ten,le in (("dung tren nut",0),("lech ngau nhien toi 6 px",6)):
    rd=random.Random(9); n=sai=mot=0; hoi=0; ly={}
    for _ in range(6000):
        kh=[(rd.randrange(NO),a,a+.6) for a in [rd.uniform(.03,.5) for _ in range(80)]]; i=rd.randrange(ray._D,ray._G); x,y=VT[i]; g=rd.choice((None,0,1,2,3))
        if le: x+=rd.uniform(-2.5,2.5) if i<ray._N else rd.uniform(-19,19); y+=rd.uniform(-19,19) if i<ray._N else rd.uniform(-2.3,2.3); x=min(max(x,20),580); y=min(max(y,20),500)
        th=TheoRay(); m=mk(kh); t=th.nhip(m,x,y,g,None)
        if th.tt!="co": continue
        h=next((p.h for p in t.d if p.h is not None),None)
        if h is None: continue
        hoi+=1; t=th.nhip(mk(kh),x,y,g,None,tru={h})
        if th.tt!="het": continue
        n+=1; m=mk(kh); ok=[q for q in range(4) if q!=h and m.vet_chong(x,y,g,q)<316 and m.phim_song(x,y,g,q) is True]; sai+=bool(ok)
        if ok: ly[th.ly]=ly.get(th.ly,0)+1
    print(ten,"| hoi",hoi,"tt=het",n,"trong do phim khac con song",sai,ly)
