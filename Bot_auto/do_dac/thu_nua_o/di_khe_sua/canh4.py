"""canh4.py <tat|bat|bat@commit|bat@/thu/muc> <C|M> : 1 canh = 1 dong. C = 62 canh cu, M = 37 cap moi. Chay 8,1 s; tu giay 5 khong cho bam Space; trung = may trong tia cua bom minh hien trong 5 s dau.
nua o / bom / dinh / bi / rung / dung / sat ranh: chi 5 s dau"""
import sys,os,subprocess,json,types,collections,pathlib
from unittest.mock import patch
root=pathlib.Path.cwd()
sys.path[:0]=[str(root/z) for z in ('nao_pro/do','nao_pro','nao','cham')]
def goc(CM,ten):
    if CM[0]=='/': return open(CM+'/'+ten).read()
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
def dem(F):
    X=collections.Counter();last=None;turns=[];keys=[];j=0
    for i,(t,x,y,h,ly,bac,sp,viec) in enumerate(F):
        g=abs(x%40-20)>=15 and abs(y%40-20)>=15
        X['sat_ranh']+=bac=='sat_ranh';X['phanh']+=ly=='sat_ranh'
        while F[j][0]<=t-.04 and j<i and F[j+1][0]<=t-.04:j+=1
        vx=abs(x-F[j][1]);vy=abs(y-F[j][2])
        if ly=='tren':X['lab']+=1;X['lab_sai']+=not(abs(x%40-20)>=15 and not(vx>vy and vx>=1) or 6.2<=(y+4)%40-24<16 and not(vy>=vx and vy>=1))
        if not i: continue
        p=F[i-1];dx=x-p[1];dy=y-p[2];mv=0 if dx>.1 else 1 if dx<-.1 else 2 if dy>.1 else 3 if dy<-.1 else None
        if h!=p[3]:
            keys.append((t,h));X['phim']+=1
            if len(keys)>=3 and keys[-3][1]==h and t-keys[-3][0]<=.05: X['rung_phim']+=1;X['rung_phim_goc']+=g
        if mv is None: X['dung']+=1
        else:
            if last is not None and mv!=last:
                turns.append((t,mv));X['doi']+=1
                if len(turns)>=3 and turns[-3][1]==mv and t-turns[-3][0]<=.05: X['rung']+=1;X['rung_goc']+=g
            last=mv
    return X
def main():
    co,_,CM=sys.argv[1].partition('@')
    if CM:
        for ten in ('duong_nc','vong_noi','di_khe','nao_pro'):
            obj=types.ModuleType(ten);obj.__file__=str(root/'nao_pro'/(ten+'.py'));sys.modules[ten]=obj
            exec(compile(goc(CM,ten+'.py'),obj.__file__,'exec'),obj.__dict__)
    import canh,do_buoc2 as b
    from copy import deepcopy
    tsp=canh.vong_pro.doc_tsp();tsp['nua_o']['di_khe']=co=='bat'
    canh.vong_pro.doc_tsp=lambda:deepcopy(tsp)
    V=[];F=[];DU=[];cu=canh.vong_pro.VongPro.xu_ly;sp0=canh.Phim.space;T0=[None]
    def space(dk):
        if T0[0] is None or V and V[-1]['t']-T0[0]<=5: sp0(dk)
    canh.Phim.space=space
    def xl(v,s,*a,**kw):
        if v.xem is not False: return cu(v,s,*a,**kw)
        if T0[0] is None: T0[0]=s['t']
        V.append({k:s[k] for k in ('t','gio','nguoi','luoi','bong','tia')})
        r=cu(v,s,*a,**kw)
        if s['t']-T0[0]<=5:
            m=next(n for n in s['nguoi'] if n['minh']);q=v.q
            F.append((s['t'],m['x'],m['y'],q and q.huong,v.nao._khe_ly,q and q.bac,0,q and q.viec))
            kh=v.nao.kh or {};DU.append(round(kh['tha']-s['t'],3) if 'tha' in kh else None)
        return r
    canh.vong_pro.VongPro.xu_ly=xl
    if sys.argv[2]=='M': DS=[(t,[round(40.7+13*k,1) for k in range(11)]) for t in ('013513','014633','015302','013827')]
    else: DS=[(t,[45,52,60,70,77,85,95,102,110,120,127,135,145,152,158,165]) for t in ('013159','014018','040409','041037')]
    if os.environ.get('CANH'): DS=[(z.split(':')[0],[float(z.split(':')[1])]) for z in os.environ['CANH'].split(',')]
    for ten,gs in DS:
        C=canh.Canh(str(next((root/'do_dac/ban_ghi').glob('2026*_'+ten+'_pro.jsonl.gz'))))
        for g in gs:
            V.clear();F.clear();DU.clear();T0[0]=None
            r=C.chay(g,8.1,phim_tre=1,hat=0,vet=True)
            if not r or not F: continue
            t0=T0[0];g5=V[0]['gio']+5
            a,b0=cham(b,[z for z in V if z['t']-t0<=5]);X=dem(F)
            X.update(tu=a,mau=b0,canh=1,dinh=int(bool(r.dinh and r.dinh[0]<=g5)),bi=sum(z<=g5 for z in r.het_duong),dinh8=int(bool(r.dinh)),bi8=len(r.het_duong),bom=len(r.bong),trung=r.trung,
                v2=sum(n=='pro_vong' and z['vi']=='xong' and z['du']==2 and z['tha']==2 for t,n,z in r.sk if t-t0<=5),muon=sum(n=='pro_vong' and z['vi']=='lo_gio' for t,n,z in r.sk))
            print(json.dumps([ten,g,dict(X)]),flush=True)
            if os.environ.get('DUMP'): open(os.environ['DUMP'],'a').write(json.dumps([ten,g,[[round(z[0]-t0,4),round(z[1],2),round(z[2],2),*z[3:],round(d,3) if isinstance(d,float) else d] for z,d in zip(F,DU)]])+'\n')
            if os.environ.get('VET'):
                for z in F:
                    if float(os.environ['VET'].split('-')[0])<=z[0]-t0+g<=float(os.environ['VET'].split('-')[1]): print('  %.3f'%(z[0]-t0+g),round(z[1],1),round(z[2],1),*z[3:],round(z[1]%40-20,1),round(z[2]%40-20,1))
if __name__ == "__main__": main()
