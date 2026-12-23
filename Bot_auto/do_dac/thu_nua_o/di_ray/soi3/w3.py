import sys
src=open("fz6.py").read().split('if __name__==')[0]; exec(src)
A,Z=int(sys.argv[1]),int(sys.argv[2]); kw=eval("dict(%s)"%sys.argv[3]); C=collections.Counter(); OAN=[]
def song(m,x,y,g,pc=None):
    m.phim_cu=pc; L=[m._het(m.tim_dan(None,x,y,g,bac=b,quay=True,khan=1)) for b in (0,1,2)]; return any(z and m.kiem(z,x,y,giu=g)[0] for z in L)
def moi(m,kh,vat_tu):
    n=Mang([v not in (1,2,4) for v in vat_tu.vat],{i for i in vat_tu._bom},kh,m.now,m.v,m.mien,"".join("1" if v==1 else "2" if v==2 else "0" for v in vat_tu.vat)); return n
for s in range(A,Z):
    SNAP.clear(); h,D,_=chay2(s,**kw); C["canh"]+=1
    for z in SNAP:
        if z[8]=='het':
            C['nhip HET']+=1; m9=z[1]
            if song(moi(m9,m9.khoang,m9),z[3],z[4],z[5],m9.phim_cu): C['nhip HET ma tim du CO loi qua kiem']+=1; OAN.append((s,round(z[0],3),z[7],z[5]))
    dot=[]
    for z in h:
        if not dot or z[0]-dot[-1][-1][0]>.1: dot.append([z])
        else: dot[-1].append(z)
    for q in dot:
        t0=q[0][0]; W=[z for z in SNAP if t0-1.5<=z[0]<=t0+1e-6]; k=len(W); 
        het=lambda z: z[8] in("het","do")
        while k and het(W[k-1]): k-=1
        if k==len(W): C["BAO SONG"]+=1; print(s,"SONG",q[0],W[-1][7:9]); continue
        if k==0: C["bi dai > 1,5 s"]+=1; continue
        a,b=W[k-1],W[k]; m0,m1=a[1],b[1]
        s0=song(moi(m0,m0.khoang,m0),a[3],a[4],a[5]); s1=song(moi(m1,m1.khoang,m1),b[3],b[4],b[5],m1.phim_cu); 
        # doi chung: cung cho dung, cung gio, nhung lich + vat cua nhip TRUOC
        kh0=[[z for z in kk if z[1]>m1.now] for kk in m0.khoang]; n=Mang([v not in (1,2,4) for v in m0.vat],set(m0._bom),kh0,m1.now,m1.v,m1.mien,"".join("1" if v==1 else "2" if v==2 else "0" for v in m0.vat)); s2=song(n,b[3],b[4],b[5],m1.phim_cu)
        them=[(i%15,i//15) for i in m1._bom-m0._bom]; o=(int(b[3]//40),int((b[4]+4)//40))
        loai="LICH/BOM MOI lam het loi" if s2 and not s1 else "bao HET ma con loi" if s1 else "TU MAT LOI (lich cu cung het loi)"; C[loai]+=1
        print(s,loai,"| bi",round(t0-b[0],2),"s truoc | nhip truoc",a[7],a[8],"con loi",s0,"| bom moi",them,"o than",o,"| phim",a[5],"->",a[6],"| bac",a[2].bac if a[2] else None,"vi",b[9],"S",max(z[3] for z in q),len(q))
print(kw,dict(C))

print('HET oan:',OAN[:15])
