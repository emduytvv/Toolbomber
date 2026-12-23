"""BUOC 5 cua goi 1: CA TAY cho nao_pro/ray.py + lai_ray.py, in DAT / SAI. San gia (khong tuong), than di nhu mo_phong.Than, moi ca chay 40 hat phim tre khac nhau. Khong dung game.
    PY -I kiem_ray.py [SAN_100307.pkl [SAN_095952.pkl DICH_095952.json]]      co file san thi chay them cac ca that (9: 100307 giay 42,942, Codex soi #15; 11, 12: hai ca dinh con lai cua goi 1)"""
import sys, os, random, pickle, json
D = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [D, os.path.abspath(os.path.join(D, "../../../nao_pro"))]; sys.dont_write_bytecode = True
import ray, lai_ray, mo_phong as mp
from ray import COT, HANG, NO, chong, nut_d, nut_n, nut_g, loai, XEP
V = 333.8; O = lambda c, r: r * COT + c; HAT = 40; KQ = []


def chay(x, y, giu, dich, lua=(), tuong=(), bom=(), doi=(), hien=(), dai=1.6, hat=0, tre=True):
    """lua = [(o, tu, toi)] gio chay THAT (lich bao cho ray = som hon 0,116 s nhu San); doi = [(gio, dich moi)]; hien = [(gio, o bom moi)]. -> dict(vet, lon, nut da qua, tuyen dau, ...)"""
    rd = random.Random(hat); th = ray.TheoRay(); la = lai_ray.LaiRay(); B = mp.Than(x, y); luoi = "".join("1" if i in tuong else "0" for i in range(NO)); bom = set(bom); hl = giu; dq = []; t = 0.0; tn = 0.0; vet = [(0.0, x, y)]; lon = 0.0; T0 = None; ph = [(0.0, giu)]; nguoc = []; cat = 0; qo = 0; kt = None
    kh = [[] for _ in range(NO)]
    for o, a, b in lua: kh[o].append((a - .116, b + .03))
    kh = [ray._gop(k) for k in kh]
    while t < dai:
        t += mp.KHUNG
        while dq and dq[0][0] <= 0: hl = dq.pop(0)[1]
        for z in dq: z[0] -= 1
        B.bom(bom); B.di(hl, V * mp.KHUNG, luoi, bom); lon = max(lon, chong(B.x, B.y, {o for o, a, b in lua if a <= t <= b})); vet.append((t, B.x, B.y))
        if t < tn: continue
        tn = t + rd.uniform(.007, .013)
        for g, o in list(hien):
            if t >= g: bom.add(o)
        for g, o in doi:
            if t >= g: dich = o
        B.bom(bom); ot = set(ray.o_khung(B.x, B.y)); m = ray.Mang([c == "0" for c in luoi], bom, [[z for z in k if z[1] > t] for k in kh], t, V, {q for q in ot & bom if q in B.duoi}); tu = th.nhip(m, B.x, B.y, giu, dich); T0 = T0 or tu; h = la.nhip(tu, B.x, B.y, giu, t, V)
        if tu is not None and (n := [p.n for p in tu.d]) != kt: kt = n; cat = max(cat, sum(a.n >= 0 and b.n < 0 for a, b in zip(tu.d, tu.d[1:]))); qo = max(qo, sum(0 <= q < NO for q in n))
        if h != giu:
            if h is not None and giu is not None and h == giu ^ 1: nguoc.append((round(t, 3), round(B.x, 1), round(B.y, 1), th.ly))
            giu = h; k = 0
            if tre:
                u = rd.random()
                for k, p in mp.TRE:
                    u -= p
                    if u < 0: break
            dq = [z for z in dq if z[0] < k] + [[k, h]]; ph.append((t, h))
    return dict(vet=vet, lon=lon, t0=T0, ph=ph, nguoc=nguoc, cat=cat, qo=qo, dich=dich, x=B.x, y=B.y, th=th, keo=B.keo, m=m)


def ca(ten, dk, chu=""): KQ.append(bool(dk)); print(("DAT " if dk else "SAI "), ten, "|", chu)
def o_xep(R): return {int((y + 4) // 40) * COT + int(x // 40) for _, x, y in R["vet"]}
def lech_giua(R, truc):
    """quang dai nhat (px) chay theo truc do o GIUA o, ngoai duong, tinh toi luc TOI o dich; nhich mot nhip vuong goc (< 9 px) khong tinh"""
    dai = tot = 0.0
    for (_, a, b), (_, x, y) in zip(R["vet"], R["vet"][1:]):
        if int((y + 4) // 40) * COT + int(x // 40) == R["dich"]: break
        d = abs(y - b) if truc == "y" else abs(x - a); ngoai = abs(x % 40 - 20) < 10 if truc == "y" else abs((y - 28.5 + 20) % 40 - 20) > 7
        dai = dai + d if ngoai else 0.0 if d > .1 else dai; tot = max(tot, dai)
    return tot


def khuc_ngoai(R):
    """khuc lien dai nhat (px) than o ngoai MOI duong (dung trong 3,5 px quanh toa do duong), toi luc toi o dich"""
    dai = tot = 0.0
    for (_, a, b), (_, x, y) in zip(R["vet"], R["vet"][1:]):
        if int((y + 4) // 40) * COT + int(x // 40) == R["dich"]: break
        ngoai = min(abs(x % 40 - 37), abs(x % 40 - 3)) > 3.5 and abs((y - 28.5 + 20) % 40 - 20) > 3.5; dai = dai + abs(x - a) + abs(y - b) if ngoai else 0.0; tot = max(tot, dai)
    return tot


def hat_sai(R, dk):
    """so hat KHONG giu dung luat; cho toi 2 / 40 hat (phim tre 4-5 khung lam than lot han sang o ben, phai len duong lai), nhung chong tia >= 316 thi khong tha hat nao"""
    return sum(not dk(r) for r in R)


def main():
    H = range(HAT)
    # 1 mot ben chay: chay doc C7|C8 (cot 6 | 7), cot 6 chay
    R = [chay(277, 100, 2, O(6, 9), [(O(6, r), .25, 1.0) for r in range(HANG)], hat=h) for h in H]
    ca("1. mot ben chay: cu o tren duong, dung ben xa", max(r["lon"] for r in R) < 316 and (hs := hat_sai(R, lambda r: r["qo"] == 0 and r["cat"] == 0 and lech_giua(r, "y") < 9)) <= 2, "hat lech luat %d / 40; " % hs + "chong lon nhat %.0f, qua giua o %d" % (max(r["lon"] for r in R), max(r["qo"] for r in R)))
    # 2 hai ben cung chay: dang dung tren duong, ca hai cot o hang 4-6 sap chay, dich None (chi can sach)
    R = [chay(277, 220, None, None, [(O(c, r), .35, 1.1) for c in (6, 7) for r in (4, 5, 6)], hat=h) for h in H]
    ca("2. hai ben cung chay: chay DOC duong sang doan khac", max(r["lon"] for r in R) < 316 and (hs := hat_sai(R, lambda r: r["qo"] == 0 and lech_giua(r, "y") < 9)) <= 2, "hat lech luat %d / 40; " % hs + "chong lon nhat %.0f, cho dung %s" % (max(r["lon"] for r in R), sorted({(round(r["x"]), round(r["y"])) for r in R})[:4]))
    # 3 tia cat ngang: ca hang 6 chay; hai kieu: con kip qua / phai doi
    for ten, a in (("a. qua truoc", .75), ("b. phai doi / vong", .30)):
        R = [chay(277, 100, 2, O(6, 9), [(O(c, 6), a, a + .76) for c in range(COT)], hat=h, dai=2.4) for h in H]
        ca("3%s tia cat ngang duong" % ten, max(r["lon"] for r in R) < 316 and all(max(v[2] for v in r["vet"]) >= 276 for r in R) and (hs := hat_sai(R, lambda r: r["qo"] == 0)) <= 2, "hat lech luat %d / 40; " % hs + "chong lon nhat %.0f, dung cho nhieu nhat %.2f s" % (max(r["lon"] for r in R), max(sum(b[0] - a_[0] for a_, b in zip(r["vet"], r["vet"][1:]) if abs(a_[1] - b[1]) + abs(a_[2] - b[2]) < .01 and b[0] < 1.6 and b[2] < 300) for r in R)))
    # 4 bon ca cat mot o. Q = (6, 5); ben s = +1 (o cheo ben phai) va -1
    for s in (1, -1):
        xq = 6 * 40 + 20 + 17 * s; gx = 6 if s > 0 else 5
        for so, x, y, giu, cheo, dich in ((1, xq, 205, 2, O(6 + s, 6), O(6 - 3 * s, 5)), (2, xq, 226, 3, O(6 + s, 4), O(6 - 3 * s, 4)), (3, 260 - 35 * s, 228.5, 0 if s > 0 else 1, O(6 + s, 6), None), (4, 260 - 35 * s, 188.5, 0 if s > 0 else 1, O(6 + s, 4), None)):
            if so in (3, 4): dich = O(6 if s > 0 else 6, 2) if so == 3 else O(6, 8)
            them = O(6 - s, 4) if so == 3 else O(6 - s, 5) if so == 4 else None      # bit duong ben kia, neu khong thi co tuyen ngang gio khong phai cat va bo tim (dung luat B1e) lay tuyen do
            R = [chay(x, y, giu, dich, bom=(cheo,) + ((them,) if them is not None else ()), hat=h) for h in H]; Z = [r for r in R if r["cat"]]; ngoai = [khuc_ngoai(r) for r in Z]
            den = all(int((r["y"] + 4) // 40) * COT + int(r["x"] // 40) in {o for o in range(NO) if abs(o % COT - dich % COT) + abs(o // COT - dich // COT) <= 3} for r in R)
            ca("4.%d (s = %+d) giao diem thieu o cheo: cat dung mot o" % (so, s), den and Z and all(r["cat"] <= 1 and r["qo"] == 0 for r in R) and (not ngoai or max(ngoai) <= (40 if so in (1, 3) else 60)), "cat %d / %d hat, ngoai duong dai nhat %.0f px, game keo giua %.0f px" % (len(Z), HAT, max(ngoai or [0]), sorted(r["keo"] for r in R)[HAT // 2]))
    # 4b hai giao diem thieu o lien nhau: khong duoc cat hai lan lien
    dem = xau = 0; rd = random.Random(5)
    for k in range(400):
        b = {rd.randrange(NO) for _ in range(26)}; m = ray.Mang([True] * NO, b, [()] * NO, 0.0, V); a, z = rd.randrange(NO), rd.randrange(NO)
        if a in b or z in b or not m.nut_dich(a) or m.nut_dich(a)[0] < NO: continue
        t = m.tim(m.nut_dich(z), tu=(m.nut_dich(a)[0], 0.0, 0))
        if t is None: continue
        dem += 1; vc = 0
        for p, q in zip(t.d, t.d[1:]):
            if p.n >= ray._G and m.co(p.n) == 1: vc = 0
            if p.n >= 0 and q.n < 0: xau += vc; vc = 1
            if p.n >= ray._G and p.h is not None and q.h != p.h and m.co(p.n) != 1: xau += 1
    ca("4b. 400 san ngau nhien: khong cat hai lan lien, khong re o giao diem thieu o", xau == 0 and dem > 200, "%d tuyen, vi pham %d" % (dem, xau))
    # 5 bom hien ngay truoc mat: dang chay xuong duong C7|C8, bom hien o (6, 6) luc than o hang 5
    R = [chay(277, 100, 2, O(6, 9), hien=[(.32, O(6, 6))], hat=h, dai=2.0) for h in H]
    ca("5. bom hien ngay truoc mat: tranh duoc, toi dich, khong dam vao bom", all(int((r["y"] + 4) // 40) >= 7 and r["cat"] <= 1 for r in R), "quay dau %s" % sorted({len(r["nguoc"]) for r in R}))
    # 6 dich doi giua doan: dang chay phai tren duong duoi hang 5, dich doi nguoc lai luc giua o
    gd = []
    for h in H:
        r = chay(100, 228.5, 0, O(12, 5), doi=[(.25 + h * .003, O(1, 5))], hat=h, dai=.8)
        for t, x, y, ly in r["nguoc"][:1]: gd.append(min(abs(x - k * 40) for k in range(1, 15)))
    ca("6. dich doi giua doan: chi quay o giao diem", gd and max(gd) <= 14, "%d / %d hat co quay dau; cach duong ke cot luc bam: xa nhat %.1f px" % (len(gd), HAT, max(gd or [99])))
    # 7 hai tuyen ngang gio: tu (3, 3) toi (9, 9)
    r = chay(3 * 40 + 37, 3 * 40 + 28.5, 0, O(9, 9), tre=False); h_ = [p.h for p in r["t0"].d]; re = sum(a != b for a, b in zip(h_, h_[1:])); ca("7. hai tuyen ngang gio: chon it re", re <= 2, "so lan re %d, tuyen %s" % (re, "".join(sorted({"%d" % p.h for p in r["t0"].d if p.h is not None}))))
    # 8 ba o chay quanh giao diem (1 o sach): van la nguy (Codex #5)
    S = [chong(*ray.VT[nut_g(6, 5, p)], [o for o in (O(6, 5), O(7, 5), O(6, 6), O(7, 6)) if o != sach]) for p in (0, 1) for sach in (O(6, 5), O(7, 5), O(6, 6), O(7, 6))]; m = ray.Mang([True] * NO, (), [[(1.0, 2.0)] if i in (O(7, 5), O(6, 6), O(7, 6)) else [] for i in range(NO)], 0.0, V)
    ca("8. giao diem ba o chay bi coi la nguy", min(S) >= 316 and all(m.nguy(nut_g(6, 5, p), b) for p in (0, 1) for b in range(3)), "chong nho nhat %.1f" % min(S))
    # 9 ca that 100307 giay 42,942
    if len(sys.argv) > 1:
        N = pickle.load(open(sys.argv[1], "rb"))["N"]; i0 = next(i for i, n in enumerate(N) if n["gio"] >= 42.942); L = []
        for h in H:
            rd = random.Random(h); B = mp.Than(197, 354); th = ray.TheoRay(); la = lai_ray.LaiRay(); giu = hl = 2; dq = []; tk = N[i0]["t"]; lon = 0.0
            for i in range(i0, i0 + 90):
                n = N[i]
                while tk + mp.KHUNG <= n["t"]:
                    tk += mp.KHUNG; q = N[i - 1]; bom = {b[1] for b in q["bom"]}; B.bom(bom)
                    while dq and dq[0][0] <= 0: hl = dq.pop(0)[1]
                    for z in dq: z[0] -= 1
                    B.di(hl, V * mp.KHUNG, q["luoi"], bom); lon = max(lon, chong(B.x, B.y, set(q["tia"])))
                B.bom({b[1] for b in n["bom"]}); m = ray.Mang(n["di"], set(n["bong"]) | set(n["cho"]), n["khoang"], n["now"], V, set(ray.o_khung(B.x, B.y)) & B.duoi); t = th.nhip(m, B.x, B.y, giu, O(4, 10)); k_ = la.nhip(t, B.x, B.y, giu, n["now"], V)
                if k_ != giu:
                    giu = k_; u = rd.random()
                    for k, p in mp.TRE:
                        u -= p
                        if u < 0: break
                    dq = [z for z in dq if z[0] < k] + [[k, k_]]
            L.append(lon)
        ca("9. ca that 100307 giay 42,942, dat thu (197; 354) dang chay xuong", max(L) < 316, "chong lon nhat %.0f px2, giua %.0f" % (max(L), sorted(L)[HAT // 2]))
    # 11, 12 hai ca dinh con lai cua goi 1, tren san that 095952; dat than dung cho bot ray goi 1 da dung truoc khi dinh
    if len(sys.argv) > 3:
        S = pickle.load(open(sys.argv[2], "rb")); dich = json.load(open(sys.argv[3])); N = S["N"]
        def bo_bom(i0):
            """bo cac qua do CHINH bot that tha SAU luc bat dau: no tha o cho NO dung, bot ray khong dung do; tran that thi cua dat phai chung minh con loi ra moi duoc tha"""
            co = {b[0] for b in N[i0]["bom"]}; ra = []
            for n in N[i0:i0 + 500]: xau = {b[1] for b in n["bom"] if b[3] and b[0] not in co}; ra.append(dict(n, bom=tuple(b for b in n["bom"] if b[1] not in xau), bong=tuple(o for o in n["bong"] if o not in xau), cho=()))
            return ra
        for ten, gio, x, y, den, biet in (("11. ca that 095952 giay 38,29 (hat 5)", 38.083, 403.6, 499.5, 38.75, False), ("12. ca that 095952 giay 173,73 (hat 2, biet), bo cac qua bot that tha sau do", 172.749, 282.6, 348.7, 174.6, True)):
            i0 = next(i for i, n in enumerate(N) if n["gio"] >= gio); M = bo_bom(i0) if biet else N[i0:]; S2 = dict(S, N=[dict(M[0], x=x, y=y)] + M[1:]); L = [mp.chay(S2, dich, h, den=den, biet=biet)["lon"] for h in H]
            ca(ten, max(L) < 316, "chong lon nhat %.0f px2, giua %.0f, so hat dinh %d / %d" % (max(L), sorted(L)[HAT // 2], sum(v >= 316 for v in L), HAT))
    # 11b nguyen nhan cua ca 11: dang chay TRAI tren duong duoi, dinh re LEN duong phai cua cot 9; cot 9 chot chay. Dung vach thi 285 px2 (con song), troi p95 5,6 px thi 369: kiem song moi nhip phai bac cu re do
    m0 = ray.Mang([True] * NO, (), [[]] * NO, 0.0, V); t = m0.tim([nut_d(9, 4, 0)], tu=(nut_n(10, 5), 0.0, 1)); t.k = 1; m = ray.Mang([True] * NO, (), [[(-.1, 2.0)] if o % COT == 9 else [] for o in range(NO)], 0.0, V)
    ca("11b. cam re khi troi p95 vao cot dang chay", any(p.n == nut_g(9, 5, 0) for p in t.d) and not m.kiem(t, 419, 228.5)[0], "kiem: %s; chong dung vach %.0f, troi 5,6 px %.0f" % (m.kiem(t, 419, 228.5), chong(397, 228.5, [O(9, 5), O(9, 6)]), chong(391.4, 228.5, [O(9, 5), O(9, 6)])))
    # 2b nhu ca 2 nhung chi cham toi luc TOI CHO SACH (0,35 s dau): tu goi 1b, het viec 0,3 s thi bot chay vong tiep chu khong dung, nen ca 2 cham ca doan chay vong ve sau
    R = [chay(277, 220, None, None, [(O(c, r), .35, 1.1) for c in (6, 7) for r in (4, 5, 6)], hat=h) for h in H]
    for r in R: r["vet"] = [v for v in r["vet"] if v[0] <= .35]
    ca("2b. hai ben cung chay, cham toi luc toi cho sach", max(r["lon"] for r in R) < 316 and (hs := hat_sai(R, lambda r: lech_giua(r, "y") < 9)) <= 2, "hat lech luat %d / 40; chong lon nhat %.0f" % (hs, max(r["lon"] for r in R)))
    # 4.4b ca 4 dung hinh: o ca 4.4 cu, qua bom bit duong ben kia nam o (5, 5) / (7, 5), khung 40 dang DE no luc xuat phat nen theo luat do 23/12 no duoc MIEN (re qua duoc, khong phai cat). O day bom do nam o hang 6, khung khong de
    for s in (1, -1):
        R = [chay(260 - 35 * s, 188.5, 0 if s > 0 else 1, O(6, 8), bom=(O(6 + s, 4), O(6 - s, 6)), hat=h) for h in H]; Z = [r for r in R if r["cat"]]; ngoai = [khuc_ngoai(r) for r in Z]
        ca("4.4b (s = %+d) giao diem thieu o cheo, khung khong de bom nao: cat dung mot o" % s, Z and all(r["cat"] <= 1 and r["qo"] == 0 for r in R) and max(ngoai) <= 60, "cat %d / %d hat, ngoai duong dai nhat %.0f px" % (len(Z), HAT, max(ngoai or [0])))
    # 13 LUAT: bom hien ra luc khung 40 dang de thi duoc mien (re, chay doc deu duoc); roi han thi nhu tuong
    m = lambda x, y, bom: ray.Mang([True] * NO, bom, [()] * NO, 0.0, V, set(ray.o_khung(x, y)) & set(bom)); a = m(277, 228.5, {O(7, 6)}); b = m(277, 215, {O(7, 6)})
    ca("13. mien bom theo khung 40 x 40", a.qua(nut_g(6, 5, 0), 2, 1) and a.co(nut_d(6, 6, 0)) == 2 and not b.co(nut_g(6, 5, 0)) and not b.co(nut_d(6, 6, 0)), "de 4,5 px: re duoc, chay doc duoc; cach 5 px: mat duong")
    # 14 khong bao gio nha het phim luc doi: tia cat ngang duong, phai doi 0,05-0,6 s
    nha = []; it = []
    for a_ in (.12, .2, .3):
        for h in range(20): r = chay(277, 100, 2, O(6, 9), [(O(c, 6), a_, a_ + .76) for c in range(COT)], hat=h, dai=2.0); nha.append(sum(p[1] is None for p in r["ph"][1:])); it.append(r["lon"])
    ca("14. doi tia khong nha het phim, khong dinh", max(nha) == 0 and max(it) < 316, "lan nha nhieu nhat %d, chong lon nhat %.0f" % (max(nha), max(it)))
    # 15 lech 2,4 px ve hang sap chay: sua NGAY
    m = ray.Mang([True] * NO, (), [[(.05, .9)] if o // COT == 6 else [] for o in range(NO)], 0.0, V); t = m.tim([nut_d(9, 5, 0)], tu=(nut_g(5, 5, 1), 0.0, 0)); t.k = 1; ca("15. lech 2,4 px ve hang sap chay: phai nhich len ngay", m.sua_song(t, 260, 230.9) == 3 and m.sua_song(t, 260, 229.5) is None, "chong o cho lech %.0f px2" % chong(260, 230.9, [O(6, 6)]))
    # 10 bien con lai tung loai nut khi cong troi p95
    print("\nBIEN CON LAI (px2 toi 316; am = dinh). lech = lech vuong goc ve phia chay; troi p95 sau bu: duong doc 4,4 px, duong ngang 5,6 px")
    for ten, x, y, chay_, dx, dy, tr in (("doc, cot XA chay", 277, 220, [O(7, 5)], 1, 0, 4.4), ("doc, cot GAN chay", 277, 220, [O(6, 5)], -1, 0, 4.4), ("ngang, hang duoi chay", 260, 228.5, [O(6, 6)], 0, 1, 5.6), ("ngang, hang tren chay", 260, 228.5, [O(6, 5)], 0, -1, 5.6), ("giao diem, 2 o ben gan", 277, 228.5, [O(6, 5), O(6, 6)], -1, 0, 4.4), ("giao diem, 2 o ben xa", 277, 228.5, [O(7, 5), O(7, 6)], 1, 0, 4.4), ("giao diem, 2 o duoi", 277, 228.5, [O(6, 6), O(7, 6)], 0, 1, 5.6)):
        s = [chong(x + dx * e, y + dy * e, chay_) for e in (0, 3, tr)]; print("  %-26s dung duong %4.0f (con %4.0f) | lech 3 px %4.0f (%4.0f) | lech %.1f px %4.0f (%4.0f)" % (ten, s[0], 316 - s[0], s[1], 316 - s[1], tr, s[2], 316 - s[2]))
    print("\nTONG: %d DAT, %d SAI" % (sum(KQ), len(KQ) - sum(KQ)))


if __name__ == "__main__": main()
