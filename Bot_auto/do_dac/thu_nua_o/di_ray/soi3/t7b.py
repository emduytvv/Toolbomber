exec(open("/private/tmp/claude-501/s/072625228524/scratchpad/soi3/s/t2.py").read().split('print("A.')[0])
import random
rd=random.Random(5);n=co=doi=0
def lien(u):
    for i,w in enumerate(u.d):
        if w.n>=ray._G and mm.co(w.n)==1: return False
        if i and w.n<0 and u.d[i-1].n>=0: return True
    return False
for k in range(4000):
    b={rd.randrange(NO) for _ in range(26)}; mm=m=Mang([True]*NO,b,[()]*NO,0.,V); a,z,z2=(rd.randrange(NO) for _ in range(3))
    if {a,z,z2}&b or any(not m.nut_dich(i) or m.nut_dich(i)[0]<NO for i in (a,z,z2)): continue
    t=m.tim(m.nut_dich(z),tu=(m.nut_dich(a)[0],0.,0))
    if t is None: continue
    q=next((q for q in range(1,len(t.d)) if NO<=t.d[q].n<ray._G and t.d[q-1].n<0),None)
    if q is None: continue
    p=t.d[q]; u=m._het(m.tim_dan(m.nut_dich(z2),p.x,p.y,p.h,cat=1)); w=m.tim(m.nut_dich(z2),tu=(p.n,0.,p.h,1)); n+=1
    if u and lien(u): co+=1
    if w and lien(w): doi+=1
print("vua cat xong, dich doi:",n,"ca | tim tu CHO DUNG ra cat lien lan 2:",co,"| tim tu NUT co co cat=1:",doi)
