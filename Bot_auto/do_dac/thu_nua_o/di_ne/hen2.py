"""hen noi: song bao lau, tao luc con bao nhieu giay toi gio bam, ti le bam qua 1 theo khoang con lai; viec dang lam; phat lai"""
import pickle,sys,bisect
from collections import Counter,defaultdict
OUT='/private/tmp/claude-501/s/072625228524/scratchpad/viec_a/'
for lo in sys.argv[1:]:
    E=[];V=Counter();O=Counter()
    for ten in lo.split(','):
        N,TT,_=pickle.load(open(OUT+ten+'.pkl','rb')); W={};p=None
        for (t,n),(t2,_) in zip(N,N[1:]):
            if 'xy' not in n: continue
            dt=min(t2-t,.1); k=n['kh']
            if n['thung']>14: continue
            V['tong']+=dt
            if not k: V['khong hen']+=dt; continue
            V['co hen']+=dt; V['co hen, viec '+str(n['viec'])]+=dt
            if k[3]==0:
                V['truoc qua 1']+=dt; V['truoc qua 1, viec '+('noi' if n['viec']=='noi' else 'khac')]+=dt
            w=W.setdefault(round(k[0],3),dict(t0=t,t1=t,lead=k[1],kmax=0,o0=k[5],doi=0,o=k[5],toi=[]))
            w['t1']=t; w['kmax']=max(w['kmax'],k[3]); w['cuoi']=k[1]
            if k[5]!=w['o'] and k[3]==0: w['doi']+=1; w['o']=k[5]
            w['toi'].append((k[1],k[3]))
        E+=W.values()
    n=len(E); print('==',lo,'hen',n,'(tao rieng)'); m=V['tong']
    for a,b in V.most_common(): print('   %-34s %6.1f s %5.1f%%'%(a,b,100*b/m))
    def nh(f,ds):
        G=defaultdict(list)
        for w in E: G[f(w)].append(w['kmax']>0)
        for k in sorted(G): print('     ',ds,k,'n',len(G[k]),'bam qua 1 %.0f%%'%(100*sum(G[k])/len(G[k])))
    nh(lambda w:min(int(w['lead']/.25),6)*.25,'lap luc con (s)')
    print('   song con lai khi hen con x giay -> ti le cuoi cung bam qua 1')
    for x in(1.2,1.0,.8,.6,.5,.4,.3,.2,.1):
        ds=[w for w in E if w['toi'][0][0]>=x and any(z[0]<=x and z[1]==0 for z in w['toi']) or w['toi'][0][0]<x and False]
        if ds: print('      con %.1f s: n %d, bam %.0f%%'%(x,len(ds),100*sum(w['kmax']>0 for w in ds)/len(ds)))
    s=sorted(w['t1']-w['t0'] for w in E if w['kmax']==0); print('   hen bo truoc qua 1: %d, song p50 %.2f p90 %.2f, tong %.1f s; o noi doi >=1 lan: %.0f%%'%(len(s),s[len(s)//2],s[int(.9*len(s))],sum(s),100*sum(w['doi']>0 for w in E)/n))
