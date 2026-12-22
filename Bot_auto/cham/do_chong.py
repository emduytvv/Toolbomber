"""THAN CHONG TIA bao nhieu px2 thi dinh: moi dot tia, lay chong LON NHAT cua than (hinh va may chu) + thoi gian chong >= 230, co dinh khong. Va lech hinh / may chu luc dung yen. Chi doc.
    python cham/do_chong.py [so tien trinh] TRAN ..."""
import glob, hashlib, sys
from collections import Counter
from pathlib import Path
sys.path[:0] = [str(Path(__file__).resolve().parent)]
import bang_diem as bd
def mot(f):
    nt = {}; ra = []; d0 = None; yen = []; cu = None; ty = 0; din = []
    for s, d in bd.mau(Path(f), hashlib.sha256()):
        if d.get("sk") == "dinh": din.append(d["t"]); continue
        if "sk" in d or "phim" in d: continue
        for k, raw in d.get("tho_tia", {}).items(): nt[tuple(map(int, k.split(",")))] = bytes.fromhex(raw)[0x31]
        if s.get("man") != 4 or s.get("xong") or not s.get("nguoi") or not s.get("luoi"): continue
        m = next((n for n in s["nguoi"] if n["minh"]), None)
        if m is None or m["guc"] or m["nhot"]: continue
        t = s["t"]; tia = {i for i, _, _ in bd.tia_song(s.get("tia") or (), nt)}
        a = bd.dien_tich(m["x"], m["y"], tia); b = bd.dien_tich(m["x2"], m["y2"], tia)
        if cu != (m["x"], m["y"]): cu = (m["x"], m["y"]); ty = t
        elif t - ty > .15: yen.append(max(abs(m["x"] - m["x2"]), abs(m["y"] - m["y2"])))
        che = m["khien"] or m["bat_tu"]
        if a > 0 or b > 0:
            if d0 is None or t - d0["t1"] > .12: d0 = dict(t0=t, t1=t, a=0, b=0, dai=0., che=False); ra.append(d0)
            dt = min(t - d0["t1"], .05)
            if min(a, b) >= 230: d0["dai"] += dt
            d0["a"] = max(d0["a"], a); d0["b"] = max(d0["b"], b); d0["t1"] = t; d0["che"] |= bool(che)
    for z in ra: z["dinh"] = any(z["t0"] - .05 < q < z["t1"] + .3 for q in din)
    return [(z["a"], z["b"], z["dai"], z["dinh"], z["che"]) for z in ra], yen
if __name__ == "__main__":
    from multiprocessing import Pool
    n = int(sys.argv[1]); fs = [str(bd.file_(t)) for t in sys.argv[2:]]
    with Pool(n) as p: R = p.map(mot, fs)
    Z = [z for r in R for z in r[0] if not z[4]]; C = Counter(); D = Counter(); L = Counter()
    for a, b, dai, dinh, _ in Z:
        k = int(max(a, b) // 20 * 20); k = min(k, 360); C[k] += 1; D[k] += dinh; L[k] += (dai >= .1)
    print("chong lon nhat (hinh / may chu) | dot | dinh | dot chong >= 230 lau >= 0,1 s")
    for k in sorted(C):
        if k >= 200: print("%3d-%3d%s | %4d | %3d | %3d" % (k, k + 20, "+" if k == 360 else "", C[k], D[k], L[k]))
    print("lau >= 0,1 s o muc lon nhat 260-316:", [(round(a), round(b), round(dai, 2), dinh) for a, b, dai, dinh, _ in Z if 260 <= max(a, b) < 316 and dai >= .1][:20])
    Y = sorted(y for r in R for y in r[1])
    if Y: print("dung yen > 0,15 s: lech hinh / may chu px p50 %.1f p95 %.1f p99 %.1f lon nhat %.1f (n %d)" % (Y[len(Y) // 2], Y[int(len(Y) * .95)], Y[int(len(Y) * .99)], Y[-1], len(Y)))
