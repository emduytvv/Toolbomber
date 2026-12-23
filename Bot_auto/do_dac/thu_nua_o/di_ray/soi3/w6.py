import sys
src=open("fz6.py").read().split('if __name__==')[0]; exec(src)
s=int(sys.argv[1]); SNAP.clear(); h,D,_=chay2(s,**eval("dict(%s)"%sys.argv[2])); t0=h[0][0]; print("dinh",h[0])
def tim(m,x,y,g,pc,sua):
    n=Mang([v not in (1,2,4) for v in m.vat],set(m._bom),m.khoang,m.now,m.v,m.mien,"".join("1" if v==1 else "2" if v==2 else "0" for v in m.vat)); n.phim_cu=pc; ra=[]
    for b in (0,1,2):
        for q in (False,True):
            for kn in (0,1):
                z=n._het(n.tim_dan(None,x,y,g,bac=b,quay=q,khan=kn))
                if z: ra.append((b,q,kn,"cho",round(z.cho-m.now,3),n.kiem(z,x,y,giu=g),[(p.n,p.h) for p in z.d][:3],"dau %.2f"%n.vet_chong(x,y,g,next(p.h for p in z.d if p.h is not None))))
    return ra
for z in SNAP:
    if t0-float(sys.argv[3])<=z[0]<=t0-float(sys.argv[4]):
        t,m,r,x,y,g,ph,ly,tt,vi,S=z; q=[((i%15,i//15),[(round(u-t,3),round(w-t,3)) for u,w in m.khoang[i]]) for i in o_vung(x-20,y-25,x+20,y+25) if m.khoang[i]]
        print(round(t,3),(round(x,1),round(y,1)),g,"->",ph,ly,tt,vi,"phim_cu",m.phim_cu,"cuu",r and r.cuu,[(p.n,p.h) for p in r.d[r.k:r.k+3]] if r else None,"vet",{k:round(m.vet_chong(x,y,g,k)) for k in (None,0,1,2,3)}); print("    kh",q,"vat",[(i%15,i//15,m.vat[i]) for i in o_vung(x-45,y-45,x+45,y+45) if m.vat[i]]); print("    tim du:",tim(m,x,y,g,m.phim_cu,0)[:4])
