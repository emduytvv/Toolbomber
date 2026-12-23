import json,sys,collections
C=collections.Counter();n=0;V=[]
for l in open(sys.argv[1]):
    ten,g,F=json.loads(l);last=None;T=[]
    for i,z in enumerate(F):
        t,x,y,h,ly,bac,sp,viec,con=z
        if not i: continue
        p=F[i-1];dx=x-p[1];dy=y-p[2];mv=0 if dx>.1 else 1 if dx<-.1 else 2 if dy>.1 else 3 if dy<-.1 else None
        if mv is None: continue
        if last is not None and mv!=last:
            T.append((t,mv))
            if len(T)>=3 and T[-3][1]==mv and t-T[-3][0]<=.05 and abs(x%40-20)>=15 and abs(y%40-20)>=15:
                n+=1;C[viec,''.join(str(q[1]) for q in T[-3:])]+=1;V.append((ten,g,round(g+t,3),i))
        last=mv
D={(z[0],z[1]):z[2] for z in map(json.loads,open(sys.argv[1]))}
print(n,C.most_common(20));X=collections.Counter((a,b) for a,b,_,_ in V);print(X.most_common(10))
seen=set()
for a,b,c,i in V:
    if len(seen)>=int(sys.argv[2]): break
    if (a,b) in seen: continue
    seen.add((a,b));print(a,b,c)
    for z in D[a,b][i-9:i+4]: print('   %.3f'%(b+z[0]),z[1],z[2],round(z[1]%40-20,1),round(z[2]%40-20,1),*z[3:6],z[7],z[8])
