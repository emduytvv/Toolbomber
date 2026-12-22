"""ca1.py DOI: tung canh vong dut: su kien vong + dinh/bi, nhieu canh 1 tien trinh"""
import sys,os
os.environ.setdefault('PYTHONHASHSEED','0'); os.environ['DOI']=sys.argv[1]
R=os.environ['GOC_BA']; sys.path[:0]=[R+'/nao_pro/do']; os.chdir(R+'/nao_pro/do'); sys.dont_write_bytecode=True
import canh,glob,time
Z=[z.split(':') for z in sys.argv[2:]]; C=None; cu=None
for t,g in Z:
    if t!=cu: C=canh.Canh(sorted(glob.glob(R+'/do_dac/ban_ghi/2026*_%s_pro.jsonl.gz'%t))[0]); cu=t
    g=float(g); a=time.time(); r=C.chay(g,5,phim_tre=1); 
    if not r: print(t,g,'bo'); continue
    print('==',t,g,'dinh',r.dinh,'bi',r.het_duong,'%.1f s'%(time.time()-a))
    for tt,n,k in r.sk:
        if n in('pro_vong','pro_vong_tha','pro_tru','pro_het_duong') and not(n=='pro_vong' and k['tha']==0): print('   ',round(tt-r.sk[0][0]+0,2),n,{a:b for a,b in k.items() if a in('gio','vi','bac','tha','du','k','K','w','o','ly','toi','cu','px','loi')})
