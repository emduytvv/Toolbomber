import sys,random,pickle,collections
W="/private/tmp/claude-501/s/072625228524/scratchpad/soi3/truoc/Bot_auto/"
sys.path[:0]=[W+"nao_pro",W+"do_dac/thu_nua_o/di_ray"]; sys.dont_write_bytecode=True
import ray,lai_ray,mo_phong as mp
from ray import *
V=333.8
def canh(seed):
    """san ngau nhien: tuong o le (nhu map), thung, chuoi bom no lien tiep; lich biet TRUOC het"""
    rd=random.Random(seed); luoi=["0"]*NO
    for r in range(HANG):
        for c in range(COT):
            if rd.random()<rd.choice((.05,.12)): luoi[r*COT+c]=rd.choice("12")
    s=rd.choice([i for i in range(NO) if luoi[i]=="0"]); lua=[];bom=[]
    for k in range(rd.randint(3,9)):
        o=rd.choice([i for i in range(NO) if luoi[i]=="0" and i!=s]); t=rd.uniform(.35,2.6); bom.append((o,t))
    ra={}
    def phu(o):
        L=[(o,0)]
        for dc,dr in VEC:
            for k in range(1,7):
                c,r=o%COT+dc*k,o//COT+dr*k
                if not(0<=c<COT and 0<=r<HANG) or luoi[r*COT+c]!="0":break
                L.append((r*COT+c,k))
        return L
    no=dict(bom); 
    for o in sorted(no,key=no.get):
        for q,_ in phu(o):
            if q in no: no[q]=min(no[q],no[o])
    for o,t in no.items():
        for q,k in phu(o): lua.append((q,t+.033*max(k-1,0),t+.033*max(k-1,0)+.55))
    dich=[(0,rd.choice([i for i in range(NO) if luoi[i]=="0"]))]; t=0
    while t<3: t+=rd.choice((.1,.3,.8,1.5)); dich.append((t,rd.choice([i for i in range(NO) if luoi[i]=="0"])))
    return "".join(luoi),s,no,lua,dich
def chay(seed,tre=True,dai=3.0,kmax=3,vet=False,dich0=False,bd=.116,kt=.03,tranh=False):
    luoi,s,no,lua,dich=canh(seed); rd=random.Random(seed+7); x,y=s%COT*40+20.,s//COT*40+20.; B=mp.Than(x,y); th=TheoRay();la=lai_ray.LaiRay(); kh=[[] for _ in range(NO)]
    for o,a,b in lua: kh[o].append((a-bd,b+kt))
    kh=[ray._gop(k) for k in kh]; hl=giu=None;dq=[];t=tn=0.;L=[];hits=[];D=[]
    while t<dai:
        t+=mp.KHUNG
        while dq and dq[0][0]<=0: hl=dq.pop(0)[1]
        for z in dq: z[0]-=1
        bom={o for o,a in no.items() if a>t}; B.bom(bom); B.di(hl,V*mp.KHUNG,luoi,bom); S=chong(B.x,B.y,{o for o,a,b in lua if a<=t<=b})
        if S>=316: hits.append((round(t,3),round(B.x,1),round(B.y,1),round(S),th.ly))
        if t<tn: 
            if vet: L.append((round(t,3),hl,round(B.x,1),round(B.y,1),round(S)))
            continue
        tn=t+rd.uniform(.007,.013); o=[d for a,d in dich if a<=t][-1]
        B.bom(bom); m=Mang([c=="0" for c in luoi],bom,[[z for z in k if z[1]>t] for k in kh],t,V,{q for q in o_khung(B.x,B.y) if q in bom and q in B.duoi},luoi); r=th.nhip(m,B.x,B.y,giu,o); h=la.nhip(r,B.x,B.y,giu,t,V)
        D.append((t,th.ly,r.bac if r else None,bool(r and (r.bi or r.cuu)),r is None,h))
        if vet: L.append((round(t,3),hl,round(B.x,1),round(B.y,1),round(S),th.ly,"bac",r and r.bac,"song",r and r.song,"phim",h,"doi",r and r.doi,"lui",r and r.lui,"k",r and r.k, getattr(th,"vi",""),r and r.d[r.k:r.k+4]))
        if h!=giu:
            giu=h;k=0
            if tre:
                u=rd.random()
                for k,p in mp.TRE:
                    u-=p
                    if u<0:break
                k=min(k,kmax)
            dq=[z for z in dq if z[0]<k]+[[k,h]]
    return hits,D,L
if __name__=="__main__":
    a,b=int(sys.argv[1]),int(sys.argv[2]); R=[];C=collections.Counter()
    for s in range(a,b):
        try: h,D,_=chay(s)
        except Exception as e: C["LOI "+repr(e)[:80]]+=1; R.append((s,"loi",repr(e))); continue
        C["canh"]+=1; C["none"]+=any(d[5] is None for d in D); C["t_none"]+=any(d[4] for d in D)
        if h:
            t0=h[0][0]; tr=[d for d in D if t0-.25<=d[0]<=t0]; bi=any(d[3] or d[4] for d in tr); C["dinh_bi" if bi else "dinh_KHONG_bi"]+=1; R.append((s,"bi" if bi else "KHONG",h[0],len(h),max(z[3] for z in h),[ (round(d[0],3),d[1],d[2]) for d in tr][-3:]))
    print(dict(C)); [print(r) for r in R if r[1]!="bi"][:0]
    pickle.dump(R,open(f"{W}../fz_{a}.pkl","wb"))
    for r in R:
        if r[1]!="bi": print(r)
