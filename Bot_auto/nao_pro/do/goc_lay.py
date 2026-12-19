import sys; from loai_goc import *
L = Counter(); D_ = defaultdict(lambda: [0, 0]); X = defaultdict(lambda: [0, 0])
for f in sys.argv[1:]:
    tr = Tr(f); ds = goc_mua(tr); gm = sorted(tr.B[i][0] + NO for e, i in ds if e["kieu"] in ("mua",)); kd = {i: e["kieu"] for e, i in ds}
    for e, i in ds:
        if e["kieu"] != "mua" or tr.B[i][4] > tr.T[-1] - .3: continue
        b = tr.B[i]; k = mot(tr, i, None)[0]; no = b[0] + NO; tr_ = min((no - x for x in gm if 0 < no - x), default=9); sa = min((x - no for x in gm if x - no > 0), default=9); g = min(int(min(tr_, sa) / .2) * .2, 1.6); X[round(g, 1)][0] += 1; X[round(g, 1)][1] += k == "noi"
        if k == "lay":
            cum = [j for j, z in tr.B.items() if abs(z[4] - b[4]) < .05 and j != i]; gs = max(cum, key=lambda j: b[4] - tr.B[j][0], default=None)
            if gs is None: L["khong ro"] += 1; continue
            z = tr.B[gs]; m = tr.mau(b[0] + .01); truoc = z[0] < b[0]; ph = phu(m[2], z[1], z[2] or 8)
            noi_ = [j for j in cum if tr.B[j][0] > b[0] and tr.B[j][3]]
            L[("goc no truoc CO SAN luc tha" if truoc else "qua tha SAU") + (" cua minh" if z[3] else " cua may") + (", o nam trong vung no" if truoc and b[1] in ph else ", keo qua qua trung gian (cua minh)" if truoc and noi_ else ", keo qua qua trung gian (may)" if truoc else "")] += 1
print(dict(L)); print("ti le noi theo khoang cach gio no toi goc mua gan nhat:", {k: f"{v[1]}/{v[0]}={100*v[1]//v[0]}%" for k, v in sorted(X.items())})
