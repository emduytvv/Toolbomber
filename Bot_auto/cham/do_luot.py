"""MOI CU DINH LUOT trong ban ghi: Space -> tia o Dinh hien (ms), lech (dx theo chieu luot, dy) luc Space / luc tia hien, co dinh khong. Chi doc.
    python cham/do_luot.py TRAN [TRAN ...]      (TRAN = HHMMSS hoac ngay_HHMMSS)"""
import glob, gzip, json, statistics as st, sys
from pathlib import Path
BG = Path(__file__).resolve().parent.parent / "do_dac" / "ban_ghi"
def mot(t):
    f = sorted(glob.glob(str(BG / (f"*{t}_pro.jsonl.gz"))))[-1]; nho = {}; cho = None; ra = []; h = 0; dinh = []; dem = 0; g = 0
    for l in gzip.open(f, "rt"):
        d = json.loads(l)
        if d.get("sk") == "pro_luot_mo": h = d["h"]
        if d.get("sk") == "dinh": dinh.append(d["t"]); continue
        if d.get("sk") == "pro_mon" and d.get("kieu") == "dinh" and d.get("luot"):
            o = d["o"]; cho = dict(tran=t, o=o, h=h, gio=d["gio"], t=d["t"], sp=d.get("lech"), toc=d.get("toc")); continue
        if "sk" in d or "phim" in d: 
            if cho and "ts" not in cho and d.get("phim") == [49, 1]: cho["ts"] = d["t"]
            continue
        if "nguoi" in d: nho["m"] = next((n for n in d["nguoi"] if n[0]), nho.get("m"))
        if cho and "tia" in d and "no" not in cho and any(z[1] * 15 + z[0] == cho["o"] for z in d["tia"]):
            m = nho["m"]; s = 1 if cho["h"] == 0 else -1; cx, cy = cho["o"] % 15 * 40 + 20, cho["o"] // 15 * 40 + 20
            cho["no"] = round(1000 * (d["t"] - cho.get("ts", cho["t"]))); cho["dx"] = round((m[5] - cx) * s, 1); cho["dy"] = round(m[6] - cy, 1); cho["sv"] = (round((m[7] - cx) * s, 1), round(m[8] - cy, 1)); cho["tno"] = d["t"]; ra.append(cho); cho = None
    for z in ra: z["dinh"] = any(-.02 < q - z["tno"] < .9 for q in dinh)
    return ra
if __name__ == "__main__":
    R = [z for t in sys.argv[1:] for z in mot(t)]
    for z in R: print(z["tran"], "%.2f" % z["gio"], "no sau %3d ms" % z["no"], "Space lech", z["sp"], "toc", z["toc"], "| luc no dx %5.1f dy %5.1f sv %s" % (z["dx"], z["dy"], z["sv"]), "DINH" if z["dinh"] else "")
    if R: q = sorted(z["no"] for z in R); print("n", len(R), "dinh", sum(z["dinh"] for z in R), "Space->no: min %d giua %d max %d" % (q[0], st.median(q), q[-1]))
