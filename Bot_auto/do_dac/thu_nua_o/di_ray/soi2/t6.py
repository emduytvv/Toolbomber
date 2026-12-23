import sys,pickle,time,random
W="/private/tmp/claude-501/s/072625228524/scratchpad/soi2/Bot_auto/"
sys.path[:0]=[W+"nao_pro",W+"do_dac/thu_nua_o/di_ray"]; sys.dont_write_bytecode=True
import ray
from ray import *
N=pickle.load(open("/private/tmp/claude-501/s/072625228524/scratchpad/ray_goi1/san_100307.pkl","rb"))["N"]; rd=random.Random(3); A={k:[] for k in("Mang","tim1","ban_do","tim_khong_toi","cuu","4san")}; mo=0; pc=time.perf_counter
def st(n): return Mang(n["di"],set(n["bong"])|set(n["cho"]),n["khoang"],n["now"],333.8,(),n["luoi"])
for n in rd.sample([n for n in N if n["song"]],150):
    x,y=n["x"],n["y"]
    t=pc(); m=st(n); A["Mang"].append(pc()-t)
    O_=[i for i in range(NO) if m.nut_dich(i) and m.nut_dich(i)[0]>=NO]; o=rd.choice(O_)
    m=st(n); t=pc(); m.tim(m.nut_dich(o),x,y,None); A["tim1"].append(pc()-t)
    m=st(n); t=pc()
    for q in O_[:]: m.tim(m.nut_dich(q),x,y,None,can_sach=False)
    A["ban_do"].append(pc()-t)
    m=st(n); t=pc(); r=m.tim([O(0,0) if 0 else 0],x,y,None) ; A["tim_khong_toi"].append(pc()-t) if r is None else 0
    m=st(n); t=pc(); m.cuu(x,y,None); A["cuu"].append(pc()-t)
    t=pc()
    for _ in range(4): m=st(n); m.tim(None,x,y,None)
    A["4san"].append(pc()-t)
for k,v in A.items():
    v.sort(); 
    if v: print("%-14s n=%d p50 %.2f p90 %.2f p99 %.2f max %.1f ms"%(k,len(v),*(1000*v[min(int(len(v)*p),len(v)-1)] for p in(.5,.9,.99,1))))
