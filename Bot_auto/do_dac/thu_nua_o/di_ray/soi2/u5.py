src=open("/private/tmp/claude-501/s/072625228524/scratchpad/soi2/s/u2.py").read().split("for it in range(6000)")[0]; exec(src)
rd=random.Random(77); D=[]
for it in range(2500):
    luoi,bom,K=san(it)
    # (1) du khong don dieu
    m=Mang([c=="0" for c in luoi],bom,K,0.,V,(),luoi); L=[n for n in range(ray._D,ray._G) if m.co(n)==1]
    if not L: continue
    x,y=VT[rd.choice(L)]; giu=rd.choice((0,1,2,3,None)); z=m.thoat(x,y,giu,None)
    if z:
        C["thoat"]+=1; hong=next((k*.01 for k in range(0,int(z.du*100)+1) if not m.kiem(z,x,y,tre=k*.01,giu=giu)[0]),None)
        if hong is not None and hong<z.du-.011:
            C["du bao lon hon that"]+=1; D.append((round(z.du,3),hong))
            if hong<.15<=z.du: C["  du >= 0,15 ma tre < 0,15 da hong"]+=1
            if hong<.04<=z.du: C["  du >= 0,04 ma tre < 0,04 da hong"]+=1
    # (2) mien: than dang de bom vua hien
    b0=XEP[rd.choice(L)]; 
    if luoi[b0]!="0": continue
    c,r=b0%COT*40+20,b0//COT*40+20; x=c+rd.choice((-17,0,17,23,-23)); y=r+rd.choice((8.5,0,-20,-31.5,12))
    if not(20<=x<=580 and 20<=y<=500) or any(luoi[i]!="0" or i in bom for i in o_vung(x-19.9,y-19.9,x+19.9,y+19.9) if i!=b0) or b0 not in o_khung(x,y): continue
    b2=set(bom)|{b0}; m=Mang([q=="0" for q in luoi],b2,K,0.,V,{b0},luoi); C["mien"]+=1
    if chong(x,y,[i for i in o_than(x,y) if any(a<=0<=e for a,e in K[i])])>=316: continue
    for giu in (None,0,1,2,3):
        for g in (None,0,1,2,3):
            VC=m.vet_chong(x,y,giu,g); l=0
            for tr in ((0,1,3) if giu is not None else (0,)):
                B=mp.Than(x,y); B.bom(b2)
                for k in range(1,min(6,tr+4)+1):
                    t=k*mp.KHUNG; b={i for i in b2 if not(K[i] and K[i][0][0]<=t-mp.KHUNG)}; B.bom(b); B.di(giu if k<=tr else g,V*mp.KHUNG,luoi,b); l=max(l,chong(B.x,B.y,[i for i in o_than(B.x,B.y) if any(a<=t<=e for a,e in K[i])]))
            C["mien vet_chong so"]+=1
            if l>=316>VC: C["  mien: vet_chong bo sot"]+=1; len(vd["mien"])<5 and vd["mien"].append((it,round(x),round(y),b0%15,b0//15,giu,g,round(l),round(VC)))
# (3) khan: chay thang lech lan
for it in range(4000):
    luoi,bom,K=san(it+9000); m=Mang([c=="0" for c in luoi],bom,K,0.,V,(),luoi); i=rd.randrange(NO)
    if m.vat[i]: continue
    x,y=i%COT*40+20+rd.uniform(-12,12),i//COT*40+20+rd.uniform(-12,12)
    if not(20<=x<=580 and 20<=y<=500) or any(m.vat[q] for q in o_vung(x-19.9,y-19.9,x+19.9,y+19.9)) : continue
    for n,diem,h,gia,ng in m._khan(x,y,None):
        h0=ray._huong(*diem[:2]); dai=abs(diem[1][0]-x)+abs(diem[1][1]-y); B=mp.Than(x,y); B.cu=set(bom); B.bom(set(bom)); B.di(h0,min(dai,20-((x-i%COT*40-20)*VEC[h0][0]+(y-i//COT*40-20)*VEC[h0][1])),luoi,bom); 
        con=dai-abs(B.x-x)-abs(B.y-y); B.di(h0,con,luoi,bom); C["khan"]+=1; tre=(abs(diem[1][0]-B.x) if h0<2 else abs(diem[1][1]-B.y)); 
        if tre>2: C["  khan bi keo: toi tre"]+=1; vd["khan"].append(round(1000*tre/V))
for k,v in C.items(): print(k,v)
print("du bao / that:",sorted(D)[-6:]); print("mien",vd["mien"]); print("khan tre ms max",max(vd["khan"] or [0]))
