import sys,os,json,hashlib,pickle,glob
R='/Users/duy/Toolbomber/Bot_auto'; sys.path[:0]=[R+'/cham',R+'/do_dac']
import bang_diem as bd
from multiprocessing import Pool
D='/private/tmp/claude-501/s/072625228524/scratchpad/viec_b/c/'
def mot(f):
    try: return mot_(f)
    except Exception as e: return 'HONG:%s:%s'%(os.path.basename(f),type(e).__name__)
def mot_(f):
    ten=os.path.basename(f)[:15]; out=D+ten+'.pk'
    if os.path.exists(out): return ten
    M=[];SK=[];PH=[];L=[];nt={};BONG={};TB={};lu=None
    for s,d in bd.mau(f,hashlib.sha256()):
        if 'sk' in d: SK.append(d); continue
        if 'phim' in d: PH.append((d['t'],*d['phim'])); continue
        for k,raw in d.get('tho_tia',{}).items(): nt[tuple(map(int,k.split(',')))]=bytes.fromhex(raw)[0x31]
        for k,raw in d.get('tho_bong',{}).items(): TB[int(k)]=raw
        if s.get('man')!=4 or s.get('xong') or not s.get('luoi') or not s.get('nguoi'): continue
        me=None;ds=[]
        for n in s['nguoi']:
            if n['minh']: me=(n['x'],n['y'],n['huong'],n['song'],n['guc'],n['nhot'],n['khien'],n['suc'] if 'suc' in n else None,n.get('toc'),n.get('bong'))
            else: ds.append((n['id'],n['x2'],n['y2'],n['song'],n['guc'],n['nhot'],n['khien'],n['bat_tu'],n.get('toc'),n['huong'],n['x'],n['y']))
        tia=frozenset(i for i,_,_ in bd.tia_song(s.get('tia') or (),nt))
        if s['luoi']!=lu: lu=s['luoi']; L.append((s['t'],lu))
        b=tuple(tuple(z) for z in s.get('bong') or ())
        M.append((s['t'],s['gio'],me,tuple(ds),b,tia,tuple(s.get('huong_nhan') or ())))
    pickle.dump(dict(ten=ten,M=M,SK=SK,PH=PH,L=L,TB=TB),open(out,'wb'),-1); return ten
if __name__=='__main__':
    fs=sorted(glob.glob(R+'/do_dac/ban_ghi/202612*_pro.jsonl.gz'))
    fs=[f for f in fs if os.path.basename(f)[:15]>='20261221_100000']
    print(len(fs))
    for t in Pool(4).imap_unordered(mot,fs[::-1]): print(t,end=' ',flush=True)
