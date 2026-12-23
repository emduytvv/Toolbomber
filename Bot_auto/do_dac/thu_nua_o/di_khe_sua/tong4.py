import sys,json,collections,math
def doc(f):
    r={}
    for l in open(f):
        if l.startswith('['): z=json.loads(l);r[z[0],z[1]]=collections.Counter(z[2])
    return r
A=[doc(f) for f in sys.argv[1:]];ks=sorted(set.intersection(*map(set,A)))
cot=('canh','trung','bom','v2','muon','dinh','bi','dinh8','bi8','rung','rung_goc','rung_phim','rung_phim_goc','dung','sat_ranh','phanh','lab_sai','lab')
print('ban nua_o bom/trung',*cot)
for f,a in zip(sys.argv[1:],A):
    X=collections.Counter()
    for k in ks: X.update(a[k])
    print(f.replace('.txt',''),'%.2f%%'%(100*X['tu']/max(X['mau'],1e-9)),'%.2f'%(X['bom']/max(X['trung'],1)),*[X[c] for c in cot])
if len(A)>1:
    for f,a in zip(sys.argv[2:],A[1:]):
        d=[a[k]['trung']-A[0][k]['trung'] for k in ks];print(f,'trung lech',sum(d),'giam',sum(x<0 for x in d),'tang',sum(x>0 for x in d),'z %.2f'%(sum(d)/max(1,math.sqrt(sum(x*x for x in d)))))
