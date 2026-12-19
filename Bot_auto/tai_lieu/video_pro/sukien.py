import numpy as np,glob,json,sys
def L(v):
    fs=sorted(glob.glob('o_%s_*.npz'%v));D=[np.load(f) for f in fs];o={k:np.concatenate([d[k] for d in D]) for k in ('S','TI','CO','ts')};o['D']=np.concatenate([np.load(f)['S'] for f in sorted(glob.glob('d_%s_*.npz'%v))])
    if v=='v3':
        g=~((o['ts']>161.42)&(o['ts']<162.80));o={k:x[g] for k,x in o.items()}  # doan video nhay toi tuong lai
    return o
def bom(v):
    d=L(v);ts=d['ts'];dt=np.diff(ts,prepend=ts[0]);tt=np.cumsum(np.where(dt>.3,.02,dt));S=np.concatenate([d['S'],np.clip(d['D'][:,None]*1.35,0,1)],1);tia=(d['TI']>.68)&(d['CO']>.55);out=[]
    for p in range(3):
        for r in range(13):
            for c in range(15):
                s=S[:,p,r,c];t=tia[:,r,c]; i=0;n=len(ts)
                if s.max()<.6: continue
                while i<n:
                    if s[i]>.55 and not t[i] and (i+1<n and s[i+1]>.5 and not t[i+1]):
                        # lui ve luc bat dau nhin thay (bi nguoi che)
                        a=i
                        while a>0 and s[a-1]>.2 and s[a-1]<=s[a]+.05 and not tia[a-1,r,c] and tt[i]-tt[a-1]<.4: a-=1
                        j=i;last=i;end=None;pk=0
                        while j<n:
                            if t[j]: end='no';break
                            if s[j]>.4: last=j;pk=max(pk,s[j])
                            elif tt[j]-tt[last]>.35: end='mat';break
                            j+=1
                        te=ts[j] if end=='no' else ts[last]
                        if te-ts[a]>.12 and pk>.7: out.append(dict(p='ABD'[p],c=c,r=r,t0=float(ts[a]),t1=float(te),het=end or 'cat',pk=float(pk)))
                        i=max(j,i+1)
                    else: i+=1
    out.sort(key=lambda b:b['t0'])
    D=[b for b in out if b['p']=='D'];out=[b for b in out if b['p']=='D' or not any(d['c']==b['c'] and d['r']==b['r'] and min(d['t1'],b['t1'])-max(d['t0'],b['t0'])>.6*(b['t1']-b['t0']) for d in D)]
    return out
if __name__=='__main__':
    for v in ['v1','v2','v3']:
        B=bom(v);json.dump(B,open('bom_%s.json'%v,'w'))
        for p in 'ABD':
            X=[b for b in B if b['p']==p];l=np.array([b['t1']-b['t0'] for b in X if b['het']=='no'])
            print(v,p,len(X),'mat',sum(b['het']!='no' for b in X),'doi',np.histogram(l,[0,.25,.5,.75,1,1.5,2,2.5,2.7,2.8,2.9,3,3.1,3.2,3.4,9])[0].tolist())
