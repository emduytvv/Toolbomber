"""BAN THU NGAU NHIEN cua ray (theo fz2.py cua nguoi soi code vong 1, 23/12/2026): san co tuong / thung, bom hien dan (ngoi 2,975 s, no lay), dich doi lien tuc, khung doc + phim tre theo mo hinh do tu game that (mo_phong.Phim), than di bang mo_phong.Than (luat va vat 23/12). Khong dung game.
    PY -I thu_ngau_nhien.py DAU CUOI [bd=.116 kt=.03 kmax=3 toc=1.0] [--goc THU_MUC co nao_pro/ + do_dac/...] [--phan-loai]
CONG: "dinh luc ray bao SONG" phai = 0 o bd = .056 va .116, ca toc = .96 (toc nao < toc that) va kmax = 4.
--phan-loai: ca dinh luc ray da bao BI thi hoi: 0,6 s truoc luc dinh (va luc bat dau bi) con cach song nao khong (tim rong nhat, khong tran) -> "tranh duoc" / "khong tranh duoc"."""
import sys, os, random, collections
A = [a for a in sys.argv[1:] if not a.startswith("--")]; D = os.path.dirname(os.path.abspath(__file__)); G = sys.argv[sys.argv.index("--goc") + 1] if "--goc" in sys.argv else os.path.abspath(os.path.join(D, "../../..")); A = [a for a in A if a != G]
sys.path[:0] = [G + "/nao_pro", G + "/do_dac/thu_nua_o/di_ray"]; sys.dont_write_bytecode = True
import ray, lai_ray, mo_phong as mp
from ray import NO, COT, HANG, VEC, Mang, TheoRay, chong
V = 333.8; o_khung = ray.o_khung; THA = "--tha" in sys.argv      # --tha: bot tu tha bom o o dang dung khoang 1 giay mot qua, chi khi con loi du >= 0,1 s (de gap luat LOI 25 px quanh qua vua tha)
THUNG = "--thung" in sys.argv      # --thung: thung vo khi trung tia


def canh(seed):
    """-> luoi, o xuat phat, [(o bom, gio tha)], [(gio, dich)]"""
    rd = random.Random(seed); p = rd.choice((.05, .12, .2)); luoi = "".join(rd.choice("12") if rd.random() < p else "0" for _ in range(NO)); tr = [i for i in range(NO) if luoi[i] == "0"]
    s = rd.choice(tr); B = []; t = -2.6
    while t < 4.5: t += rd.expovariate(rd.choice((2.5, 4, 6))); B.append((rd.choice([i for i in tr if i != s or t > .5]), t))
    d = [(0, rd.choice(tr))]; t = 0
    while t < 5: t += rd.choice((.1, .3, .8, 1.5)); d.append((t, rd.choice(tr)))
    return luoi, s, B, d


def phu(luoi, o, tam=6):
    L = [(o, 0)]
    for dc, dr in VEC:
        for k in range(1, tam + 1):
            c, r = o % COT + dc * k, o // COT + dr * k
            if not (0 <= c < COT and 0 <= r < HANG) or luoi[r * COT + c] != "0": break
            L.append((r * COT + c, k))
    return L


def chay(seed, dai=5., kmax=3, bd=.116, kt=.03, toc=1.0, vet=False, moi_nhip=None):
    """mot canh -> (cac khung dinh, nhat ky tung nhip, vet neu can)"""
    chay.tha = .3; chay.ep = 0; chay.khung = 0
    luoi, s, BB, dich = canh(seed); rd = random.Random(seed + 7); B = mp.Than(s % COT * 40 + 20., s // COT * 40 + 20.); th = TheoRay(); la = lai_ray.LaiRay(True) if mp.HEN else lai_ray.LaiRay(); hl = giu = None; PH = mp.Phim(random.Random(seed + 77), co_hen=mp.HEN); t = tn = 0.; so = 0; hits = []; D_ = []; L = []; con = []; qi = 0; tia = []; P = {}; oan = chay.oan = []
    f = lambda o: P[o] if o in P else P.setdefault(o, phu(luoi, o)); vo = []                  # vo = [(gio, o thung)] thung bi tia cham, sap thanh o trong
    while t < dai:
        t += mp.KHUNG
        while qi < len(BB) and BB[qi][1] <= t:
            o, a = BB[qi]; qi += 1; c, r = o % COT * 40 + 20, o // COT * 40 + 20
            if any(z[0] == o for z in con) or abs(c - B.x) + abs(r - B.y) < 90: continue      # khong tha sat than (bay kin la chuyen khac)
            con.append([o, a + 2.975])
        no = {z[0]: z[1] for z in con}
        doi = True
        while doi:                                         # no lay BAC CAU toi het (truoc 24/12 chi quet mot luot theo gio goc: A lay B lay C ma C dung truoc B trong luot quet thi lich bao cho ray thieu C, C no "khong bao truoc": canh 380 --tha)
            doi = False
            for o in sorted(no, key=no.get):
                for q, _ in f(o):
                    if q in no and no[q] > no[o] + 1e-9: no[q] = no[o]; doi = True
        for z in list(con):
            if no[z[0]] <= t:
                con.remove(z)
                for q, k in f(z[0]): tia.append((q, no[z[0]] + .033 * max(k - 1, 0), no[z[0]] + .033 * max(k - 1, 0) + .55))
                if THUNG:
                    for dc, dr in VEC:                     # thung dau tien chan tia o moi huong: vo ~10 ms sau khi o ke chay (tran that 6-14 ms)
                        for k in range(1, 7):
                            u, w = z[0] % COT + dc * k, z[0] // COT + dr * k
                            if not (0 <= u < COT and 0 <= w < HANG): break
                            if luoi[w * COT + u] != "0": luoi[w * COT + u] == "2" and vo.append((no[z[0]] + .033 * max(k - 2, 0) + .010, w * COT + u)); break
        for z in [z for z in vo if z[0] <= t]: vo.remove(z); luoi = luoi[:z[1]] + "0" + luoi[z[1] + 1:]; P.clear()
        tia = [z for z in tia if z[2] > t]
        hl = PH.khung(t)
        bom = {z[0] for z in con}; B.bom(bom); x0, y0 = B.x, B.y; B.di(hl, V * mp.KHUNG, luoi, bom); chay.khung += 1; chay.ep += hl is not None and abs(B.x - x0) + abs(B.y - y0) < .01; chay.d25 = getattr(B, 'chan25', 0); S = chong(B.x, B.y, {o for o, a, b in tia if a <= t <= b})
        if S >= 316: hits.append((round(t, 3), round(B.x, 1), round(B.y, 1), round(S), th.ly))
        so -= 1
        if so > 0:
            if vet: L.append((round(t, 3), hl, round(B.x, 1), round(B.y, 1), round(S)))
            continue
        if mp.HEN: giu = PH.nhip(t, giu)
        u = rd.random(); so = 1 if u < .65 else 2 if u < .93 else 3; o = [d for a, d in dich if a <= t][-1]; kh = [[] for _ in range(NO)]
        for q, a, b in tia: kh[q].append((a - bd, b + kt))
        for z, a in no.items():
            if z in bom:
                for q, k in f(z): kh[q].append((a + .033 * max(k - 1, 0) - bd, a + .033 * max(k - 1, 0) + .55 + kt))
        kh = [ray._gop(k) for k in kh]
        m = Mang([c == "0" for c in luoi], bom, kh, t, V * toc, {q for q in o_khung(B.x, B.y) if q in bom and q in B.duoi}, luoi); r = th.nhip(m, B.x, B.y, giu, o); h = la.nhip(r, B.x, B.y, giu, t, V * toc)
        if moi_nhip: moi_nhip(m, B.x, B.y, giu, th, r)
        if THA and t >= chay.tha:
            b0 = int((B.y + 4) // 40) * COT + int(B.x // 40)
            if b0 not in bom and luoi[b0] == "0" and not any(b > t and a < t + 2.975 for a, b in kh[b0]):      # o sap co tia quet qua thi khong tha: qua moi no lay ngay, keo ca day no som ma khong ai bao truoc (canh 380; nao that co cua nay)
                k2 = [list(k) for k in kh]
                for q, k in f(b0): k2[q].append((t + 2.975 + .033 * max(k - 1, 0) - bd, t + 2.975 + .033 * max(k - 1, 0) + .55 + kt))
                m2 = Mang([c == "0" for c in luoi], bom | {b0}, [ray._gop(k) for k in k2], t, V * toc, {q for q in o_khung(B.x, B.y) if q in bom and q in B.duoi} | {b0}, luoi)
                if m2.thoat(B.x, B.y, giu, None, 400, it_du=.1): con.append([b0, t + 2.975]); chay.so_tha += 1; chay.tha = t + rd.uniform(.6, 1.4)
        if TRANH and (r is None or getattr(th, "tt", "") == "het" or r.bi or r.cuu):           # ray bao HET: tim du (khong tran) thi co loi khong
            m3 = Mang([c == "0" for c in luoi], bom, kh, t, V * toc, {q for q in o_khung(B.x, B.y) if q in bom and q in B.duoi}, luoi); m3.phim_cu = getattr(m, "phim_cu", None)
            if any(z.cho < t + .3 and m3.kiem(z, B.x, B.y, giu=giu)[0] for z in (m3.tim(None, B.x, B.y, giu, bac=b, quay=True) for b in (0, 1, 2)) if z): oan.append(round(t, 3))
        D_.append((t, th.ly, r.bac if r else None, bool(r and (r.bi or r.cuu)), r is None, h, B.x, B.y, giu))
        if vet: L.append((round(t, 3), hl, round(B.x, 1), round(B.y, 1), round(S), th.ly, "bac", r and r.bac, "song", r and r.song, "phim", h, "doi", r and r.doi, "lui", r and r.lui, "k", r and r.k, getattr(th, "vi", ""), r and r.d[r.k:r.k + 4]))
        if h != giu:
            giu = h; PH.bam(h, t); them = rd.random() < .02 and kmax > 3                       # kmax = 4: them 2 % cu bam an tre 4 khung
            if them: PH.doi[-1] = (t + 4 * mp.KHUNG + .001, h, PH.doi[-1][2])
        if mp.HEN and la.hen: PH.hen(la.hen, t)
    return hits, D_, L


def phan_loai(seed, t0, **kw):
    """ca dinh luc da bao bi: tai cac moc 1,2 .. 0,1 s truoc luc dinh, tim RONG NHAT (bac 1, 2, quay dau, khong tran) tu cho dung -> moc muon nhat con loi song"""
    ra = []; cu = [frozenset(), None]
    def nhin(m, x, y, giu, th, r):
        bom = frozenset(m._bom)
        if t0 - 1.2 <= m.now < t0: ra.append((round(t0 - m.now, 3), any(m.tim(None, x, y, giu, bac=b, quay=True) is not None for b in (0, 1)), th.ly, [(i % 15, i // 15) for i in bom - cu[0]], [(i % 15, i // 15) for i in range(NO) if cu[1] and m.khoang[i] and m.khoang[i][0][0] < m.now + .6 and (not cu[1][i] or cu[1][i][0][0] - m.khoang[i][0][0] > .05)]))
        cu[0] = bom; cu[1] = m.khoang
    chay(seed, moi_nhip=nhin, **kw); con = [z for z in ra if z[1]]; k = len(ra)
    while k and ra[k - 1][2] in ("bi", "do"): k -= 1
    moi = [q for z in ra[max(k - 1, 0):k + 1] for q in z[3]]
    tia = [q for z in ra[k:k + 1] for q in z[4]]
    if not moi and tia: return "KHONG TRANH DUOC: %d o co tia moi trong lich dung nhip bat dau bi (bom hien roi no lay ngay giua hai lan doc): %s" % (len(tia), tia[:4])
    return "KHONG TRANH DUOC: bom moi %s hien dung luc bat dau bi, noi day vao dot sap no" % moi if moi and k < len(ra) else "TRANH DUOC?: con loi lan cuoi %s s truoc, bat dau bi %s s truoc, khong co bom moi" % (con[-1][0] if con else None, ra[k][0] if k < len(ra) else None)


chay.so_tha = chay.tong_ep = chay.tong_khung = chay.tong_25 = 0
TRANH = "--tranh" in sys.argv                              # --tranh: them cot "bi ma tranh duoc"


def main():
    kw = {k: float(v) for k, v in (z.split("=") for z in A[2:])}; kw["kmax"] = int(kw.get("kmax", 3)); C = collections.Counter(); R = []; OAN = []
    for s in range(int(A[0]), int(A[1])):
        h, D_, _ = chay(s, **kw); C["canh"] += 1; C["khung giu phim ma than khong di"] += chay.ep; C["trong do bi loi 25 px chan"] += chay.d25; C["khung"] += chay.khung; C["nhip BI MA TRANH DUOC"] += len(chay.oan); chay.oan and OAN.append((s, chay.oan[:6])); C["nhip"] += len(D_); C["phim None"] += sum(d[5] is None for d in D_); C["khong tuyen"] += sum(d[4] for d in D_); C["nhip bi"] += sum(d[3] for d in D_); C["nhip do"] += sum(d[1] == "do" for d in D_); dot = []
        for z in h:
            if not dot or z[0] - dot[-1][-1][0] > .1: dot.append([z])
            else: dot[-1].append(z)
        for q in dot:
            tr = [d for d in D_ if q[0][0] - .3 <= d[0] <= q[0][0] + 1e-6]; bi = any(d[3] or d[4] for d in tr); C["DINH luc da bao bi" if bi else "DINH luc bao SONG"] += 1; R.append((s, bi, q[0], len(q), max(z[3] for z in q), collections.Counter((d[1], d[2]) for d in tr).most_common(4)))
    L = [(r, phan_loai(r[0], r[2][0], **kw) if r[1] and "--phan-loai" in sys.argv else "") for r in R]; C["bi: khong tranh duoc"] = sum(l.startswith("KHONG") for r, l in L); C["bi: TRANH DUOC?"] = sum(l.startswith("TRANH") for r, l in L); print({k: v for k, v in kw.items()}, "THUNG VO" if THUNG else "", dict(C))
    if OAN: print("   bi ma tranh duoc:", OAN[:12])
    for r, l in L:
        if not r[1] or "--phan-loai" in sys.argv: print("  ", "SONG" if not r[1] else "bi", r[0], r[2:], l)


if __name__ == "__main__": main()
