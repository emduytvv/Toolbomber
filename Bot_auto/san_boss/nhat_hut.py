"""ĐI NHẶT VÀNG BẰNG PET HÚT (Pet054, người dùng chốt 19/12/2026). Đo bằng do_hut.py: pet hút mọi món VÀNG (mã 30-35, 96) cách tâm người <= 120 px (3 ô, theo đường thẳng, xuyên khối),
sau 0-0,25 s; KHÔNG hút món farm. Nên không đạp từng ô: đi đường sao cho vòng 3 ô quét được nhiều giá trị nhất.

    duong = duong_hut(di, o, mon, buoc, bo=...)    # di = {ô: (ô kề, ...)}, mon = {ô: giá}, buoc = số ô còn đi kịp -> [ô, ô, ...]
    NhatThuong(luoi, hut=True) trong nhat_thuong.py (map thưởng) và NhatHut ở dưới (5 s sau khi boss gục) dùng chung hàm này.
    python nhat_hut.py                              # mô phỏng map thưởng + lúc boss gục: cách cũ và cách mới
Ô = (cột, hàng). Nick né tính cả đường nick đánh sẽ đi rồi bỏ phần đó ra, nên 2 nick tự chia vùng mà không cần nói chuyện."""
import functools
HUT_PX, HUT_CHAC = 120, 108          # tầm hút đo được; tầm dùng để tính (trừ hao độ trễ hút + lệch tâm ô)
DOI_HUT = 0.7                         # s chờ món đã vào tầm hút biến mất; quá mà còn thì tính lại như món chưa nhặt
GIU = 0.97                           # đường đang đi còn được ngần này phần điểm của đường mới thì đi tiếp
GIAM = 0.985                         # món tới sau 1 bước bị trừ ngần này lần
MEP = 0.0                            # px; > 0: món cách tâm ô đường đi xa hơn MEP (vẫn <= HUT_CHAC) chỉ tính là hút được khi nằm trong tầm của 2 ô LIỀN NHAU trên đường (lướt qua mép tầm thì pet chưa kịp hút)
PET_HUT = ("PET:Pet054",)
LECH = LECH_CHAC = (); LECH_MEP = ()


def dat_tam(chac=None, mep=None):
    """đặt lại tầm tính (thu_duong.py thử tham số): LECH = mọi độ lệch ô trong tầm; LECH_CHAC = phần hút chắc; LECH_MEP = phần mép"""
    global HUT_CHAC, MEP, LECH, LECH_CHAC, LECH_MEP
    HUT_CHAC = HUT_CHAC if chac is None else chac; MEP = MEP if mep is None else mep
    LECH = tuple((a, b) for a in range(-3, 4) for b in range(-3, 4) if (a * a + b * b) * 1600 <= HUT_CHAC ** 2)
    LECH_MEP = tuple(z for z in LECH if MEP > 0 and (z[0] ** 2 + z[1] ** 2) * 1600 > MEP ** 2); LECH_CHAC = tuple(z for z in LECH if z not in LECH_MEP)


dat_tam()


def duong_hut(di, o, mon, buoc, rong=24, bo=frozenset(), giam=None):
    """chùm: mỗi bước giữ `rong` đường tốt nhất. Điểm = tổng giá món quét được, món tới sau bị trừ dần (giam ^ bước)"""
    ds = [m for m in mon if m not in bo]; giam = GIAM if giam is None else giam
    if not ds or o not in di: return []
    chi = {m: k for k, m in enumerate(ds)}; lop = {}
    for m in ds: lop[mon[m]] = lop.get(mon[m], 0) | 1 << chi[m]
    lop = tuple(lop.items())

    @functools.lru_cache(None)
    def phu(p): return sum(1 << chi[(p[0] + a, p[1] + b)] for a, b in LECH if (p[0] + a, p[1] + b) in chi)

    @functools.lru_cache(None)
    def chac(p): return sum(1 << chi[(p[0] + a, p[1] + b)] for a, b in LECH_CHAC if (p[0] + a, p[1] + b) in chi)

    @functools.lru_cache(None)
    def gia(x): return sum(g * bin(x & l).count("1") for g, l in lop)
    m0 = phu(o); tia = [(gia(m0), m0, o, None, None)]; tot = tia[0]; het = (1 << len(ds)) - 1; h = 1.0; xa = None
    for _ in range(max(1, int(buoc))):
        h *= giam; moi = {}
        for z in tia:
            d, x, p, _c, _t = z
            for n in di[p]:
                y = (phu(n) if not LECH_MEP else chac(n) | phu(n) & phu(p)) & ~x; k = (n, x | y); e = d + h * gia(y) if y else d
                if k not in moi or e > moi[k][0]: moi[k] = (e, x | y, n, z, None)
        if not moi: break
        tia = sorted(moi.values(), key=lambda z: -z[0])[:rong]
        if tia[0][0] > tot[0] + 1e-9: tot = tia[0]
        if tot[1] == het: break
    if tot[3] is None:                                   # quanh đây không còn gì trong tầm tìm: đi tới ô gần nhất hút được món
        cha = {o: None}; q = [o]
        for p in q:
            if phu(p) & ~m0: tot = p; break
            for n in di[p]:
                if n not in cha: cha[n] = p; q.append(n)
        else: return []
        d = []; p = tot
        while p is not None: d.append(p); p = cha[p]
        return d[::-1]
    d = []; z = tot
    while z is not None: d.append(z[2]); z = z[3]
    return d[::-1]


def quet(d): return frozenset((p[0] + a, p[1] + b) for p in d for a, b in LECH)


class DiHut:
    """giữ đường đang đi của 1 nick: cho(o, mon, buoc, ban, truoc) -> đường [ô...]; chỉ tính lại khi sang ô khác hoặc món trên đường đã mất"""
    def __init__(self, di, rong=24): self.di, self.rong = di, rong; self.kh = None; self.d = []; self.gan = {}; self.bo = set(); self.hut_tu = {}

    def cho(self, o, mon, buoc, now, ban=None, truoc=True):
        for m in list(self.gan):
            if m not in mon: self.gan.pop(m)
        for a, b in LECH:                                # nằm trong tầm 1 s mà không mất: không hút được, bỏ
            m = (o[0] + a, o[1] + b)
            if m in mon and now - self.gan.setdefault(m, now) > 1.0: self.bo.add(m)
        for m in list(self.gan):
            if (m[0] - o[0], m[1] - o[1]) not in LECH: self.gan.pop(m)
        for a, b in LECH_CHAC:                           # vào tầm hút là coi như đã nhặt: món biến mất TRỄ 0,05-0,35 s, không trừ thì vừa sang ô kế đã thấy "còn món" ở ô cũ nên quay lại, giật ở ranh 2 ô
            m = (o[0] + a, o[1] + b)                     # tới 4 s liền (lô 7-8: sót 9-13 món mỗi trận)
            if m in mon and now - self.hut_tu.get(m, -9.0) > DOI_HUT + 1.0: self.hut_tu[m] = now
        mon = {m: g for m, g in mon.items() if not 0 <= now - self.hut_tu.get(m, -9.0) < DOI_HUT}
        kh = (o, ban if not truoc else None, len(mon), len(self.bo))
        if kh != self.kh:
            self.kh = kh; phan = quet(duong_hut(self.di, ban, mon, buoc, self.rong, self.bo)) if ban and not truoc else frozenset(); bo = frozenset(self.bo)
            moi = duong_hut(self.di, o, mon, buoc, self.rong, bo | phan) or (duong_hut(self.di, o, mon, buoc, self.rong, bo) if phan else []); cu = self.d[self.d.index(o):] if o in self.d else []
            if len(cu) > 1 and all(p in self.di for p in cu) and self.gia_duong(cu[:int(buoc) + 1], mon, bo | phan) >= GIU * self.gia_duong(moi, mon, bo | phan): moi = cu      # 2 đường ngang điểm mà đổi qua lại là đứng tại chỗ (trận 111817: mất ~1 s)
            self.d = moi
        return self.d


    @staticmethod
    def gia_duong(d, mon, bo=frozenset(), giam=None):
        """điểm của 1 đường theo đúng cách chấm của duong_hut"""
        da = set(); t = 0.0; giam = GIAM if giam is None else giam; truoc = None
        for k, p in enumerate(d):
            for a, b in LECH:
                m = (p[0] + a, p[1] + b)
                if m in mon and m not in bo and m not in da and (k == 0 or (a, b) in LECH_CHAC or truoc is not None and (m[0] - truoc[0], m[1] - truoc[1]) in LECH): da.add(m); t += mon[m] * giam ** k
            truoc = p
        return t


def di_tu_luoi(luoi):
    H, C = len(luoi), len(luoi[0]); san = {(c, r) for r in range(H) for c in range(C) if luoi[r][c] == "0"}
    return {(c, r): tuple(x for x in ((c + 1, r), (c - 1, r), (c, r + 1), (c, r - 1)) if x in san) for c, r in san}
