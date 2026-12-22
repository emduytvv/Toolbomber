"""Moi mau minh dung khi co tia: dien tich chong hop than. Gom: lan chong lon nhat cua tung dot, co dinh (nhot / khien tu dong bat) khong. Tim ca sat 316."""
import gzip,json,glob,sys
R="/Users/duy/Toolbomber/Bot_auto/do_dac/ban_ghi/"
def ch(x,y,c,r):
    a=min(x+16,c*40+40)-max(x-16,c*40); b=min(y+19,r*40+40)-max(y+4,r*40); return a*b if a>0 and b>0 else 0
def main():
    ra=[]
    for f in sorted(glob.glob(R+"2026122[0-3]_*_pro.jsonl.gz")):
        tia=();dot=None
        try: L=gzip.open(f,"rt")
        except Exception: continue
        def doc():
            try:
                for l in L: yield json.loads(l)
            except Exception: return
        for d in doc():
            if "tia" in d: tia=d["tia"]
            if "nguoi" in d:
                m=next((n for n in d["nguoi"] if n[0]),None)
                if not m or m[14] or m[13] or m[10] or m[12] or m[4]:
                    if dot: ra.append(dot); dot=None
                    continue
                # truong: [..,"nhot"?]. dung dien tich tren hinh (5,6) va tren sv (7,8)
                s=sum(ch(m[5],m[6],z[0],z[1]) for z in {(z[0],z[1]) for z in tia}) if tia else 0
                if s>=230:
                    if dot is None: dot=dict(f=f[-22:-13],t=d["t"],g=d.get("gio"),mx=0,n=0,m0=m)
                    dot["n"]+=1; dot["te"]=d["t"]
                    if s>dot["mx"]: dot["mx"]=s; dot["pos"]=(round(m[5]%40-20,1),round(m[6]%40-20,1)); dot["sv"]=(round(m[7]%40-20,1),round(m[8]%40-20,1))
                elif dot and d["t"]-dot["te"]>.05: ra.append(dot); dot=None
            if d.get("sk")=="dinh":
                if dot: dot["dinh"]=1
                elif ra and d["t"]-ra[-1]["te"]<.12 and ra[-1]["f"]==f[-22:-13]: ra[-1]["dinh"]=1
    json.dump(ra,open("n316.json","w"),default=str)
    from collections import Counter
    for lo in range(230,490,10):
        z=[k for k in ra if lo<=k["mx"]<lo+10]; print(lo,"dot",len(z),"dinh",sum("dinh" in k for k in z),"dai>0,2s khong dinh",sum("dinh" not in k and k["te"]-k["t"]>.2 for k in z))
    for k in sorted(ra,key=lambda k:k["mx"]):
        if 296<=k["mx"]<330: print(round(k["mx"],1),k["f"],k["g"],k["pos"],k["sv"],"dai",round(k["te"]-k["t"],3),"DINH" if "dinh" in k else "","khien?",k["m0"][9:17])
main()
