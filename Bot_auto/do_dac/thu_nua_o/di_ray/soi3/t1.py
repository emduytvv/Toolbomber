import sys,random,time
W="/private/tmp/claude-501/s/072625228524/scratchpad/soi3/Bot_auto/"
sys.path[:0]=[W+"nao_pro",W+"do_dac/thu_nua_o/di_ray"]; sys.dont_write_bytecode=True
import ray,lai_ray
from ray import *
from ray import _doan_chay,_tap_nguy
rd=random.Random(1); V=333.8
def S(x,y,ch): return chong(x,y,ch)
# 1 giai tich _doan_chay vs do tung 0.25 px
bad=[];n=0
for it in range(6000):
    x=rd.uniform(20,580);y=rd.uniform(20,500);L=rd.uniform(1,60);h=rd.randrange(4)
    q=(x+VEC[h][0]*L,y+VEC[h][1]*L)
    if not(20<=q[0]<=580 and 20<=q[1]<=500):continue
    c,r=int(x//40),int((y+4)//40)
    ch={b*15+a for a in range(max(c-2,0),min(c+3,15)) for b in range(max(r-2,0),min(r+3,13)) if rd.random()<.45}
    e=rd.choice([0,0.3,1.0,6.0]); R=_doan_chay([(x,y),q],e,e,ch); n+=1
    for k in range(int(L*4)+1):
        d=min(k/4,L)
        for l in (-e,0,e):
            px=x+VEC[h][0]*d+(l if h>1 else 0);py=y+VEC[h][1]*d+(l if h<2 else 0)
            if S(px,py,ch)>=316.01 and not any(a-.01<=d<=b+.01 for a,b in R.values()): bad.append((x,y,h,L,e,d,S(px,py,ch)));break
print("doan_chay sai",len(bad),"/",n,bad[:3])
# 2 khuon canh/nut vs truc tiep, lech bac 1 = 0.3
from ray import _KHUON,_bo_that,_KHUON_NUT,_ten_nut
bad=0;tot=0;mx=0
for it in range(4000):
    nn=rd.randrange(TONG); 
    if not KE[nn]: continue
    h2,m,dai,ma,goc,mat,vg=rd.choice(KE[nn]); c,r=XEP[nn]%15,XEP[nn]//15
    ch={b*15+a for a in range(max(c-2,0),min(c+3,15)) for b in range(max(r-2,0),min(r+3,13)) if rd.random()<.45}
    for bac in (0,1):
        kh=[(d0,d1) for b_,d0,d1 in _bo_that(lambda:_KHUON[ma][bac],(ma,bac),goc) if set(b_)<=ch]
        for k in range(int(dai*4)+1):
            d=min(k/4,dai);px=VT[nn][0]+VEC[h2][0]*d;py=VT[nn][1]+VEC[h2][1]*d;tot+=1
            if S(px,py,ch)>=316:
                g=min([max(a-d,d-b,0) for a,b in kh] or [99]); mx=max(mx,g); bad+=g>1.01
print("khuon canh sai",bad,"/",tot,"hut lon nhat px",mx)
bad=0
for nn in range(TONG):
    for _ in range(30):
        c,r=XEP[nn]%15,XEP[nn]//15; ch={b*15+a for a in range(max(c-1,0),min(c+2,15)) for b in range(max(r-1,0),min(r+2,13)) if rd.random()<.5}
        m=Mang([True]*NO,(),[[(1.,2.)] if i in ch else [] for i in range(NO)],0.,V)
        for b in(0,1,2):
            if S(*VT[nn],ch)>=316 and not m.nguy(nn,b): bad+=1
print("nut sai",bad)
