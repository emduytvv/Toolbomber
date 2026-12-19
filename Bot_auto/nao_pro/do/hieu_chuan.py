"""tren qua cuoi DA THA THAT: tong h du doan vs so may dinh that"""
import sys; from thu2 import *; from ai_dinh_f import dinh
A=[0,0.0,0,0.0]; from collections import defaultdict; B=defaultdict(lambda:[0,0.0,0])
for f in sys.argv[1:]:
    tr=Tr(f)
    for d in vong(tr):
        if not d["cuoi"]: continue
        b=tr.B[d["id"]]; no=b[4]; m=tr.mau(b[0]); l=m[2]; U=set(phu(l,b[1],b[2] or 8)); G=set()
        for i,z in tr.B.items():
            if abs(z[4]-no)<.05 and z[0]<b[0] and i!=d["id"]: G|=phu(l,z[1],z[2] or 8)
        U|=G; xau={z[0] for z in m[6] if z[1]>0}; ob={q[1] for q in m[5]}; A[0]+=1; g=0.0; th=0
        for e in tr.dich(m):
            o=o_cua(e[2],e[3]); d1=du(l,o,e,U,xau,ob,no-b[0]); p=h(d1); t=dinh(tr,e[0],no); A[1]+=p; A[2]+=t; g+=p-h(du(l,o,e,G,xau,ob,no-b[0]) if o in G else None); th+=t
        A[3]+=g; k=0 if g<.02 else 1 if g<.15 else 2 if g<.3 else 3; B[k][0]+=1; B[k][1]+=g; B[k][2]+=th
print("qua",A[0],"du doan dinh",round(A[1],1),"dinh that",A[2],"| loi ich du doan",round(A[3],1)); [print("  nhom loi ich",k,"n",v[0],"tb",round(v[1]/v[0],2),"may dinh that / qua",round(v[2]/v[0],2)) for k,v in sorted(B.items())]
