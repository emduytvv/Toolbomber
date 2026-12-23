import sys,os
sys.path[:0]=[os.getcwd()+'/nao_pro',os.getcwd()+'/nao']
def main():
    import kiem_pro as kp
    doc=kp.doc_tsp
    for bat in (False,True):
        def d(bat=bat):
            r=doc();r['nua_o']['di_khe']=bat;return r
        kp.doc_tsp=d; print('BAT' if bat else 'TAT'); kp.kiem_nua_o()
if __name__=="__main__": main()
