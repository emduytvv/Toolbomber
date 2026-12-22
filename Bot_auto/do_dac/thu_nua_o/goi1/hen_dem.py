import os,sys
os.environ.setdefault('PYTHONHASHSEED','0'); os.environ['DOI']='{"nua_o.dno.gio_than": true, "nua_o.dno.hen_khi_noi": true}'
R=os.environ['GOC_BA']; sys.path[:0]=[R+'/nao_pro/do']; os.chdir(R+'/nao_pro/do'); sys.dont_write_bytecode=True
import canh,glob
from collections import Counter
from duong import tam_px
N=canh.np_.NaoPro; h0=N._hen_lai; C=Counter(); S={}
def hl(self,duong,i0,x,y,v,giu):
    r=h0(self,duong,i0,x,y,v,giu); kh=self.kh; o=kh['o']; con=kh['tha']-self.now
    if self.xem: return r
    n='viec noi' if self.dang[0]=='noi' else 'dich=o' if self.dang[1]==o else 'k>0' if kh.get('k') else 'tai o' if i0==o else None
    t=self._gio_hop(duong,i0,x,y,v,giu)
    du=None if t is None else self.now+con-t-self.dno['noi_du']
    if n is None: n=('han' if r else 'tha') + (' ?' if t is None else '')
    b='du ?' if du is None else 'du<-.3' if du<-.3 else 'du<0' if du<=0 else 'du<.15' if du<.15 else 'du>.15'
    C[(n,self.dang[0],b)]+=1; return r
N._hen_lai=hl
for ten in ('153220','085603'):
    c=canh.Canh(sorted(glob.glob(R+'/do_dac/ban_ghi/2026*_%s_pro.jsonl.gz'%ten))[0])
    for g in range(40,170,10): c.chay(g,5)
T=sum(C.values()); print(T)
for k,v in C.most_common(26): print('%5.1f%%'%(100*v/T),k)
