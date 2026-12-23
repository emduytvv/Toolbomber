import sys,collections
sys.path=[p for p in sys.path if 'scratchpad' not in p]; sys.path.insert(0,'/Users/duy/Toolbomber/Bot_auto/cham')
import do_buoc2 as d2, bang_diem as bd
t=sys.argv[1]; vet=[p for p in d2.doc(bd.file_(t))[0] if p[5]<=14]; q=[]; h=None; t0=0
for a,b in zip(vet,vet[1:]):
    dx,dy=b[2]-a[2],b[3]-a[3]
    if abs(dx)+abs(dy)<.5: continue
    k=(0 if dx>0 else 1) if abs(dx)>=abs(dy) else (2 if dy>0 else 3)
    if k!=h:
        if h is not None: q.append(b[0]-t0)
        h,t0=k,b[0]
# o rieng / 5 s : khu vuc di chuyen
o=[]; 
for i in range(0,len(vet)):
    if not o or vet[i][0]-o[-1][0]>=1: 
        w=[p for p in vet[i:i+700] if p[0]<=vet[i][0]+5]; o.append((vet[i][0],len({(int(p[2]//40),int(p[3]//40)) for p in w}),max(p[2] for p in w)-min(p[2] for p in w)+max(p[3] for p in w)-min(p[3] for p in w)))
q.sort(); n=len(q); O=sorted(z[1] for z in o); X=sorted(z[2] for z in o); print(t,'giu mot HUONG: giua %.3f s, duoi 0,1 s %.0f%%, doi %.1f lan/s'%(q[n//2],100*sum(x<.1 for x in q)/n,n/sum(q)),'| trong 5 s: so o khac nhau giua %d, be rong + cao vung %.1f o'%(O[len(O)//2],X[len(X)//2]/40))
