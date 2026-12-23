import pickle
for tr in ("095952","100307","100621"):
    N=pickle.load(open("/private/tmp/claude-501/s/072625228524/scratchpad/ray_goi1/san_%s.pkl"%tr,"rb"))["N"]; L=[]; KE=((1,0),(-1,0),(0,1),(0,-1)); d0={}
    for a,b in zip(N,N[1:]):
        for i in b["tia"]: 
            if i not in a["tia"]: d0[i]=b["t"]
        if a["luoi"]!=b["luoi"]:
            for i in range(195):
                if a["luoi"][i]=="2" and b["luoi"][i]=="0":
                    k=[j for dc,dr in KE for j in [i+dc+15*dr] if 0<=j<195 and abs(j%15-i%15)<=1 and j in b["tia"]]
                    L.append((round(b["t"]-min(d0.get(j,-9) for j in k),3) if k else None, i in b["tia"]))
    s=sorted(z[0] for z in L if z[0] is not None); print(tr,"thung vo",len(L),"co tia ke",len(s),"giay tu luc tia ke hien toi luc o thanh trong: ",s[:3],s[len(s)//2] if s else None,s[-3:])
