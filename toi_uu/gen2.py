"""gen2.py TEN "S:2.99-6.8" "N5:3.30,3.36,3.42,3.48" "N1:3.55,4.50" "N3:4.60" "SP:4.70" ...
Phím: S (giữ từ-tới, có thể nhiều đoạn bằng ;), N1 khoan, N2 lò xo, N3 đinh, N5 sâm, SP bóng (nhấp 0,08 s)."""
import sys, json
VK = {"S": 83, "N1": 97, "N2": 98, "N3": 99, "N5": 101, "SP": 32}
ev = [["k", 0.0, 116, 0, 0, 1], ["k", 0.0845, 116, 0, 0, 0]]
for a in sys.argv[2:]:
    k, v = a.split(":", 1)
    if k == "S":
        for seg in v.split(";"):
            t1, t2 = map(float, seg.split("-")); ev += [["k", t1, 83, 0, 0, 1], ["k", t2, 83, 0, 0, 0]]
    else:
        for t in map(float, v.split(",")): ev += [["k", t, VK[k], 0, 0, 1], ["k", round(t + 0.08, 3), VK[k], 0, 0, 0]]
ev.sort(key=lambda e: e[1])
json.dump({"trigger": 80, "sync": False, "events": ev}, open(sys.argv[1] + ".json", "w"))
print(sys.argv[1], " ".join(sys.argv[2:]))
