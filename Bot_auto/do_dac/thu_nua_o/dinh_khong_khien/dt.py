"""dt.py THU_MUC_BOT_AUTO CONG_TAC(0/1/-) HAT_TU HAT_DEN [giay] : dien tap tat dinh, in 1 dong JSON moi hat"""
import sys,os,io,json,contextlib,hashlib
B,ct,a,b=sys.argv[1:5]; giay=float(sys.argv[5]) if len(sys.argv)>5 else 60.0
sys.path[:0]=[os.path.join(B,"nao_pro")]
def main():
    import time as _t, dien_tap, nao_pro as np_, vong_noi, vong_pro
    class DongHo:
        n=0; buoc=25e-6
        def perf_counter(self): self.n+=1; return 1e6+self.n*self.buoc
        def __getattr__(self,k): return getattr(_t,k)
    DH=DongHo(); np_.time=DH; vong_noi.time=DH; goc=vong_pro.doc_tsp
    def doc():
        t=goc()
        if ct!="-": t["mon"]["dinh_khong_khien"]=ct=="1"
        return t
    vong_pro.doc_tsp=doc
    for h in range(int(a),int(b)):
        DH.n=0; DH.buoc=(15e-6,40e-6,90e-6,200e-6)[h%4]; io_=io.StringIO()
        try:
            with contextlib.redirect_stdout(io_): d=dien_tap.chay(giay,h,True)
        except Exception as e: print(json.dumps(dict(hat=h,vang=repr(e))),flush=True); continue
        s=io_.getvalue(); d=dict(d); d.pop("p99_ms",None)
        d.update(hat=h,bam_khien_dinh=0,bam=hashlib.md5(("\n".join(l for l in s.split("\n") if "p99" not in l)).encode()).hexdigest()[:12]); open(f"{sys.argv[6]}_{h}.txt","w").write(s) if len(sys.argv)>6 else None
        print(json.dumps(d,ensure_ascii=False,default=str),flush=True)
if __name__=="__main__": main()
