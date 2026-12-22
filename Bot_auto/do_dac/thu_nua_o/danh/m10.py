from m1 import *
C=Counter(); L=[]
for d in tat():
    M=d['M'];T=[m[0] for m in M]; ap=[]; seen=set()
    for m in M:
        for b in m[4]:
            if b[0] not in seen: seen.add(b[0]); ap.append((m[0],b[2]*15+b[1]))
    AT=[a[0] for a in ap]
    for e in d['SK']:
        if e['sk']!='dat': continue
        j=bisect.bisect_right(T,e['t'])-1
        if j<0 or not M[j][2]: continue
        o,dx,dy=vt(*M[j][2][:2]); n=nhom(dx,dy)
        z=ap[bisect.bisect_left(AT,e['t']):bisect.bisect_right(AT,e['t']+.2)]
        ds=[q for _,q in z if abs(q%15-o%15)+abs(q//15-o//15)<=1]
        if not ds: C[n,'khong hien']+=1; continue
        q=o if o in ds else ds[0]; C[n,'dung' if q==o else 'sai']+=1
        if q!=o and n in('cot','goc','hang'):
            k=bisect.bisect_right(T,T[j]-.04); mx=M[j][2][0]-M[k][2][0] if M[k][2] else 0; my=M[j][2][1]-M[k][2][1] if M[k][2] else 0
            L.append((d['ten'][9:],round(e['t'],2),n,round(dx,1),round(dy,1),'di',round(mx),round(my)))
for k in sorted(C): print(k,C[k])
print(L[:14])
