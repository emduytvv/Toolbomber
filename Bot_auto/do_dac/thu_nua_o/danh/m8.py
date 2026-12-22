from m1 import *
from hh import *
def so(ds,ten):
    C=Counter(); G=Counter()
    for d in ds:
        M=d['M'];T=[m[0] for m in M]; dat=[(e['t'],e['o']) for e in d['SK'] if e['sk']=='dat']; dau={};mat={}
        for m in M:
            for b in m[4]: dau.setdefault(b[0],(m[0],b[2]*15+b[1])); mat[b[0]]=m[0]
        cua={i for i,(t,o) in dau.items() if any(0<=t-a<.3 and o==q for a,q in dat)}
        # may dung vat
        n0=0
        for m in M[::12]:
            for e in m[3]:
                if not e[3] or e[4] or e[5]: continue
                _,dx,dy=vt(e[1],e[2]); C['may n']+=1; C['may '+nhom(dx,dy)]+=1
        # moi lan bom minh no (gop trong .03 s)
        no=sorted(mat[i] for i in cua); gop=[]
        for t in no:
            if not gop or t-gop[-1]>.05: gop.append(t)
        for t in gop:
            j=bisect.bisect_right(T,t+.012); 
            if j+8>=len(M): continue
            tia=set()
            for z in M[j:j+8]: tia|=z[5]
            if not tia: continue
            m=M[j]
            for e in m[3]:
                if not e[3] or e[4] or e[5] or e[6] or e[7]: continue
                S=nua_o.chong(e[1],e[2],tia); 
                if S<=0: continue
                o,dx,dy=vt(e[1],e[2]); mask=o in tia
                g='trong tia (o)' if mask else 'ngoai tia (o)'
                G[(g,'du 316' if S>=316 else 'hut vi than vat')]+=1
                k=M[min(j+60,len(M)-1)]; q={z[0]:z for z in k[3]}.get(e[0]); 
                G[(g,'du 316' if S>=316 else 'hut vi than vat','dinh that')]+=bool(q and (q[5] or q[7]))
    print('==',ten); n=C['may n']; print('  may dung/di o the:',{k[4:]:'%.0f%%'%(100*v/n) for k,v in C.items() if k!='may n'}); 
    for k in sorted(G): print('  ',k,G[k])
so(lo(NEN),'lo24'); so(tat(),'tat')
