# ca dinh da bao bi: ban moi vs ban cu; va luc nao con loi (tim khong tran, moi bac)
import sys
src=open(sys.argv[1]+"/fz2.py").read().split('if __name__==')[0]
src=src.replace("        D.append((t,th.ly","        SNAP.append((t,m,B.x,B.y,giu,th.ly,r,h))\n        D.append((t,th.ly",1); SNAP=[]; sys.argv0=0; exec(src)
for s in map(int,sys.argv[2].split(",")):
    SNAP.clear(); h,D,_=chay2(s,bd=.056,kt=.03)
    if not h: print(s,"khong dinh"); continue
    t0=h[0][0]; out=[]
    for t,m,x,y,g,ly,r,ph in SNAP:
        if t0-1.0<=t<t0: out.append((round(t0-t,2),ly,any(m.tim(None,x,y,g,bac=b,quay=True) is not None for b in (0,1)),len(m._bom) if hasattr(m,"_bom") else 0))
    bi0=next((i for i,z in enumerate(out) if z[1] in("bi","do")),None); con=[z[0] for z in out if z[2]]
    print(s,"dinh",h[0],"so khung",len(h),"| bi tu",out[bi0][0] if bi0 is not None else None,"s truoc | con loi lan cuoi",con[-1] if con else None,"| ngay truoc bi:",out[max((bi0 or 0)-2,0):(bi0 or 0)+2])
