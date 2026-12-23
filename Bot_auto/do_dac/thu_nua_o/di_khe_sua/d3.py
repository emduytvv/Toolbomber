import sys,os
sys.path[:0]=[os.getcwd()+'/nao_pro',os.getcwd()+'/nao','/private/tmp/claude-501/s/072625228524/scratchpad/opus_khe']
import nap; nap.nap()
def main():
    src=open('nao_pro/kiem_pro.py').read()
    src=src.replace("    xem(\"ĐIỀU 3 · tia cột mình ĐANG","    [print(z) for z in vet[:25]]; print([k for k,_ in sk]); print(sk[:4])\n    xem(\"ĐIỀU 3 · tia cột mình ĐANG",1)
    import types; m=types.ModuleType('kiem_pro'); m.__file__=os.getcwd()+'/nao_pro/kiem_pro.py'; sys.modules['kiem_pro']=m; exec(compile(src,m.__file__,'exec'),m.__dict__)
    doc=m.doc_tsp
    def bat():
        r=doc();r['nua_o']['di_khe']=True;return r
    m.doc_tsp=bat; m.kiem_noi_luat_nua_o()
if __name__=="__main__": main()
