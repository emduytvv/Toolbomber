exec(open("/private/tmp/claude-501/s/072625228524/scratchpad/soi2/s/t2.py").read().split('print("A.')[0])
print("A'. tuyen tu cho dang chay: co ĐỢI ngay cho khong, va dung lai co troi vao tia khong")
import mo_phong as mp
for a in (.0,.02,.05,.08):
  for y in (218,222,225,228):
    kh=[(O(c,6),a,.9) for c in range(15)]; m=mk(kh)
    for bac in (1,):
        t=m.tim([nut_n(9,5)],277,y,2,bac=bac)
        if t: print(a,y,"cho",round(t.cho,3),"kiem giu=2",m.kiem(t,277,y,giu=2),"vet_chong(nha)=%.0f giu 2=%.0f phai=%.0f"%(m.vet_chong(277,y,2,None),m.vet_chong(277,y,2,2),m.vet_chong(277,y,2,0)))
    # vong kin 0.3 s
    for tre in (0,1,3):
        th=TheoRay(); la=lai_ray.LaiRay(); B=mp.Than(277,y); B.bom(set()); giu=hl=2; q=[]; lon=0; ph=[]
        for k in range(60):
            now=k*mp.KHUNG; m2=mk(kh,now=now); r=th.nhip(m2,B.x,B.y,giu,O(9,5)); h=la.nhip(r,B.x,B.y,giu,now,V)
            if h!=giu: q.append([k+tre+(5 if giu is None else 0),h]); giu=h; ph.append((k,h,th.ly))
            while q and q[0][0]<=k: hl=q.pop(0)[1]
            B.di(hl,V*mp.KHUNG,"0"*NO,set()); lon=max(lon,chong(B.x,B.y,[O(c,6) for c in range(15)]) if now+mp.KHUNG>=a else 0)
        print("    vong kin tre",tre,"lon %.0f"%lon,ph[:4])
