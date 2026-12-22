"""td.py CO1/CO2 [TU DEN] : 30 giay dau 060434 (nhu kiem_nhanh), tung bo cong tac; co TU DEN thi in tung nhip"""
import sys,os
import to_doi
R=os.environ['GOC_BA']; sys.path[:0]=[R+'/nao_pro/do']; sys.dont_write_bytecode=True; os.environ['DOI']='{}'; os.chdir(R+'/nao_pro/do')
import canh
from tre import file_,Canh
fo=lambda i:'H%dC%d'%(i//15+1,i%15+1); tu,den=(float(sys.argv[2]),float(sys.argv[3])) if len(sys.argv)>3 else (9e9,0)
q0=canh.vong_pro.VongPro.xu_ly; K=[0]
def xl(self,s,*k,**kk):
    r=q0(self,s,*k,**kk); q=self.q; n=self.nao; K[0]+=1
    if self.xem is False and q and tu<=s['gio']<=den and (K[0]%3==0 or q.space or q.viec=='cuu_nguy'):
        m=next(z for z in s['nguoi'] if z['minh']); o=int(m['y']//40)*15+int(m['x']//40); now=s['t']; kh=n.kh; kho=lambda i:' '.join('%.2f-%.2f'%(a-now,b-now) for a,b in n.san.khoang[i][:2])
        print('%.3f %s (%+.1f,%+.1f) %s->%s %s->%s duong %s du %.2f bac %s | kh %s | o %s | thung %d may %s %s'%(s['gio'],fo(o),m['x']-o%15*40-20,m['y']-o//15*40-20,n.cua.giu,q.huong,q.viec,fo(q.dich) if q.dich>=0 else '-',' '.join(fo(i) for i in q.duong[:5]),min(q.du,9),q.bac,kh and (kh['k'],[fo(i) for i in kh['day']],'no %.2f'%(kh['no']-now)),kho(o),s['luoi'].count('2'),sorted(round(abs(z['x2']-m['x'])+abs(z['y2']-m['y'])) for z in s['nguoi'] if not z['minh'])[:2],'SPACE' if q.space else ''))
    return r
canh.vong_pro.VongPro.xu_ly=xl
for co in sys.argv[1].split('/'):
    os.environ['DOI']=to_doi.doi(co); r=Canh(file_('060434')).chay(.6,30,tre=None,tiep=True,chi_so_ghi=True)
    print(co,'dinh',r.ds_dinh,'bi',r.het_duong,'qua',len(r.bong),'vong',[(k['gio'],k['vi'],k['tha']) for _,n,k in r.sk if n=='pro_vong' and k['tha']],flush=True)
    if tu<9e8: print([(round(z[0],2),*z[1:4]) for z in r.su if tu-2<=z[0]<=den+.2])
