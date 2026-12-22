import json,glob,os,re,collections,sys
S=os.path.dirname(os.path.abspath(__file__))
def mot(n):
    c=collections.Counter()
    for f in sorted(glob.glob(f"{S}/{n}/*.json")):
        h=os.path.basename(f)[:-5]; d=json.load(open(f)); c["hat"]+=1
        if "vang" in d: print("VANG",n,h,d); continue
        c["dinh"]+=d.get("MINH_DINH",0); c["het_duong"]+=d.get("pro_het_duong",0); c["pin"]+=d.get("bam_pin",0); c["bdk"]+=d.get("pro_mon:kip",0); c["tieu"]+=d.get("pro_mon:nem",0); c["khien"]+=d.get("bam_shield",0)+d.get("bam_tshield",0); c["goc"]+=d.get("goc",0)
        mo=dat=None; gh=None
        for l in open(f"{S}/{n}/log_{h}.txt"):
            p=l.split(" ",2)
            if len(p)<3: continue
            if p[1]=="pro_luot_mo": mo=float(p[0]); c["mo"]+=1; dat=None
            elif p[1]=="pro_dinh_dat": dat=float(p[0]); c["s_mo_dat"]+=dat-(mo or dat)
            elif p[1]=="pro_luot_xong":
                k=re.search(r"'kq': '([^']*)'",l)[1]; c["x:"+k]+=1; c["s_luot"]+=float(p[0])-mo
                if k!="an" and dat: c["BO_SAU_DAT"]+=1
            elif p[1]=="MINH_DINH" : c["dinh_viec:"+re.search(r"'viec': '?([^'}]*)",l)[1]]+=1
    return c
for n in sys.argv[1:]: print(n,{k:round(v,1) for k,v in sorted(mot(n).items())})
