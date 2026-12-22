import pickle,bisect
O='/private/tmp/claude-501/s/072625228524/scratchpad/viec_a/'
import sys; sys.path[:0]=['/Users/duy/Toolbomber/Bot_auto/cham','/Users/duy/Toolbomber/Bot_auto/do_dac']
import do_buoc2 as b, bang_diem as bd
for ten,g in (('152905',34.19),('153220',46.89),('085603',81.5),('085249',130.85)):
    N,TT,_=pickle.load(open(O+ten+'.pkl','rb')); vet,_,_=b.doc(bd.file_(ten)); p=min(vet,key=lambda z:abs(z[1]-g)); t0=p[0]; T=[z[0] for z in N]; n=next(N[q][1] for q in range(bisect.bisect_right(T,t0+1e-6)-1,0,-1) if "xy" in N[q][1])
    print(ten,g,'xy',n.get('xy'),'i0',n.get('i0'),'duong',[(z[0],round(z[1],2)) for z in n.get('duong',[])][:5],'du',n.get('du'),'kho',{k:[(round(a,2),round(c,2)) for a,c in v] for k,v in n.get('kho',{}).items()})
    tt=[z[0] for z in TT]; j=bisect.bisect_left(tt,t0); cu=None
    for q in range(j,len(TT)):
        if tt[q]>t0+.36: break
        c=n['i0']; gan=sorted(o for o in TT[q][1] if abs(o%15-c%15)<=1 and abs(o//15-c//15)<=2)
        if gan!=cu: print('    +%.3f'%(tt[q]-t0),gan,TT[q][4]); cu=gan
