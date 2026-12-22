import pickle,glob,bisect,sys,statistics as st
from collections import Counter,defaultdict
def vt(x,y):
    c,r=int(x//40),int((y+4)//40); return r*15+c,x-(c*40+20),y-(r*40+20)
def lo(ds): return [pickle.load(open(glob.glob('c/*_%s.pk'%t)[0],'rb')) for t in ds]
NEN='152551 152905 153220'.split(); L21='085249 085603 085916'.split()
def tat(): return [pickle.load(open(f,'rb')) for f in sorted(glob.glob('c/*.pk'))]
def nhom(dx,dy):
    a=abs(dx)>=15; b=6.2<=dy<16; return 'goc' if a and b else 'cot' if a else 'hang' if b else 'giua' if abs(dx)<8 and abs(dy)<6.2 else 'lung'
def chay(ds,ten):
    C=defaultdict(Counter); W=defaultdict(lambda: defaultdict(list)); O=defaultdict(list)
    for d in ds:
        M=d['M']; T=[m[0] for m in M]; bom={}
        for m in M:
            for b in m[4]: bom.setdefault(b[0],(m[0],b[2]*15+b[1],b[5]))
        B=sorted(bom.values())
        S=d['SK']; v=[e for e in S if e['sk']=='pro_vong_tha']
        for i,e in enumerate(v): e['cuoi']=i+1==len(v) or v[i+1]['k']<=e['k']
        for i,e in enumerate(S):
            k=None
            if e['sk']=='pro_vong_tha': k='noi_cuoi' if e['cuoi'] else 'noi_truoc'
            elif e['sk']=='pro_don' and e['kieu']=='mua': k='goc_mua'
            elif e['sk']=='pro_kip_bam': k='kip_dat'
            elif e['sk']=='pro_mon': k='kich_'+e['kieu']+('_luot' if e.get('luot') else '')
            elif e['sk']=='pro_bam' and e['mon']=='pin': k='dinh_bam'
            if not k: continue
            j=bisect.bisect_right(T,e['t'])-1
            if j<0 or M[j][2] is None or e['t']-T[j]>.1: continue
            x,y=M[j][2][:2]; o,dx,dy=vt(x,y); C[k][nhom(dx,dy)]+=1
            q=bisect.bisect_left(T,T[j]-.045); mx=x-M[q][2][0] if M[q][2] else 0; my=y-M[q][2][1] if M[q][2] else 0
            C[k+'|di'][('ngang' if abs(mx)>abs(my) else 'doc') if max(abs(mx),abs(my))>=1 else 'yen']+=1
            O[k].append((round(dx,1),round(dy,1)))
            if k.startswith('noi'): W[k][nhom(dx,dy)].append((e['w'],e['du']))
    print('==',ten)
    for k in sorted(C): print(k,sum(C[k].values()),dict(C[k]))
    for k in W:
        for g,l in W[k].items(): print('  ',k,g,len(l),'goc con luc hien tv %.2f  <=.35: %d; du tv %.3f'%(st.median(a for a,_ in l),sum(a<=.35 for a,_ in l),st.median(b for _,b in l)))
    return O
if __name__=='__main__':
    O=chay(lo(NEN),'lo24'); print('kip dat',O['kip_dat']); print('dinh',O['dinh_bam'],O['kich_dinh_luot'],O['kich_dinh'])
    print('noi_cuoi',O['noi_cuoi'])
    chay(lo(L21),'lo21'); chay(tat(),'tat ca')
