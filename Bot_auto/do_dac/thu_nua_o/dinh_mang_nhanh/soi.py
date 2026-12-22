import gzip,json,sys,glob
R="/Users/duy/Toolbomber/Bot_auto/do_dac/ban_ghi/"
def main():
    for a in sys.argv[1:]:
        t,g=a.split(":"); g=float(g); L=[json.loads(l) for l in gzip.open(glob.glob(R+f"*{t}_pro.jsonl.gz")[0],"rt")]
        e=next(d for d in L if d.get("sk")=="pro_mon" and d.get("kieu")=="dinh" and abs(d["gio"]-g)<.02); T=e["t"]; o=e["o"]; cx,cy=o%15*40+20,o//15*40+20; h=next(d["h"] for d in reversed(L) if d.get("sk")=="pro_luot_mo" and d["t"]<T)
        print("==",a,"o",o,"h",h,"toc",e["toc"]); pr=None
        for d in L:
            if not -.13<d["t"]-T<.10: continue
            ms=round((d["t"]-T)*1e3,1)
            if "phim" in d: print("   %7.1f PHIM"%ms,d["phim"])
            elif d.get("sk") in("pro_mon","dinh","pro_dinh_dat","pro_luot_mo","pro_luot_xong"): print("   %7.1f"%ms,d["sk"],d.get("kq",""))
            elif "nguoi" in d or "tia" in d:
                m=next((n for n in d.get("nguoi",()) if n[0]),None); s=""
                if m: s="dx %6.1f dy %5.1f sv %6.1f %5.1f %s"%((m[5]-cx)*(1 if h==0 else -1),m[6]-cy,(m[7]-cx)*(1 if h==0 else -1),m[8]-cy,m[3])
                if "tia" in d: s+=" TIA%s"%("*" if any(z[1]*15+z[0]==o for z in d["tia"]) else "")
                s+=" tre %s"%d["tre_mang"] if "tre_mang" in d else ""
                print("   %7.1f %s"%(ms,s))
main()
