exec(open("/private/tmp/claude-501/s/072625228524/scratchpad/soi2/s/t2.py").read().split('print("A.')[0])
import mo_phong as mp
print("L. ep phim vao cho ket, bom o cheo no -> truot vao chinh tia cua no")
luoi=list("0"*NO); luoi[O(6,5)]="1"; di=[c=="0" for c in luoi]; b=O(7,5)
K=[[] for _ in range(NO)]
for r in range(5,10): K[O(7,r)]=[(.05,.9)]
m=Mang(di,{b},K,0.,V,(),"".join(luoi)); x,y=277,260
print("  S dung yen %.0f | vet_di len:"%chong(x,y,[O(7,r) for r in range(13)]),m.vet(x,y,3,20,m.the_gioi(9)[-1]),"| nhich_duoc(len)=",m.nhich_duoc(x,y,3,20.,0.),"vung nguy cot 7 tu 0,05")
B=mp.Than(x,y); B.cu={b}; B.bom({b}); B.di(3,9.,"".join(luoi),{b}); print("  truoc no:",B.x,B.y); B.bom(set()); B.di(3,14.,"".join(luoi),set()); print("  sau no, giu phim 5 khung:",B.x,B.y,"S=%.0f"%chong(B.x,B.y,[O(7,r) for r in range(13)]))
print("M. than da toi cuoi tuyen (lech) / dang doi xa nut: kiem khong nhin cho DUNG THAT")
kh=[(O(0,r),.02,.9) for r in range(HANG)]                       # chi cot 0 chay
m=mk([]); t=m.tim([nut_d(0,9,0)],40-3,380-5,2); 
t2=Tuyen([Diem(nut_d(0,9,0),37.,380.,-.1,INF,1)],None); m=mk([(O(0,10),.0,.9)]); print("  than (20,412), tuyen cuoi D(37,380): kiem",m.kiem(t2,20,412),"S that %.0f"%chong(20,412,[O(0,10)]))
la=lai_ray.LaiRay(); t2.moi=False; t2.nhich_duoc=lambda h,px=15.,le=0.: m.nhich_duoc(20,412,h,px,le); print("  phim:",la.nhip(t2,20,412,None,0.,V))
t3=Tuyen([Diem(nut_d(1,2,1),83.,100.,.05,.8,3),Diem(nut_d(1,1,1),83.,60.,.92,INF,3)],None); m=mk([(O(1,2),.0,.7),(O(2,2),.0,.7),(O(1,1),.0,.7),(O(2,1),.0,.7)]); 
kh=[(O(c,3),.02,.7) for c in range(15)]; m=mk(kh)
t3=Tuyen([Diem(nut_g(6,3,0),277.,188.5,.05,.8,2),Diem(nut_d(6,4,0),277.,220.,.9,INF,2)],None)
print("N. lech that o cho RE: duong x=443, than x=446")
hot=None
import itertools
G=nut_g(10,5,1)
for k in range(1,5):
    for bo in itertools.combinations([O(10,5),O(11,5),O(10,6),O(11,6),O(10,4),O(11,4)],k):
        m=mk([(o,.0,.9) for o in bo]); y=236.
        t=Tuyen([Diem(G,443.,228.5,.02,.02,3),Diem(nut_d(10,6,1),443.,260.,.12,INF,2)],None,None,0)
        r=m.kiem(t,446.4,y); s0=max(chong(446.4,228.5-e,bo) for e in (0,2.7,5.6))
        if r[0] and s0>=316: print("  o chay",[(i%15,i//15) for i in bo],"kiem",r,"S dung vach + troi %.0f, S that + troi 0 / 2,7 / 5,6: %s"%(max(chong(443,228.5-e,bo) for e in (0,2.7,5.6)),[round(chong(446.4,228.5-e,bo)) for e in (0,2.7,5.6)]))
