"""Đo PHỦ THẬT của quả nối theo vòng (định nghĩa review Codex lô 3; đối chứng khớp 22 / 61, 27 / 93, 12 / 49, 16 / 39).   python dem_phu.py FILE.jsonl.gz ...   (chỉ đọc). Lúc quả hiện: có máy sống, không nhốt / khiên / bất tử, đứng trong tia riêng quả đó, ngoài tia đang cháy và ngoài vùng mọi bom khác"""
import sys,gzip,json; import os; D = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [D, os.path.join(D, "..", "nao")]
from doc import NguonPhatLai
from duong import o_phu,o_cua,cs
T=[0]*4
for f in sys.argv[1:]:
    L=[]
    for l in gzip.open(f,"rt"):
        if '"sk":"pro_vong_tha"' in l: L.append(json.loads(l))
        elif '"sk":"pro_don"' in l and '"kieu":"vong' in l and L and "o" not in L[-1]: L[-1]["o"]=json.loads(l)["o"]
    for n,d in enumerate(L): d["cuoi"]=n+1==len(L) or L[n+1]["k"]<=d["k"]
    ng=NguonPhatLai(f,0); thay=set(); cho=L[:]; kq=[]
    while True:
        m=ng.lay()
        if m is None:
            if ng.het: break
            continue
        s=ng.s
        if not s.get("luoi"): continue
        for b in s["bong"]:
            if b[0] in thay: continue
            thay.add(b[0]); i=cs((b[1],b[2])); d=next((d for d in cho if d.get("o")==i and -.02<=s["t"]-d["t"]<=.25),None)
            if not d: continue
            cho.remove(d); moi=o_phu(s["luoi"],i,b[5] or 8)[0]; cu={cs((t[0],t[1])) for t in s["tia"]}
            for c in s["bong"]:
                if c[0]!=b[0]: cu|=set(o_phu(s["luoi"],cs((c[1],c[2])),c[5] or 8)[0])
            o=[o_cua(x["x2"],x["y2"]) for x in s["nguoi"] if not x["minh"] and x["song"] and not x["guc"] and not x["nhot"] and not x["khien"] and not x["bat_tu"]]
            kq.append((d["cuoi"],any(j in moi and j not in cu for j in o)))
    a=len(kq); c=[z for z in kq if z[0]]; print(f[-27:-13],"moi qua",sum(z[1] for z in kq),"/",a,"| qua cuoi",sum(z[1] for z in c),"/",len(c))
