"""CA TAY + GIO TINH cho cac ham hoi nhanh R1-R8 cua ray.py (ke_hoach_noi_ray.md muc 4). Khong dung game.
    PY -I kiem_api.py [SAN_TRAN.pkl ...]      ca tay; co file san thi R18 (loi C = ban Python) lay them canh tu tran that
    PY -I kiem_api.py --gio SAN_TRAN.pkl ...  bang gio p50 / p99 / lon nhat tren san that (mo_phong_san.py), goi moi ham mot lan moi 5 nhip"""
import sys, os, random, pickle, time
D = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [D, os.path.abspath(os.path.join(D, "../../../nao_pro"))]; sys.dont_write_bytecode = True
import ray, lai_ray, mo_phong as mp
from ray import COT, HANG, NO, INF, DO, chong, nut_d, nut_n, nut_g, XEP
from kiem_ray import san, ca, KQ, O, V


class San_:
    """San toi thieu nhu nao/duong.py"""
    def __init__(s, lua=(), bom=(), now=0.0, gap=False, luoi=None, cam_qua=()):
        s.luoi = luoi or "0" * NO; s.di = [c == "0" for c in s.luoi]; s.bong = set(bom); s.khoang = [[] for _ in range(NO)]; s.now = now; s.v = V; s.gap_bien = gap; s.cam_qua = set(cam_qua)
        for o, a, b in lua: s.khoang[o].append((a, b))


def r1():
    s = San_([(O(6, 5), .3, .9)], [O(6, 5)]); a = ray.Mang.tu_san(s, (), 277, 228.5); s2 = San_([(O(6, 5), .3, .9)], [O(6, 5)], now=.5); s2.luoi = "2" + s2.luoi[1:]; s2.di[0] = False; b = ray.Mang.tu_san(s2, (), 277, 228.5, troi=0.0); s3 = San_([], [], gap=True); c = ray.Mang.tu_san(s3, {O(6, 5)}, 100, 100, mien={O(6, 5)})
    ca("R1. san thu / san gap / now tuong lai; khong giu chung", a.co(nut_d(6, 5, 0)) == 2 and a.nguy(nut_d(6, 5, 0)) and b.now == .5 and b.tre_doi == 0 and b.vat[0] == 2 and a.vat[0] == 0 and c.gap and c.co(nut_d(6, 5, 0)) == 2 and a._co is not b._co and s.khoang[O(6, 5)] == [(.3, .9)], "")


def r2():
    """toi som roi o lai trong o toi gio hen. O rong 40, phai cach mep 2 px va chua troi p95 9,5 px hai dau: quang dinh san 19 px, quang that giua ~25; hat gap toan phim an som thi chi 19. Phim tre 4 khung (~1 %) co the ra khoi o 1-3 px mot khung"""
    for ten, x0, y0, dich, bom, hen, dk in (("duong doc, du cho", 277, 100, O(6, 5), (), 1.2, lambda t, d: d >= 20), ("duong duoi, du cho", 100, 188.5, O(6, 4), (O(5, 3), O(7, 3), O(5, 6), O(7, 6)), 1.2, lambda t, d: d >= 20), ("con duoi 0,1 s thi dung", 277, 100, O(6, 5), (), None, lambda t, d: d < 9)):
        xau = ra = 0; dai = []
        for h_ in range(40):
            th = ray.TheoRay(); la = lai_ray.LaiRay(); B = mp.Than(x0, y0); PH = mp.Phim(random.Random(h_), None); rd = random.Random(h_ + 9); giu = None; t = 0.; so = 0; luoi = "0" * NO; vao = None; W = []; den = hen or (abs(XEP[nut_d(6, 5, 0)] // COT * 40 + 20 - y0) - 26) / V + .1; B.bom(set(bom))
            while t < den - .001:
                t += mp.KHUNG; B.di(PH.khung(t), V * mp.KHUNG, luoi, set(bom)); trong = int((B.y + 4) // 40) * COT + int(B.x // 40) == dich
                if vao is not None: W.append((B.x, B.y)); ra += not trong
                elif trong and th.ly in ("quanh_dich", "dung"): vao = t
                so -= 1
                if so > 0: continue
                u = rd.random(); so = 1 if u < .65 else 2 if u < .93 else 3; m = ray.Mang([True] * NO, set(bom), [()] * NO, t, V); z = th.nhip(m, B.x, B.y, giu, dich, (den - .02, den)); h = la.nhip(z, B.x, B.y, giu, t, V)
                if h != giu: giu = h; PH.bam(h, t)
            d = max(max(w[k] for w in W) - min(w[k] for w in W) for k in (0, 1)) if W else 0; dai.append(d); xau += not dk(t, d)
        ca("R2. hen, " + ten, xau <= 6 and ra <= 5, "hat lech %d / 40, khung ra khoi o %d, quang nhich giua %.0f px" % (xau, ra, sorted(dai)[20]))


def r3():
    th = ray.TheoRay(); m = san(); th.nhip(m, 277, 100, 2, O(6, 9)); th.bo(); t = th.nhip(san(now=.02), 260, 220, 0, O(9, 5)); p = [(q.x, q.y) for q in t.d]; ca("R3. bo() roi nhan lai tu giua o", th.ly == "moi" and t.d[-1].n in m.nut_dich(O(9, 5)) and all(abs(a[0] - b[0]) < .1 or abs(a[1] - b[1]) < .1 for a, b in zip([(260, 220)] + p, p)), "tuyen %s" % p[:3])


def r4_5():
    lua = [(O(c, r), .35, 1.) for c in range(4, 9) for r in range(3, 8)]; m = san(lua); z = m.thoat(277, 220, None, None); tap = {O(c, r) for c in range(COT) for r in range(HANG)} - {q[0] for q in lua}; w = m.thoat(277, 220, None, tap); kin = san([(i, .05, 1.) for i in range(NO)]).thoat(277, 220, None); it = m.thoat(277, 220, None, {O(14, 12)}, 8); khong = san(lua, tuong=(O(9, 5),)).thoat(277, 220, None, {O(9, 5)}); chay_do = m.thoat(277, 220, None, {O(6, 5)}, 480)
    ca("R4. thoat: co / HET / DO khong tron", z and w and XEP[w.d[-1].n] in tap and kin is None and it is DO and khong is None and bool(chay_do), "dich %s" % (w and XEP[w.d[-1].n]))
    # R5: du = tre them bao nhieu van song: thu dung bang cach chay lai voi tre
    d = w.du; o = w.o(277, 220, 0.0); ca("R5. du va o()", 0 < d < .3 and m.kiem(w, 277, 220, tre=d, giu=None)[0] and not m.kiem(w, 277, 220, tre=d + .03, giu=None)[0] and o[0][0] == O(6, 5) and o[-1][0] == XEP[w.d[-1].n] and o[-1][2] == INF and all(abs(a[2] - b[1]) < 1e-6 for a, b in zip(o, o[1:])) and all(abs(a[0] % 15 - b[0] % 15) + abs(a[0] // 15 - b[0] // 15) == 1 for a, b in zip(o, o[1:])), "du %.3f s, o %s" % (d, [(a, round(b, 2), round(min(c, 9), 2)) for a, b, c in o]))
    # san.now tuong lai: khong tinh troi hai lan
    m2 = san(lua, now=.05); a = ray.Mang([True] * NO, (), m2.khoang, .05, V, troi=0.0).thoat(277, 220, 3); b = ray.Mang([True] * NO, (), m2.khoang, .05, V).thoat(277, 220, 3); ca("R4b. troi = 0 (cau hoi gia su) thoat som hon cu bam that", a and (not b or a.d[-1].den <= b.d[-1].den + 1e-6), "")


def r6():
    m = san(); L = m.toi(O(9, 5), 277, 220, 2); a = {b: t for _, _, b, t in L}; dung = all(abs(t - m.tim([n], 277, 220, 2, bac=1, can_sach=False).d[-1].den) < .012 for n, t in ((nut_d(8, 5, 1), a["trai"]), (nut_d(9, 5, 0), a["phai"]), (nut_n(9, 5), a["duoi"])))
    m2 = san(bom=[O(10, 5)]); b = {k: t for _, _, k, t in m2.toi(O(9, 5), 277, 220, 2)}; c = {k: t for _, _, k, t in m.toi(O(9, 5), 277, 220, 2, han=.1)}; d = [t for *_, t in m.toi(O(14, 12), 37, 20, 2, tran=16)]
    ca("R6. gio toi tung diem bam", dung and b["phai"] is None and b["trai"] is not None and all(v is None for v in c.values()) and all(t is DO for t in d if t is not None) and any(t is DO for t in d), "trai %.2f phai %.2f duoi %.2f" % (a["trai"], a["phai"], a["duoi"]))


def r7():
    lua = [(O(c, 6), .0, .9) for c in range(COT)]; m = san(lua); ca("R7. phim_song", m.phim_song(277, 225, 2, 2) is False and m.phim_song(277, 180, 3, 3) is True and san([(i, .03, .9) for i in range(NO)]).phim_song(277, 220, None, 0) is False and m.phim_song(277, 218, 3, 3) is True, "")
    # ngau nhien: phim nao duoc bao song thi cam phim do 1 nhip + troi, khong khung nao >= 316 truoc khi doi phim duoc
    rd = random.Random(3); n = xau = 0
    for _ in range(400):
        lua = [(rd.randrange(NO), a, a + .6) for a in [rd.uniform(0, .5) for _ in range(40)]]; m = san(lua); x, y = ray.VT[rd.choice(range(ray._D, ray._G))]; giu = rd.choice((None, 0, 1, 2, 3)); h = rd.randrange(4)
        if m.phim_song(x, y, giu, h) is not True: continue
        n += 1
        for tre in (0, 1, 2, 3):
            B = mp.Than(x, y)
            for k in range(1, 5): B.di(giu if k <= tre else h, V * mp.KHUNG, "0" * NO, set()) if k <= max(tre, 1) + 1 else None; xau += chong(B.x, B.y, {o for o, a, b in lua if a <= k * mp.KHUNG <= b}) >= 316
    ca("R7b. phim bao song thi khong dinh trong nhip do", n > 100 and not xau, "%d lan bao song, %d khung dinh" % (n, xau))


def r8():
    m = san(bom=[O(7, 5), O(5, 4)]); t = m.tim([nut_n(5, 5)], 277, 180, 2); i = next(k for k in range(1, len(t.d)) if t.d[k].n < 0) if any(p.n < 0 for p in t.d[1:]) else None
    if i: kq = []; [(setattr(t, "k", k), kq.append(t.dang_cat())) for k in (i - 1, i, i + 1, i + 2) if k < len(t.d)]
    m2 = san([(O(9, 5), .3, .8), (O(6, 9), .2, .9)]); a, b = (repr(m2.tim([nut_n(12, 8)], 277, 100, 2).d) for _ in (0, 1)); nguon = open(ray.__file__).read(); ca("R8. dang_cat hoi duoc; khong dong ho, khong ngau nhien", i and kq[:3] == [False, True, True] and not any(kq[3:]) and a == b and "import time" not in nguon and "random" not in nguon and "perf_counter" not in nguon, "")


def r9():
    """hen_phim.HenPhim: dong ho gia; phim hen gui dung gio, mau moi toi som thi bo hen cu"""
    import hen_phim
    class G:                                               # mau moi toi luc 10,020 roi 10,045
        t = 10.0; mau = [10.020, 10.045]
        def cho(s, dk, han):
            if s.mau and s.mau[0] <= s.t + han: s.t = max(s.t, s.mau.pop(0)); return dict(t=s.t)
            s.t += han; return None
    g = G(); gui = []; hp = hen_phim.HenPhim(lambda h: gui.append((round(g.t, 4), h)), lambda: g.t, lambda q: setattr(g, "t", g.t + q)); a = hp.cuoi_nhip(0, 0, [(2, .0088), (0, .0172), (3, .024)], 10.0); s = hp.cho(g, None, 1.0); giu = hp.dau_nhip(s["t"], 0)
    ok1 = [z[1] for z in gui] == [2, 0] and abs(gui[0][0] - 10.0088) < 2e-4 and giu == 3; g.t += .004; hp.cuoi_nhip(3, giu, [(1, .035)], s["t"]); ok2 = gui[-1] == (10.024, 3); s = hp.cho(g, None, 1.0); giu = hp.dau_nhip(s["t"], 3); hp.cuoi_nhip(3, giu, [], s["t"])
    ca("R9. hen_phim: gui dung gio, phim sap den han coi nhu da bam, hen cu bi bo", ok1 and ok2 and giu == 3 and len(gui) == 3 and not hp.L, "gui %s" % gui)


def r10():
    """phim bi cua cua nao bac: xin phim khac cung nhip"""
    th = ray.TheoRay(); la = lai_ray.LaiRay(); m = san(); t = th.nhip(m, 277, 100, None, O(6, 9)); h = la.nhip(t, 277, 100, None, 0., V); L = [h]; bac = set()
    for _ in range(3): bac.add(h); t = th.nhip(m, 277, 100, None, O(6, 9), tru=bac); h = la.nhip(t, 277, 100, None, 0., V); L.append(h)
    t = th.nhip(san(now=.01), 277, 100, None, O(6, 9)); h2 = la.nhip(t, 277, 100, None, .01, V); ca("R10. tru: phim bi bac khong duoc tra lai; nhip sau binh thuong", L[0] == 2 and len(set(L)) == 4 and h2 is not None, "phim lan luot %s, nhip sau %s" % (L, h2))
    # phim giua nhip nhich bi bac cung khong lam lech trang thai: goi hai lan cung nhip khong co tru thi ra y nhu mot lan
    rd = random.Random(2); khac = 0; th = ray.TheoRay(); la = lai_ray.LaiRay(); th2 = ray.TheoRay(); la2 = lai_ray.LaiRay(); B = mp.Than(277, 100); B.bom(set()); giu = None; dich = O(6, 9)
    for k in range(300):
        if k % 40 == 0: dich = rd.randrange(NO)
        now = k * .01; m = san(now=now); m2 = san(now=now); h = la.nhip(th.nhip(m, B.x, B.y, giu, dich), B.x, B.y, giu, now, V); t2 = th2.nhip(m2, B.x, B.y, giu, dich); g = [la2.nhip(t2, B.x, B.y, giu, now, V) for _ in (0, 1)][-1]; khac += g != h; giu = h; B.di(giu, V * .01, "0" * NO, set())
    ca("R10b. hoi lai cung nhip khong doi ket qua", khac == 0, "%d nhip khac" % khac)


def r11():
    # truoc 23/12 ~23:15 ca nay con doi "phai co nhip dung"; nguoi dung bo dung yen nen chi con doi co_y dung nghia, xem R20
    th = ray.TheoRay(); th.nhip(san(), 277, 100, 2, O(6, 9)); a = th.tt, th.toi; th = ray.TheoRay(); v = san(bom=[O(9, 4), O(9, 6), O(8, 5), O(10, 5)]); [th.nhip(san(bom=[O(9, 4), O(9, 6), O(8, 5), O(10, 5)], now=k * .01), 277, 100, 2, O(9, 5)) for k in range(12)]; b = th.tt, th.toi; th = ray.TheoRay(); th.nhip(san([(i, .03, 1.) for i in range(NO)]), 277, 100, 2, None); c = th.tt
    th = ray.TheoRay(); la = lai_ray.LaiRay(); lua = [(O(c, 6), -.5, .45) for c in range(COT)]; m = san(lua, tuong=tuple(O(c, 4) for c in range(COT)) + (O(5, 5), O(8, 5))); B = mp.Than(277, 220); giu = None; Y = []
    for k in range(30): m = san(lua, tuong=tuple(O(c, 4) for c in range(COT)) + (O(5, 5), O(8, 5)), now=k * .01); giu = la.nhip(th.nhip(m, B.x, B.y, giu, O(6, 8)), B.x, B.y, giu, k * .01, V); Y.append((giu, la.co_y)); B.di(giu, V * .01, "0" * NO, set())
    ca("R11. trang thai CO / KHONG TOI / HET, co co y dung", a == ("co", True) and b == ("khong_toi", False) and c == "het" and all(y == (h is None) for h, y in Y), "%s %s %s dung %d / 30 nhip" % (a, b, c, sum(h is None for h, _ in Y)))


def r12():
    """thuoc chung: so vet_chong voi than mo phong bam phim ay (moi muc tre), tren san ngau nhien co tuong, bom"""
    rd = random.Random(5); n = thieu = 0; xa = 0.0
    for _ in range(500):
        tuong = tuple(i for i in range(NO) if rd.random() < .15); bom = [i for i in range(NO) if i not in tuong and rd.random() < .05]; lua = [(rd.randrange(NO), a, a + .6) for a in [rd.uniform(-.2, .1) for _ in range(60)]]; m = san(lua, bom, tuong=tuong); D_ = [q for q in range(ray._D, ray._G) if m.co(q) == 1]
        if not D_: continue
        x, y = ray.VT[rd.choice(D_)]; giu, h = rd.randrange(4), rd.choice((None, 0, 1, 2, 3)); z = m.vet_chong(x, y, giu, h); luoi = "".join("1" if i in tuong else "0" for i in range(NO)); lon = 0.0
        for tre in (0, 1, 3):
            B = mp.Than(x, y); B.cu = set(bom); B.bom(set(bom))
            for k in range(1, 5): B.di(giu if k <= tre else h, V * mp.KHUNG, luoi, set(bom)); lon = max(lon, chong(B.x, B.y, {o for o, a, b in lua if a <= k * mp.KHUNG <= b}))
        n += 1; thieu += z < ray.NGUONG <= lon; xa = max(xa, lon - z)
    a = san([(O(7, r), .0, .9) for r in range(HANG)]); b = a.vet_chong(260, 228.5, 0, 0); c = san([(O(6, r), .0, .9) for r in range(HANG)], [O(7, 6)]).vet_chong(260, 228.5, 0, 0) if False else 0
    ca("R12. vet_chong: khong bao gio bao nhe hon than that toi muc doi ket luan", n > 300 and thieu == 0, "%d lan, bo sot %d, thieu nhieu nhat %.0f px2" % (n, thieu, xa)); m = san([(O(c, 5), .0, .9) for c in range(COT)]); ca("R12b. bit: o cheo gia bi bom bit thi bi keo vao hang chay", m.vet_chong(410, 228.5, 0, 0) < ray.NGUONG <= m.vet_chong(410, 228.5, 0, 0, bit=O(11, 6)), "%.0f -> %.0f" % (m.vet_chong(410, 228.5, 0, 0), m.vet_chong(410, 228.5, 0, 0, bit=O(11, 6))))


def r13():
    s = San_(); m = ray.Mang.tu_san(s, (), 277, 220, lan=[O(6, 5), O(7, 5), O(8, 5)]); a = ray.Mang.tu_san(s, {O(6, 5)}, 277, 220); ca("R13. bom dang lan: chan ca duong, khong mien", m.vat[O(6, 5)] == m.vat[O(7, 5)] == m.vat[O(8, 5)] == 3 and not m.co(nut_d(6, 5, 0)) and a.co(nut_d(6, 5, 0)) == 2, "")


def r14():
    """dung giua o, hang nay sap chay: len vach ngay o day khong kip, chay thang sang o ke thi kip"""
    kq = []
    for a in (.10, .12, .14, .16, .18, .20, .24):
        lua = [(O(c, r), a, .9) for c in range(2, 11) for r in (5, 6, 7)]; m = san(lua); x, y = 260, 220; dt = m.thoat(x, y, 3, None); cu = m._het(m.tim_dan(None, x, y, 3, bac=1, quay=True)); kq.append((a, cu and round(m.du(cu, x, y, 3), 3), dt and round(dt.du, 3)))
    ca("R14. sat gio o giua o: khong bao gio kem cach cu, mat loi muon hon hoac bang", all((-1 if c is None else c) >= (-1 if b is None else b) - .012 for a, b, c in kq) and any((c or 0) > (b or 0) + .05 for a, b, c in kq), "(giay con, du cach cu, du moi): %s" % kq)


def soi2():
    """ca tay cua nguoi soi vong 2 (do_dac/thu_nua_o/di_ray/soi2/)"""
    xau = []
    for x, y, g, o in ((324.1, 435.2, None, O(9, 10)), (277, 235, None, O(9, 5)), (277, 238, 2, O(9, 5)), (290, 228.5, 0, O(6, 3)), (324.1, 432.5, 2, O(9, 10))):
        th = ray.TheoRay(); t = th.nhip(san(), x, y, g, o); h = lai_ray.LaiRay().nhip(t, x, y, g, 0., V)
        if h is None or t.doi: xau.append((x, y, g, h))
    ca("S2-N1. san trong tron: ra phim ngay, tre phim khong bien thanh doi", not xau, "%s" % xau)
    rd = random.Random(3); n = sai = 0
    for _ in range(4000):
        lua = [(rd.randrange(NO), a, a + .6) for a in [rd.uniform(-.1, .4) for _ in range(70)]]; x, y = ray.VT[rd.randrange(ray._D, ray._G)]; g = rd.choice((None, 0, 1, 2, 3))
        if chong(x, y, [o for o, a, b in lua if a <= 0 <= b]) >= 316: continue
        th = ray.TheoRay(); t = th.nhip(san(lua), x, y, g, None)
        if th.tt != "co": continue
        h = next((p.h for p in t.d if p.h is not None), None); t = th.nhip(san(lua), x, y, g, None, tru={h})
        if th.tt != "het": continue
        n += 1; th.nhip(san(lua, now=.0085), x, y, g, None); moi = ray.TheoRay(); moi.nhip(san(lua, now=.0085), x, y, g, None); sai += th.tt == "het" and moi.tt == "co"
        if n >= 20: break
    ca("S2-N2. HET vi phim bi bac chi co hieu luc trong nhip do", n >= 10 and not sai, "%d lan HET vi tru, nhip sau con HET oan %d" % (n, sai))
    lua = [(O(7, r), .05, .9) for r in range(6, 10)]; m = san(lua, tuong=(O(6, 5),)); m = ray.Mang(m.mo[:O(7, 5)] + [False] + m.mo[O(7, 5) + 1:], (), m.khoang, 0., V, (), "".join("1" if i == O(6, 5) else "2" if i == O(7, 5) else "0" for i in range(NO)))
    ca("S2-N3. thung sap vo tinh nhu vat sap mat", m.vet_chong(277, 260, 3, 3) >= 316 and not m.nhich_duoc(277, 260, 3, 20.), "vet_chong %.0f" % m.vet_chong(277, 260, 3, 3))
    m = san([(O(c, 6), .0, .9) for c in range(COT)]); t = m.tim([nut_n(9, 5)], 277, 228, 2, bac=1); th = ray.TheoRay(); th.nhip(m, 277, 228, 2, O(9, 5)); song = [g for g in (None, 0, 1, 2, 3) if m.vet_chong(277, 228, 2, g) < 316]; ca("S2-N4. dang chay ma bao doi tai cho: phai tinh quang troi khi nha phim", (t is None or t.cho < .02 or None in song) and (th.tt == "het" or bool(song)), "tuyen %s, tt %s, phim song %s" % (t and t.cho, th.tt, song))
    m = san([(O(8, 5), -.1, .1)]); ca("S2-V1. o sach dang chay sap tat: khong duoc bao HET", bool(m.thoat(277, 220, None, {O(8, 5)}, 480)), "")
    th = ray.TheoRay(); lua = [(O(c, 6), .05, .9) for c in range(COT)] + [(O(c, 5), .12, .9) for c in range(COT)]; th.nhip(san(lua), 260, 220, None, None, tru={0, 1, 2, 3}); ca("S2-V2. bac het 4 huong ma cho dung sap chay: HET", th.tt == "het", th.tt)
    # N5: tran nut cho ca lan hoi
    lon = 0
    for _ in range(300): m = san([(rd.randrange(NO), a, a + 1.) for a in [rd.uniform(.1, 1.) for _ in range(110)]]); a = m.nut; m.thoat(*ray.VT[rd.randrange(ray._D, ray._G)], 2, None, 64); lon = max(lon, m.nut - a)
    ca("S2-N5. tran nut tinh cho ca lan hoi", lon <= 64 + ray.MO_LUOT + ray.TRAN_THOAT * 0, "mo nhieu nhat %d nut khi tran 64" % lon)


def soi2v():
    """V3, V4, V6, V8 cua soi vong 2: V3-V6 da sua tu a09827d nhung chua co ca rieng"""
    rd = random.Random(11); n = sai = 0
    for _ in range(3000):                                  # V3: dang chay tuyen CUU, tia tat het: tuyen song lai -> khong duoc bao "het"
        lua = [(rd.randrange(NO), a, a + .6) for a in [rd.uniform(-.1, .3) for _ in range(130)]]; x, y = ray.VT[rd.randrange(ray._D, ray._G)]; g = rd.choice((None, 0, 1, 2, 3)); th = ray.TheoRay(); t = th.nhip(san(lua), x, y, g, None)
        if t is None or not t.cuu or th.tt != "het" or not san().kiem(t, x, y, giu=g)[0]: continue
        n += 1; th.nhip(san(now=.0085), x, y, g, None); sai += th.tt == "het"
        if n >= 40: break
    ca("S2-V3. tuyen cuu nay song lai: khong bao HET", n >= 20 and not sai, "%d tuyen cuu, bao HET oan %d" % (n, sai))
    L, T = ray.LOI_C, ray.TRAN_THOAT; kq = []
    for ban in (None, L):                                  # V4: doan thoat long ben trong het ngan sach (DO) ma ngoai ra khong con gi -> DO, khong duoc None = HET
        ray.LOI_C = ban; rd = random.Random(12); oan = do = 0
        for _ in range(100):
            o = O(rd.randrange(3, 12), rd.randrange(3, 10)); lua = [(i, rd.uniform(1.1, 1.6), 99.) for i in range(NO) if abs(i % COT - o % COT) + abs(i // COT - o // COT) <= rd.choice((2, 3))]; m = san(lua); d = m.nut_dich(o); x, y = ray.VT[m.nut_dich(o + rd.choice((-2, -1, 1, 2)))[0]]; z = []      # quanh dich chay mai: toi dich roi phai chay xa moi song
            for tr in (T, 8): ray.TRAN_THOAT = tr; z.append(m._het(m.tim_dan(d, x, y, 2, bac=1, quay=True)))
            ray.TRAN_THOAT = T; do += z[1] is DO; oan += bool(z[0]) and z[1] is None
        kq.append((do, oan))
    ray.LOI_C = L; ca("S2-V4. doan thoat long nhau tim do: tra DO, khong tra HET", all(a > 10 and not b for a, b in kq), "(DO, HET oan) Python, C: %s" % kq)
    x, y = 6 * 40 + 20., 5 * 40 + 20. + 3; co = lambda *o: {z[0] for z in san(bom=o)._khan(x, y, None)}
    ca("S2-V6. lech lan ma ben lech bi chan (game keo): khong chay thang sang o ke", O(7, 5) in co() and O(7, 5) not in co(O(6, 6)) and O(7, 5) not in co(O(7, 6)) and O(7, 5) in co(O(6, 4)), "")
    m = san([(O(7, 5), .02, .6), (O(6, 6), .06, .6)], bom=(O(7, 5), O(6, 6))); w = [m.vet(x, y, 0, 24., z) for z in m.the_gioi(.1)]
    ca("S2-V8. hai bom no lech gio: co ca san qua truoc da mat, qua sau con", len(w) == 3 and w[0][-1][0] == x and w[1][-1][1] == 220. and w[2][-1] == (x + 24, y), "%s" % [z[-1] for z in w])


def r15():
    """ba yeu cau them cua nguoi dung nao (23/12 ~19:00)"""
    rd = random.Random(4); n = kem = thieu = 0
    for _ in range(400):
        lua = [(rd.randrange(NO), a, a + .6) for a in [rd.uniform(.05, .8) for _ in range(70)]]; x, y = ray.VT[rd.randrange(ray._D, ray._G)]; g = rd.choice((None, 0, 1, 2, 3)); m = san(lua); z = m.thoat(x, y, g, None, 400, it_du=.1); w = m.thoat(x, y, g, None, 400)
        if z: n += 1; kem += z.du < .09
        elif z is None and w: thieu += w.du >= .13
    ca("R15. thoat(it_du): tuyen tra ve du that su >= muc; khong bo sot loi du", n > 100 and kem <= n * .02 and not thieu, "%d tuyen, %d tuyen du < 0,09 s, bo sot %d" % (n, kem, thieu))
    # vua tha xong: doi dich ngay
    xa = []
    for h_ in range(20):
        th = ray.TheoRay(); la = lai_ray.LaiRay(); B = mp.Than(277, 100); B.bom(set()); PH = mp.Phim(random.Random(h_), 2); giu = 2; o = O(6, 4); t_tha = None; bom = set(); dai = 0.
        for k in range(200):
            t = k * mp.KHUNG; B.bom(bom); B.di(PH.khung(t), V * mp.KHUNG, "0" * NO, bom); trong = int((B.y + 4) // 40) * COT + int(B.x // 40) == O(6, 4)
            if trong and t_tha is None and B.y > 185: t_tha = t; bom = {O(6, 4)}; o = O(6, 1); B.bom(bom)
            if t_tha is not None and trong: dai = t - t_tha
            m = ray.Mang([True] * NO, bom, [()] * NO, t, V, set(ray.o_khung(B.x, B.y)) & bom & B.duoi); z = th.nhip(m, B.x, B.y, giu, o, dat=not bom); h = la.nhip(z, B.x, B.y, giu, t, V)
            if h != giu: giu = h; PH.bam(h, t)
        xa.append(dai)
    ca("R16. vua tha xong ma dich o phia sau: di ngay, khong chay qua lai trong o bom", max(xa) < .16, "giay con o trong o bom: giua %.2f, lau nhat %.2f" % (sorted(xa)[10], max(xa)))


def _nguon(n, hat=1, F=()):
    """n cau hoi (San_, x, y, giu, cu, dich, bac...) lay tu san ngau nhien + tran that: san thuong, san thu co bom gia, san gap, `now` tuong lai, thung sap vo"""
    rd = random.Random(hat); that = [pickle.load(open(f, "rb"))["N"] for f in F]; ra = []
    while len(ra) < n:
        s = San_()
        if that and rd.random() < .6:
            z = rd.choice(rd.choice(that))
            if not z["song"]: continue
            s.luoi, s.di, s.bong, s.khoang, s.now, s.v = z["luoi"], z["di"], set(z["bong"]) | set(z["cho"]), [list(k) for k in z["khoang"]], z["now"], z["v"]; x, y, giu = z["x"], z["y"], z["giu"]
        else:
            p = rd.choice((0., .05, .15, .3)); s.luoi = "".join(rd.choice("12") if rd.random() < p else "0" for _ in range(NO)); s.di = [c == "0" for c in s.luoi]; s.bong = {i for i in range(NO) if s.di[i] and rd.random() < rd.choice((0, .03, .08))}; s.now = rd.uniform(0, 500); s.v = rd.choice((333.8, 320.4, 267.0))
            for _ in range(rd.choice((0, 10, 40, 90, 160))): i = rd.randrange(NO); t = s.now + rd.uniform(-.6, 2.); s.khoang[i] = ray._gop(s.khoang[i] + [(t, t + rd.uniform(.3, .8))])
            for i in range(NO):
                if not s.di[i]: s.khoang[i] = []
            q = rd.choice([i for i in range(NO) if s.di[i]]); x, y = (q % COT * 40 + 20 + rd.uniform(-19, 19), q // COT * 40 + 20 + rd.uniform(-19, 19)) if rd.random() < .4 else (lambda a: (a[0] + rd.uniform(-5, 5), a[1] + rd.uniform(-4, 4)))(ray.VT[rd.randrange(ray._D, ray._G)]); x = min(max(x, 20.), 580.); y = min(max(y, 20.), 500.); giu = rd.choice((None, 0, 1, 2, 3))
        kieu = rd.randrange(6); mien = set()
        if kieu == 1:                                      # san thu: bom gia o o dang dung, keo no som bom nam trong tam
            c, r = int(x // 40), int((y + 4) // 40); o0 = r * COT + c; s.bong = s.bong | {o0}; mien = {o0}; t = s.now + rd.choice((2.86, 1.2))
            for dc, dr in ((0, 0), *ray.VEC):
                for k in range(1, 7):
                    u, w = c + dc * k, r + dr * k
                    if not (0 <= u < COT and 0 <= w < HANG) or s.luoi[w * COT + u] != "0": break
                    s.khoang[w * COT + u] = ray._gop(list(s.khoang[w * COT + u]) + [(t, t + .75)])
        elif kieu == 5:                                    # than da ra NGOAI loi 25 px cua qua dang mien (khung 40 con de)
            o0 = int((y + 4) // 40) * COT + int(x // 40); o1 = [i for i in range(NO) if s.di[i] and max(abs(i % COT * 40 + 20 - x), abs(i // COT * 40 + 20 - y)) < 40 and max(abs(i % COT * 40 + 20 - x), abs(i // COT * 40 + 20 - y)) >= 25]
            for i in o1[:2]: s.bong = s.bong | {i}; s.khoang[i] = ray._gop(list(s.khoang[i]) + [(s.now + 1.2, s.now + 1.9)])
        elif kieu == 2: s.gap_bien = True; s.khoang = [ray._gop([(a + .04, b - .02) for a, b in k if b - a > .1]) for k in s.khoang]
        elif kieu == 3: s.now += rd.uniform(.02, .3)
        vo = {i: s.now + rd.uniform(0, .5) for i in range(NO) if s.luoi[i] == "2" and rd.random() < .2} if kieu == 4 else None
        ra.append((s, x, y, giu, (rd.randrange(4), rd.uniform(.002, .028)) if rd.random() < .3 else None, mien, vo, 0. if kieu == 3 else 1., rd.randrange(10 ** 9)))
    return ra


def _chep(z):
    """ket qua -> thu so sanh duoc bang == (so thuc phai trung tung bit)"""
    if isinstance(z, ray.Tuyen): return ("T", z.bac, z.cho, z.goc, [(p.n, p.x, p.y, p.den, p.roi, p.h) for p in z.d])
    return repr(z)


def _hoi(m, x, y, giu, hat, ray_=ray):
    """mot loat cau hoi tren mot san -> danh sach ket qua"""
    rd = random.Random(hat); co = [i for i in range(NO) if m.mo[i]]; ra = []
    if not co: return ra
    gan = [i for i in co if abs(i % COT - x // 40) + abs(i // COT - y // 40) <= 5] or co; sach = {i for i in co if not m.khoang[i]}
    def dan(*a, **k):
        g = m.tim_dan(*a, **k); n = 0
        while True:
            try: next(g); n += 1
            except StopIteration as e: return _chep(e.value), n
    m0 = m.nut; w = rd.choice(ray._DAY[rd.choice(gan)])
    ra += [dan(m.nut_dich(rd.choice(gan)), x, y, giu, bac=b, quay=rd.random() < .5, tran=rd.choice((0, 48, 480)), cat=rd.randrange(2)) for b in (0, 2)]
    ra.append(dan(None, x, y, giu, bac=1, quay=True, khan=rd.randrange(3), tran=rd.choice((0, 24, 200)))); ra.append(dan(m.nut_dich(rd.choice(gan)), tu=(w, m.now + rd.uniform(0, .3), rd.randrange(4), rd.randrange(2)), bac=1, tran=200))
    z = m.thoat(x, y, giu, sach, rd.choice((40, 120))); ra.append((_chep(z), z.du if z else None)); z = m.thoat(x, y, giu, None, 120, it_du=.1); ra.append(_chep(z)); ra.append(repr(m.toi(rd.choice(gan), x, y, giu, m.now + 1.5))); ra.append(repr(m.phim_song(x, y, giu, rd.randrange(4))))
    ra += [m.vet_chong(x, y, giu, h) for h in (None, rd.randrange(4))]; o = rd.choice(gan); ra += [dan(m.nut_dich(o), x, y, giu, bac=b, quay=True, tran=400, han=m.now + q) for b, q in ((0, rd.uniform(.05, .5)), (2, rd.uniform(.2, 1.)))]; ra.append(m.nut - m0); return ra


def _so(n, bat, F):
    """n san, moi san ~10 cau hoi: chay voi `bat` tat roi bat, dem lan khac"""
    khac = tong = 0; vd = None
    for s, x, y, giu, cu, mien, vo, troi, hat in _nguon(n, 7, F):
        kq = []
        for co in (False, True):
            bat(co); m = ray.Mang.tu_san(s, (), x, y, mien=mien, troi=troi, vo=vo); m.phim_cu = cu; kq.append(_hoi(m, x, y, giu, hat))
        for i, (a, b) in enumerate(zip(*kq)):
            tong += 1
            if a != b: khac += 1; vd = vd or (hat, i, a, b)
    bat(True); return tong, khac, vd


SAN = [a for a in sys.argv[1:] if a.endswith(".pkl")]


def r17():
    """nguoi dung nao 23/12 ~20:20: han hen, vach ben kia luc doi hen, lech vach luc nhich doi"""
    rd = random.Random(8); n = tre = sot = kt = song = 0
    for _ in range(1500):                                  # tuyen toi sau han phai bi loai; con loi kip (R6) thi phai chon loi kip, khong co thi "khong_toi" ma tuyen tra ve van song
        lua = [(rd.randrange(NO), a, a + .6) for a in [rd.uniform(.2, 1.2) for _ in range(rd.choice((0, 30, 70)))]]; m = san(lua); x, y = ray.VT[rd.randrange(ray._D, ray._G)]; g = rd.choice((0, 1, 2, 3)); o = rd.randrange(NO)
        if int((y + 4) // 40) * COT + int(x // 40) == o or not m.nut_dich(o): continue
        T = [z[3] for z in m.toi(o, x, y, g, None, 2000)]; som = min([z for z in T if z is not None and z is not DO], default=None)
        if som is None or DO in T: continue
        han = som + rd.choice((-.05, .03, .15)); th = ray.TheoRay(); t = th.nhip(m, x, y, g, o, (han - .02, han)); n += 1
        if han < som: kt += th.tt in ("khong_toi", "het", "do"); song += th.tt != "khong_toi" or t is not None and m.kiem(t, x, y, giu=g)[0]; sot += th.tt == "co"
        else: tre += th.tt == "co" and t.toi_luc() > han + ray.TRE_HAN; sot += th.tt == "khong_toi" and han > som + .1
    ca("R17. han hen: khong chay tuyen toi SAU han; khong kip thi bao khong_toi, tuyen van song", n > 800 and not tre and sot <= n * .01 and song >= kt, "%d hen: tuyen tre %d, bao sai %d, khong kip %d" % (n, tre, sot, kt))
    kq = []
    for hen in (None, (.4, .5)): th = ray.TheoRay(); la = lai_ray.LaiRay(); m = san(); t = th.nhip(m, 300, 228.5, 0, O(5, 5), hen); kq.append((la.nhip(t, 300, 228.5, 0, 0., V), t.toi_luc(), th.tt))
    ca("R17b. dang chay sang phai ma o hen o phia sau, di vong thi tre: quay dau ngay", kq[0][1] > .5 and kq[1][0] == 1 and kq[1][1] <= .5 and kq[1][2] == "co", "(phim, toi luc, tt) khong hen %s, co hen %s" % tuple(kq))
    # hai ca lai rieng (t.doi dat tay): tay lai co keo than ve vach khong
    def nhich(x, y, h, ben, luot, hat):
        rd = random.Random(hat); la = lai_ray.LaiRay(); B = mp.Than(x, y); B.bom(set()); PH = mp.Phim(random.Random(hat), h); giu = h; t = 0.; so = 0; ra = []; p = ray.Diem(-1, x + luot / 2 * (h < 2), y + luot / 2 * (h > 1), 0., 1., h); q = ray.Diem(-1, p.x, p.y, 0., 1., h); T = ray.Tuyen([q], None); T.moi = False
        while t < .9:
            t += mp.KHUNG; B.di(PH.khung(t), V * mp.KHUNG, "0" * NO, set()); so -= 1; ra.append((t, B.x, B.y))
            if so > 0: continue
            u = rd.random(); so = 1 if u < .65 else 2 if u < .93 else 3; T.doi = (p, 0., h); T.lui = T.it = luot; T.ben = ben; g = la.nhip(T, B.x, B.y, giu, t, V)
            if g != giu: giu = g; PH.bam(g, t)
        return ra
    for ten, x, y, h, ben, luot, dat in (("doi hen, than o vach ben kia ke, lech 7,75 px", 236., 215., 2, (0, 243.75, 1.75), 20., lambda x, y: abs(x - 243.75) <= 2.5), ("nhich doi luot 12 px tren duong duoi, lech 2,31 px", 260., 226.19, 0, None, 12., lambda x, y: 6.2 <= y - 220 <= 10.8), ("nhich doi luot 12 px tren duong duoi, lech 5 px", 260., 223.5, 0, None, 12., lambda x, y: 6.2 <= y - 220 <= 10.8)):
        lau = [next((t for t, u, w in nhich(x, y, h, ben, luot, h_) if dat(u, w)), 9.) for h_ in range(40)]; ca("R17c. " + ten + ": ve dai", sorted(lau)[36] < .4, "giay toi khi vao dai: giua %.2f, p90 %.2f" % (sorted(lau)[20], sorted(lau)[36]))


def soi3():
    """ca tay lay tu soi vong 3"""
    L = ray.LOI_C; ray.LOI_C = None; n = sai = 0; rd = random.Random(41)      # so_loi.py bat duoc (232748): hoi mot lan luc chua co phim_cu, roi hoi lai tren CUNG Mang sau khi co phim_cu -> phai bang hoi tren Mang moi
    for _ in range(1500):
        lua = [(rd.randrange(NO), a, a + .6) for a in [rd.uniform(.0, .15) for _ in range(60)]]; x, y = ray.VT[rd.randrange(ray._D, ray._G)]; x += rd.uniform(-9, 9); g = rd.randrange(4); a = san(lua); b = san(lua); f = lambda m: _chep(m._het(m.tim_dan(None, x, y, g, bac=2, quay=True, khan=1))); f(a); a.phim_cu = b.phim_cu = (rd.randrange(4), .02); n += 1; sai += f(a) != f(b)
    ray.LOI_C = L; ca("S3-P. nho dem khong giu so cu khi phim_cu doi", not sai, "%d lan hoi, khac %d" % (n, sai))
    kq = []
    for giua in (True, False):                             # C2: dung ngay tren nut, phim dau bi bac: con phim khac song (R7) thi khong duoc bao HET
        rd = random.Random(21); n = oan = 0
        for _ in range(2500):
            lua = [(rd.randrange(NO), a, a + .6) for a in [rd.uniform(.05, .5) for _ in range(70)]]; m = san(lua); x, y = ray.VT[rd.randrange(NO) if giua else rd.randrange(ray._D, ray.TONG)]; g = rd.choice((None, 0, 1, 2, 3)); th = ray.TheoRay(); t = th.nhip(m, x, y, g, None)
            h = next((p.h for p in t.d if p.h is not None), None) if t is not None else None
            if th.tt != "co" or h is None: continue
            th = ray.TheoRay(); t = th.nhip(m, x, y, g, None, tru={h})
            if th.tt != "het": continue
            m.tru = frozenset(); n += 1; oan += any(m.phim_song(x, y, g, u, 400) is True for u in range(4) if u != h)
        kq.append((n, oan))
    ca("S3-C2. dung ngay tren nut, phim dau bi bac: con phim khac song thi khong bao HET", all(b <= .15 * a + 3 for a, b in kq), "(HET, HET oan): dung giua o %s, tren duong %s" % tuple(kq))
    xau = n = 0
    for _ in range(3000):                                  # C3: cho dung doi (_mep) khong duoc la cho biet se chay
        rd = random.Random(_); m = san([(rd.randrange(NO), a, a + .5) for a in [rd.uniform(-.2, .8) for _ in range(90)]]); q = rd.randrange(ray._D, ray._G); x, y = ray.VT[q]; h = rd.randrange(4); p = ray.Diem(q, x, y, .1, rd.uniform(.2, .8), h); mep = ray.TheoRay._mep(m, p, h, x - 30 * ray.VEC[h][0], y - 30 * ray.VEC[h][1])
        if mep is None: continue
        n += 1; xau += not m.vung_yen([(x - ray.VEC[h][0] * mep, y - ray.VEC[h][1] * mep)] * 2, 1, 0., p.roi, (.3, .3))
    ca("S3-C3. cho dung doi da kiem la yen toi gio roi", n > 500 and not xau, "%d cho, %d cho se chay" % (n, xau))

    n = cu = nay = 0                                       # C0: tuyen bac 2 (sat gio, da bot 40 ms bien): thuoc vet phai theo dung bac, khong duoc bac phim cua chinh tuyen (canh that: 4042 cua soi3/fz6.py)
    rd = random.Random(31)
    for _ in range(6000):
        lua = [(rd.randrange(NO), a, a + .6) for a in [rd.uniform(.02, .16) for _ in range(70)]]; m = san(lua); x, y = ray.VT[rd.randrange(ray._D, ray._G)]; g = rd.choice((None, 0, 1, 2, 3)); th = ray.TheoRay(); t = th.nhip(m, x, y, g, None)
        if t is None or t.bac != 2 or th.tt != "co": continue
        h = next((p.h for p in t.d[t.k:] if p.h is not None), None)
        if h is not None and not (t.cho and t.cho > .012): n += 1; cu += m.vet_chong(x, y, g, h) >= 316; nay += t.vet(h) >= 316
    ca("S3-C0. tuyen bac 2: thuoc vet theo dung bac cua tuyen", n >= 20 and cu >= 5 and nay <= cu * .2, "%d nhip bac 2, thuoc bien du bac phim cua tuyen %d, theo bac %d" % (n, cu, nay))
    n = sai = 0                                            # hoi re truoc thoat: song_tren = True thi thoat (khong tran) phai co
    for _ in range(1500):
        lua = [(rd.randrange(NO), a, a + .6) for a in [rd.uniform(.3, 1.5) for _ in range(40)]]; m = san(lua); q = rd.randrange(ray._D, ray._G); x, y = ray.VT[q]; g = rd.choice((0, 1, 2, 3)); th = ray.TheoRay(); th.nhip(m, x, y, g, rd.randrange(NO)); o = int((y + 4) // 40) * COT + int(x // 40)
        m2 = ray.Mang.tu_san(San_(lua + [(o + d, 2.86, 3.4) for d in (0, 1, -1, COT, -COT) if 0 <= o + d < NO], [o]), (), x, y, mien={o})
        if th.song_tren(m2, x, y, g): n += 1; sai += not m2.thoat(x, y, g, None, 5000)
    ca("S3-G. song_tren (hoi re truoc thoat) khong bao song oan", n > 200 and not sai, "bao song %d / 1500, thoat khong co %d" % (n, sai))


def r19():
    """chat luong di (23/12 ~21:50)"""
    # ray tu khoa: thuoc vet bac phim cua tuyen ma tuyen van "song" -> tay lai dung mai. Gia lap bang mot thuoc luon bac phim dau cua tuyen
    m0 = san(); th = ray.TheoRay(); la = lai_ray.LaiRay(); k = None; dung = 0; goc = ray.Mang.vet_chong
    try:
        t = th.nhip(m0, 277, 235, None, O(6, 9)); k = next(p.h for p in t.d if p.h is not None); th = ray.TheoRay(); ray.Mang.vet_chong = lambda self, x, y, giu, h, *a, **b: 400. if h == k else 0.; h = None
        for i in range(12):
            m = san(lua=[(O(0, 0), 9., 9.5)], now=i * .0095); t = th.nhip(m, 277, 235, None, O(6, 9)); h = la.nhip(t, 277, 235, None, m.now, V); dung += h is None
    finally: ray.Mang.vet_chong = goc
    ca("R19. phim cua tuyen bi thuoc bac lau: tu xin tuyen khac, khong dung mai", dung <= 5 and th.dem.get("tu_xin", 0) >= 1, "dung %d / 12 nhip, tu xin %d lan" % (dung, th.dem.get("tu_xin", 0)))
    # bac 0 bat doi lau ma bac 1 di duoc ngay
    rd = random.Random(51); n = kem = 0
    for _ in range(800):
        lua = [(rd.randrange(NO), a, a + .9) for a in [rd.uniform(-.3, .3) for _ in range(60)]]; m = san(lua); x, y = ray.VT[rd.randrange(ray._D, ray._G)]; d = rd.randrange(NO); th = ray.TheoRay(); t = th.nhip(m, x, y, rd.randrange(4), d)
        if t is None or t.dich != d or th.tt != "co" or t.phai_doi(0.) <= ray.DOI_NHIEU: continue
        z = m._het(m.tim_dan(m.nut_dich(d), x, y, th.giu, bac=1, quay=True)); n += 1; kem += bool(z) and z.toi_luc() < t.toi_luc() - ray.DOI_NHIEU - .01
    ca("R19b. phai doi lau thi da thu bac 1 (con sot = het ngan sach nhip; NGAN = 100 thi 0)", n >= 20 and kem <= n * .2, "%d tuyen phai doi, %d tuyen bac 1 toi som hon ma khong lay" % (n, kem))


def r20():
    """nguoi dung 23/12 ~23:15: khong dung yen khi doi, di chuyen TREN VACH (khong vao giua o). Dung = trong +-40 ms than khong dich qua 1 px"""
    HAI = tuple(O(c, r) for c in (5, 8) for r in range(HANG))      # chi con hai cot 6, 7: buoc phai doi
    for ten, du in (("doi 0,05 s", .05), ("doi 0,25 s", .25), ("doi 0,8 s", .8)):
        dung = tong = 0; roi = lon = 0; kip = []
        for h_ in range(30):
            th = ray.TheoRay(); la = lai_ray.LaiRay(); B = mp.Than(277, 100); B.bom(set()); PH = mp.Phim(random.Random(h_), 2); rd = random.Random(h_ + 9); giu = 2; t = 0.; so = 0; Q = []; luoi = "".join("1" if i in HAI else "0" for i in range(NO)); den = .36 + du; toi = None
            while t < den + .5:
                t += mp.KHUNG; B.di(PH.khung(t), V * mp.KHUNG, luoi, set()); so -= 1; Q.append((t, B.x, B.y)); lon = max(lon, chong(B.x, B.y, [O(c, 6) for c in (6, 7)]) if t < den - .03 else 0.); toi = toi or (t if B.y > 300 else None)
                if so > 0: continue
                u = rd.random(); so = 1 if u < .65 else 2 if u < .93 else 3; m = san([(O(c, 6), -.1, den) for c in (6, 7)], tuong=HAI, now=t); h = la.nhip(th.nhip(m, B.x, B.y, giu, O(6, 9)), B.x, B.y, giu, t, V)
                if h != giu: giu = h; PH.bam(h, t)
            for k, (t, x, y) in enumerate(Q):
                if not .1 < t < den: continue
                tong += 1; dung += all(abs(b - x) + abs(c - y) <= 1. for a, b, c in Q[max(k - 5, 0):k + 6] if abs(a - t) <= .041); roi += abs(abs(x - 280) - 3) > 6.5 and abs((y - 28.5 + 20) % 40 - 20) > 3.5      # vach doc cua ke 280, hoac vach ngang cua hang
            kip.append((toi or 9.) - den)
        ca("R20. %s: khong dung yen, khong roi vach" % ten, dung <= .03 * tong and roi <= .01 * tong and lon < 316 and max(kip) < .45, "dung %.1f %% khung, roi vach %d khung, chong lon nhat %.0f, qua hang chay sau luc het doi: giua %.2f lau nhat %.2f s" % (100 * dung / tong, roi, lon, sorted(kip)[15], max(kip)))


def r21():
    """nhip(tru=) khong de lai dau tren Mang; toi_doi xep dich khong phai doi len truoc; LaiRay.cho"""
    m = san([(O(c, 6), -.1, .8) for c in range(COT)]); th = ray.TheoRay(); th.nhip(m, 277, 220, 2, O(6, 4), tru={3, 0}); a = m.tru; b = m.phim_song(277, 180, None, 3, 400)
    z = m.toi_doi([O(6, 9), O(6, 2), O(9, 4)], 277, 220, 2); la = lai_ray.LaiRay(); th = ray.TheoRay(); B = mp.Than(277, 200); giu = 2; C = []; HAI = tuple(O(c, r) for c in (5, 8) for r in range(HANG))      # hai cot bi tuong kep: buoc phai cho
    for k in range(60): B.di(giu, V * .01, "".join("1" if i in HAI else "0" for i in range(NO)), set()); giu = la.nhip(th.nhip(san([(O(c, 6), -.1, .8) for c in range(COT)], tuong=HAI, now=k * .01), B.x, B.y, giu, O(6, 9)), B.x, B.y, giu, k * .01, V); C.append(la.cho)
    ca("R21. tru khong dinh lai Mang; toi_doi; co cho", a == frozenset() and b is True and [q[0] for q in z][-1] == O(6, 9) and z[-1][2] > .4 and all(q[2] < .02 for q in z[:2]) and C.count("doi_tia") > 30, "toi_doi %s, nhip di qua lai vi doi %d / 60" % ([(q[0], round(q[1], 2), round(q[2], 2)) for q in z], C.count("doi_tia")))


def r22():
    """chi DUNG NUT doi moi yen (_mep = 0): khong duoc doi thanh doi cach nut 16 px (nguoi soi phan ghep, dem 23/12, canh 675)"""
    goc = ray.TheoRay._mep, ray.Mang.lui; kq = []
    for truc, x, y, h, n, dich in (("doc", 277., 150., 2, nut_d(6, 5, 0), O(6, 9)), ("ngang", 180., 228.5, 0, nut_n(6, 5), O(11, 5))):
        px, py = ray.VT[n]; t = ray.Tuyen([ray.Diem(n, px, py, .2, .9, h), ray.Diem(n + (1 if h == 0 else 0), px + 40 * (h == 0), py + 40 * (h == 2), 1., INF, h)], dich); th = ray.TheoRay(); th.t = t; th._nhip = lambda *a: t; hoi = []
        ray.TheoRay._mep = staticmethod(lambda *a: 0.0); ray.Mang.lui = lambda self, p, h, den, con, x, y, mep, xa=150.: hoi.append((h, mep)) or 0.0
        try: u = th._mot_nhip(san([(O(0, 0), 5., 6.)]), x, y, h, dich); a = u.doi[1:], u.lui, u.tai_cho; u = th._mot_nhip(san([(O(0, 0), 5., 6.)], now=.01), x + 3 * (h == 0), y + 3 * (h == 2), h, dich); kq.append((truc, a, u.doi[1:], hoi))
        finally: ray.TheoRay._mep = staticmethod(goc[0]); ray.Mang.lui = goc[1]
    ca("R22. _mep = 0 (chi dung nut moi yen), khong co quang lui: van doi DUNG NUT, ca nhip dung lai so nho", all(a == ((0.0, h), 0.0, False) and b == (0.0, h) and all(m == 0.0 for _, m in L) for (_, a, b, L), h in zip(kq, (2, 0))), "%s" % kq)
    m = san([(O(c, 7), .25, .9) for c in range(COT)]); p = ray.Diem(nut_d(6, 5, 0), 277., 220., 0., .9, 2)      # hang 7 chay sau 0,25 s: tuan xuong roi ve khong kip
    m2 = san([(O(8, 5), .12, .9), (O(8, 6), .12, .9)]); p2 = ray.Diem(nut_n(6, 5), 260., 228.5, 0., .9, 0)
    ca("R22b. di tuan phai kip VE diem doi truoc khi quang do chay (ca hai truc)", not m.ve_kip(277., 252., 2, 24., p) and m.ve_kip(277., 220., 3, 12., p) and not m2.ve_kip(296., 228.5, 0, 40., p2) and m2.ve_kip(260., 228.5, 1, 12., p2), "")
    import thu_ngau_nhien as tn
    tn.THUNG = True
    try: h, _, _ = tn.chay(675, bd=.116, kt=.03)
    finally: tn.THUNG = False
    ca("R22c. canh 675 (116 ms, thung vo): khong dinh", not h, "%d khung dinh" % len(h))
    tn.THUNG = True
    try: h, _, _ = tn.chay(313, bd=.056, kt=.03)
    finally: tn.THUNG = False
    ca("R22d. canh 313 (56 ms, thung vo): thuoc bac phim song, phim thay the het loi -> giu phim song", not h, "%d khung dinh" % len(h))


def r23():
    """luat LOI 25 px (24/12, 5 lan bi chan trong tran 20261224_001646): khong bam vao loi qua dang mien; va hai lan "ket" oan o hang duoi cung"""
    xau = []
    for x, y, k, bom in ((80.7, 315., 2, (121, 106)), (205., 429.8, 1, (154,)), (442.6, 235., 2, (100,)), (445., 309.3, 1, (115,)), (445., 267.6, 1, (100,))):
        for dich in range(0, NO, 7):
            if dich in bom: continue
            for giu in (None, 0, 1, 2, 3):
                m = ray.Mang([True] * NO, set(bom), [()] * NO, 0., V, set(ray.o_khung(x, y)) & set(bom)); t = ray.TheoRay().nhip(m, x, y, giu, dich); h = lai_ray.LaiRay().nhip(t, x, y, giu, 0., V)
                if t is None or h in (None, k): xau.append((x, y, dich, giu, h))
    ca("R23. nam cho bi chan o vach 25 px (tran that): khong bam vao loi, khong dung", not xau, "%d / %d cau hoi sai %s" % (len(xau), 5 * 27 * 5, xau[:3]))
    m = ray.Mang([True] * NO, {O(6, 5)}, [()] * NO, 0., V, {O(6, 5)}); a = m.vet(260 + 30, 224, 1, 40, m.the_gioi(0.)[0])[-1]; b = m.vet(260 + 24, 224, 1, 40, m.the_gioi(0.)[0])[-1]; c = m.vet(260 + 30, 224 + 26, 1, 40, m.the_gioi(0.)[0])[-1]
    ca("R23b. vet: ngoai loi dung o vach 25; trong loi di duoc; lech ngang >= 25 luot qua", abs(a[0] - 285) < .02 and b[0] < 250 and c[0] < 252, "%s %s %s" % (a, b, c))
    dung = []
    for x, bom, tuong in ((37., (O(0, 11),), ()), (516.4, (), (O(12, 11),))):      # hang duoi cung, tren la bom / tuong: vach doc chan ca hai dau, loi giua hang la duong duy nhat
        th = ray.TheoRay(); la = lai_ray.LaiRay(); B = mp.Than(x, 500.); B.bom(set(bom)); PH = mp.Phim(random.Random(1), None); giu = None; t = 0.; X = []; luoi = "".join("1" if i in tuong else "0" for i in range(NO)); o = int(x // 40) + 12 * COT
        while t < 1.:
            t += mp.KHUNG; B.di(PH.khung(t), V * mp.KHUNG, luoi, set(bom)); X.append(B.x); m = san(bom=bom, tuong=tuong, now=t); h = la.nhip(th.nhip(m, B.x, B.y, giu, o), B.x, B.y, giu, t, V)
            if h != giu: giu = h; PH.bam(h, t)
        dung.append(sum(max(X[max(k - 5, 0):k + 6]) - min(X[max(k - 5, 0):k + 6]) <= 1. for k in range(10, len(X) - 6)) / (len(X) - 16))
    ca("R23c. toi dich o hang duoi cung, vach doc bi chan hai dau: di tuan tren loi duy nhat, khong ket", max(dung) < .1, "phan khung dung yen %s" % ["%.2f" % d for d in dung])


def r24():
    """nguoi soi vong 3, dem 23/12: #52 hai thuoc cai nhau -> lac tai cho; #54 doi o giua o du vach sat ben yen"""
    goc = ray.Mang.vet_chong; dao = 0
    try:                                                   # #52: phim cua tuyen luc bi bac (17 ms) luc duoc cho, luan phien: van phai tu xin tuyen khac trong ~50 ms
        m0 = san(); th = ray.TheoRay(); la = lai_ray.LaiRay(); t = th.nhip(m0, 277, 235, None, O(6, 9)); k = next(p.h for p in t.d if p.h is not None); th = ray.TheoRay(); nhip = [0]
        ray.Mang.vet_chong = lambda self, x, y, giu, h, *a, **b: 400. if h == k and nhip[0] % 3 else 0.
        for i in range(14):
            nhip[0] = i; m = san(lua=[(O(0, 0), 9., 9.5)], now=i * .0085); t = th.nhip(m, 277, 235, None, O(6, 9)); la.nhip(t, 277, 235, None, m.now, V)
    finally: ray.Mang.vet_chong = goc
    ca("R24. #52: bi bac / duoc cho luan phien van tu xin tuyen khac", th.dem.get("tu_xin", 0) >= 1, "tu xin %d lan trong 14 nhip" % th.dem.get("tu_xin", 0))
    kq = []
    for x0, y0 in ((423., 460.9), (260., 219.), (268., 221.)):      # #54: tuyen bat doi o giua o, vach duoi / vach doc sat ben yen
        for h_ in range(8):
            c, r = int(x0 // 40), int(y0 // 40); th = ray.TheoRay(); la = lai_ray.LaiRay(); B = mp.Than(x0, y0); B.bom(set()); PH = mp.Phim(random.Random(h_), None); giu = None; t = 0.; giua = 0; n = 0; lua = [(O(a, b), -.1, .8) for a in range(COT) for b in range(HANG) if (a, b) != (c, r) and max(abs(a - c), abs(b - r)) <= 2 and not (b == r + 1 and a == c)]
            while t < .7:
                t += mp.KHUNG; B.di(PH.khung(t), V * mp.KHUNG, "0" * NO, set()); m = san(lua, now=t); h = la.nhip(th.nhip(m, B.x, B.y, giu, O(c, r - 4 if r > 4 else r + 4)), B.x, B.y, giu, t, V)
                if h != giu: giu = h; PH.bam(h, t)
                if t > .15: n += 1; ex, ey = B.x - int(B.x // 40) * 40 - 20, B.y - int(B.y // 40) * 40 - 20; giua += abs(abs(ex) - 17) > 5.5 and abs(ey - 8.5) > 4.
            kq.append(giua / n)
    ca("R24b. #54: phai doi ma vach sat ben yen: len vach doi, khong doi o giua o", sorted(kq)[len(kq) // 2] < .1 and max(kq) < .35, "%% khung o giua o: giua %.0f, nhieu nhat %.0f" % (100 * sorted(kq)[len(kq) // 2], 100 * max(kq)))


def r25():
    """chay thoat SAT GIO thi duong nhanh nhat thang luat o tren vach (060749 giay 113,3): than o (498, 28) hang tren cung, duong duoi va o cheo bi chan, cot 11-12 chay sau 0,15 s, dich ben phai"""
    lua = [(O(c, r), .15, 3.9) for c in (9, 10, 11, 12) for r in (0, 1)]; m = san(lua, bom=(O(12, 1), O(11, 1)), tuong=(O(13, 1),), x=498., y=28.); ngan = []
    for giu in (3, None):
        th = ray.TheoRay(); t = th.nhip(m, 498., 28., giu, O(14, 0)); h = lai_ray.LaiRay().nhip(t, 498., 28., giu, 0., V); ngan.append((th.tt, h, round(t.toi_luc(), 3), t.bac))
    ca("R25. sat gio: con duong song thang giua lan thi khong bao HET, bam ve giua lan ngay", all(a != "het" and h == 3 for a, h, g, _ in ngan), "%s" % ngan)


def r26():
    """sau lo 28 (24/12): dam_loi; nhich ve vach khong dam vao loi; KET_QUA_LAN"""
    m = ray.Mang([True] * NO, {O(6, 5)}, [()] * NO, 0., V, {O(6, 5)}); a = m.dam_loi(260 + 27, 224, 1), m.dam_loi(260 + 38, 224, 1), m.dam_loi(260 + 24, 224, 1), m.dam_loi(260 + 27, 224, 0)
    ca("R26. dam_loi: chi khi con duoi 4 px toi vach 25 va dang chay vao", a == (True, False, False, False), "%s" % (a,))
    dam = n = 0                                            # than lech khoi vach ve phia ngoai loi, vach nam TRONG loi: tay lai khong duoc nhich vao
    for h_ in range(20):
        th = ray.TheoRay(); la = lai_ray.LaiRay(); B = mp.Than(286., 180.); B.bom({O(6, 5)}); B.duoi = {O(6, 5)}; PH = mp.Phim(random.Random(h_), 3); giu = 3; t = 0.
        while t < .5:
            t += mp.KHUNG; B.di(PH.khung(t), V * mp.KHUNG, "0" * NO, {O(6, 5)}); mi = set(ray.o_khung(B.x, B.y)) & {O(6, 5)} & B.duoi; m = ray.Mang([True] * NO, {O(6, 5)}, [()] * NO, t, V, mi); h = la.nhip(th.nhip(m, B.x, B.y, giu, O(6, 7)), B.x, B.y, giu, t, V); n += 1; dam += h is not None and m.dam_loi(B.x, B.y, h, .5)
            if h != giu: giu = h; PH.bam(h, t)
    ca("R26b. tay lai khong de phim vao loi", dam <= .01 * n, "%d / %d nhip" % (dam, n))
    def ket(bat):
        cu = lai_ray.KET_QUA_LAN; lai_ray.KET_QUA_LAN = bat; th = ray.TheoRay(); la = lai_ray.LaiRay(); B = mp.Than(517., 100.); B.bom(set()); PH = mp.Phim(random.Random(1), None); giu = None; t = 0.; X = []; tuong = (O(13, 1), O(12, 1), O(14, 1)); luoi = "".join("1" if i in tuong else "0" for i in range(NO))      # lo 28, 020128 giay 48,31: tren la tuong, hang duoi dang chay, hai o ben trong
        try:
            while t < .8:
                t += mp.KHUNG; B.di(PH.khung(t), V * mp.KHUNG, luoi, set()); X.append(B.x); m = san([(O(c, 3), -.1, 2.) for c in range(COT)] + [(O(11, 2), -.1, 2.)], tuong=tuong, now=t); h = la.nhip(th.nhip(m, B.x, B.y, giu, O(13, 2)), B.x, B.y, giu, t, V)
                if h != giu: giu = h; PH.bam(h, t)
        finally: lai_ray.KET_QUA_LAN = cu
        return sum(max(X[max(k - 5, 0):k + 6]) - min(X[max(k - 5, 0):k + 6]) <= 1. for k in range(12, len(X) - 6)) / (len(X) - 18)
    a, b = ket(False), ket(True); ca("R26c. tuong tren, tia duoi: KET_QUA_LAN tat thi dung, bat (mac dinh, nguoi dung duyet 24/12) thi di qua lai", b < .1 <= a, "phan khung dung yen: tat %.2f, bat %.2f" % (a, b))


def r27():
    """Codex soi 4: #60 so nho quang lui cu, #61 tuyen thoat xuyen loi qua dang mien (ca hai loi)"""
    def xuyen(m, x, y, t):                                 # doc lap voi Mang.xuyen_loi: lay mau 1 px doc ca tuyen
        px, py = x, y; trong = {b: max(abs(x - b[0]), abs(y - b[1])) < 25 for b in m._lb}
        for p in t.d:
            n = int(abs(p.x - px) + abs(p.y - py)) + 1
            for k in range(n + 1):
                u, w = px + (p.x - px) * k / n, py + (p.y - py) * k / n
                for b in m._lb:
                    z = max(abs(u - b[0]), abs(w - b[1])) < 24.9
                    if z and not trong[b]: return True
                    trong[b] = trong[b] and max(abs(u - b[0]), abs(w - b[1])) < 25
            px, py = p.x, p.y
        return False
    L = ray.LOI_C; kq = []
    for ban in (None, L):
        ray.LOI_C = ban; rd = random.Random(61); n = xau = 0
        for _ in range(2500):
            o = O(rd.randrange(1, 14), rd.randrange(1, 12)); bx, by = o % COT * 40 + 20, o // COT * 40 + 20; x, y = bx + rd.uniform(-39, 39), by + rd.uniform(-39, 39)
            if max(abs(x - bx), abs(y - by)) < 25 or not (20 <= x <= 580 and 20 <= y <= 500): continue
            tuong = {i for i in range(NO) if rd.random() < .12 and max(abs(i % COT * 40 + 20 - x), abs(i // COT * 40 + 20 - y)) >= 40 and i != o}; K = [[] for _ in range(NO)]
            for i in rd.sample(range(NO), 40): a = rd.uniform(.05, .8); K[i] = [(a, a + .6)]
            m = ray.Mang([i not in tuong for i in range(NO)], {o}, K, 0., V, set(ray.o_khung(x, y)) & {o}, "".join("1" if i in tuong else "0" for i in range(NO))); g = rd.choice((None, 0, 1, 2, 3))
            for t in (m.thoat(x, y, g, None, 200), m._het(m.tim_dan(m.nut_dich(rd.randrange(NO)) or None, x, y, g, bac=rd.randrange(3), quay=True, khan=rd.randrange(3), tran=300))):
                if t: n += 1; xau += xuyen(m, x, y, t)
        kq.append((n, xau))
    ray.LOI_C = L; ca("R27. #61: khong tuyen nao xuyen loi qua dang mien", all(n > 1500 and not b for n, b in kq), "(tuyen, xuyen loi) Python, C: %s" % kq)
    HAI = tuple(O(c, r) for c in (5, 8) for r in range(HANG)); rd = random.Random(60); n = khac = 0
    for _ in range(1500):                                  # hai cot bi tuong kep, buoc phai doi hang 6; sau 10 ms san co them tia: quang lui phai y nhu khi quen het so nho
        lua = [(O(c, 6), -.1, rd.uniform(.4, 1.2)) for c in (6, 7)]; them = [(O(c, rd.choice((4, 5, 3))), rd.uniform(.15, .6), 1.4) for c in (6, 7)]; y = rd.uniform(150, 226); x = rd.choice((277., 283.)); g = rd.choice((None, 2, 3)); kq = []
        for quen in (False, True):
            th = ray.TheoRay(); th.nhip(san(lua, tuong=HAI), x, y, g, O(6, 9))
            if quen: th.lui_cu = None
            t = th.nhip(san(lua + them, tuong=HAI, now=.01), x, y, g, O(6, 9)); kq.append(t and (t.doi and t.doi[1:], round(t.lui, 3)))
        n += kq[1] is not None and kq[1][0] is not None; khac += kq[0] != kq[1]
    ca("R27c. #60: san them tia thi quang lui tinh lai ngay, khong dung so nho", n > 300 and not khac, "%d lan dang doi, khac %d" % (n, khac))


def r28():
    """soi 4 #67, lac tai cho: dang bat buoc phai doi ma dich doi lien tuc thi dang chay chieu nao chay not chieu do; dang len mot vach thi theo tiep vach do"""
    from do_lac import dot
    HAI = tuple(O(c, r) for c in (5, 8) for r in range(HANG)); luoi = "".join("1" if i in HAI else "0" for i in range(NO)); lac = tong = 0.; lon = 0
    for h_ in range(12):
        th = ray.TheoRay(); la = lai_ray.LaiRay(); B = mp.Than(277, 180); B.bom(set()); PH = mp.Phim(random.Random(h_), 2); rd = random.Random(h_ + 9); giu = 2; t = 0.; so = 0; Q = []; dich = O(6, 9); sau = .3
        while t < 1.4:
            t += mp.KHUNG; B.di(PH.khung(t), V * mp.KHUNG, luoi, set()); so -= 1; Q.append((t, B.x, B.y)); lon = max(lon, chong(B.x, B.y, [O(c, r) for c in (6, 7) for r in (2, 6)]))
            if t > sau: sau = t + rd.uniform(.03, .06); dich = rd.choice([O(c, r) for c in (6, 7) for r in (0, 9, 11)])      # nao doi dich lien tuc, dich tren hay dich duoi deu phai doi tia
            if so > 0: continue
            u = rd.random(); so = 1 if u < .65 else 2 if u < .93 else 3; m = san([(O(c, r), -.1, 1.5) for c in (6, 7) for r in (2, 6)], tuong=HAI, now=t); h = la.nhip(th.nhip(m, B.x, B.y, giu, dich), B.x, B.y, giu, t, V)
            if h != giu: giu = h; PH.bam(h, t)
        lac += sum(b - a for a, b in dot(Q)); tong += t
    ca("R28. #67: dang doi, dich doi moi 0,03-0,06 s (tren / duoi): khong lac tai cho", lac <= .03 * tong and lon < 316, "lac %.1f %% thoi gian, chong lon nhat %.0f" % (100 * lac / tong, lon))
    ray.LEN_GIU = True                                     # cong tac mac dinh TAT, ca nay kiem luc BAT
    goc = ray.Mang.vet_chong; th = ray.TheoRay(); th.giu = None; R = []      # giua o, hai vach doc hai ben deu yen; thuoc bac / cho luan phien phim dang theo (351 -> 310 px2 sau 26 ms, tran 212222 giay 60,4)
    try:
        for i in range(12):
            ray.Mang.vet_chong = lambda self, x, y, giu, h, *a, **b: 400. if R and h == R[0] and i % 3 == 1 else 0.
            R.append(th._len_vach(san([(O(0, 6), -.1, 2.)], now=i * .0085), None, 262., 215., 2.))
    finally: ray.Mang.vet_chong = goc; ray.LEN_GIU = False
    ca("R28b. #67: dang len mot vach, thuoc bac mot nhip: khong quay sang vach ben kia", R[0] is not None and len({h for h in R if h is not None}) == 1, "cac phim %s" % R)
    QD = ray.QUAY_GIUA_DOAN; ray.QUAY_GIUA_DOAN = False    # ca nay chi kiem k cua tuyen; quay dau thi lan hoi hai duoc tim them mot luot nen co the quay som hon mot nhip
    G = ray.NGAN, ray.NGAN_GAP; ray.NGAN = ray.NGAN_GAP = 100000      # hoi hai lan thi viec tim dang do duoc hai phan ngan sach: khong tinh la khac
    rd = random.Random(4); khac = nhip = 0                 # nao that hoi 2 lan / nhip (hoi lai cung cau hoi): phai ra dung cac phim nhu hoi 1 lan
    for ca_ in range(60):
        lua = [(O(rd.randrange(COT), rd.randrange(HANG)), rd.uniform(.0, 1.), 0) for _ in range(35)]; lua = [(i, a, a + .6) for i, a, _ in lua]; dich = [rd.randrange(NO) for _ in range(6)]; kq = []
        for lan in (1, 2):
            th = ray.TheoRay(); la = lai_ray.LaiRay(); B = mp.Than(277, 228.5); B.bom(set()); giu = None; K = []
            for i in range(150):
                t = i * mp.KHUNG; B.di(giu, V * mp.KHUNG, "0" * NO, set()); m = lambda: san(lua, now=t)
                for _ in range(lan): h = la.nhip(th.nhip(m(), B.x, B.y, giu, dich[i // 25]), B.x, B.y, giu, t, V)
                giu = h; K.append(h)
            kq.append(K)
        nhip += len(K); khac += next((i for i, (a, b) in enumerate(zip(*kq)) if a != b), None) is not None
    ray.NGAN, ray.NGAN_GAP = G; ray.QUAY_GIUA_DOAN = QD
    ca("R28c. #67: hoi hai lan cung nhip = hoi mot lan (k cua tuyen khong bi tra lui)", not khac, "%d / 60 tran khac nhau" % khac)


def r29():
    """nguoi dung 24/12 ~06:20: dich doi giua doan thi quay dau ngay; dang cat mot o thi cat xong da; sat gio chay thi khong"""
    kq = []
    for h_ in range(20):                                   # dang chay phai doc hang 5, dich doi ra sau lung luc o giua hai giao diem
        th = ray.TheoRay(); la = lai_ray.LaiRay(); B = mp.Than(200., 228.5); B.bom(set()); PH = mp.Phim(random.Random(h_), 0); giu = 0; t = 0.; quay = None; doi = .1 + h_ * .006
        while t < .8 and quay is None:
            t += mp.KHUNG; B.di(PH.khung(t), V * mp.KHUNG, "0" * NO, set()); m = san([(O(0, 12), 5., 5.6)], now=t); h = la.nhip(th.nhip(m, B.x, B.y, giu, O(13, 5) if t < doi else O(1, 5)), B.x, B.y, giu, t, V)
            if h != giu: giu = h; PH.bam(h, t)
            if t >= doi and giu == 1: quay = t - doi
        kq.append(9. if quay is None else quay)
    ca("R29. dich doi ra sau lung giua doan: quay dau ngay", max(kq) <= .06, "cham nhat %.3f s, giua %.3f s" % (max(kq), sorted(kq)[10]))
    t = ray.Tuyen([ray.Diem(nut_d(5, 5, 0), 237., 220., 0., 0., 0), ray.Diem(-1, 260., 220., .1, .1, 0), ray.Diem(nut_d(6, 5, 0), 277., 220., .15, INF, 0)], O(13, 5)); t.k = 1; t.moi = False; th = ray.TheoRay(); th.nhip(san(), 237., 220., 0, O(13, 5)); th.t = t; u = th.nhip(san([(O(0, 12), 5., 5.6)], now=.01), 250., 220., 0, O(1, 5)); a = th.dem.get("quay_ngay", 0)
    ca("R29b. dang cat mot o: khong quay giua o", t.dang_cat() and a == 0 and next(p.h for p in u.d[u.k:] if p.h is not None) == 0, "quay_ngay %d" % a)
    th = ray.TheoRay(); m = san([(O(0, 12), 5., 5.6)]); th.nhip(m, 200., 228.5, 0, O(13, 5)); th.t.bac = 2; th.nhip(san([(O(0, 12), 5., 5.6)], now=.01), 203., 228.5, 0, O(1, 5)); ca("R29c. tuyen dang chay sat gio chay (bac 2): khong quay vi doi dich", not th.dem.get("quay_ngay"), "")


def r30():
    """nguoi dung 24/12 ~06:20: vach cut hai dau, phai cho, o ben con trong -> bang qua giua o sang o ben, di qua lai o do. Con dai thi KHONG vao giua o"""
    from do_lac import dot
    def chay(rong, h_):
        """vach doc x = 283 cua o (7, 5), tuong o tren, tia o duoi, cot 6 chay; o (8, 5) ben phai trong. rong: hang 6 khong chay -> vach con dai"""
        tuong = {O(c, 4) for c in range(COT)} | {O(c, 8) for c in range(COT)}; luoi = "".join("1" if i in tuong else "0" for i in range(NO)); lua = [(O(6, r), -.1, 1.2) for r in (5, 6, 7)] + [(O(c, 7), -.1, 1.2) for c in range(COT)] + ([] if rong else [(O(c, 6), -.1, 1.2) for c in range(COT)]) + [(O(9, 5), -.1, 1.2)]
        th = ray.TheoRay(); la = lai_ray.LaiRay(); B = mp.Than(283., 219.); B.bom(set()); PH = mp.Phim(random.Random(h_), None); giu = None; t = 0.; Q = []; lon = 0.; lan = 0
        while t < 1.05:
            t += mp.KHUNG; B.di(PH.khung(t), V * mp.KHUNG, luoi, set()); Q.append((t, B.x, B.y)); lon = max(lon, chong(B.x, B.y, [i for i, a, b in lua if a <= t < b])); m = san(lua, tuong=tuong, now=t); h = la.nhip(th.nhip(m, B.x, B.y, giu, O(2, 6)), B.x, B.y, giu, t, V); lan += la.cho == "ket_lan"
            if h != giu: giu = h; PH.bam(h, t)
        X = [q[1] for q in Q]; return max(X) - min(X), sum(b - a for a, b in dot(Q)) / t, sum(max(abs(a[1] - q[1]) + abs(a[2] - q[2]) for a in Q[max(k - 5, 0):k + 6]) <= 1. for k, q in enumerate(Q)) / len(Q), lon, lan
    K = [chay(False, h_) for h_ in range(12)]; R = [chay(True, h_) for h_ in range(12)]
    ca("R30. vach cut hai dau: bang qua giua o sang o ben, khong dung, khong lac", min(k[0] for k in K) >= 28 and max(k[1] for k in K) <= .15 and max(k[2] for k in K) <= .12 and max(k[3] for k in K) < 316, "be ngang di duoc it nhat %.0f px, lac nhieu nhat %.0f %%, dung nhieu nhat %.0f %%, chong lon nhat %.0f" % (min(k[0] for k in K), 100 * max(k[1] for k in K), 100 * max(k[2] for k in K), max(k[3] for k in K)))
    ca("R30b. vach con dai (>= 26 px): khong bang giua o", not any(k[4] for k in R), "nhip ket_lan %s" % [k[4] for k in R])


def cat_dau():
    """soi vong 1 #7, ca bo sot den 760b9cc: tim tu cho dung (x, y) voi cat = 1 thi khong duoc cat o nao truoc khi qua mot giao diem du 4 o; thu ca hai ban"""
    L = ray.LOI_C; kq = []
    for ban in (None, L):
        ray.LOI_C = ban; rd = random.Random(5); n = sai = 0
        for _ in range(1500):
            b = {rd.randrange(NO) for _ in range(30)}; m = san(bom=b); a, z = rd.randrange(NO), rd.randrange(NO)
            if a in b or z in b or not m.nut_dich(a) or not m.nut_dich(z): continue
            t = m._het(m.tim_dan(m.nut_dich(z), *ray.VT[m.nut_dich(a)[0]], 2, bac=1, quay=True, cat=1))
            if not t: continue
            n += 1
            for i, w in enumerate(t.d):
                if w.n >= ray._G and m.co(w.n) == 1: break
                if i and w.n < 0 and t.d[i - 1].n >= 0: sai += 1; break
        kq.append((n, sai))
    ray.LOI_C = L; ca("20b. vua cat xong, tim lai TU CHO DUNG: khong cat lan hai", all(n > 500 and not s for n, s in kq), "(tuyen, cat lien) Python, C: %s" % kq)


def r18():
    """loi C = ban Python"""
    if ray.LOI_C is None: ca("R18. loi C", False, "khong nap duoc: " + ray.ray_loi.LY_DO); return
    L = ray.LOI_C
    def bat(co): ray.LOI_C = L if co else None
    t, k, vd = _so(700, bat, SAN); ca("R18. loi C = ban Python, tung bit", t >= 5000 and not k, "%d lan hoi, khac %d %s" % (t, k, str(vd)[:900] if vd else ""))


def gio(F):
    import gc; T = {}; C = {}
    def do(ten, f):                                        # gio CPU cua tien trinh (may dang ban khong lam sai), tat gom rac nhu bot that
        a = time.process_time(); z = f(); T.setdefault(ten, []).append(time.process_time() - a); C.setdefault(ten, [0, 0, 0]); C[ten][0 if z is not None and z is not DO else 1 if z is None else 2] += 1; return z
    for f in F:
        S = pickle.load(open(f, "rb"))["N"]; gc.collect(); gc.freeze(); gc.disable(); th = ray.TheoRay(); rd = random.Random(1)
        for k, n in enumerate(S[::5]):
            if not n["song"]: continue
            s = San_(); s.luoi, s.di, s.bong, s.khoang, s.now, s.v = n["luoi"], n["di"], set(n["bong"]), n["khoang"], n["now"], n["v"]; x, y, giu = n["x"], n["y"], n["giu"]; m = do("R1 Mang.tu_san", lambda: ray.Mang.tu_san(s, n["cho"], x, y)); o0 = int((y + 4) // 40) * COT + int(x // 40)
            if n["dich"] is not None and 0 <= n["dich"] < NO: do("R2 TheoRay.nhip", lambda: th.nhip(m, x, y, giu, n["dich"]))
            # san thu: them mot qua o o dang dung (nhu cua dat hoi)
            b = San_(); b.luoi, b.di, b.bong, b.now, b.v = s.luoi, s.di, s.bong | {o0}, s.now, s.v; b.khoang = list(map(list, s.khoang)); c, r = o0 % COT, o0 // COT
            for dc, dr in ((0, 0), *ray.VEC):
                for q in range(1, 9):
                    u, w = c + dc * q, r + dr * q
                    if not (0 <= u < COT and 0 <= w < HANG) or b.luoi[w * COT + u] != "0": break
                    b.khoang[w * COT + u] = ray._gop([tuple(z) for z in b.khoang[w * COT + u]] + [(b.now + 2.86, b.now + 3.6)])
            mb = ray.Mang.tu_san(b, (), x, y, mien={o0}); xau = {i for i in range(NO) if b.khoang[i] or not b.di[i] or i in b.bong}; do("R4 + R5 thoat (san thu)", lambda: mb.thoat(x, y, giu, set(range(NO)) - xau))
            g = [i for i in range(NO) if s.di[i] and i not in s.bong and abs(i % COT - c) + abs(i // COT - r) in (2, 3, 4)]
            if g: o = rd.choice(g); do("R6 toi", lambda: next((z[3] for z in m.toi(o, x, y, giu, m.now + 1.5) if z[3] is not None), None))
            h = rd.randrange(4); do("R7 phim_song", lambda: m.phim_song(x, y, giu, h) or None)
    MUC = {"R1": (.2, .5), "R2": (2, 5), "R4": (1.5, 3), "R6": (1, 3), "R7": (.5, 1.5)}
    for ten, L in T.items():
        L.sort(); q = lambda p: 1000 * L[min(int(p * len(L)), len(L) - 1)]; a, b = MUC[ten[:2]]; print("%-26s %6d lan | ms p50 %.3f p99 %.2f lon nhat %.2f | cho phep %.1f / %.1f, qua muc lon nhat %d lan | co %d, het / khong %d, DO %d" % (ten, len(L), q(.5), q(.99), q(1), a, b, sum(1000 * z > b for z in L), *C[ten]))


if __name__ == "__main__":
    if "--gio" in sys.argv: gio(sys.argv[2:])
    else:
        for f in (r1, r2, r3, r4_5, r6, r7, r8, r9, r10, r11, r12, r13, r14, soi2, soi2v, r15, r17, soi3, r19, r20, r21, r22, r23, r24, r25, r26, r27, r28, r29, r30, cat_dau, r18): f()
        print("TONG: %d DAT, %d SAI" % (sum(KQ), len(KQ) - sum(KQ)))
