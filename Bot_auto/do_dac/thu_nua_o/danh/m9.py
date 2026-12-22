from m1 import *
sys_path=__import__('sys').path; sys_path[:0]=['/Users/duy/Toolbomber/Bot_auto/cham','/Users/duy/Toolbomber/Bot_auto/do_dac']
import do_buoc2 as b2, bang_diem as bd
def mot(t):
    vet,sk,sp=b2.doc(bd.file_(t)); TV=[p[0] for p in vet]; C=Counter(); X=defaultdict(list)
    can=[]
    for p,q in zip(vet,vet[1:]):
        dt=min(q[0]-p[0],.1); a,b,c=p[8]; co=p[5]<=14 and ((a or b) if p[6]=='doc' else c if p[6]=='ngang' else (a or b or c))
        on=bool(b2.loai(p)); can.append((p[0],dt,co,on)); C['mau']+=dt*co; C['tren']+=dt*co*on
    def ngoai(t0,t1): 
        i=bisect.bisect_left(TV,t0); s=0
        while i<len(can) and can[i][0]<t1: s+=can[i][1]*(can[i][2] and not can[i][3]); i+=1
        return s
    S=sk; v=[e for e in S if e['sk']=='pro_vong_tha']
    for i,e in enumerate(v): X['noi: .35 s truoc bam'].append(ngoai(e['t']-.35,e['t'])); X['noi: .3 s sau bam'].append(ngoai(e['t'],e['t']+.3))
    for e in S:
        if e['sk']=='pro_don' and e['kieu']=='mua': X['goc: .3 s truoc'].append(ngoai(e['t']-.3,e['t'])); X['goc: .3 s sau'].append(ngoai(e['t'],e['t']+.3))
        if e['sk']=='pro_kip_bam': X['kip: .3 truoc -> .35 sau dat'].append(ngoai(e['t']-.3,e['t']+.35))
        if e['sk']=='pro_mon' and e['kieu']=='dinh': X['dinh luot: .5 truoc -> .3 sau' if e.get('luot') else 'dinh khien: .6 truoc -> .3 sau'].append(ngoai(e['t']-(.5 if e.get('luot') else .6),e['t']+.3))
    return C,X
S=Counter();X=defaultdict(list)
for t in NEN:
    c,x=mot(t); S+=c
    for k in x: X[k]+=x[k]
print('mau %.1f tren %.1f%%'%(S['mau'],100*S['tren']/S['mau']))
for k in X: print('  %-34s n=%d tong %.1f s = %.1f%% mau; tb %.2f s'%(k,len(X[k]),sum(X[k]),100*sum(X[k])/S['mau'],sum(X[k])/len(X[k])))
