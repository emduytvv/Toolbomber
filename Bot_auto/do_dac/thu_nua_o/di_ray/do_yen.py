"""RAY DUNG YEN VI SAO + TIEN TOI DICH bao nhieu px/s, tren ban canh cua nao: do_yen.py THU_MUC(co Bot_auto/) TRAN GIO,GIO,.. DAI"""
import sys,os,collections,glob,runpy
R,T,G,dai=sys.argv[1:5]; B=os.path.abspath(R)+"/Bot_auto"; os.environ.update(VA_VAT="1",RAY_BAT="1",RAY_VIEC="cho,mua,don,nhat,farm",RAY_CUA="1",RAY_MON="1")
sys.path[:0]=[B+"/nao_pro",B+"/nao_pro/do"]; os.chdir(B+"/nao_pro/do"); sys.argv=["canh.py"]; sys.dont_write_bytecode=True
import canh, ray, lai_ray
C=collections.Counter(); N=collections.Counter(); cu=[None]*6; VD=collections.defaultdict(list); W=[None]; D=collections.Counter(); PR=[None]; TIEN=[0.,1e-9]; TT=collections.Counter()
g1=ray.TheoRay.nhip
def n1(self,m,x,y,giu,dich,*a,**k):
    t=g1(self,m,x,y,giu,dich,*a,**k); W[0]=(self,m,dich,k,a); return t
ray.TheoRay.nhip=n1
g2=lai_ray.LaiRay.nhip; K=[None]
def n2(self,t,x,y,giu,now,v):
    h=g2(self,t,x,y,giu,now,v); th,m,dich,k,a=W[0]; hen=k.get("hen"); con=None
    if t is not None and t.doi: con=t.doi[0].roi-now
    if h is None:
        if t is None: l="khong tuyen (%s)"%th.ly
        elif self.thay: l="bi thuoc vet bac phim, dung thay"
        elif th.ly in ("quanh_dich","dung") and hen: l="da toi, co hen / dat: dung trong o"
        elif th.ly in ("quanh_dich","dung"): l="da toi dich, het tuyen"
        elif t.doi: l="doi tia "+("< 0,1 s" if con<.1 else "0,1-0,3 s" if con<.3 else ">= 0,3 s")
        else: l="tt %s ly %s, khong doi"%(th.tt,th.ly)
    else: l=None
    if dich is not None and dich>=0 and t is not None:
        q=(x,y,now,dich,h); D[0]+=1; cu=t.dich!=dich; o=int((y+4)//40)*15+int(x//40)
        if cu: D["dich cu: "+("con dang tim" if th.viec else "tuyen khong toi dich" if t.dich==-1 else "khac")+" "+th.ly]+=1
        if h is not None and o!=dich: gx=(dich%15*40+20-x),(dich//15*40+20-y); u=ray.VEC[h]; D["phim huong RA XA dich"]+=u[0]*gx[0]+u[1]*gx[1]<-1
        if PR[0] and PR[0][3]==dich and 0<now-PR[0][2]<.05 and PR[0][5]!=dich: a=PR[0]; f=lambda x,y:abs(dich%15*40+20-x)+abs(dich//15*40+20-y); TIEN[0]+=f(a[0],a[1])-f(x,y); TIEN[1]+=now-a[2]
        PR[0]=(x,y,now,dich,h,o)
    K[0]=(now,x,y,h,l,th.tt,dich,getattr(self,"ly_dung",None)); return h
lai_ray.LaiRay.nhip=n2
CV=canh.Canh(glob.glob(B+"/do_dac/ban_ghi/*%s_pro.jsonl.gz"%T)[0]); q0=canh.nao_pro.NaoPro.quyet if hasattr(canh,"nao_pro") else None
import nao_pro; q0=nao_pro.NaoPro.quyet; L=[]; sau=[0]
def q1(self,*a,**k):
    if sau[0]: return q0(self,*a,**k)
    sau[0]=1; K[0]=None
    try: r=q0(self,*a,**k)
    finally: sau[0]=0
    L.append((self.now if hasattr(self,"now") else None,K[0],r,self.ban.minh() if callable(getattr(self.ban,"minh",None)) else None)); return r
nao_pro.NaoPro.quyet=q1
for g in G.split(","): CV.chay(float(g),dai=float(dai)); L.append(None)
tong=yen=0.; ph=collections.Counter(); gd=None; nd=0
for a,b in zip(L,L[1:]):
    if a is None or b is None or a[1] is None or b[0] is None or a[0] is None or not 0<b[0]-a[0]<.1: continue
    dt=b[0]-a[0]; tong+=dt; h=getattr(a[2],"huong",0)
    if a[1][4]: C[a[1][4]]+=dt; yen+=dt
    TT[a[1][5]]+=dt
print(R,T,"giay ray lai %.1f, tra phim None %.1f (%.1f %%)"%(tong,yen,100*yen/max(tong,1e-9)),"| tt",{k:round(v,1) for k,v in TT.items()}); [print("   %-45s %.2f s  %.1f %%"%(k,v,100*v/tong)) for k,v in C.most_common()]
print("  TIEN toi dich %.0f px/s tren %.1f s |"%(TIEN[0]/TIEN[1],TIEN[1]),"nhip %d"%D[0],{k:"%.1f%%"%(100*v/D[0]) for k,v in D.most_common() if k!=0})

# dung yen theo VI TRI: trong +-40 ms than khong dich qua 1 px, tinh ca nhip truoc / sau ray khong lai
Q=[]; tg=dg=0.; LD=collections.Counter()
def xet(Q):
    global tg,dg
    for k,(t,x,y,ly,ray_) in enumerate(Q[:-1]):
        dt=Q[k+1][0]-t
        if not ray_ or not 0<dt<.1: continue
        tg+=dt
        if all(abs(b-x)+abs(c-y)<=1. for a,b,c,_,_ in Q[max(k-12,0):k+13] if abs(a-t)<=.04): dg+=dt; LD[ly or "co phim"]+=dt
for z in L:
    if z is None: xet(Q); Q=[]; continue
    p=z[3]
    if z[1] is not None: Q.append((z[1][0],z[1][1],z[1][2],z[1][7] or (z[1][4] and "tra None: "+z[1][4]),True))
    elif p is not None and z[0] is not None and hasattr(p,"x"): Q.append((z[0],p.x,p.y,None,False))
print("  DUNG YEN theo vi tri: %.1f %% cua %.1f s ray lai"%(100*dg/max(tg,1e-9),tg),{k:"%.1f"%(100*v/tg) for k,v in LD.most_common(6)})
