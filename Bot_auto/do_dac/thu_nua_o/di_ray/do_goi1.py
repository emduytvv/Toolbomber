"""BUOC 4 cua goi 1: do vet BOT RAY (mo_phong.py) canh vet THAT cua bot lo 27, cung khoang gio, cung mot thuoc = do_ray_nhap.py (goi 0, cay chinh).
    PY -I do_goi1.py THU_MUC_PKL HAT[,HAT..] [duoi, vd _biet | _ngay]        doc san_TRAN.pkl + r_TRAN_hHAT<duoi>.pkl
    PY -I do_goi1.py THU_MUC_PKL HAT,HAT.. _biet|- gon        bang gon goi 1b (gop moi hat), them phan loai doi, cat / di thang"""
import sys, os, pickle, bisect, collections
sys.dont_write_bytecode = True; R = "/Users/duy/Toolbomber/Bot_auto"; D = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.environ.get("THUOC", R + "/do_dac/thu_nua_o/di_ray"), os.path.abspath(os.path.join(D, "../../../nao_pro"))]      # THUOC = thu muc chua do_ray_nhap.py ban CO DINH (goi 1b: 46abea9), vi ban o cay chinh dang duoc sua
import do_ray_nhap as th
import ray
from ray import chong, o_than, VEC
TRAN = ("095952", "100307", "100621")


def mang(N, diem):
    """diem = [(i, x, y)] -> cac mang mau cho thuoc; chi luc bot THAT con song, khong nhot (hai ben cung khoang gio)"""
    ra = []; cu = []; mien = set(); bc = None
    for i, x, y in diem:
        n = N[i]; bom = {b[1] for b in n["bom"]}; de = set(ray.o_khung(x, y)); mien =(mien & bom & de) | (set() if bc is None else (bom - bc) & de); bc = bom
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


def chi_tiet(R, N):
    """dem rieng DI THANG giua o (kep ca hai ben / duong cut) va CAT MOT O (ca 1-4: px that su o ngoai moi duong, px2 than de len o chan, ms game keo)"""
    L = ly_ray(R); V = R["V"]; C = collections.Counter(); ct = []; i = 0; ca_cat = {(n, z[0]): (1 + 2 * z[3][3] if z[3][2] else 2 + 2 * z[3][3]) for n in range(ray.TONG) for z in ray.CAT[n]}      # 1: xuong -> ngang, 3: ngang -> doc (o cheo duoi); 2, 4: o cheo tren
    ngoai = lambda x, y: min(abs(x % 40 - 37), abs(x % 40 - 3)) > 3.5 and abs((y - 28.5 + 20) % 40 - 20) > 3.5
    while i < len(V):
        if L[i] not in ("cat", "thang"): i += 1; continue
        j = i
        while j + 1 < len(V) and L[j + 1] == L[i]: j += 1
        W = V[max(i - 3, 0):j + 4]; n = N[V[(i + j) // 2][4]]
        if L[i] == "thang":
            v = V[(i + j) // 2]; c, r = int(v[2] // 40), int((v[3] + 4) // 40); bom = set(n["bong"]) | set(n["cho"]); mo = lambda a, b: 0 <= a < 15 and 0 <= b < 13 and n["luoi"][b * 15 + a] == "0" and b * 15 + a not in bom
            hb = (mo(c - 1, r), mo(c + 1, r)) if abs(V[j][3] - V[i][3]) > abs(V[j][2] - V[i][2]) else (mo(c, r - 1), mo(c, r + 1)); C["thang_kep" if not any(hb) else "thang_cut"] += 1
        else:
            tu, k = R["tuyen"][i]; so = 0
            for a in range(max(k - 3, 0), min(k + 3, len(tu))):
                for b in range(a + 1, min(a + 4, len(tu))):
                    if tu[a] >= 0 and tu[b] >= 0 and all(z == -1 for z in tu[a + 1:b]) and b > a + 1 and (tu[a], tu[b]) in ca_cat: so = ca_cat[tu[a], tu[b]]
            px = sum(abs(b[2] - a[2]) + abs(b[3] - a[3]) for a, b in zip(W, W[1:]) if ngoai(b[2], b[3])); cham = 0.0
            for v in W:
                m = N[v[4]]; bom = {z[1] for z in m["bom"]} - set(ray.o_khung(v[2], v[3])); cham = max(cham, chong(v[2], v[3], [o for o in o_than(v[2], v[3]) if m["luoi"][o] != "0" or o in bom]))
            C["cat"] += 1; C["cat_cham"] += cham > 0; ct.append((so, px, cham, 1000 / 120 * sum(V[i][0] - .02 <= z[0] <= V[j][0] + .04 for z in R["keo_l"])))
        i = j + 1
    return C, ct


def quay_lai(ms, LO=None):
    """dem QUAY DAU, va cap quay dau lien nhau (dao A -> B -> A: hai lan quay dau cach nhau < 100 px va < 0,5 s). Co LO (nhan doi tung nhip cua mo_phong) thi tra them so cap LUC DANG DOI / quanh dich"""
    doi = [z[0] for z in LO if z[1]] if LO else []; dang = lambda t: bool(doi) and (k := bisect.bisect_left(doi, t - .03)) < len(doi) and doi[k] <= t + .03
    if LO: return (*quay_lai(ms), sum(quay_cap(ms, dang)))
    q = cap = 0
    for m in ms:
        cu = None; ts = []; px = 0.
        for b in th.buoc(m):
            h = (b.truc, b.dau)
            if cu and h[0] == cu[0] and h[1] == -cu[1]: q += 1; cap += bool(ts and b.a.t - ts[-1][0] < .5 and px - ts[-1][1] < 100); ts.append((b.a.t, px))
            px += b.px; cu = h
    return q, cap


def quay_cap(ms, dang):
    """moi cap A -> B -> A: 1 neu lan quay thu hai xay ra luc dang doi"""
    for m in ms:
        cu = None; ts = []; px = 0.
        for b in th.buoc(m):
            h = (b.truc, b.dau)
            if cu and h[0] == cu[0] and h[1] == -cu[1]:
                if ts and b.a.t - ts[-1][0] < .5 and px - ts[-1][1] < 100: yield int(dang(b.a.t))
                ts.append((b.a.t, px))
            px += b.px; cu = h


def gon(S, hats, duoi):
    """BANG GON goi 1b: gop moi hat x 3 tran thanh mot cot; so dem chia deu cho so hat"""
    Z = []; RE = []; DUNG = []; C = collections.Counter(); ct = []; ms_ = []; K = collections.Counter(); ca = []
    for t in TRAN:
        N = pickle.load(open("%s/san_%s.pkl" % (S, t), "rb"))["N"]
        for h in hats:
            r = pickle.load(open("%s/r_%s_h%s%s.pkl" % (S, t, h, duoi), "rb")); m = mang(N, [(v[4], v[2], v[3]) for v in r["V"]]); Z.append(th.tinh(m, [], [])); a, b = chi_tiet(r, N); C += a; ct += b; ms_ += r["TG"]; q = quay_lai(m, r["LO"]); K["quay"] += q[0]; K["cap"] += q[1]; K["cap_doi"] += q[2]
            for k in ("nhich", "song"): K[k] += r[k]
            for k, v in r["phan"].items(): K[k] += v
            for k, v in r["DOI"].items(): K["doi_" + k] += v
            K["o_lau"] += r["o_lau"][0]; K["o_lau_luot"] += r["o_lau"][1]; K["o_lau_that"] += r["o_lau_that"][0]; K["khong_toi"] += r["hut"].get("khong_toi_dich", 0); K["bi"] += r["dem"].get("bi", 0); K["nhip"] += len(r["TG"]); K["giay"] += sum(min(q[0] - p[0], .1) for p, q in zip(r["V"], r["V"][1:]) if N[p[4]]["song"])
            for l, (so, px) in dem_ly(r).items(): K["lan_" + l] += so; K["px_" + l] += px
            ca += [(t, h, c["gio"], round(c["px2"]), c["khung"]) for c in r["ca"]]; RE += r["RE"]; DUNG += r["DUNG"]
    n = len(hats); ms_.sort(); q = lambda p: 1000 * ms_[min(int(p * len(ms_)), len(ms_) - 1)]; G = th.gop(Z); b = next(i for i, x in enumerate(G) if x[0].startswith("3b")); cuoi = next(i for i, x in enumerate(G) if x[0].startswith("4a"))
    # SO CHINH (nguoi dung 23/12 ~16:00): % tren duong. Doi huong, doan thang de cuoi, chi tham khao
    for x in G[b:cuoi]:
        if x[0].startswith("3b") or "chạy dọc" in x[0] or "chạy ngang" in x[0] or "MỌI quãng" in x[0] or "Ngoài đường không lý do" in x[0] or "SỐ CHÍNH" in x[0] or "lần · /phút" in x[0] or "PHẦN" in x[0] or "TỔNG" in x[0] or "KHÔNG CÓ LÝ DO" in x[0] or "kéo dài" in x[0] or "v cắt" in x[0] or "iv cắt" in x[0]: print("%-66s %s" % (x[0][:66], x[1]))
    for ten, tr in (("ngang", 0), ("doc", 1)):
        L = [e for a, e in RE if a == tr]; A = sorted(abs(e) for e in L)
        if A: print("sai so sau re, vao duong %-5s: %d lan | |lech| giua %.1f p90 %.1f p95 %.1f px | trong dai thuoc (%.1f px) %.0f %% | hut / lo trung binh %.2f" % (ten, len(A), A[len(A) // 2], A[int(.9 * len(A))], A[int(.95 * len(A))], 2.5 if tr else 2.3, 100 * sum(e <= (2.5 if tr else 2.3) for e in A) / len(A), sum(L) / len(L)))
    print("dung yen (nha phim), moi hat: < 0,1 s: %.1f lan (%.1f s) | >= 0,1 s: %.1f lan (%.1f s), dai nhat %.2f" % tuple(z / m for z, m in ((sum(d < .1 for d in DUNG), n), (sum(d for d in DUNG if d < .1), n), (sum(d >= .1 for d in DUNG), n), (sum(d for d in DUNG if d >= .1), n), (max(DUNG or [0]), 1))))
    for x in G[:b]:
        if x[0].strip()[:2] in ("1.", "2."): print("(tham khao) %-54s %s" % (x[0][:54], x[1]))
    print("moi hat (3 tran):", {k: round(v / n, 1) for k, v in sorted(K.items())}); print("khuc:", {k: round(v / n, 1) for k, v in C.items()})
    for so in (1, 2, 3, 4, 0):
        L = sorted(z[1] for z in ct if z[0] == so)
        if L: print("  cat ca %d: %d lan | ngoai duong giua %.0f, p90 %.0f, dai nhat %.0f px | keo giua %.0f ms, dai nhat %.0f | than de o chan > 0 px2: %d lan, lon nhat %.0f" % (so, len(L), L[len(L) // 2], L[int(len(L) * .9)], L[-1], sorted(z[3] for z in ct if z[0] == so)[len(L) // 2], max(z[3] for z in ct if z[0] == so), sum(z[2] > 0 for z in ct if z[0] == so), max(z[2] for z in ct if z[0] == so)))
    print("ms p50 %.2f p90 %.2f p99 %.2f p99,9 %.2f lon nhat %.1f | > 2 ms %.2f %% | > 5 ms %d / %d nhip" % (q(.5), q(.9), q(.99), q(.999), q(1), 100 * sum(z > .002 for z in ms_) / len(ms_), sum(z > .005 for z in ms_), len(ms_))); print("ca >= 316:", len(ca), ca)


def main():
    if len(sys.argv) > 4 and sys.argv[4] == "gon": return gon(sys.argv[1], sys.argv[2].split(","), sys.argv[3].strip("-"))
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
