"""Boss dính nhờ gì, bom nối còn bao lâu thì trúng, boss rời vùng nổ sau mấy giây.   python mo_bom.py [FILE_GỐC ...]   (mặc định: mọi trận boss có bản ghi; chỉ đọc)"""
import sys,collections,statistics as st,glob,os
D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D)
from bang_lo import nap,tia_cua,KB,BOSS
C=collections.defaultdict(lambda:[0,0,0,0]); ra=collections.defaultdict(list); dem=collections.Counter(); nk=collections.Counter(); ntr=0; bo=0
fs=[f"{D}/ban_ghi/{g}_MxD.jsonl.gz" for g in sys.argv[1:]] or sorted(glob.glob(D+"/ban_ghi/*_MxD.jsonl.gz"))
for f in fs:
    goc=os.path.basename(f)[:-len("_MxD.jsonl.gz")]
    try:
        L=nap(goc,"MxD"); kh=[s for s,e in L if e is None and s["man"]==4 and s["nguoi"]]; boss=next((n for s in kh for n in s["nguoi"] if n["ma"] in BOSS),None)
        if not boss or kh[-1]["gio"]<8: continue
    except Exception as ex: bo+=1; continue
    ntr+=1; ev=[(s["gio"],e) for s,e in L if e and s["gio"] is not None]; bid=boss["id"]; loai=BOSS[boss["ma"]]; B={}; mat={}; P=[]; nh=[]; prev=None
    for s in kh:
        b=next((n for n in s["nguoi"] if n["id"]==bid),None)
        if b: P.append((s["gio"],int(b["x2"]//40),int(b["y2"]//40),bool(b["nhot"]),bool(b["khien"]),b["toc"]))
        if b and prev and b["nhot"] and not prev["nhot"]: nh.append(s["gio"])
        prev=b or prev; ids=set()
        for z in s["bong"]:
            ids.add(z[0]); v=B.setdefault(z[0],dict(t=s["gio"],o=tuple(z[1:3]),ai=KB.get(z[6],"BOSS"),pw=z[5],l=s["luoi"])); v["l"]=s["luoi"]; v["pw"]=max(v["pw"],z[5])
        for i in B:
            if i not in ids and i not in mat: mat[i]=s["gio"]
    import bisect; G=[p[0] for p in P]; pos=lambda t:P[max(0,bisect.bisect_right(G,t)-1)]
    xa={e["id"] for _,e in ev if e.get("sk")=="boss_xa_dat"}; dn=[g for g,e in ev if e.get("sk")=="boss_don" and e.get("no") is not None]
    vung=lambda v:tia_cua(v["o"],v["l"],v["pw"] or 7)
    # vu no = cac bong cua MxD no cung luc
    for h in nh:
        if any(-.1<=h-g<=.8 for g in dn): nk[loai,"Dinh"]+=1; continue
        q=[i for i in mat if -.05<=h-mat[i]<=.8]; o=pos(h)[1:3]; gan=lambda i:min(abs(a-o[0])+abs(b-o[1]) for a,b in vung(B[i]))<=1
        q=[i for i in q if gan(i)]
        if any(i in xa for i in q): nk[loai,"Bong DK"]+=1
        elif any(B[i]["ai"]=="MxD" for i in q):
            w=min(mat[i]-B[i]["t"] for i in q if B[i]["ai"]=="MxD"); nk[loai,"noi <1,5" if w<1.5 else "noi 1,5-2,7" if w<2.7 else "bom du gio"]+=1
        elif q: nk[loai,"bom "+B[q[0]]["ai"]]+=1
        else: nk[loai,"khong ro"]+=1
    for i,v in B.items():
        if v["ai"]!="MxD" or i not in mat: continue
        n=mat[i]; w=n-v["t"]; phu=vung(v); a=pos(v["t"])
        trong=(a[1],a[2]) in phu; cuoi=pos(n-.02); hit=any(-.05<=h-n<=.75 for h in nh) and min(abs(cuoi[1]-c)+abs(cuoi[2]-r) for c,r in phu)<=1
        k="<0,5" if w<.5 else "0,5-0,8" if w<.8 else "0,8-1,5" if w<1.5 else "1,5-2,7" if w<2.7 else "~3"
        if i in xa: k="BONG DK "+k                                  # Bóng điều khiển tách riêng, không tính là bom nối (review Codex 19/12)
        if a[3]: k+=" (dang nhot)"
        c=C[loai,"TRONG" if trong else "ngoai",k]; c[0]+=1; c[1]+=hit; c[2]+=(cuoi[1],cuoi[2]) in phu; c[3]+=cuoi[4]
        if trong and not a[3]:
            t=next((p[0]-v["t"] for p in P if p[0]>v["t"] and (p[1],p[2]) not in phu),None)
            if t is not None and t<w: ra[loai].append(t)
            else: dem[loai,"khong ra kip"]+=1
print("tran",ntr,"loi",bo); print("boss dinh do:",{k[0][:5]:{q[1]:v for q,v in nk.items() if q[0]==k[0]} for k in nk})
print("loai | luc tha boss o | gio nam : qua, trung, con trong vung luc no, dang khien luc no")
for k in sorted(C): print("  ",k,C[k],f"{100*C[k][1]/C[k][0]:.0f}%")
for k,v in ra.items(): v.sort(); q=lambda x:round(v[int(x*(len(v)-1))],2); print(k,"boss ra khoi vung no sau (s): p10",q(.1),"p25",q(.25),"p50",q(.5),"p75",q(.75),"p90",q(.9),"n",len(v),"| khong ra",dem[k,"khong ra kip"])
