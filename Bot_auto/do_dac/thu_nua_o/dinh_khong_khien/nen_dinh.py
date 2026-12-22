"""so nen Dinh lo 21-24: kieu cu / ket qua / khien ton. python nen_dinh.py LO..."""
import sys,json,collections
from pathlib import Path
W=Path("/Users/duy/Toolbomber/.claude/worktrees/agent-a099c8f3639f616ab/Bot_auto"); R=Path("/Users/duy/Toolbomber/Bot_auto/do_dac/ban_ghi")
sys.path[:0]=[str(W/"cham"),str(W/"do_dac")]
KH=("shield","shieldplus","tshield")
def main():
    import bang_diem as bd
    qt=json.load(open(W/"cham/quy_tac.json")); giu={}
    cu=bd.kich
    def kich(r): cu(r); giu["r"]=r
    bd.kich=kich; T=collections.Counter(); ct=[]; theo={}
    for lo in sys.argv[1:]:
        for tr in json.load(open(R/f"lo_lo{lo}.json"))["tran"]:
            f=R/tr["file"]; giu.clear()
            try: bd.mot_tran(f,qt)
            except Exception as e: print("LOI",f.name,repr(e))
            r=giu.get("r")
            if not r: print(lo,f.name,"khong co r"); continue
            sk=r["sk"]; ten=lambda *k:[e for e in sk if e["sk"] in k]
            pm=[e for e in ten("pro_mon") if e["kieu"]=="dinh"]; bam=ten("pro_bam"); kb=[e for e in bam if e["mon"] in KH]; pb=[e for e in bam if e["mon"]=="pin"]
            dat=ten("pro_dinh_dat"); khac=ten("pro_khien_lao","pro_khien_cuu","pro_kip_ket"); xong=ten("pro_dinh_bo")
            # khien bam cho Dinh: khong kem lao / cuu
            kd=[e for e in kb if not any(abs(e["t"]-z["t"])<.15 for z in khac)]
            dd=[u for u in r["dung"] if u["mon"]=="pin"]; C=collections.Counter()
            dung_k=set()
            for u in dd:
                t=u.get("t",0); d=min(dat,key=lambda e:abs(e["gio"]-u["gio"]),default=None)
                d=d if d and abs(d["gio"]-u["gio"])<.6 else None
                k=None
                if d:
                    if d["luot"]: kieu="luot"
                    else:
                        k=[e for e in kd if -0.02<=d["t"]-e["t"]<=2.0 and id(e) not in dung_k]
                        kieu="khien_rieng" if k else "khien_san"
                        for e in k: dung_k.add(id(e))
                else: kieu="khong_ro"
                kq="trung" if u.get("ich") else "gap_khien" if u.get("gap_khien") else "hut" if u.get("ich") is False else "chua_ro"
                nhot=any(z[2]=="nhot" for z in u.get("trung",[]))
                C[kieu,kq]+=1; T[kieu,kq]+=1; T[kieu,"nhot"]+=nhot; T["khien_kieu",kieu]+=len(k or ())
                ct.append((lo,f.name[9:15],round(u["gio"],2),kieu,kq,"nhot" if nhot else "","no" if "no" in u else "KHONG NO",[(e["mon"],round(d["t"]-e["t"],2)) for e in k or ()]))
            phi=[e for e in kd if id(e) not in dung_k]
            T["khien","tong"]+=len(kb); T["khien","cho_dinh"]+=len(kd)-len(phi); T["khien","mo_don_roi_bo"]+=sum(any(0<=x["t"]-e["t"]<=6 for x in xong) for e in phi); T["khien","lao_cuu"]+=len(kb)-len(kd); T["khien","khac"]+=sum(not any(0<=x["t"]-e["t"]<=6 for x in xong) for e in phi)
            T["mo","luot"]+=len(ten("pro_luot_mo")); T["mo","luot_an"]+=sum(e["kq"]=="an" for e in ten("pro_luot_xong"))
            for e in ten("pro_luot_xong"): T["luot_xong",e["kq"]]+=1
            for e in ten("pro_luot_khong"): T["luot_khong",e["vi"]]+=1
            for e in ten("pro_luot_loi_chua_chac"): T["loi_chua_chac",e["vi"]]+=1
            for e in xong: T["dinh_bo",e["buoc"]+":"+e["vi"]]+=1
            for e in ten("pro_xet_mon"):
                if e["mon"]=="pin": T["xet_pin",e["ly_do"]]+=1; T["xet_pin_dat",e["ly_do"]]+=e["n_dat"]>0
            print(lo,f.name[9:15],"dung",len(dd),"| khien bam",len(kb),"cho dinh",len(kd),"bo khong dinh",len(phi),dict(C))
    for x in ct: print(*x)
    for k,n in sorted(T.items(),key=str): print(k,n)
if __name__=="__main__": main()
