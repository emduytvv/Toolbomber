"""do: buoc nhay moi khung (px / toc), tre phim -> bat dau chay, tre nha phim -> dung han (px troi), phim Dinh -> Dinh hien, rtt"""
import gzip,json,glob,bisect,statistics as st
from o_bom import R,CU,MOI
KM={124:"Right",123:"Left",125:"Down",126:"Up"}; TR={"Right":(5,1),"Left":(5,-1),"Down":(6,1),"Up":(6,-1)}
Q=lambda z:[round(sorted(z)[int((len(z)-1)*q)],1) for q in(0,.05,.25,.5,.75,.95,1)]+[len(z)] if z else None
def main():
    for ten,ds in(("CU",CU),("MOI",MOI)):
        rtt=[];chay=[];troi=[];tdung=[];pin=[];buoc=[];khung=[];mau=[]
        for t in ds:
            K=[];P=[];pd=None;bay=set()
            for l in gzip.open(glob.glob(R+f"*{t}_pro.jsonl.gz")[0],"rt"):
                d=json.loads(l)
                if "phim" in d: K.append((d["t"],*d["phim"]))
                if d.get("tre_mang"): rtt.append(d["tre_mang"]*1e3)
                if "nguoi" in d:
                    m=next((n for n in d["nguoi"] if n[0]),None)
                    if m: P.append((d["t"],m[5],m[6],m[3],m[7],m[8]))
            T=[p[0] for p in P]; mau+=[(b-a)*1e3 for a,b in zip(T,T[1:])]
            tc=None
            for a,b in zip(P,P[1:]):
                if b[1]!=a[1] or b[2]!=a[2]:
                    if tc and b[0]-tc<.04: khung.append((b[0]-tc)*1e3); buoc.append(abs(b[1]-a[1])+abs(b[2]-a[2]))
                    tc=b[0]
                
            giu=set()
            for k,(tk,ma,x) in enumerate(K):
                if ma not in KM: continue
                if x: 
                    truoc=set(giu); giu.add(ma)
                    if not truoc:      # bam tu trang thai dung
                        i=bisect.bisect_right(T,tk)
                        for j in range(i,min(i+10,len(P))):
                            c,s=TR[KM[ma]]; c-=4
                            if j and (P[j][c]-P[i-1][c])*s>.5: chay.append((P[j][0]-tk)*1e3); break
                else:
                    giu.discard(ma)
                    if not giu:
                        nx=next((z[0] for z in K[k+1:k+6] if z[1] in KM and z[2]),tk+9)
                        i=bisect.bisect_right(T,tk); c,s=TR[KM[ma]]; c-=4
                        if nx-tk<.05 or i<1 or i+7>=len(P): continue
                        e=[p for p in P[i:i+12] if p[0]<tk+.045]
                        if e: troi.append((e[-1][c]-P[i-1][c])*s)
        print(ten,"rtt",Q(rtt),"\n  cach mau ms",Q(mau),"\n  khung doi vi tri ms",Q(khung)," buoc px",Q(buoc),"\n  phim->chay ms",Q(chay),"\n  nha phim -> troi them px",Q(troi))
main()
