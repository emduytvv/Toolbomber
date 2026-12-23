exec(open("/private/tmp/claude-501/s/072625228524/scratchpad/soi2/s/t2.py").read().split('print("A.')[0])
import mo_phong as mp, pickle
from ray import DO
print("1. thung sap vo: khoang cua o thung rong")
luoi=list("0"*NO); luoi[O(6,5)]="1"; luoi[O(7,5)]="2"; luoi="".join(luoi); K=[[] for _ in range(NO)]
for r in (6,7,8): K[O(7,r)]=[(.03,.7)]
m=Mang([c=="0" for c in luoi],{O(7,8)},K,0.,V,(),luoi); x,y=277,260
print("  nhich_duoc(len)",m.nhich_duoc(x,y,3,20.),"vet_chong giu len",m.vet_chong(x,y,3,3),"phim_song",m.phim_song(x,y,3,3)); l2=luoi[:O(7,5)]+"0"+luoi[O(7,5)+1:]
B=mp.Than(x,y); B.cu=set(); B.di(3,14,l2,set()); print("  thung vo, giu len 5 khung ->",B.x,B.y,"S=%.0f"%chong(B.x,B.y,[O(7,r) for r in (6,7,8)]))
N=pickle.load(open("/private/tmp/claude-501/s/072625228524/scratchpad/ray_goi1/san_100307.pkl","rb"))["N"]; a=b=0
for n in N[::20]:
    for i in range(NO):
        if n["luoi"][i]=="2":
            a+=1; b+=bool(n["khoang"][i])
print("  san that 100307: luot o thung",a,"co lich",b)
# thung ma canh do co tia da bao toi
k=0;kk=0
for n in N[::20]:
    for i in range(NO):
        if n["luoi"][i]=="2":
            ke=[j for j in ray._KE_O[i] if n["khoang"][j] and n["luoi"][j]=="0"]; k+=bool(ke); kk+=bool(ke) and bool(n["khoang"][i])
print("  thung co o ke sap chay:",k,"trong do o thung co lich:",kk)
print("2. HET ket luan luc co tru dung lai cho nhip sau khong tru")
kh=[(O(c,6),.05,.9) for c in range(15)]+[(O(c,5),.12,.9) for c in range(15)]
for x,y,g in ((277,220,None),(277,215,3),(260,220,None)):
    th=TheoRay(); m=mk(kh); t=th.nhip(m,x,y,g,None); print("  khong tru:",th.tt,th.ly,[p.h for p in t.d][:3]); song=t.d[0].h
    th=TheoRay(); la=lai_ray.LaiRay(); m=mk(kh); t=th.nhip(m,x,y,g,None); h0=la.nhip(t,x,y,g,0.,V)
    for tr in ({h0},{h0,3,2},{0,1,2,3}):
        m=mk(kh); t=th.nhip(m,x,y,g,None,tru=tr); print("   tru",tr,th.tt,th.ly,t and (t.cuu,[p.h for p in t.d][:3]),"phim",la.nhip(t,x,y,g,0.,V))
    for q in (1,2,3):
        m=mk(kh,now=.0095*q); t=th.nhip(m,x,y,g,None); print("   nhip sau",q,"(khong tru)",th.tt,th.ly,"dem",th.dem.get("bi"), "| tim lai doc lap:", TheoRay().nhip(mk(kh,now=.0095*q),x,y,g,None).cuu)
print("3. thoat voi sach <= 12 o dang chay sap tat")
m=mk([(O(8,5),-.3,.1),(O(8,6),-.3,.1),(O(8,4),-.3,.1),(O(9,5),-.3,.1),(O(7,5),-.3,.1)]); print("  sach={8,5} (tat sau 0,1 s):",m.thoat(100,220,None,{O(8,5)}),"| tim khong loc som:",m._het(m.tim_dan(None,100,220,None,bac=1,quay=True,loc={O(8,5)})))
print("4. loi san cu: than da di ngang 25 px, diem dau n = -1")
m=mk([(O(9,3),.2,.9)]); t=m._het(m.tim_dan(None,260,220,None,bac=1,quay=True)); print("  tuyen",t.d); 
for dx,dy in ((0,-15),(0,15),(-12,0),(0,-30)): print("   than",260+dx,220+dy,m.kiem(t,260+dx,220+dy,giu=None))
