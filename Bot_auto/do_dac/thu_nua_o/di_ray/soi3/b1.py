import gzip,json,collections
F="/Users/duy/Toolbomber/Bot_auto/do_dac/ban_ghi/20261223_192420_pro.jsonl.gz"; C=collections.Counter(); L=[]
for i,l in enumerate(gzip.open(F,"rt")):
    d=json.loads(l); 
    k=tuple(sorted(d))[:14] if isinstance(d,dict) else type(d).__name__; C[k]+=1
    if C[k]<=1: L.append((i,str(d)[:420]))
print(len(C)); [print(z) for z in L[:12]]
