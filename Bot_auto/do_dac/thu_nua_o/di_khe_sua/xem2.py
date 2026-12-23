import os,sys,time
sys.path[:0]=[os.getcwd()+'/nao_pro',os.getcwd()+'/nao']
def main():
    import vong_pro as v
    f=sys.argv[1]
    for bat in (False,True,False,True):
        tsp=v.doc_tsp();tsp["nua_o"]["di_khe"]=bat; T=[]; cu=v.VongPro.xu_ly
        def xl(s,*a,**k):
            t=time.thread_time();r=cu(s,*a,**k);T.append(time.thread_time()-t);return r
        v.VongPro.xu_ly=xl
        try: v.xem(f,tsp=tsp,im=True)
        finally: v.VongPro.xu_ly=cu
        T.sort();n=len(T);print('bat' if bat else 'tat',n,'nhip; gio CPU p50 %.2f p99 %.2f p99.9 %.2f max %.2f ms'%tuple(1e3*T[min(n-1,int(n*q))] for q in (.5,.99,.999,1)),flush=True)
if __name__=="__main__": main()
