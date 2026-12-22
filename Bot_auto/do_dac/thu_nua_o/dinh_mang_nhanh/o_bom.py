"""Moi Space khi dang CHAY NGANG / DOC: bom moi roi o nao so voi cho dung -> tre hieu dung (ms) tu phim toi luc tinh o. In: cac cap (con cach ranh / toc) & bom o cu hay o moi"""
import gzip,json,sys,glob,collections
R="/Users/duy/Toolbomber/Bot_auto/do_dac/ban_ghi/"
CU="085249 085603 085916 122046 122353 122709 125542 125856 130210 152551 152905 153220".split(); MOI="191547 013159 013513 013827 014018 014332 014633 014948 015302".split()
V={"Right":(1,0),"Left":(-1,0),"Down":(0,1),"Up":(0,-1)}
def mot(t):
    f=glob.glob(R+f"*{t}_pro.jsonl.gz")[0]; P=[];S=[];B={};ra=[];fr=[]
    for l in gzip.open(f,"rt"):
        d=json.loads(l)
        if d.get("phim")==[49,1]: S.append(d["t"])
        if "nguoi" in d:
            m=next((n for n in d["nguoi"] if n[0]),None)
            if m: P.append((d["t"],m[5],m[6],m[3],m[10] if len(m)>10 else None,m[16] if len(m)>16 else 0))
        if "bong" in d:
            for b in d["bong"]:
                if b[0] not in B: B[b[0]]=(d["t"],b[1],b[2],b)
    return P,S,B
def main():
    for ten,ds in (("CU",CU),("MOI",MOI)):
        KQ=[];hien=[]
        for t in ds:
            P,S,B=mot(t); bs=sorted((z[0],z[1],z[2]) for z in B.values()); import bisect; T=[p[0] for p in P]
            for ts in S:
                i=bisect.bisect_right(T,ts)
                if i<3 or i+8>=len(P): continue
                # quang chay deu quanh luc bam
                h=P[i-1][3]
                if h not in V or any(P[k][3]!=h for k in range(i-2,min(i+5,len(P)))): continue
                ax=0 if V[h][0] else 1; s=V[h][ax]; pos=lambda k:(P[k][1+ax])*s
                if pos(i+3)-pos(i-3)<3: continue
                nb=[b for b in bs if ts+.004<b[0]<ts+.2]
                if len(nb)<1: continue
                me=P[i-1]; c0=int(me[1]//40),int((me[2]+4)//40)
                nb=[b for b in nb if abs(b[1]-c0[0])+abs(b[2]-c0[1])<=1]
                if len(nb)!=1: continue
                b=nb[0]; hien.append(b[0]-ts)
                # gio cham ranh: noi suy vi tri (theo mau) toi luc qua ranh cua o
                off=4 if ax else 0; q=lambda k:P[k][1+ax]+off; c=int(q(i-1)//40)
                bc=b[1+ax]
                # tim gio qua ranh gan nhat sau / truoc
                for k in range(max(1,i-12),min(i+12,len(P))):
                    a0,a1=int(q(k-1)//40),int(q(k)//40)
                    if a0!=a1:
                        ranh=max(a0,a1)*40; fr=(ranh-q(k-1))/(q(k)-q(k-1)); tq=P[k-1][0]+fr*(P[k][0]-P[k-1][0]); KQ.append((round((tq-ts)*1e3,1),"cu" if bc==a0 else "moi" if bc==a1 else "?",t,h)); break
        KQ.sort(); print(ten,"n",len(KQ)," hien sau Space ms p0/5/50/95/100",[round(1e3*sorted(hien)[int((len(hien)-1)*q)],1) for q in(0,.05,.5,.95,1)],len(hien))
        for lo in range(-40,56,4):
            z=[k for k in KQ if lo<=k[0]<lo+4]; print("  qua ranh sau phim [%d,%d) ms: roi o CU %d  o MOI %d"%(lo,lo+4,sum(k[1]=="cu" for k in z),sum(k[1]=="moi" for k in z)))
main()
