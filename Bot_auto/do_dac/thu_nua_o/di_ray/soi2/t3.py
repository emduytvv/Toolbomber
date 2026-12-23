exec(open("/private/tmp/claude-501/s/072625228524/scratchpad/soi2/s/t2.py").read().split('print("A.')[0])
import mo_phong as mp
print("G. KEO khi loi qua nut giua o: o cheo truoc bi chan, hang minh chay")
def lo(px):
    B=mp.Than(400,228.5); B.bom({O(11,6)}); B.di(0,20+px,"0"*NO,{O(11,6)}) if 0 else None
    B=mp.Than(400,228.5); B.cu=set(); B.bom({O(11,6)}); B.di(0,20+px,"0"*NO,{O(11,6)}); return B.x,B.y
for a in (.2,):
    kh=[(O(c,5),a,.9) for c in range(15)]; m=mk(kh,bong=[O(11,6)])
    for bac in (0,1):
        t=m.tim([nut_n(10,5)],395,228.5,0,bac=bac,can_sach=False)
        print("  bac",bac,"tuyen",t and [p for p in t.d],"kiem",t and m.kiem(t,395,228.5))
        n=nut_n(10,5); print("   _dung_duoc",m._dung_duoc(n,0,.3,bac),"truot",m.truot(n,0),"troi",m.troi(n,0,bac,1),"nguy",m.nguy(n,bac))
for px in (0,2.7,5.6,7.1,9.5): x,y=lo(px); print("  loi %.1f px -> (%.1f,%.1f) S=%.0f"%(px,x,y,chong(x,y,[O(c,5) for c in range(15)])))
print("H. mat co vua cat khi tim lai tu cho dung")
import random
rd=random.Random(5);n=xau=0;vd=None
for k in range(3000):
    b={rd.randrange(NO) for _ in range(30)}; m=Mang([True]*NO,b,[()]*NO,0.,V); a,z=rd.randrange(NO),rd.randrange(NO)
    if a in b or z in b or not m.nut_dich(a) or m.nut_dich(a)[0]<NO or not m.nut_dich(z): continue
    t=m.tim(m.nut_dich(z),tu=(m.nut_dich(a)[0],0.,0))
    if t is None: continue
    for q in range(1,len(t.d)):
        if t.d[q].n>=0 and t.d[q].n<ray._G and t.d[q-1].n<0:       # vua lat xong
            p=t.d[q]; n+=1
            for z2 in rd.sample(range(NO),6):                          # dich doi NGAY sau lat, tuyen hong -> _tim_tu_cho
                if z2 in b or not m.nut_dich(z2): continue
                u=m.tim(m.nut_dich(z2),p.x,p.y,p.h)
                if u is None: continue
                for i,w in enumerate(u.d):
                    if w.n>=ray._G and m.co(w.n)==1: break
                    if i and w.n<0 and u.d[i-1].n>=0: xau+=1; vd=vd or (sorted(b),p,u.d); break
            break
print("  so lan lat",n,"| tim lai tu cho dung ra tuyen lat lien lan 2:",xau); print("  vd",vd and vd[1:])
print("I. mon hai o cheo: code coi nhu tuong")
di=[True]*NO; di[O(7,6)]=False; m=Mang(di,(),[()]*NO,0.,V,(),"0"*NO); print("  G:",m.co(nut_g(6,5,0)),"vet_di (keo ve giua lan):",m.vet_di(277,215,2,20))
print("J. san gap + bac 2"); print("  BAC2 thu bien them",BAC[2][3])
print("K. sua_song khong tinh phim cu con troi")
