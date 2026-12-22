from m1 import *
A=[]
for d in tat():
    S=d['SK']; kq=[e for e in S if e['sk']=='pro_mon_kq' and e['kieu']=='kip']
    for e in S:
        if e['sk']=='pro_mon' and e['kieu']=='kip' and e.get('dat_kich'):
            r=[q for q in kq if abs(q['gio']-e['gio'])<.02]
            if r: A.append((e['dat_kich'],e.get('P_luc_dat'),r[0].get('trung') or 0,len(r[0].get('trong_vung') or ()),d['ten'],e['gio'],'khien' in str(e.get('P_vi'))))
print(len(A)); f=lambda q:'%d/%d = %.0f%%'%(sum(a[2]>0 for a in q),len(q),100*sum(a[2]>0 for a in q)/max(len(q),1))
for a,b in((0,.15),(.15,.2),(.2,.25),(.25,9)): print('dat->kich %.2f-%.2f trung'%(a,b),f([z for z in A if a<=z[0]<b]))
B=[z for z in A if z[1] is not None]
for a,b in((0,.3),(.3,.6),(.6,.85),(.85,1.1)): print('P luc dat %.2f-%.2f'%(a,b),f([z for z in B if a<=z[1]<b]))
for a,b in((0,.6),(.6,1.1)):
  for u,v in((0,.17),(.17,9)): print('P %.1f-%.1f, dat->kich %.2f-%.2f'%(a,b,u,v),f([z for z in B if a<=z[1]<b and u<=z[0]<v]))
print([z for z in A if z[4][:11]=='20261222_15'])
