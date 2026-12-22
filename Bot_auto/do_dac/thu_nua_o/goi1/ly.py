import json,sys
from collections import Counter,defaultdict
T={'gio_than':'2-4','hen_khi':'5','khe_hang':'K','duong_co':'6'}
ten=lambda c:'goc' if c=='that:{}' else '+'.join(v for k,v in T.items() if k in c)
G=defaultdict(Counter)
for f in sys.argv[1:]:
    for l in open(f):
        z=json.loads(l)
        if z['lech']==0: G[ten(z['co'])].update(z['X'])
for c,X in G.items(): print(c,'nua o %.1f'%(100*X['tren']/X['mau']),'doi truc/s %.1f'%(X['doi_truc']/X['s']),'|',' '.join('%s %.1f%%'%(k[2:],100*v/X['mau']) for k,v in X.most_common() if k[:2]=='R:' and v>.006*X['mau']))
