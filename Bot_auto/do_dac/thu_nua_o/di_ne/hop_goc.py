"""luc dang o khe cot roi doi sang di ngang (va nguoc lai): than dang o san khe kia chua? + thoi gian tu cho re toi luc len khe (lo 24, ban ghi that)"""
import sys; sys.path[:0]=['/Users/duy/Toolbomber/Bot_auto/cham','/Users/duy/Toolbomber/Bot_auto/do_dac']
import do_buoc2 as b, bang_diem as bd
from collections import Counter
X=Counter(); tg=[]
for t in('152551','152905','153220'):
    v,_,_=b.doc(bd.file_(t)); v=[p for p in v if p[5]<=14]
    for p,q in zip(v,v[1:]):
        if p[6]!=q[6] and q[6] in('doc','ngang') and p[6] in('doc','ngang') and q[0]-p[0]<.1:
            c,r,dx,dy=b.vi_tri(q[2],q[3]); k='doc->ngang' if q[6]=='ngang' else 'ngang->doc'; X[k]+=1
            X[k+' san khe moi']+= 6.2<=dy<16 if q[6]=='ngang' else abs(dx)>=15
print(X)
