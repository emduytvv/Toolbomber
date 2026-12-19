"""THỬ KHÉP KÍN như thu_nhat.py, thêm LUẬT RƯƠNG HERO: 3 túi đỏ lúc gục có 2 Rương, mỗi nick ăn được 1 (túi nào là Rương: chọn theo hạt). Bản cũ ra 47 / 63 Rương, khớp trận thật (~75 %).
    NAO_BOSS=<não> HAT=1 python thu_tui.py 20261219_183027 ... 2>&1 | grep Rương      (in ra stderr, ~13 s mỗi trận, chạy qua do_dac/nang.sh); VE=1: thêm bản đồ"""
import copy, math, os, queue, random, sys
D = os.path.dirname(os.path.abspath(__file__)); G = sys.argv[1:]; sys.argv = sys.argv[:1]; sys.path[:0] = [os.path.join(D, "..", x) for x in ("nao", "do_dac")]
from doc import NguonPhatLai
import nick as N
N.gui = lambda **d: None
VEC = ((1, 0), (-1, 0), (0, 1), (0, -1)); HUONG = ("Right", "Left", "Down", "Up"); VANG = set(range(30, 36))


class GG:
    s = None; doc_o = ["radar", "glue", "pin", "needle", "ginseng", "remote", "tshield", "shield"]; kieu_bong = {}
    def su_kien(self, *a, **k): pass


NICK = [x.split(":")[0] for x in os.environ.get("NICK", "MxD,xyztt").split(",")]; KHONG_HUT = {x.split(":")[0] for x in os.environ.get("NICK", "").split(",") if x.endswith(":cham")}; N.DONG_DOI = tuple(NICK)      # NICK=MxD,xyztt,xHyo:cham = thêm nick giả xHyo không có pet hút
KQ = {}; N.Nick.vang = None if os.environ.get("VANG") is None else [x for x in os.environ["VANG"].split(",") if x]; TUI = int(os.environ.get("TUI", 3))                        # số túi đỏ lúc gục; số Rương = số nick (nhiều nhất = số túi)


def nick(ten):
    n = N.Nick.__new__(N.Nick); n.ten = ten; n.g = GG(); n.dk = N.DieuKhien(); n.q = queue.Queue(); n.ng = type("Ng", (), {"phong": {"players": [{"name": t, "deco": ["PET:Pet051@3" if t in KHONG_HUT else "PET:Pet054@3"]} for t in NICK]}, "vung": None})(); return n


def di(luoi, bong, x, y, h, q):
    """1 bước q px theo hướng h: vật cản thì dừng ở tâm ô"""
    vx, vy = VEC[h]; c, r = int(x // 40), int(y // 40); a, b = c + vx, r + vy; chan = not (0 <= a < 15 and 0 <= b < 13) or luoi[b * 15 + a] != "0" or (a, b) in bong; x1, y1 = x + vx * q, y + vy * q
    if vx: ey = r * 40 + 20 - y; y1 = y + math.copysign(min(abs(ey), q), ey) if abs(ey) > 0.5 and not chan and any(luoi[(r + s) * 15 + a] != "0" for s in (1, -1) if 0 <= r + s < 13) else y
    if vy: ex = c * 40 + 20 - x; x1 = x + math.copysign(min(abs(ex), q), ex) if abs(ex) > 0.5 and not chan and any(luoi[b * 15 + c + s] != "0" for s in (1, -1) if 0 <= c + s < 15) else x
    if chan: cx, cy = c * 40 + 20, r * 40 + 20; x1 = min(x1, max(x, cx)) if vx > 0 else max(x1, min(x, cx)) if vx < 0 else x1; y1 = min(y1, max(y, cy)) if vy > 0 else max(y1, min(y, cy)) if vy < 0 else y1
    return x1, y1


def tran(g, hat=0, dai=4.95):
    rd = random.Random(hat); ds = {t: nick(t) for t in NICK}; gia = None; v = {t: n._vong() for t, n in ds.items()}; ng = NguonPhatLai(os.path.join(D, "ban_ghi", f"{g}_MxD.jsonl.gz"), 0); s = None; cu = None; tc = None; cu35 = set()
    def them(s):                                         # nick giả: đứng yên ở góc trống tới lúc boss gục
        nonlocal gia
        if len(NICK) == 2 or not s["nguoi"]: return s
        co_ = {n["ten"] for n in s["nguoi"]}
        if all(t in co_ for t in NICK): return s              # bản ghi có đủ 3 nick thật
        x = next(n for n in s["nguoi"] if n["ten"] == "xyztt")
        if gia is None and s["luoi"]: tr = [i for i in range(195) if s["luoi"][i] == "0"]; gia = [(t, rd.choice(tr)) for t in NICK[2:]]
        return {**s, "nguoi": s["nguoi"] + [{**x, "ten": t, "id": "gia" + t, "minh": False, "guc": 0, "nhot": 0, **{k: i % 15 * 40 + 20.0 for k in ("x", "x2")}, **{k: i // 15 * 40 + 20.0 for k in ("y", "y2")}} for t, i in gia or ()]}
    def cho_1(t, s):                                     # nhìn từ phía nick t
        z = {**s, "nguoi": [{**n, "minh": n["ten"] == t} for n in s["nguoi"]], "tui": s.get("tui") or {}}; v[t].xu_ly(z, ng.kieu_bong, GG.doc_o); return v[t].q
    while True:                                          # chạy não qua 4 s cuối thật để nó có trí nhớ
        m = ng.lay()
        if m is None:
            if ng.het: return None
            continue
        if ng.s["man"] != 4 or not ng.s["nguoi"]: continue
        s = them(ng.s); b = next((n for n in s["nguoi"] if n["ma"] in ("N18", "N07")), None)
        if b and b["guc"]:
            tc = tc or s["gio"]
            if s["gio"] > tc + 0.15: break
        else: cu35 = {(d[0], d[1]) for d in s["do"] if d[2] == 35}
        for t in ds: cho_1(t, s)
    that = []; s0 = s                                         # bom + tia THẬT sau lúc gục (không phụ thuộc mình đi đâu)
    while True:
        m = ng.lay()
        if m is None:
            if ng.het: break
            continue
        if ng.s["man"] != 4 or ng.s["xong"] or ng.s["gio"] < s0["gio"]: break
        that.append((ng.s["gio"], ng.s["bong"], ng.s["tia"]))
    s = copy.deepcopy(s0); kt = 0; s["do"] = [tuple(d) for d in s["do"]]; p = {n["ten"]: [n["x"], n["y"], n["toc"] * 33.3] for n in s["nguoi"] if n["ten"] in ds}; vao = {}; vet = {t: [] for t in ds}; dao = 0; luc = {t: {} for t in ds}; im = {t: 0.0 for t in ds}; tia_o = set(); viec = {t: {} for t in ds}; khoa = None if any(d[2] == 99 for d in s["do"]) else "-"; t0 = s["gio"]; luoi = s["luoi"] or ng.s["luoi"]; n0 = sum(d[2] in VANG for d in s["do"])
    KQ["v"] = {t: 0 for t in ds}; cu_vt = {}; moi35 = sorted({d[:2] for d in s["do"] if d[2] == 35} - cu35); co = {}; vao_r = {}
    if TUI > 3: moi35 += rd.sample([(i % 15, i // 15) for i in range(195) if luoi[i] == "0" and not any((i % 15, i // 15) == d[:2] for d in s["do"])], TUI - 3); s["do"] += [(*m, 35, -1) for m in moi35[3:]]
    ruong = [m for k, m in enumerate(moi35) if k != hat % 3] if len(NICK) == 2 else [m for k, m in enumerate(moi35) if len(moi35) <= len(NICK) or k != hat % len(moi35)]; tam = {t: 16 if t in KHONG_HUT else 112 for t in ds}
    while s["gio"] < tc + dai:
        dt = 1 / 60; s["t"] += dt; s["gio"] += dt; 
        while kt + 1 < len(that) and that[kt + 1][0] <= s["gio"]: kt += 1
        if that: s["bong"], s["tia"] = that[kt][1:]
        bong = {(z[1], z[2]) for z in s["bong"]}
        q = {t: cho_1(t, s) for t in ds}
        for t in ds:
            n = next(n for n in s["nguoi"] if n["ten"] == t); h = q[t].huong
            if h is not None and not n["nhot"]: p[t][0], p[t][1] = di(luoi, bong, p[t][0], p[t][1], h, p[t][2] * dt); n["huong"] = HUONG[h]; n["di"] = 1
            n["x"] = n["x2"] = p[t][0]; n["y"] = n["y2"] = p[t][1]; o = (int(p[t][0] // 40), int(p[t][1] // 40)); w = vet[t]
            if not w or w[-1] != o: dao += len(w) > 1 and w[-2] == o; w.append(o)
            luc[t].setdefault(o, s["gio"] - tc); im[t] += dt * (h is None or (p[t][0], p[t][1]) == cu_vt.get(t)); cu_vt[t] = (p[t][0], p[t][1]); k = q[t].ly_do if q[t].viec == "vang" else q[t].viec; viec[t][k] = viec[t].get(k, 0) + dt
        tia_o |= {(z[0], z[1]) for z in s["tia"]}
        con = []
        for d in s["do"]:
            if d[:2] in ruong:                                   # Rương Hero: mỗi nick 1 cái, nick có rồi thì không ăn
                an = None
                for t in ds:
                    if t in co.values() or math.hypot(d[0] * 40 + 20 - p[t][0], d[1] * 40 + 20 - p[t][1]) > tam[t]: vao_r.pop((d[:2], t), None); continue
                    if s["t"] - vao_r.setdefault((d[:2], t), (s["t"], 0.05 + rd.random() * 0.3))[0] >= vao_r[d[:2], t][1]: an = t
                if an: co[d[:2]] = an; continue
                con.append(d); continue
            if d[2] in VANG and min(math.hypot(d[0] * 40 + 20 - a, d[1] * 40 + 20 - b) + (104 if t in KHONG_HUT else 0) for t, (a, b, _) in p.items()) <= 120:
                if s["t"] - vao.setdefault(d[:2], (s["t"], 0.05 + rd.random() * 0.3))[0] >= vao[d[:2]][1]:
                    t = min(p, key=lambda t: math.hypot(d[0] * 40 + 20 - p[t][0], d[1] * 40 + 20 - p[t][1])); KQ["v"][t] += N.GIA.get(d[2], 0); continue
            else: vao.pop(d[:2], None)
            if d[2] == 99 and min(math.hypot(d[0] * 40 + 20 - a, d[1] * 40 + 20 - b) for a, b, _ in p.values()) < 40: khoa = round(s["gio"] - tc, 1); continue      # chìa khoá: chưa biết pet có hút không, coi như phải chạm
            con.append(d)
        s["do"] = con
    if os.environ.get("VE"):
        sot = {d[:2] for d in s["do"] if d[2] in VANG}
        for r in range(13):
            print("   " + "".join("*" if (c, r) in sot else "#" if luoi[r * 15 + c] != "0" else next((chr((97 if t == "MxD" else 65) + min(25, int(luc[t][(c, r)] * 2))) for t in ds if (c, r) in luc[t]), "!" if (c, r) in tia_o else ".") for c in range(15)))
        print("   đứng im (s):", {t: round(x, 2) for t, x in im.items()}, "| việc (s):", {t: {k: round(x, 1) for k, x in sorted(z.items(), key=lambda y: -y[1])[:4]} for t, z in viec.items()}, "| sót:", sorted(sot))
    KQ["ai"] = dict(co)
    return n0, sum(d[2] in VANG for d in s["do"] if d[:2] not in ruong), dao, khoa, len(co), len(ruong), sum(d[2] == 35 and d[:2] in moi35 and d[:2] not in ruong for d in s["do"])


if __name__ == "__main__":
    T = []
    for g in G:
        for h in range(int(os.environ.get("HAT", 3))):
            r = tran(g, h + int(g[-2:]))
            if r: print(g[9:], h, f"rơi {r[0]}, sót lẻ {r[1]}, đảo {r[2]}, chìa {r[3]}, Rương {r[4]} / {r[5]} |", *[f"{t}:{sum(x == t for x in KQ['ai'].values())}" for t in NICK], "| vàng lẻ", *[f"{t}:{KQ['v'][t]:.0f}" for t in NICK], flush=True); T.append(r)
    if T: n = len(T); print(f"TB {n} lượt: sót lẻ {sum(r[1] for r in T) / n:.2f}, đảo {sum(r[2] for r in T) / n:.1f}, Rương {sum(r[4] for r in T)} / {sum(r[5] for r in T)}")
