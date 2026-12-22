"""phat lai mo (chi doc), luu moi nhip cua _huong_diem + _huong0 -> pickle"""
import sys,os,json,gzip,pickle,time
R='/Users/duy/Toolbomber/Bot_auto'; OUT='/private/tmp/claude-501/s/072625228524/scratchpad/viec_a/'
sys.path[:0]=[R+'/nao_pro/do']; os.chdir(R+'/nao_pro/do'); sys.dont_write_bytecode=True
def chay(ten):
    from tre import file_,NguonPhatLai,Phim,VEC,DH,vong_pro
    import duong_nc
    f=file_(ten); ng=NguonPhatLai(f,0); dk=Phim(); sk=[]
    v=vong_pro.VongPro(dk,None,'mo',lambda a,**k: sk.append((n.now if hasattr(n,'now') else 0,a,k)),xem=True,tsp=vong_pro.doc_tsp())
    n=v.nao; cur={}
    gh,gg,g0=n._huong_diem,n._dnc_ghi,n._huong0
    def g(moi,tren,i0,ly,lang=''):
        if moi is None: cur['ly']=ly or lang
        else: cur['ly']=''; cur['lan']=(moi,bool(tren))
        return gg(moi,tren,i0,ly,lang)
    def hd(duong,i0,x,y,vv,giu):
        cur['goi']=1; r=gh(duong,i0,x,y,vv,giu); cur['r']=r; return r
    def h0(duong,i0,x,y,vv,giu):
        san=n.san; now=n.now; k=n.kh; kq=n.kq; dich=n.dang[1]
        oq=set()
        for o in [i0]+[p[0] for p in duong][:8]:
            for d in (0,-1,1,15,14,16,-15,-14,-16):
                q=o+d
                if 0<=q<195: oq.add(q)
        cur.update(xy=(x,y),v=vv,giu=giu,i0=i0,duong=[(p[0],p[1]-now,p[2]-now) for p in duong],viec=n.dang[0],dich=dich,
          kh=None if not k else (k['tao'],k['tha']-now,k['no']-now,k['k'],len(k['day']),k['o'],k['goc']),
          du=kq.du(dich) if kq is not None and dich in kq.sach else None, sach=bool(san.sach_diem(x,y,now)),
          kho={q:[(a-now,b-now) for a,b in san.khoang[q]] for q in oq if san.khoang[q]},
          mo={q for q in oq if duong_nc.mo(san,{z[0] for z in n.cua.cho},q)},thung=san.luoi.count('2'))
        r=g0(duong,i0,x,y,vv,giu); cur['h']=r; return r
    n._dnc_ghi=g; n._huong_diem=hd; n._huong0=h0
    lenh=[(d['t'],d['o']) for d in (json.loads(l) for l in gzip.open(f,'rt') if '"sk":"dat"' in l[:60])]; kl=0; o_do=()
    for l in gzip.open(f,'rt'):
        if '"sk":"vao_tran"' in l[:60]: o_do=json.loads(l).get('o_do') or (); break
    N=[]
    while True:
        m=ng.lay()
        if m is None:
            if ng.het: break
            continue
        s=ng.s
        if s['man']!=4 or not s.get('luoi'): continue
        hn=s.get('huong_nhan'); dk.giu=dk.phim=next((h for h,a in enumerate(VEC) if hn and tuple(hn)==a),None); DH.n=0
        while kl<len(lenh) and lenh[kl][0]<=s['t']:
            if v.ban.minh is not None: n.cua.da_bam_space(lenh[kl][1],lenh[kl][0],max(v.ban.minh.suc,1))
            kl+=1
        cur.clear(); v.xu_ly(s,ng.kieu_bong,o_do,m); N.append((s['t'],dict(cur)))
    # tia that + ban do
    sys.path[:0]=[R+'/cham',R+'/do_dac']; import bang_diem as bd,hashlib
    TT=[];nt={}
    for ss,d in bd.mau(bd.file_(ten),hashlib.sha256()):
        if 'sk' in d or 'phim' in d: continue
        for k,raw in d.get('tho_tia',{}).items(): nt[tuple(map(int,k.split(',')))]=bytes.fromhex(raw)[0x31]
        if ss.get('man')!=4 or not ss.get('luoi'): continue
        me=next((z for z in ss.get('nguoi') or () if z['minh']),None)
        TT.append((ss['t'],frozenset(i for i,_,_ in bd.tia_song(ss.get('tia') or (),nt)),ss['luoi'],frozenset(q[2]*15+q[1] for q in ss.get('bong') or ()),
          (me['x'],me['y'],bool(me['song'] and not me['guc'] and not me['nhot'])) if me else None))
    pickle.dump((N,TT,[z for z in sk if z[1] in('pro_vong','pro_vong_tha')]),open(OUT+ten+'.pkl','wb')); return ten,len(N),len(TT)
if __name__=='__main__':
    from multiprocessing import Pool
    t0=time.time()
    for z in Pool(4).imap_unordered(chay,sys.argv[1].split(','),chunksize=1): print(z,round(time.time()-t0),flush=True)
