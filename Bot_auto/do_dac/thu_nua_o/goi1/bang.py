import sys,json,math
from collections import Counter,defaultdict
D=[json.loads(l) for f in sys.argv[1:] for l in open(f)]; G=defaultdict(list)
for z in D: G[z['co']].append(z)
goc=next((k for k in G if k=='goc' or k=='that:{}'),None); B={(z['tran'],z['g'],z['pt']):z['X'] for z in G.get(goc,[])}
def f(X,a,b,h=1): return h*X[a]/X[b] if X[b] else float('nan')
for co,L in G.items():
    X=Counter()
    for z in L: X.update(z['X'])
    n=X['canh']; print('== %-12s canh %d nua o %.1f%% (doc %.0f ngang %.0f yen %.0f) dinh %d het %d | qua %d noi %d (moi %d) goc noi %.0f%% v_n %d bam %d v2 %d lo_gio %d sat35 %d/%d | TRUNG %d trung/no %.3f no %d dat_phu/qua %.3f dat_co %.0f%% dat_xa %.0f | xa %.0f gan120 %.0f%% doi truc/s %.1f p99 %s'%(co[:60],n,f(X,'tren','mau',100),f(X,'tren_doc','mau_doc',100),f(X,'tren_ngang','mau_ngang',100),f(X,'tren_yen','mau_yen',100),X['dinh'],X['het'],X['qua'],X['noi'],X['noi_moi'],f(X,'goc_noi','goc',100),X['v_n'],X['v_bam'],X['v2'],X['v_lo_gio'],X['sat35'],X['sat'],X['trung'],f(X,'no_trung','no'),X['no'],f(X,'dat_phu','qua'),f(X,'dat_co','qua',100),f(X,'dat_xa','dat_n'),f(X,'xa_px','xa_s'),f(X,'gan120','xa_s',100),f(X,'doi_truc','s'),'%.1f'%max([z['p99'] for z in L if 'p99' in z],default=0)))
    print('     viec:',' '.join('%s %.0f%%'%(k[2:],100*v/X['giay']) for k,v in X.most_common() if k[:2]=='w_' and v>.01*X['giay']),'| kieu:',' '.join('%s %d'%(k[2:],v) for k,v in X.most_common() if k[:2]=='k_'))
    if co!=goc and B:
        P=[(z['X'],B[(z['tran'],z['g'],z['pt'])]) for z in L if (z['tran'],z['g'],z['pt']) in B]
        for k in ('trung','qua','no','noi','v2','goc_noi'):
            d=[a.get(k,0)-b.get(k,0) for a,b in P]; m=sum(d); s=math.sqrt(sum(q*q for q in d)); print('     cap %d canh: %s %+d (sai so 1 sigma ~%.0f, z %.1f)'%(len(P),k,m,s,m/s if s else 0),end='')
        print()
        cx=[(z['tran'],z['g'],z['pt'],z['cx']) for z in L if z['cx']]; print('     cx:',cx[:14])
    else: print('     cx:',[(z['tran'],z['g'],z['pt'],z['cx']) for z in L if z['cx']][:14])
