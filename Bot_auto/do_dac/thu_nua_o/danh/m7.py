# qua CUOI that da bam: du tu cho bam that, kieu tam o / kieu diem / tu goc
from m6b import *
def mot7(f):
    d=pickle.load(open(f,'rb')); M=d['M'];T=[m[0] for m in M];Lt=[z[0] for z in d['L']]; X=[]
    v_=[e for e in d['SK'] if e['sk']=='pro_vong_tha']
    for i,e in enumerate(v_):
        if not(i+1==len(v_) or v_[i+1]['k']<=e['k']): continue
        t=e['t'];no=t+e['w']+.09; j=bisect.bisect_right(T,t)-1; m=M[j]; me=m[2]
        if not me: continue
        lu=d['L'][bisect.bisect_right(Lt,t)-1][1]; bo={b[2]*15+b[1]:b for b in m[4]}; v=toc(me[8]); suc=min(me[7] or 8,14); O,dx,dy=vt(*me[:2])
        j1=bisect.bisect_left(T,no-.1); V=set(phu_nho(lu,O,suc)[0]); som=set()
        for z in M[j1:bisect.bisect_right(T,no+.9):3]: V|=z[5]
        for z in M[j:j1:3]: som|=z[5]
        con=no-t; A=lambda a,b,q: not nua_o.dinh(a,b,V,0); B=lambda a,b,q: vt(a,b)[0] not in V and abs(vt(a,b)[1])<=8 and abs(vt(a,b)[2])<=6
        r=[]
        for x,y,dk in ((*me[:2],B),(*me[:2],A)):
            z=tim(lu,set(bo),x,y,v,.5,dk,som); r.append(round(z[0][0],3) if z else None)
        cx,cy=O%15*40+20,O//15*40+20; g=[]
        for s in(-1,1):
            o3=(O+s,O+15,O+15+s)
            if 0<=O%15+s<15 and O//15<12 and all(lu[q]=='0' and q not in bo for q in o3):
                z=tim(lu,set(bo),cx+17*s,cy+8.5,v,.5,A,som)
                if z: g.append(z[0][0])
        r.append(round(min(g),3) if g else None); X.append((d['ten'],e['w'],e['du'],*r))
    return X
if __name__=='__main__':
    from multiprocessing import Pool
    for ten,g in (('lo24',['*_152551','*_152905','*_153220']),('lo21',['*_085249','*_085603','*_085916']),('tat',['*'])):
        fs=[f for z in g for f in sorted(glob.glob('c/%s.pk'%z))]; X=sum(Pool(4).map(mot7,fs),[]); n=len(X)
        print('==',ten,n,'sat that <=.35: %.0f%%'%(100*sum(x[1]<=.35 for x in X)/n))
        for k,nm in((3,'ra TAM o sach tu cho bam'),(4,'ra DIEM tu cho bam'),(5,'ra DIEM tu GOC')):
            q=[x[k] for x in X if x[k] is not None]; print('  ',nm,'co',len(q),'giay tv %.3f p75 %.3f'%(st.median(q),sorted(q)[int(len(q)*.75)]))
        for bien in (.12,.17,.2):
            u=[]
            for x in X:
                b=[z for z in(x[4],x[5]) if z is not None]
                if not b: u.append(x[1]); continue
                u.append(min(x[1],max(.2,min(b)+bien-.0)-.0 if min(b)+bien>.29 else .2))
            print('   neu ra diem nua o, chua bien %.2f s: hien <=.35 la %.0f%%, tv %.2f'%(bien,100*sum(z<=.35 for z in u)/n,st.median(u)))
