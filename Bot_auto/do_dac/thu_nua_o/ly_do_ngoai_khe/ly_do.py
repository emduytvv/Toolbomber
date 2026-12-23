"""phat lai tran that qua dung ban nao da danh; moi nhip ghi ly do khong o khe (nao._khe_ly), viec; ghep voi thuoc do_buoc2 (dong 0)"""
import sys,os,glob,json,bisect,collections
sys.path=[p for p in sys.path if 'scratchpad' not in p]; sys.dont_write_bytecode=True
R='/Users/duy/Toolbomber/Bot_auto'; G=sys.argv[1]; T=sys.argv[2]
os.chdir(G+'/nao_pro/do'); sys.path[:0]=[G+'/nao_pro/do']
import canh, vong_pro
from duong import VEC
f=glob.glob(R+'/do_dac/ban_ghi/20261223_%s_pro.jsonl.gz'%T)[0]; C=canh.Canh(f); dk=canh.Phim(); v=vong_pro.VongPro(dk,None,'canh',lambda ten,**k:None,xem=True,tsp=vong_pro.doc_tsp()); N=[]
if 1:
    nao=v.nao; L=C.lenh; kl=0
    for s in C.S:
        hn=s.get('huong_nhan'); hn=tuple(hn) if hn else None; dk.giu=dk.phim=next((h for h,a in enumerate(VEC) if a==hn),None)
        nao._khe_ly='(khong qua loi)'
        while kl<len(L) and L[kl][0]<=s['t']:
            try: nao.cua.da_bam_space(L[kl][1],L[kl][0],8)
            except Exception: pass
            kl+=1
        try: v.xu_ly(s,C.kb,())
        except Exception as e:
            if len(N)<1: raise
        q=v.q; N.append((s['t'],nao._khe_ly,q and q.viec,q and round(min(q.du,9),2)))
json.dump(N,open(sys.argv[3],'w')); print(T,len(N),collections.Counter(n[1] for n in N).most_common(6))
