import sys, os, io, contextlib, collections, copy
sys.path[:0]=[os.getcwd()+'/nao_pro',os.getcwd()+'/nao']
sys.path.insert(0,'/private/tmp/claude-501/s/072625228524/scratchpad/opus_khe')
import nap;nap.nap()
import kiem_pro as kp, nua_o, duong
from duong import tam_px, o_cua, VEC
from giu_phim import huong_tru
from unittest.mock import patch
def tao(i):
    H=['.'*15 for j in range(13)]
    H[i//15]='.'*(i%15)+'M'+'.'*(14-i%15)
    with contextlib.redirect_stdout(io.StringIO()), patch.object(kp.NaoPro,'_dat',lambda self,*a:(0,False,'dung')):
        n,*_=kp.ban_tay(H,suc=8,so_bong=9,toc=10,may=[(14,12)],xem=False)
    n.sk=lambda *a,**k:None
    n.kh=None
    n.dt_mau=.0083
    n._toc_cu=(n.san.v,n.now-1)
    n.san.bong.add(i)
    n.cua.cho=[(i,n.now-.0083,4)]
    return n
def chay(n,ms,bat,h1=3,h2=0,lech=-1,vet=False):
    i=69; t0=n.ban.mau.t
    n._dnc_tt=n._chuyen=n._khe_t=n._khe_doi=None
    n.ck.vt=None
    n.cua.nl['di_khe']=bat
    s=n.san
    dich=i+VEC[h1][0]+15*VEC[h1][1]+VEC[h2][0]+15*VEC[h2][1]
    n.dang=('cho',dich)
    tia=duong.o_phu(s.luoi,i,4)[0]
    for q in tia: s.khoang[q]=[(t0+ms/1000,t0+ms/1000+.75)];s.sach_tu[q]=s.khoang[q][0][1]
    x,y=(a-b*7.83+c*5.07*lech for a,b,c in zip(tam_px(i),VEC[h1],VEC[h2]))
    v=s.v;dt=.0083; tre=.0285;giu=h1;phim=h1;cho=collections.deque()
    if vet:print('bat',bat,ms,x,y,t0,v,tia)
    t=0
    for k in range(50):
        n.now=s.now=n.cua.now=t0+t;n.cua.giu=giu
        n.ban.minh=n.ban.minh._replace(x=x,y=y,x2=x,y2=y)
        n.kq=s.tim2(x,y)
        d=n.kq.duong(dich)
        h=giu
        if d:
            h=n._huong(d,o_cua(x,y),x,y,v,giu)
            qua=len(d)>1 or d[0][0]!=o_cua(x,y)
            if not n.cua.duyet_di(x,y,h,s,qua)[0]:
                for g in [n._huong(d,o_cua(x,y),x,y,v,giu),huong_tru(n.ts,s,v,x,y,giu),giu,0,1,3,2]:
                    if n.cua.duyet_di(x,y,g,s,qua)[0]:h=g;break
        if vet:print(round(t*1000,1),round(x,2),round(y,2),giu,h,phim,n._khe_ly,round(n.kq.du(dich)*1000,1) if d else '-',d and [j[0] for j in d])
        if h!=giu:cho.append((t+tre,h));giu=h
        den=min((k+1)*dt,ms/1000)
        while t<den:
            t1=min(den,cho[0][0]) if cho else den
            x+=(VEC[phim][0] if phim is not None else 0)*v*(t1-t);y+=(VEC[phim][1] if phim is not None else 0)*v*(t1-t);t=t1
            if cho and t>=cho[0][0]:phim=cho.popleft()[1]
        if t>=ms/1000:break
    return round(nua_o.chong(x,y,tia),3)
def main():
    import faulthandler, time;faulthandler.dump_traceback_later(500,exit=True);print("Bắt đầu",flush=True)
    n=tao(69)
    if len(sys.argv)==1:
        for bat in [False,True]:print(chay(n,226,bat,vet=True))
    else:
        for h1 in (list(map(int,sys.argv[2:])) or [3,2,1,0]):
            for h2 in ([0,1] if h1>=2 else [2,3]):
                for lech in [-1,1]:
                    ss=[]
                    for i in range(200,401,int(sys.argv[1])):
                        if i==200:print("hướng",h1,h2,lech,flush=True)
                        ss.append((i,chay(n,i,False,h1,h2,lech),chay(n,i,True,h1,h2,lech)))
                        if i%50==0: print("mốc",ss[-1],flush=True)
                    xau=[z for z in ss if z[1]<316<=z[2]]
                    print(h1,h2,lech,len(ss),sum(a>=316 for _,a,b in ss),sum(b>=316 for _,a,b in ss),len(xau),xau[:6], [z for z in ss if z[0] in (226,228,230)],flush=True)
if __name__ == "__main__":
    main()
