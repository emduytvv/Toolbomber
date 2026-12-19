"""ban ghi -> pickle gon: mau (gop ~8 ms), su kien"""
import sys,gzip,json,pickle,os; import os; R=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."); sys.path[:0]=[R+"/nao_pro",R+"/nao"]
from doc import NguonPhatLai
from duong import cs
for f in sys.argv[2:]:
    ev=[json.loads(l) for l in gzip.open(f,"rt") if '"sk"' in l[:60]]; ng=NguonPhatLai(f,0); M=[]; pw={}; kb={}
    for e in ev:
        if e["sk"]=="vao_tran": kb=e.get("kieu_bong") or {}
    while True:
        m=ng.lay()
        if m is None:
            if ng.het: break
            continue
        s=ng.s
        if s["man"]!=4 or not s["nguoi"] or not s.get("luoi"): continue
        me=next((x for x in s["nguoi"] if x["minh"]),None)
        if me is None: continue
        for b in s["bong"]:
            if b[5]>0 or b[0] not in pw: pw[b[0]]=b[5]
        M.append((s["t"],s["gio"],s["luoi"],(me["x"],me["y"],me["x2"],me["y2"],me["toc"],me["suc"],me["bong"],me["khien"],me["khien_ms"],me["guc"],me["nhot"]),
          tuple((x["id"],x["ten"],x["x2"],x["y2"],x["toc"] or 6,x["huong"] if x["di"] else None,x["nhot"],x["khien"],x["bat_tu"],bool(x["guc"] or not x["song"])) for x in s["nguoi"] if not x["minh"]),
          tuple((b[0],cs((b[1],b[2])),pw[b[0]],b[6] if len(b)>6 else "") for b in s["bong"]), tuple((cs((z[0],z[1])),z[2],z[3]) for z in s["tia"]), bytes(0) ))
    pickle.dump(dict(f=os.path.basename(f)[9:15],ev=ev,M=M,kb=kb),open(sys.argv[1]+"/"+os.path.basename(f)[9:15]+".pkl","wb"),4); print(os.path.basename(f),len(M),flush=True)
