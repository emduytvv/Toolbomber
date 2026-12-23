"""LOI 25 PX CUA O BOM (luat va, do 24/12/2026): than dang de o bom, bam VE PHIA bom: di qua hay bi giu dung lai, o cach tam bao nhieu px.
   PY va_loi_bom.py ban_ghi.jsonl.gz ...     (chi doc; chay qua do_dac/nang.sh)
Bat dau tinh mot luot khi giu cung mot phim, bom hien luc khung 40 dang de len o no va chua roi han. a = cach tam bom theo truc bam, ngang = lech theo truc kia.
KET = khong nhich qua 0,6 px theo a suot > 0,10 s. QUA = bat dau a >= 25 roi xuong duoi 21. Phim tinh la an sau 30 ms."""
import sys,json,gzip,os
W=os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)),"../../..")); sys.dont_write_bytecode=True; sys.path[:0]=[W+"/nao_pro",W+"/nao"]
from doc import NguonPhatLai
from collections import Counter
D={124:(1,0),123:(-1,0),125:(0,1),126:(0,-1)}
qua=Counter(); ket=Counter(); vi=Counter(); doi=[]; QA=[]
for F in sys.argv[1:]:
    try:
        P=[]; 
        for l in gzip.open(F,"rt"):
            if '"phim"' not in l[:60] and '"phim"' not in l: continue
            z=json.loads(l)
            if "phim" in z and isinstance(z["phim"],list) and z["phim"][0] in D and z.get("t"): P.append((z["t"],z["phim"][0],z["phim"][1]))
        ng=NguonPhatLai(F,0)
    except Exception as e: print("LOI",F,e); continue
    HI={}; k=0; giu=[]; cu=None; bo={}; 
    while True:
        try: m=ng.lay()
        except Exception as e: print("LOI2",os.path.basename(F),e); break
        if m is None:
            if ng.het: break
            continue
        t=ng.s["t"]
        while k<len(P) and P[k][0]<=t-0.03:      # phim an sau ~30 ms
            _,p,x=P[k]; k+=1
            if p in giu: giu.remove(p)
            if x: giu.append(p)
        me=next((n for n in m.nguoi if n.minh),None)
        if me is None: cu=None; bo={}; continue
        now={q.r*15+q.c for q in m.bong}
        for i in now-set(bo): HI[i]=(t,me.x-(i%15*40+20),me.y-(i//15*40+20)); bo[i]=abs(me.x-(i%15*40+20))<38 and abs(me.y-(i//15*40+20))<38
        for i in set(bo)-now: bo.pop(i)
        for i in list(bo):
            if bo[i] and not(abs(me.x-(i%15*40+20))<40 and abs(me.y-(i//15*40+20))<40): bo[i]=False     # da roi han
        h=giu[-1] if giu else None
        if h is None: cu=None; continue
        dx,dy=D[h]; best=None
        for i in bo:
            if not bo[i]: continue
            X,Y=i%15*40+20-me.x,i//15*40+20-me.y; a=X*dx+Y*dy; ng_=abs(X*dy)+abs(Y*dx)
            if a>0 and ng_<38 and (best is None or a<best[1]): best=(i,a,ng_)
        if best is None: cu=None; continue
        if cu and cu["i"]==best[0] and cu["h"]==h:
            if abs(best[1]-cu["a"])>.6: cu["a"]=best[1]; cu["t"]=t; cu["bao"]=False
            elif t-cu["t"]>.10 and not cu["bao"]:
                cu["bao"]=True; ket[(int(cu["a0"]//5*5),round(best[1]))]+=1; doi.append((os.path.basename(F)[:15],round(ng.s.get('gio') or 0,2),round(me.x,1),round(me.y,1),h,best[0],best[0]%15*40+20,best[0]//15*40+20,round(cu['a0'],1),round(best[1],1),round(best[2],1),round(t-HI[best[0]][0],2),(round(HI[best[0]][1]),round(HI[best[0]][2]))))
            if best[1]<cu["a0"]-6 and not cu["q"]: cu["q"]=True
            if cu["a0"]>=25 and best[1]<21 and not cu["x"]: cu["x"]=True; qua[int(cu["a0"]//5*5)]+=1; QA.append((os.path.basename(F)[:15],round(ng.s.get('gio') or 0,2),round(me.x,1),round(me.y,1),h,best[0],best[0]%15*40+20,best[0]//15*40+20,round(cu['a0'],1),round(best[1],1),round(best[2],1),round(t-HI[best[0]][0],2),(round(HI[best[0]][1]),round(HI[best[0]][2]))))
            if cu["a0"]<25 and best[1]<cu["a0"]-5 and not cu["x"]: cu["x"]=True; qua[int(cu["a0"]//5*5)]+=1
        else: cu=dict(i=best[0],h=h,a=best[1],a0=best[1],t=t,bao=False,q=False,x=False)
H={124:"phai",123:"trai",125:"xuong",126:"len"}; D0="tep | giay | than (x, y) | phim | o bom | tam bom | a luc bat dau | a luc ghi | ngang | tuoi bom | than so voi tam bom luc bom hien"
f=lambda z: f"{z[0]} | {z[1]} | ({z[2]}, {z[3]}) | {H[z[4]]} | {z[5]} | ({z[6]}, {z[7]}) | {z[8]} | {z[9]} | {z[10]} | {z[11]} | {z[12]}"
print("KET",len(doi),"\n"+D0); print(*map(f,doi),sep="\n")
print("QUA tu a >= 25:",len(QA),"trong do ngang < 25:",sum(z[10]<25 for z in QA)); print(*map(f,[z for z in QA if z[10]<25.5]),sep="\n")
