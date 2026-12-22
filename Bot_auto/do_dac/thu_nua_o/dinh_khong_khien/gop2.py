import json,glob,collections,os,sys
S="/private/tmp/claude-501/s/072625228524/scratchpad/dkk/"
def main():
    KH=json.load(open(S+"khien_gio.json")) if os.path.exists(S+"khien_gio.json") else {}
    TT=collections.Counter(); H=collections.Counter(); HD=collections.Counter(); tong=mo=satd=0
    for f in sorted(glob.glob(S+"luon2/*.json")):
        d=json.load(open(f)); ep=[]
        for z in d["nhat"]:
            if ep and z["gio"]-ep[-1][-1]["gio"]<=.5: ep[-1].append(z)
            else: ep.append([z])
        m=sum(any(z["ra"]=="mo_dinh_luot" for z in e) for e in ep); s=0
        for e in ep:
            if any(z["ra"]=="mo_dinh_luot" for z in e): TT["mo_luot"]+=1; continue
            if any("DUOC" in z["h"] for z in e): TT["co_loi_nhung_"+("sat_noi" if any(z["sat"] and "DUOC" in z["h"] for z in e) else "khac")]+=1; s+=1; continue
            TT["khong_loi"]+=1
            z=e[-1]; c=set()
            for x in z["h"]:
                k=x.split(":")[-1] if not x.startswith("cua") else x
                H[x]+=1; c.add(k)
            HD["+".join(sorted(c))]+=1
        # nhip luot lien nhau >=3s
        g=[z["gio"] for z in d["nhat"] if z["ra"]=="mo_dinh_luot"]; k=0; t0=-9
        for x in g:
            if x-t0>=3: k+=1; t0=x
        khien=sum(z["ra"]=="mo_don_dinh" for z in d["nhat"])
        n=[z for z in d["sk"] if z[0]=="pro_bam" and "shield" in str(z[1].get("mon"))]
        print(os.path.basename(f)[:6],"dip",len(ep),"mo luot",m,"cach>=3s",k,"co loi ma khong mo",s,"mo_don_dinh(khien san)",khien); tong+=len(ep); mo+=k
    print(TT); print("ly do tung ben",H.most_common()); print("cap ly do",HD.most_common()); print("tong dip",tong,"mo luot cach 3s",mo)
main()
