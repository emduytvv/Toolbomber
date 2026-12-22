"""ca4.py DOI TRAN:GIO : in moi lan hoi _ra_bi_khoa + su kien may tha"""
import sys,os
os.environ.setdefault('PYTHONHASHSEED','0'); os.environ['DOI']=sys.argv[1]
R=os.environ['GOC_BA']; sys.path[:0]=[R+'/nao_pro/do']; os.chdir(R+'/nao_pro/do'); sys.dont_write_bytecode=True
import canh,glob
fo=lambda i:'H%dC%d'%(i//15+1,i%15+1)
V=sys.modules['vong_noi'].VongNoi; f0=V._ra_bi_khoa
def f(self,x,y,con):
    r=f0(self,x,y,con); kq=self.cua.kq_thu; j=max(kq.sach,key=kq.du)
    print('  KHOA?',r,'gio %.3f'%self.ban.mau.gio,'du %.3f'%kq.du(j),'loi',[(fo(p[0]),round(p[1]-self.now,2)) for p in kq.duong(j)][:5],'may',[(fo(int(e['y']//40)*15+int(e['x']//40)),round(abs(e['x']-x)+abs(e['y']-y)),round(e['v'])) for e in self.td.dich],'con %.2f'%con,'khac',[(fo(q),round(kq.du(q),2)) for q in list(kq.sach)[:6]])
    return r
V._ra_bi_khoa=f
C=None;cu=None
for z in sys.argv[2:]:
    t,g=z.split(':')[:2]
    if t!=cu: C=canh.Canh(sorted(glob.glob(R+'/do_dac/ban_ghi/2026*_%s_pro.jsonl.gz'%t))[0]); cu=t
    r=C.chay(float(g),5,phim_tre=1); print('==',t,g,'dinh',r.dinh,'bi',r.het_duong); print('   ',[(round(z[0],2),*z[1:]) for z in r.su])
