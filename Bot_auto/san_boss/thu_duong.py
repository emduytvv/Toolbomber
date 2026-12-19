"""THỬ NHANH ĐƯỜNG NHẶT VÀNG (nhat_hut.py) trên bàn THẬT lúc boss gục, KHÔNG chạy não: 2 nick đi đúng đường DiHut đưa ra, không có tia / bom nổ.
Nhanh gấp ~100 lần thu_nhat.py nên dùng để so tham số của đường đi; bản được chọn vẫn phải qua thu_nhat.py (có não, có tia thật) rồi trận thật.

    python thu_duong.py lay ban_ghi/*_MxD.jsonl.gz > du_lieu/ca_nhat.json      # rút bàn lúc boss gục (ô trống, món, chỗ 2 nick, tốc) + số món sót thật
    python thu_duong.py chay du_lieu/ca_nhat.json [rong=24 giam=0.985 giu=0.97 mep=0 ...]   # tham số ghi đè của nhat_hut; in sót trung bình, số trận sạch, giá trị sót
Hút trong mô phỏng: món cách tâm nick <= 108 px liên tục 0,03-0,30 s thì mất (đo 19/12, 5.496 lượt: gần nhất < 105 px mất 97 %, 105-115 px 64 %, 115-120 px 56 %; trễ trung vị 0,15 s, p90 0,27 s)."""
import json, math, os, random, sys
D = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [D] + [os.path.join(D, "..", x) for x in ("nao", "do_dac")]
VANG = set(range(30, 36)) | {96}; NICK = ("MxD", "xyztt"); GIAY = 4.95; R_HUT = 108.0


def lay(fs):
    from doc import NguonPhatLai
    ra = []
    for f in fs:
        ng = NguonPhatLai(f, 0); tc = None; ca = None; do = {}
        while True:
            m = ng.lay()
            if m is None:
                if ng.het: break
                continue
            s = ng.s
            if s["man"] != 4 or not s["nguoi"]: continue
            if tc is None:
                b = next((n for n in s["nguoi"] if n["ma"] in ("N18", "N07")), None)
                if b and b["guc"]: tc = s["gio"]
                continue
            if s["xong"] or s["gio"] < tc or (s["do"] and max(d[0] for d in s["do"]) > 14): break
            if ca is None and s["gio"] > tc + 0.15:
                ca = dict(tran=os.path.basename(f)[:15], luoi=s["luoi"] or ng.s["luoi"], do=[list(d[:3]) for d in s["do"] if d[2] in VANG or d[2] == 99], bong=[[z[1], z[2]] for z in s["bong"]],
                          nick={n["ten"]: [n["x"], n["y"], n["toc"]] for n in s["nguoi"] if n["ten"] in NICK and not n["guc"]})
            do = {(d[0], d[1]) for d in s["do"] if d[2] in VANG}
        if ca and ca["luoi"] and len(ca["nick"]) == 2 and len(ca["do"]) > 20: ca["sot_that"] = len(do); ra.append(ca)
    json.dump(ra, sys.stdout)


def tran(ca, hat=0, **ts):
    import nhat_hut as H
    from nhat_thuong import GIA
    rd = random.Random(hat); luoi = ca["luoi"]; bong = {tuple(b) for b in ca["bong"]}; do = {(d[0], d[1]): d[2] for d in ca["do"] if d[2] in VANG}; n0 = len(do)
    trong = {(i % 15, i // 15) for i in range(195) if luoi[i] == "0" and (i % 15, i // 15) not in bong}; p = {t: [x, y, toc * 33.3] for t, (x, y, toc) in ca["nick"].items()}
    for t in p: trong.add((int(p[t][0] // 40), int(p[t][1] // 40)))
    di = {(c, r): tuple(x for x in ((c + 1, r), (c - 1, r), (c, r + 1), (c, r - 1)) if x in trong) for c, r in trong}; hut = {t: H.DiHut(di, **({"rong": int(ts["rong"])} if "rong" in ts else {})) for t in p}; vao = {}; now = 0.0; dt = 1 / 60; dao = 0; vet = {t: [] for t in p}; luc = {t: {} for t in p}
    san_ = {}
    if ts.get("tinh"):                                       # trần trên: tính 1 lần lúc đầu, chùm rộng, không trừ dần, MxD trước rồi xyztt lấy phần còn lại
        mon = {m: GIA[k] + ts.get("cong", 0.0) for m, k in do.items()}; bo = frozenset()
        for t in ("MxD", "xyztt"):
            o0 = (int(p[t][0] // 40), int(p[t][1] // 40)); san_[t] = H.duong_hut(di, o0, mon, GIAY * p[t][2] / 40, int(ts["tinh"]), bo, 1.0); bo = bo | H.quet(san_[t])
    while now < GIAY:
        now += dt; o = {t: (int(p[t][0] // 40), int(p[t][1] // 40)) for t in p}; mon = {m: GIA[k] + ts.get("cong", 0.0) for m, k in do.items()}
        for t in p:
            if o[t] in san_.get(t, ()) and san_[t].index(o[t]) < len(san_[t]) - 1: d = san_[t]
            else: san_.pop(t, None); d = hut[t].cho(o[t], mon, max(1, (GIAY - now) * p[t][2] / 40), now, o["MxD"] if t != "MxD" else o.get("xyztt"), t == "MxD")
            i = d.index(o[t]) if o[t] in d else -1; dich = d[i + 1] if 0 <= i < len(d) - 1 else (d[0] if d and i < 0 else o[t])
            x, y, v = p[t]; q = v * dt; cx, cy = o[t][0] * 40 + 20, o[t][1] * 40 + 20; tx, ty = dich[0] * 40 + 20, dich[1] * 40 + 20
            if dich[0] != o[t][0] and abs(y - cy) > 0.5: y += math.copysign(min(q, abs(cy - y)), cy - y)                 # về giữa làn rồi mới rẽ
            elif dich[1] != o[t][1] and abs(x - cx) > 0.5: x += math.copysign(min(q, abs(cx - x)), cx - x)
            elif tx != x: x += math.copysign(min(q, abs(tx - x)), tx - x)
            elif ty != y: y += math.copysign(min(q, abs(ty - y)), ty - y)
            p[t][0], p[t][1] = x, y; w = vet[t]; n = (int(x // 40), int(y // 40))
            if not w or w[-1] != n: dao += len(w) > 1 and w[-2] == n; w.append(n); luc[t].setdefault(n, now)
        for m in list(do):
            if min(math.hypot(m[0] * 40 + 20 - a, m[1] * 40 + 20 - b) for a, b, _ in p.values()) <= R_HUT:
                if now - vao.setdefault(m, (now, 0.03 + rd.random() * 0.27))[0] >= vao[m][1]: del do[m]
            else: vao.pop(m, None)
    if os.environ.get("VE") and len(do) >= int(os.environ["VE"]):
        print(ca["tran"], f"hạt {hat}: sót {len(do)} / {n0}, tốc {[round(z[2]) for z in p.values()]} px/s, sót thật {ca['sot_that']}")
        for q in range(13): print("   " + "".join("*" if (c, q) in do else "#" if luoi[q * 15 + c] != "0" else "o" if (c, q) in bong else next((chr((97 if t == "MxD" else 65) + min(25, int(luc[t][(c, q)] * 2))) for t in p if (c, q) in luc[t]), ".") for c in range(15)) + "      " + "".join(str(min(9, int(GIA[k]))) if (k := {(d[0], d[1]): d[2] for d in ca["do"] if d[2] in VANG}.get((c, q))) else "#" if luoi[q * 15 + c] != "0" else "." for c in range(15)))
    return n0, len(do), sum(GIA[k] for k in do.values()), dao


if __name__ == "__main__":
    if sys.argv[1] == "lay": lay(sys.argv[2:]); sys.exit()
    cas = [c for c in json.load(open(sys.argv[2])) if c["tran"] >= os.environ.get("TU", "")]; ts = {a.split("=")[0]: float(a.split("=")[1]) for a in sys.argv[3:]}
    import nhat_hut as H
    from nhat_thuong import GIA as GIA_
    for k, v in ts.items():
        if k not in ("rong", "cong", "tu", "tinh"): setattr(H, k.upper(), v)
    H.dat_tam(ts.get("hut_chac"), ts.get("mep"))
    kq = [tran(ca, hat, **ts) for ca in cas for hat in (0, 1)]; n = len(kq); tong = sum(GIA_[d[2]] for c in cas for d in c["do"] if d[2] in VANG) / len(cas)
    print(f"{ts or 'mặc định'}: {len(cas)} bàn x 2 hạt | sót TB {sum(k[1] for k in kq) / n:.2f} / {sum(k[0] for k in kq) / n:.0f} món, sạch {sum(k[1] == 0 for k in kq)} / {n}, sót >= 5: {sum(k[1] >= 5 for k in kq)}, giá trị sót TB {sum(k[2] for k in kq) / n:.1f} / {tong:.0f}, đảo {sum(k[3] for k in kq) / n:.1f} | trận thật (đường cũ) sót TB {sum(c['sot_that'] for c in cas) / len(cas):.1f}")
