import sys; from chung import *; from collections import defaultdict
A=defaultdict(lambda:[0,0,0]); Bc=defaultdict(lambda:[0,0,0]); H_=[]; C=defaultdict(lambda:[0,0]); bt=[0,0,0,0]
ds=sorted(os.path.basename(p)[:-4] for p in glob.glob(G+"*.pkl")); nua={"ca 41":ds}
for f in ds:
    tr=Tr(f); st={}
    for k,m in enumerate(tr.M):
        for e in m[4]:
            z=st.setdefault(e[0],dict(n=None,tat=0,tu=0)); 
            if e[6] and z["n"] is None:
                # gio som nhat ban no chay toi (duong that), gio minh toi
                ob={b[1] for b in m[5]}; b=buoc(m[2],[o_cua(e[2],e[3])],9,ob); han=min((max(b[o_cua(x[2],x[3])]*40-20,0)/220 for x in m[4] if x[0]!=e[0] and not x[6] and not x[9] and o_cua(x[2],x[3]) in b),default=9.); i=o_cua(m[3][0],m[3][1]); t=max(b[i]*40-20,0)/max(33.3*m[3][4],60) if i in b else 9.
                z["n"]=(m[0],han,t)
            elif z["n"] is not None and (not e[6] or e[9]):
                dai=m[0]-z["n"][0]; chet=bool(e[9]); q=tr.M[min(k+3,len(tr.M)-1)]; e2=next((x for x in q[4] if x[0]==e[0]),e); batt=bool(e[8] or e2[8]); sat=any(x[0]!=e[0] and not x[6] and not x[9] and abs(x[2]-e[2])<=34 and abs(x[3]-e[3])<=34 for x in m[4])
                A[min(z["tat"],5)][0]+=1; A[min(z["tat"],5)][1]+=chet; Bc[min(z["tu"],5)][0]+=1; Bc[min(z["tu"],5)][1]+=chet; Bc[min(z["tu"],5)][2]+=dai>1.; A[min(z["tat"],5)][2]+=dai>1.
                if not chet: bt[0 if batt and not sat else 1 if sat and not batt else 2 if batt else 3]+=1
                if z["tu"]>=3: H_.append((z["n"][1],z["n"][2],dai,chet,sat and not batt,batt))
                if not chet: z["tat"]+=1; z["tu"]+=batt or not sat
                z["n"]=None
            if e[9]: z["n"]=None
print("thoat: bat tu khong ban sat / ban sat khong bat tu / ca hai / khong ca hai:",bt)
p=lambda X:{k:f"n{v[0]} chet {100*v[1]/v[0]:.0f}% con nhot >1s {100*v[2]/v[0]:.0f}%" for k,v in sorted(X.items())}
print("dem CU (moi lan thoat):",p(A)); print("dem MOI (chi tu thoat):",p(Bc))
for a,b in ((0,.5),(.5,1),(1,1.5),(1.5,2.5),(2.5,10)):
    z=[x for x in H_ if a<=x[0]<b]; print(f"het kim (moi), ban no toi som nhat {a}-{b}s: n {len(z)} duoc ban cuu {sum(x[4] for x in z)} tu thoat {sum(x[5] for x in z)} chet {sum(x[3] for x in z)} dai tv {sorted(x[2] for x in z)[len(z)//2] if z else 0:.2f}")
for ten,g in (("minh toi truoc ban no",lambda x:x[1]<=x[0]),("cham hon <=0,3 s",lambda x:x[0]<x[1]<=x[0]+.3),("cham hon >0,3 s",lambda x:x[1]>x[0]+.3)):
    z=[x for x in H_ if g(x)]; print(ten,"n",len(z),"chet",sum(x[3] for x in z),f"{100*sum(x[3] for x in z)/max(len(z),1):.0f}%")
