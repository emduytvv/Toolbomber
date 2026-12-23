import sys,pickle,random
W="/private/tmp/claude-501/s/072625228524/scratchpad/soi3/Bot_auto/"; sys.path[:0]=[W+"nao_pro",W+"do_dac/thu_nua_o/di_ray"]; sys.dont_write_bytecode=True
import ray; from ray import *
N=pickle.load(open("/private/tmp/claude-501/s/072625228524/scratchpad/ray_goi1/san_100307.pkl","rb"))["N"]; rd=random.Random(2)
tong=ngoai=san=0; lay=0; khac=[]; xa=0; nv=0
import time; T=[0,0]
for n in rd.sample([n for n in N if n["song"]],250):
    x,y,g=n["x"],n["y"],n["giu"]; o0=int((y+4)//40)*15+int(x//40); b=set(n["bong"])|set(n["cho"]); K=n["khoang"]
    th=TheoRay(); m=Mang(n["di"],b,K,n["now"],n["v"],b&set(o_khung(x,y)),n["luoi"]); d=n["dich"]; tr=th.nhip(m,x,y,g,d if d is not None and 0<=d<NO else None); CK=globals().setdefault('CK',[0,0,0.0,0])
    kh=[list(k) for k in K]
    for dc,dr in ((0,0),*VEC):
        for q in range(1,9):
            u,w=o0%15+dc*q,o0//15+dr*q
            if not(0<=u<15 and 0<=w<13) or n["luoi"][w*15+u]!="0": break
            kh[w*15+u]=ray._gop([tuple(z) for z in kh[w*15+u]]+[(n["now"]+2.86,n["now"]+3.6)])
    kh[o0]=ray._gop([tuple(z) for z in kh[o0]]+[(n["now"]+2.86,n["now"]+3.6)]); b2=b|{o0}
    mb=Mang(n["di"],b2,kh,n["now"],n["v"],b2&set(o_khung(x,y)),n["luoi"]); doi={i for i in range(NO) if list(map(tuple,K[i]))!=list(map(tuple,kh[i])) or m.vat[i]!=mb.vat[i]}|{i for i,_ in set(m._de_vo)^set(mb._de_vo)}; khac.append(len(doi)); M=ray._mat(doi)
    a=time.perf_counter(); e=tr is not None and not tr.cuu and tr.d[-1].n>=0 and not kh[XEP[tr.d[-1].n]] and mb.vat[XEP[tr.d[-1].n]] in (0,5) and mb.kiem(tr,x,y,giu=g)[0]; CK[2]+=time.perf_counter()-a; CK[0]+=1; CK[1]+=bool(e)
    a=time.perf_counter(); z_=mb.thoat(x,y,g,{i for i in range(NO) if not kh[i] and mb.vat[i] in(0,5)}); T[0]+=time.perf_counter()-a
    for k in mb._nut: tong+=1; u=not ray.MAT_NUT[k[0]]&M; ngoai+=u; lay+=u and k in m._nut
    for k in mb._troi: tong+=1; u=not (ray.MAT_GAN[k[0]]|ray.MAT_TROI[k[0]])&M; ngoai+=u; lay+=u and k in m._troi
    for k in mb._canh:
        i=k[1][1]*15+k[1][0]; tong+=1; u=not ray._mat(ray.o_vung(k[1][0]*40-20,k[1][1]*40-20,k[1][0]*40+60,k[1][1]*40+60))&M; ngoai+=u; lay+=u and k in m._canh
    nv+=1
khac.sort(); print("o doi moi san thu: giua",khac[len(khac)//2],"p90",khac[int(.9*len(khac))]); print("muc nho mb dung moi lan hoi",round(tong/nv),"| ngoai vung doi %.0f %%"%(100*ngoai/tong),"| ma san chinh da tinh san %.0f %%"%(100*lay/tong)); print("thoat ms tb",1000*T[0]/nv)

print('tuyen dang chay con dung duoc tren san thu: %d / %d, kiem ms tb %.2f'%(CK[1],CK[0],1000*CK[2]/CK[0]))