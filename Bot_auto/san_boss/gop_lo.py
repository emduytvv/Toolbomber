"""Gộp 1 lô: túi đỏ, bóng / tầm BLUEE sau giây 15, khoảng cách giữa các lần nhốt sau khi hết đồ, keo.   python gop_lo.py FILE_GỐC ...   (chỉ đọc)"""
import collections, statistics as st, sys
from bang_lo import nap, tia_cua, KB, BOSS
DO = ("shield", "tshield", "pin", "glue", "remote", "ginseng")
tong = collections.defaultdict(list)
for goc in sys.argv[1:]:
    L = nap(goc, "MxD"); kh = [s for s, e in L if e is None and s["man"] == 4 and s["nguoi"]]; boss = next(n for s in kh for n in s["nguoi"] if n["ma"] in BOSS); bid = boss["id"]
    nhot = []; cu = None; chet = None; het = None; bt = []; phu = cham = 0.0; truoc = None
    for s in kh:
        b = next((n for n in s["nguoi"] if n["id"] == bid), None); m = next((n for n in s["nguoi"] if n["minh"]), None); t = s["tui"] or {}
        if b and cu and b["nhot"] and not cu["nhot"]: nhot.append(s["gio"])
        if b and b["guc"] and chet is None: chet = s["gio"]
        cu = b or cu
        if het is None and s["gio"] > 1 and t and not any(t.get(k) for k in DO): het = s["gio"]
        if m and s["gio"] > 15 and not m["guc"] and (chet is None or s["gio"] < chet): bt.append((m["bong"], m["suc"], m["toc"]))
        if truoc and b and b["toc"] == 1 and not b["thu"] and not b["nhot"] and chet is None:
            dt = s["gio"] - truoc; cham += dt; o = (int(b["x2"] // 40), int(b["y2"] // 40)); phu += dt * any(KB.get(z[6]) == "MxD" and o in tia_cua(tuple(z[1:3]), s["luoi"], z[5] or 7) for z in s["bong"])
        truoc = s["gio"]
    tui = {t: sum(e.get("sk") == "boss_nhat" and e["ma"] == 35 and e.get("mot_minh", True) for s, e in (L if t == "MxD" else nap(goc, t)) if e) for t in ("MxD", "xyztt")}
    kc = [round(y - x, 1) for x, y in zip(nhot, nhot[1:])]; sau = [round(y - x, 1) for x, y in zip(nhot, nhot[1:]) if het and y > het]
    c = collections.Counter(x[:2] for x in bt); loai = BOSS[boss["ma"]]
    print(f"{goc[9:]} {loai:13} {'hạ ' + format(chet, '.1f') if chet else 'KHÔNG hạ':>9} | nhốt {[round(x, 1) for x in nhot]} | hết đồ lúc {het and round(het, 1)} | cách nhau sau khi hết đồ {sau} | keo {cham:.1f} s, phủ {phu:.1f} s ({100 * phu / cham if cham else 0:.0f}%) | túi đỏ {tui} | (bóng, tầm) sau 15 s: {c.most_common(3)}")
    tong["cham"].append(cham); tong["phu"].append(phu); tong["sau"] += sau; tong["truoc"] += [k for k, y in zip(kc, nhot[1:]) if not (het and y > het)]; tong["bong"] += [x[0] for x in bt]; tong["tam"] += [x[1] for x in bt]; tong["toc"] += [x[2] for x in bt]; tong[loai].append(chet)
md = lambda v: f"trung vị {st.median(v):.1f} ({min(v):.1f}–{max(v):.1f}, n {len(v)})" if v else "không có"
print("KEO gộp: chậm", round(sum(tong["cham"]), 1), "s, phủ", round(sum(tong["phu"]), 1), "s =", round(100 * sum(tong["phu"]) / max(0.1, sum(tong["cham"]))), "%"); print("khoảng cách 2 lần nhốt: còn đồ", md(tong["truoc"]), "| sau khi hết đồ", md(tong["sau"]))
print("BLUEE sau giây 15: bóng", md(tong["bong"]), "tầm", md(tong["tam"]), "tốc", md(tong["toc"]))
for k in BOSS.values(): v = tong[k]; print(k, f"hạ {sum(x is not None for x in v)}/{len(v)}", md([x for x in v if x is not None]))
