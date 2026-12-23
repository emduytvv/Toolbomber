import gzip,json,sys
F="/Users/duy/Toolbomber/Bot_auto/do_dac/ban_ghi/20261223_192420_pro.jsonl.gz"; R=[json.loads(l) for l in gzip.open(F,"rt")]
a,b=float(sys.argv[1]),float(sys.argv[2]); st={}
def ov(x,y,o):
    c,r=o; w=min(x+16,c*40+40)-max(x-16,c*40); h=min(y+19,r*40+40)-max(y+4,r*40); return w*h if w>0 and h>0 else 0
import collections
ks=collections.Counter(k for d in R for k in d); print(ks.most_common(60))
for d in R:
    if d["t"]<19: continue
    for k in ("nguoi","tia","bong","luoi","phim","huong_nhan"): 
        if k in d: st[k]=d[k]
    g=d.get("gio")
    if g is None or not a<=g<=b: continue
    if "sk" in d:
        if d["sk"] in("dinh","ray_mong","ray_gap","ray_ep","qd","dat","ray_chu","pro_mat_auto","pro_het_duong","pro_bam"): print("   SK",round(d["t"],3),{k:v for k,v in d.items() if k not in("t",)})
        continue
    if "nguoi" in d or "tia" in d or "phim" in d or "bong" in d:
        me=next((p for p in st.get("nguoi",[]) if p[0]),None)
        if me: 
            T=st.get("tia") or []; tt=[(z[0],z[1]) for z in T] if T and isinstance(T[0],list) else T
            S=sum(ov(me[5],me[6],o) for o in set(map(tuple,tt))) if tt and isinstance(tt[0],(tuple,list)) else tt and "?" 
            print(round(d["t"],3),g,"xy",me[5],me[6],"tt",me[9:16],"phim",st.get("phim"),"S",S,"moi",[k for k in d if k not in("t","gio","nguoi")][:6], (str(d.get("tia"))[:120] if "tia" in d else ""))
