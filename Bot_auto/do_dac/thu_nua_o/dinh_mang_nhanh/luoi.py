"""LUOI GIA mang that (tu viet, CHUA THAM DINH): game chay 120 khung/s, bot thay mau theo khoang cach that, phim an sau 2-12 ms + khung ke, o bom chot 4-24 ms sau Space, gio no + gio Dinh hien rut tu bang DO.
python luoi.py THU_MUC_BOT_AUTO CHE_DO(cu|goc) MANG(moi|cu) [n moi ca]"""
import sys,os,json,random,collections,gzip,glob,bisect
B,CD,MANG=sys.argv[1:4]; N=int(sys.argv[4]) if len(sys.argv)>4 else 4
sys.path[:0]=[os.path.join(B,"nao_pro"),os.path.join(B,"nao")]
from nap_mon import nap_mon
don_no,nen=nap_mon("don_no","nen_mon")
from nguy import trung_nhieu
from kieu import SoDo
from duong import VEC,o_,o_cua
so=SoDo(); RONG="0"*195
NO=json.load(open("no.json"))[MANG]      # [mau cuoi chua no, mau dau thay no] ms sau Space, tung cu that
PIN={"moi":[22,22,24,29,29,31,35,35,38,40,41,41,41,42,43,45,47,48,50,51,51,52,53,53,56,60,73],"cu":[47,48,48,52,52,52,53,55,56,56,60,61,61,61,63,63,67,68,70,71,72,73,74,74,76,76,77,77,78,78,80,85,88,101,115]}[MANG]
KHO=os.environ.get("KHO")=="1"; PH=(.004,.026) if KHO else (.001,.010); HS=.6 if KHO else 1.0; CHOT=.030 if KHO else .016
RTT={"moi":.0114,"cu":.037}[MANG]
def nhip():
    f="nhip_%s.json"%MANG
    if not os.path.exists(f):
        R="/Users/duy/Toolbomber/Bot_auto/do_dac/ban_ghi/"; g=[]
        for t in {"moi":["014018","014633","015302"],"cu":["122046","122709","152905"]}[MANG]:
            T=[]
            for l in gzip.open(glob.glob(R+f"*{t}_pro.jsonl.gz")[0],"rt"):
                d=json.loads(l)
                if "nguoi" in d and d.get("gio",0)>5: T.append(d["t"])
            g+=[round(b-a,5) for a,b in zip(T,T[1:]) if .002<b-a<.06]
        json.dump(g,open(f,"w"))
    return json.load(open(f))
G=nhip()
def ca(rd,toc,h,dx,dy,tao,nho=None):
    v=33.3*toc; c,r=5,5; tt=nen.TinhThe(now=100.0,luoi=RONG,x=c*40+20.0+dx,y=r*40+20.0+dy,v=v,suc=4,suat=3,tui={"pin":2})
    m=tao(); P=tt.o; m.mo_luot(tt,h); gx,gy=tt.x,tt.y; t=100.0; ig=rd.randrange(len(G)); khung=1/120; tk=t+rd.random()*khung; phim=None; doi=[]; viec=[]; no=None; dinh=False; kq=None; obom=None; tieu=False; tsp=None; tia=[]
    ts=t; vet=[]
    while t<104:
        # khung game
        if tk<=ts:
            t=tk; tk+=khung*rd.uniform(.9,1.1)
            for z in [z for z in doi if z[0]<=t]: phim=z[1]; doi.remove(z)
            if phim is not None: gx+=VEC[phim][0]*v*khung; gy+=VEC[phim][1]*v*khung
            for z in [z for z in viec if z[0]<=t]:
                viec.remove(z)
                if z[1]=="pinO": viec.append((z[0]+z[2],"pin",int((gy+4)//40)*15+int(gx//40)))
                elif z[1]=="pin": tt.bay[z[2]]="pin"; tt.tui["pin"]-=1
                elif z[1]=="bomO": obom=int((gy+4)//40)*15+int(gx//40)
                elif z[1]=="no":
                    if tt.bay.pop(obom,None): no=t; tia=[o_(i) for i,_ in nen.canh(tt.luoi,obom,tt.suc)]
            if no and t-no<.76 and not dinh and trung_nhieu(gx,gy,tia,so): dinh=True
            continue
        t=ts; ts+=G[ig%len(G)]; ig+=1
        tt.now=t; tt.x,tt.y=gx,gy
        l=m.nhip(tt,True); kq=l.xong or kq; vet.append((round((t-100)*1e3),round((gx-c*40-20)*(1 if h==0 else -1),1),round(gy-r*40-20,1),l.h,l.bam,l.space,m.dang))
        if l.xong: tt.h=None
        gui=t+.002
        if l.bam=="pin": tieu=True; p=rd.choice(PIN)/1e3; d=min(rd.uniform(.004,.02),p-.005); viec.append((gui+d,"pinO",p-d))
        hh=None if l.xong else l.h
        if hh!=tt.h or not vet[:-1]: doi.append((gui+rd.uniform(*PH),hh))
        tt.h=hh
        if l.space: tsp=gui; n=rd.uniform(*rd.choice(NO))/1e3; n=max(n*HS,.008); d=min(rd.uniform(.003,CHOT),n-.004); viec+= [(gui+d,"bomO"),(gui+n,"no")]
        if not m.dang and (no is None or t-no>.8) and not viec: break
        if not m.dang and no is None and t-100>2.2: break
    k="dinh" if dinh else "no" if no else "hao" if tieu else "bo"
    if nho is not None: nho.append(vet)
    return k,kq,round((tsp-100)*1e3) if tsp else None,obom==P
def tao():
    m=don_no.Dinh()
    if CD!="cu": m.goc={**don_no.GOC,**json.loads(os.environ.get("GOC","{}"))}
    return m
def main():
    C=collections.Counter(); X=collections.Counter(); S=[]; rd=random.Random(7); V=collections.defaultdict(collections.Counter)
    for toc in (6,7.7,8.65,9.6,10):
        for h in (0,1):
            for dx in (-16,-8,0,8,16):
                for dy in (-14,-5,0,6,13):
                    for _ in range(N):
                        k,kq,s,_o=ca(rd,toc,h,dx+rd.uniform(-2.5,2.5),dy+rd.uniform(-2.5,2.5),tao); C[k]+=1; V[toc][k]+=1; X[kq]+=1
                        if s: S.append(s)
    S.sort(); print(CD,MANG,"tong",sum(C.values()),dict(C),"| dinh / da no: %.1f %%"%(100*C["dinh"]/max(C["dinh"]+C["no"],1)),"| mo -> Space ms giua",S[len(S)//2] if S else None,"p90",S[int(len(S)*.9)] if S else None,dict(X)); print("   theo toc",{k:dict(z) for k,z in V.items()})
if __name__=="__main__": main()
