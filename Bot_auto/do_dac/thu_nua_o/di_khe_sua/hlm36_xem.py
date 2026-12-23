import os, sys
def main():
    sys.path[:0]=[os.getcwd()+'/nao_pro',os.getcwd()+'/nao']
    import vong_pro as v
    tsp=v.doc_tsp();tsp["nua_o"]["di_khe"]=True
    print('di_khe',tsp['nua_o']['di_khe'],flush=True)
    print('xong',v.xem(sys.argv[1],tsp=tsp,im=True),flush=True)
if __name__ == "__main__":
    main()
