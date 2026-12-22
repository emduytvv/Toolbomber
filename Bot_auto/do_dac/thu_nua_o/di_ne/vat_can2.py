"""lo: cac nhip bo vi vat can -> co lan khac khong (a) (b) (c) (d). Tia that (nhin truoc) dung lam lich."""
import pickle,sys,bisect
from collections import Counter,defaultdict
sys.path[:0]=['/Users/duy/Toolbomber/Bot_auto/cham','/Users/duy/Toolbomber/Bot_auto/do_dac']
OUT='/private/tmp/claude-501/s/072625228524/scratchpad/viec_a/'
def lam(ten):
    N,TT,_=pickle.load(open(OUT+ten+'.pkl','rb')); tt=[z[0] for z in TT]
    import do_buoc2 as b, bang_diem as bd
    vet,_,_=b.doc(bd.file_(ten)); T=[z[0] for z in N]; cu_={}
    for i_,(t_,n_) in enumerate(N):
        if 'xy' in n_: cu_=n_
        N[i_]=(t_,cu_)
    X=Counter(); mem={}
    def tia_o(t0,t1):
        i=bisect.bisect_left(tt,t0); j=bisect.bisect_right(tt,t1); r=set()
        for k in range(i,j,3): r|=TT[k][1]
        return r
    def tim(i0,dich,L,t,v,luoi,bom,them):
        """-> it buoc KHONG lan nhat tren duong dai L+them (None: khong co duong)"""
        dt=40/max(v,60.); mo=lambda q:0<=q<195 and luoi[q]=='0' and q not in bom
        tia=[tia_o(t+k*dt-.04,t+(k+1)*dt+.04) for k in range(L+them+1)]
        A={(i0,None):0}
        for k in range(1,L+them+1):
            B={}
            for (o,ln),c in A.items():
                for d in (1,-1,15,-15):
                    q=o+d
                    if not mo(q) or abs(d)==1 and q//15!=o//15 or q in tia[k]: continue
                    if abs(d)==15:
                        co=[s for s in(-1,1) if (o%15+s) in range(15) and mo(o+s) and mo(q+s) and (ln in(None,s) or ln=='h')]
                        ds=[(s,0) for s in co] or [(None,1)]
                    else: ds=[('h',0)] if mo(o+15) and mo(q+15) else [(None,1)]
                    for m,w in ds:
                        z=c+w
                        if z<B.get((q,m),99): B[(q,m)]=z
            A=B
            if not A: return None
        r=[c for (o,_),c in A.items() if o==dich]; return min(r) if r else None
    for p,q in zip(vet,vet[1:]):
        dt=min(q[0]-p[0],.1)
        if p[5]>14: continue
        L_,R_,D_=p[8]; mv=p[6]; trong=bool((L_ or R_) if mv=='doc' else D_ if mv=='ngang' else (L_ or R_ or D_))
        on=bool(b.loai(p)); X['phadanh']+=dt; X['phadanh_tren']+=dt*on
        if trong: X['mau']+=dt; X['tren']+=dt*on
        else: X['ngoai_mau']+=dt; X['ngoai_mau_tren']+=dt*on
        n=N[max(0,bisect.bisect_right(T,p[0]+1e-6)-1)][1]
        if 'xy' not in n: X['khong_nhip']+=dt; continue
        ly=n.get('ly',''); muon=n.get('r') is not None
        vat=ly in('het_lan','cho_hep') and not muon
        if trong and vat: X['mau_bo_vat:'+ly]+=dt
        if not (vat or not trong): continue
        key='TRONG' if trong else 'NGOAI'
        j=bisect.bisect_right(tt,p[0]+1e-6)-1; luoi,bom=TT[j][2],TT[j][3]; i0=n['i0']; dg=n['duong']; mo=lambda q:0<=q<195 and luoi[q]=='0' and q not in bom
        o=[i0]+[z[0] for z in dg]; o=[o[0]]+[y for x,y in zip(o,o[1:]) if x!=y]
        if len(o)<2:
            c=i0%15; s=[z for z in(-1,1) if 0<=c+z<15 and mo(i0+z)]
            kq='dung:a_co_ben' if s else 'dung:co_duoi' if mo(i0+15) else None
            if kq is None:
                t0=tia_o(p[0],p[0]+.9); kq='dung:b_o_ke_co_lan' if any(mo(i0+d) and i0+d not in t0 and any(mo(i0+d+e) for e in(-1,1,15)) for d in(1,-1,15,-15)) else 'dung:d_khong'
            X[key+' '+kq]+=dt; continue
        d=o[1]-o[0]; ck=(j//4,key,tuple(o))
        if ck in mem: X[mem[ck]]+=dt; continue
        # (a) buoc dau tren chinh duong nay co lan (o dang dung + o ke)
        a=any(0<=i0%15+s<15 and mo(i0+s) and mo(o[1]+s) for s in(-1,1)) if abs(d)==15 else mo(i0+15) and mo(o[1]+15)
        # so buoc khong lan cua duong hien tai
        khong=sum(not(any(0<=u%15+s<15 and mo(u+s) and mo(w+s) for s in(-1,1)) if abs(w-u)==15 else mo(u+15) and mo(w+15)) for u,w in zip(o,o[1:]))
        L=len(o)-1; v=n['v']; t=p[0]
        if a: kq='a_lan_ngay_o_nay'
        else:
            r0=tim(i0,o[-1],L,t,v,luoi,bom,0)
            if r0==0: kq='b_cung_dai_lan_suot'
            elif r0 is not None and r0<khong: kq='b2_cung_dai_bot_o_hep'
            else:
                r2=tim(i0,o[-1],L,t,v,luoi,bom,2)
                if r2==0: kq='c2_dai_hon_2_o_lan_suot'
                else:
                    r4=tim(i0,o[-1],L,t,v,luoi,bom,4)
                    kq='c4_dai_hon_4_o_lan_suot' if r4==0 else 'c_dai_2_bot_o_hep' if r2 is not None and r2<(khong if r0 is None else min(r0,khong)) else 'd_khong_cach'
        kq=key+' di '+('ngang ' if abs(d)==1 else 'doc ')+kq; mem[ck]=kq; X[kq]+=dt
    return X
if __name__=='__main__':
    from multiprocessing import Pool
    for lo in sys.argv[1:]:
        X=Counter(); [X.update(z) for z in Pool(3).map(lam,lo.split(','))]
        print('=====',lo)
        for k,w in sorted(X.items()): print('%-46s %7.1f s'%(k,w))
        G=Counter()
        for k,w in X.items():
            if k[:5] in('TRONG','NGOAI'): G[k[:5]+' '+(k.split()[-1])]+=w
        print(' -- gop'); [print('   %-40s %6.1f'%(k,w)) for k,w in sorted(G.items())]
