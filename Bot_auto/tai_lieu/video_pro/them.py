from dl import *; from dem import q,tam; import json,io,contextlib
TH=json.load(open('thung.json'));tl=[];al=[];DS=[];DKs=[];cl=[0,0];dungs=[]
for v,k,a,b,w,l in TRAN:
    P,B,E,d=tat(v);t=P['t'];bd=BATDAU[k];g=(t>a)&(t<b)
    D=(np.abs(P['A']['x']-P['B']['x'])+np.abs(P['A']['y']-P['B']['y']))/40;dt=np.clip(np.gradient(t),0,.1)
    ok=np.isfinite(D)&g;f=np.where(ok&(D<4))[0]
    # ap sat: dot D<2.5
    s=ok&(D<2.5);i=np.where(np.diff(np.r_[0,s.astype(int),0])!=0)[0];Z=[]
    for x,y in zip(i[::2],i[1::2]):
        if Z and t[x]-Z[-1][1]<.8: Z[-1][1]=t[min(y,len(t)-1)]
        else: Z.append([t[x],t[min(y,len(t)-1)]])
    o2=ok&(t>bd+20)
    c=np.array([x[0]-bd for x in TH[k]['thung']]);n80=np.sort(c)[int(.8*len(c))]
    print(k,'lan dau gan <4 o: %.1f s'%(t[f[0]]-bd),'| ap sat (<2,5 o) %d dot, tong %.1f s'%(len(Z),sum(y-x for x,y in Z)),'| cach nhau sau 20 s p10-90',q(D[o2]),'| 80%% thung vo luc %.0f s'%n80)
    print('    ap sat luc',[round(float(x),1) for x,y in Z])
    for p in 'AB':
        X=sorted([z for z in B if z['chu']==p and a-2<=z['t0']<=b],key=lambda z:z['t0'])
        for z in X:
            i=np.searchsorted(t,z['t0'])
            if i<len(t) and np.isfinite(P[p]['x'][i]): tl.append(max(abs(P[p]['x'][i]%40-20),abs(P[p]['y'][i]%40-20)))
        x,y=P[p]['x'],P[p]['y'];
        for j in np.where(ok)[0][::2]:
            m=np.searchsorted(t,t[j]+.15)
            if m<len(t) and np.isfinite(x[j]+x[m]) and abs(x[m]-x[j])+abs(y[m]-y[j])<3: dungs.append((abs(x[j]%40-20),abs(y[j]%40-20)))
        DKs+=[z['song'] for z in B if z['dk'] and a<z['t0']<b and z['chu']==p]
        # nhat ky
        for z in X: DS.append(dict(tran=k,nguoi=TEN[v][p],cot=z['c'],hang=z['r'],dat=round(z['t0'],2),no=round(z['t1'],2),song=round(z['song'],2),loai='dieu khien' if z['dk'] else 'thuong',no_kieu='goc' if z['goc'] else 'lay',cum=z['cum'],chac=z['het']=='no',
            nguoi_dat_luc_no=[None if not np.isfinite(u) else round(float(u)/40,1) for u in (x[min(len(t)-1,np.searchsorted(t,z['t1']))],y[min(len(t)-1,np.searchsorted(t,z['t1']))])],
            dich_luc_no=[None if not np.isfinite(u) else round(float(u)/40,1) for u in (P['B' if p=='A' else 'A']['x'][min(len(t)-1,np.searchsorted(t,z['t1']))],P['B' if p=='A' else 'A']['y'][min(len(t)-1,np.searchsorted(t,z['t1']))])]))
tl=np.array(tl);print('dat bom khi dang vat (lech >10 px mot truc): %.0f%% cua %d qua; >14 px %.0f%%'%(100*(tl>10).mean(),len(tl),100*(tl>14).mean()))
e=np.array(dungs);print('dung yen: n khung',len(e),'lech ngang >10: %.0f%%'%(100*(e[:,0]>10).mean()),'lech doc >10: %.0f%%'%(100*(e[:,1]>10).mean()),'mot trong hai %.0f%%'%(100*((e>10).any(1)).mean()))
print('bong dieu khien n',len(DKs),q(DKs))
import csv
DS.sort(key=lambda z:(z['tran'],z['dat']))
with open('nhat_ky_bom.csv','w') as f:
    wr=csv.DictWriter(f,fieldnames=list(DS[0]));wr.writeheader();wr.writerows(DS)
# nhat ky vi tri 10 hinh/s
with open('nhat_ky_vi_tri.csv','w') as f:
    f.write('tran,t,A_x,A_y,A_huong,B_x,B_y,B_huong\n')
    for v,k,a,b,w,l in TRAN:
        P,_,_,_=tat(v);t=P['t']
        for i in np.where((t>a)&(t<b+6))[0]: f.write('%s,%.3f,%s\n'%(k,t[i],','.join('%s,%s,%s'%('' if np.isnan(P[p]['x'][i]) else round(P[p]['x'][i]/40,2),'' if np.isnan(P[p]['y'][i]) else round(P[p]['y'][i]/40,2),P[p]['d'][i]) for p in 'AB')))
al=[z['song'] for z in DS];L=[z for z in DS if z['no_kieu']=='lay'];print('tong qua',len(DS),'lay',len(L))
for ten,f in (('V1+V3',lambda z:z['tran']!='V2'),('V3',lambda z:z['tran'][:2]=='V3')):
    X=[z['song'] for z in DS if f(z) and z['no_kieu']=='lay'];A=[z for z in DS if f(z)];print(ten,'qua',len(A),'lay %.0f%%'%(100*len(X)/len(A)),q(X),{s:'%.0f%%'%(100*np.mean(np.array(X)<s)) for s in (.2,.3,.5,.75,1,1.5)})
