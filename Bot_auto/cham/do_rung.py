import sys,glob,gzip,json,collections
sys.path=[p for p in sys.path if 'scratchpad' not in p]
R='/Users/duy/Toolbomber/Bot_auto'; sys.path[:0]=[R+'/nao_pro/do']; import os; os.chdir(R+'/nao_pro/do'); sys.dont_write_bytecode=True
import canh
for t in sys.argv[1:]:
    f=glob.glob(R+'/do_dac/ban_ghi/20261223_%s_pro.jsonl.gz'%t)[0]; C=canh.Canh(f); V=[]
    for s in C.S:
        n=next((n for n in s['nguoi'] if n['minh']),None)
        if n and s['luoi'].count('2')<=14 and s['gio']<180: V.append((s['gio'],n['x'],n['y']))
    G=V[-1][0]-V[0][0]; h=[]; 
    for a,b in zip(V,V[1:]):
        dx,dy=b[1]-a[1],b[2]-a[2]
        if abs(dx)+abs(dy)<.5: continue
        k=(0 if dx>0 else 1) if abs(dx)>=abs(dy) else (2 if dy>0 else 3)
        if not h or h[-1][1]!=k: h.append((b[0],k))
    d={0:1,1:0,2:3,3:2}; r=[(h[i+2][0]) for i in range(len(h)-2) if h[i][1]==h[i+2][1] and d[h[i][1]]==h[i+1][1] and h[i+2][0]-h[i][0]<=.1]
    lech=[]; 
    for l in gzip.open(f,'rt'):
        if '"sk":"pro_o_ngo"' in l[:60] or '"pro_o_ngo"' in l[:90]:
            z=json.loads(l); lech.append((z['o'],z['doan'],z['viec'],z['gio'])) if z['o']!=z['doan'] else 0
    c=collections.Counter(int(x) for x in r)
    print(t,'giay danh %.0f doi huong/s %.1f dao A-B-A<=0.1s: %d = %.2f/s, giay nhieu nhat %s'%(G,len(h)/G,len(r),len(r)/G,c.most_common(4)),'| o khac du doan',lech)
