"""So 2 lô: giây sân trống, đứng xa, BLUEE bị nhốt, món dùng.   python san_trong.py GỐC... -- GỐC...   (chỉ đọc)"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bang_lo import nap,KB,BOSS
import collections
def lo(gs):
    T=X=S=0; bn=0; guc=0; mon=collections.Counter(); kn=0
    for g in gs:
        L=nap(g,"MxD"); kh=[s for s,e in L if e is None and s["man"]==4 and s["nguoi"]]; bid=next(n["id"] for s in kh for n in s["nguoi"] if n["ma"] in BOSS); p=None; cu=False
        for _,e in L:
            if e and e.get("sk")=="dung_mon": mon[e["mon"]]+=1
            if e and e.get("sk")=="boss_noi": kn+=1
        for s in kh:
            b=next((n for n in s["nguoi"] if n["id"]==bid),None); m=next((n for n in s["nguoi"] if n["minh"]),None)
            if m:
                if m["nhot"] and not cu: bn+=1
                cu=m["nhot"]
            if not b or not m or b["guc"] or m["guc"]: p=None; continue
            if p is not None and s["gio"]>15:
                d=s["gio"]-p
                if 0<d<1:
                    S+=d
                    if not any(KB.get(z[6])=="MxD" for z in s["bong"]):
                        T+=d; X+=d*((abs(b["x2"]-m["x"])+abs(b["y2"]-m["y"]))/40>4)
            p=s["gio"]
        guc+=any(n["minh"] and n["guc"] for s in kh for n in s["nguoi"])
    print(f"sau giay 15: {S:.0f}s, san trong {T:.0f} ({100*T/S:.0f}%), trong+xa>4 {X:.0f} ({100*X/S:.0f}%) | BLUEE nhot {bn}, tran guc {guc} | boss_noi {kn} | mon {dict(mon)}")
i=sys.argv.index("--"); lo(sys.argv[1:i]); lo(sys.argv[i+1:])
