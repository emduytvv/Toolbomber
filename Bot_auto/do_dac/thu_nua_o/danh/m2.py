from m1 import *
C=Counter(); X=[]; N=[]; P=Counter(); PX=[]
VE={'Right':0,'Left':1,'Down':2,'Up':3}
for d in tat():
    M=d['M'];T=[m[0] for m in M]; kip={i for i,r in d['TB'].items() if bytes.fromhex(r)[0x5c]}
    ap={}
    for m in M:
        for b in m[4]: ap.setdefault(b[0],(m[0],b[2]*15+b[1]))
    S=d['SK']
    kq=[e for e in S if e['sk']=='pro_mon_kq']
    for e in S:
        if e['sk']=='pro_kip_bam':
            j=bisect.bisect_right(T,e['t'])-1; x,y=M[j][2][:2]; o,dx,dy=vt(x,y)
            z=[(t,i) for q,(t,i) in ap.items() if q in kip and 0<t-e['t']<.3]
            if not z: C['kip khong hien']+=1; continue
            # vi tri 30ms sau
            dung=z[0][1]==o; C['kip dung o' if dung else 'kip sai o']+=1
            b='bien' if max(abs(dx),0)>=12 or dy>=12 or dy<-12 else 'trong'
            C[('kip',b,dung)]+=1
            if not dung: X.append((d['ten'],round(e['t'],2),round(dx,1),round(dy,1),o,z[0][1]))
        if e['sk']=='pro_dinh_dat': P[tuple(sorted(e))]+=1; PX.append(e)
        if e['sk']=='pro_mon' and e['kieu']=='nem':
            h=e.get('huong'); 
            if h is None: C['nem ko huong']+=1; continue
            lech=e['px'][1] if h<2 else e['px'][0]
            r=[q for q in kq if q['kieu']=='nem' and abs(q['gio']-e['gio'])<.02]
            N.append((round(lech,1),h,e['d'],r[0]['no'] if r else None,round(r[0]['no_sau'],2) if r and r[0].get('no_sau') else None,r and r[0].get('trung'),e.get('loi')))
for k,v in C.items(): print(k,v)
print(X); print(P.most_common(3),PX[:2])
N.sort(key=lambda z:abs(z[0])); print('nem',len(N)); print([z for z in N if abs(z[0])>=6])
from itertools import groupby
for a,b in((0,4),(4,8),(8,12),(12,21)):
    q=[z for z in N if a<=abs(z[0])<b]; print('nem lech',a,b,len(q),'no',sum(bool(z[3]) for z in q))
