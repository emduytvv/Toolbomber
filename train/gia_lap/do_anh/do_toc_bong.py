"""do_toc_bong.py: chỉ đọc quyet_dinh.txt: tốc tức thời (đi thẳng đều), vệt bóng >= 1 s theo 30 s, độ dài vệt bóng."""
import json, glob, collections, statistics as st
G = "/Users/mai.ngx/BomberTool/train/du_lieu/ghi"
bad = {"113341", "114428", "114550", "114644", "114914"}
v = collections.defaultdict(list); vet = collections.defaultdict(list); song = collections.defaultdict(list); n = 0
for d in sorted(glob.glob(G + "/*_tap_boss")):
    if any(b in d for b in bad): continue
    nick = "hlm36" if "hlm36" in d else "bluee"
    rec = [json.loads(s) for s in open(d + "/quyet_dinh.txt", errors="replace") if s.startswith("{") and '"toi"' in s and '"bong"' in s]
    if not rec: continue
    n += 1
    for a, b, c in zip(rec, rec[1:], rec[2:]):
        if a.get("doan") or b.get("doan") or c.get("doan"): continue
        dt = c["t"] - a["t"]
        if not (0.1 < dt < 0.3): continue
        dx1, dy1 = b["toi"][0]-a["toi"][0], b["toi"][1]-a["toi"][1]
        dx2, dy2 = c["toi"][0]-b["toi"][0], c["toi"][1]-b["toi"][1]
        # di thang deu: cung truc, cung chieu, moi buoc > 0.15
        if abs(dy1) < .06 and abs(dy2) < .06 and dx1*dx2 > 0 and min(abs(dx1), abs(dx2)) > .15: v[nick].append(abs(dx1+dx2)/dt)
        if abs(dx1) < .06 and abs(dx2) < .06 and dy1*dy2 > 0 and min(abs(dy1), abs(dy2)) > .15: v[nick].append(abs(dy1+dy2)/dt)
    # vet bong: o -> [t dau, t cuoi]; gap <= 0.4 s noi
    mo = {}
    for r in rec:
        t = r["t"]
        for o in map(tuple, r.get("bong") or []):
            if o in mo and t - mo[o][1] <= 0.4: mo[o][1] = t
            else:
                if o in mo: vet[d].append((o, *mo[o]))
                mo[o] = [t, t]
    for o, (a, b) in mo.items(): vet[d].append((o, a, b))
for k in v:
    x = sorted(v[k]); print(k, "toc tuc thoi o/s n", len(x), "p10/25/50/75/90", [round(x[int(len(x)*q)], 2) for q in (.1, .25, .5, .75, .9)])
dem = collections.Counter(); dai = []
for d, ds in vet.items():
    for o, a, b in ds:
        if b - a >= 1.0: dem[int(a // 30)] += 1; dai.append(b - a)
print("so tran", n)
for k in sorted(dem): print("vet bong >= 1 s (moi nick-tran), giay", k*30, round(dem[k] / n, 1))
x = sorted(dai); print("do dai vet (s) p50/p90/p99", [round(x[int(len(x)*q)], 2) for q in (.5, .9, .99)])
