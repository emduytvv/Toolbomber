import json,glob,os,collections,re
S="/private/tmp/claude-501/s/072625228524/scratchpad/dkk/"
def main():
    K=("MINH_DINH","pro_het_duong","bam_pin","bam_shield","bam_tshield","pro_luot_mo","pro_mon:dinh","pro_mon:kip","pro_mon:nem","pro_luot_doi_huong","goc","goc_noi_sat")
    T={}
    hs=sorted(int(os.path.basename(f)[:4]) for f in glob.glob(S+"dt_bat/*.json"))
    for n in ("tat","bat"):
        c=T[n]=collections.Counter()
        for h in hs:
            f=S+f"dt_{n}/{h}.json"
            if not os.path.exists(f): print("thieu",n,h); continue
            d=json.load(open(f))
            if "vang" in d: print("VANG",n,h,d); c["vang"]+=1; continue
            for k in K: c[k]+=d.get(k,0)
            for l in open(S+f"dt_{n}/log_{h}.txt"):
                if " pro_luot_xong " in l: c["xong:"+re.search(r"'kq': '([^']*)'",l)[1]]+=1
                if " pro_dinh_dat " in l: c["dat_luot" if "'luot': True" in l else "dat_khien"]+=1
                if " pro_dinh_bo " in l: c["dinh_bo"]+=1
                if " pro_mon_kq " in l and "'dinh'" in l: c["dinh_no" if "'no': True" in l else "dinh_KHONG_no"]+=1
            print(h,n,{k:d.get(k,0) for k in K[:8]})
    for n in T: print(n,dict(T[n]))
main()
