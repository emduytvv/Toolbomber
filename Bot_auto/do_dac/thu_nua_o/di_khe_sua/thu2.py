import sys,os,inspect,types
sys.path[:0]=[os.getcwd()+'/nao_pro',os.getcwd()+'/nao']
def main():
    import faulthandler;faulthandler.dump_traceback_later(150,exit=True)
    if 'cu' in sys.argv:
        import subprocess
        for ten in ('duong_nc','vong_noi','di_khe','nao_pro'):
            obj=types.ModuleType(ten);obj.__file__=os.getcwd()+'/nao_pro/'+ten+'.py'
            sys.modules[ten]=obj
            exec(compile(subprocess.check_output(['git','show','ccc1803:Bot_auto/nao_pro/'+ten+'.py']),obj.__file__,'exec'),obj.__dict__)
    sys.path.insert(0,'/private/tmp/claude-501/s/072625228524/scratchpad/opus_khe');import nap;nap.nap()
    import kiem_pro as kp
    doc=kp.doc_tsp
    def bat():
        r=doc();r['nua_o']['di_khe']='tat' not in sys.argv
        return r
    kp.doc_tsp=bat
    if 'vet' in sys.argv:
        N=kp.NaoPro;cu=N._nhan_vong;lc=N._lech_chon; qs=N.quyet
        def ghi(n,*a,**kw):
            if n.now<104.6:print(round(n.now-103.2,4),round(n.ban.minh.x,1),round(n.ban.minh.y,1),*a,**kw,file=sys.__stdout__)
        def nhan(n,tot,lich=None):
            v=tot and tot[1];r=n.kh
            ghi(n,'nhan',r and (r['day'],round(r['tha']-n.now,3)),'->',v and (v.day,v.ra,[round(t-n.now,3) for t in v.gio],round(v.no-n.now,3)),n._toc_cu,n.san.v)
            return cu(n,tot,lich)
        def lech(n,i,g=None):
            r=lc(n,i,g)
            if n.kh and n.kh['k']==len(n.kh['day'])-1: ghi(n,'lech',i,r,n.kh.get('bac_lech'),round(n.kh['tha']-n.now,3))
            return r
        def q(n,*a):
            r=qs(n,*a)
            if r.space:ghi(n,'SPACE',r.viec)
            return r
        N._nhan_vong=nhan;N._lech_chon=lech;N.quyet=q
    for a in sys.argv[1:]:
        if a not in ['vet','cu','tat']:getattr(kp,'kiem_'+a)()
if __name__ == "__main__":
    main()
