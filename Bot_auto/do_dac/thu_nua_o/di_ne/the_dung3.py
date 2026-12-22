"""M1: moi dot tia THAT, moi o di duoc bi tia/canh tia: the nao song? + do lech thuc te khi chay song song"""
import pickle,sys,bisect
from collections import Counter
OUT='/private/tmp/claude-501/s/072625228524/scratchpad/viec_a/'
def A(x,y,o):
    a,b=o%15*40,o//15*40; ox=min(x+16,a+40)-max(x-16,a); oy=min(y+19,b+40)-max(y+4,b); return ox*oy if ox>0 and oy>0 else 0
def lam(ten):
    N,TT,_=pickle.load(open(OUT+ten+'.pkl','rb')); X=Counter(); G=Counter(); tc=-1; 
    for t,tia,luoi,bom,me in TT:
        if not tia or luoi.count('2')>14 or t-tc<.1: continue
        tc=t
        for i in range(195):
            c,r=i%15,i//15
            if luoi[i]!='0' or i in bom: continue
            mo=lambda q:0<=q<195 and luoi[q]=='0' and q not in bom
            gan=[q for q in (i-16,i-15,i-14,i-1,i,i+1,i+14,i+15,i+16) if 0<=q<195 and abs(q%15-c)<=1 and q in tia]
            if not gan: continue
            S0=lambda dx,dy:sum(A(c*40+20+dx,r*40+20+dy,q) for q in gan)
            S=lambda dx,dy:max(S0(dx+a,dy+b) for a in (-3,3) for b in (-3,3))
            ben=[s for s in(-1,1) if 0<=c+s<15 and mo(i+s)]; duoi=mo(i+15); goc=[s for s in ben if duoi and mo(i+15+s)]
            if not(ben and duoi and goc): continue      # so cong bang: chi o co DU ca ba the
            X['o']+=1; giua=S(0,0)>=316; k='O CO TIA' if i in tia else 'O SACH, ke co tia'; X[k]+=1
            f={'giua':giua,'khe cot (phia tot hon)':min(S(18*s,-6) for s in ben)>=316,'khe cot 20':min(S(20*s,-6) for s in ben)>=316,'khe cot (phia bat ky, xau nhat)':max(S(18*s,-6) for s in ben)>=316,
               'khe hang 8.5':S(0,8.5)>=316,'khe hang 11':S(0,11)>=316,'goc (phia tot hon)':min(S(18*s,8.5) for s in goc)>=316,'goc (xau nhat)':max(S(18*s,8.5) for s in goc)>=316,
               'the tot nhat trong o':min([S(0,0)]+[S(18*s,-6) for s in ben]+[S(0,8.5),S(0,11)]+[S(18*s,8.5) for s in goc])>=316}
            for n,z in f.items(): X[(k,n)]+=z
            if i in tia:
                cot=any(q in tia for q in(i-15,i+15)); hang=any(q in tia for q in(i-1,i+1) if q//15==r)
                kk='chi tia DOC' if cot and not hang else 'chi tia NGANG' if hang and not cot else 'ca hai huong'
                G[kk]+=1
                for n,z in f.items(): G[(kk,n)]+=z
    return X,G
if __name__=='__main__':
    from multiprocessing import Pool
    X=Counter();G=Counter()
    for a,b in Pool(4).map(lam,sys.argv[1].split(',')): X.update(a);G.update(b)
    for Z in(X,G):
        ks=[k for k in Z if isinstance(k,str)]
        for k in ks:
            print(k,Z[k])
            for q,n in [z for z in Z if isinstance(z,tuple) and z[0]==k]: print('    dinh %-34s %5.1f%%'%(n,100*Z[(q,n)]/Z[k]))
