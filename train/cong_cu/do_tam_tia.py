"""do_tam_tia.py (17/12/2026): ĐO TẦM TIA THẬT của bóng máy so với tầm não dùng (Ban.tam). Phát lại vòng hở NaoNe trên ảnh ghi
(không bấm), mỗi bóng rời đồng hồ (Ban.thay) mà thấy nước ở ô bóng: tia thật = 4 nhánh nước thẳng liền từ ô bóng (lớn nhất trong 0,7 s sau
lúc thấy nước), so với tầm não lúc đó. Bỏ bóng mình và bóng nổ cùng lúc (±0,35 s) cùng hàng / cột (dây chuyền làm nhánh dài giả).

    ~/SacNuocAutoClick/.venv/bin/python train/cong_cu/do_tam_tia.py <thư mục trận> [...]   # in bảng theo khoảng 15 s + danh sách lần tia > tầm não
Chạy với env như não (vd TIA_MAY_HET=0 để đo bản cũ). ~1 phút / trận. GHI_CHU mục "Tầm tia bóng máy (17/12)"."""
import os, sys, glob
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # gốc train/
import cv2
from chung.hang_so import HUONG, COT, HANG
from nao.nao import NaoNe


def phat(thu):
    """khung: (t, bóng ô->t0, tầm riêng, tầm não, hộp, nước thấy) ; tường chặn"""
    nao = NaoNe(os.path.basename(thu.rstrip("/")), False); ban = nao.ban
    cn = ban.cap_nhat; fr = []
    def boc(bong, t, nuoc=(), nuoc_tho=()):
        r = cn(bong, t, nuoc, nuoc_tho)
        fr.append({"t": t, "thay": dict(ban.thay), "tr": dict(ban.tam_rieng), "tam": ban.tam, "hop": set(ban.hop), "tho": set(nuoc_tho)})
        return r
    ban.cap_nhat = boc
    anh = sorted(glob.glob(os.path.join(thu, "*.jpg")) + glob.glob(os.path.join(thu, "*.png")), key=lambda x: os.path.basename(x)[:-4])
    for p in anh:
        try: now = float(os.path.basename(p)[:-4])
        except ValueError: continue
        a = cv2.imread(p)
        if a is None: continue
        n0 = len(fr); nao.buoc(a, now)
        ctx = getattr(nao, "_goc_ctx", None) or {}
        if len(fr) > n0: fr[-1]["nuoc"] = set(ctx.get("nuoc_nay", ())) | fr[-1]["tho"]
    return [f for f in fr if "nuoc" in f], set(ban.tuong_chan)


def lan_no(fr, tc):
    ev, last = [], {}
    for i, j in enumerate(fr):
        for b, t0 in j["thay"].items():
            if b in last and abs(last[b][0] - t0) > 1.0: ev.append((b, last[b]))
            last[b] = (t0, i)
        for b in [b for b in last if b not in j["thay"]]: ev.append((b, last.pop(b)))
    out = []
    for b, (t0, i) in ev:
        j = fr[i]
        ki = next((k for k in range(i, min(len(fr), i + 12)) if fr[k]["t"] <= t0 + 4.0 and b in fr[k]["nuoc"]), None)
        if ki is None: continue
        T = fr[ki]["t"]; mx = 0
        for dc, dr in HUONG:
            for k in range(ki, len(fr)):
                if fr[k]["t"] > T + 0.7: break
                n = 0
                while (b[0] + dc * (n + 1), b[1] + dr * (n + 1)) in fr[k]["nuoc"]: n += 1
                mx = max(mx, n)
        out.append({"b": b, "T": T, "tam": j["tr"].get(b, j["tam"]), "minh": b in j["tr"], "tia": mx})
    return out


if __name__ == "__main__":
    if len(sys.argv) < 2: print(__doc__); sys.exit(2)
    bang, vuot = {}, []
    for thu in sys.argv[1:]:
        fr, tc = phat(thu); ev = lan_no(fr, tc)
        for e in ev:
            if e["minh"] or any(x is not e and abs(x["T"] - e["T"]) <= 0.35 and (x["b"][0] == e["b"][0] or x["b"][1] == e["b"][1]) for x in ev): continue
            s = bang.setdefault(min(int(e["T"] // 15) * 15, 90), [0, 0, []])
            s[0] += 1; s[1] += e["tia"] > e["tam"]; s[2].append(e["tia"])
            if e["tia"] > e["tam"]: vuot.append((os.path.basename(thu.rstrip("/"))[:22], round(e["T"], 1), e["b"], e["tam"], e["tia"]))
    for k in sorted(bang):
        n, v, xs = bang[k]; xs.sort()
        print(f"{k:3d}-{k + 15:3d}s: nổ máy {n:4d}, tia thật > tầm não {v:3d} ({100 * v / max(n, 1):.1f}%), tia >= 6 {sum(x >= 6 for x in xs):3d}, trung vị {xs[len(xs) // 2]}, p90 {xs[int(.9 * len(xs))]}")
    print(f"{len(vuot)} lần tia > tầm não (trận, giây, ô bóng, tầm não, tia thật):")
    for x in vuot: print("  ", x)
