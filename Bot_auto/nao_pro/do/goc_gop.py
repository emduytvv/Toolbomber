import json, sys
from collections import defaultdict
A = defaultdict(lambda: [0.0, 0])
for p in sys.argv[2:]:
    for k, (x, m) in json.load(open(p)).items(): A[k][0] += x * m; A[k][1] += m
T = {}
for a in (0, 1):
    for c in (1, 2, 3, 4):
        r = []
        for b in range(1, 10): x, m = A.get(f"{a},{b},{c}", (0, 0)); r.append(round(x / m, 3) if m > 15 else 0.0)
        T[f"{a}{c}"] = r
json.dump(T, open(sys.argv[1], "w")); print(T)
