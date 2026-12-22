"""phat lai 1 tran, hoi TUNG LUC dang danh Dinh (cach cu cho danh): luot duoc khong, vi sao. python do_luot.py FILE RA.json [CONG_TAC=0/1] [PIN_LUON_CON=0/1]"""
import sys,json,os,copy
from pathlib import Path
W=Path("/Users/duy/Toolbomber/.claude/worktrees/agent-a099c8f3639f616ab/Bot_auto")
sys.path[:0]=[str(W/"nao_pro"),str(W/"nao")]
def main():
    import vong_pro, mon_danh as md
    from duong import BEN
    f,ra=sys.argv[1:3]; ct=len(sys.argv)<4 or sys.argv[3]=="1"; luon=len(sys.argv)>4 and sys.argv[4]=="1"
    tsp=vong_pro.doc_tsp(); tsp["mon"]["dinh_khong_khien"]=ct
    M=md.MonDanh; goc=M._mo; con=M.con; nhat=[]; sk=[]; thay=[False]
    if luon:      # Dinh khong bao gio het: sua ngay TUI (xet_luot doc tui, khong hoi con())
        import nao_pro as np_
        dd=np_.NaoPro.dat_do
        def dat_do2(self,o_do,tui):
            if tui.get("pin",0)>0: thay[0]=True
            elif thay[0]: tui={**tui,"pin":1}
            return dd(self,o_do,tui)
        np_.NaoPro.dat_do=dat_do2
    def huong(self,tt,i0,h):
        x=self.dl.xet_luot(tt,i0,(1-h,))
        if x.duoc:
            r=self._duyet_luot(tt,i0,x.h); return "DUOC" if r[0] else "cua:"+r[1]
        if x.ly_do!="khong_co_loi": return x.ly_do
        if i0//15>=12: return "hang_cuoi"
        n=dict(BEN[i0]).get(h)
        if n is None: return "mep_san"
        san=lambda j: "tuong_thung" if tt.luoi[j]!="0" else "bom" if j in tt.bong or j in tt.cho_space else "bay_san" if j in tt.bay else "tia" if tt.tia.get(j,0)>tt.now else None
        for ten,j in (("ben",n),("duoi_ben",n+15),("duoi_minh",i0+15)):
            z=san(j)
            if z: return ten+":"+z
        if any(d.o==n or d.o!=i0 and d.h is not None and tt.luoi[d.o]=="0" and dict(BEN[d.o]).get(d.h)==n for d in tt.dich): return "dich_o_ben"
        return "cheo_trong_tia"
    def mo(self,loai,x,y,h,i0,suat,k,giua):
        n=self.nao; r0=None
        if loai==2 and self.con("pin")>0 and suat>0 and k<=0 and i0 not in n.san.bong and not n.cua.dinh:
            kc=dict(self.ld.kq_cuoi) if self.ld.bat else None
            dg=n.td.danh_gia([i0],n.now+.25,.1,n.suc); kq=self._xet_dinh(i0,.25)
            if self._hoi(self.khi.dinh,kq,dg,True):
                tt=self._tt_luot(suat); sat=bool(n._sat_noi())
                giay=n.ban.mau.gio; r0=dict(gio=round(giay,3),o=i0,P=round(kq.tong,2) if kq else None,p=round(dg[0],2),sat=sat,h=[huong(self,tt,i0,0),huong(self,tt,i0,1)],lech=[round(tt.x-(i0%15*40+20),1),round(tt.y-(i0//15*40+20),1)])
            if kc is not None: self.ld.kq_cuoi.clear(); self.ld.kq_cuoi.update(kc)
        a=goc(self,loai,x,y,h,i0,suat,k,giua)
        if r0: r0["ra"]=a[1] if a else None; nhat.append(r0)
        return a
    M._mo=mo
    from doc import NguonPhatLai
    from giu_phim import DieuKhien
    ng=NguonPhatLai(f,0); v=vong_pro.VongPro(DieuKhien(),None,"xem",lambda ten,**k: sk.append((ten,k)),xem=True,tsp=tsp)
    import gzip
    vt=next(json.loads(l) for l in gzip.open(f,"rt") if '"vao_tran"' in l)
    while True:
        m=ng.lay()
        if m is None:
            if ng.het: break
            continue
        v.xu_ly(ng.s,vt['kieu_bong'],vt['o_do'],m)
    giu=[(t,k) for t,k in sk if "luot" in t and "duong" not in t or "dinh" in t or t in ("pro_bam","pro_mon","pro_khien_lao","pro_khien_cuu","pro_het_duong","pro_xet_loi","pro_kip_bam")]
    json.dump(dict(f=f,nhat=nhat,sk=giu),open(ra,"w"),default=str); print(os.path.basename(f),"nhip dang danh",len(nhat),"mo luot",sum(t=="pro_luot_mo" for t,_ in sk),"mo khien",sum(z["ra"]=="mo_don_dinh" for z in nhat))
if __name__=="__main__": main()
