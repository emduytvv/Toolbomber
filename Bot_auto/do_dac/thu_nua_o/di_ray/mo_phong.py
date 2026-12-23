"""GOI 1 "di theo ray": chay mot BOT RAY (nao_pro/ray.py + lai_ray.py) o NGOAI nao, tren dien bien san THAT cua mot tran lo 27. Khong dung game, khong bam gi.
    PY -I mo_phong.py SAN.pkl(mo_phong_san.py) DICH.json RA.pkl [--hat 1] [--ngay]        --ngay = phim an ngay (khong tre)
San tung nhip (tuong, thung, bom, lich tia nao du bao duoc LUC DO) = dung cai nao that da thay; tia de cham dinh = tia THAT trong ban ghi. Bom cua bot that = bom ngoai.
Than: khung 8,33 ms, toc theo ban ghi (33,38 px/s x toc), vat can + game keo lan theo SO_DO muc 3 / 4, phim an cham k khung theo phan bo do duoc cua chinh 3 tran (ray_do_troi.py 23/12: 0 khung 39 %, 1: 54, 2: 3, 3: 3,5, 4: 0,5)."""
import sys, os, json, pickle, random, time, bisect, argparse, collections
D = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.abspath(os.path.join(D, "../../../nao_pro"))]; sys.dont_write_bytecode = True
import ray, lai_ray
from ray import COT, HANG, VEC, chong, o_than, o_khung
HEN = os.environ.get("HEN") == "1"                          # tay lai duoc HEN GIO bam phim (LaiRay.co_hen)
KHUNG = 1 / 120.0; TOC = 33.38; TRE = ((0, .39), (1, .54), (2, .03), (3, .035), (4, .005))
ROI = {"cham", "khoan", "day", "ngoai", "dinh", "dinh_luot", "lo_xo", "nem", "bong_dk"}      # viec phai roi duong / viec khac lai: goi 1 chua lam -> dung o nut sach gan nhat, dem giay
TRUOT_NGANG_XUONG, TRUOT_NGANG_LEN, TRUOT_DOC = 1.0, 1e9, 6.0      # px lech de game tu truot sang lan ben khi lan minh bi chan (do 23/12, 20261223_luat_va_vat.md: ngang lech xuong >= 1 truot 550 / 552, lech len 1-14 dung, 15-17 chua biet; doc >= 6 truot 337 / 338)


VAT_LY = ray.LUAT_CU                                       # luat va vat cua "game" trong mo phong; --vat-ly do = bang do tu ban ghi
O_LAU = 0.3                                                # s: o lien mot o qua muc nay thi dem


def dung_o(V):
    """[(t, x, y)] -> (tong giay o lien mot o > 0,3 s, so luot, luot dai nhat); o = o cua diem xep o"""
    tong = luot = dai = 0; dau = None
    for t, x, y in V + [(V[-1][0], -99, -99)]:
        o = (int(x // 40), int((y + 4) // 40))
        if dau is None or o != dau[1] or t - cu > .1:
            if dau is not None and (d := cu - dau[0]) > O_LAU: tong += d; luot += 1; dai = max(dai, d)
            dau = (t, o)
        cu = t
    return round(tong, 2), luot, round(dai, 2)


def phan_doi(LO, VAY=()):
    """[(t, loai, dang de o chay?, lac tai cho?)] tung nhip -> giay cua tung loai: cho = doi khe tia <= 0,3 s; tru = doi lau hon nhung than dang o canh o chay (o lai tren duong toi khi tan tia); vay = doi lau hon, khong giao diem nao cach 60-130 px chay toi duoc ngay (tia vay kin); quanh_dich = toi noi roi, <= 0,3 s chua co viec moi; vo_ly = dung / lac con lai. lac = giay lac tai cho (nam trong cac loai tren)"""
    ra = collections.Counter(); dot = []
    for t, l, c, k in LO + [(LO[-1][0] + 9, None, False, False)]:
        if dot and (l != dot[0][1] or t - dot[-1][0] > .05):
            if len(dot) > 1 or l is None:
                d = dot[-1][0] - dot[0][0] + .0095; loai = ("cho" if d <= .31 else "tru" if sum(z[2] for z in dot) * 2 >= len(dot) else "vay" if any(v and dot[0][0] - .05 <= u <= dot[-1][0] for u, v in VAY) else "vo_ly") if dot[0][1] == "khe" else "quanh_dich" if d <= .33 else "vo_ly"; ra[loai] += d; ra["dot_" + loai] += 1
            dot = []
        if l: dot.append((t, l, c)); ra["lac"] += .0095 * k
    return {k: round(v, 1) for k, v in sorted(ra.items())}


LOI = 25.0                                                 # px | 0 = ban gia cu, khong co luat 25 px


class Than:
    """than nhan vat di theo phim nhu game: dung o tam o khi truoc mat bi chan, lan ben phia lech bi chan thi bi keo ve giua lan, lan minh chan ma lan ben trong thi truot sang"""
    def __init__(s, x, y): s.x, s.y = x, y; s.duoi = set(); s.keo = 0.0
    def bom(s, bom):
        """bom hien duoi chan thi con di ra duoc; roi han roi thi nhu tuong. bom = o co bom luc nay"""
        o = set(o_khung(s.x, s.y)); s.duoi &= o & bom; s.duoi |= {b for b in bom - s.cu if b in o} if hasattr(s, "cu") else o & bom; s.cu = set(bom)
    def di(s, h, q, luoi, bom):
        if h is None or q <= 0: return
        if LOI and s.duoi:                                       # luat 25 px (do 24/12): ngoai LOI qua dang mien ma chay vao thi dung im o vach 25
            for b in s.duoi & set(bom):
                X, Y = b % COT * 40 + 20.0, b // COT * 40 + 20.0; a = (X - s.x) * VEC[h][0] + (Y - s.y) * VEC[h][1]
                if a >= LOI - .01 and abs((X - s.x) * VEC[h][1]) + abs((Y - s.y) * VEC[h][0]) < LOI: q = min(q, max(a - LOI, 0.))
            if q <= 1e-9: s.chan25 = getattr(s, "chan25", 0) + 1; return
        c, r = int(s.x // 40), int(s.y // 40); cx, cy = c * 40 + 20, r * 40 + 20; dc, dr = VEC[h]; e = (s.x - cx) * dc + (s.y - cy) * dr
        chan = lambda a, b: not (0 <= a < COT and 0 <= b < HANG) or luoi[b * COT + a] != "0" or (b * COT + a) in bom and (b * COT + a) not in s.duoi
        if e < 0: d = min(q, -e); s.x += dc * d; s.y += dr * d; q -= d      # chua toi giua o: di tu do
        if q <= 1e-9: return
        le = s.y - cy if h < 2 else s.x - cx; g = 1 if le > 0 else -1; ben = (c, r + g) if h < 2 else (c + g, r); cheo = (ben[0] + dc, ben[1] + dr); de = (s.y + 19 > r * 40 + 40 or s.y + 4 < r * 40) if h < 2 else abs(le) > 4
        if chan(c + dc, r + dr):
            nguong = (TRUOT_NGANG_XUONG if g > 0 else TRUOT_NGANG_LEN) if h < 2 else TRUOT_DOC
            if abs(le) >= nguong and not chan(*ben) and not chan(*cheo):
                if h < 2: s.y += g * q
                else: s.x += g * q
                s.keo += q
            return
        duong = ("phai" if g > 0 else "trai") if h > 1 else "duoi" if g > 0 else None      # vat can nao keo than: theo VAT_LY (bang LUAT cua ray.py; mep tren khong co duong nen luon bi keo)
        keo = lambda o, vt: chan(*o) and not (duong and 0 <= o[0] < COT and 0 <= o[1] < HANG and VAT_LY[duong, {"0": "bom", "1": "tuong", "2": "thung"}[luoi[o[1] * COT + o[0]]]][vt])
        if (de or abs(le) > .5) and (keo(cheo, 1) or keo(ben, 0)):      # khung 40 x 40 khong lan duoc vao o chan du 1 px, lech len hay xuong deu the (luat do 23/12); mat = lech / toc; lan ben phia lech bi chan: tu GIUA O tro di bi keo ve giua lan roi moi di tiep (ban ghi that: x / y doi dung luc toi tam o, Codex soi #3)
            d = min(q, abs(le)); q -= d; s.keo += d
            if h < 2: s.y -= g * d
            else: s.x -= g * d
        s.x += dc * q; s.y += dr * q


# CHỈNH THEO GAME THẬT (23/12 ~17:00, do_dac/thu_nua_o/di_ray/do_khung_game.py: 3 trận lô 27 + 3 trận thử tay lái, 46.900 mẫu, 5.439 lần đổi phím):
#   khung game đều 8,33 ms, nhưng công cụ ĐỌC cách 1 khung (65 %, 4-12 ms) / 2 khung (28 %, 13-23 ms) / 3 khung (7 %) -> một nhịp thân nhảy 2,8 / 5,6 / 8,3 px ở tốc 10
#   đọc xong tới lúc phím gửi đi: 1,4-7,7 ms (giữa 4,1). Phím vào khung game bắt đầu sau đó đủ lâu: kịp khung kế 12 % khi còn < 3 ms, 75 % khi còn 3-6 ms, 94 % khi còn 6-9 ms; ~3 % trễ thêm 2-4 khung
#   -> khung đi theo phím cũ sau khi bấm: 0: 48 %, 1: 46, 2: 1,3, 3: 1,6, 4: 0,4
CP_MS = ((0.0, .5), (.05, 1.4), (.25, 3.3), (.5, 4.1), (.75, 5.1), (.9, 6.2), (.97, 7.7), (1.0, 11.0))
AN_MS = ((0.0, 0.0), (.12, 1.5), (.45, 3.0), (.75, 4.5), (.92, 7.5), (.967, 9.0), (.98, 17.0), (.996, 28.0), (1.0, 36.0))
HAN_HEN = 0.006                                           # s
DUNG_MS = (39.0, 46.0)                                     # đang đứng yên bấm lại: game khựng chừng này (SO_DO mục 3)


def so_khung(dt):
    """số khung game giữa hai lần đọc cách nhau dt giây"""
    ms = 1000 * dt; return 1 if ms < 13 else 2 if ms < 23.5 else 3 if ms < 31 else int(round(ms / 8.33))


def _bang(B, u):
    for (a, x), (b, y) in zip(B, B[1:]):
        if u <= b: return x + (y - x) * (u - a) / (b - a)
    return B[-1][1]


class Phim:
    """phím gửi -> hướng game đang nhận, theo mô hình đo ở trên. bam(h, t): quyết ở nhịp đọc lúc t; khung(t): hướng của khung game bắt đầu lúc t"""
    def __init__(s, rd, h=None, ngay=False, co_hen=False): s.co_hen = co_hen; s.rd, s.h, s.ngay = rd, h, ngay; s.doi = []; s.cuoi = h
    def _gui(s, h, gui):
        """gửi phím h lúc `gui` -> vào hàng: (giờ ăn, phím, giờ gửi)"""
        a = gui + (0.0 if s.ngay else (s.rd.uniform(*DUNG_MS) if s.h is None and s.cuoi is None else _bang(AN_MS, s.rd.random())) / 1000)
        if s.doi: a = max(a, s.doi[-1][0] + 1e-6)              # phím sau không ăn trước phím trước
        s.doi.append((a, h, gui)); s.cuoi = h
    def bam(s, h, t): s._gui(h, t + (0.0 if s.ngay else _bang(CP_MS, s.rd.random()) / 1000))
    def hen(s, L, t):
        """L = LaiRay.hen: [(phím, giây kể từ lúc đọc t)]"""
        for h, g in L: s._gui(h, t + g + s.rd.uniform(0.0, .0006))
    def nhip(s, t, giu):
        """đầu nhịp đọc lúc t: phím hẹn đến hạn trong 6 ms nữa coi như đã bấm, còn lại bỏ -> phím đang giữ"""
        s.doi = [z for z in s.doi if z[2] <= t + HAN_HEN]
        s.cuoi = s.doi[-1][1] if s.doi else s.h; return s.cuoi if s.co_hen else giu
    def khung(s, t):
        while s.doi and s.doi[0][0] <= t + 1e-9: s.h = s.doi.pop(0)[1]
        return s.h


def cac_khung(t0, t1):
    """giờ bắt đầu từng khung game giữa hai lần đọc t0 -> t1 (đọc thấy kết quả của khung cuối ngay lúc t1)"""
    k = so_khung(t1 - t0); return [t1 - KHUNG * (k - 1 - j) for j in range(k)]


def lich_bom(n, kh):
    """lich nguy tinh tu bom dang thay (no 2,975 s sau khi hien, no lay; bien nhu San: som hon 0,116 s) + tia dang chay, gop voi lich san co. Tam lay 8 (khong biet thi rong)"""
    now = n["now"]; luoi = n["luoi"]; ra = [[tuple(z) for z in k] for k in kh]
    def phu(o):
        L = [(o, 0)]
        for dc, dr in VEC:
            for k in range(1, 9):
                c, r = o % COT + dc * k, o // COT + dr * k
                if not (0 <= c < COT and 0 <= r < HANG) or luoi[r * COT + c] != "0": break
                L.append((r * COT + c, k))
        return L
    no = {b[1]: now + max(2.975 - b[2], 0.0) for b in n["bom"]}; P = {o: phu(o) for o in no}
    for o in sorted(no, key=no.get):
        for q, _ in P[o]:
            if q in no: no[q] = min(no[q], no[o])
    for o, t in no.items():
        for q, k in P[o]: ra[q].append((t - .116, t + .033 * k + .79))
    for q in n["tia"]: ra[q].append((now - .1, now + .3))
    return tuple(tuple(ray._gop(k)) for k in ra)


def don_minh(S):
    """cac dot tia BAT NGO do CHINH bot that gay ra (Dinh, Bong dieu khien: bam la no ngay): [(gio biet, o, tu, toi)]. Bot ray khong tu bam nen o che do thuong no khong the biet; --biet = cho biet truoc 0,4 s nhu dang tu lam"""
    N = S["N"]; tn = [n["t"] for n in N]; ra = []; dang = {}
    for i, n in enumerate(N):
        for q in n["tia"]:
            if q in dang: dang[q][1] = n["t"]; continue
            k = max(bisect.bisect_left(tn, n["t"] - .12), 0); dang[q] = z = [n["t"], n["t"]]
            if not any(a <= n["t"] <= b for a, b in N[k]["khoang"][q]): ra.append((n["t"] - .4, q, z))
        for q in [q for q in dang if q not in n["tia"]]: del dang[q]
    return [(a, q, z[0] - .116, z[1] + .05) for a, q, z in ra]


def chay(S, dich, hat=1, ngay=False, den=None, biet=False, cu=False):
    """-> dict(V=[(t, gio, x, y, chi so nhip)], F=[(t, S px2)] tung khung, ...). cu = mo hinh phim cu (khung 8,33 ms dem tu dau tran + bang TRE), chi de so voi so cu"""
    N = S["N"]; rd = random.Random(hat); th = ray.TheoRay(); la = lai_ray.LaiRay(True) if HEN else lai_ray.LaiRay(); i0 = next(i for i, n in enumerate(N) if n["song"] and n["gio"] < 179.5); n = N[i0]; B = Than(n["x"], n["y"]); giu = None; hl = None; doi = []
    tg = [d[0] for d in dich]; V = []; ca = []; TG = []; bo = collections.Counter(); hut = collections.Counter(); ly = []; lon = 0.0; tk = n["t"]; dinh = None; tuyen_ghi = []; keo = [];
    PH = Phim(random.Random(hat + 1000), None, ngay, HEN); DM = don_minh(S) if biet else []; DOI = collections.Counter(); LO = []; VAY = []; khe = tk; vay = None; RE = []; re_ = truc_cu = None; DUNG = []; dung = 0
    def do_tre():
        if ngay: return 0
        u = rd.random()
        for k, p in TRE:
            u -= p
            if u < 0: return k
        return 0
    for i in range(i0, len(N)):
        n = N[i]
        if i == i0 or n["now"] != N[i - 1]["now"]: t_now = n["t"]
        if n["gio"] >= 179.5 or den and n["gio"] > den or n["t"] - t_now > .15: break      # dong ho tran dung (het tran): lich tia khong con chay nua, cham tiep la sai
        ds = []
        if not cu: ds = cac_khung(N[i - 1]["t"], n["t"]) if i > i0 else []
        else:
            while tk + KHUNG * (len(ds) + 1) <= n["t"]: ds.append(tk + KHUNG * (len(ds) + 1))
        for tk in ds:                                                           # cac khung giua hai nhip: than di, cham tia that
            m = N[max(i - 1, i0)]; bom = {b[1] for b in m["bom"]}; B.bom(bom)
            if not cu: hl = PH.khung(tk)
            while doi and doi[0][0] <= 0: hl = doi.pop(0)[1]
            for z in doi: z[0] -= 1
            kc = B.keo; B.di(hl, TOC * max(m["toc"], 1) * KHUNG, m["luoi"], bom); s = chong(B.x, B.y, set(m["tia"]))
            if B.keo > kc: keo.append((tk, B.keo - kc, s, th.ly))
            lon = max(lon, s)
            if s >= ray.NGUONG:
                if dinh is None or tk - dinh["den"] > .1: dinh = dict(gio=round(m["gio"] + tk - m["t"], 3), t=tk, x=round(B.x, 1), y=round(B.y, 1), ly=th.ly, px2=s, den=tk, khung=0, viec=m["viec"], o_chay=[o for o in o_than(B.x, B.y) if o in m["tia"]], phim=hl); ca.append(dinh)
                dinh["den"] = tk; dinh["khung"] += 1; dinh["px2"] = max(dinh["px2"], s)
        B.bom({b[1] for b in n["bom"]}); j = min(max(bisect.bisect_right(tg, n["t"] + 1e-6) - 1, 0), len(dich) - 1); viec, o = dich[j][2], dich[j][3]; dt = min(n["t"] - N[i - 1]["t"], .1) if i > i0 else 0
        if not n["song"]: viec, o = "nhot_that", None
        if viec in ROI or o is None or o < 0: bo[str(viec)] += dt; o = None
        a = time.perf_counter(); b = set(n["bong"]) | set(n["cho"]); ot = set(o_than(B.x, B.y)); de = set(o_khung(B.x, B.y))
        kh = n["khoang"]
        if n["khien"]: kh = lich_bom(n, kh)                                      # bot that dang co khien / bat tu thi nao no BO QUA tia se tat truoc khi het khien: bot ray khong co khien do -> tu tinh lich tu bom + tia dang thay
        if DM and (dm := [z for z in DM if z[0] <= n["t"] < z[3]]):
            kh = [list(map(tuple, k)) for k in kh]
            for _, q, u, w in dm: kh[q].append((u, w))
            kh = [ray._gop(k) for k in kh]
        M = ray.Mang(n["di"], b, kh, n["now"], TOC * max(n["toc"], 1), (de & b) | {q for q in ot if not n["di"][q] and n["luoi"][q] == "0"}, n["luoi"])      # mien: bom khung 40 dang de (chua roi han), mon hai duoi chan
        if HEN: giu = PH.nhip(n["t"], giu)
        dc = la.doi; lc = getattr(la, "s_lac", 0.0); t = th.nhip(M, B.x, B.y, giu, o); h = la.nhip(t, B.x, B.y, giu, n["now"], M.v); TG.append(time.perf_counter() - a)
        if th.hut: hut[th.hut] += 1
        if h is None: DOI["nha_het"] += dt; DOI["nha_" + th.ly] += dt
        if la.doi > dc:                                                         # dang DOI: vi DICH (khong co dich, khong toi duoc, hoac chay thang toi luc nay thi dich dang chay) hay doi THAT tren duong
            dn = M.nut_dich(o) if o is not None else []; gia = not dn or bool(th.hut)
            if not gia: q = min(dn, key=lambda q: abs(ray.VT[q][0] - B.x) + abs(ray.VT[q][1] - B.y)); den_ = n["now"] + (abs(ray.VT[q][0] - B.x) + abs(ray.VT[q][1] - B.y)) / M.v; gia = all(any(u <= den_ <= w for u, w in M.nguy(q, 1)) for q in dn)
            DOI["gia" if gia else "that"] += dt
        LO.append((n["t"], "dich" if th.ly in ("dung", "quanh_dich") else "khe" if la.doi > dc or h is None else None, any(any(u <= n["now"] <= w for u, w in kh[q]) for q in ot), getattr(la, "s_lac", 0.0) > lc))
        if LO[-1][1] != "khe": khe = n["t"]; vay = None
        elif vay is None and n["t"] - khe > O_LAU:                              # doi qua 0,3 s: co giao diem nao cach >= 60 px chay toi duoc NGAY ma khong phai doi khong? khong co = bi tia vay
            xa = [g for g in range(ray._G, ray.TONG) if 60 <= abs(ray.VT[g][0] - B.x) + abs(ray.VT[g][1] - B.y) <= 130 and M.co(g) == 1]; z = M.tim(xa, B.x, B.y, giu, bac=1, quay=True, can_sach=False) if xa else None
            vay = z is None or z.cho > n["now"] + .012 or any(p.roi < 1e17 and p.roi > p.den + .012 for p in z.d); VAY.append((khe, vay))
        # SAI SO SAU RE: vua re sang doan truc khac, 5-8 khung sau (chua kip nhich sua) than lech vach bao nhieu px (duong doc: vach gan nhat trong hai vach ben ke)
        dk = t.d[t.k] if t is not None and t.k < len(t.d) else None; tren = dk is not None and dk.h is not None and (dk.n >= ray._G or ray._N <= dk.n < ray._G and dk.h < 2 or ray._D <= dk.n < ray._N and dk.h > 1)
        if not tren: re_ = None
        elif re_ is None or re_[1] != dk.h // 2: re_ = [n["t"], dk.h // 2, truc_cu is not None and truc_cu != dk.h // 2]
        elif re_[2] and n["t"] - re_[0] >= .036: re_[2] = False; RE.append((re_[1], B.y - dk.y if dk.h < 2 else min((B.x - 40 * round(B.x / 40) - e for e in (3, -3)), key=abs)))
        if dk is not None and dk.h is not None: truc_cu = dk.h // 2
        if h is None and not dung: dung = n["t"]
        elif h is not None and dung: DUNG.append(n["t"] - dung); dung = 0
        if h != giu:
            k = 5 if giu is None and hl is None and not ngay else do_tre(); giu = h      # dang DUNG YEN (phim da nha han) ma bam lai: khung 39-46 ms (SO_DO muc 3) = 5 khung
            if cu: doi = [z for z in doi if z[0] < k]; doi.append([k, h])
            else: PH.bam(h, n["t"])
        if HEN and la.hen: PH.hen(la.hen, n["t"])
        V.append((n["t"], n["gio"], B.x, B.y, i)); ly.append((th.ly, h, o, viec, th.hut, t.bac if t else None, t.lui if t else None, la.lui, la.doi > dc, getattr(la, "ly_dung", None), t.phai_doi(M.now) if t and hasattr(t, "phai_doi") else None)); nut = tuple(p.n for p in t.d) if t else ()
        tuyen_ghi.append(tuyen_ghi[-1] if tuyen_ghi and tuyen_ghi[-1][0] == nut and tuyen_ghi[-1][1] == (t.k if t else 0) else (nut, t.k if t else 0))
    return dict(tran=S["tran"], hat=hat, ngay=ngay, V=V, ca=ca, lon=lon, TG=TG, bo=dict(bo), hut=dict(hut), ly=ly, dem=dict(th.dem), tuyen=tuyen_ghi, keo=B.keo, keo_l=keo, nhich=la.n_nhich, doi=la.doi, song=getattr(la, "n_song", 0), RE=RE, DUNG=DUNG, LO=LO, phan=phan_doi(LO, VAY), DOI={k: round(v, 2) for k, v in DOI.items()}, o_lau=dung_o([(v[0], v[2], v[3]) for v in V if N[v[4]]["song"]]), o_lau_that=dung_o([(v[0], N[v[4]]["x"], N[v[4]]["y"]) for v in V if N[v[4]]["song"]]))


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("san"); ap.add_argument("dich"); ap.add_argument("ra"); ap.add_argument("--hat", type=int, default=1); ap.add_argument("--ngay", action="store_true"); ap.add_argument("--biet", action="store_true"); ap.add_argument("--cu", action="store_true"); ap.add_argument("--den", type=float); ap.add_argument("--luat", choices=("cu", "do")); ap.add_argument("--vat-ly", choices=("cu", "do")); a = ap.parse_args()
    global VAT_LY; B_ = {"cu": ray.LUAT_CU, "do": getattr(ray, "LUAT_DO", ray.LUAT_CU)}      # --luat = bang bot ray dung; --vat-ly = bang "game" mo phong dung
    if a.luat: ray.dat_luat(B_[a.luat])
    if a.vat_ly: VAT_LY = B_[a.vat_ly]
    S = pickle.load(open(a.san, "rb")); import gc; gc.collect(); gc.freeze(); gc.disable()      # bot that cung tat gom rac trong tran (nao/choi.py:193); khong tat thi vai nhip bi cong 6-15 ms khong phai cua ray
    r = chay(S, json.load(open(a.dich)), a.hat, a.ngay, a.den, a.biet, a.cu); pickle.dump(r, open(a.ra, "wb")); T = sorted(r["TG"]); q = lambda p: 1000 * T[min(int(len(T) * p), len(T) - 1)]
    print(r["tran"], "hat", a.hat, "NGAY" if a.ngay else "BIET" if a.biet else "tre", "| nhip", len(T), "| chong lon nhat %.0f" % r["lon"], "| ca >= 316:", len(r["ca"]), "| ms p50 %.2f p90 %.2f p99 %.2f max %.1f" % (q(.5), q(.9), q(.99), q(1)), "| bo", {k: round(v, 1) for k, v in r["bo"].items()}, "| hut", r["hut"], "| ly", r["dem"], "| game keo %.0f px" % r["keo"], "| doi %.1f s" % r["doi"], r["DOI"], "| phan", r["phan"], "| sua song", r["song"], "| o lau", r["o_lau"], "that", r["o_lau_that"], "| nhich", r["nhich"])
    for c in r["ca"]: print("   CA", {k: (round(v, 3) if isinstance(v, float) else v) for k, v in c.items()})


if __name__ == "__main__": main()
