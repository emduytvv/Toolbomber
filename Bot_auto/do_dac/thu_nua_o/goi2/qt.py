import gzip,json,sys,glob
from collections import Counter
R='/Users/duy/Toolbomber/.claude/worktrees/agent-adcf345296014518c/Bot_auto/do_dac/ban_ghi/'
def doc(t):
    S=[]
    with gzip.open(glob.glob(R+'2026*_%s_pro.jsonl.gz'%t)[0],'rt') as f:
        for l in f:
            if '"sk":"' in l[:60]:
                z=json.loads(l)
                if z['sk'] in('pro_vong','pro_vong_tha','pro_don'): S.append(z)
    return S
for lo,ts in(('lo24',('152551','152905','153220')),('lo21',('085249','085603','085916'))):
    B=Counter();A=Counter();P=Counter();TU=[];DU=Counter()
    for t in ts:
        S=doc(t); tha=None
        for z in S:
            if z['sk']=='pro_vong_tha': tha=z; continue
            if z['sk']!='pro_vong': continue
            if z['tha']==0:
                B[(z['du'],z['vi'])]+=1
                if z['vi']=='khong_muc_tieu' and z['du']==2: P[round(min(z['p'],.5),1)]+=1
            elif z['du']==2:
                A[(z['tha'],z['vi'],z['bac'])]+=1
                if z['tha']==1 and tha: TU.append((t,round(z['gio'],2),z['vi'],z['bac'],'sau %.2f'%(z['t']-tha['t']),'goc con %.2f'%(tha['t']+tha['w']+.09-z['t'])))
    print(lo,'BO TRUOC',dict(B)); print(' p luc nhan cua khong_muc_tieu',sorted(P.items())); print(' DA BAM',dict(A)); 
    if lo=='lo24': [print('  ',x) for x in TU]
