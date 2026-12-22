"""so2.py : so ghep cap goc vs moi, dem rieng qua cuoi loi >= .08. doc file ks3 (co SK)"""
import json,sys,math
from collections import Counter
K=lambda z:(z['lech'],z['tran'],z['g'],z['pt'])
def doc(fs,co):
    R={}
    for f in fs.split(','):
        for l in open(f):
            z=json.loads(l)
            if (z['co']=='that:{}')==(co=='goc'): R[K(z)]=z
    return R
def manh(z):
    """so vong du 2 qua co qua cuoi loi >= .08; so qua cuoi (moi K) >= .08"""
    v=0;q=0;m=0
    for n,t,k in z['SK']:
        if n=='pro_vong_tha' and k['k']==k['K']: m=k['loi']>=.08; q+=m; v+=m and k['K']==2
    return v,q
B,V=doc(sys.argv[1],'goc'),doc(sys.argv[2],'moi'); ks=[k for k in B if k in V]
def dong(ten,ks):
    if not ks: return
    def s(f):
        a=[f(B[k]) for k in ks]; b=[f(V[k]) for k in ks]; d=math.sqrt(sum((y-x)**2 for x,y in zip(a,b))); return '%d->%d (z %+.1f)'%(sum(a),sum(b),(sum(b)-sum(a))/d if d else 0)
    X=lambda q:lambda z:z['X'].get(q,0)
    print(ten,'n',len(ks),'| v2 manh',s(lambda z:manh(z)[0]),'| v2',s(X('v2')),'| sat35',s(X('sat35')),'/',s(X('sat')),'| goc noi',s(X('goc_noi')),'/',s(X('goc')),'| trung',s(X('t316')),'| lo',s(X('v_lo_gio')),'| dinh',s(X('dinh')),'| bi',s(X('het')))
    st=lambda z:2*(z['X'].get('dinh',0)>0)+(z['X'].get('het',0)>0)
    x=[(k[1],k[2],V[k]['cx']) for k in ks if st(V[k])>st(B[k])]; t=[(k[1],k[2]) for k in ks if st(V[k])<st(B[k])]
    if x or t: print('    XAU',x,'TOT',t)
for l in sorted({k[0] for k in ks}): dong('moc %g'%l,[k for k in ks if k[0]==l])
dong('GOP',ks)
