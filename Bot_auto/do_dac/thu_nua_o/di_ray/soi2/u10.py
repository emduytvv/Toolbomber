exec(open("/private/tmp/claude-501/s/072625228524/scratchpad/soi2/s/t2.py").read().split('print("A.')[0])
import mo_phong as mp
print("San TRONG TRON, khong tia, khong vat: rut lai chay toi dich")
for x,y,g,o in ((324.1,435.2,None,O(9,10)),(324.1,432.5,2,O(9,10)),(277,238,2,O(9,5)),(277,235,None,O(9,5)),(290,228.5,0,O(6,3))):
    th=TheoRay(); la=lai_ray.LaiRay(); m=mk([]); t=th.nhip(m,x,y,g,o); h=la.nhip(t,x,y,g,0.,V)
    print("  than",(x,y),"giu",g,"->",h,"doi",t.doi,[(p.h,round(p.den,3),round(p.roi,3),p.doi) for p in t.d[:2]])
def toi(va,x,y,g,o,seed=0):
    th=TheoRay(); la=lai_ray.LaiRay(); B=mp.Than(x,y); B.bom(set()); giu=hl=g; q=[]; non=0
    for k in range(200):
        now=k*mp.KHUNG; m=mk([],now=now); r=th.nhip(m,B.x,B.y,giu,o); h=la.nhip(r,B.x,B.y,giu,now,V); non+=h is None
        if int((B.y+4)//40)*15+int(B.x//40)==o: return round(now,3),non
        if h!=giu: q.append([k+(5 if giu is None else 1),h]); giu=h
        while q and q[0][0]<=k: hl=q.pop(0)[1]
        B.di(hl,V*mp.KHUNG,"0"*NO,set())
    return None,non
import random
cu=ray.Mang._dung
def moi(self,S,k,dich,bac):
    z=cu(self,S,k,dich,bac); k0=k
    while S[k0][2] is not None: k0=S[k0][2]
    i=next((i for i,p in enumerate(z.d) if p.n==k0[0]),None)
    if i is not None: z.d[i].den=max(z.d[i].den,min(S[k0][0],z.d[i].roi))
    return z
rd=random.Random(1); A=[];B_=[];nA=nB=0
for _ in range(150):
    n=rd.randrange(ray._D,ray._G); x,y=VT[n]; x+=rd.uniform(-6,6); y=min(max(y+rd.uniform(-9,9),20),500); g=rd.choice((None,0,1,2,3)); o=rd.randrange(NO)
    if o//15==12: continue
    ray.Mang._dung=cu; a=toi(0,x,y,g,o); ray.Mang._dung=moi; b=toi(1,x,y,g,o)
    if a[0] and b[0]: A.append(a[0]);B_.append(b[0]); nA+=a[1]; nB+=b[1]
print("san trong: %d chuyen, giay toi noi giua %.3f -> %.3f, tong nhip None %d -> %d, cham hon > 40 ms: %d, chuyen lau nhat hon %.3f"%(len(A),sum(A)/len(A),sum(B_)/len(B_),nA,nB,sum(a-b>.04 for a,b in zip(A,B_)),max(a-b for a,b in zip(A,B_))))
