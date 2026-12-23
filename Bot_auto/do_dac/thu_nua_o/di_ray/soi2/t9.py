exec(open("/private/tmp/claude-501/s/072625228524/scratchpad/soi2/s/t2.py").read().split('print("A.')[0])
# M dung nhu ca 540: than (26,407.8), tuyen cuoi D(37,380) h=1
m=mk([(O(0,10),.045,.6),(O(1,10),.012,.56)]); t=Tuyen([Diem(nut_d(0,9,0),37.,380.,-.1,INF,1)],None); t.moi=False; t.nhich_duoc=lambda h,px=15.,le=0.:m.nhich_duoc(26,407.8,h,px,le)
la=lai_ray.LaiRay(); print("kiem",m.kiem(t,26,407.8),"phim",la.nhip(t,26,407.8,None,0.,V),"S khi chay",chong(26,407.8,[O(0,10),O(1,10)]))
th=TheoRay(); th.t=t; t.dich=None; print("nhip ->",th.nhip(m,26,407.8,None,None) is t, th.ly)
# yen_quanh ngang (keo): hang tren dang chay, o cheo duoi chan
m=mk([(O(c,7),-.1,.5) for c in range(3,7)],bong=[O(5,8)]); p2=Diem(-1,183.,308.5,0.,.4,0)
print("yen_quanh y=307 khi hang 7 dang chay, bom (5,8):",m.yen_quanh(p2,0,170.,307.,40.),"| y=308,5:",m.yen_quanh(p2,0,170.,308.5,40.))
# cam_qua
print("Mang co dung cam_qua:", "cam_qua" in open(ray.__file__).read())
