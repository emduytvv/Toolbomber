import sys
exec(open("/private/tmp/claude-501/s/072625228524/scratchpad/soi2/s/fz2.py").read().split('if __name__==')[0])
s=int(sys.argv[1]);kw=eval("dict(%s)"%sys.argv[4]);a,b=float(sys.argv[2]),float(sys.argv[3]); h,D,L=chay2(s,vet=True,**kw)
for z in L:
    if a<=z[0]<=b: print(*z)
