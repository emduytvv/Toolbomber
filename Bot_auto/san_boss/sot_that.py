"""VÀNG SÓT THẬT sau khi boss gục (chỉ đọc bản ghi): bản đồ vết đi của 2 nick + món còn lại lúc hết trận, và từng món sót vì sao.

    python sot_that.py ban_ghi/20261219_144747_MxD.jsonl.gz ...     [GON=1: chỉ in 1 dòng mỗi trận]
Bản đồ: # khối, * món sót, chữ thường / HOA = vết của MxD / xyztt (a = 0-0,5 s sau khi gục, b = 0,5-1 s...), ! ô từng có tia.
Mỗi món sót: gần nhất 1 nick từng tới (px; pet hút chắc tay khi < 105), và nếu chạy thẳng từ chỗ đứng lúc boss gục thì nick gần hơn cần mấy giây để vào tầm (đi theo ô trống, không tính tia)."""
import math, os, sys
D = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(D, "..", x) for x in ("nao", "do_dac")]
from doc import NguonPhatLai
import do_tui
VANG = set(range(30, 36)) | {96}; NICK = ("MxD", "xyztt"); TAM = 105          # NICK đặt lại theo từng trận: các bản ghi cùng giờ (do_tui.nhom)


def toi(luoi, o, dich, bong=()):
    """số ô phải đi từ o tới ô gần nhất mà tâm cách tâm món <= TAM px"""
    cu = {o}; hang = [(o, 0)]
    for (c, r), k in hang:
        if math.hypot((c - dich[0]) * 40, (r - dich[1]) * 40) <= TAM: return k
        for a, b in ((c + 1, r), (c - 1, r), (c, r + 1), (c, r - 1)):
            if 0 <= a < 15 and 0 <= b < 13 and (a, b) not in cu and luoi[b * 15 + a] == "0": cu.add((a, b)); hang.append(((a, b), k + 1))
    return None


def mot(f):
    global NICK; NICK = tuple(do_tui.nhom(os.path.basename(f)[:15])) or NICK
    ng = NguonPhatLai(f, 0); tc = None; luc = {t: {} for t in NICK}; tia = set(); do = {}; dau = {}; gan = {}; cuoi = 0.0; luoi = None; n0 = 0; toc = {}; im = {t: 0.0 for t in NICK}; cu = {}; ct = None; da = set()
    while True:
        m = ng.lay()
        if m is None:
            if ng.het: break
            continue
        s = ng.s
        if s["man"] != 4 or not s["nguoi"]: continue
        if tc is None:
            b = next((n for n in s["nguoi"] if n["ma"] in ("N18", "N07")), None)
            if not (b and b["guc"]): continue
            tc = s["gio"]; dau = {n["ten"]: (int(n["x"] // 40), int(n["y"] // 40)) for n in s["nguoi"] if n["ten"] in NICK}
        if s["xong"] or s["gio"] < tc or (s["do"] and max(d[0] for d in s["do"]) > 14): break
        luoi = s["luoi"] or luoi; g = s["gio"] - tc; cuoi = g; do = {(d[0], d[1]): d[2] for d in s["do"] if d[2] in VANG}; da |= set(do); tia |= {(z[0], z[1]) for z in s["tia"]}
        for n in s["nguoi"]:
            if n["ten"] not in NICK: continue
            t = n["ten"]; luc[t].setdefault((int(n["x"] // 40), int(n["y"] // 40)), g); toc[t] = n["toc"]
            if ct is not None and cu.get(t) == (n["x"], n["y"]) and not n["nhot"]: im[t] += s["t"] - ct
            cu[t] = (n["x"], n["y"])
            for o in do: gan[o] = min(gan.get(o, 1e9), math.hypot(o[0] * 40 + 20 - n["x"], o[1] * 40 + 20 - n["y"]))
        ct = s["t"]
    if tc is None or luoi is None: return None
    ly = []
    for o in sorted(do):
        can = min(((toi(luoi, dau[t], o) or 99) * 40 / max(toc.get(t, 6) * 33.3, 1), t) for t in dau) if dau else (99, "?")
        ly.append((o, round(gan.get(o, 999)), round(can[0], 1), can[1]))
    return dict(roi=len(da), sot=len(do), giay=round(cuoi, 1), im={t: round(x, 1) for t, x in im.items()}, ly=ly, luoi=luoi, luc=luc, tia=tia, do=do)


if __name__ == "__main__":
    T = []; gon = os.environ.get("GON")
    for f in sys.argv[1:]:
        r = mot(f)
        if r is None: continue
        T.append(r); print(os.path.basename(f)[9:15], f"rơi {r['roi']}, sót {r['sot']}, {r['giay']} s, đứng im {r['im']} |", " ".join(f"{o}: gần nhất {g} px, cần {c} s ({t})" for o, g, c, t in r["ly"]))
        if gon or not r["sot"]: continue
        for q in range(13):
            print("   " + "".join("*" if (c, q) in r["do"] else "#" if r["luoi"][q * 15 + c] != "0" else next((chr((97 if t == NICK[0] else 65) + min(25, int(r["luc"][t][(c, q)] * 2))) for t in NICK if (c, q) in r["luc"][t]), "!" if (c, q) in r["tia"] else ".") for c in range(15)))
    if T: n = len(T); print(f"TỔNG {n} trận: sót trung bình {sum(r['sot'] for r in T) / n:.1f} / rơi {sum(r['roi'] for r in T) / n:.0f}; trận sạch {sum(not r['sot'] for r in T)}; món sót mà chạy thẳng tới chỉ cần <= 2 s: {sum(c <= 2 for r in T for _, _, c, _ in r['ly'])} / {sum(r['sot'] for r in T)}; đã từng vào tầm < {TAM} px mà vẫn còn: {sum(g < TAM for r in T for _, g, _, _ in r['ly'])}")
