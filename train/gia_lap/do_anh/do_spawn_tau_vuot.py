"""do_spawn_tau_vuot.py: chỉ đọc quyet_dinh.txt: điểm xuất phát, số lần đứng ở từng ô vùng tàu (đi được), tốc đoạn thẳng, vượt tâm ô đích."""
import json, glob, os, collections, statistics as st
G = "/Users/mai.ngx/BomberTool/train/du_lieu/ghi"
bad = {"113341", "114428", "114550", "114644", "114914"}
tham = collections.Counter(); spawn = collections.Counter()
toc = {"hlm36": [], "bluee": []}; vuot = {"hlm36": [], "bluee": []}
bong_moi = collections.defaultdict(list)  # phut -> so bong moi / phut / tran
ntran = 0; dt_ds = []
for d in sorted(glob.glob(G + "/*_tap_boss")):
    if any(b in d for b in bad): continue
    nick = "hlm36" if "hlm36" in d else "bluee"
    rec = []
    for s in open(d + "/quyet_dinh.txt", errors="replace"):
        if s.startswith("{") and '"toi"' in s:
            try: r = json.loads(s)
            except ValueError: continue
            if r.get("viec") == "kinh_soi": continue
            rec.append(r)
    if not rec: continue
    ntran += 1
    r0 = [r for r in rec if not r.get("doan")]
    if r0: spawn[(int(r0[0]["toi"][0]), int(r0[0]["toi"][1]))] += 1
    for r in r0: tham[(int(r["toi"][0]), int(r["toi"][1]))] += 1
    for a, b in zip(rec, rec[1:]): dt_ds.append(b["t"] - a["t"])
    # toc: doan thang >= 1.5 o, cung huong, lech ngang < 0.15
    i = 0
    while i < len(r0) - 3:
        j = i; p0 = r0[i]["toi"]
        while j + 1 < len(r0) and r0[j+1]["t"] - r0[j]["t"] < 0.2:
            q = r0[j+1]["toi"]
            if abs(q[1] - p0[1]) < 0.15 or abs(q[0] - p0[0]) < 0.15: j += 1
            else: break
        p1 = r0[j]["toi"]; T = r0[j]["t"] - r0[i]["t"]
        L = abs(p1[0]-p0[0]) + abs(p1[1]-p0[1])
        if L >= 1.5 and T > 0.2 and min(abs(p1[0]-p0[0]), abs(p1[1]-p0[1])) < 0.15:
            # chi lay phan dang di (bo dung dau / cuoi): toc = L / T (can duoi)
            toc[nick].append(L / T)
        i = max(j, i + 1)
    # vuot: khung duong != [] -> [] / None (tha phim), do p di them bao xa trong 0.5 s
    for k in range(1, len(r0) - 6):
        a, b = r0[k-1], r0[k]
        if a.get("duong") and len(a["duong"]) == 1 and b.get("duong") == [] :
            p = b["toi"]; later = [r for r in r0[k:k+8] if r["t"] - b["t"] <= 0.5]
            if len(later) < 3: continue
            # huong di truoc do
            pa = a["toi"]; dx, dy = p[0]-pa[0], p[1]-pa[1]
            if abs(dx) + abs(dy) < 0.05: continue
            ax = 0 if abs(dx) > abs(dy) else 1; sg = 1 if (dx if ax == 0 else dy) > 0 else -1
            tam = a["duong"][0][ax] + 0.5
            xa = max((r["toi"][ax] - tam) * sg for r in later)
            vuot[nick].append(xa)
    # bong moi theo phut
    truoc = set()
    for r in rec:
        nay = set(map(tuple, r.get("bong") or []))
        for o in nay - truoc:
            if not any(abs(o[0]-q[0]) + abs(o[1]-q[1]) <= 1 for q in truoc):
                bong_moi[int(r["t"] // 30)].append(1)
        truoc = nay
print("so tran", ntran)
print("khung dt trung vi", st.median(dt_ds), "p90", sorted(dt_ds)[int(.9*len(dt_ds))])
print("spawn", spawn.most_common())
for n in toc:
    x = sorted(toc[n]); print(n, "toc o/s n", len(x), "p25/50/75/90", [round(x[int(len(x)*q)], 2) for q in (.25, .5, .75, .9)])
for n in vuot:
    x = sorted(vuot[n]); 
    if x: print(n, "vuot qua tam o dich (o) n", len(x), "p10/50/90", [round(x[int(len(x)*q)], 2) for q in (.1, .5, .9)])
for k in sorted(bong_moi): print("bong moi (moi nick-tran) giay", k*30, "-", k*30+30, round(len(bong_moi[k]) / ntran, 1))
tau = {(c, r): tham[(c, r)] for c in range(4, 11) for r in range(2, 8)}
print("tham vung tau:"); 
for r in range(2, 8): print(r, [tham[(c, r)] for c in range(4, 11)])
json.dump({f"{c},{r}": tham[(c, r)] for c in range(15) for r in range(13)}, open("tham.json", "w"))
