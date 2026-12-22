"""in ca that dai nhat theo nhom ly do"""
import pickle,bisect,sys
O='/private/tmp/claude-501/s/072625228524/scratchpad/viec_a/'
sys.path[:0]=['/Users/duy/Toolbomber/Bot_auto/cham','/Users/duy/Toolbomber/Bot_auto/do_dac']
import do_buoc2 as b, bang_diem as bd
H=lambda o:'H%dC%d'%(o//15+1,o%15+1)
if __name__=='__main__':
    for ten in('152551','152905','153220'):
        N,TT,_=pickle.load(open(O+ten+'.pkl','rb')); vet,_,_=b.doc(bd.file_(ten)); T=[z[0] for z in vet]; ds=[];cu=None
        for t,n in N:
            if 'xy' not in n or n['thung']>14: continue
            ly=n.get('ly',''); nh='hen' if ly in('noi_giua','co_vong') and n['viec']!='noi' else 'tia' if ly in('hai_tia','lich_no') else 'vat' if ly=='het_lan' else None
            if n.get('r') is not None: nh=None
            if cu and cu[0]==nh and t-cu[2]<.06: cu[2]=t; cu[4].append(n['i0'])
            else:
                if cu and cu[0]: ds.append(cu)
                cu=[nh,t,t,n,[n['i0']]]
        for nh in('hen','tia','vat'):
            for c in sorted([z for z in ds if z[0]==nh],key=lambda z:z[1]-z[2])[:3]:
                g=vet[min(bisect.bisect_left(T,c[1]),len(vet)-1)][1]; o=[c[4][0]]+[y for x,y in zip(c[4],c[4][1:]) if x!=y]; n=c[3]
                print(ten,nh,'g%.2f'%g,'%.2fs'%(c[2]-c[1]),n['viec'],n.get('ly'),'o',[H(q) for q in o][:9],'dich',H(n['dich']) if n['dich'] is not None else None,'kh',None if not n['kh'] else ('con %.2f s'%n['kh'][1],H(n['kh'][5])),'lich',{H(k):round(v[0][0],2) for k,v in list(n['kho'].items())[:7]})
