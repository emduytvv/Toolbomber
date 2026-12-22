import sys
sys.path[:0]=['/Users/duy/Toolbomber/Bot_auto/nao','/Users/duy/Toolbomber/Bot_auto/nao_pro']
def A(x,y,o):
    ox=min(x+16,o[0]*40+40)-max(x-16,o[0]*40); oy=min(y+19,o[1]*40+40)-max(y+4,o[1]*40)
    return ox*oy if ox>0 and oy>0 else 0
# o minh (1,1) tam (60,60); ben phai (2,1); duoi (1,2); cheo (2,2)
def S(dx,dy,tia,e=(0,0)):
    return max(sum(A(60+dx+a,60+dy+b,o) for o in tia) for a in {-e[0],0,e[0]} for b in {-e[1],0,e[1]})
C=lambda c:{(c,r) for r in range(4)}; H=lambda r:{(c,r) for c in range(4)}
T={'doc cot minh':C(1),'doc cot ben':C(2),'2 cot':C(1)|C(2),'ngang hang minh':H(1),'ngang hang duoi':H(2),'2 hang':H(1)|H(2),
 'thap o minh':C(1)|H(1),'thap o ben':C(2)|H(1),'thap o duoi':C(1)|H(2),'thap o cheo':C(2)|H(2)}
P={'giua':(0,0),'khe cot 17':(17,-6),'khe cot 20':(20,-6),'khe hang 8.5':(0,8.5),'khe hang 11.5':(0,11.5),'goc 17/8.5':(17,8.5),'goc 20/8.5':(20,8.5),'goc 17/11.5':(17,11.5),'goc 18/14':(18,14),'goc 19/14':(19,14)}
print('%-14s'%''+' '.join('%-16s'%k for k in T))
for n,(dx,dy) in P.items(): print('%-14s'%n+' '.join('%-16s'%('%4d %s'%(S(dx,dy,t),'DINH' if S(dx,dy,t)>=316 else 'ok')) for t in T.values()))
print('thuoc nua_o.dinh (toc 10: sai so 4, 256 tai diem):')
def th(dx,dy,t,e=4): return S(dx,dy,t)>=256 or S(dx,dy,t,(e,e))>=316
for n,(dx,dy) in P.items(): print('%-14s'%n+' '.join('%-16s'%('BAC' if th(dx,dy,t) else 'cho') for t in T.values()))
def dai(f,a,b,n=0.1):
    k=[round(a+i*n,1) for i in range(int((b-a)/n)+1)]; k=[z for z in k if f(z)]; return (k[0],k[-1]) if k else None
for ten,g in (('316',lambda dx,dy,t:S(dx,dy,t)<316),('316 xe 1.5 px',lambda dx,dy,t:S(dx,dy,t,(1.5,1.5))<316),('thuoc e=3',lambda dx,dy,t:not th(dx,dy,t,3)),('thuoc e=4',lambda dx,dy,t:not th(dx,dy,t,4))):
    print(ten,'| dx chiu cot minh',dai(lambda d:g(d,0,T['doc cot minh']),0,30),'ca hai (tung cot)',dai(lambda d:g(d,0,T['doc cot minh']) and g(d,0,T['doc cot ben']),0,30),
     '| dy chiu hang minh',dai(lambda d:g(0,d,T['ngang hang minh']),0,16),'ca hai (tung hang)',dai(lambda d:g(0,d,T['ngang hang minh']) and g(0,d,T['ngang hang duoi']),0,16))
    vung=[(dx,dy) for dx in range(0,30) for dy2 in range(-20,33) for dy in [dy2/2] if all(g(dx,dy,T[k]) for k in('doc cot minh','doc cot ben','ngang hang minh','ngang hang duoi'))]
    print('   goc chiu MOI tia don: dx',(min(v[0] for v in vung),max(v[0] for v in vung)) if vung else None,'dy',(min(v[1] for v in vung),max(v[1] for v in vung)) if vung else None)
    v2=[(dx,dy2/2) for dx in range(0,20) for dy2 in range(-20,32) if g(dx,dy2/2,T['thap o minh'])]
    print('   goc chiu bom o CHINH o minh (bom con roi o minh):',len(v2),v2[:8])
