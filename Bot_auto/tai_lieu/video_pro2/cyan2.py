import numpy as np,cv2,sys
def candidatos(F,T,ov=None,dmin=1.6,usar_nho=False):
    n=len(T); lit=F>0.42; out=[]
    small=np.zeros_like(lit)
    for i in range(n):
        m=(F[i]>0.30).astype(np.uint8)
        k,lab,st,cen=cv2.connectedComponentsWithStats(m,connectivity=4)
        for j in range(1,k):
            if st[j,4]<=2:
                small[i][lab==j]=True
    ok=lit if not usar_nho else lit&small
    for r in range(13):
        for c in range(15):
            on=ok[:,r,c]; i=0
            while i<n:
                if on[i]:
                    j=i
                    while j+1<n and (on[j+1] or (j+2<n and on[j+2]) or (j+3<n and on[j+3])): j+=1
                    d=T[j]-T[i]
                    if d>=dmin and (ov is None or T[i]<ov): out.append((float(T[i]),float(T[j]),c,r,float(F[i:j+1,r,c].mean())))
                    i=j+1
                else: i+=1
    out.sort()
    # gop cac o ke nhau cung thoi gian
    G=[]
    for t0,t1,c,r,m in out:
        for g in G:
            if abs(g[0]-t0)<0.8 and abs(g[1]-t1)<0.8 and abs(g[2]-c)<=1 and abs(g[3]-r)<=1: break
        else: G.append([t0,t1,c,r,m])
    return G
if __name__=='__main__':
    d=np.load('cyan_tmp.npz'); 
    for g in candidatos(d['F'],d['T']): print(g)
