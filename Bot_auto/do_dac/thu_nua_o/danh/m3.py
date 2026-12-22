from hh import *
c=nua_o.MAC_DINH
o=7*15+7; cx,cy=300,300; cr=[7*15+k for k in range(15)]+[r*15+7 for r in range(13)]
def an(dx,dy,m): 
    x,y=cx+dx,cy+dy
    return nua_o.chong(x,y,cr)<316 if m==0 else not nua_o.dinh(x,y,cr,0,c)
P={m:[(a,b) for a in range(-60,61) for b in range(-60,61) if an(a,b,m)] for m in(0,1)}
print('px ngan nhat tu the bam toi cho khong dinh chu thap cua chinh qua do: [nguong game 316] [thuoc co bien] -> giay o toc 9 (288)')
for ten,s in (('giua o',(0,0)),('nua tren o (0,-10)',(0,-10)),('nua tren (0,-14)',(0,-14)),('duong hang (0,8.5)',(0,8.5)),('duong hang (0,12)',(0,12)),('duong cot (17,0)',(17,0)),('goc (13,12.5) tha lech cu',(13,12.5)),('goc (17,8.5)',(17,8.5)),('goc (17,12)',(17,12)),('goc (17,14)',(17,14)),('duong cot (19,0)',(19,0)),('goc(19,8.5)',(19,8.5))):
    r=[]
    for m in(0,1):
        q=min(P[m],key=lambda p:abs(p[0]-s[0])+abs(p[1]-s[1])); d=abs(q[0]-s[0])+abs(q[1]-s[1]); r.append('%4.0f px %.3f s toi %s'%(d,d/288,q))
    print('%-28s'%ten,' | '.join(r))
# rieng tung huong ra tu goc
for s in((17,8.5),(17,12),(0,0)):
    for ten,(a,b) in dict(ngang=(1,0),xuong=(0,1),len=(0,-1)).items():
        for k in range(0,80):
            if an(s[0]+a*k,s[1]+b*k,1): print(s,ten,k,'px'); break
        else: print(s,ten,'khong ra duoc')
