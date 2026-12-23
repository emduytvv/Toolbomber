"""SLIDE gom trang 5: chia QUANG DUONG cua bot ray goi 1 (hat 1) theo vi sao ngoai duong. Chep tu scratchpad ray_goi1/ngoai.py, chay ban ray da commit: goi1 = ff0e828, goi1b = 27ff8c1 (giai nen bang git archive o scratchpad gom/). PY gom_ngoai.py HAT goi1|goi1b"""
import sys; sys.dont_write_bytecode=True; B_=sys.argv[2]; K_='/private/tmp/claude-501/s/072625228524/scratchpad/'; sys.path.insert(0,K_+'gom/'+B_+'/Bot_auto/nao_pro'); import ray
import sys,pickle,collections,bisect
S=K_+{'goi1':'ray_goi1/','goi1b':'ray_goi1b/b16/'}[B_]
sys.path[:0]=[K_+'gom/'+B_+'/Bot_auto/do_dac/thu_nua_o/di_ray']; sys.dont_write_bytecode=True
import do_goi1 as g; from do_goi1 import th
import ray
if __name__=="__main__":
    C=collections.Counter(); tong=0; vd=collections.defaultdict(list); E=collections.Counter()
    for t in g.TRAN:
        N=pickle.load(open(S+'san_%s.pkl'%t,'rb'))['N']; R=pickle.load(open(S+'r_%s_h%s.pkl'%(t,sys.argv[1]),'rb')); V=R['V']; tv=[v[0] for v in V]
        for a in g.mang(N,[(v[4],v[2],v[3]) for v in V]):
            for b in th.buoc(a):
                tong+=b.px
                if th.duong_cua(b,'b'): continue
                i=max(bisect.bisect_left(tv,b.a.t+1e-6)-0,0); i=min(i,len(V)-1); tu,k=R['tuyen'][i]; n=tu[k] if k<len(tu) else -9; tr=tu[k-1] if k and k-1<len(tu) else -8; z=R['ly'][i]
                x,y=b.b.x,b.b.y; lx=x%40-20; ly_=(y%40)-20
                if n==-1 or tr==-1: lo='cat / len duong'
                elif 0<=n<195 or 0<=tr<195: lo='O thang'
                elif n==-9 or not tu: lo='khong tuyen'
                elif z[0]=='bi': lo='bi'
                elif b.truc=='y': lo='doc lech' if min(abs(abs(lx)-17),9)<9 else 'doc giua o'
                else: lo='ngang lech'+(' len' if ly_<8.5 and ly_>-10 else ' xuong') if abs(ly_-8.5)<9 else 'ngang giua o'
                if lo.startswith('doc lech'): E['doc',round(abs(lx)-17)]+=b.px
                if lo.startswith('ngang lech'): E['ngang',round(ly_-8.5)]+=b.px
                C[lo]+=b.px
                if len(vd[lo])<400: vd[lo].append((t,round(b.a.gio,2),round(x),round(y)))
    print('tong',round(tong)); [print(k,'%.1f%%'%(100*v/tong),vd[k][::max(len(vd[k])//6,1)][:7]) for k,v in C.most_common()]; print({k:round(100*v/tong,1) for k,v in sorted(E.items())})
