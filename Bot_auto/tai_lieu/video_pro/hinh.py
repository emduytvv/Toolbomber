# b: hinh cum, khoang cach / huong so voi dich; c: noi may goc; khoang trong khong noi
from dl import *; import io,contextlib,collections,json
from dem import tam,q
with contextlib.redirect_stdout(io.StringIO()):
    from hoso import DN,duong
def hinh(c):
    if len(c)==1: return 'le'
    s=[(b[0]-a[0],b[1]-a[1]) for a,b in zip(c[:-1],c[1:])]
    xs={u[0] for u in c};ys={u[1] for u in c}
    lien=all(max(abs(x),abs(y))<=1 for x,y in s)
    if len(ys)==1: return 'hang' if lien else 'hang co khe'
    if len(xs)==1: return 'cot' if lien else 'cot co khe'
    if all(abs(x)==1 and abs(y)==1 for x,y in s): return 'cheo'
    if len(c)>=4 and len(xs)==2 and len(ys)==2 and lien: return 'vuong'
    if lien:
        turns=sum((s[i][0]*s[i+1][0]+s[i][1]*s[i+1][1])==0 for i in range(len(s)-1))
        d=sum(abs(x)==1 and abs(y)==1 for x,y in s)
        return 'bac thang' if (turns>=2 or (d and len(c)>2)) else ('chu L' if turns==1 and d==0 else 'bac thang')
    return 'roi rac (cach o)'
T=collections.OrderedDict();TT={}
for v,k,a,b,w,l in TRAN:
    P,B,E,d=tat(v);t=P['t'];bd=BATDAU[k];G=duong(k)
    for p in 'AB':
        o='B' if p=='A' else 'A'
        X=sorted([z for z in B if z['chu']==p and a<=z['t0']<=b],key=lambda z:z['t0']);C=[];
        for z in X:
            if C and z['t0']-C[-1][-1]['t0']<=.6: C[-1].append(z)
            else: C.append([z])
        H=collections.Counter(hinh([(z['c'],z['r']) for z in c]) for c in C if c[0]['t0']>bd+20);Hq=collections.Counter();[Hq.update({hinh([(z['c'],z['r']) for z in c]):len(c)}) for c in C if c[0]['t0']>bd+20]
        kc=[];hg=collections.Counter();goc=collections.Counter()
        for z in X:
            if z['t0']<bd+20: continue
            i=np.searchsorted(t,z['t0']);j=np.searchsorted(t,z['t0']-.25)
            x,y=P[o]['x'],P[o]['y']
            if i<len(t) and np.isfinite(x[i]):
                dx,dy=z['c']*40+20-x[i],z['r']*40+20-y[i];kc.append((abs(dx)+abs(dy))/40)
                if np.isfinite(x[j]):
                    vx,vy=x[i]-x[j],y[i]-y[j];m=np.hypot(vx,vy)
                    if m<15: hg['dich dung yen']+=1
                    else:
                        f=(dx*vx+dy*vy)/m;g=abs(dx*vy-dy*vx)/m;di=max(np.hypot(dx,dy),1)
                        # cat duong: tia (hang/cot) cua bom vuong goc huong chay, o truoc mat trong 1-5 o, tam toi duoc
                        if 20<f<220 and g<8*40 and g>30: hg['cat duong truoc mat']+=1
                        elif f>=20 and g<=30: hg['ngay truoc mat']+=1
                        elif f<-20: hg['sau lung']+=1
                        else: hg['ngang hong']+=1
            # noi may cum dang nam
            S=[u for u in B if u['t0']<z['t0'] and u['t1']>z['t0']+.02]
            R0=7
            def thay(u,c,r):
                if u['c']!=c and u['r']!=r: return False
                n=max(abs(u['c']-c),abs(u['r']-r))
                if n>R0: return False
                return all((u['c']+int(np.sign(c-u['c']))*m,u['r']+int(np.sign(r-u['r']))*m) in G for m in range(1,n))
            V=[u for u in S if thay(u,z['c'],z['r'])]
            # tach thanh cum rieng (chua noi voi nhau)
            gr=[]
            for u in V:
                for g2 in gr:
                    if any(thay(u,w2['c'],w2['r']) for w2 in g2): g2.append(u);break
                else: gr.append([u])
            goc[min(len(gr),3)]+=1
        n=sum(H.values());print(k,TEN[v][p],'THANG' if p==w else 'THUA','| cum sau 20 s:',n,{h:'%d%%'%(100*c/n) for h,c in H.most_common()},'| co cum tb %.1f'%np.mean([len(c) for c in C if c[0]['t0']>bd+20]))
        print('    cach dich (o, Manhattan)',q(kc),'| huong',{h:'%d%%'%(100*c/max(1,sum(hg.values()))) for h,c in hg.most_common()},'| noi vao so cum dang co: 0:%d 1:%d 2:%d 3+:%d'%tuple(goc[i] for i in range(4)))
        for h,c in H.items(): TT.setdefault('W' if p==w else 'L',collections.Counter())[h]+=c
        # khoang trong khong noi
        cap=0;lo=[]
        m0=np.searchsorted(t,bd+20);m1=np.searchsorted(t,b);last=-9;co=0;bo=0;vd=[]
        on=0
        for i in range(m0,m1,2):
            u=t[i];xa,ya,xo,yo=P[p]['x'][i],P[p]['y'][i],P[o]['x'][i],P[o]['y'][i]
            if not np.isfinite(xa+xo): continue
            mine=sum(z['t0']<=u<z['t1'] for z in X);capn=max([sum(z['t0']<=s['t0']<z['t1'] for z in X) for s in X if s['t0']<=u] or [0])
            if capn-mine<2: continue
            c,r=int(xa//40),int(ya//40);co_,ro=int(xo//40),int(yo//40)
            def th(c1,r1,c2,r2,R0=7):
                if c1!=c2 and r1!=r2: return False
                n=max(abs(c1-c2),abs(r1-r2))
                return 0<n<=R0 and all((c1+int(np.sign(c2-c1))*m,r1+int(np.sign(r2-r1))*m) in G for m in range(1,n))
            g=[z for z in B if .25<z['t1']-u<.8 and z['t0']<u and th(c,r,z['c'],z['r']) and not th(z['c'],z['r'],co_,ro)]
            if g and th(c,r,co_,ro):
                if u-last>1: 
                    dat=any(u-.05<=z['t0']<=u+.35 for z in X);co+=1;bo+=not dat
                    if not dat: vd.append(round(float(u),1))
                last=u
        print('    co hoi noi sat no (goc con .25-.8 s, dung thang hang goc + dich, con >=2 suat):',co,'bo qua',bo,vd)
print({k:{h:'%d%%'%(100*c/sum(C.values())) for h,c in C.most_common()} for k,C in TT.items()},{k:sum(C.values()) for k,C in TT.items()})
