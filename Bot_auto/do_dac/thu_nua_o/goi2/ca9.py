"""ca9.py CO TRAN:GIO:TU:DEN : bom dang nam + tam nao biet + tia + luoi quanh minh; va gi no"""
import sys,os
from to_doi import doi
R=os.environ['GOC_BA']; os.environ['DOI']=doi(sys.argv[1]); sys.path[:0]=[R+'/nao_pro/do']; os.chdir(R+'/nao_pro/do'); sys.dont_write_bytecode=True
import canh,glob
fo=lambda i:'H%dC%d'%(i//15+1,i%15+1); q0=canh.vong_pro.VongPro.xu_ly; t,g,tu,den=sys.argv[2].split(':'); tu,den=float(tu),float(den); B=int(sys.argv[3]) if len(sys.argv)>3 else 5; K=[0]
def xl(self,s,*k,**kk):
    r=q0(self,s,*k,**kk); n=self.nao; K[0]+=1
    if self.xem is False and tu<=s['gio']<=den and K[0]%B==0:
        m=next(z for z in s['nguoi'] if z['minh']); now=s['t']; o=int(m['y']//40)*15+int(m['x']//40); L=s['luoi']
        print('%.3f minh %s'%(s['gio'],fo(o)),'BOM',[(b.id,fo(b.r*15+b.c),'tuoi %.2f'%(now-b.t_dau),'tam_ne',n.tam.tam_ne(b.id)[0]) for b in n.ban.bong.values() if not b.mat],'TIA',[fo(z[1]*15+z[0]) for z in s['tia']][:30],'KH',{fo(i):[(round(a-now,2),round(b-now,2)) for a,b in n.san.khoang[i]] for i in (o,o-15,o+15,o-1,o+1) if 0<=i<195 and n.san.khoang[i]})
        print('    hang',o//15+1,L[o//15*15:o//15*15+15],'cot',o%15+1,L[o%15::15],'may',[(fo(int(z['y2']//40)*15+int(z['x2']//40)),z['nhot'],z['song']) for z in s['nguoi'] if not z['minh']])
    return r
canh.vong_pro.VongPro.xu_ly=xl
C=canh.Canh(sorted(glob.glob(R+'/do_dac/ban_ghi/2026*_%s_pro.jsonl.gz'%t))[0]); r=C.chay(float(g),5); print('KQ',r.dinh); print('NO',[z for z in r.no if tu-.4<=z[0]<=den+.3])
