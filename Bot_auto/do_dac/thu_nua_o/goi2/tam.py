"""tam.py TRAN ID GIO o... : trong ban ghi THAT: pw ghi cua bom ID, suc nguoi, va tia that quanh luc no"""
import sys,os
R=os.environ['GOC_BA']; sys.path[:0]=[R+'/nao_pro/do']; os.chdir(R+'/nao_pro/do'); sys.dont_write_bytecode=True
import canh,glob
t,i,g=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]); C=canh.Canh(sorted(glob.glob(R+'/do_dac/ban_ghi/2026*_%s_pro.jsonl.gz'%t))[0])
P=set(); 
for s in C.S:
    for b in s['bong']:
        if b[0]==i: P.add((b[1],b[2],b[5],b[6]))
print('bom',i,'(c,r,pw,kieu)',P,'pw san gia dung',C.pw[i] or 8)
o0=next(iter(P)); T={}
for s in C.S:
    if g-.05<=s['gio']<=g+.8:
        for z in s['tia']:
            if z[1]==o0[1] or z[0]==o0[0]: T.setdefault((z[0],z[1]),round(s['gio'],2))
print('tia that cung hang / cot bom:',sorted(T.items()))
s=min(C.S,key=lambda s:abs(s['gio']-g)); print('nguoi',[(n['ma'] if 'ma' in n else n['id'][-3:],n['suc'],n['radar'] if 'radar' in n else None,n['minh']) for n in s['nguoi']])
m=C.mat[i]; k=next(j for j,s in enumerate(C.S) if s['t']>=m); print('hien gio %.2f mat gio %.2f'%(next(s['gio'] for s in C.S if any(b[0]==i for b in s['bong'])),C.S[k]['gio']))
U={}
for s in C.S[k:k+60]:
    for z in s['tia']:
        if z[1]==o0[1] or z[0]==o0[0]: U.setdefault((z[0],z[1]),round(s['gio'],2))
print('tia that sau khi mat:',sorted(U.items(),key=lambda a:a[1]))
