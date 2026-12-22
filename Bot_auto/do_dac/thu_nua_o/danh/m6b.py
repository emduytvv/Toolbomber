# vong 2 qua BO SAU QUA 1: neu nghi theo diem nua o (thuoc dinh) thi co kip dat qua cuoi + co cho tru khong?
from m1 import *
from hh import *
from collections import deque
def tim(lu,bo,x,y,v,han,dieu,som=()):
    """BFS luoi 2 px tu (x,y); than (hop 40x40) chi duoc cham o trong; tra [(t,px,py)] diem thoa dieu, som nhat truoc"""
    o0=vt(x,y)[0]; dau0={r*15+c for c in(int((x-19)//40),int((x+19)//40)) for r in(int((y-19)//40),int((y+19)//40)) if 0<=c<15 and 0<=r<13}
    def ok(px,py):
        if not(20<=px<=580 and 20<=py<=500): return False
        for c in {int((px-19)//40),int((px+19)//40)}:
            for r in {int((py-19)//40),int((py+19)//40)}:
                j=r*15+c
                if lu[j]!='0' or (j in bo and j not in dau0): return False
        return True
    n0=(0,0); th={n0}; hq=deque([(0,0,0)]); ra=[]
    while hq:
        a,b,k=hq.popleft(); t=k*2/v
        if t>han: break
        px,py=x+2*a,y+2*b
        if dieu(px,py,t): ra.append((t,px,py)); 
        if len(ra)>=1: return ra
        for da,db in((0,1),(1,0),(-1,0),(0,-1)):
            q=(a+da,b+db)
            if q in th or not ok(x+2*q[0],y+2*q[1]) or som and nua_o.chong(x+2*q[0],y+2*q[1],som)>=256: continue
            th.add(q); hq.append((*q,k+1))
    return ra
def mot(f):
    d=pickle.load(open(f,'rb')); M=d['M'];T=[m[0] for m in M];Lt=[z[0] for z in d['L']]; mat={}
    for m in M:
        for b in m[4]: mat[b[0]]=m[0]
    cho=None; X=[]
    for e in d['SK']:
        if e['sk']=='pro_vong_tha': cho=e if e['k']==1 and e['K']==2 else None
        if e['sk']!='pro_vong' or e.get('tha')!=1 or e.get('du')!=2: continue
        if cho is None or e['t']-cho['t']>.6: continue
        no=cho['t']+cho['w']+.09; t=e['t']; j=bisect.bisect_right(T,t)-1; m=M[j]; me=m[2]
        if not me: continue
        lu=d['L'][bisect.bisect_right(Lt,t)-1][1]; bo={b[2]*15+b[1]:b for b in m[4]}; v=toc(me[8]); O=e['o']; suc=min(me[7] or 8,14)
        # tia that tu luc cum no toi het
        j1=bisect.bisect_left(T,no-.1); j2=bisect.bisect_right(T,no+.9); V=set()
        # tia nay ve sau (moi dot trong 0,9 s sau no) + chu thap qua cuoi gia dinh
        for z in M[j1:j2:3]: V|=z[5]
        som=set()
        for z in M[j:j1:3]: som|=z[5]
        C2=set(phu_nho(lu,O,suc)[0])
        # 1) toi cho bam trong o O (bom chac o O: lech <=18, y tu -20..+14)
        def bam(px,py,tt):
            o,dx,dy=vt(px,py); return o==O and abs(dx)<=18 and -18<=dy<=14
        a=tim(lu,set(bo),*me[:2],v,.6,bam,som)
        if not a: X.append((d['ten'],e,'khong toi o')); continue
        tt,px,py=a[0]; t_bam=t+tt; con=no-t_bam
        # 2) cho tru bang DIEM (thuoc co bien) va cho tru bang TAM O sach
        Va=V|C2; b2=set(bo)
        diem=tim(lu,b2,px,py,v,max(con-.03,0),lambda a,b,q: not nua_o.dinh(a,b,Va,0),som)
        tam=tim(lu,b2,px,py,v,max(con-.03,0),lambda a,b,q: vt(a,b)[0] not in Va and abs(vt(a,b)[1])<=8 and abs(vt(a,b)[2])<=6,som)
        X.append((d['ten'],e,'con %.2f'%con,con>=.29,bool(diem),bool(tam),diem and round(con-diem[0][0],2),tam and round(con-tam[0][0],2),e['vi'],e['bac']))
    return X
if __name__=='__main__':
    from multiprocessing import Pool
    for ten,g in (('lo24',['*_152551','*_152905','*_153220']),('tat',['*'])):
        fs=[f for z in g for f in sorted(glob.glob('c/%s.pk'%z))]; X=sum(Pool(4).map(mot,fs),[])
        X=[x for x in X if x[1]['vi'] not in('xong',)]
        print('==',ten,'bo sau qua 1:',len(X),Counter(x[1]['vi']+'/'+x[1]['bac'] for x in X).most_common(8))
        Y=[x for x in X if len(x)>3]; print(' khong toi duoc o qua 2 trong 0,6s:',len(X)-len(Y),' con gio bam (goc>=.29 luc bam):',sum(x[3] for x in Y))
        Z=[x for x in Y if x[3]]; print(' trong so con gio: tru DIEM nua o',sum(x[4] for x in Z),' tru TAM o sach',sum(x[5] for x in Z),' ; chi DIEM moi co',sum(x[4] and not x[5] for x in Z), ' khong gi',sum(not x[4] and not x[5] for x in Z))
        for ng in(.15,.2,.25): print('   du >= %.2f: diem %d / %d, tam o %d'%(ng,sum(bool(x[6]) and x[6]>=ng for x in Z),len(Z),sum(bool(x[7]) and x[7]>=ng for x in Z)))
        w=[x[6]-x[7] for x in Z if x[6] and x[7]]; print('   du tv diem %.2f tam %.2f, hon tv %.3f'%(st.median(x[6] for x in Z if x[6]),st.median(x[7] for x in Z if x[7]),st.median(w)))
