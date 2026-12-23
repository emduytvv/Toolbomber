import sys,os,subprocess,json,types,collections,pathlib,importlib.util
from unittest.mock import patch
root=pathlib.Path.cwd()
sys.path[:0]=[str(root/z) for z in ('nao_pro/do','nao_pro','nao','cham')]
CM='4ce5876'
def goc(ten):
    if CM[0]=='/': return open(CM+'/'+ten).read() if ten.endswith('.py') else ''
    return subprocess.check_output(['git','show',CM+':Bot_auto/nao_pro/'+ten])
def cham(b,V):
    def mau(*a):
        for k,s in enumerate(V):
            ds={f'{c},{r},{l},{h}':('00'*50) for c,r,_,l,h in s['tia']}
            yield dict(s,gio=s['gio'] if k else 0,man=4,xong=0),{'tho_tia':ds}
    rong={'_vet':{'bong':{},'vong':[]},'dinh':[0,0],'het_duong':[0,0],'qua_cuoi_s':[0,[]]}
    with patch.object(b.bd,'mau',mau),patch.object(b.bd,'file_',lambda a:a),patch.object(b.bd,'mot_tran',lambda *a:rong):
        T=b.mot('gia',{})['T']
    return T['muc_tren'],T['muc_co']
def main():
    co=sys.argv[1]
    global CM
    if '@' in co:
        co,CM=co.split('@')
        for ten in ('duong_nc','vong_noi','di_khe','nao_pro'):
            obj=types.ModuleType(ten);obj.__file__=str(root/'nao_pro'/(ten+'.py'))
            sys.modules[ten]=obj
            exec(compile(goc(ten+'.py'),obj.__file__,'exec'),obj.__dict__)
    if co=='goc':
        for ten in ('duong_nc','vong_noi','nao_pro'):
            obj=types.ModuleType(ten);obj.__file__=str(root/'nao_pro'/(ten+'.py'))
            sys.modules[ten]=obj
            exec(compile(goc(ten+'.py'),obj.__file__,'exec'),obj.__dict__)
        tsp=json.loads(goc('thong_so_pro.json'))
    import canh,do_buoc2 as b
    from copy import deepcopy
    if co!='goc':
        tsp=canh.vong_pro.doc_tsp()
        tsp['nua_o']['di_khe']=co=='bat'
    canh.vong_pro.doc_tsp=lambda:deepcopy(tsp)
    V=[]; cu=canh.vong_pro.VongPro.xu_ly
    def xl(v,s,*a,**kw):
        if v.xem is False:V.append({k:s[k] for k in ('t','gio','nguoi','luoi','bong','tia')})
        r=cu(v,s,*a,**kw)
        if v.xem is False: LY[v.nao._khe_ly]+=1
        return r
    canh.vong_pro.VongPro.xu_ly=xl
    LY=collections.Counter()
    for ten in sys.argv[2:] or ['013159','014018','040409','041037']:
        C=canh.Canh(str(next((root/'do_dac/ban_ghi').glob('2026*_'+ten+'_pro.jsonl.gz'))))
        for g in ((52,60,77,85,102,110,127,135,152,158) if os.environ.get('MO') else (45,70,95,120,145,165)):
            V.clear()
            r=C.chay(g,5,phim_tre=1,hat=0,vet=True)
            if not r: continue
            a,b0=cham(b,V)
            v2=sum(n=='pro_vong' and z['vi']=='xong' and z['du']==2 and z['tha']==2 for _,n,z in r.sk)
            print(json.dumps([ten,g,a,b0,int(r.dinh is not None),len(r.het_duong),v2,len(r.bong),r.trung,len(V),r.dinh,r.het_duong,dict(LY)]),flush=True);LY.clear()
if __name__ == "__main__":
    main()
