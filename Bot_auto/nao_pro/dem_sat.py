"""Quả nối hiện lúc gốc còn bao lâu, đếm theo nấc 0,1 s.   python nao_pro/dem_sat.py FILE.jsonl.gz   (chạy từ Bot_auto/, chỉ đọc)"""
import sys,collections
sys.path.insert(0,"do_dac")
from ghi import doc_ban_ghi
f=sys.argv[1]; B={}; mat={}; deco=collections.Counter(); nhot=collections.defaultdict(list); cu={}
for s,e in doc_ban_ghi(f):
    if e or s.get("man")!=4 or not s.get("nguoi") or s.get("gio") is None: continue
    g=s["gio"]; m=next((n for n in s["nguoi"] if n["minh"]),None); ids=set()
    for n in s["nguoi"]:
        if not n["minh"]:
            if (n["nhot"] and not cu.get((n["id"],0))) or (n["khien"] and not cu.get((n["id"],1))): nhot[bool(n["nhot"])].append((g,n["x2"]/40-.5,n["y2"]/40-.5))
            cu[n["id"],0]=n["nhot"]; cu[n["id"],1]=n["khien"]
    for z in s["bong"]:
        ids.add(z[0])
        if z[0] not in B:
            B[z[0]]=(g,z[1],z[2],z[6])
            if m and abs(m["x"]/40-.5-z[1])+abs(m["y"]/40-.5-z[2])<.8: deco[z[6]]+=1
    for i in B:
        if i not in ids and i not in mat: mat[i]=g
me=deco.most_common(1)[0][0]; H=collections.Counter()
for i,v in B.items():
    if v[3]!=me or i not in mat: continue
    w=mat[i]-v[0]
    if w<.8: H[min(7,int(w*10))]+=1
print(f[-27:-13],"con (0,1 s moi nac 0..7):",[H[k] for k in range(8)])
