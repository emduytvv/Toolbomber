"""23 cu Dinh bam khien: ngay luc do vi sao khong luot; 0,5 s truoc / 6 s sau co loi luot khong (chi tinh khi con Dinh that)"""
import json,collections,os
S="/private/tmp/claude-501/s/072625228524/scratchpad/dkk/"
G={"085249":[41.03,51.45],"085603":[14.1,43.81],"085916":[24.22,33.7],"122046":[34.1,49.39],"122353":[19.14,47.63],"122709":[24.58],"125542":[34.93,45.93],"125856":[13.3,30.38],"130210":[29.27,46.1],"152551":[18.53,39.38],"152905":[22.07,40.37],"153220":[13.62,38.48]}
def main():
    C=collections.Counter(); n=0
    for f,gs in G.items():
        p=S+f"luon/{f}.json"
        if not os.path.exists(p): continue
        N=json.load(open(p))["nhat"]
        for g in gs:
            z=[z for z in N if g-.75<=z["gio"]<=g-.02 and z["h"]!=["het_dinh"]*2]; n+=1
            if not z: print(f,g,"khong co nhip"); C["khong_ro"]+=1; continue
            e=z[-1]; vi="sat_noi" if e["sat"] and "DUOC" in e["h"] else "co_loi" if "DUOC" in e["h"] else "+".join(sorted({x if x.startswith("cua") else x.split(":")[-1] for x in e["h"]})); C[vi]+=1; print(f,g,round(g-e["gio"],2),e["h"],e["lech"],"sat" if e["sat"] else "",vi)
    print(n,C.most_common())
main()
