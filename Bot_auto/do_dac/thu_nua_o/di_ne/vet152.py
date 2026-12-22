import sys; from khep_kin3 import *
import khep_kin3 as K
def run(cd,pt,a,b_,ten='060749',g=152.0,dai=5):
    import canh,duong_nc,glob; K.GOC=(duong_nc.lan_doc_diem,duong_nc.lan_ngang_diem,duong_nc.diem_dung); va(cd)
    LY=[None]; N=canh.np_.NaoPro; g0=N._dnc_ghi
    def gg(self,moi,tren,i0,ly,lang=''): LY[0]=(moi,tren) if moi is not None else ly or lang; return g0(self,moi,tren,i0,ly,lang)
    N._dnc_ghi=gg; q0=canh.vong_pro.VongPro.xu_ly; cu=[None]
    def xl(self,s,*k,**kk):
        LY[0]=None; r=q0(self,s,*k,**kk)
        if not self.xem and a<=s['gio']<=b_:
            m=next(z for z in s['nguoi'] if z['minh']); q=self.q; n=self.nao; c,r_=int(m['x']//40),int(m['y']//40)
            kq=n.kq; du=kq.du(q.dich) if kq and q and q.dich in kq.sach else None
            tia=sorted(z[1]*15+z[0] for z in s['tia'] if abs(z[0]-c)<=1 and abs(z[1]-r_)<=1)
            sap={o:round(n.san.khoang[o][0][0]-n.now,2) for d in (0,1,-1,15,-15,14,16,-14,-16) for o in [r_*15+c+d] if 0<=o<195 and n.san.khoang[o]}
            bom=sorted(z[2]*15+z[1] for z in s['bong'] if abs(z[1]-c)<=2 and abs(z[2]-r_)<=2)
            key=(r_*15+c,q and q.viec,q and q.dich,q and q.huong,str(LY[0]),tuple(tia),tuple(bom))
            if key!=cu[0]: print('%.3f o%d (%+.0f,%+.0f) %s->%s h%s bac=%s du=%s | %s | tia %s bom %s sap %s'%(s['gio'],r_*15+c,m['x']-c*40-20,m['y']-r_*40-20,q and q.viec,q and q.dich,q and q.huong,q and q.bac,None if du is None else round(min(du,9),2),LY[0],tia,bom,sap)); cu[0]=key
        return r
    canh.vong_pro.VongPro.xu_ly=xl
    C=canh.Canh(sorted(glob.glob(R+'/do_dac/ban_ghi/2026*_%s_pro.jsonl.gz'%ten))[0]); r=C.chay(g,dai,phim_tre=pt); print(r.dinh,r.het_duong,[z for z in r.su if a-3<z[0]<b_+.1][-10:])
if __name__=='__main__': run(sys.argv[1],int(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4]),*(sys.argv[5:6] or ['060749']),*(map(float,sys.argv[6:8])))
