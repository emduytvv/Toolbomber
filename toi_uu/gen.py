"""gen.py TEN key=val ... -> tạo TEN.json. Tham số (giây từ F5): sam="3.30,3.38,3.47" d (khoan) j (lò xo) sup (nhả S)
n3 (đinh) sp (bóng) s2 (S lần 2). Mặc định = macro hiện tại (C4)."""
import sys, json
P = dict(sam="3.47", d=3.5538, j=4.248, sup=4.458, n3=4.804, sp=4.924, s2=5.088, s2up=6.8)
for a in sys.argv[2:]:
    k, v = a.split("="); P[k] = v if k == "sam" else float(v)
ev = [["k", 0.0, 116, 0, 0, 1], ["k", 0.0845, 116, 0, 0, 0], ["k", 2.9913, 83, 0, 0, 1]]
for t in map(float, P["sam"].split(",")): ev += [["k", t, 101, 0, 0, 1], ["k", t + 0.05, 101, 0, 0, 0]]
ev += [["k", P["d"], 97, 0, 0, 1], ["k", P["d"] + 0.11, 97, 0, 0, 0],
       ["k", P["j"], 98, 0, 0, 1], ["k", P["j"] + 0.10, 98, 0, 0, 0], ["k", P["sup"], 83, 0, 0, 0],
       ["k", P["n3"], 99, 0, 0, 1], ["k", P["n3"] + 0.147, 99, 0, 0, 0],
       ["k", P["sp"], 32, 0, 0, 1], ["k", P["sp"] + 0.09, 32, 0, 0, 0],
       ["k", P["s2"], 83, 0, 0, 1], ["k", P["s2up"], 83, 0, 0, 0]]
ev.sort(key=lambda e: e[1])
json.dump({"trigger": 80, "sync": False, "events": ev}, open(sys.argv[1] + ".json", "w"))
print(sys.argv[1], {k: P[k] for k in P})
