"""Tran gia goi 1. CO = tap co: goc | chuoi ky tu trong 2 3 4 5 K 6 (va bo nho nhu khep_kin6) | that:<json DOI> (code that)
python ks.py CO,CO TRAN,... --lech 0,1,2 --ra f.jsonl [--pt 1] [--gio 152]"""
import sys,os; T0=os.getcwd()
import argparse,inspect,types,time,json,bisect
from collections import Counter
os.environ.setdefault('PYTHONHASHSEED','0'); sys.dont_write_bytecode=True
R=os.environ.get('GOC_BA','/Users/duy/Toolbomber/Bot_auto'); sys.path[:0]=[R+'/nao_pro/do']; os.chdir(R+'/nao_pro/do')
def A(x,y,o):
    a,b=o%15*40,o//15*40; ox=min(x+16,a+40)-max(x-16,a); oy=min(y+19,b+40)-max(y+4,b); return ox*oy if ox>0 and oy>0 else 0
NH={}
def trung316(C,r,gios,o_phu):
    """so lan TUNG MAY dinh tia bom MOI cua minh: >=316 px2 o (x2,y2) theo gio tia that (lan .033 s/o, song .76 s); t316m = trong do tia cua bom khac mot minh khong du dinh"""
    X=Counter(); T=[]; TA=.76; LA=.033
    for gi,i,o,tuoi,tam in r.no:
        j=min(bisect.bisect_left(gios,gi),len(gios)-1); q=o[1]*15+o[0]
        for c in o_phu(C.S[max(j-5,0)]['luoi'],q,min(tam,14))[0]:
            a=gi+LA*max(0,abs(c%15-o[0])+abs(c//15-o[1])-1); T.append((a,a+TA,c,i>=10**6))
    den=T and max(z[1] for z in T); dang={}
    if not any(z[3] for z in T): return X
    j=bisect.bisect_left(gios,min(z[0] for z in T if z[3]))
    while j<len(C.S) and gios[j]<=den:
        g=gios[j]; ta={z[2] for z in T if z[3] and z[0]<=g<=z[1]}; tb={z[2] for z in T if not z[3] and z[0]<=g<=z[1]}
        for n in C.S[j]['nguoi']:
            if n['minh']: continue
            ok=ta and not(n['nhot'] or n['khien'] or n['bat_tu'] or n['guc'] or not n['song']) and sum(A(n['x2'],n['y2'],o) for o in ta)>=316
            if ok and g-dang.get(n['id'],-9)>.3:
                X['t316']+=1; X['t316m']+=sum(A(n['x2'],n['y2'],o) for o in tb)<316
            if ok: dang[n['id']]=g
        j+=1
    return X
def va(co):
    import canh,duong_nc,duong,nao_pro as np_
    N=np_.NaoPro; mo=duong_nc.mo; gio='2' in co; hen='5' in co; L3='3' in co; L4='4' in co; L6='6' in co; DYS=(11.,) if 'K' in co else (8.5,11.5)
    if co=='goc': return
    ng={}
    def sach_lan(san,pts,now,v,dl):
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
        re=0 if sau is None else max(-1,min(1,sau%15-o[-1]%15))
        for s in(-1,1):
            if not 0<=cot+s<15: continue
            if not(mo(san,cho,i0+s) and mo(san,cho,o[1]+s) and (ey<=1 or i0+15>=195 or mo(san,cho,i0+15+s))): ly='het_lan'; continue
            X=cx+17*s; tren=15.3<=ex*s<20; n=1
            while n+1<len(o) and mo(san,cho,o[n+1]+s) and mo(san,cho,o[n+1]): n+=1
            vao=0 if tren else abs(ex-17*s)/max(v,60.)
            if ng.get('du') is not None and ng['du']<(vao+(.3 if L3 else .05) if vao else 0): ly='du_mong'; continue
            y1=duong.tam_px(o[n])[1]
            if L4 and not tren and not sach_lan(san,[(x,y),(X,y),(X+s*9,y)],now,v,1.0): ly='vao_phia_chay'; continue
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
            if ng.get('du') is not None and ng['du']<(vao+(.3 if L3 else .05) if vao else 0): ly='du_mong'; continue
            Y=y if vao==0 else cy+d
            if L4 and vao and not sach_lan(san,[(x,y),(x,Y),(x,Y+(9 if Y>y else -9))],now,v,1.0): ly='vao_phia_chay'; continue
            if sach_lan(san,[(x,y),(x,Y),(x1,Y)],now,v,1.5): return cy+d,d,'',False
        return None,0,ly,False
    def dung(san,c,nl,x,y,i0,now,cho=(),tra=None,s_cu=None,giu=None,thu_bit=False,mot=None,ca=False,tg=None):
        cx,cy=duong.tam_px(i0); ex=x-cx; ung=[]
        if not mo(san,cho,i0-15) or not mo(san,cho,i0+15): return None,0,'het_lan'
        for s in(-1,1):
            if not 0<=i0%15+s<15 or not all(mo(san,cho,q+s) for q in(i0-15,i0,i0+15)): continue
            if L4 and not 15.3<=ex*s<20 and not sach_lan(san,[(x,y),(cx+17*s,y),(cx+26*s,y)],now,san.v,1.0): continue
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
        if self.san.luoi.count('2')>14: return goc_that(self,duong_,i0,x,y,v,giu)
        if gio and self.dno.get('tre_viec'): self.dno={**self.dno,'tre_viec':[]}
        dich=self.dang[1]; sach=self.san.sach_diem(x,y,self.now)
        ng['du']=None if sach or self.kq is None or dich not in self.kq.sach else self.kq.du(dich)
        if not hen: return h0(self,duong_,i0,x,y,v,giu)
        k=self.kh
        if k and (self.dang[0]!='noi' or k['o']==i0 and k['tha']-self.now>.12):
            self.kh=None
            try: return h0(self,duong_,i0,x,y,v,giu)
            finally: self.kh=k
        if self.dno.get('ve_noi'): self.dno={**self.dno,'ve_noi':0.0}
        return h0(self,duong_,i0,x,y,v,giu)
    def goc_that(self,*a):
        m=(duong_nc.lan_doc_diem,duong_nc.lan_ngang_diem,duong_nc.diem_dung); duong_nc.lan_doc_diem,duong_nc.lan_ngang_diem,duong_nc.diem_dung=GOC; N._tra_vong=tv0
        try: return h0(self,*a)
        finally:
            duong_nc.lan_doc_diem,duong_nc.lan_ngang_diem,duong_nc.diem_dung=m
            if hen: N._tra_vong=tv
    N._huong_diem=hd
    if 'K' in co and not gio:
        dm0=duong_nc.thong_so
    if hen: N._tra_vong=tv
    if L6: raise SystemExit('dung khep_kin6 cho luat 6')
def chay(a):
    co,ten,lech,dai,pt,gio=a
    if co.startswith('that:'): os.environ['DOI']=co[5:]
    import canh,duong_nc,glob; global GOC
    GOC=(duong_nc.lan_doc_diem,duong_nc.lan_ngang_diem,duong_nc.diem_dung)
    if not co.startswith('that:'): va(co)
    from duong import o_phu,o_,o_cua
    sys.path[:0]=[R+'/cham']; import do_buoc2 as b
    V=[]; TG=[]; BC=Counter(); q0=canh.vong_pro.VongPro.xu_ly; NN=[None]
    def xl(self,s,*k,**kk):
        m=next(z for z in s['nguoi'] if z['minh'])
        if self.xem is False: V.append((s['t'],m['x'],m['y'],s['luoi'],{z[2]*15+z[1] for z in s['bong']},{z[1]*15+z[0] for z in s['tia']},min((abs(n['x2']-m['x'])+abs(n['y2']-m['y']) for n in s['nguoi'] if not n['minh'] and n['song'] and not n['guc'] and not n['nhot']),default=None)))
        LY[0]=None; NN[0]=self.nao; t=time.perf_counter(); r=q0(self,s,*k,**kk); TG.append(time.perf_counter()-t)
        if self.xem is False and self.q and self.nao.dang[0] in('mua','noi','don') and self.q.suat>0:
            q_=self.q; o_=self.nao.dang[1]==__import__('duong').o_cua(m['x'],m['y']); BC['b_'+('dich:' if o_ else 'duong:')+('SPACE' if q_.space else q_.bac or '-')]+=1
        if self.xem is False and V: V[-1]=(*V[-1],self.nao.dang[0] if self.q else None,(LY[0] or 'ngoai:'+str(self.nao.dang[0])) if not getattr(self.nao,'nhe',False) else 'nhe')
        return r
    canh.vong_pro.VongPro.xu_ly=xl; LY=[None]; g0=canh.np_.NaoPro._dnc_ghi
    def gg(self,moi,tren,i0,ly,lang=''):
        LY[0]=('MUON:'+('tren' if tren else 'vao')) if moi is not None else (ly or lang or '?'); return g0(self,moi,tren,i0,ly,lang)
    canh.np_.NaoPro._dnc_ghi=gg
    C=canh.Canh(sorted(glob.glob(R+'/do_dac/ban_ghi/2026*_%s_pro.jsonl.gz'%ten))[0]); ra=[]; gios=[s['gio'] for s in C.S]
    nguyen=float(int(lech+.5)) ; ds=[(z[0],z[0]+lech,z[1]) for z in gio] if isinstance(gio,list) else [(gio,gio+lech)] if gio is not None else [(40+5*k+nguyen,40+5*k+lech) for k in range(27) if 40+5*k+lech<=172]
    for g0_,g,*pt_ in ds:
        pt=pt_[0] if pt_ else a[4]
        g=round(g,3)
        V.clear(); BC.clear(); r=C.chay(g,dai,phim_tre=pt,hat=(int(round(g0_*1000))-int(g*1000))*100)
        if not r: continue
        SK=[]; X=Counter(); X['canh']=1; X['dinh']=int(r.dinh is not None); X['het']=len(r.het_duong); X['qua']=len(r.bong); X['noi']=r.phu_moi[1]; X['noi_moi']=r.phu_moi[0]; X['goc']=r.goc[1]; X['goc_noi']=r.goc[0]; X['sat']=len(r.sat); X['sat35']=sum(z<=.35 for z in r.sat); X['trung']=r.trung
        for _,n,k in r.sk:
            if n in('pro_vong','pro_vong_tha','pro_tha_lech','pro_tha_lech_bo','pro_chen','pro_noi_diem','pro_noi_bam'): SK.append((n,round(_-r.sk[0][0],3),{a_:b_ for a_,b_ in k.items() if a_ not in('nham',)}))
            if n=='pro_vong':
                X['v2']+=k['vi']=='xong' and k['du']==2; X['v_'+str(k['vi'])]+=1; X['v_n']+=1; X['v_bam']+=k.get('tha',0)>=1
        # tung qua cua minh: luc dat may trong vung, luc no may trong vung
        for gi,o in r.bong:
            j=min(bisect.bisect_left(gios,gi),len(gios)-1); S=C.S[j]; P=o_phu(S['luoi'],o[1]*15+o[0],8)[0]; may=[n for n in S['nguoi'] if not(n['minh'] or n['nhot'] or n['guc'] or not n['song'])]
            X['dat_phu']+=sum(o_cua(n['x2'],n['y2']) in P for n in may); X['dat_co']+=any(o_cua(n['x2'],n['y2']) in P for n in may); d=min((abs(n['x2']-o[0]*40-20)+abs(n['y2']-o[1]*40-20) for n in may),default=None)
            if d is not None: X['dat_xa']+=d; X['dat_n']+=1
        for gi,i,o,tuoi,tam in r.no:
            if i<10**6: continue
            j=min(bisect.bisect_left(gios,gi),len(gios)-1); S=C.S[min(j+7,len(C.S)-1)]; P=o_phu(C.S[j]['luoi'],o[1]*15+o[0],min(tam,14))[0]
            h=sum(o_cua(n['x2'],n['y2']) in P for n in S['nguoi'] if not(n['minh'] or n['nhot'] or n['khien'] or n['bat_tu'] or n['guc'])); X['no']+=1; X['no_trung']+=h; X['no_tuoi']+=tuoi
        X.update(trung316(C,r,gios,o_phu))
        for y in r.don:
            if y[0]=='pro_don': X['k_'+str(y[1].get('kieu'))]+=1
        X.update(BC)
        j=0; vu=None
        for i,(t,x,y,lu,bo,ti,xa,vi,ly) in enumerate(V[:-1]):
            dt=min(V[i+1][0]-t,.1)
            if xa is not None: X['xa_s']+=dt; X['xa_px']+=dt*xa; X['gan120']+=dt*(xa<=120)
            X['w_'+str(vi)]+=dt; X['giay']+=dt
            if lu.count('2')>14: continue
            while V[j][0]<=t-.04: j+=1
            ax,ay=abs(x-V[j][1]),abs(y-V[j][2]); mv='yen' if max(ax,ay)<1 else 'ngang' if ax>ay else 'doc'
            if mv!='yen' and vu and mv!=vu: X['doi_truc']+=1
            if mv!='yen': vu=mv
            c,rr,dx,dy=b.vi_tri(x,y); o=rr*15+c
            di=lambda c2,r2:0<=c2<15 and 0<=r2<13 and lu[r2*15+c2]=='0' and r2*15+c2 not in bo
            du=lambda c2,r2:di(c2,r2) and not(o in ti and r2*15+c2 in ti)
            on=bool(b.loai((t,0,x,y,0,0,mv))); X['s']+=dt
            if ((du(c-1,rr) or du(c+1,rr)) if mv=='doc' else du(c,rr+1) if mv=='ngang' else du(c-1,rr) or du(c+1,rr) or du(c,rr+1)): X['mau']+=dt; X['tren']+=dt*on; X['mau_'+mv]+=dt; X['tren_'+mv]+=dt*on; X['R:'+ly]+=0 if on else dt
        ra.append({'co':co,'tran':ten,'lech':lech,'pt':pt,'g':g,'cx':[('DINH',r.dinh)] if r.dinh else [('HET',r.het_duong[:3])] if r.het_duong else [],'SK':SK,'sat':r.sat,'X':{k:round(v,4) for k,v in X.items()}})
    TG.sort()
    if ra: ra[-1]['p99']=1000*TG[int(.99*len(TG))]; ra[-1]['p50']=1000*TG[len(TG)//2]
    return ra
CA={'153220':[(115.05,1),(115.05,2),(114.0,1),(116.5,1)],'152551':[(g,1) for g in (136.0,137.5,138.5,147.5,149.0,150.0)],'152905':[(g,1) for g in (92.0,93.0,94.0,95.0)],
 '125856':[(g,1) for g in (53.5,54.5,55.5,88.0,89.0,90.0,142.5,143.5,145.0)],'060434':[(g,p) for g in (139.0,140.5,141.5) for p in (1,2)],'060749':[(g,p) for g in (150.0,151.0,152.0,153.0) for p in (1,2,3)]}
if __name__=="__main__":
    ap=argparse.ArgumentParser(); ap.add_argument('co'); ap.add_argument('tran'); ap.add_argument('--lech',default='0'); ap.add_argument('--dai',type=float,default=5); ap.add_argument('--pt',default='1'); ap.add_argument('--gio'); ap.add_argument('--ra',required=True); ap.add_argument('--luong',type=int,default=6); ap.add_argument('--ten'); a=ap.parse_args(); a.ra=os.path.join(T0,a.ra)
    from multiprocessing import get_context
    CO=json.load(open(os.path.join(T0,a.co))) if a.co.endswith('.json') else a.co.split(',')
    V=[(c,t,float(l),a.dai,int(p),float(g) if g else None) for l in a.lech.split(',') for c in CO for t in a.tran.split(',') for p in a.pt.split(',') for g in (a.gio.split(',') if a.gio and a.gio!='ca' else [None])]
    if a.gio=='ca': V=[(c,t,float(l),a.dai,1,CA[t]) for l in a.lech.split(',') for c in CO for t in CA]
    V=V; t0=time.time()
    a.luong=min(a.luong,2)      # nguoi dung 22/12: tran 50 % CPU, toi da 2 tien trinh, goi bang nice -n 15
    xong=set()
    if os.path.exists(a.ra):
        for l in open(a.ra):
            z=json.loads(l); xong.add((z['co'],z['tran'],z['lech'],z['pt'])) if 'p99' in z and not a.gio else None
    V=[v for v in V if (v[0],v[1],v[2],v[4]) not in xong]; print('con %d luot'%len(V),flush=True)
    with get_context('spawn').Pool(a.luong,maxtasksperchild=1) as p, open(a.ra,'a') as f:
        for r in p.imap_unordered(chay,V,chunksize=1):
            for z in r: f.write(json.dumps(z)+'\n')
            f.flush()
    print('%.0f s'%(time.time()-t0))
