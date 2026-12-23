src=open("fz6.py").read().split('if __name__==')[0]; exec(src)
for dat in (False,True):
    C=collections.Counter(); hS=0; vd=[]
    for s in range(7000,7060):
        SNAP.clear(); h,D,_=chay2(s,bd=.116,kt=.03,dat=dat)
        for t,m,r,x,y,g,ph,ly,tt,vi,S in SNAP:
            if r is None or r.ben is None and dat: 
                C["khong ngam"]+=1; continue
            if g in(2,3) and r.d[-1].n>=ray._D and r.d[-1].n<ray._N and int((y+4)//40)*15+int(x//40)==XEP[r.d[-1].n]:
                e=abs(x%40-20); C["doc o dich"]+=1; C["<14,5"]+=e<14.5; C["14,5-18"]+=14.5<=e<=18; C[">18"]+=e>18
                c=int(x//40); r_=int((y+4)//40)
                if any(a<=t+.03 and b>t for a,b in m.khoang[r_*15+c]) and not S>=316: C["  dang dung cot minh chay"]+=1; C["  ... ma lech < 14,9 (S>=316 khi tia bat)"]+=e<14.93 and chong(x,y,[r_*15+c])>=316
        hS+=len(h)
    print("dat",dat,dict(C),"khung dinh",hS)
