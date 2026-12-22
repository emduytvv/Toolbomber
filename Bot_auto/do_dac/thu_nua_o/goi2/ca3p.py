"""ca3.py DOI TRAN:GIO:TU:DEN : tung nhip: cua duyet_don cua vong (ok, vi, du, diem tru), dang, huong"""
import sys,os
os.environ.setdefault('PYTHONHASHSEED','0'); os.environ['DOI']=sys.argv[1]
R=os.environ['GOC_BA']; sys.path[:0]=[R+'/nao_pro/do']; os.chdir(R+'/nao_pro/do'); sys.dont_write_bytecode=True
import canh,glob
fo=lambda i:'H%dC%d'%(i//15+1,i%15+1)
CP=sys.modules['cua_pro'].CuaPro; d0=CP.duyet_don; L=[]
def dd(self,*a,**k):
    r=d0(self,*a,**k); t=getattr(self.san_thu,'tru',None); L.append('CUA %s %s %.3f%s'%(r[0],r[1],r[2],' TRU %s %s%+d du %.3f'%(fo(t['o']),t['loai'],t['s'],t['du']) if t else '')); return r
CP.duyet_don=dd
q0=canh.vong_pro.VongPro.xu_ly
def xl(self,s,*k,**kk):
    L.clear(); r=q0(self,s,*k,**kk); q=self.q; n=self.nao
    if self.xem is False and q and tu<=s['gio']<=den:
        m=next(z for z in s['nguoi'] if z['minh']); o=int(m['y']//40)*15+int(m['x']//40); san=n.san; now=s['t']; kh=n.kh
        kho=lambda i:' '.join('%.2f-%.2f'%(a-now,b-now) for a,b in san.khoang[i][:2])
        print('%.3f %s (%+.1f,%+.1f) %s->%s %s->%s duong %s du %.2f bac %s | kh %s | %s | o %s %s'%(s['gio'],fo(o),m['x']-o%15*40-20,m['y']-o//15*40-20,n.cua.giu,q.huong,q.viec,fo(q.dich) if q.dich>=0 else '-',' '.join(fo(i) for i in q.duong[:5]),min(q.du,9),q.bac,kh and (kh['k'],[fo(i) for i in kh['day']],fo(kh['ra'][0]),'tha %.3f no %.3f'%(kh['tha']-now,kh['no']-now)),'; '.join(L),kho(o),'SPACE' if q.space else ''))
    return r
canh.vong_pro.VongPro.xu_ly=xl
for z in sys.argv[2:]:
    t,g,tu,den,pt=(z+":1").split(":")[:5]; "" if 1 else z.split(':'); tu,den=float(tu),float(den)
    C=canh.Canh(sorted(glob.glob(R+'/do_dac/ban_ghi/2026*_%s_pro.jsonl.gz'%t))[0]); r=C.chay(float(g),5,phim_tre=int(pt)); print('KQ',r.dinh,r.het_duong,[z for z in r.su if tu-3<=z[0]<=den+.2])
