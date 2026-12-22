"""Do lai cac do tre theo mang: 12 tran may cu / 9 tran may moi. ms tu PHIM that."""
import gzip,json,glob,collections
R="/Users/duy/Toolbomber/Bot_auto/do_dac/ban_ghi/"
CU="085249 085603 085916 122046 122353 122709 125542 125856 130210 152551 152905 153220".split(); MOI="191547 013159 013513 013827 014018 014332 014633 014948 015302".split()
Q=lambda z:"n %d min %.0f p5 %.0f giua %.0f p95 %.0f max %.0f"%((len(z),)+tuple(1e3*sorted(z)[int((len(z)-1)*q)] for q in(0,.05,.5,.95,1))) if z else "khong co"
def main():
    for ten,ds in(("CU",CU),("MOI",MOI)):
        D=collections.defaultdict(list); NEM=[]
        for t in ds:
            L=[]
            try:
                for l in gzip.open(glob.glob(R+f"*{t}_pro.jsonl.gz")[0],"rt"): L.append(json.loads(l))
            except EOFError: pass
            vt=next(d for d in L if d.get("sk")=="vao_tran"); odo=vt["o_do"]; MA={83:0,84:1,85:2,86:3,87:4,88:5,89:6,91:7}
            P=[(d["t"],d["phim"][0]) for d in L if "phim" in d and d["phim"][1]]; B={}; hien={}; mat={}; tia_t=collections.defaultdict(list); cu=set(); tr=None
            khien=[];bay=[];k0=0
            for d in L:
                if "bong" in d:
                    c={b[0]:b for b in d["bong"]}
                    for i,b in c.items():
                        if i not in hien: hien[i]=(d["t"],b[1],b[2])
                    for i in cu-set(c): mat[i]=d["t"]
                    cu=set(c)
                if "tia" in d:
                    s={(z[0],z[1]) for z in d["tia"]}
                    for o in s-(tr or set()): tia_t[o].append(d["t"])
                    tr=s
                if "nguoi" in d:
                    m=next((n for n in d["nguoi"] if n[0]),None)
                    if m:
                        if m[14] and not k0: khien.append(d["t"])
                        k0=m[14]
            for i,(th,c,r) in hien.items():
                if i in mat:
                    s=mat[i]-th
                    if s>2.6: D["bom hien -> no (khong bi lay)"].append(s)
            # khien
            for tp,ma in P:
                if ma in MA and odo[MA[ma]] in("shield","tshield","shieldplus"):
                    z=[x-tp for x in khien if 0<x-tp<.5]
                    if z: D["phim khien -> khien bat"].append(z[0])
            # kip: pro_mon kieu=kip -> phim 49 -> qua trong cum mat ; pro_kip_bam -> phim -> hien
            sk=[d for d in L if "sk" in d]
            for e in sk:
                if e["sk"]=="pro_mon" and e["kieu"]=="kip":
                    ids=e.get("cum") or []; tp=next((x for x,ma in P if ma==49 and -.004<=x-e["t"]<.05),None)
                    if tp is None: continue
                    m=[mat[i]-tp for i in ids if i in mat and 0<mat[i]-tp<.6]; 
                    if m: D["kip: Space kich -> no"].append(min(m))
                if e["sk"]=="pro_kip_bam":
                    tp=next((x for x,ma in P if ma in MA and odo[MA[ma]]=="remote" and -.004<=x-e["t"]<.05),None)
                    if tp is None: continue
                    o=e["o"]; h=[v[0]-tp for v in hien.values() if (v[1],v[2])==(o%15,o//15) and 0<v[0]-tp<.4]
                    if h: D["kip: phim dat -> hien"].append(min(h))
                if e["sk"]=="pro_mon" and e["kieu"]=="nem":
                    tp=next((x for x,ma in P if ma in MA and odo[MA[ma]]=="dart" and -.004<=x-e["t"]<.05),None); ids=e.get("cum") or []
                    m=[mat[i]-tp for i in ids if i in mat and 0<mat[i]-tp<1.2] if tp else []
                    if m: NEM.append((e.get("d"),round(min(m)*1e3),t,e["gio"]))
        print("=====",ten)
        for k,z in D.items(): print("  ",k,":",Q(z))
        print("   nem (cach o, ms phim -> no):",sorted(NEM,key=str))
main()
