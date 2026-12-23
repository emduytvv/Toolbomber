"""SLIDE "hoi sau soi": than CHAY THANG tren vach duong ma o ben kia vach dang bi CHAN (bom / thung / tuong) -> game co cho khong, co bi keo ve giua lan khong. Chi doc ban ghi.
   Mot luot = chuoi mau lien nhau, chay doc theo vach (dai b cua thuoc: ngang lech xuong 6,2..10,8; doc |lech ngang| 14,5..19,5), o canh vach bi chan suot, o phia truoc trong. Bom: bo qua qua ma than dang de len luc no hien (vua tha).
   PY hoi_sat_vat.py TRAN...  -> dem theo vat va truc; luot >= 20 px: toc, px bi day vuong goc"""
import sys, os, glob, collections, statistics as tk
sys.dont_write_bytecode = True
import ve_slide as v
R = v.R
def luot(ten):
    C = v.canh.Canh(glob.glob(R + "/do_dac/ban_ghi/202612*_%s_pro.jsonl.gz" % ten)[0]); ra = []; cu = None; mien = {}; thay = set()
    def dong():
        nonlocal cu
        if cu and len(cu["P"]) > 2: ra.append(cu)
        cu = None
    for a, b in zip(C.S, C.S[1:]):
        m, n = (next((q for q in s["nguoi"] if q["minh"]), None) for s in (a, b))
        for z in b["bong"]:                                                       # bom moi hien duoi than: mien cho toi khi than roi het o
            if z[0] not in thay:
                thay.add(z[0])
                if n and abs(n["x"] - z[1] * 40 - 20) < 36 and abs(n["y"] + 11.5 - z[2] * 40 - 20) < 27.5: mien[z[0]] = 1
            elif z[0] in mien and not (n and abs(n["x"] - z[1] * 40 - 20) < 36 and abs(n["y"] + 11.5 - z[2] * 40 - 20) < 27.5): del mien[z[0]]
        if not m or not n or not m["song"] or n["nhot"] or n["guc"] or b["t"] - a["t"] > .05: dong(); continue
        dx, dy = n["x"] - m["x"], n["y"] - m["y"]
        if max(abs(dx), abs(dy)) < .5: continue
        if max(abs(dx), abs(dy)) > 14: dong(); continue
        truc = "x" if abs(dx) >= abs(dy) else "y"; x, y = n["x"], n["y"]; c, r = int(x // 40), int((y + 4) // 40); lx, ly = x - c * 40 - 20, y - r * 40 - 20; bom = {(z[1], z[2]) for z in b["bong"] if z[0] not in mien}; tatca = {(z[1], z[2]) for z in b["bong"]}
        def loai(c, r):
            if not (0 <= c < 15 and 0 <= r < 13): return "mep"
            return "bom" if (c, r) in bom else {"1": "tuong", "2": "thung"}.get(b["luoi"][r * 15 + c]) if (c, r) not in tatca or b["luoi"][r * 15 + c] != "0" else "moi"
        o = (c, r + 1) if truc == "x" and 6.2 <= ly <= 10.8 else (c + (1 if lx > 0 else -1), r) if truc == "y" and 14.5 <= abs(lx) <= 19.5 else None; k = loai(*o) if o else None; h = (truc, (dx if truc == "x" else dy) > 0)
        if k not in ("bom", "tuong", "thung"): dong(); continue
        if cu and (cu["h"], cu["o"]) != (h, o): dong()
        if cu is None: cu = dict(ten=ten, h=h, k=k, o=o, gio=a["gio"], t=a["t"], P=[(m["x"], m["y"])], G=[a["t"]])
        cu["P"].append((x, y)); cu["G"].append(b["t"])
    dong(); return ra
if __name__ == "__main__":
    ds = sys.argv[1:] or [f[-20:-14] for f in []]
    if ds == ["tat"]: ds = sorted(f.split("_")[-2] for f in glob.glob(R + "/do_dac/ban_ghi/2026122[23]_*_pro.jsonl.gz"))
    L = [z for t in ds for z in luot(t)]; B = collections.defaultdict(list)
    for z in L:
        a, b = z["P"][0], z["P"][-1]; i = z["h"][0] == "y"; z["dai"] = abs(b[i] - a[i]); q = [p[1 - i] for p in z["P"]]; z["day"] = max(q) - min(q); z["toc"] = z["dai"] / (z["G"][-1] - z["G"][0]); B[z["h"][0], z["k"]].append(z)
    print("tran", len(ds))
    for k, Z in sorted(B.items()):
        D = [z for z in Z if z["dai"] >= 20]; print("chay", {"x": "NGANG", "y": "DOC"}[k[0]], "canh", k[1], "| luot", len(Z), "| >= 20 px:", len(D), "| dai >= 36:", sum(z["dai"] >= 36 for z in D), "| toc giua %.0f" % (tk.median(z["toc"] for z in D) if D else 0), "| bi day vuong goc > 1 px:", sum(z["day"] > 1 for z in D))
        for z in sorted(D, key=lambda z: -z["dai"])[:6]: print("     ", z["ten"], "%.2f" % z["gio"], "o chan", z["o"], "dai %.0f toc %.0f day %.1f tu (%.1f, %.1f)" % (z["dai"], z["toc"], z["day"], *z["P"][0]))
