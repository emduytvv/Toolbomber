import sys,statistics as st
sys.path.insert(0,'cham'); import do_buoc2 as b, bang_diem as bd
from collections import Counter
from multiprocessing import Pool
# moi lan doi truc (doc<->ngang): than lech bao nhieu so voi khe cua truc MOI luc bat dau chay; quang chay dai bao nhieu; len duong khong
def f(t):
    vet,_,_=b.doc(bd.file_(t)); C=Counter(); run=None; R=[]
    for p,q in zip(vet,vet[1:]):
        if p[5]>14: run=None; continue
        mv=p[6]
        if mv=='yen': continue
        _,_,dx,dy=b.vi_tri(p[2],p[3]); on=bool(b.loai(p)); dt=min(q[0]-p[0],.1)
        if run is None or run['mv']!=mv: 
            run=dict(mv=mv,l0=dx if mv=='doc' else dy,s=0.,t=0.,on=0.); R.append(run)
        run['t']+=dt; run['on']+=dt*on; run['s']+=abs(q[2]-p[2])+abs(q[3]-p[3])
    return R
if __name__=='__main__':
    with Pool(2) as p: R=[z for r in p.map(f,sys.argv[1:]) for z in r]
    T=sum(z['t'] for z in R); print('so quang',len(R),'giay',round(T,1),'dai giua px',round(st.median(z['s'] for z in R),1))
    for a,c in((0,20),(20,40),(40,80),(80,999)):
        q=[z for z in R if a<=z['s']<c]; t=sum(z['t'] for z in q); print('quang %d-%d px: %d quang, %.0f%% thoi gian, tren khe %.0f%%'%(a,c,len(q),100*t/T,100*sum(z['on'] for z in q)/max(t,.01)))
    for mv,lo,hi in(('doc',15,99),('ngang',6.2,16)):
        q=[z for z in R if z['mv']==mv]; san=[z for z in q if (abs(z['l0'])>=lo if mv=='doc' else lo<=z['l0']<hi)]
        print(mv,'bat dau da san o khe: %.0f%% so quang'%(100*len(san)/len(q)),'| khong san ma sau do len duoc khe: %.0f%%'%(100*sum(z['on']>0 for z in q if z not in san)/max(1,len(q)-len(san))))
