import sys
src=open("fz2.py").read().split('if __name__==')[0]
src=src.replace("h=la.nhip(r,B.x,B.y,giu,t,V*toc)","h=la.nhip(r,B.x,B.y,giu,t,V*toc)\n        if A_<=t<=B_: print(round(t,3),(round(B.x,1),round(B.y,1)),giu,'->',h,th.ly,'thay',la.thay,'vet',{g:round(m.vet_chong(B.x,B.y,giu,g)) for g in (None,0,1,2,3)},'song',r.song,'moi',r.moi,'k',r.k,'cho',round(r.cho,3),'phim_cu',m.phim_cu,'du(0,.045)',[m.kiem(r,B.x,B.y,tre=q,giu=giu)[1] for q in (0,.02,.045)],'nhay',{(q,b):bool(m.tim(None,B.x,B.y,giu,bac=b,quay=q)) for q in (False,True) for b in (0,1,2)})")
A_,B_=float(sys.argv[2]),float(sys.argv[3]); exec(src); chay2(int(sys.argv[1]),bd=.056,kt=.03)
