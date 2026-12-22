"""xem.py F.jsonl [loc]: tong hop vong theo co; hoac liet ke vong dut sau qua 1"""
import json,sys
from collections import Counter,defaultdict
D=[json.loads(l) for l in open(sys.argv[1])]
G=defaultdict(list)
for z in D: G[(z['co'],z['lech'])].append(z)
for c,zs in G.items():
    B=Counter()
    for z in zs:
        for n,t,k in z['SK']:
            if n=='pro_vong' and k['du']==2 and k['tha']>=1: B[(k['tha'],k['vi'],k['bac'])]+=1
    print(c,len(zs),B.most_common())
    if len(sys.argv)>2:
        for z in zs:
            for n,t,k in z['SK']:
                if n=='pro_vong' and k['du']==2 and k['tha']==1 and sys.argv[2] in(k['bac'],k['vi']): print('  ',z['tran'],z['g'],k['gio'],k['vi'],k['bac'],'o',k['o'])
