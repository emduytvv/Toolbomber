"""rút giá trị "địch ở ô e thì vòng của gốc o kẹt được bao nhiêu" thành bảng tra theo (trên tia gốc?, cách, số lối của e).  python goc_bang.py DL_TRAIN.pkl SO_MAU -> goc_bang.json"""
from goc_thu2 import *; import json
from collections import defaultdict
def loi_(l, e): return sum(l[j] == "0" for _, j in BEN[e])
def dac(l, o, e, G): 
    d = abs(o % 15 - e % 15) + abs(o // 15 - e // 15); return int(G >> e & 1), min(d, 9), min(loi_(l, e), 4)
if __name__ == "__main__":
    random.seed(int(sys.argv[3]) if len(sys.argv) > 3 else 5); R = pickle.load(open(sys.argv[1], "rb")); A = defaultdict(lambda: [0.0, 0]); t0 = time.time(); n = 0
    while time.time() - t0 < float(sys.argv[2]):
        r = random.choice(R); o = random.choice(r["uv"])[0]; l = r["luoi"]; tt = tt_cu(r); tt2 = dataclasses.replace(tt, bong={}, suat=3); ds = vong_.tim(tt2, goc=[(o, r["now"] + .5)], toi_da=2, khien_sat=.33); G = vong_.phu(l, o, r["suc"]); best = {}; seen = set(); n += 1
        for v in ds:
            if v.day in seen: continue
            seen.add(v.day); U = v.vung; bb = 1 << o
            for i in v.day: bb |= 1 << i
            for e in vong_.o_trong(U & ~bb):
                k = ket_tinh(l, bb, e, G, U, 240.0)
                if k > best.get(e, 0): best[e] = k
        for e in range(195):
            if l[e] == "0" and e != o and abs(o % 15 - e % 15) + abs(o // 15 - e // 15) <= 12: k = dac(l, o, e, G); A[k][0] += best.get(e, 0); A[k][1] += 1
    json.dump({f"{a},{b},{c}": [round(x / m, 4), m] for (a, b, c), (x, m) in A.items()}, open(sys.argv[4], "w")); print("mau", n)
    for a in (1, 0):
        for c in (1, 2, 3, 4): print("tren tia" if a else "ngoai tia", "loi", c, [round(A[a, b, c][0] / A[a, b, c][1], 2) if A[a, b, c][1] > 8 else None for b in range(1, 10)])
