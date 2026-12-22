"""ma bam chuoi phim (huong, space, viec, bac) khi phat lai ca tran + 6 canh khep kin. GOC_BA = cay nao; DOI = json doi thong so"""
import os,sys,json,gzip,hashlib
os.environ.setdefault('PYTHONHASHSEED','0'); sys.dont_write_bytecode=True
R=os.environ.get('GOC_BA','/Users/duy/Toolbomber/Bot_auto'); sys.path[:0]=[R+'/nao_pro/do']; os.chdir(R+'/nao_pro/do')
def chay(ten):
    import canh,random; random.seed(1)
    from tre import file_,NguonPhatLai,Phim,VEC,DH,vong_pro
    f=file_(ten); ng=NguonPhatLai(f,0); dk=Phim(); v=vong_pro.VongPro(dk,None,'mo',lambda a,**k: None,xem=True,tsp=vong_pro.doc_tsp()); H=hashlib.md5(); n=0
    o_do=()
    for l in gzip.open(f,'rt'):
        if '"sk":"vao_tran"' in l[:60]: o_do=json.loads(l).get('o_do') or (); break
    while True:
        m=ng.lay()
        if m is None:
            if ng.het: break
            continue
        s=dict(ng.s); DH.n=0; hn=s.get('huong_nhan'); dk.giu=next((h for h,a in enumerate(VEC) if hn and a==tuple(hn)),None)
        v.xu_ly(s,ng.kieu_bong,o_do); q=v.q
        if q is not None: H.update(repr((q.huong,q.space,q.viec,q.dich,q.bac)).encode()); n+=1
    random.seed(2); H2=hashlib.md5(); C=canh.Canh(f); n2=0; q0=vong_pro.VongPro.xu_ly
    def xl(self,*a,**k):
        nonlocal n2
        r=q0(self,*a,**k); z=self.q
        if z is not None and self.xem is False: H2.update(repr((z.huong,z.space,z.viec,z.dich,z.bac)).encode()); n2+=1
        return r
    canh.vong_pro.VongPro.xu_ly=xl
    for g in range(45,165,20): C.chay(g,5)
    return ten,n,H.hexdigest(),n2,H2.hexdigest()
if __name__=='__main__':
    from multiprocessing import get_context
    with get_context('spawn').Pool(2) as p:
        for r in p.imap(chay,sys.argv[1:]): print(*r,flush=True)
