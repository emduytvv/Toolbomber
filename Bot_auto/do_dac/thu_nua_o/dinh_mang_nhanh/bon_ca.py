import gzip,json,glob
R="/Users/duy/Toolbomber/Bot_auto/do_dac/ban_ghi/"
for t,g in(("013827",35.33),("014633",60.03),("015302",36.99),("015302",53.15)):
    L=[json.loads(l) for l in gzip.open(glob.glob(R+f"*{t}_pro.jsonl.gz")[0],"rt")]
    e=next(d for d in L if d.get("sk")=="pro_mon" and d.get("kieu")=="dinh" and abs(d["gio"]-g)<.02); T=e["t"]; o=e["o"]
    mo=[d for d in L if d.get("sk")=="pro_luot_mo" and d["t"]<T][-1]; dat=[d for d in L if d.get("sk")=="pro_dinh_dat" and d["t"]<T][-1]; tp=next(d["t"] for d in L if d.get("phim")==[88,1] and d["t"]>dat["t"]-.01); ts=next(d["t"] for d in L if d.get("phim")==[49,1] and d["t"]>T-.004)
    bay=next((d["t"] for d in L if d["t"]>tp and any("bay" in k for k in d)),None)
    N=[(d["t"],next(n for n in d["nguoi"] if n[0])) for d in L if "nguoi" in d and mo["t"]-.03<d["t"]<T+.2]
    s=1 if mo["h"]==0 else -1; cx,cy=o%15*40+20,o//15*40+20
    print(t,g,"o",o,"h",mo["h"],"toc",e["toc"],"lech luc mo",mo["lech"],"mo->phim dinh",round((tp-mo["t"])*1e3),"phim dinh->hien",bay and round((bay-tp)*1e3),"phim dinh -> space",round((ts-tp)*1e3))
    print("   mau (ms so phim dinh, dx theo chieu, dy):",[(round((a-tp)*1e3),round((m[5]-cx)*s,1),round(m[6]-cy,1)) for a,m in N if a>tp-.03 and a<ts+.05])
