# e, f + 4 diem timing
from dl import *; import json,sys
from dem import q
NAP_BOC={'V1':(41.8,42.6)}
def o_(P,p,i): 
    x,y=P[p]['x'][i],P[p]['y'][i]; return (int(x//40),int(y//40)) if np.isfinite(x) else None
CA=[];KQ={}
def dot_no(d,ts):
    # cac lan mot o co tia: (o, vao, tat) dung nguong .5, gop khe <=80ms
    H=d['TI']>.55;S=d['S'].max(1)>.55;H=H&~S if v!='v2' else H;R={}
    for r in range(13):
        for c in range(15):
            h=H[:,r,c];i=np.where(np.diff(np.r_[0,h.astype(int),0])!=0)[0];L=[]
            for a,b in zip(i[::2],i[1::2]):
                a0,b0=ts[a],ts[min(b,len(ts)-1)]
                if L and a0-L[-1][1]<.09: L[-1][1]=b0
                else: L.append([a0,b0])
            R[(c,r)]=[x for x in L if x[1]-x[0]>.12]
    return R
for v,k,a,b,w,l in TRAN:
    P,B,E,d=tat(v);t=P['t'];globals()['v']=v;D=dot_no(d,t);i0,i1=np.searchsorted(t,(a,b))
    dur=[y-x for L in D.values() for x,y in L if a<x<b and y-x<.9];
    for p in 'AB':
        x,y=P[p]['x'],P[p]['y'];ok=np.isfinite(x);ok[:i0]=0;ok[i1:]=0;dt=np.gradient(t);dt=np.clip(dt,0,.1)
        fx=np.abs((x%40)-20);fy=np.abs((y%40)-20)
        W=lambda m:100*np.nansum(dt[ok&m])/np.sum(dt[ok])
        r=dict(vat_ngang=W(fx>10),vat_doc=W(fy>10),vat_any=W((fx>10)|(fy>10)))
        som=[];muon=[];sat=[];song=[];cho=[];qua=0;vaolai=[]
        cell=[(int(x[i]//40),int(y[i]//40)) if ok[i] else None for i in range(len(t))]
        # tung o di vao / roi
        seq=[];cur=None
        for i in range(i0,i1):
            c=cell[i]
            if c is None: cur=None;continue
            if c!=cur: seq.append([c,t[i],t[i]]);cur=c
            else: seq[-1][2]=t[i]
        for c,ta,tb in seq:
            for s,e in D.get(c,[]):
                # bom phu o nay da co mat truoc khi roi o?
                if tb<=s and s-tb<3.0 and tb-ta>=0:
                    gan=[z for z in B if abs(z['t1']-s)<.45 and (z['c']==c[0] or z['r']==c[1]) and z['t0']<tb and z['t0']>ta-3.2]
                    if gan and not any(q0==c and s2>tb and s2<s for q0,s2,e2 in seq): som.append(s-tb)
                if ta<s and tb>=s-.0: song.append((s,e,c,ta,tb))
                if ta>=e-.02 and ta-e<3: 
                    if not any(q0==c and e<=s2<ta for q0,s2,e2 in seq): cho.append(ta-e)
                if s<ta<e-.0: vaolai.append((round(float(ta),2),c,round(float(e-ta),2)))
        # luc tia lan toi: khoang cach gan nhat tu tam nguoi toi o co tia, do tai moi khung co tia gan
        for e in E:
            te=e['t']
            if not(a<te<b): continue
            ii=np.searchsorted(t,te+.25)
            if ii>=len(t) or not ok[ii]: continue
            H=(d['TI'][np.searchsorted(t,te):ii+1]>.55).any(0)
            rr,cc=np.where(H)
            if len(rr)==0: continue
            dx=np.maximum(0,np.abs(cc*40+20-x[ii])-20);dy=np.maximum(0,np.abs(rr*40+20-y[ii])-20);m=np.hypot(dx,dy).min();sat.append(m/40)
        # song trong o co tia (tam nguoi nam trong o tia >=2 khung) 
        S2=[]
        for s,e,c,ta,tb in song:
            j=np.searchsorted(t,max(s+.06,ta));z=np.searchsorted(t,min(e-.05,tb))
            if z-j>=2:
                ox=np.nanmedian(x[j:z]%40-20);oy=np.nanmedian(y[j:z]%40-20)
                # tia ngang hay doc: dua vao o ke co tia
                S2.append((round(float(t[j]),2),c,round(float(ox)),round(float(oy)),round(float(t[z]-t[j]),2)))
        print(k,TEN[v][p],'| vat ngang %.0f%% doc %.0f%% mot trong hai %.0f%%'%(r['vat_ngang'],r['vat_doc'],r['vat_any']))
        sm=np.array(som);print('   roi o truoc luc tia toi (s) n=%d'%len(sm),q(sm),'<0.15:%d <0.3:%d <0.5:%d >1:%d'%tuple([(sm<z).sum() for z in (.15,.3,.5)]+[(sm>1).sum()]))
        ch=np.array(cho);print('   vao o sau khi tia tat (s) n=%d'%len(ch),q(ch),'<0.1:%d <0.3:%d >1:%d'%((ch<.1).sum(),(ch<.3).sum(),(ch>1).sum()))
        st=np.array(sat);print('   khoang cach toi mep tia luc no (o) n=%d'%len(st),q(st),'sat mep(<0.25 o) %.0f%% <1 o %.0f%%'%(100*(st<.25).mean(),100*(st<1).mean()))
        print('   dung trong o tia:',S2)
        print('   buoc vao o dang co tia:',vaolai)
        KQ[k+p]=dict(som=som,cho=cho,sat=sat)
    print('   [tia dac moi o: ',q(dur),']')
for p,ks in (('tat ca',[k for k in KQ]),('bo V2',[k for k in KQ if not k.startswith('V2')])):
    for m in ('som','cho','sat'):
        z=np.concatenate([KQ[k][m] for k in ks]);print(p,m,len(z),q(z))
json.dump({k:{m:[round(float(z),3) for z in u] for m,u in x.items()} for k,x in KQ.items()},open('timing.json','w'))
