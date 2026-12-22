"""dt.py THU_MUC_BOT_AUTO CONG_TAC(0/1/-) HAT_TU HAT_DEN [giay] : dien tap tat dinh, in 1 dong JSON moi hat"""
import sys,os,io,json,contextlib,hashlib,itertools
# dt2: argv2 = cong tac "a=0,b=1"; LAC=1: nhip that cua tran 122046 thay 8,3 ms deu; do gio mon khac phai cho
B,ct,a,b=sys.argv[1:5]; giay=float(sys.argv[5]) if len(sys.argv)>5 else 60.0
sys.path[:0]=[os.path.join(B,"nao_pro"),os.path.join(B,"nao")]
def main():
    import time as _t, nao_pro as np_, vong_noi, vong_pro, types
    src=open(os.path.join(B,"nao_pro","dien_tap.py")).read()
    if os.environ.get("LAC")=="1":
        assert src.count("        t += dt; gio = t - t0 + 5")==1; src=src.replace("        t += dt; gio = t - t0 + 5","        dt = next(LAC_); t += dt; gio = t - t0 + 5")
    M=os.environ.get("MANG")
    if M:
        import random as _r
        RD=_r.Random(int(sys.argv[3])*31+7); H=os.path.dirname(os.path.abspath(__file__)); NO_=json.load(open(os.path.join(H,"no.json")))[M]; PIN_={"moi":[22,22,24,29,29,31,35,35,38,40,41,41,41,42,43,45,47,48,50,51,51,52,53,53,56,60,73],"cu":[47,48,48,52,52,52,53,55,56,56,60,61,61,61,63,63,67,68,70,71,72,73,74,74,76,76,77,77,78,78,80,85,88,101,115]}[M]
        for a_,b_ in (('t + 0.065, "dinh_no"','t + R_NO(), "dinh_no"'),('t + 0.08, "dinh"','t + R_PIN(), "dinh"'),('t + 0.085, "bong"','t + R_BOM(), "bong"')): assert src.count(a_)==1,a_; src=src.replace(a_,b_)
    dien_tap=types.ModuleType("dien_tap"); dien_tap.__file__=os.path.join(B,"nao_pro","dien_tap.py"); exec(compile(src,dien_tap.__file__,"exec"),dien_tap.__dict__)
    if M: dien_tap.R_NO=lambda: max(RD.uniform(*RD.choice(NO_))/1e3,.012); dien_tap.R_PIN=lambda: RD.choice(PIN_)/1e3; dien_tap.R_BOM=lambda: RD.uniform(.023,.062) if M=="moi" else RD.uniform(.046,.088)
    CHO=[0.0,0.0,0]; NL=np_.NaoPro._nhip_luot
    def nl(self,ban,tam,s,*a):
        cu=self.now if hasattr(self,"now") else s["t"]; t_=s["t"]; CHO[0]+=max(0.0,min(t_-CHO[3] if len(CHO)>3 else 0.0,0.06)); td=self.mon.t_danh; r=NL(self,ban,tam,s,*a)
        if r is None and self.mon.dl.kq and self.mon.dl.kq[-1][1]!="an" and self.mon.t_danh!=td: CHO[1]+=max(0.0,self.mon.t_danh+self.tsp["mon"]["cach_don"]-t_)
        return r
    import mon_danh as md_
    if os.environ.get("GOC"): md_._dn.GOC.update(json.loads(os.environ["GOC"]))
    np_.NaoPro._nhip_luot=nl; Q=np_.NaoPro.quyet
    def quyet(self,ban,tam,s,*a,**k):
        r=Q(self,ban,tam,s,*a,**k)
        if len(CHO)<4: CHO.append(s["t"])
        CHO[3]=s["t"]; return r
    np_.NaoPro.quyet=quyet; G=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"nhip_%s.json"%(os.environ.get("MANG") or "cu"))))
    class DongHo:
        n=0; buoc=25e-6
        def perf_counter(self): self.n+=1; return 1e6+self.n*self.buoc
        def __getattr__(self,k): return getattr(_t,k)
    DH=DongHo(); np_.time=DH; vong_noi.time=DH; goc=vong_pro.doc_tsp
    def doc():
        t=goc()
        for z in ct.split(","):
            if "=" in z: k,v=z.split("="); t["mon"][k]=v=="1"
        return t
    vong_pro.doc_tsp=doc
    for h in range(int(a),int(b)):
        CHO[:]=[0.0,0.0,0]; dien_tap.LAC_=itertools.cycle(G[(h*977)%len(G):]+G[:(h*977)%len(G)]); DH.n=0; DH.buoc=(15e-6,40e-6,90e-6,200e-6)[h%4]; io_=io.StringIO()
        try:
            with contextlib.redirect_stdout(io_): d=dien_tap.chay(giay,h,True)
        except Exception as e: print(json.dumps(dict(hat=h,vang=repr(e))),flush=True); continue
        s=io_.getvalue(); d=dict(d); d.pop("p99_ms",None)
        d.update(hat=h,giay_luot=round(CHO[0],2),giay_khoa=round(CHO[1],2),bam=hashlib.md5(("\n".join(l for l in s.split("\n") if "p99" not in l)).encode()).hexdigest()[:12]); open(f"{sys.argv[6]}_{h}.txt","w").write(s) if len(sys.argv)>6 else None
        print(json.dumps(d,ensure_ascii=False,default=str),flush=True)
if __name__=="__main__": main()
