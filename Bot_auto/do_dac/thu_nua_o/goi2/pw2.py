import sys,os
from to_doi import doi
R=os.environ['GOC_BA']; os.environ['DOI']=doi('thkb'); sys.path[:0]=[R+'/nao_pro/do']; os.chdir(R+'/nao_pro/do'); sys.dont_write_bytecode=True
import canh,glob
for pw in (0,2):
    C=canh.Canh(sorted(glob.glob(R+'/do_dac/ban_ghi/2026*_060749_pro.jsonl.gz'))[0]); C.pw[131]=pw; r=C.chay(62.,5); print('pw san gia cua bom 131 =',pw or '8 (mac dinh)','dinh',r.dinh,'bi',r.het_duong)
