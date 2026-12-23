import sys; sys.argv0=0
exec(open("/private/tmp/claude-501/s/072625228524/scratchpad/soi3/s/fz_t.py").read().split('if __name__')[0])
import collections
SNAP=[]
def canh2(seed):
    """bom xuat hien DAN, ngoi 2,975 s, no lay; luoi thung cot kieu map; tra ve luoi, s, [(o, hien, no)]"""
    rd=random.Random(seed); p=rd.choice((.05,.12,.2)); luoi="".join(rd.choice("12") if rd.random()<p else "0" for _ in range(NO)); tr=[i for i in range(NO) if luoi[i]=="0"]
    s=rd.choice(tr); B=[]; t=-2.6
    while t<4.5:
        t+=rd.expovariate(rd.choice((2.5,4,6))); B.append((rd.choice([i for i in tr if i!=s or t>.5]),t))
    d=[(0,rd.choice(tr))]; t=0
    while t<5: t+=rd.choice((.1,.3,.8,1.5)); d.append((t,rd.choice(tr)))
    return luoi,s,B,d
def phu(luoi,o,tam=6):
    L=[(o,0)]
    for dc,dr in VEC:
        for k in range(1,tam+1):
            c,r=o%COT+dc*k,o//COT+dr*k
            if not(0<=c<COT and 0<=r<HANG) or luoi[r*COT+c]!="0":break
            L.append((r*COT+c,k))
    return L
VOT=.0
def cham(luoi,o,tam=6):
    ra=[]
    for dc,dr in VEC:
        for k in range(1,tam+1):
            c,r=o%COT+dc*k,o//COT+dr*k
            if not(0<=c<COT and 0<=r<HANG):break
            if luoi[r*COT+c]!='0':
                if luoi[r*COT+c]=='2': ra.append(r*COT+c)
                break
    return ra
def chay2(seed,dai=5.,kmax=3,bd=0.,kt=0.,toc=1.0,vet=False,ne=True,dat=False,tung=1):
    luoi,s,BB,dich=canh2(seed); LU=list(luoi); VO=[]; rd=random.Random(seed+7); B=mp.Than(s%COT*40+20.,s//COT*40+20.); th=TheoRay();la=lai_ray.LaiRay(); hl=giu=None;dq=[];t=tn=0.;hits=[];D=[];L=[]; con=[];qi=0;tia=[]; P={}
    f=lambda o:phu(luoi,o)
    while t<dai:
        t+=mp.KHUNG
        while qi<len(BB) and BB[qi][1]<=t:
            o,a=BB[qi];qi+=1
            c,r=o%COT*40+20,o//COT*40+20
            if any(z[0]==o for z in con) or (ne and abs(c-B.x)+abs(r-B.y)<90): continue      # khong tha sat than (bay kin la chuyen khac)
            con.append([o,a+2.975])
        # no lay
        no={z[0]:z[1] for z in con}
        for o in sorted(no,key=no.get):
            for q,_ in f(o):
                if q in no and no[q]>no[o]: no[q]=no[o]
        for z in list(con):
            if no[z[0]]<=t:
                con.remove(z)
                VO+=[(no[z[0]]+VOT,q) for q in cham(luoi,z[0])]
                for q,k in f(z[0]): tia.append((q,no[z[0]]+.033*max(k-1,0),no[z[0]]+.033*max(k-1,0)+.55))
        tia=[z for z in tia if z[2]>t]
        if any(a<=t for a,q in VO):
            for a,q in VO:
                if a<=t: LU[q]='0'
            VO=[z for z in VO if z[0]>t]; luoi=''.join(LU)
        while dq and dq[0][0]<=0: hl=dq.pop(0)[1]
        for z in dq: z[0]-=1
        bom={z[0] for z in con}; B.bom(bom); B.di(hl,V*mp.KHUNG,luoi,bom); S=chong(B.x,B.y,{o for o,a,b in tia if a<=t<=b})
        if S>=316: hits.append((round(t,3),round(B.x,1),round(B.y,1),round(S),th.ly))
        if t<tn:
            if vet: L.append((round(t,3),hl,round(B.x,1),round(B.y,1),round(S)))
            continue
        tn=t+rd.uniform(.007,.013); o=[d for a,d in dich if a<=t][-1]; kh=[[] for _ in range(NO)]
        for q,a,b in tia: kh[q].append((a-bd,b+kt))
        for z,a in no.items():
            if z in bom:
                for q,k in f(z): kh[q].append((a+.033*max(k-1,0)-bd,a+.033*max(k-1,0)+.55+kt))
        kh=[ray._gop(k) for k in kh]
        m=Mang([c=="0" for c in luoi],bom,kh,t,V*toc,{q for q in o_khung(B.x,B.y) if q in bom and q in B.duoi},luoi); r=th.nhip(m,B.x,B.y,giu,o,**(dict(dat=True) if dat else {})); h=la.nhip(r,B.x,B.y,giu,t,V*toc)
        SNAP.append((t,m,r,B.x,B.y,giu,h,th.ly,getattr(th,'tt',''),getattr(th,'vi',''),S))
        D.append((t,th.ly,r.bac if r else None,bool(r and (r.bi or r.cuu)),r is None,h))
        if vet: L.append((round(t,3),hl,round(B.x,1),round(B.y,1),round(S),th.ly,"bac",r and r.bac,"song",r and r.song,"phim",h,"doi",r and r.doi,"lui",r and r.lui,"k",r and r.k, getattr(th,"vi",""),r and r.d[r.k:r.k+4]))
        if h!=giu:
            PG=giu;giu=h;k=0;u=rd.random()
            for k,p in mp.TRE:
                u-=p
                if u<0:break
            k=min(k,kmax) if PG is not None else rd.choice((5,5,6)); dq=[z for z in dq if z[0]<k]+[[k,h]]
    return hits,D,L
if __name__=="__main__":
    a,b=int(sys.argv[1]),int(sys.argv[2]); kw=eval("dict(%s)"%(sys.argv[3] if len(sys.argv)>3 else "")); R=[];C=collections.Counter()
    for s in range(a,b):
        SNAP.clear(); h,D,_=chay2(s,**kw); C["canh"]+=1; C["nhip"]+=len(D); C["none"]+=sum(d[5] is None for d in D); C["t_none"]+=sum(d[4] for d in D); C["nhip_bi"]+=sum(d[3] for d in D)
        dot=[]
        for z in h:
            if not dot or z[0]-dot[-1][-1][0]>.1: dot.append([z])
            else: dot[-1].append(z)
        for q in dot:
            t0=q[0][0]; tr=[d for d in D if t0-.3<=d[0]<=t0+1e-6]; bi=any(d[3] or d[4] for d in tr); C["dinh_bi" if bi else "dinh_KHONG_bi"]+=1; R.append((s,bi,q[0],len(q),max(z[3] for z in q),collections.Counter((d[1],d[2]) for d in tr).most_common(4)))
    print(kw,dict(C))
    for r in R:
        if not r[1]: print(r)
