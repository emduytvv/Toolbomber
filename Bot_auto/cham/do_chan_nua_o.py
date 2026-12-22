"""CAI GI CHAN DI NUA O (22/12/2026): phat lai mo 1 lo (quy dao co dinh, chi doc), cong giay theo ly do nao bo nua o, doi chieu voi tia / vat can THAT trong 0,4 s sau (or:...:DUOC = nao bo ma lan van di duoc).
    PYTHONHASHSEED=0 python cham/do_chan_nua_o.py goc[,bo_vong,khong_bien,het_gan,ca_hai] [TRAN,TRAN,...]      (3 tran ~1 phut)
Ket qua dau tien: tai_lieu/phan_tich/20261222_noi_luat_thoi_gian_bo.md muc BO SUNG."""
import sys,os,json,gzip,bisect,statistics as st,time
from pathlib import Path; R=str(Path(__file__).resolve().parent.parent)
sys.path[:0]=[R+'/nao_pro/do']
os.chdir(R+'/nao_pro/do')
from collections import Counter,defaultdict
def chay(a):
    ten,bien=a
    from tre import file_,NguonPhatLai,Phim,VEC,DH,vong_pro
    f=file_(ten); ng=NguonPhatLai(f,0); dk=Phim(); sk=[]
    v=vong_pro.VongPro(dk,None,'mo',lambda a,**k: sk.append((v.nao.now if hasattr(v.nao,'now') else 0,a,k)),xem=True,tsp=vong_pro.doc_tsp())
    n=v.nao; cur={}
    d0=dict(n.dno)
    if bien=='khong_bien': n.dno.update(noi_du=0.0,re_lan=0)
    if bien in('het_gan','ca_hai'): n.dno.update(het_gan=True,tia_gan=True)
    if bien=='tre_tat': n.dno.update(tre_viec=[])
    goc_h=n._huong_diem; goc_g=n._dnc_ghi; goc_t=n._tra_vong
    def g(moi,tren,i0,ly,lang=''):
        if moi is None: cur['ly']=ly if ly and ly!='dang_chay' else lang or ly
        return goc_g(moi,tren,i0,ly,lang)
    def tv(duong,i0,x,y,vv,tra,giu):
        r=goc_t(duong,i0,x,y,vv,tra,giu)
        a,b=n.dno['noi_du'],n.dno['re_lan']; n.dno['noi_du']=0.;n.dno['re_lan']=0
        q=goc_t(duong,i0,x,y,vv,1e9,giu); n.dno['noi_du'],n.dno['re_lan']=a,b
        cur['tv']='none' if r is None else 'ok'; cur['du']=None if q is None else q/max(vv,60.); return r
    def hd(duong,i0,x,y,vv,giu):
        cur['goi']=1; k=n.kh
        if bien in('bo_vong','ca_hai'): n.kh=None
        try: r=goc_h(duong,i0,x,y,vv,giu)
        finally: n.kh=k
        cur['r']=r; return r
    n._dnc_ghi=g; n._tra_vong=tv; n._huong_diem=hd
    lenh=[(d['t'],d['o']) for d in (json.loads(l) for l in gzip.open(f,'rt') if '"sk":"dat"' in l[:60])]; kl=0; o_do=()
    for l in gzip.open(f,'rt'):
        if '"sk":"vao_tran"' in l[:60]: o_do=json.loads(l).get('o_do') or (); break
    N=[]
    while True:
        m=ng.lay()
        if m is None:
            if ng.het: break
            continue
        s=ng.s
        if s['man']!=4 or not s.get('luoi'): continue
        hn=s.get('huong_nhan'); dk.giu=dk.phim=next((h for h,a in enumerate(VEC) if hn and tuple(hn)==a),None); DH.n=0
        while kl<len(lenh) and lenh[kl][0]<=s['t']:
            if v.ban.minh is not None: n.cua.da_bam_space(lenh[kl][1],lenh[kl][0],max(v.ban.minh.suc,1))
            kl+=1
        cur.clear(); v.xu_ly(s,ng.kieu_bong,o_do,m)
        k=n.kh
        N.append((s['t'],cur.get('goi',0),cur.get('r'),cur.get('ly',''),cur.get('tv'),cur.get('du'),(k['tao'],k['tha']-n.now,k['k'],len(k['day'])) if k else None,n.dang[0]))
    # ghep voi mau so
    sys.path[:0]=[R+'/cham']; import do_buoc2 as b, bang_diem as bd
    os.chdir(R); vet,sk2,_=b.doc(bd.file_(ten)); T=[z[0] for z in N]; TV=[w[0] for w in vet]
    X=Counter(); xong=[(e['t']) for e in sk2 if e['sk']=='pro_vong_tha']; DU=[]
    for p,q in zip(vet,vet[1:]):
        dt=min(q[0]-p[0],.1)
        if p[5]>14: continue
        L,Rr,D=p[8]; mv=p[6]
        if not ((L or Rr) if mv=='doc' else D if mv=='ngang' else (L or Rr or D)): continue
        z=N[max(0,bisect.bisect_right(T,p[0]+1e-6)-1)]
        X['mau']+=dt; on=bool(b.loai(p)); X['tren']+=dt*on
        muon=z[1] and z[2] is not None; X['muon']+=dt*muon
        if z[6]: X['co_kh']+=dt; X['co_kh_tren']+=dt*on; X['co_kh_muon']+=dt*muon
        else: X['ko_kh']+=dt; X['ko_kh_tren']+=dt*on; X['ko_kh_muon']+=dt*muon
        if not muon: X['ly:'+(z[3] if z[1] else 'ngoai:'+str(z[7]))]+=dt
        if z[4]: X['tv_'+z[4]]+=dt
        if z[4]=='none' : X['none:'+('ko_biet' if z[5] is None else 'du_that>0')]+=dt
        if z[5] is not None: DU.append(z[5])
    # vong: moi 'tao' song bao lau, co qua nao duoc tha khong
    import hashlib
    TT=[];nt={};
    for ss,d in bd.mau(bd.file_(ten),hashlib.sha256()):
        if 'sk' in d or 'phim' in d: continue
        for k,raw in d.get('tho_tia',{}).items(): nt[tuple(map(int,k.split(',')))]=bytes.fromhex(raw)[0x31]
        if ss.get('man')!=4 or not ss.get('luoi'): continue
        TT.append((ss['t'],frozenset(i for i,_,_ in bd.tia_song(ss.get('tia') or (),nt)),ss['luoi'],frozenset(q[2]*15+q[1] for q in ss.get('bong') or ())))
    tt=[z[0] for z in TT]
    for p_,q_ in zip(vet,vet[1:]):
        dt=min(q_[0]-p_[0],.1)
        if p_[5]>14: continue
        L,Rr,D=p_[8]; mv=p_[6]
        if not ((L or Rr) if mv=='doc' else D if mv=='ngang' else (L or Rr or D)): continue
        z=N[max(0,bisect.bisect_right(T,p_[0]+1e-6)-1)]
        if not z[1] or z[2] is not None or z[3] not in('hai_tia','lich_no','het_lan','di_vong'): continue
        c,r,_,_=b.vi_tri(p_[2],p_[3]); o=r*15+c
        j=bisect.bisect_right(tt,q_[0]+.0)-1; j2=bisect.bisect_right(tt,p_[0]+.12)-1
        dx=TT and next((w for w in vet[bisect.bisect_left([0],0):0]),None)
        a=bisect.bisect_left(tt,p_[0]); e=bisect.bisect_right(tt,p_[0]+.4); lu,bo=TT[a][2],TT[a][3]
        # o ke that su di toi (tuong lai)
        ke=o; m=bisect.bisect_left(TV,p_[0])
        while m<len(vet) and vet[m][0]<p_[0]+.35:
            c2,r2,_,_=b.vi_tri(vet[m][2],vet[m][3])
            if r2*15+c2!=o: ke=r2*15+c2; break
            m+=1
        lan=([-1] if L else [])+([1] if Rr else []) if mv=='doc' else [15] if mv=='ngang' else ([-1] if L else [])+([1] if Rr else [])+([15] if D else [])
        tot=False;tot_o=False
        for w in lan:
            ok1=not any(o in Z[1] and o+w in Z[1] for Z in TT[a:e])
            k=ke+w; mo=0<=k<195 and lu[k]=='0' and k not in bo and (abs(w)==15 or k//15==ke//15)
            ok2=ke==o or mo and not any(ke in Z[1] and k in Z[1] for Z in TT[a:e])
            tot|=ok1 and ok2
        X['or:'+z[3]+(':DUOC' if tot else ':vuong that')]+=dt
    V={}
    for z in N:
        if z[6]:
            w=V.setdefault(round(z[6][0],3),[z[0],z[0],0]); w[1]=z[0]; w[2]=max(w[2],z[6][2])
    return ten,bien,X,DU,list(V.values()),xong
if __name__=='__main__':
    from multiprocessing import Pool
    bs=sys.argv[1].split(','); t0=time.time()
    R_=Pool(9).map(chay,[(t,x) for x in bs for t in (sys.argv[2] if len(sys.argv)>2 else '152551,152905,153220').split(',')],chunksize=1)
    for x in bs:
        r=[z for z in R_ if z[1]==x]; X=sum((z[2] for z in r),Counter()); m=X['mau']
        print('==',x,round(time.time()-t0),'s; mau %.1f tren %.1f%% MUON %.1f%%'%(m,100*X['tren']/m,100*X['muon']/m))
        for k,w in X.most_common():
            if k not in('mau',): (k.startswith('or:') or k in('co_kh','muon','ko_kh_muon','co_kh_muon')) and print('   ',k,round(w,1),'%.1f%%'%(100*w/m))
        D=sorted(d for z in r for d in z[3]); 
        if D: print('   du that (khong bien) p10/50/90',[round(D[int(len(D)*q)],2) for q in(.1,.5,.9)])
        V=[w for z in r for w in z[4]]; print('   so vong',len(V),'co tha qua 1',sum(w[2]>0 for w in V),'giay song vong khong tha',round(sum(w[1]-w[0] for w in V if w[2]==0),1),'vong co tha',round(sum(w[1]-w[0] for w in V if w[2]>0),1))
