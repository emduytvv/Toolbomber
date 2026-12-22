from hh import *
c=nua_o.MAC_DINH; o=4*15+6; X=6*40+20; Y=4*40+20   # H5C7
H=lambda r:{r*15+k for k in range(15)}; C=lambda k:{r*15+k for r in range(13)}
for ten,(dx,dy) in {'vat cot (20,0)':(20,0),'vat hang (0,8.5)':(0,8.5),'goc (17,8.5)':(17,8.5),'goc (17,12)':(17,12)}.items():
    f=lambda t:round(nua_o.chong(X+dx,Y+dy,t)); print(ten,dict(H5=f(H(4)),H6=f(H(5)),C7=f(C(6)),C8=f(C(7)),H5H6=f(H(4)|H(5)),C7C8=f(C(6)|C(7)),H5C7=f(H(4)|C(6)),H5C8=f(H(4)|C(7)),H6C7=f(H(5)|C(6)),H6C8=f(H(5)|C(7))))
# diem tru vi du luat 2: vua tha H4C13, khe H4|H5 lech sang C14
X,Y=12*40+20,3*40+20
for p in((19,18),(28,12),(40,12),(40,8.5)): print(p,nua_o.tia_trung(X+p[0],Y+p[1],H(3)|C(12),0,c)[:2])
from m1 import *
n=sum(dy<-4 for dx,dy in chay(lo(NEN),'x')['noi_cuoi']); print('nua tren',n)
