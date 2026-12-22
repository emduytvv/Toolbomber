"""ca2.py DOI TRAN:GIO ... : khi vong bo sau qua 1 vi cua: in vi sao (du khong may / co may, dung mac dinh / the), va qua 2 lich"""
import sys,os
os.environ.setdefault('PYTHONHASHSEED','0'); os.environ['DOI']=sys.argv[1]
R=os.environ['GOC_BA']; sys.path[:0]=[R+'/nao_pro/do']; os.chdir(R+'/nao_pro/do'); sys.dont_write_bytecode=True
import canh,glob
N=canh.np_.NaoPro; b0=N._bo_vong
fo=lambda i:'H%dC%d'%(i//15+1,i%15+1)
def bo(self,vi):
    kh=self.kh
    if kh and kh['k']>=1 and vi in('dung_keo','rut'):
        m=self.ban.minh; cua=self.cua; from duong import tam_px
        s=cua.san_thu,cua.kq_thu
        n=kh['k']; ke=kh['ra'][0]; may=self._may_tai_cho(*tam_px(kh['o']),150); td=self.tsp['vong'].get('tron_diem')
        def h(may,dung,t): return round(self._cua_diem(cua.duyet_tai,kh['o'],t,ke,may,dung=dung),3)
        t=max(kh['tha'],self.now); T=self._dung_noi(kh['o'],ke,kh['ra'][-1],True); cx,cy=tam_px(kh['o'])
        print('   BO',vi,self.vi_don,'gio %.2f'%self.ban.mau.gio,'goc con %.3f'%(kh['no']-self.now),'day',[fo(i) for i in kh['day']],'ra',[fo(i) for i in kh['ra']],'than lech o2 (%+.0f,%+.0f)'%(m.x-cx,m.y-cy),'lich q2 con %.3f'%(kh['no']-t),
          '| khong may: mac dinh',h((),None,t),'the',T and (T[0]-cx,T[1]-cy),h((),T,t),'cho that',h((),(m.x,m.y),self.now),'| co may',h(may,None,t),h(may,T,t),'may',[[(fo(o),tm) for o,tm in z] for z in may], 'bom',[fo(i) for i in self.san.bong],'loi_min',self.tsp['vong']['loi_min'])
        cua.san_thu,cua.kq_thu=s
    return b0(self,vi)
N._bo_vong=bo
C=None;cu=None
for z in sys.argv[2:]:
    t,g=z.split(':')[:2]
    if t!=cu: C=canh.Canh(sorted(glob.glob(R+'/do_dac/ban_ghi/2026*_%s_pro.jsonl.gz'%t))[0]); cu=t
    r=C.chay(float(g),5,phim_tre=1); print('==',t,g,'dinh',r.dinh,'bi',r.het_duong,[(k['gio'],k['vi'],k['tha'],k['du'],k['bac']) for _,n,k in r.sk if n=='pro_vong' and k['tha']])
