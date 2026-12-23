import sys
src=open("fz2.py").read().split('if __name__==')[0]
src=src.replace("        D.append((t,th.ly","        SNAP.append((t,m,r,B.x,B.y,giu,h,set(bom),th.ly,getattr(th,'vi',''),th.tt))\n        D.append((t,th.ly",1); SNAP=[]; exec(src)
s,a,b=int(sys.argv[1]),float(sys.argv[2]),float(sys.argv[3]); chay2(s,**eval("dict(%s)"%sys.argv[4]))
for t,m,r,x,y,g,h,bom,ly,vi,tt in SNAP:
    if a<=t<=b:
        q=[((i%15,i//15),[(round(u-t,3),round(w-t,3)) for u,w in m.khoang[i]]) for i in o_vung(x-20,y-25,x+20,y+25) if m.khoang[i]]
        print(round(t,3),"xy",round(x,1),round(y,1),"giu",g,"->",h,ly,tt,"bac",r and r.bac,"kiem",r and m.kiem(r,x,y,giu=g),"vi",vi,"kh",q,"bom",[(i%15,i//15) for i in bom if i in o_vung(x-60,y-60,x+60,y+60)],"tuong",[(i%15,i//15) for i in o_vung(x-40,y-40,x+40,y+40) if m.vat[i] not in (0,3)])
        print("     cho",r and r.cho and round(r.cho,3),"doi",r and r.doi,r and r.d[r.k:r.k+4])
