"""ca8.py CO TRAN:GIO:TU:DEN : moi nhip: phan xet _bang + 6 ung vien dau"""
import sys,os
from to_doi import doi
R=os.environ['GOC_BA']; os.environ['DOI']=doi(sys.argv[1]); sys.path[:0]=[R+'/nao_pro/do']; os.chdir(R+'/nao_pro/do'); sys.dont_write_bytecode=True
import canh,glob
fo=lambda i:'H%dC%d'%(i//15+1,i%15+1); N=canh.np_.NaoPro; c0=N._chon
t,g,tu,den=sys.argv[2].split(':'); tu,den=float(tu),float(den); cu=[None]
def ch(self,kq,*a):
    r=c0(self,kq,*a); g=self.ban.mau.gio
    if tu<=g<=den and r and (r[1],r[2])!=cu[0]:
        cu[0]=(r[1],r[2]); ks=self.san.khoang[kq.i0]; m=self.ban.minh
        def du(i):
            if i in kq.sach: return round(kq.du(i),3)
            z=min(((v[0],v[3]) for k,v in kq.moi_nut() if k>>4==i),default=None); return z and ('n',round(z[1],3))
        print('%.3f'%g,fo(kq.i0),'chon',r[1],fo(r[2]),r[3],'yen',ks and round(ks[0][0]-self.now,2),'may',sorted(round(abs(e['x']-m.x)+abs(e['y']-m.y)) for e in self.td.dich),'xet',self._bang_xet(kq) if hasattr(self,'_bang_xet') else '-','| ung',[(z[1],fo(z[2]),round(z[0],1),du(z[2])) for z in self.ung])
    return r
N._chon=ch
C=canh.Canh(sorted(glob.glob(R+'/do_dac/ban_ghi/2026*_%s_pro.jsonl.gz'%t))[0]); r=C.chay(float(g),5); print('KQ',r.dinh,r.het_duong)
