import json,gzip
R="/Users/duy/Toolbomber/Bot_auto/do_dac/ban_ghi/"
def main():
    for lo in (21,22,23,24):
        for tr in json.load(open(R+f"lo_lo{lo}.json"))["tran"]:
            T=[];mo=None;V=[]
            for l in gzip.open(R+tr["file"],"rt"):
                d=json.loads(l)
                if "nguoi" in d: T.append(d["t"])
                if d.get("sk")=="pro_luot_mo": mo=d
                if d.get("sk")=="pro_luot_xong":
                    t=d["t"]; g=[round((b-a)*1e3,1) for a,b in zip(T,T[1:]) if a>mo["t"]-.03 and b<=t+.001]
                    V.append((lo,tr["file"][9:15],mo["gio"],d["kq"],"dai",round(t-mo["t"],3),"toc",mo["toc"],"nhip",g[-7:]))
            for v in V: print(*v)
main()
