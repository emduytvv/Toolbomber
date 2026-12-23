"""SLIDE "hoi sau soi", trang 1: tim ca THAT bot chay DOC xuyen het mot o Q (pha danh) ma hai ben Q deu khong noi thong: mot ben BI CHAN (tuong / thung / bom), ben kia o TRONG nhung goc phia truoc bi chan (vach cut).
   Chi xet chay DOC: chay ngang tren duong duoi canh bom thi game van cho qua (hoi_sat_vat.py). PY hoi_cut.py -> cac ca, xep theo do thang cua vet"""
import sys, os, glob
sys.dont_write_bytecode = True
import ve_slide as v
R = v.R
def tim(ten):
    C = v.canh.Canh(glob.glob(R + "/do_dac/ban_ghi/202612*_%s_pro.jsonl.gz" % ten)[0]); S = C.S; ra = []; P = [next((n for n in s["nguoi"] if n["minh"]), None) for s in S]; i = 0
    while i < len(S) - 2:
        a = P[i]
        if not a or not a["song"] or a["nhot"] or a["guc"] or S[i]["luoi"].count("2") > 14: i += 1; continue
        j = i
        while j + 1 < len(S) and P[j + 1] and S[j + 1]["t"] - S[j]["t"] < .05 and abs(P[j + 1]["x"] - P[j]["x"]) < 1.5 * (j > i or 1) and (P[j + 1]["y"] - P[j]["y"]) * ((P[min(i + 2, len(S) - 1)] or a)["y"] - a["y"]) > 0: j += 1
        b = P[j]
        if j > i + 4 and abs(b["y"] - a["y"]) >= 40:
            d = 1 if b["y"] > a["y"] else -1; m = P[(i + j) // 2]
            for r in range(1, 12):
                y0, y1 = r * 40, r * 40 + 40; lo, hi = min(a["y"], b["y"]) + 4, max(a["y"], b["y"]) + 4
                if lo > y0 + 4 or hi < y1 - 4: continue                      # diem xep o di gan het o Q theo chieu doc
                k = next(k for k in range(i, j + 1) if (P[k]["y"] + 4 - (y0 if d > 0 else y1)) * d >= -3); s = S[k]; c = int(P[k]["x"] // 40); bom = {(z[1], z[2]) for z in s["bong"]}
                loai = lambda c, r: "mep" if not (0 <= c < 15 and 0 <= r < 13) else "bom" if (c, r) in bom else {"1": "tuong", "2": "thung"}.get(s["luoi"][r * 15 + c])
                for e in (1, -1):
                    if loai(c + e, r) and not loai(c - e, r) and loai(c - e, r + d) and not any(loai(c, r + z) for z in (-1, 0, 1)): ra.append((ten, s["gio"], (c, r), d, loai(c + e, r), loai(c - e, r + d), loai(c - e, r - d), P[k]["x"] - c * 40 - 20, abs(b["y"] - a["y"]), S[i]["gio"], S[j]["gio"], (c + e, r), (c - e, r + d)))
        i = max(j, i + 1)
    return ra
if __name__ == "__main__":
    ds = sys.argv[1:] or sorted(f.split("_")[-2] for f in glob.glob(R + "/do_dac/ban_ghi/2026122[23]_*_pro.jsonl.gz"))
    for t in ds:
        for z in tim(t): print(z[0], "%.2f" % z[1], "Q H%dC%d" % (z[2][1] + 1, z[2][0] + 1), "xuong" if z[3] > 0 else "len", "ben chan", z[4], "| goc truoc", z[5], "| goc sau", z[6], "| lech ngang %.1f, chay %.0f px, %.2f-%.2f" % z[7:11])
