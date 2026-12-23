"""Doc ban ghi tran -> du lieu gon cho hinh slide lo 28 (CHI DOC). PY lay.py RA.pkl
Moi tran: V = [(t, gio, Px, Py, tren (0/1), huong)] trong pha danh, dung DUNG ham cua cham/do_ray.py (vach, dem_gio); S = dong trang thai day du (nguoi, bom, tia, luoi)."""
import sys, bisect, pickle, hashlib
sys.dont_write_bytecode = True
from pathlib import Path
R = Path(__file__).resolve().parents[3]; sys.path.insert(0, str(R / "cham"))
import do_ray as d, bang_diem as bd
TRAN = {"095952": 27, "100307": 27, "100621": 27, "020128": 28, "020441": 28, "020722": 28, "040054": 26, "040409": 26, "040723": 26, "041037": 26}
def f(t): return R / "do_dac/ban_ghi" / ("%s_%s_pro.jsonl.gz" % ("20261224" if t[:2] == "02" or t in ("001646", "015659") else "20261223", t))
def nhan(m):
    """moi cap mau: 1 neu tinh la 'tren duong' trong so chinh; dung nguyen luat dem_gio"""
    gio = [p.t for p in m]; ra = []
    for a, b in zip(m, m[1:]):
        i, j = bisect.bisect_left(gio, a.t - d.NHIN), min(bisect.bisect_right(gio, a.t + d.NHIN), len(m) - 1)
        dx, dy = abs(m[j].x - m[i].x), abs(m[j].y - m[i].y); h = "" if max(dx, dy) < d.DUNG_YEN else "x" if dx > dy else "y"; v = d.vach(a)
        ra.append((a.t, a.gio, a.x, a.y, int(bool(v and (not h or h in v))), b.t - a.t, a.luoi, a.bom))
    return ra
if __name__ == "__main__":
    ra = {}
    for t, lo in TRAN.items():
        mang, _, _ = d.doc(f(t)); V = [nhan(m) for m in mang]; T = sum(z[5] for m in V for z in m); D = sum(z[5] for m in V for z in m if z[4]); print(t, lo, "giay %.1f tren %.1f %%" % (T, 100 * D / T), flush=True); ra[t] = V
    for t in ("020128", "020441", "020722", "001646"):
        S = []; nt = {}; dau = {}
        for s, dd in bd.mau(f(t), hashlib.sha256()):
            if "sk" in dd or "phim" in dd: continue
            for k, raw in dd.get("tho_tia", {}).items(): nt[tuple(map(int, k.split(",")))] = bytes.fromhex(raw)[0x31]
            if s.get("man") != 4 or not s.get("nguoi") or not s.get("luoi"): continue
            for b in s.get("bong") or (): dau.setdefault(b[0], s["gio"])
            S.append(dict(t=s["t"], gio=s["gio"], luoi=s["luoi"], nguoi=[(n["minh"], n["ten"], n["x"], n["y"], n["nhot"], n["guc"], n["song"], n["huong"]) for n in s["nguoi"]], bom=[(b[0], b[1], b[2], bool(b[6]), dau[b[0]]) for b in s.get("bong") or ()], tia=sorted({i for i, _, _ in bd.tia_song(s.get("tia") or (), nt)})))
        ra["S" + t] = S; print("S", t, len(S), flush=True)
    pickle.dump(ra, open(sys.argv[1], "wb"))
