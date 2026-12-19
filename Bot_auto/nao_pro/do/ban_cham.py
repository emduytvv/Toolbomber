"""phat lai dung luc QUYET DINH cua moi goc that, chi dung thong tin co luc do; cham bang chuyen that sau do"""
import sys,json,copy; from chung import *; from mo_hinh import phan_bo,nguy,NO
from nap_mon import nap_mon
vong_,nen=nap_mon("vong","nen_mon"); TSP=json.load(open(R+"/nao_pro/thong_so_pro.json")); MH=json.load(open(os.path.dirname(os.path.abspath(__file__))+"/mh.json"))
CV={'that': 1.2, 'het_day': 0.9, 'p_min': 0.06, 'that_min': 0.3, 'som_1': 0.04, 'muon_nhat': 0.28, 'khien_sat': 0.33, 'gia_het_kim': 1.8, 'du_keo': 0.07, 'du_rut': 0.05, 'keo_toi_da': 2, 'toi_bit': 0.12, 'du_sat': 0.075, 'w_min': 0.2, 'tre_cuoi': 0.08, 'som_cuoi': 0.12, 'lech_dung': 9, 'it_cua': 0.8, 'gan_bit': 165, 'phu': 1.0, 'o_dich': 1.0, 'keo': 0.12, 'doi': 0.4, 'giu': 0.4, 'p': 2.0, 'xet': 3, 'toi_da': 4, 'du_toi': 0.03, 'nghi': 0.1, 'vao_som': 0.17, 'tre_nhat': 0.1, 'som': 0.03, 'xa': 5, 'gan_cho': 1.5, 'nho_goc': 0.3, 'moi_nhip': 1, 'tran': 0.0022, 'nen_goc': 0.3, 'keo_goc': 0.2, 'dich_goc': 0.9, 'lech': [0.3, 0.8]}      # thông số BẢN CŨ 9bab793c, ghim lại để làm đối chứng
def gocs(tr):
    """[(gio no, {id})] cum no co qua tu no (tuoi >= 2.7)"""
    ds=sorted((b[4],i) for i,b in tr.B.items()); ra=[]; k=0
    while k<len(ds):
        j=k+1
        while j<len(ds) and ds[j][0]-ds[k][0]<.045: j+=1
        ids=[i for _,i in ds[k:j]]; no=ds[k][0]
        if any(2.7<=no-tr.B[i][0]<3.3 for i in ids): ra.append((no,set(ids)))
        k=j
    return ra
class Canh:
    """trang thai luc t, bo cac qua NOI non cua minh thuoc chinh goc nay"""
    def __init__(s,tr,t,bo,cuu):
        m=s.m=tr.mau(t); s.tr=tr; s.t=t; l=m[2]; me=m[3]; B=tr.B; s.bom=[(b[0],b[1],min(B[b[0]][2] or 8,14),B[b[0]][0]+NO,bool(b[3])) for b in m[5] if b[0] not in bo]; ds=[list(z) for z in s.bom]
        for _ in ds:
            doi=False
            for a in ds:
                for b in ds:
                    if b[3]>a[3] and b[1] in phu(l,a[1],a[2]): b[3]=a[3]; doi=True
            if not doi: break
        s.bom=ds; s.ob={b[1] for b in ds}; s.dich=tr.dich(m); s.suat=me[6]-sum(b[4] for b in ds); s.gia={e[0]:1.8 if cuu.get(e[0],0)>=3 else 1.0 for e in s.dich}; s.suc=max(me[5],1); s.v=max(33.3*(me[4] or 6),60)*.96
        s.tia={z[0]:t+max(z[1],0)+.12 for z in m[6]}
        s.tt=nen.TinhThe(t,l,me[0],me[1],s.v,None,s.suc,s.suat,{b[1]:(b[3],b[2],b[4]) for b in ds},tia=s.tia,het_khien=t+me[8]/1000-.12 if me[7] and me[8]>0 else 0.0,dich=[nen.Dich(e[0],e[2],e[3],max(33.3*e[4],120),H.get(e[5]),loai="may_cuc_kho") for e in s.dich])
        s._ng=None; s._pb={}
        s.mn=[sum(1<<i for i in phu(l,b[1],b[2])) for b in ds]
    def pb(s,dt):
        k=round(dt,2)
        if k not in s._pb:
            if s._ng is None:
                s._ng={i for i in s.tia}
                for b in s.bom:
                    if b[3]-s.t<1.6: s._ng|=phu(s.m[2],b[1],b[2])
            s._pb[k]=[(e,phan_bo(s.m[2],s.ob,s._ng,e[2],e[3],max(33.3*e[4],120),H.get(e[5]),k,MH["c"])) for e in s.dich]
        return s._pb[k]
    def khac(s,v,luc):
        """mat na vung moi bom dang nam (ke ca goc) con nam toi luc `luc` + tia con chay"""
        r=0
        for b,mn in zip(s.bom,s.mn):
            if b[3]>luc-.02: r|=mn
        for i,het in s.tia.items():
            if het>luc: r|=1<<i
        return r
def that_cu(s,mat,dt):
    n=0.0; l=s.m[2]
    for e in s.dich:
        o=o_cua(*di_thang(s.m,e,dt)); n+=(1.0 if mat>>o&1 else .3 if any(mat>>j&1 for _,j in BEN[o] if l[j]=="0") else 0)*s.gia[e[0]]
    return n
class Cu:
    ten="cu 9bab793c"; toi_da=CV["keo_toi_da"]
    def chuan(s,c):
        c.gan=vong_.gan_dich(c.tt,2) if c.dich else 0; c.cho=0; l=c.m[2]
        for e in c.dich:
            for i in {o_cua(e[2],e[3]),o_cua(*di_thang(c.m,e,.2)),o_cua(*di_thang(c.m,e,.4))}:
                c.cho|=1<<i
                for _,j in BEN[i]:
                    if l[j]=="0": c.cho|=1<<j
    def re(s,c,v):
        cc=CV; n=bin(v.cuoi&c.gan).count("1"); gan=sum(abs(e[2]/40-.5-v.ra[0]%15)+abs(e[3]/40-.5-v.ra[0]//15)<=3 for e in c.dich); th=that_cu(c,v.cuoi,min(max(v.gio[-1]+.08-c.t,0),.6))
        return cc["phu"]*min(bin(v.cuoi&c.cho).count("1"),6)/6-cc["it_cua"]*max(gan+1-v.so_ra,0)+cc["o_dich"]*min(n,10)/10+cc["keo"]*(len(v.day)-1)+cc["that"]*min(th,2)*(cc["het_day"] if len(v.day)>1 else 1)-cc["doi"]*(v.gio[0]-c.t)
    def ky(s,c,v,x):
        p=sum(q*c.gia.get(i,1) for i,q in vong_.cham(c.tt,v).items()) if c.dich else 0; th=that_cu(c,v.cuoi,min(max(v.gio[-1]+.08-c.t,0),.6))
        if p<CV["p_min"] and th<CV["that_min"]: return None
        return x+CV["p"]*min(p,1.5),p
    def bam(s,c,v,p): return not(that_cu(c,v.cuoi,.08)<CV["that_min"] and p<.5)
def tran(f,kieu,cho_tran=False):
    tr=Tr(f); cuu={}; nh={}; tt_cuu=[]; KQ=[{"n":0,"tha":0,"dat":0,"k2":0} for _ in kieu]; tran_=[0,0]
    for m in tr.M:
        for e in m[4]:
            if nh.get(e[0]) and not e[6] and not e[9]: cuu[e[0]]=cuu.get(e[0],0)+1; tt_cuu.append((m[0],dict(cuu)))
            nh[e[0]]=e[6]
    for no,ids in gocs(tr):
        bo={i for i in ids if tr.B[i][3] and no-tr.B[i][0]<.95}; m=tr.mau(no-.5)
        if m[3][9] or m[3][10] or m[1]<12 or m[1]>179 or not tr.dich(m): continue
        cu_=next((c for t,c in reversed(tt_cuu) if t<no-1),{}); plan=[None]*len(kieu); khoa=[False]*len(kieu); tot=False; co=False; t=no-1.3
        while t<no-.4:
            c=Canh(tr,t,bo,cu_); t+=.1
            if c.suat<=0 or c.m[3][10]: continue
            g=[b for b in c.bom if b[0] in ids and b[0] not in bo]
            if not g: continue
            gn=min(b[3] for b in g); ds0=vong_.tim(c.tt,toi_da=2,chi_goc=(gn,),khien_sat=CV["khien_sat"])
            for k,K in enumerate(kieu):
                if khoa[k]: continue
                if plan[k] and plan[k][0].gio[0]-.04*(len(plan[k][0].day)==1)-c.t<.12: khoa[k]=True; continue
                ds=[v for v in ds0 if len(v.day)<=K.toi_da]
                if not ds: 
                    if plan[k] and plan[k][0].gio[0]-c.t<.2: khoa[k]=True
                    else: plan[k]=None
                    continue
                K.chuan(c); x=sorted(((K.re(c,v)+(CV["giu"] if plan[k] and plan[k][0].day==v.day else 0),v) for v in ds),key=lambda z:-z[0])[:getattr(K,"xet",3)]; b=None
                for a,v in x:
                    z=K.ky(c,v,a)
                    if z and (b is None or z[0]>b[0]): b=(z[0],v,z[1])
                plan[k]=(b[1],b[2],b[0]) if b else None
            if cho_tran and ds0 and any(0<=v.gio[0]-c.t<.25 for v in ds0):
                co=True
                if not tot: tot=any(dat(tr,v,bo,c) for v in ds0 if 0<=v.gio[0]-c.t<.25)
        tran_[0]+=co; tran_[1]+=tot
        for k,K in enumerate(kieu):
            KQ[k]["n"]+=1
            if not plan[k]: continue
            v,p,_=plan[k]; c=Canh(tr,v.gio[-1],bo,cu_)
            if v.gio[-1]>no-.2 or not K.bam(c,v,p): continue
            KQ[k]["tha"]+=1; KQ[k]["dat"]+=dat(tr,v,bo,c); KQ[k]["k2"]+=len(v.day)>1
    return KQ,tran_
def dat(tr,v,bo,c):
    th=v.gio[-1]+.075; m=tr.mau(th); l=m[2]; bo2=bo|{b[0] for b in m[5] if b[3] and tr.B[b[0]][0]>v.gio[0]-.05}; cu=vung_khac(tr,m,bo2)
    for d in v.day[:-1]: cu=cu|phu(l,d,c.suc)
    s=phu(l,v.day[-1],c.suc)-cu; return any(o_cua(e[2],e[3]) in s for e in tr.dich(m))
def bang(fs,kieu,cho_tran=False):
    T=[{"n":0,"tha":0,"dat":0,"k2":0} for _ in kieu]; tt=[0,0]
    for f in fs:
        K,t=tran(f,kieu,cho_tran)
        for a,b in zip(T,K):
            for z in a: a[z]+=b[z]
        tt[0]+=t[0]; tt[1]+=t[1]
    for K,a in zip(kieu,T): print(f"{K.ten:34s} goc {a['n']:4d} tha {a['tha']:4d} phu that {a['dat']:4d} = {100*a['dat']/max(a['tha'],1):.0f}% cua qua tha, {100*a['dat']/max(a['n'],1):.0f}% cua goc, day 2: {a['k2']}",flush=True)
    if cho_tran: print("   goc co vong kha thi",tt[0],"trong do co it nhat 1 vong phu that (biet truoc tuong lai)",tt[1])
    return T
if __name__=="__main__": bang(sys.argv[1:],[Cu()],True)
