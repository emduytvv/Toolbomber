"""THU TU DUY MOI khep kin (chi va trong bo nho, khong sua du an). che do: goc | gio (tia theo gio than) | hen (hen chi lai khi viec = noi) | ca2 | ca3 (ca2 + duong biet lan, hoa thi chon co lan)
python khep_kin.py CHEDO,... TRAN,... --buoc B --dai D [--pt 1] [--gio g]"""
import sys,os,argparse,inspect,types,time
from collections import Counter
os.environ.setdefault('PYTHONHASHSEED','0'); sys.dont_write_bytecode=True
R='/Users/duy/Toolbomber/Bot_auto'; sys.path[:0]=[R+'/nao_pro/do']; os.chdir(R+'/nao_pro/do')
def A(x,y,o):
    a,b=o%15*40,o//15*40; ox=min(x+16,a+40)-max(x-16,a); oy=min(y+19,b+40)-max(y+4,b); return ox*oy if ox>0 and oy>0 else 0
NH={}; DYS=tuple(float(z) for z in os.environ.get('DYS','8.5,11.5').split(','))
def va(cd):
    import canh,duong_nc,duong,nao_pro as np_
    N=np_.NaoPro; mo=duong_nc.mo; gio=cd in('gio','ca2','ca3','ca3x','ca4','ca4x','ca5','ca6','ca7'); hen=cd in('hen','ca2','ca3','ca3x','ca4','ca4x','ca5','ca6','ca7')
    if getattr(N,'_da_va',None): raise SystemExit
    N._da_va=cd; ng={}
    def sach_lan(san,pts,now,v,dl):
        """than theo gio: moi 4 px, cong dien tich voi moi tia CO MAT luc do (lich cua san, da co bien gio); xe +-dl px truc lech"""
        t=now; x,y=pts[0]; v=max(v,60.)
        for x1,y1 in pts[1:]:
            q=abs(x1-x)+abs(y1-y); n=int(q//4)+1; dx,dy=(dl,0) if x1==x and len(pts)>1 and y1!=y else (0,dl)
            for k in range(n+1):
                px,py=x+(x1-x)*k/n,y+(y1-y)*k/n; tt=t+q*k/n/v; c,r=int(px//40),int(py//40); ds=[]
                for a in(c-1,c,c+1):
                    for b in(r-1,r,r+1):
                        if 0<=a<15 and 0<=b<13:
                            for s0,s1 in san.khoang[b*15+a]:
                                if s0<=tt<=s1: ds.append(b*15+a); break
                if ds and any(sum(A(px+z*dx,py+z*dy,o) for o in ds)>=316 for z in(-1,0,1)): return False
            t+=q/v; x,y=x1,y1
        return True
    def doc(san,c,nl,x,y,v,o,sau,now,cho=(),tra=None,s_cu=None,lech=6.0,giu=None,nhin=3,mot=None,px_f=None,tg=None):
        i0=o[0]; cx,cy=duong.tam_px(i0); ex,ey=x-cx,y-cy; cot=i0%15; ly='cho_hep'; ung=[]
        if not mo(san,cho,o[1]): return None,0,'het_lan'
        re=0 if sau is None else max(-1,min(1,sau%15-o[-1]%15)); xuong=o[1]>i0
        for s in(-1,1):
            if not 0<=cot+s<15: continue
            if not(mo(san,cho,i0+s) and mo(san,cho,o[1]+s) and (ey<=1 or i0+15>=195 or mo(san,cho,i0+15+s))): ly='het_lan'; continue
            X=cx+17*s; tren=15.3<=ex*s<20; n=1
            while n+1<len(o) and mo(san,cho,o[n+1]+s) and mo(san,cho,o[n+1]): n+=1
            vao=0 if tren else abs(ex-17*s)/max(v,60.)
            if ng.get('du') is not None and ng['du']<(vao+(.3 if cd in('ca5','ca6','ca7') else .05) if vao else 0): ly='du_mong'; continue
            y1=duong.tam_px(o[n])[1]
            if cd in('ca6','ca7') and not tren and not sach_lan(san,[(x,y),(X,y),(X+s*9,y)],now,v,1.0): ly='vao_phia_chay'; continue
            if not sach_lan(san,[(x,y),(x if tren else X,y),(x if tren else X,y1)],now,v,1.5): ly='tia_gio'; continue
            ung.append((not tren,round(duong_nc.them_px(ex,17*s,re,lech)/4),abs(ex-17*s),s))
        if not ung: return None,0,ly
        s=min(ung)[-1]; return cx+17*s,s,''
    def ngang(san,c,dm,nl,x,y,v,o,sau,now,cho=(),tra=None,dy_cu=None,lech=6.0,giu=None,px_f=None,mot=None,nhin=None,tg=None):
        i0=o[0]; cx,cy=duong.tam_px(i0); ey=y-cy
        if i0//15+1>=13: return None,0,'cho_hep',False
        if not all(mo(san,cho,q) for q in(o[1],i0+15,o[1]+15)): return None,0,'het_lan',False
        ly='tia_gio'; n=1
        while n+1<len(o) and mo(san,cho,o[n+1]) and mo(san,cho,o[n+1]+15): n+=1
        x1=duong.tam_px(o[n])[0]
        for d in DYS:
            vao=0 if abs(ey-d)<=1.9 else abs(ey-d)/max(v,60.)
            if ng.get('du') is not None and ng['du']<(vao+(.3 if cd in('ca5','ca6','ca7') else .05) if vao else 0): ly='du_mong'; continue
            Y=y if vao==0 else cy+d
            if cd in('ca6','ca7') and vao and not sach_lan(san,[(x,y),(x,Y),(x,Y+(9 if Y>y else -9))],now,v,1.0): ly='vao_phia_chay'; continue
            if sach_lan(san,[(x,y),(x,Y),(x1,Y)],now,v,1.5): return cy+d,d,'',False
        return None,0,ly,False
    dd0=duong_nc.diem_dung
    def dung(san,c,nl,x,y,i0,now,cho=(),tra=None,s_cu=None,giu=None,thu_bit=False,mot=None,ca=False,tg=None):
        cx,cy=duong.tam_px(i0); ex=x-cx; ung=[]
        if not mo(san,cho,i0-15) or not mo(san,cho,i0+15): return None,0,'het_lan'
        for s in(-1,1):
            if not 0<=i0%15+s<15 or not all(mo(san,cho,q+s) for q in(i0-15,i0,i0+15)): continue
            if cd in('ca6','ca7') and not 15.3<=ex*s<20 and not sach_lan(san,[(x,y),(cx+17*s,y),(cx+26*s,y)],now,san.v,1.0): continue
            ung.append((abs(ex-17*s),s))
        if not ung: return None,0,'het_lan'
        s=min(ung)[1]; return cx+17*s,s,''
    if gio: duong_nc.lan_doc_diem,duong_nc.lan_ngang_diem,duong_nc.diem_dung=doc,ngang,dung
    h0=N._huong_diem; tv0=N._tra_vong
    def tv(self,duong_,i0,x,y,v,tra,giu):
        kh=self.kh; o=kh['o']; v=max(v,60.); d=next((z[1] for z in duong_ if z[0]==o),None)
        if d is None: return None
        cx,cy=duong.tam_px(i0); ax=duong_nc.quang_duong(duong_,i0); doc_=bool(ax) and ax[0][0]==1
        vao=max(0,17-abs(x-cx))/v if doc_ else abs(8.5-(y-cy))/v
        return tra if kh['tha']-(d-15/v)>=vao+.03 else None
    def hd(self,duong_,i0,x,y,v,giu):
        if cd[:3] in('ca4','ca5','ca6','ca7'): ng['noi']=self.dang[0]=='noi'
        if self.san.luoi.count('2')>14 and not os.environ.get('CA_FARM'): 
            return goc_that(self,duong_,i0,x,y,v,giu)
        if gio and self.dno.get('tre_viec'): self.dno={**self.dno,'tre_viec':[]}
        dich=self.dang[1]; sach=self.san.sach_diem(x,y,self.now)
        ng['du']=None if sach or self.kq is None or dich not in self.kq.sach else self.kq.du(dich)
        if not hen: return h0(self,duong_,i0,x,y,v,giu)
        k=self.kh
        if k and (self.dang[0]!='noi' or cd[:3] in('ca4','ca5','ca6','ca7') and k['o']==i0 and k['tha']-self.now>.12):
            self.kh=None
            try: return h0(self,duong_,i0,x,y,v,giu)
            finally: self.kh=k
        if self.dno.get('ve_noi'): self.dno={**self.dno,'ve_noi':0.0}
        return h0(self,duong_,i0,x,y,v,giu)
    L_=(duong_nc.lan_doc_diem,duong_nc.lan_ngang_diem,duong_nc.diem_dung)
    def goc_that(self,*a):
        m=(duong_nc.lan_doc_diem,duong_nc.lan_ngang_diem,duong_nc.diem_dung); duong_nc.lan_doc_diem,duong_nc.lan_ngang_diem,duong_nc.diem_dung=G_; N._tra_vong=tv0
        try: return h0(self,*a)
        finally:
            duong_nc.lan_doc_diem,duong_nc.lan_ngang_diem,duong_nc.diem_dung=m
            if hen: N._tra_vong=tv
    G_=GOC
    if cd!='goc': N._huong_diem=hd
    if cd=='ca7':
        hh=N._huong0; NH.update(n=0,doi=0,t=0.0)
        def doi_duong(self,dg,i0,giu):
            san=self.san; o=[p[0] for p in dg]
            if o and o[0]==i0: dg=dg[1:]; o=o[1:]
            L=len(o)
            if L<2 or L>12: return None
            now=self.now; cho={z[0] for z in self.cua.cho}; m={}
            def mm(q):
                r=m.get(q)
                if r is None: r=m[q]=mo(san,cho,q)
                return r
            def hep(a,b):
                if abs(a-b)==15: c=a%15; return not(c>0 and mm(a-1) and mm(b-1) or c<14 and mm(a+1) and mm(b+1))
                return not(a+15<195 and mm(a+15) and mm(b+15))
            u=i0; cu=0
            for q in o:
                if q==u or abs(q-u) not in(1,15): return None
                cu+=hep(u,q); u=q
            if cu==0: return None
            T=40/max(san.v,60.); D=o[-1]; dc,dr=D%15,D//15; lop={i0:(0,0,None,None)}; vet=[lop]
            for k in range(L):
                t=dg[k][1]; moi={}
                for a,z in lop.items():
                    for h,d in enumerate((1,-1,15,-15)):
                        b=a+d
                        if not 0<=b<195 or abs(d)==1 and b//15!=a//15 or abs(b%15-dc)+abs(b//15-dr)>L-1-k: continue
                        if b!=o[k] and (not mm(b) or any(s0<t+T and s1>t-.6*T for s0,s1 in san.khoang[b])): continue
                        g=(z[0]+hep(a,b),z[1]+(1 if (giu if k==0 else z[2])!=h else 0),h,a)
                        if b not in moi or g[:2]<moi[b][:2]: moi[b]=g
                lop=moi; vet.append(lop)
                if not lop: return None
            if D not in lop or lop[D][0]>=cu: return None
            r=[D]
            for k in range(L,1,-1): r.append(vet[k][r[-1]][3])
            r=r[::-1]; return [(q,)+tuple(p[1:]) for q,p in zip(r,dg)]
        def h7(self,dg,i0,x,y,v,giu):
            if self.dang[0] in('cho','mua','noi','nhat','farm','don') and self.lech is None and self.san.luoi.count('2')<=14 and not self._tru_o:
                t=time.perf_counter(); r=doi_duong(self,list(dg),i0,giu); NH['n']+=1; NH['t']=max(NH['t'],time.perf_counter()-t)
                if r is not None and (self.san.sach_diem(x,y,self.now) or self.dang[1] in self.kq.sach and self.kq.du(self.dang[1])>=.3): NH['doi']+=1; dg=r
            return hh(self,dg,i0,x,y,v,giu)
        N._huong0=h7
    if hen: N._tra_vong=tv
    if cd in('ca3','ca3x','ca4','ca4x','ca5','ca6','ca7'):
        src=inspect.getsource(duong.San.tim); eps={'ca3':'0.0004','ca3x':'0.03','ca4':'0.0004','ca4x':'0.03','ca5':'0.0004','ca6':'0.0004','ca7':'0.0000001'}[cd]
        src=src.replace('nap(j, len(kj), roi + T,','nap(j, len(kj), roi + T + HEP(self, i, j),').replace('nap(j, h, roi + T,','nap(j, h, roi + T + HEP(self, i, j),')
        def HEP(san,i,j,e=float(os.environ.get('HEP') or eps)):
            m=san.__dict__.get('_mo')
            if m is None or m[0] is not san.di: di=san.di; lu=san.luoi; b=san.bong; m=san._mo=(di,[di[q] and lu[q]=='0' and q not in b for q in range(195)]+[False]*15)
            m=m[1]
            if abs(i-j)==15:
                c=i%15; return 0.0 if c>0 and m[i-1] and m[j-1] or c<14 and m[i+1] and m[j+1] else e
            return 0.0 if m[i+15] and m[j+15] else e
        import textwrap; g=duong.__dict__; g['HEP']=HEP; ns={}; exec(textwrap.dedent(src),g,ns); duong.San.tim=ns['tim']
    return canh
def canh_(a):
    cd,ten,ds,dai,pt=a
    import canh,duong_nc,glob; global GOC
    GOC=(duong_nc.lan_doc_diem,duong_nc.lan_ngang_diem,duong_nc.diem_dung); va(cd)
    sys.path[:0]=[R+'/cham']; import do_buoc2 as b
    V=[]; q0=canh.vong_pro.VongPro.xu_ly
    def xl(self,s,*k,**kk):
        m=next(z for z in s['nguoi'] if z['minh'])
        if self.xem is False: V.append((s['t'],m['x'],m['y'],s['luoi'],{z[2]*15+z[1] for z in s['bong']},{z[1]*15+z[0] for z in s['tia']}))
        LY[0]=None; t=time.perf_counter(); r=q0(self,s,*k,**kk); TG.append(time.perf_counter()-t)
        if LY[0] is None: LY[0]=('ngoai:'+str(self.nao.dang[0]))
        if self.xem is False and V: V[-1]=(*V[-1],LY[0] if self.q and not getattr(self.nao,'nhe',False) else 'nhe'); 
        return r
    canh.vong_pro.VongPro.xu_ly=xl; TG=[]; LY=[None]; g0=canh.np_.NaoPro._dnc_ghi
    def gg(self,moi,tren,i0,ly,lang=''):
        if ly=='mot_quet':
            m=self.ban.minh; sn=self.san; w=self.now; dt=.09; ch=lambda q:0<=q<195 and any(a<w+dt and e>w for a,e in sn.khoang[q]); ex=m.x-(i0%15*40+20); g=self.cua.giu
            cot_=[z for z in(-1,1) if 0<=i0%15+z<15 and ch(i0+z)]; P=('o minh' if ch(i0) else 'o minh sach')+(' ben' if cot_ else '')+(' duoi' if ch(i0+15) else '')+(' tren' if ch(i0-15) else '')
            LY[0]='quet:'+str(LY[0] or 'giua').replace('MUON:','M')+' | '+P
        else: LY[0]=('MUON:'+('tren' if tren else 'vao')) if moi is not None else (ly or lang or '?')
        return g0(self,moi,tren,i0,ly,lang)
    canh.np_.NaoPro._dnc_ghi=gg
    C=canh.Canh(sorted(glob.glob(R+'/do_dac/ban_ghi/2026*_%s_pro.jsonl.gz'%ten))[0]); X=Counter(); cx=[]
    for g in ds:
        V.clear(); r=C.chay(g,dai,phim_tre=pt)
        if not r: continue
        X['canh']+=1; X['dinh']+=r.dinh is not None; X['het_duong']+=len(r.het_duong); X['qua']+=len(r.bong); X['noi']+=r.phu_moi[1]; X['goc']+=r.goc[1]; X['goc_noi']+=r.goc[0]; X['sat']+=len(r.sat); X['sat35']+=sum(z<=.35 for z in r.sat); X['trung']+=r.trung
        for _,n,k in r.sk:
            if n=='pro_vong': X['v2_xong']+=k['vi']=='xong' and k['du']==2; X['lo_gio']+=k['vi']=='lo_gio'
        if r.dinh: cx.append((g,'DINH',r.dinh))
        if r.het_duong: cx.append((g,'het duong',r.het_duong[:3]))
        j=0
        for i,(t,x,y,lu,bo,ti,*ll) in enumerate(V[:-1]):
            if lu.count('2')>14: continue
            while V[j][0]<=t-.04: j+=1
            ax,ay=abs(x-V[j][1]),abs(y-V[j][2]); mv='yen' if max(ax,ay)<1 else 'ngang' if ax>ay else 'doc'
            c,rr,dx,dy=b.vi_tri(x,y); o=rr*15+c; dt=min(V[i+1][0]-t,.1)
            di=lambda c2,r2:0<=c2<15 and 0<=r2<13 and lu[r2*15+c2]=='0' and r2*15+c2 not in bo
            du=lambda c2,r2:di(c2,r2) and not(o in ti and r2*15+c2 in ti)
            on=bool(b.loai((t,0,x,y,0,0,mv))); X['s']+=dt
            if ((du(c-1,rr) or du(c+1,rr)) if mv=='doc' else du(c,rr+1) if mv=='ngang' else du(c-1,rr) or du(c+1,rr) or du(c,rr+1)): X['mau']+=dt; X['tren']+=dt*on; X['mau_'+mv]+=dt; X['R:'+(ll[0] if ll else '?')]+=0 if on else dt; X['tren_'+mv]+=dt*on
            else: X['ngoai']+=dt
    TG.sort(); X['nhip7']=NH.get('n',0); X['doi7']=NH.get('doi',0); X['p50']=1000*TG[len(TG)//2]; X['p99']=1000*TG[int(.99*len(TG))]
    return cd,ten,X,cx
if __name__=='__main__':
    ap=argparse.ArgumentParser(); ap.add_argument('cd'); ap.add_argument('tran'); ap.add_argument('--buoc',type=float,default=5); ap.add_argument('--dai',type=float,default=5); ap.add_argument('--pt',type=int,default=1); ap.add_argument('--gio',type=float); a=ap.parse_args()
    from multiprocessing import get_context
    V=[]
    for c in a.cd.split(','):
        for t in a.tran.split(','):
            ds=[a.gio] if a.gio else [40+a.buoc*k for k in range(int((172-40)/a.buoc)+1)]
            V.append((c,t,ds,a.dai,a.pt))
    t0=time.time(); G={}
    with get_context('spawn').Pool(4,maxtasksperchild=1) as p:
        for cd,ten,X,cx in p.imap_unordered(canh_,V,chunksize=1):
            G.setdefault(cd,[]).append((ten,X)); [print('   ',cd,ten,z,flush=True) for z in cx]
    print('%.0f s'%(time.time()-t0))
    for cd in a.cd.split(','):
        X=Counter(); [X.update({k:v for k,v in z[1].items() if k[0]!='p'}) for z in G[cd]]; f=lambda k,m:100*X['tren'+k]/max(X['mau'+k],.01)
        print('%-5s canh %d | NUA O %.1f%% (doc %.0f ngang %.0f yen %.0f; mau %.0f s, ngoai mau %.0f s) | dinh %d het_duong %d | qua %d goc noi %d/%d = %.0f%% v2 xong %d sat %d/%d lo_gio %d trung %d | p50 %.1f p99 %s ms | tung tran %s'%(cd,X['canh'],f('',0),f('_doc',0),f('_ngang',0),f('_yen',0),X['mau'],X['ngoai'],X['dinh'],X['het_duong'],X['qua'],X['goc_noi'],X['goc'],100*X['goc_noi']/max(X['goc'],1),X['v2_xong'],X['sat35'],X['sat'],X['lo_gio'],X['trung'],sum(z[1]['p50'] for z in G[cd])/len(G[cd]),[round(z[1]['p99'],1) for z in G[cd]],[(z[0],round(100*z[1]['tren']/max(z[1]['mau'],.01))) for z in sorted(G[cd])]))
        print('      doi duong %d / %d nhip'%(X['doi7'],X['nhip7']))
        print('      ngoai duong vi:',[(k[2:],round(v,1),'%.1f%%'%(100*v/X['mau'])) for k,v in X.most_common() if k[:2]=='R:' and v>1])
