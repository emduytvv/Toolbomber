"""BÀN DIỄN TẬP nhỏ để bắt lỗi code (không phải sân luyện: máy chỉ đi lang thang). Chạy đúng VongPro, không đụng game.

    python nao_pro/dien_tap.py [--giay 60] [--hat 1] [--in]      đếm đòn nối, món, và lần MÌNH đứng trong tia không khiên (phải là 0)
Trễ theo số đo: bóng hiện 85 ms, món 80 ms, kích 145 ms, Đinh 65 ms, tia 0,76 s lan 33 ms / ô. Phi tiêu: TẠM cho 18 ô / s (chưa đo).
"""
import argparse, os, random, struct, sys
D = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [D, os.path.join(D, "..", "nao")]
from collections import Counter
sys.path.append(os.path.join(D, "do")); import va_vat; sys.path.remove(os.path.join(D, "do"))                        # VA_VAT=1: thân mình đi theo luật va vật ĐO được, xem do/va_vat.py
from vong_pro import VongPro
from giu_phim import DieuKhien
from nguy import trung_nhieu
from kieu import SoDo, COT, HANG
from duong import BEN, VEC, N, cs, o_, o_cua, tam_px, o_phu

O_DO = ["spring", "tshield", "shield", "glue", "remote", "pin", "dart", "ginseng", "radar", "", "autoshield", "drill", "", "banana", "needle", "trap", "scanner", "cautoshield"] + [""] * 6      # bộ 19/12 12:00: không Khiên Plus


class Phim(DieuKhien):
    def __init__(self): super().__init__(None); self.sp = 0; self.ms = []
    def space(self): self.sp += 1
    def mon(self, o): self.ms.append(o)


def chay(giay=60, hat=1, ke=False, luoi=None, toc_pt=18.0):
    rd = random.Random(hat); random.seed(hat); luoi = luoi or "".join("1" if (i % COT, i // COT) in ((6, 6), (7, 6), (8, 6), (1, 1), (13, 1), (1, 11), (13, 11)) else "0" for i in range(N)); so = SoDo(); dk = Phim(); sk = []; t0 = 1000.0; t = t0; dt = 0.0083
    v = VongPro(dk, None, "diễn tập", lambda ten, **k: sk.append((round(t - t0, 2), ten, k)))
    trong = [i for i in range(N) if luoi[i] == "0" and sum(luoi[j] == "0" for _, j in BEN[i]) >= 2]; gan = lambda o: min(trong, key=lambda i: abs(i % COT - o[0]) + abs(i // COT - o[1])); x, y = tam_px(gan((3, 3))); may = [dict(id=f"m{k}", x=float(tam_px(i)[0]), y=float(tam_px(i)[1]), h=rd.randrange(4)) for k, i in enumerate((gan((11, 3)), gan((11, 9)), gan((4, 9)), gan((9, 2))))]
    bong = []; tia = []; hen = []; dinh = set(); khien = 0.0; tui = {"radar": 6, "tshield": 1, "spring": 3, "shield": 2, "needle": 1, "dart": 3, "remote": 3, "pin": 3}; sid = 0; bst = 0; dem = Counter(); dinh_truoc = False; bay = []; hit_cu = -9; radar = t0; bay_den = None
    wn = []; wc = []
    def no(ds, t):
        hang = list(ds); xong = []
        while hang:
            b = hang.pop()
            if b not in bong: continue
            bong.remove(b); xong.append(b); phu = o_phu(luoi, b["o"], b["suc"])[0]
            for j in phu: k = abs(j % COT - b["o"] % COT) + abs(j // COT - b["o"] // COT); tia.append((j, t + 0.033 * max(0, k - 1), t + 0.033 * max(0, k - 1) + 0.76))
            hang += [z for z in bong if z["o"] in phu]
        tuoi = [t - b["t"] for b in xong]
        if xong and max(tuoi) >= 2.7 and not any(b["xa"] for b in xong): g = sum(x < 0.6 for x in tuoi); dem["goc"] += 1; dem["goc_bo_trong"] += len(xong) == 1; dem["goc_noi_sat"] += g > 0; dem["goc_keo2"] += g > 1; w = sorted(x for x in tuoi if x < 0.9); wn.extend(w); wc.extend(w[:1])      # cùng thước dem_noi.py
        return xong
    while t - t0 < giay:
        t += dt; gio = t - t0 + 5
        for e in [e for e in hen if e[0] <= t]:
            hen.remove(e); k = e[1]
            if k == "bong" and not any(b["o"] == e[2] for b in bong): sid += 1; bst += 1; bong.append(dict(id=sid, o=e[2], t=t, suc=8, xa=e[3], bst=bst))
            elif k == "kich": no([b for b in bong if b["xa"]], t)
            elif k == "dinh_no": dinh.discard(e[2]); sid += 1; b = dict(id=sid, o=e[2], t=t, suc=8, xa=False, bst=0); bong.append(b); no([b], t); bst += 1
            elif k == "dinh": dinh.add(e[2])
            elif k == "khien": khien = t + 2.97
            elif k == "khien5": khien = t + 4.97
            elif k == "dart": no([b for b in bong if b["id"] == e[2]], t)
        no([b for b in bong if not b["xa"] and t - b["t"] >= 2.975], t); tia = [z for z in tia if z[2] > t]; bay = [z for z in bay if z[5] > t]
        o_tia = {}
        for j, a, z in tia:
            if a <= t: o_tia[j] = max(o_tia.get(j, 0), z - t)
        for m in may:                                                         # máy lang thang, tránh tia đang cháy
            i = o_cua(m["x"], m["y"]); cx, cy = tam_px(i)
            if abs(m["x"] - cx) < 3 and abs(m["y"] - cy) < 3:
                mo = [h for h, j in BEN[i] if luoi[j] == "0" and not any(b["o"] == j for b in bong) and j not in o_tia]
                if m["h"] not in mo or rd.random() < 0.25: m["h"] = rd.choice(mo) if mo else None
                m["x"], m["y"] = (m["x"], cy) if m["h"] in (0, 1) else (cx, m["y"]) if m["h"] is not None else (cx, cy)
            if m["h"] is not None: m["x"] += VEC[m["h"]][0] * 230 * dt; m["y"] += VEC[m["h"]][1] * 230 * dt
        h = dk.giu; i = o_cua(x, y); cx, cy = tam_px(i)
        if bay_den and t >= bay_den[0]:                                      # Lò xo: 2 ô theo hướng nhìn nếu ô đáp trống
            a, z, x0, y0, hb = bay_den; i1 = o_cua(x0, y0); j = dict(BEN[i1]).get(hb); k = j is not None and dict(BEN[j]).get(hb)
            if k and luoi[k] == "0" and not any(b["o"] == k for b in bong):
                q = min((t - a) / (z - a), 1.0); tx, ty = tam_px(k); x, y = x0 + (tx - x0) * q, y0 + (ty - y0) * q
                if q >= 1: bay_den = None; dem["lo_xo_dap"] += 1
            else: bay_den = None; dem["lo_xo_hut"] += 1
        elif va_vat.BAT: x, y = va_vat.di(x, y, h, 333 * dt, luoi, {b["o"] for b in bong}); i = o_cua(x, y)
        elif h is not None:
            dc, dr = VEC[h]; q = 333 * dt; e = (x - cx) * dc + (y - cy) * dr; j = next((j for g, j in BEN[i] if g == h), None)
            if j is None or luoi[j] != "0" or any(b["o"] == j for b in bong): q = min(q, max(0.0, -e))
            x += dc * q; y += dr * q; i = o_cua(x, y)
        if khien < t and trung_nhieu(x, y, [o_(j) for j in o_tia], so):
            if t - hit_cu > 1.0: dem["MINH_DINH"] += 1; sk.append((round(t - t0, 2), "MINH_DINH", {"o": o_(i), "viec": v.q and v.q.viec}))
            hit_cu = t
        ng = [dict(id="toi", ten="xHyo", minh=True, ma="", huong="", thu="", x=x, y=y, x2=x, y2=y, di=1, nhot=0, song=1, guc=0, bat_tu=0, khien=int(khien > t), bong=9, suc=8, toc=10, hu=0, toi_da=0, radar=int(max(0, radar - t) * 1000), khien_ms=int(max(0, khien - t) * 1000), nguyen="")]
        ng += [dict(id=m["id"], ten=m["id"], minh=False, ma="", huong="Right Left Down Up".split()[m["h"]] if m["h"] is not None else "", thu="", x=m["x"], y=m["y"], x2=m["x"], y2=m["y"], di=int(m["h"] is not None), nhot=0, song=1, guc=0, bat_tu=0, khien=0, bong=0, suc=0, toc=7, hu=0, toi_da=0, radar=0, khien_ms=0, nguyen="") for m in may]
        tb = []
        for b in bong: e = bytearray(0x90); e[0x5c] = b["xa"]; struct.pack_into("<i", e, 0x88, b["bst"]); tb.append(bytes(e))
        tby = [struct.pack("<2i", *o_(i_)) + b"pin" + bytes(20) + b"\x03" + bytes(0x30) for i_ in dinh]; nguoi_b = [bytes(0x158)] * 5
        s = dict(t=t, gio=gio, con=int(180 - gio), man=4, xong=0, luoi=luoi, nguoi=ng, bong=[(b["id"], *o_(b["o"]), 0, 0, b["suc"], "B") for b in bong], tia=[(*o_(j), min(c, 0.64), 1, 0) for j, c in o_tia.items()], do=[], soi=[], soi_con=-1, goi=0, tho={"bong": tb, "bay": tby, "nguoi": nguoi_b}, tui=dict(tui), huong_nhan=VEC[h] if h is not None else (0, 0), phi_tieu=tuple(z[:5] for z in bay))
        dk.sp = 0; dk.ms = []; v.xu_ly(s, {"toi": "B", **{m["id"]: "" for m in may}}, O_DO); i = o_cua(x, y)
        if dk.sp:
            i = o_cua(x, y + 4)      # ô bom = ô chứa (x, y + 4) của HÌNH (SO_DO mục L)
            if any(b["xa"] for b in bong): hen.append((t + 0.145, "kich"))
            elif i in dinh: hen.append((t + 0.065, "dinh_no", i))
            elif len(bong) < 9: hen.append((t + 0.085, "bong", i, False))
        if v.bm.gia: dk.ms += [O_DO.index(z) + 1 for z in v.bm.gia]; v.bm.gia.clear()
        for o in dk.ms:
            mon = O_DO[o - 1]
            if tui.get(mon, 0) <= 0: continue
            tui[mon] -= mon != "radar"; dem["bam_" + mon] += 1
            if mon == "remote": hen.append((t + 0.08, "bong", i, True))
            elif mon == "pin": hen.append((t + 0.08, "dinh", i))
            elif mon in ("shield", "shieldplus"): hen.append((t + 0.08, "khien"))
            elif mon == "tshield": hen.append((t + 0.08, "khien5"))
            elif mon == "radar": radar = t + 30
            elif mon == "spring" and h is not None: bay_den = (t + 0.06, t + 0.39, x, y, h)
            elif mon == "dart" and h is not None:
                a, b_ = o_(i); d = 0; trung = None
                while 0 <= a + VEC[h][0] < COT and 0 <= b_ + VEC[h][1] < HANG and luoi[cs((a + VEC[h][0], b_ + VEC[h][1]))] == "0":
                    a += VEC[h][0]; b_ += VEC[h][1]; d += 1; trung = next((b["id"] for b in bong if b["o"] == cs((a, b_))), None)
                    if trung: break
                bay.append((*map(float, o_(i)), float(a), float(b_), int(1000 * d / toc_pt), t + 0.08 + d / toc_pt)); hen.append((t + 0.08 + d / toc_pt, "dart", trung)) if trung else None
    for _, ten, k in sk:
        if ten == "pro_don": dem["qua_" + k["kieu"]] += 1; dem["noi_theo_ke"] += bool(k.get("ke"))
        elif ten.startswith("pro_") or ten == "MINH_DINH": dem[ten + (":" + k["kieu"] if ten == "pro_mon" else ":" + k["vi"] if "vi" in k else "")] += ten != "MINH_DINH"
    if ke: [print(*z) for z in sk if z[1] not in ("dat", "qd") and not (z[1] == "pro_don" and z[2]["kieu"] in ("mua", "farm"))]
    ds = sorted(v.tinh); wn.sort(); wc.sort(); dem["w_tv"] = round(wn[len(wn) // 2], 2) if wn else 0; dem["w_cuoi"] = round(wc[len(wc) // 2], 2) if wc else 0; dem["cuoi_duoi_35_pt"] = 100 * sum(x <= 0.35 for x in wc) // max(len(wc), 1); dem["p99_ms"] = round(ds[int(len(ds) * .99)] * 1e3, 1); return dem


def luoi_that(file, gio):
    """lưới của 1 trận đã ghi lúc `gio` giây (thùng đứng yên)"""
    import gzip, json
    l = None; g = 0.0
    with gzip.open(file, "rt") as f:
        for d in f:
            d = json.loads(d); g = d.get("gio", g); l = d.get("luoi") or l
            if g >= gio and l: return l


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--giay", type=float, default=60); ap.add_argument("--hat", type=int, default=1); ap.add_argument("--in", dest="ke", action="store_true"); ap.add_argument("--luoi", nargs=2, metavar=("FILE", "GIO")); a = ap.parse_args(); print(dict(sorted(chay(a.giay, a.hat, a.ke, luoi_that(a.luoi[0], float(a.luoi[1])) if a.luoi else None).items())))
