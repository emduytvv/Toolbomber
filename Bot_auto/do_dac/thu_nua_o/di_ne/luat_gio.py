"""M2: luat moi (gio than + du) tren tung nhip nao bo nua o; doi chieu tia THAT bang quy dao dich sang lan"""
import pickle,sys,bisect
from collections import Counter,defaultdict
sys.path[:0]=['/Users/duy/Toolbomber/Bot_auto/cham','/Users/duy/Toolbomber/Bot_auto/do_dac']
OUT='/private/tmp/claude-501/s/072625228524/scratchpad/viec_a/'
def A(x,y,o):
    a,b=o%15*40,o//15*40; ox=min(x+16,a+40)-max(x-16,a); oy=min(y+19,b+40)-max(y+4,b); return ox*oy if ox>0 and oy>0 else 0
def chong(x,y,ds): return sum(A(x,y,q) for q in ds)
def lam(ten):
    N,TT,_=pickle.load(open(OUT+ten+'.pkl','rb')); tt=[z[0] for z in TT]
    import do_buoc2 as b, bang_diem as bd
    vet,_,_=b.doc(bd.file_(ten)); T=[z[0] for z in N]; TV=[z[0] for z in vet]
    X=Counter(); ca=defaultdict(list); H=Counter()
    cu=None; giu_n=[]
    for t,n in N:
        if 'xy' in n: cu=n
        giu_n.append(n if 'xy' in n else cu)
    def that(p,k,lan,goc_lat,v):
        """dich quy dao that sang lan (truc lech = goc_lat) trong 0,35 s; -> px2 lon nhat voi tia that. Neu that doi truc thi dung o cho re"""
        t0=p[0]; m0=0; late=abs(goc_lat-(p[2] if lan=='doc' else p[3]))/max(v,60.); lat0=p[2] if lan=='doc' else p[3]; mx=mg=0
        j=bisect.bisect_left(TV,t0); doc_=p[3] if lan=='doc' else p[2]; het=False; giam=False
        a=bisect.bisect_left(tt,t0); e=bisect.bisect_right(tt,t0+.35)
        for q in range(a,e):
            tq=tt[q]; u=tq-t0
            lat=lat0+(goc_lat-lat0)*min(1,u/late) if late>0 else goc_lat
            w=max(0,bisect.bisect_right(TV,t0+max(0,u-late))-1); z=vet[w]
            nd=z[3] if lan=='doc' else z[2]; la=z[2] if lan=='doc' else z[3]
            if abs(la-lat0)>14: break                     # that da sang truc kia: het quang
            x,y=(lat,nd) if lan=='doc' else (nd,lat)
            if TT[q][1]: 
                mx=max(mx,chong(x,y,TT[q][1]))
            if TT[q][4]: mg=max(mg,chong(TT[q][4][0],TT[q][4][1],TT[q][1]))
        return mx,mg
    for p,q in zip(vet,vet[1:]):
        dt=min(q[0]-p[0],.1)
        if p[5]>14: continue
        L_,R_,D_=p[8]; mv=p[6]
        if not ((L_ or R_) if mv=='doc' else D_ if mv=='ngang' else (L_ or R_ or D_)): continue
        n=giu_n[max(0,bisect.bisect_right(T,p[0]+1e-6)-1)]; X['mau']+=dt; X['tren']+=dt*bool(b.loai(p))
        if n is None: continue
        muon=n.get('r') is not None; ly=n.get('ly','') or ('ngoai:'+str(n['viec']) if not n.get('goi') else '?')
        if muon: X['muon']+=dt; continue
        X['bo:'+ly]+=dt
        if n['viec'] in('khoan','cham','dinh','nhay','nem','da','day','ra_kip',None): X['KQ loai viec']+=dt; continue
        # duong
        i0=n['i0']; o=[i0]+[z[0] for z in n['duong']]; o=[o[0]]+[y for x,y in zip(o,o[1:]) if x!=y]; x,y=n['xy']; v=max(n['v'],60.); mo=n['mo']; kho=n['kho']; cx,cy=i0%15*40+20,i0//15*40+20
        k=n['kh']; tre=0.
        # --- hen noi: chi can khi het gio
        dm=0.053
        if k:
            _,tha,no,kk,K,oo,g=k
            d_=next((z[1] for z in n['duong'] if z[0]==oo),None)
            if oo==i0: slack=9 if tha>0.0 else 0     # da o trong o noi: dung khe, bom van roi o nay
            elif d_ is not None: slack=tha-(d_-15/v)
            else:
                e=o[-1]; slack=tha-(n['duong'][-1][1]+(abs(e%15-oo%15)+abs(e//15-oo//15))*40/v-15/v)
            if slack<dm+.03: X['KQ:'+ly+' > hen noi het gio, di giua']+=dt; continue
            if oo==i0 and kk==0 and tha<.12: X['KQ:'+ly+' > dang bam qua']+=dt; continue
        # --- chon lan
        if len(o)<2: truc='yen'; opts=[('doc',cx+17*s) for s in(-1,1) if 0<=i0%15+s<15 and i0+s in mo]
        elif abs(o[1]-o[0])==15: truc='doc'; opts=[('doc',cx+17*s) for s in(-1,1) if 0<=i0%15+s<15 and i0+s in mo and o[1]+s in mo and o[1] in mo]
        else: truc='ngang'; opts=[('ngang',cy+8.5)] if i0+15 in mo and o[1]+15 in mo and o[1] in mo else []
        if not opts: X['KQ:'+ly+' > vat can that']+=dt; continue
        # du cua duong
        du=n['du']; 
        tot=None
        for lan,g in opts:
            lat=x if lan=='doc' else y; vao=abs(g-lat)/v
            if not n['sach'] and du is not None and du<vao+.03: ly2='du mong'; tot=tot or (9,ly2); continue
            # gio than: toi lan roi chay
            xau=0
            nd=y if lan=='doc' else x; sg=0 if truc=='yen' else (1 if o[1]>o[0] else -1); L=40*sum(1 for a_,b_ in zip(o,o[1:]) if b_-a_==o[1]-o[0]) if len(o)>1 else 0
            het=min(1.0,vao+L/v+.05) if L else .3
            u=0.
            while u<=het:
                la=lat+(g-lat)*min(1,u/vao) if vao>0 else g; ndd=nd+sg*min(L,max(0,u-vao)*v)
                for lech in(-2,2) :
                    X_,Y_=(la+lech,ndd) if lan=='doc' else (ndd,la+lech*.75)
                    ds=[q_ for q_,ks in kho.items() if any(a_-.0<=u<=b_ for a_,b_ in ks)]
                    if ds: xau=max(xau,chong(X_,Y_,ds))
                if xau>=316: break
                u+=.01
            z=(0,g,lan,xau) if xau<316 else (5,'tia dung gio')
            if tot is None or z[0]<tot[0] or z[0]==0 and tot[0]==0 and abs(g-lat)<abs(tot[1]-lat): tot=z
        if tot[0]: X['KQ:'+ly+' > '+tot[1]]+=dt; continue
        X['KQ:'+ly+' > DI NUA O']+=dt; X['DI']+=dt
        mx,mg=that(p,k,tot[2],tot[1],v)
        if mx>=316: H[ly]+=1; ca[ly].append((round(p[1],2),i0,tot[2],round(mx),round(mg),n['viec'],n['sach'],None if du is None else round(du,2)))
        X['DI that dinh']+=dt*(mx>=316); X['DI that giua dinh']+=dt*(mg>=316)
    return ten,X,H,dict(ca)
if __name__=='__main__':
    from multiprocessing import Pool
    for lo in sys.argv[1:]:
        X=Counter();H=Counter();C=[]
        for t,a,b_,c in Pool(3).map(lam,lo.split(',')): X.update(a);H.update(b_);C.append((t,c))
        m=X['mau']; print('=====',lo,'mau %.1f tren %.1f%% muon %.1f%% | luat moi them %.1f%% -> muon %.1f%%'%(m,100*X['tren']/m,100*X['muon']/m,100*X['DI']/m,100*(X['muon']+X['DI'])/m))
        for k,w in sorted(X.items()): 
            if k[:2] in('bo','KQ','DI') and w>.8: print('  %-58s %6.1f s %5.1f%%'%(k,w,100*w/m))
        G=Counter()
        for k,w in X.items():
            if k[:3]=='KQ:': G[k.split(' > ')[1]]+=w
        print('  GOP',[(k,round(w,1),'%.1f%%'%(100*w/m)) for k,w in G.most_common()],'loai viec',round(X['KQ loai viec'],1))
        print('  nhip dinh neu dich quy dao:',dict(H))
        for t,c in C:
            for ly,ds in c.items(): 
                r=[];l=-9
                for d in ds:
                    if d[0]-l>.3: r.append(d)
                    l=d[0]
                print('    ',t,ly,len(r),'ca:',r[:5])
