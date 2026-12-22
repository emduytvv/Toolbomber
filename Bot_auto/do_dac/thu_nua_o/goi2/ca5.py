"""ca5.py DOI TRAN:GIO ... : moi vong dut sau qua 1: day ly do tung nhip tu luc bam qua 1 (gop lien nhau), goc con dau / cuoi"""
import sys,os
os.environ.setdefault('PYTHONHASHSEED','0'); os.environ['DOI']=sys.argv[1]
R=os.environ['GOC_BA']; sys.path[:0]=[R+'/nao_pro/do']; os.chdir(R+'/nao_pro/do'); sys.dont_write_bytecode=True
import canh,glob
N=canh.np_.NaoPro; L=[]; b0=N._bo_vong; dv0=N._dat_vong
def dv(self,*a):
    kh=self.kh; k=kh and kh['k']; r=dv0(self,*a)
    if k: L.append((r[2] or 'BAM' if r else 'chua', round(kh['no']-self.now,2)))
    return r
def bo(self,vi):
    kh=self.kh
    if kh and kh['k']==1 and vi!='xong' and len(kh['day'])==2:
        g=[]; 
        for v,c in L:
            if g and g[-1][0]==v: g[-1][2]=c
            else: g.append([v,c,c])
        print('  %s %.2f %s/%s con %.2f'%(TR[0],self.ban.mau.gio,vi,self.vi_don,kh['no']-self.now),' '.join('%s[%.2f-%.2f]'%tuple(z) for z in g))
    if vi in('xong','khong_muc_tieu') or kh and not kh['k'] or 1: L.clear()
    return b0(self,vi)
N._bo_vong=bo; N._dat_vong=dv; TR=[0]; C=None;cu=None
for z in sys.argv[2:]:
    t,g=z.split(':')[:2]
    if t!=cu: C=canh.Canh(sorted(glob.glob(R+'/do_dac/ban_ghi/2026*_%s_pro.jsonl.gz'%t))[0]); cu=t
    TR[0]=t; L.clear(); C.chay(float(g),5,phim_tre=1)
