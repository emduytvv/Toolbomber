exec(open('m9.py').read().split("S=Counter();X=")[0])
def hop(t):
    vet,sk,sp=b2.doc(bd.file_(t)); K={'noi':[],'goc':[],'mon':[]}
    for e in sk:
        if e['sk']=='pro_vong_tha': K['noi'].append((e['t']-.35,e['t']+.3))
        if e['sk']=='pro_don' and e['kieu']=='mua': K['goc'].append((e['t']-.3,e['t']+.3))
        if e['sk']=='pro_kip_bam': K['mon'].append((e['t']-.3,e['t']+.35))
        if e['sk']=='pro_mon' and e['kieu']=='dinh': K['mon'].append((e['t']-.6,e['t']+.3))
    R=Counter()
    for p,q in zip(vet,vet[1:]):
        dt=min(q[0]-p[0],.1); a,b,c=p[8]
        if p[5]>14 or not((a or b) if p[6]=='doc' else c if p[6]=='ngang' else (a or b or c)): continue
        R['mau']+=dt
        if b2.loai(p): R['tren']+=dt; continue
        w=[k for k in K if any(u<=p[0]<=v for u,v in K[k])]
        R['ngoai: '+('+'.join(w) or 'khong lien quan danh')]+=dt
    return R
S=Counter()
for t in NEN: S+=hop(t)
for k,v in S.most_common(): print(k,round(v,1),'%.1f%%'%(100*v/S['mau']))
