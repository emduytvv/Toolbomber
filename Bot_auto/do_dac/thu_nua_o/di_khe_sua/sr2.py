import json,sys,collections
for f in sys.argv[1:]:
    C=collections.Counter();n=0;nh=0
    for l in open(f):
        ten,g,F=json.loads(l)
        for i in range(2,len(F)):
            t,x,y,h,ly,bac,sp,viec,con=F[i]
            if viec!='mua': continue
            nh+=1
            if bac!='sat_ranh': continue
            n+=1;ex=abs(x%40-20);ey=y%40-20;p=F[i-2]
            dv='dang_ngang' if abs(x-p[1])>abs(y-p[2])+.5 else 'dang_doc' if abs(y-p[2])>.5 else 'yen'
            C[('e>18' if ex>18 else '15-18' if ex>=15 else '<15'),('mep' if ey>10 or ey<-13 else 'giua'),dv,'-' if h is None else 'D' if h>1 else 'N']+=1
    print(f,'mua bac',n,'nhip mua',nh);[print('  ',k,v) for k,v in C.most_common(14)]
