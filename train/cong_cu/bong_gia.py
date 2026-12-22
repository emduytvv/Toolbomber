"""bong_gia.py (17/12): tìm "bóng giả đứng yên": ô nằm trong `bong` của quyet_dinh liền >= 5 s (khe <= 0,6 s); bóng thật nổ sau ~3 s. Chạy: python cong_cu/bong_gia.py [mẫu thư mục, mặc định *tc15*]. Chỉ đọc."""
import sys,json,glob,os,collections
res=[]
G = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "du_lieu", "ghi"); os.chdir(G)
for d in sorted(glob.glob(sys.argv[1] if len(sys.argv) > 1 else "*tc15*")):
    f=d+"/quyet_dinh.txt"
    if not os.path.exists(f): continue
    last={}; start={}; best={}
    for l in open(f,errors="ignore"):
        if not l.startswith('{'): continue
        try: j=json.loads(l)
        except: continue
        t=j.get('t'); 
        if t is None: continue
        for b in j.get('bong',[]):
            o=tuple(b)
            if o in last and t-last[o]<=0.6: pass
            else: start[o]=t
            last[o]=t
            if t-start[o]>best.get(o,(0,0))[0]: best[o]=(t-start[o],start[o])
    bad={o:v for o,v in best.items() if v[0]>=5.0}
    res.append((d,bad))
n=sum(1 for d,b in res if b)
print("lượt",len(res),"có bóng đứng >=5 s:",n)
for d,b in res:
    if b: print(d[:22], {str(o):(round(v[0],1),round(v[1],1)) for o,v in b.items()})
