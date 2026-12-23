import collections,sys,os,types,io,contextlib
sys.path[:0]=[os.getcwd()+'/nao_pro',os.getcwd()+'/nao','/private/tmp/claude-501/s/072625228524/scratchpad/opus_khe']
import nap; nap.nap()
def main():
    src=open('nao_pro/kiem_pro.py').read(); a=src.index('def kiem_nua_o'); b=src.index('    nho = {}\n    def lay(ten, **k):',a)
    f=src[a:b].replace("bong=[(7, 3, 1.6, 5)]","bong=[(7, 3, TT, 5)]").replace("2.975 - 1.6","2.975 - TT").replace("may=[(11, 7)]","may=[MM]")
    assert f.count('TT')==2, f.count('TT')
    f+="    return chay\n"
    m=types.ModuleType('kiem_pro'); m.__file__=os.getcwd()+'/nao_pro/kiem_pro.py'; sys.modules['kiem_pro']=m; exec(compile(src,m.__file__,'exec'),m.__dict__)
    doc=m.doc_tsp; bat='tat' not in sys.argv
    def d():
        r=doc();r['nua_o']['di_khe']=bat;return r
    m.doc_tsp=d; m.TT=1.6; m.MM=(11,7)
    with contextlib.redirect_stdout(io.StringIO()): exec(compile(f,m.__file__,'exec'),m.__dict__); chay=m.kiem_nua_o()
    S=[0]*6; ct=[]; X=[]
    for MM in ((11,7),(10,8),(4,8)):
        m.MM=MM
        for k in range(10):
            m.TT=1.45+.03*k; r=chay(); n=len(r['noi']); hai=sum(1 for z,v in r['sk'] if z=='pro_vong_tha' and v.get('K')==2)
            S[0]+=1; S[1]+=len(r['lech']); S[2]+=n; S[3]+=hai; S[4]+=r['dinh']; S[5]+=any(z=='pro_het_duong' for z,_ in r['sk']); V=[(v['vi'],v.get('du'),v.get('tha')) for z,v in r['sk'] if z=='pro_vong']; X.extend(V)
    print(sys.argv[1:],os.environ.get('VER'),os.environ.get('AB'),'canh %d lech %d noi %d hai %d dinh %d bi %d'%tuple(S),collections.Counter(X))
if __name__=="__main__": main()
