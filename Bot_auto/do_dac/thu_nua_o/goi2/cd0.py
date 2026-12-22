"""cd0.py F.json-ra TRAN... : CHAN DOAN 0a tren code goc: hen bo vi khong_muc_tieu. Moi lan bo: tuoi hen, con bao lau toi gio bam, diem luc nhan, diem bay gio cua CHINH vong do, dich doi cho; roi toi dung gio bam cham lai (ban ghi may di that)"""
import sys,os,json
os.environ.setdefault('PYTHONHASHSEED','0'); R=os.environ['GOC_BA']; RA=os.path.abspath(sys.argv[1]); sys.path[:0]=[R+'/nao_pro/do']; os.chdir(R+'/nao_pro/do'); sys.dont_write_bytecode=True
import canh,glob
N=canh.np_.NaoPro; b0=N._bo_vong; CHO=[]; OUT=[]
def diem(self,v):
    from vong_noi import VongNoi
    d=self._doan_dich(max(len(v.day),1)); c=self.tsp['vong']; dt=d.dt(v); p=d.loi_ich(v,dt)
    if len(v.day)>1: v1=self._qua_dau(v); p=c['du_day']*p+(1-c['du_day'])*max(d.loi_ich(v1,d.dt(v1)),0.0)
    return p
def bo(self,vi):
    kh=self.kh
    if kh and kh['k']==0:
        r={'vi':vi,'bac':self.vi_don if self.now-self.t_vi<.3 else '','du':len(kh['day']),'tuoi':self.now-kh['tao'],'con':kh['tha']-self.now,'p0':kh['p'],'gio':self.ban.mau.gio}
        if vi=='khong_muc_tieu':
            try: r['p1']=diem(self,kh['v'])
            except Exception as e: r['p1']=None
            r['v']=kh['v']; r['tha']=kh['tha']; r['no']=kh['no']; CHO.append(r)
        OUT.append(r)
    return b0(self,vi)
N._bo_vong=bo; q0=canh.vong_pro.VongPro.xu_ly
def xl(self,s,*k,**kk):
    r=q0(self,s,*k,**kk); n=self.nao
    if self.xem is False:
        for z in CHO[:]:
            if n.now>=z['tha']:
                CHO.remove(z); goc=any(abs(b[3]-z['no'])<.09 for b in n.td.bong)
                z['p2']=diem(n,z['v']) if goc else -1
    return r
canh.vong_pro.VongPro.xu_ly=xl
for t in sys.argv[2:]:
    C=canh.Canh(sorted(glob.glob(R+'/do_dac/ban_ghi/2026*_%s_pro.jsonl.gz'%t))[0])
    for k in range(27):
        g=40.0+5*k; CHO.clear(); n0=len(OUT); C.chay(g,5,phim_tre=1)
        for z in OUT[n0:]: z['tran']=t; z['g']=g
json.dump([{a:(round(b,3) if isinstance(b,float) else b) for a,b in z.items() if a!='v'} for z in OUT],open(RA,'w'))
