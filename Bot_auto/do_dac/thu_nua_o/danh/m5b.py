from m1 import *
from hh import *
import json
K=json.load(open(R+'/nao_pro/thong_so_pro.json'))['kep']
def kep(q,w):
    a=0
    qs=K['q'];ws=K['w']
    def ix(l,v):
        if v<=l[0]: return 0,0,0.
        if v>=l[-1]: return len(l)-1,len(l)-1,0.
        i=bisect.bisect_right(l,v)-1; return i,i+1,(v-l[i])/(l[i+1]-l[i])
    i,i2,f=ix(qs,q); j,j2,g=ix(ws,w); p=K['p']
    return (1-f)*((1-g)*p[i][j]+g*p[i][j2])+f*((1-g)*p[i2][j]+g*p[i2][j2])
def ke(i):
    c,r=i%15,i//15
    if c<14: yield i+1,1,0
    if c>0: yield i-1,-1,0
    if r<12: yield i+15,0,1
    if r>0: yield i-15,0,-1
def thoat(lu,bo,x,y,v,vung):
    i0,dx,dy=vt(x,y)
    if i0 not in vung: return 0.
    lop=[i0];th={i0};k=0
    while lop:
        k+=1;n=[]
        for i in lop:
            for j,_,_ in ke(i):
                if j in th or lu[j]!='0' or j in bo: continue
                if j not in vung: return max(k*40-12,8)/v     # ~ tam o -> qua ranh o + 1/3 than
                th.add(j);n.append(j)
        lop=n
    return 3.
def mot(ten):
    d=pickle.load(open(glob.glob('c/*_%s.pk'%ten)[0],'rb')); M=d['M'];T=[m[0] for m in M];Lt=[z[0] for z in d['L']]
    mat={};dau={}
    for m in M:
        for b in m[4]: mat[b[0]]=m[0]; dau.setdefault(b[0],m[0])
    C=Counter(); dip={}; nx=0; ck=[]
    minh={b for b in ()}
    dat=[(e['t'],e['o']) for e in d['SK'] if e['sk']=='dat']
    cua=set()
    for i,t in dau.items():
        pass
    o_cua={}
    for m in M:
        for b in m[4]: o_cua.setdefault(b[0],b[2]*15+b[1])
    for i,t in dau.items():
        if any(0<=t-a<.3 and o==o_cua[i] for a,o in dat): cua.add(i)
    for idx,m in enumerate(M):
        t=m[0]
        if t<nx: continue
        nx=t+.1; me=m[2]
        if not me or not me[3] or me[4] or me[5]: continue
        lu=d['L'][bisect.bisect_right(Lt,t)-1][1]
        if lu.count('2')>14: continue
        C['nhip']+=1; o,dx,dy=vt(*me[:2]); v=toc(me[8]); suc=min(me[7] or 8,14); bo={b[2]*15+b[1]:b[0] for b in m[4]}
        td=lambda j:0<=j<195 and lu[j]=='0' and j not in bo
        # khoi goc
        c,r=o%15,o//15; goc=[s for s in(-1,1) if 0<=c+s<15 and r<12 and td(o+s) and td(o+15) and td(o+15+s)]
        co=bool(goc); C['co khoi 2x2 duoi']+=co
        lan=(c<14 and td(o+1)) or (c>0 and td(o-1)); C['co lan cot']+=lan
        dich=[e for e in m[3] if e[3] and not(e[4] or e[5] or e[6] or e[7])]
        # ---- BDK tai o nay
        cho=o not in bo and o not in m[5] and lu[o]=='0'
        # khong co dot tia nao toi khoi trong 0,5 s
        j2=bisect.bisect_right(T,t+.45); 
        tl=set()
        for z in M[idx:j2:4]: tl|=z[5]
        if cho and dich and not(tl&{o}):
            R_=phu_nho(lu,o,suc)[0]
            # giua o: phai ra 37 px (goc duoi) neu khoi trong, khong thi ra han o ke khong thuoc tia (tu san o)
            q=thoat(lu,set(bo),*me[:2],v,R_)
            ra_g=min(37/v if co else 9, (q+20/v) if q<3 else 9)
            ra_n=20/v if (co or lan and r<12) else 9     # tu goc / duong cot xuong 20 px: can khoi 2x2
            ra_n=12/v if co else 9
            # tu cho DANG dung that: px toi diem an toan gan nhat (co bien) trong khoi duoi
            ra_t=9
            if co:
                for s_ in goc: ra_t=min(ra_t,(max(0,19-dx*s_)+max(0,18-dy))/v)
            ra_t=min(ra_t,ra_g if not co else 9, (q+20/v) if q<3 else 9)
            kq_={}
            for ten_,ra in(('giua',ra_g),('that',ra_t),('goc',ra_n)):
                if ra>1: kq_[ten_]=(0,0,9); continue
                kich=max(ra,.12); no=kich+.15; w=no-.07; P=1; that=0
                k=min(bisect.bisect_right(T,t+no),len(M)-1); vtm={e[0]:e for e in M[k][3]}
                for e in dich:
                    if nua_o.chong(e[1],e[2],R_)<100: continue
                    qq=thoat(lu,set(bo),e[1],e[2],toc(e[8]),R_); P*=1-kep(qq,w)
                    z=vtm.get(e[0]); that|=bool(z and nua_o.chong(z[1],z[2],R_)>=316)
                kq_[ten_]=(1-P,that,kich)
            C['bdk n']+=1
            kq_['hon']=max(kq_['goc'],kq_['giua'],key=lambda z:z[0])
            for ten_,z in kq_.items():
                C['bdk tb P*1000 '+ten_]+=int(z[0]*1000)
                for g in(.5,.6,.7):
                    if z[0]>=g:
                        C['bdk %s P>=%.1f'%(ten_,g)]+=1
                        if t-dip.get((ten_,g),-9)>1.0: C['bdk %s P>=%.1f DIP'%(ten_,g)]+=1
                        dip[(ten_,g)]=t
        # ---- PHI TIEU: bom minh cung hang / cot, cach 2-5 o, thay thang, con >= .45 s
        for h,(a,b) in enumerate(((1,0),(-1,0),(0,1),(0,-1))):
            for k in range(1,7):
                x,y=c+a*k,r+b*k; j=y*15+x
                if not(0<=x<15 and 0<=y<13) or lu[j]!='0': break
                if j in bo:
                    i=bo[j]
                    if i in cua and k>=2 and mat[i]-t>.45:
                        C['tieu co bom minh thang hang/cot (nhip)']+=1
                        ids=[i];V=set(phu_nho(lu,j,suc)[0]); doi=True
                        while doi:
                            doi=False
                            for oo,ii in bo.items():
                                if ii not in ids and oo in V: ids.append(ii);doi=True; V|=phu_nho(lu,oo,next(min(q[5] or 2,14) for q in m[4] if q[0]==ii))[0]
                        tn=.1+.045*k+.06; P=1
                        for e in dich:
                            if nua_o.chong(e[1],e[2],V)<100: continue
                            P*=1-kep(thoat(lu,set(bo),e[1],e[2],toc(e[8]),V),tn-.02)
                        P=1-P
                        cy=r*40+20;cx=c*40+20
                        def antoan(px,py): return not nua_o.dinh(px,py,V|m[5],0)
                        if h<2: G=antoan(cx,cy+12) and r<12 and td(o+15)
                        else: G=any(antoan(cx+19.4*s,cy) and 0<=c+s<15 and td(o+s) for s in(-1,1))
                        A=antoan(cx,cy)
                        C['tieu dung nua o ko dinh (moi P)']+=G; C['tieu dung giua ko dinh (moi P)']+=A; C['tieu P>=.3']+=P>=.3
                        if P>=.6: C['tieu P>=.6']+=1; C['tieu P>=.6 dung yen nua o ko dinh']+=G; C['tieu P>=.6 dung giua ko dinh']+=A; C['tieu P>=.6 cho dang dung ko dinh']+=antoan(*me[:2])
                    break
    return ten,C
if __name__=='__main__':
    from multiprocessing import Pool
    for nh in (NEN,L21):
        S=Counter()
        for t,C in Pool(3).map(mot,nh): S+=C
        print('==',nh)
        for k in sorted(S): print('  %-46s %6d  %.1f%%'%(k,S[k],100*S[k]/S['nhip']))
