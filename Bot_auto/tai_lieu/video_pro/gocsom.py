from cum import *; from sukien import L
for v in ('v1','v2','v3'):
    B,E=nap_bom(v);d=L(v);ts=d['ts'];ti=(d['TI']>.5);o=[]
    for e in sorted(E,key=lambda e:e['t']):
        b=B[e['goc']]
        if b['song']>=1.9: continue
        w=(ts>b['t1']-.4)&(ts<b['t1']+.25);T=ts[w];nb=[]
        for dc,dr in ((1,0),(-1,0),(0,1),(0,-1)):
            for k in (1,2,3):
                c,r=b['c']+dc*k,b['r']+dr*k
                if 0<=c<15 and 0<=r<13:
                    q=ti[w][:,r,c]; s=d['S'][w][:,:,r,c].max(1)>.55
                    q=q&~s
                    if q.any(): nb.append((T[q.argmax()]-b['t1'],dc*k,dr*k))
        nb.sort();m=nb[0] if nb else None
        o.append((round(b['t1'],2),b['p'],b['c'],b['r'],round(b['song'],2),len(e['ds']),None if not m else (round(float(m[0])*1000),m[1],m[2])))
    print(v,len(o),'co tia den truoc:',sum(1 for x in o if x[6] and x[6][0]<-20));print([x for x in o if not(x[6] and x[6][0]<-20)])
