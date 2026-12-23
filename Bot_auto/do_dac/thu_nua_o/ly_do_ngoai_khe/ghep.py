import sys,json,bisect,collections
sys.path=[p for p in sys.path if 'scratchpad' not in p]; sys.path.insert(0,'/Users/duy/Toolbomber/Bot_auto/cham')
import do_buoc2 as d2, bang_diem as bd
A=collections.Counter(); M=collections.Counter(); V=collections.Counter(); H=collections.Counter(); B=collections.Counter(); co=tren=0.
for t in '095952 100307 100621'.split():
    N=json.load(open(sys.argv[1]+t+'.json')); ts=[n[0] for n in N]; vet=d2.doc(bd.file_(t))[0]
    for i,p in enumerate(vet[:-1]):
        tt,g,x,y,_,th,mv,_,(a,b,c)=p
        if th>14 or not ((a or b) if mv=='doc' else c if mv=='ngang' else (a or b or c)): continue
        dt=min(vet[i+1][0]-tt,d2.DT_MAX); co+=dt; k=d2.loai(p); M[mv,'co']+=dt
        if k: tren+=dt; M[mv,'tren']+=dt; continue
        j=bisect.bisect_right(ts,tt)-1; n=N[max(j,0)]; ly=n[1]; A[ly]+=dt; V[ly,n[2]]+=dt; H[ly,mv]+=dt
        _,_,dx,dy=d2.vi_tri(x,y)
        # hinh: dang o dau
        B[ly,mv,'dx>=15' if abs(dx)>=15 else 'dx 6-15' if abs(dx)>=6 else 'dx<6','dy 6-16' if 6.2<=dy<16 else 'dy khac']+=dt
print('co %.1f tren %.1f = %.1f%% ; ngoai khe %.1f'%(co,tren,100*tren/co,co-tren)); print({k:round(v,1) for k,v in M.items()})
for k,v in A.most_common(): print('%-18s %5.1f s %4.1f%%'%(k or '(rong)',v,100*v/co),'| huong',{m:round(H[k,m],1) for m in('doc','ngang','yen')},'| viec',[(b,round(z,1)) for (a,b),z in V.most_common() if a==k][:5])
print('--- hinh cua tren / vao / rong / khong qua loi'); 
for k,v in B.most_common(24): print(k,round(v,1))
