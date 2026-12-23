"""SLIDE "hoi sau soi", trang 3: moi lan nao doi viec tu mua / cho / nhat / farm / don le sang NOI o pha danh (con <= 14 thung), than dang o dau. Chi doc ban ghi.
   PY hoi_noi.py [--ds]      -> dem lo 27; --ds: liet ke tung lan, kem luc than vao hop giua o cua o noi va luc tha bom"""
import sys, os, glob, json, gzip, bisect, collections
sys.dont_write_bytecode = True
import ve_slide as v
R = v.R; LO27 = "095952 100307 100621".split(); HOP = 15.; NOI = ("noi",)
def su_kien(ten):
    ra = []
    for l in gzip.open(glob.glob(R + "/do_dac/ban_ghi/202612*_%s_pro.jsonl.gz" % ten)[0], "rt"):
        if '"sk"' in l[:80]:
            d = json.loads(l)
            if "sk" in d and "t" in d: ra.append(d)
    return sorted(ra, key=lambda d: d["t"])
def lech(m): c, r = int(m["x"] // 40), int((m["y"] + 4) // 40); return c, r, m["x"] - c * 40 - 20, m["y"] - r * 40 - 20
def tren_duong(c, r, x, y, f):
    """ten duong co dinh ma than dang dung (|sai| <= 2,5 px), None neu khong; f = tap o di duoc"""
    if (c, r) not in f: return None
    if abs(x + 17) <= 2.5 and (c - 1, r) in f: return "trai"
    if abs(x - 17) <= 2.5 and (c + 1, r) in f: return "phai"
    if abs(y - 8.5) <= 2.3 and (c, r + 1) in f: return "duoi"
def chuyen(ten):
    C = v.canh.Canh(glob.glob(R + "/do_dac/ban_ghi/202612*_%s_pro.jsonl.gz" % ten)[0]); S = C.S; tt = [s["t"] for s in S]; sk = su_kien(ten); qd = [d for d in sk if d["sk"] == "qd"]; ra = []
    for a, b in zip(qd, qd[1:]):
        if b.get("viec") != "noi" or a.get("viec") not in ("mua", "cho", "nhat", "farm", "don", "le", "don_le"): continue
        i = bisect.bisect_right(tt, b["t"] + 1e-6) - 1; s = S[i]; m = next((n for n in s["nguoi"] if n["minh"]), None)
        if m is None or s["luoi"].count("2") > 14: continue
        c, r, x, y = lech(m); bom = {(z[1], z[2]) for z in s["bong"]}; f = {(k % 15, k // 15) for k, z in enumerate(s["luoi"]) if z == "0"} - bom; o = b["dich"]
        z = dict(ten=ten, i=i, t=b["t"], gio=s["gio"], tu=a["viec"], x=m["x"], y=m["y"], o=(c, r), lech=(x, y), ngoai=max(abs(x), abs(y)) > HOP, duong=tren_duong(c, r, x, y, f), dich=(o % 15, o // 15) if isinstance(o, int) else None)
        for p in S[i:i + 200]:                                    # luc than vao hop giua o cua o dich / luc tha bom
            q = next((n for n in p["nguoi"] if n["minh"]), None)
            if q is None or p["t"] > b["t"] + .8: break
            u = lech(q)
            if "vao" not in z and u[:2] == z["dich"] and max(abs(u[2]), abs(u[3])) <= HOP: z["vao"] = p["t"] - b["t"]
            if "tam" not in z and u[:2] == z["dich"] and max(abs(u[2]), abs(u[3])) <= 5: z["tam"] = p["t"] - b["t"]
        d = next((d for d in sk if d["sk"] == "dat" and b["t"] < d["t"] < b["t"] + .8), None)
        if d: z["dat"] = (d["o"] % 15, d["o"] // 15), d["t"] - b["t"]
        ra.append(z)
    return ra, collections.Counter(d.get("viec") for d in qd)
if __name__ == "__main__":
    T = []
    for ten in LO27: L, K = chuyen(ten); T += L; print(ten, len(L), "ngoai hop", sum(z["ngoai"] for z in L), dict(K))
    print("LO 27: doi sang noi", len(T), "ngoai hop +-15:", sum(z["ngoai"] for z in T), "| dung dung tren duong co dinh:", sum(bool(z["duong"]) for z in T), "| tu", dict(collections.Counter(z["tu"] for z in T)))
    print("tu lech 17 px ve giua o: %.0f ms o 333 px/s, %.0f ms o 290 px/s" % (17 / .333, 17 / .290))
    if "--ds" in sys.argv:
        for z in T:
            if z["ngoai"]: print(z["ten"], "%.3f" % z["gio"], z["tu"], "(%.1f, %.1f)" % (z["x"], z["y"]), z["o"], "lech %.1f %.1f" % z["lech"], z["duong"], "dich", z["dich"], {k: z[k] if k == "dat" else round(z[k], 3) for k in ("vao", "tam", "dat") if k in z})
