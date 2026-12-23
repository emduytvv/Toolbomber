import sys
W="/private/tmp/claude-501/s/072625228524/scratchpad/soi2/Bot_auto/"
sys.path[:0]=[W+"nao_pro",W+"do_dac/thu_nua_o/di_ray"]; sys.dont_write_bytecode=True
import ray,lai_ray
from ray import *
V=333.8;O=lambda c,r:r*15+c
def mk(kh,bong=(),x=None,y=None,now=0.,v=V,di=None):
    K=[[] for _ in range(NO)]
    for o,a,b in kh:K[o].append((a,b))
    mi=set(o_khung(x,y))&set(bong) if x is not None else ()
    return Mang(di or [True]*NO,set(bong),K,now,v,mi)
print("A. troi theo PHIM CU luc doi phim ngay cho dang dung (khong phai o nut)")
# dang chay xuong tren duong phai C7, gan giao diem; hang 6 sap chay
for a in (.0,.01,.02,.03,.05):
  for y in (222,225,228):
    kh=[(O(c,6),a,.9) for c in range(15)]; m=mk(kh)
    for bac in(0,1):
        t=m.tim([nut_n(9,5)],277,y,2,bac=bac)
        if t and t.d[0].h!=2: 
            e=9.5; print("  lich chay tu %.2f y=%d bac %d: tuyen nhan, phim dau %s, kiem %s | S tai cho %.0f, sau troi 5,6 px %.0f, 9,5 px (28,5 ms) %.0f"%(a,y,bac,t.d[0].h,m.kiem(t,277,y),chong(277,y,[O(6,6),O(7,6)]),chong(277,y+5.6,[O(6,6),O(7,6)]),chong(277,y+9.5,[O(6,6),O(7,6)])))
print("B. quay dau: dang chay xuong, hang 6 chay san")
for y in (210,215,218,222):
    kh=[(O(c,6),-.1,.9) for c in range(15)]; m=mk(kh)
    for bac in (0,1):
        t=m.tim([nut_d(6,4,0)],277,y,2,bac=bac,quay=True)
        if t: print("  y=%d bac %d phim dau %s | S tai cho %.0f, troi 9,5: %.0f"%(y,bac,t.d[0].h,chong(277,y,[O(6,6),O(7,6)]),chong(277,y+9.5,[O(6,6),O(7,6)])))
print("C. kiem bo qua khoang cach vuong goc")
m=mk([]); t=m.tim([nut_d(6,9,0)],277,100,2); t.k=1
print("   than o (277,140):",m.kiem(t,277,140)," than bi hat sang (420,140):",m.kiem(t,420,140), [p for p in t.d][:3])
m=mk([],bong=[O(9,3)]); print("   than (380,140) canh bom, tuyen cu cot 6:",m.kiem(t,380,140))
print("D. tu_san khi dung tren mon hai")
class Sn: pass
s=Sn(); s.bong=set(); s.di=[True]*NO; s.di[O(5,5)]=False; s.khoang=[()]*NO; s.now=0.; s.v=V
m=Mang.tu_san(s,(),220,220); print("   bat_dau:",m.bat_dau(220,220,None)); th=TheoRay(); la=lai_ray.LaiRay(); t=th.nhip(m,220,220,None,O(9,5)); print("   tuyen",t,"phim",la.nhip(t,220,220,None,0.,V),th.ly)
s.khoang=[[(.3,1.)] if i%15==5 else [] for i in range(NO)]; m=Mang.tu_san(s,(),220,220); t=th.nhip(m,220,220,None,O(9,5)); print("   co tia sap chay: tuyen",t,"phim",la.nhip(t,220,220,None,0.01,V))
print("E. trang thai song sot khi dong ho lui (tran moi / phat lai)")
th=TheoRay(); th.bo_qua=(O(9,5),500.); la=lai_ray.LaiRay(); la.t_song=500.
m=mk([(O(6,6),.05,.9),(O(7,6),.05,.9),(O(8,6),.05,.9)]); t=th.nhip(m,260,231,0,O(9,5)); print("   bo_qua cu:",th.ly,"dich",t.dich,"muon",O(9,5)); t.moi=False; t.song=3; print("   sua song co bam khong:",la.nhip(t,260,231,0,0.02,V))
print("F. qua sap tha: o P hien khi than da o cho khac")
P=O(6,5); m=mk([],bong=[P],x=100,y=100); print("   nut duong phai o P:",m.co(nut_d(6,5,0)), "tim tu do:",m.tim([nut_d(9,5,0)],tu=(nut_d(6,5,0),0.3,2)))
