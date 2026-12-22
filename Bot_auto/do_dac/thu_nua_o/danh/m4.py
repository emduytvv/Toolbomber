from m1 import *
from hh import *
# Bong dieu khien: dat -> kich -> no; luc nao than DA ngoai thuoc
A=[]
for d in tat():
    M=d['M'];T=[m[0] for m in M];Lt=[z[0] for z in d['L']]
    for e in d['SK']:
        if e['sk']!='pro_mon' or e['kieu']!='kip' or not e.get('dat_kich'): continue
        t0=e['t']-e['dat_kich']; o=e['o']; j=bisect.bisect_left(T,t0); me=M[j][2]
        if not me: continue
        lu=d['L'][bisect.bisect_right(Lt,t0)-1][1]; R_=phu_nho(lu,o,min(me[7] or 8,14))[0]
        ra={}
        for m in M[j:j+120]:
            if m[0]>t0+.9 or not m[2]: break
            S=nua_o.chong(m[2][0],m[2][1],R_)
            for ng in(316,256):
                if S<ng and ng not in ra: ra[ng]=m[0]-t0
        A.append((e['dat_kich'],ra.get(316),ra.get(256),e.get('loi'),d['ten'],vt(*me[:2])[1:]))
q=lambda l:[round(sorted(l)[int(len(l)*p)],3) for p in(.1,.25,.5,.75,.9)]
print('kip n',len(A),'dat->kich',q([a[0] for a in A]),'than ra <316',q([a[1] for a in A if a[1] is not None]),'<256',q([a[2] for a in A if a[2] is not None]))
print('cho thua (kich - max(ra256,.12))',q([a[0]-max(a[2],.12) for a in A if a[2] is not None]))
A24=[a for a in A if a[4][:11]=='20261222_15']; print('lo24',q([a[0] for a in A24]),q([a[2] for a in A24]))
