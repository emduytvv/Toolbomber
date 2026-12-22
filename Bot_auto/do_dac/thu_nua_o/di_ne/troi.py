"""do troi truc lech THAT khi chay song song tren khe (lo 24+23) + thoi gian vao lan + khe hang co chay tren ngang duoi chay"""
import sys; sys.path[:0]=['/Users/duy/Toolbomber/Bot_auto/cham','/Users/duy/Toolbomber/Bot_auto/do_dac']
import do_buoc2 as b, bang_diem as bd
def f(t): return b.chay_dai(b.doc(bd.file_(t))[0])
R=[z for t in sys.argv[1].split(",") for z in f(t)]
for k in('cot','hang'):
    s=sorted(z[2] for z in R if z[0]==k and z[1]>=40); n=len(s); print(k,'n',n,'p50 %.1f p90 %.1f p95 %.1f max %.1f'%(s[n//2],s[int(.9*n)],s[int(.95*n)],s[-1]))
