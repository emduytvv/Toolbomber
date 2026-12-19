import sys; from chung import *; from collections import Counter,defaultdict
TEN={"dat":"ĐẠT","khong_o_moi":"quả không phủ thêm ô mới nào","vung_khac":"địch trong tia nhưng ô đó vốn trong vùng bom khác","roi":"địch rời ô lúc mình đi / đợi đặt","doan":"đoán hướng sai","sat":"địch chỉ ở sát cạnh, chưa từng ở trong","xa":"không có địch trong tầm 2 bước","che":"địch duy nhất quanh đó đang khiên / nhốt / bất tử"}
def mot(tr,d):
    b=tr.B[d["id"]]; th=b[0]; m=tr.mau(th); mp=tr.mau(d["t"]); moi=phu(m[2],b[1],b[2] or m[3][5]); cu=vung_khac(tr,m,(d["id"],)); sach=moi-cu; ds=tr.dich(m); o=[o_cua(e[2],e[3]) for e in ds]
    g=[tr.B[i] for i in d["gocs"] if i in tr.B]; cung=bool(g) and any(abs(x[4]-b[4])<.045 for x in g); con=min((x[4] for x in g),default=0)-th
    # keo thang: goc gan nhat cung hang/cot va phan moi chi nam tren cung duong thang do
    thang=any((x[1]%15==b[1]%15 and all(i%15==b[1]%15 for i in sach)) or (x[1]//15==b[1]//15 and all(i//15==b[1]//15 for i in sach)) for x in g) if sach else True
    if any(i in sach for i in o): k="dat"
    elif not sach: k="khong_o_moi"
    elif any(i in moi for i in o): k="vung_khac"
    else:
        tung=doan=False
        for dt in (0,.1,.2,.3,.4):
            q=tr.mau(d["t"]-dt)
            for e in tr.dich(q):
                tung|=o_cua(e[2],e[3]) in sach; doan|=o_cua(*di_thang(q,e,dt+.08)) in sach
        gan=buoc(m[2],sach,2); k="roi" if tung else "doan" if doan else "sat" if any(i in gan for i in o) else "che" if any(o_cua(e[2],e[3]) in gan and not e[9] for e in m[4]) else "xa"
    return dict(k=k,cung=cung,con=con,thang=thang,sach=len(sach),nd=len(ds),K=d["K"],kk=d["k"],gio=d["gio"] if "gio" in d else round(m[1],2),that=d.get("that"),p=d["p"],kho=dict(goc=None))
if __name__=="__main__":
    TT=Counter(); bang=defaultdict(Counter)
    for f in sys.argv[1:]:
        tr=Tr(f); C=Counter(); n=0; kc=Counter(); ds=[]
        for d in vong(tr):
            if not d["cuoi"]: continue
            r=mot(tr,d); ds.append(r); bang[r["k"]][f]+=1; kc["khong cung no"]+=not r["cung"]; kc["keo thang duoi"]+=r["thang"]; kc["hut+thang"]+=r["thang"] and r["k"]!="dat"; kc["28-35"]+=.28<=r["con"]<=.35; n+=1; TT[r["k"],r["nd"]]+=1
        print(f,"n",n,dict(kc),"o moi TB",round(sum(r["sach"] for r in ds)/max(n,1),1))
    for k in TEN: print(f"{TEN[k]:62s}",[bang[k][f] for f in sys.argv[1:]],sum(bang[k].values()))
    print("theo so may con danh duoc (khong che):",{nd:(sum(v for (k,n),v in TT.items() if n==nd and k=="dat"),sum(v for (k,n),v in TT.items() if n==nd)) for nd in range(5)})
