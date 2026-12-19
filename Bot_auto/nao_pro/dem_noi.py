"""Đếm quả GỐC (nằm đủ giờ) bị bỏ trống và số lần nối sát / kéo 2+ quả của nick mình trong 1 trận.   python dem_noi.py FILE.jsonl.gz   (chỉ đọc)"""
import sys,os,collections,statistics as st
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "do_dac"))
from ghi import doc_ban_ghi
f=sys.argv[1]; B={}; mat={}; deco=collections.Counter(); g=0; cu=None; moi=[]; pm=[]; nhot=[]; nc={}
for s,e in doc_ban_ghi(f):
    if e:
        continue
    if s.get("man")!=4 or not s.get("nguoi") or s.get("gio") is None: continue
    g=s["gio"]; ids=set()
    m=next((n for n in s["nguoi"] if n["minh"]),None)
    for n in s["nguoi"]:
        if not n["minh"]:
            if n["nhot"] and not nc.get(n["id"]): nhot.append((g,n["x2"]/40-.5,n["y2"]/40-.5))
            nc[n["id"]]=n["nhot"]
    for z in s["bong"]:
        ids.add(z[0])
        if z[0] not in B:
            B[z[0]]=dict(t=g,o=(z[1],z[2]),d=z[6],pw=z[5]); 
            if m and abs(m["x"]/40-.5-z[1])+abs(m["y"]/40-.5-z[2])<0.8: deco[z[6]]+=1
        B[z[0]]["pw"]=max(B[z[0]]["pw"],z[5])
    for i in B:
        if i not in ids and i not in mat: mat[i]=g
tot=g; me=deco.most_common(1)[0][0]
M=sorted((mat[i],mat[i]-v["t"],v["o"],v["pw"]) for i,v in B.items() if v["d"]==me and i in mat)
# cum no cung luc
C=[]; 
for x in M:
    if C and x[0]-C[-1][-1][0]<0.045: C[-1].append(x)
    else: C.append([x])
goc=[c for c in C if max(x[1] for x in c)>=2.7]
tr=noi6=noi15=nhieu=0
for c in goc:
    a=[x[1] for x in c]; s6=sum(v<0.6 for v in a); s15=sum(0.6<=v<1.5 for v in a)
    noi6+=s6>0; noi15+=(s6==0 and s15>0); nhieu+=s6>=2; tr+=len(c)==1
print(os.path.basename(f)[9:15],f"{tot:.0f}s bom {len(M)} | dot no co goc {len(goc)}: quả lẻ bỏ trống {tr} ({100*tr//max(1,len(goc))}%), có nối sát <0,6s {noi6}, nối 0,6-1,5s {noi15}, kéo 2+ quả nối sát {nhieu}")
