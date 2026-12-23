"""gom cac dot 'dang lach vao khe' (ly do vao, thuoc noi chua o khe) -> so dot, dai bao lau, ket thuc the nao; va cua so 2,5 s nhieu nhat"""
import sys,json,bisect,collections
sys.path=[p for p in sys.path if 'scratchpad' not in p]; sys.path.insert(0,'/Users/duy/Toolbomber/Bot_auto/cham')
import do_buoc2 as d2, bang_diem as bd
S=sys.argv[1]; K=collections.Counter(); dai=[]; W=[]; G={}
for t in '095952 100307 100621'.split():
    N=json.load(open(S+t+'.json')); ts=[n[0] for n in N]; vet=d2.doc(bd.file_(t))[0]; R=[]
    for i,p in enumerate(vet[:-1]):
        if p[5]>14: continue
        dt=min(vet[i+1][0]-p[0],d2.DT_MAX); k=d2.loai(p); (a,b,c)=p[8]; mv=p[6]; co=(a or b) if mv=='doc' else c if mv=='ngang' else (a or b or c)
        n=N[max(bisect.bisect_right(ts,p[0])-1,0)]; R.append((p[0],p[1],p[2],p[3],mv,k,n[1],n[2],dt,co))
    G[t]=R; i=0
    while i<len(R):
        if R[i][6]=='vao' and not R[i][5]:
            j=i
            while j<len(R) and R[j][6]=='vao' and not R[j][5]: j+=1
            d=sum(r[8] for r in R[i:j]); sau=R[j] if j<len(R) else None; tr=R[i-1] if i else None
            if d>=.015: dai.append(d); K['truoc:'+(tr[5] or tr[6] if tr else '?'),'sau:'+((sau[5] and 'toi khe') or sau[6] if sau else '?')]+=1
            i=j
        else: i+=1
    # quang giu huong
    q=[]; h=None; t0=0
    for r in R:
        if r[4]!=h:
            if h in('doc','ngang'): q.append(r[0]-t0)
            h,t0=r[4],r[0]
    q.sort(); print(t,'quang giu mot truc: giua %.2f s, <0,15 s: %.0f%%'%(q[len(q)//2],100*sum(x<.15 for x in q)/len(q)),len(q))
    a=0; s=0.
    for b,r in enumerate(R):
        s+=r[8]*(r[6]=='vao' and not r[5] and bool(r[9]))
        while R[a][0]<r[0]-2.5: s-=R[a][8]*(R[a][6]=='vao' and not R[a][5] and bool(R[a][9])); a+=1
        W.append((round(s,2),t,round(R[a][1],2)))
dai.sort(); print('dot',len(dai),'tong %.1f'%sum(dai),'giua %.3f p90 %.3f'%(dai[len(dai)//2],dai[int(len(dai)*.9)]))
for k,v in K.most_common(16): print(k,v)
W.sort(reverse=True); c=[]
for w in W:
    if all(w[1]!=z[1] or abs(w[2]-z[2])>4 for z in c): c.append(w)
    if len(c)>11: break
print(c); json.dump(G,open(S+'nhip.json','w'))
