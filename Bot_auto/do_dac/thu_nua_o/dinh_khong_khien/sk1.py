import json,gzip,collections
R="/Users/duy/Toolbomber/Bot_auto/do_dac/ban_ghi/"
if __name__=="__main__":
    f=R+json.load(open(R+"lo_lo24.json"))["tran"][0]["file"]
    C=collections.Counter(); K={}
    for i,l in enumerate(gzip.open(f,"rt")):
        d=json.loads(l)
        if i<3: print(l[:1200])
        k=d.get("loai") or d.get("sk") or d.get("k") or tuple(d)[:3]
        C[k]+=1; K.setdefault(k,l[:400])
    for k,n in C.most_common(): print(n,k,K[k][:350] if "dinh" in str(k) or "luot" in str(k) or "mon" in str(k) or "khien" in str(k) or "xet" in str(k) or "bam" in str(k) else "")
