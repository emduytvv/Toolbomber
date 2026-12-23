exec(open("/private/tmp/claude-501/s/072625228524/scratchpad/soi3/s/t2.py").read().split('print("A.')[0])
import mo_phong as mp, random, collections, time
from ray import DO
rd=random.Random(11); C=collections.Counter(); vd=collections.defaultdict(list); tg=[]
def san(k):
    tuong=[i for i in range(NO) if rd.random()<rd.choice((.05,.15))]; bom=[i for i in range(NO) if i not in tuong and rd.random()<.04]
    lua=[]; luoi="".join("1" if i in tuong else "0" for i in range(NO))
    for b in bom+[rd.randrange(NO) for _ in range(3)]:
        t=rd.uniform(-.3,1.2) if b not in bom else rd.uniform(.0,1.5)
        lua.append((b,t,t+.65))
        for dc,dr in VEC:
            for q in range(1,6):
                c,r=b%COT+dc*q,b//COT+dr*q
                if not(0<=c<COT and 0<=r<HANG) or luoi[r*COT+c]!="0": break
                lua.append((r*COT+c,t,t+.65))
    K=[[] for _ in range(NO)]
    for o,a,b in lua: K[o].append((a,b))
    return luoi,set(bom),[ray._gop(k) for k in K]
def that(x,y,luoi,bom,K,giu,h,tre,n,no=True):
    """than that: tre khung theo giu roi h; bom no thi mat"""
    B=mp.Than(x,y); B.cu=set(bom); B.bom(set(bom)); lon=0
    for k in range(1,n+1):
        t=k*mp.KHUNG; b={i for i in bom if not(K[i] and K[i][0][0]<=t-mp.KHUNG)}; B.bom(b); B.di(giu if k<=tre else h,V*mp.KHUNG,luoi,b)
        lon=max(lon,chong(B.x,B.y,[i for i in o_than(B.x,B.y) if any(a<=t<=e for a,e in K[i])]))
    return lon,B.x,B.y
for it in range(6000):
    luoi,bom,K=san(it); m=Mang([c=="0" for c in luoi],bom,K,0.,V,(),luoi); L=[n for n in range(ray._D,ray.TONG) if m.co(n)==1]
    if not L: continue
    x,y=VT[rd.choice(L)]; giu=rd.choice((0,1,2,3,None)); h=rd.choice((0,1,2,3))
    if giu is not None:   # dang chay that: lui lai 0..20 px theo giu neu duoc
        q=rd.uniform(0,20); x2,y2=x-VEC[giu][0]*q,y-VEC[giu][1]*q
        if 20<=x2<=580 and 20<=y2<=500 and not any(m.vat[i] for i in o_vung(x2-19.9,y2-19.9,x2+19.9,y2+19.9)): x,y=x2,y2
    if chong(x,y,[i for i in o_than(x,y) if any(a<=0<=e for a,e in K[i])])>=316: continue
    C["canh"]+=1
    a=time.process_time(); z=m.thoat(x,y,giu,None); tg.append(time.process_time()-a)
    VC={g:m.vet_chong(x,y,giu,g) for g in (None,0,1,2,3)}
    if z is None:
        C["thoat HET"]+=1
        w=[m.tim(None,x,y,giu,bac=b,quay=True) for b in (0,1,2)]
        if any(w): C["  HET ma tim khong tran CO"]+=1; vd["het"].append(it)
    elif z is DO:
        C["thoat DO"]+=1
    else:
        C["thoat CO"]+=1
        if min(VC.values())>=316: C["  CO ma moi phim (28,5 ms + 1 nhip) deu >=316"]+=1; len(vd["co"])<4 and vd["co"].append((round(x),round(y),giu,"cho",round(z.cho,3),"du",round(z.du,3),"bac",z.bac,{g:round(v) for g,v in VC.items()}))
        g0=z.d[0].h if z.cho<=ray.DOI_KE else None
        if z.d and z.cho>ray.DOI_KE and giu is not None: 
            C["  CO va phai doi ngay luc dang chay"]+=1
            l=max(that(x,y,luoi,bom,K,giu,None,tr,6)[0] for tr in (0,1,2,3))
            if l>=316: C["    nha phim thi troi vao tia"]+=1
    # phim_song
    s=m.phim_song(x,y,giu,h); C["phim_song %s"%(s if s in(True,False) else "DO")]+=1
    l=max(that(x,y,luoi,bom,K,giu,h,tr,4)[0] for tr in (0,1,2,3))
    if s is True and l>=316: C["  phim_song True ma than that >=316 (4 khung)"]+=1; len(vd["ps"])<4 and vd["ps"].append((it,round(x,1),round(y,1),giu,h,round(l),round(m.vet_chong(x,y,giu,h))))
    # vet_chong vs that
    for g in (None,0,1,2,3):
        l=max(that(x,y,luoi,bom,K,giu,g,tr,min(6,tr+4))[0] for tr in ((0,1,3) if giu is not None else (0,)));  C["vet_chong so"]+=1
        if l>=316 and VC[g]<316: C["  vet_chong <316 ma that >=316"]+=1; len(vd["vc"])<5 and vd["vc"].append((it,round(x,1),round(y,1),giu,g,round(l),round(VC[g])))
for k,v in C.items(): print(k,v)
for k,v in vd.items(): print(k,v[:5])
tg.sort(); print("thoat ms p50 %.2f p99 %.2f max %.2f"%tuple(1000*tg[min(int(p*len(tg)),len(tg)-1)] for p in(.5,.99,1)))
