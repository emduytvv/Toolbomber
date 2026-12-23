import gzip,json,collections,sys
F="/Users/duy/Toolbomber/Bot_auto/do_dac/ban_ghi/20261223_192420_pro.jsonl.gz"; R=[json.loads(l) for l in gzip.open(F,"rt")]
C=collections.Counter(d["sk"] for d in R if "sk" in d); print(C.most_common(70))
a,b=float(sys.argv[1]),float(sys.argv[2])
for d in R:
    if d.get("gio") is not None and a<=d["gio"]<=b and d["t"]>19 and "sk" in d: print(str(d)[:330])
