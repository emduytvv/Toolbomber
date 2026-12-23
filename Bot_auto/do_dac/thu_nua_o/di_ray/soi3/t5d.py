src=open("/private/tmp/claude-501/s/072625228524/scratchpad/soi3/s/fz2.py").read().split('if __name__==')[0]
src=src.replace("        D.append((t,th.ly","        SNAP.append((t,m,r,B.x,B.y,giu,h,set(bom)))\n        D.append((t,th.ly"); SNAP=[]; exec(src)
import sys
s,a,b=int(sys.argv[1]),float(sys.argv[2]),float(sys.argv[3]); chay2(s,bd=.116,kt=.03,toc=.96)
for t,m,r,x,y,g,h,bom in SNAP:
    if a<=t<=b:
        q=[((i%15,i//15),[(round(u-t,3),round(w-t,3)) for u,w in m.khoang[i]]) for i in o_vung(x-20,y-30,x+20,y+30) if m.khoang[i]]
        print(round(t,3),"xy",round(x,1),round(y,1),"giu",g,"->",h,"bac",r.bac,"kiem",m.kiem(r,x,y),"khoang",q,"bom",[(i%15,i//15) for i in bom if i in o_vung(x-40,y-40,x+40,y+40)],"tuong",[(i%15,i//15) for i in o_vung(x-40,y-40,x+40,y+40) if m.vat[i]])
        print("    ",r.d[r.k:r.k+3])
