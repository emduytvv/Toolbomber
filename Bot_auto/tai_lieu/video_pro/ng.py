import pickle,glob,numpy as np
def N(v):
    R=[]
    for f in sorted(glob.glob('n_%s_*.pkl'%v)): R+=pickle.load(open(f,'rb'))
    if v=='v3': R=[r for r in R if not 161.42<r[0]<162.80]
    t=np.array([r[0] for r in R]);o={'t':t}
    for p,k in (('A',1),('B',5)):
        o[p]=dict(s=np.array([r[k] for r in R]),x=np.array([r[k+1] for r in R],float),y=np.array([r[k+2] for r in R],float)-2,d=np.array([r[k+3] for r in R]))
    return o   # y: -40 (le) , tam = dinh+38 => y_ban = y-40
if __name__=='__main__':
    import sys
    for v in sys.argv[1:]:
        n=N(v)
        for p in 'AB':
            g=n[p]['s']>=.55;t=n['t'];print(v,p,'bam duoc %.1f%%'%(100*g.mean()))
            # mod 40
            for d in 'FBLR':
                q=g&(n[p]['d']==d);x=(n[p]['x'][q]%40);y=(n[p]['y'][q]%40);print(d,q.sum(),'x',np.histogram(x,range(0,41,4))[0].tolist(),'y',np.histogram(y,range(0,41,4))[0].tolist())
            i=0;L=[]
            while i<len(t):
                if not g[i]:
                    j=i
                    while j<len(t)-1 and not g[j]: j+=1
                    if t[j]-t[i]>.45: L.append('%.1f-%.1f@%d,%d'%(t[i],t[j],n[p]['x'][max(0,i-1)]//40,(n[p]['y'][max(0,i-1)]-40)//40))
                    i=j
                i+=1
            print('mat:',L)
