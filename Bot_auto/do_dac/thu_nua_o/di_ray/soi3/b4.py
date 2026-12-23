import gzip,json
F="/Users/duy/Toolbomber/Bot_auto/do_dac/ban_ghi/20261223_192420_pro.jsonl.gz"; p=None; tui={}
def ov(x,y,o):
    c,r=o; w=min(x+16,c*40+40)-max(x-16,c*40); h=min(y+19,r*40+40)-max(y+4,r*40); return w*h if w>0 and h>0 else 0
T=[]; lon=[]; me=None
for l in gzip.open(F,"rt"):
    d=json.loads(l)
    if d["t"]<19: continue
    if "tia" in d: T=d["tia"]
    if "nguoi" in d: me=next((x for x in d["nguoi"] if x[0]),me)
    if d.get("sk")in("dinh","pro_het_duong","pro_mat_auto","ray_gap","ray_ep","ray_bat","pro_khien_lao") or d.get("sk")=="pro_bam" and "shield" in d.get("mon",""): print({k:v for k,v in d.items() if k!="thung"} if len(str(d))<500 else str(d)[:500])
    if "tui" in d:
        n={k:v for k,v in d["tui"].items() if "shield" in k}
        if n!=tui: print("  tui",round(d["t"],2),d.get("gio"),{k:(tui.get(k),v) for k,v in n.items() if tui.get(k)!=v}); tui=n
    if me:
        q=(me[9],me[10],me[12],me[13],me[14])
        if q!=p: print("  tt",round(d["t"],3),d.get("gio"),q,"xy",me[5:7],"S %.0f"%sum(ov(me[5],me[6],o) for o in {(z[0],z[1]) for z in T})); p=q
