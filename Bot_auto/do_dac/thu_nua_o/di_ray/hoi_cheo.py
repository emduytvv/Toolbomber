"""SLIDE "hoi sau soi": bam phim di toi trong khi than con vat sang lan co O CHEO phia truoc bi chan (o ngay truoc mat trong). Game CHO DI THANG hay KEO ve giua lan? Chi doc ban ghi.
   Chi tinh keo tu 45 ms sau lan bam phim (truoc do con troi theo phim cu). Moi lan than sap cat vao cot / hang moi: dem 1 lan. lech = lech vuong goc ve phia o cheo (px) ngay truoc do. KEO = vi tri dich vuong goc >= 2 px ve giua lan khi phim van giu huong cu; THANG = tien >= 20 px ma dich < 1 px.
   PY hoi_cheo.py -> bang theo truc x loai vat x muc lech"""
import sys, os, glob, json, gzip, bisect, collections
sys.dont_write_bytecode = True
import ve_slide as v
R = v.R; PH = {124: (1, 0), 123: (-1, 0), 125: (0, 1), 126: (0, -1)}; K = collections.Counter(); VD = collections.defaultdict(list)
for f in sorted(glob.glob(R + "/do_dac/ban_ghi/2026122[23]_*_pro.jsonl.gz")):
    ten = f.split("_")[-2]; C = v.canh.Canh(f); S = C.S; giu = []; E = []
    for l in gzip.open(f, "rt"):
        if '"phim"' in l:
            d = json.loads(l); k, x = d["phim"][:2]
            if k in PH: giu = [q for q in giu if q != k] + [k] * bool(x); E.append((d["t"], giu[-1] if giu else None))
    E.sort(key=lambda e: e[0]); te = [e[0] for e in E]; P = [(s, next((n for n in s["nguoi"] if n["minh"]), None)) for s in S]; bo = -1
    for i, (s, m) in enumerate(P):
        if i <= bo or not m or not m["song"] or m["nhot"] or m["guc"]: continue
        j = bisect.bisect_right(te, s["t"]) - 1
        if j < 0 or E[j][1] is None: continue
        d = PH[E[j][1]]; x, y = m["x"], m["y"]; c, r = int(x // 40), int((y + 4) // 40); lx, ly = x - c * 40 - 20, y - r * 40 - 20; lech = ly if d[0] else lx; tien = (lx * d[0] + ly * d[1])
        if not (2 <= tien <= 12): continue                                      # vua qua tam o, sap lan sang o truoc
        s_ = 1 if lech > 0 else -1; de = (ly - 1 if s_ > 0 else -ly - 24) if d[0] else abs(lx) - 4      # px than de sang lan cheo
        if de < 1: continue
        bom = {(z[1], z[2]): C.minh and z[0] in C.minh for z in s["bong"]}; L = lambda c, r: "mep" if not (0 <= c < 15 and 0 <= r < 13) else "bom" if (c, r) in bom else {"1": "tuong", "2": "thung", "0": None}[s["luoi"][r * 15 + c]]
        t_, ch, ben = (c + d[0], r + d[1]), (c + d[0] + (0 if d[0] else s_), r + d[1] + (s_ if d[0] else 0)), (c + (0 if d[0] else s_), r + (s_ if d[0] else 0))
        if L(*t_) or not L(*ch): continue
        het = te[j + 1] if j + 1 < len(te) else 9e9; w = [(p, q) for p, q in P[i:i + 25] if q and p["t"] <= het + .012]
        w = [z for z in w if z[0]["t"] >= te[j] + .045]
        if len(w) < 3: continue
        x0, y0 = w[0][1]["x"], w[0][1]["y"]
        q = w[-1][1]; di = (q["x"] - x) * d[0] + (q["y"] - y) * d[1]; keo = max(-s_ * ((z["y"] - y0) if d[0] else (z["x"] - x0)) for _, z in w); kq = "KEO" if keo >= 2 else "THANG" if di >= 16 and abs(keo) < 1 else None
        if kq is None: continue
        bo = i + len(w); muc = "de 1-4" if de < 4 else "de 4-10" if de < 10 else "de >= 10"; key = ("NGANG " + ("cheo duoi" if s_ > 0 else "cheo tren") if d[0] else "DOC", L(*ch), muc); K[key + (kq,)] += 1; z0 = next((z for z in s["bong"] if (z[1], z[2]) == ch), None); VD[key + (kq,)].append("%s %.2f (%.1f,%.1f) de %.1f ben %s %s" % (ten, s["gio"], x, y, de, L(*ben), "qua %s tuoi %.2f sau %.2f lech %.1f" % ("minh" if z0[0] in C.minh else "may", s["t"] - C.hien[z0[0]], w[-1][0]["t"] - s["t"], lech) if z0 else ""))
for k, n in sorted(K.items()): print(k, n); [print("     ", z) for z in (VD[k] if "--ds" in sys.argv else VD[k][:3])]
