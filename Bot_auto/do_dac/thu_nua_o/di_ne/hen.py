import gzip,json,sys,statistics as st
from collections import Counter,defaultdict
D='/Users/duy/Toolbomber/Bot_auto/do_dac/ban_ghi/20261222_%s_pro.jsonl.gz'
LO={'21':'085249 085603 085916','22':'122046 122353 122709','23':'125542 125856 130210','24':'152551 152905 153220'}
for lo,ds in LO.items():
    X=Counter();Y=Counter();P=Counter()
    for t in ds.split():
        th=[]
        for l in gzip.open(D%t,'rt'):
            if '"pro_vong"' not in l[:60] and '"pro_vong_tha"' not in l[:60]: continue
            e=json.loads(l)
            if e['sk']=='pro_vong': X[(e['tha']>0)]+=1; Y[(e['vi'],e['tha']>0)]+=1; P[e['du']]+=1
    n=sum(X.values()); print('lo',lo,'ket thuc',n,'bo truoc qua 1',X[False],'%.0f%%'%(100*X[False]/n),'| day',dict(P)); print('   ',Y.most_common(14))
