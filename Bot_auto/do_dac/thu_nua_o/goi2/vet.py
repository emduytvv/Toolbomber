"""vet.py CAY(DOI json) TRAN GIO PT TU DEN : in tung nhip"""
import sys,os
os.environ.setdefault('PYTHONHASHSEED','0'); os.environ['DOI']=sys.argv[1]
R=os.environ['GOC_BA']; sys.path[:0]=[R+'/nao_pro/do']; os.chdir(R+'/nao_pro/do'); sys.dont_write_bytecode=True
import canh,glob
ten,g,pt,tu,den=sys.argv[2],float(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5]),float(sys.argv[6])
C=canh.Canh(sorted(glob.glob(R+'/do_dac/ban_ghi/2026*_%s_pro.jsonl.gz'%ten))[0])
q0=canh.vong_pro.VongPro.xu_ly; g0=canh.np_.NaoPro._dnc_ghi; LY=['']
def gg(self,moi,tren,i0,ly,lang=''):
    LY[0]+=' '+(str(moi)+('*' if tren else '') if moi is not None else (ly or lang)); return g0(self,moi,tren,i0,ly,lang)
canh.np_.NaoPro._dnc_ghi=gg
def xl(self,s,*k,**kk):
    LY[0]=''; r=q0(self,s,*k,**kk); q=self.q; n=self.nao
    if self.xem is False and q and tu<=s['gio']<=den:
        m=next(z for z in s['nguoi'] if z['minh']); o=int(m['y']//40)*15+int(m['x']//40); san=n.san; now=s['t']
        f=lambda i:'H%dC%d'%(i//15+1,i%15+1)
        kh=lambda i:' '.join('%.2f-%.2f'%(a-now,b-now) for a,b in san.khoang[i][:2])
        tia=[(f(i),kh(i)) for i in (o-15,o-1,o,o+1,o+15) if 0<=i<195 and san.khoang[i]]
        print('%.3f %s (%+.1f,%+.1f) giu %s->%s %s dich %s duong %s du %.2f sach %d bac %s |%s| %s %s'%(s['gio'],f(o),m['x']-o%15*40-20,m['y']-o//15*40-20,n.cua.giu,q.huong,q.viec,f(q.dich) if q.dich>=0 else '-',' '.join(f(i) for i in q.duong[:6]),min(q.du,9),q.sach,q.bac,LY[0],tia,'SPACE' if q.space else ''))
    return r
canh.vong_pro.VongPro.xu_ly=xl
r=C.chay(g,5,phim_tre=pt); print('KQ',r.dinh,r.het_duong); print([z for z in r.su if tu-3<=z[0]<=den+.2])
