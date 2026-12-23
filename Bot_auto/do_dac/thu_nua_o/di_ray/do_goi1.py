"""BUOC 4 cua goi 1: do vet BOT RAY (mo_phong.py) canh vet THAT cua bot lo 27, cung khoang gio, cung mot thuoc = do_ray_nhap.py (goi 0, cay chinh).
    PY -I do_goi1.py THU_MUC_PKL HAT[,HAT..] [duoi, vd _biet | _ngay]        doc san_TRAN.pkl + r_TRAN_hHAT<duoi>.pkl"""
import sys, os, pickle, statistics as tk
sys.dont_write_bytecode = True; R = "/Users/duy/Toolbomber/Bot_auto"; D = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [R + "/do_dac/thu_nua_o/di_ray", os.path.abspath(os.path.join(D, "../../../nao_pro"))]
import do_ray_nhap as th
from ray import chong, o_than, VEC
TRAN = ("095952", "100307", "100621")


def mang(N, diem):
    """diem = [(i, x, y)] -> cac mang mau cho thuoc; chi luc bot THAT con song, khong nhot (hai ben cung khoang gio)"""
    ra = []; cu = []; mien = set(); bc = None
    for i, x, y in diem:
        n = N[i]; bom = {b[1] for b in n["bom"]}; de = set(o_than(x, y)); mien = (mien & bom & de) | (set() if bc is None else (bom - bc) & de); bc = bom
        if not n["song"] or cu and n["t"] - cu[-1].t > th.HO:
            if len(cu) > 1: ra.append(cu)
            cu = []
        if n["song"] and not (cu and n["t"] <= cu[-1].t): cu.append(th.Mau(n["t"], n["gio"], x, y, n["luoi"].count("2"), n["luoi"], frozenset(bom - mien), frozenset(n["tia"]), frozenset(mien)))
    if len(cu) > 1: ra.append(cu)
    return ra


def ly_ray(R):
    """nhan tung nhip cua bot ray theo TUYEN no dang chay: "cat" = cat mot o o giao diem thieu o; "thang" = di thang qua giua o vi hai ben deu dut duong; "len" = dang len duong tu cho dang dung (dau doan, vua bi keo / troi lo ra); "" = tren duong"""
    ra = []
    for tu, k in R["tuyen"]:
        a = tu[k] if k < len(tu) else None; b = tu[k - 1] if 0 < k <= len(tu) else None; co = any(n >= 0 for n in tu[:k])
        ra.append("thang" if a is not None and 0 <= a < 195 or b is not None and 0 <= b < 195 else ("cat" if co and (a == -1 or any(n >= 0 for n in tu[:k - 1])) else "len") if a == -1 or b == -1 else "")
    return ra


def dem_ly(R):
    """so LAN va px cua tung ly do roi duong cua bot ray"""
    L = ly_ray(R); V = R["V"]; D_ = {}; cu = ""
    for i in range(1, len(V)):
        l = L[i]; d = abs(V[i][2] - V[i - 1][2]) + abs(V[i][3] - V[i - 1][3]); z = D_.setdefault(l, [0, 0.0]); z[0] += l != cu; z[1] += d; cu = l
    return {k or "tren duong": (v[0], round(v[1])) for k, v in D_.items()}


def quay_lai(ms):
    """dem QUAY DAU, va cap quay dau lien nhau (dao A -> B -> A: hai lan quay dau cach nhau < 100 px va < 0,5 s)"""
    q = cap = 0
    for m in ms:
        cu = None; ts = []; px = 0.
        for b in th.buoc(m):
            h = (b.truc, b.dau)
            if cu and h[0] == cu[0] and h[1] == -cu[1]: q += 1; cap += bool(ts and b.a.t - ts[-1][0] < .5 and px - ts[-1][1] < 100); ts.append((b.a.t, px))
            px += b.px; cu = h
    return q, cap


def main():
    S, hat = sys.argv[1], sys.argv[2].split(","); duoi = sys.argv[3] if len(sys.argv) > 3 else ""; Z = {"that": [], "ray": []}; COT = []
    for t in TRAN:
        N = pickle.load(open("%s/san_%s.pkl" % (S, t), "rb"))["N"]
        for h in hat:
            r = pickle.load(open("%s/r_%s_h%s%s.pkl" % (S, t, h, duoi), "rb")); I = [v[4] for v in r["V"]]; mr = mang(N, [(v[4], v[2], v[3]) for v in r["V"]]); zr = th.tinh(mr, [], []); Z["ray"].append(zr); T = sorted(r["TG"]); q = lambda p: 1000 * T[min(int(p * len(T)), len(T) - 1)]
            if h == hat[0]:
                f = th.bd.file_(t); _, sk, nhat = th.doc(f); mt = mang(N, [(i, N[i]["x"], N[i]["y"]) for i in I]); zt = th.tinh(mt, sk, nhat); Z["that"].append(zt)
                ST = max(chong(N[i]["x"], N[i]["y"], set(N[i]["tia"])) for i in I if not N[i]["khien"] and N[i]["song"]); COT.append((t + " that", th.gop([zt]), "chong lon nhat (khong khien) %.0f | quay dau, cap A-B-A: %s" % (ST, quay_lai(mt))))
            gd = zr["doi"]; COT.append((t + " ray h" + h, th.gop([zr]), "roi duong theo tuyen (lan, px): %s | chong %.0f | ca >= 316: %d | khong co tuyen toi dich %s nhip, bi %d | ms p50 %.2f p99 %.1f | bo viec %s | quay dau, cap A-B-A: %s | game keo %.0f px | doi tia %.1f s" % (dem_ly(r), r["lon"], len(r["ca"]), r["hut"].get("khong_toi_dich", 0), r["dem"].get("bi", 0), q(.5), q(.99), {k: round(v, 1) for k, v in r["bo"].items()}, quay_lai(mr), r["keo"], r["doi"])))
    COT += [("GOP that", th.gop(Z["that"]), ""), ("GOP ray", th.gop(Z["ray"]), "")]
    ten = [x[0] for x in COT[0][1]]; print(" " * 62 + "".join("%16s" % c[0] for c in COT))
    for i, t in enumerate(ten): print("%-62s" % t[:62] + "".join("%16s" % c[1][i][1][:15] for c in COT))
    for c in COT:
        if c[2]: print(c[0], "|", c[2])


if __name__ == "__main__": main()
