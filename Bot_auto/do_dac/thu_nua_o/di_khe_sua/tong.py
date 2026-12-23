import sys,json
def doc(f): 
    r={}
    for l in open(f):
        if l.startswith('['): z=json.loads(l); r[z[0],z[1]]=z
    return r
A=[doc(f) for f in sys.argv[1:]]
ks=set.intersection(*(set(a) for a in A)) if len(A)>1 else set(A[0])
for f,a in zip(sys.argv[1:],A):
    v=[a[k] for k in sorted(ks)]
    print(f,'canh',len(v),'nua o %.2f/%.2f = %.2f%%'%(sum(z[2] for z in v),sum(z[3] for z in v),100*sum(z[2] for z in v)/max(1e-9,sum(z[3] for z in v))),'dinh',sum(z[4] for z in v),'bi',sum(z[5] for z in v),'du2',sum(z[6] for z in v),'bong',sum(z[7] for z in v),'sat(trung)',sum(z[8] if isinstance(z[8],(int,float)) else len(z[8]) for z in v), {t:round(100*sum(z[2] for z in v if z[0]==t)/max(1e-9,sum(z[3] for z in v if z[0]==t)),1) for t in sorted({z[0] for z in v})})
