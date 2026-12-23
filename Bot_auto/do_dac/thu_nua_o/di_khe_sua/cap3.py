import sys,os
sys.path.insert(0,'/private/tmp/claude-501/s/072625228524/scratchpad/opus_khe')
import canh4
def main():
    sys.path[:0]=[os.getcwd()+'/nao_pro/do',os.getcwd()+'/nao_pro',os.getcwd()+'/nao']
    import types,subprocess
    import nao_pro
    N=nao_pro.NaoPro; dv=N._dat_vong; bo=N._bo_vong
    def dat(n,*a,**k):
        kh=n.kh; z=None
        if kh and not kh['k'] and len(kh['day'])==2 and kh['o']==a[3]:
            thu=dict(kh); thu.update(day=kh['day'][:1],ra=(kh['day'][1],*kh['ra']),k=0,gio=kh['gio'][1:],tha=kh['gio'][1]-n.tsp['vong']['som_1'])
            try: z=(n._kip_goc_hai(kh['v']),n._toc_lech() and n._lech_chon(a[3],thu=thu) is not None,round(kh['gio'][1]-kh['gio'][0],3),round(kh['no']-n.now,3),'doc' if abs(kh['day'][1]-kh['day'][0])==15 else 'ngang',kh['day'][1]-kh['day'][0],round(a[0]%40-20,1),round(a[1]%40-20,1),min((max(abs(e['x']-a[0]),abs(e['y']-a[1])) for e in n.td.dich),default=999)//1)
            except Exception as e: z=repr(e)
        r=dv(n,*a,**k)
        if z and r and r[1]: n.__dict__['_capx']=z
        return r
    def bv(n,vi):
        z=n.__dict__.pop('_capx',None) if n.kh and n.kh.get('k') else None
        if z: print('CAP',vi,n.vi_don,n.kh['k'],*z,flush=True)
        return bo(n,vi)
    N._dat_vong=dat;N._bo_vong=bv
    canh4.main()
if __name__=="__main__": main()
