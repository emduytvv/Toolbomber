import sys,os
sys.path[:0]=[os.getcwd()+'/nao_pro',os.getcwd()+'/nao','/private/tmp/claude-501/s/072625228524/scratchpad/opus_khe']
import nap; nap.nap()
def main():
    src=open('nao_pro/kiem_pro.py').read()
    src=src.replace("    xem(\"(a) tia ngang hàng mình","    [print(z) for z in vet[::5] if z[0]<1.0]\n    return True\n    xem(\"(a) tia ngang hàng mình",1)
    import types; m=types.ModuleType('kiem_pro'); m.__file__=os.getcwd()+'/nao_pro/kiem_pro.py'; sys.modules['kiem_pro']=m; exec(compile(src,m.__file__,'exec'),m.__dict__)
    doc=m.doc_tsp
    def bat():
        r=doc();r['nua_o']['di_khe']=True;return r
    m.doc_tsp=bat; m.kiem_tru_nua_o()
if __name__=="__main__": main()
