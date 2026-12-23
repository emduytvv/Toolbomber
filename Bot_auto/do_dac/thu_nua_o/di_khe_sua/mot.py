import sys,os
sys.path[:0]=[os.getcwd()+'/nao_pro',os.getcwd()+'/nao','/private/tmp/claude-501/s/072625228524/scratchpad/opus_khe']
import nap; nap.nap()
def main():
    import kiem_pro as kp
    doc=kp.doc_tsp
    if 'bat' in sys.argv:
        def bat():
            r=doc();r['nua_o']['di_khe']=True;return r
        kp.doc_tsp=bat
    for a in sys.argv[1:]:
        if a!='bat': getattr(kp,'kiem_'+a)()
if __name__=="__main__": main()
