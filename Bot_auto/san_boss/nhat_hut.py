"""ĐI NHẶT VÀNG BẰNG PET HÚT (Pet054, người dùng chốt 19/12/2026). Đo bằng do_hut.py: pet hút mọi món VÀNG (mã 30-35, 96) cách tâm người <= 120 px (3 ô, theo đường thẳng, xuyên khối),
sau 0-0,25 s; KHÔNG hút món farm. Nên không đạp từng ô: đi đường sao cho vòng 3 ô quét được nhiều giá trị nhất.

    duong = duong_hut(di, o, mon, buoc, bo=...)    # di = {ô: (ô kề, ...)}, mon = {ô: giá}, buoc = số ô còn đi kịp -> [ô, ô, ...]
    NhatThuong(luoi, hut=True) trong nhat_thuong.py (map thưởng) và NhatHut ở dưới (5 s sau khi boss gục) dùng chung hàm này.
    python nhat_hut.py                              # mô phỏng map thưởng + lúc boss gục: cách cũ và cách mới
Ô = (cột, hàng). Nick né tính cả đường nick đánh sẽ đi rồi bỏ phần đó ra, nên 2 nick tự chia vùng mà không cần nói chuyện."""
import functools, itertools, math
HUT_PX, HUT_CHAC = 120, 108          # tầm hút đo được; tầm dùng để tính (trừ hao độ trễ hút + lệch tâm ô)
DOI_HUT = 0.7                         # s chờ món đã vào tầm hút biến mất; quá mà còn thì tính lại như món chưa nhặt
GIU = 0.97                           # đường đang đi còn được ngần này phần điểm của đường mới thì đi tiếp
GIAM = 0.985                         # món tới sau 1 bước bị trừ ngần này lần
MEP = 0.0                            # px; > 0: món cách tâm ô đường đi xa hơn MEP (vẫn <= HUT_CHAC) chỉ tính là hút được khi nằm trong tầm của 2 ô LIỀN NHAU trên đường (lướt qua mép tầm thì pet chưa kịp hút)
PET_HUT = ("PET:Pet054", "PET:Pet056", "PET:Pet057")          # 056 (.Marcelina), 057 (.xHL): đo 20/12, 16 / 16 và 18 / 21 món mất khi nick còn cách > 60 px, trung vị 121-123 px, như 054
LECH = LECH_CHAC = (); LECH_MEP = (); LECH_TUI = frozenset((a, b) for a in range(-3, 4) for b in range(-3, 4) if (a * a + b * b) * 1600 <= 100 ** 2)      # LECH_TUI: ô mà đứng giữa thì túi nằm chắc trong tầm hút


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


def duong_qua(di, o, dich, mon, buoc, rong=24, bo=frozenset(), tiep=True):
    """đường NGẮN NHẤT tới chỗ hút được `dich` (trong các đường ngắn nhất chọn đường quét được nhiều nhất) rồi (tiep) đi tiếp như duong_hut. Chùm của duong_hut chỉ giữ đường đang được nhiều điểm nên bỏ sót túi ở xa; [] = không tới được"""
    kc = {p: 0 for p in di if (dich[0] - p[0], dich[1] - p[1]) in LECH}; q = list(kc)
    for p in q:
        if p == o: break
        for n in di[p]:
            if n not in kc: kc[n] = kc[p] + 1; q.append(n)
    if o not in kc or kc[o] > buoc: return []
    d = duong_hut({p: tuple(n for n in di[p] if kc.get(n, 99) == k - 1) for p, k in kc.items()}, o, mon, kc[o], rong, bo) if kc[o] else [o]
    if not d or kc[d[-1]]: return []
    sau = duong_hut(di, d[-1], mon, buoc - kc[o], rong, bo | quet(d)) if tiep and buoc > kc[o] else []
    return d + sau[1:]


def buoc_toi_hut(di, o, mon):
    """số ô phải đi từ o tới ô gần nhất hút được món; 99 = không tới được"""
    cu = {o: 0}; q = [o]
    for p in q:
        if (mon[0] - p[0], mon[1] - p[1]) in LECH: return cu[p]
        for n in di.get(p, ()):
            if n not in cu: cu[n] = cu[p] + 1; q.append(n)
    return 99


class ChiaTui:
    """CHIA 3 TÚI ĐỎ RƠI LÚC BOSS GỤC: 2 túi là RƯƠNG HERO, mỗi người chỉ lấy được 1 (túi thứ hai: đứng ngay trên cũng không ăn), túi còn lại là 500 vàng. 3 túi cùng mã 35, nhìn không phân biệt được.
    Đo 151 trận 19/12 (cày vàng): 76 trận bỏ lại 1 túi, 57 trận trong đó là 1 nick ăn 2 túi rồi đứng lên túi thứ ba không được, còn nick kia không tới. Nên: nick chưa có túi nào được giữ riêng 1 túi;
    nick đã ăn 2 túi (chắc chắn có Rương), hoặc đứng trong tầm 0,45 s mà không ăn, thì nhường hẳn túi còn lại. 2 tiến trình cùng tính từ một bộ nhớ nên ra cùng phép chia."""
    GIU_TAM, TU_CHOI, TAM_MAT = 100, 0.45, 135        # px coi như chắc trong tầm hút; s trong tầm mà không ăn = bị từ chối (ăn được thì mất sau <= 0,35 s); px: túi mất mà nick gần nhất trong ngần này là nick đó ăn

    def __init__(self): self.co = [0, 0]; self.hong = (set(), set()); self.vao = {}; self.cu = set(); self.biet = set()

    def chia(self, tui, vt, now, di, o_v, con, tat=()):
        """tui = ô các túi lúc gục còn trên sàn; vt = [(x, y) nick ĐÁNH, (x, y) nick kia], None = không nhặt được (gục, bị nhốt); di = {ô: ô kề}; o_v = ô / giây; con = giây còn lại; tat = mọi túi đã rơi lúc gục, kể cả cái đã mất trước lần gọi đầu
        -> (túi nick đánh nên lấy, túi nick kia nên lấy); 1 túi có thể nằm ở cả hai"""
        kc = lambda m, k: math.hypot(m[0] * 40 + 20 - vt[k][0], m[1] * 40 + 20 - vt[k][1]) if vt[k] else 1e9
        self.cu |= set(tat) - self.biet; self.biet |= set(tat)
        for m in self.cu - set(tui):
            k = min((0, 1), key=lambda k: kc(m, k))
            if kc(m, k) <= self.TAM_MAT: self.co[k] += 1
        self.cu = set(tui)
        for m in tui:
            for k in (0, 1):
                if kc(m, k) > self.GIU_TAM: self.vao.pop((m, k), None)
                elif now - self.vao.setdefault((m, k), now) > self.TU_CHOI: self.hong[k].add(m)
        duoc = [{m for m in tui if vt[k] and self.co[k] < 2 and m not in self.hong[k]} for k in (0, 1)]
        o = [vt[k] and (int(vt[k][0] // 40), int(vt[k][1] // 40)) for k in (0, 1)]; b = [{m: buoc_toi_hut(di, o[k], m) for m in duoc[k]} for k in (0, 1)]
        kip = [{m for m in duoc[k] if b[k][m] / o_v <= con} for k in (0, 1)]; ra = [set(duoc[0]), set(duoc[1])]
        for k in (1, 0):                                 # nick chưa có túi nào: giữ riêng cho nó túi mà nick kia phải đi xa hơn nó nhiều nhất
            if self.co[k] or self.hong[k] or not kip[k] or not vt[1 - k]: continue
            ds = kip[k] & ra[k]
            if not ds or len(tui) == 1 and not self.co[1 - k] and b[1 - k].get(next(iter(ds)), 99) < b[k][next(iter(ds))]: continue
            ra[1 - k].discard(min(ds, key=lambda m: (b[k][m] - b[1 - k].get(m, 99), b[k][m], m)))
        return frozenset(ra[0]), frozenset(ra[1])


class ChiaNhieu:
    """CHIA TÚI ĐỎ LÚC GỤC CHO 3 NICK TRỞ LÊN: mỗi nick CHƯA có Rương được giao đúng 1 túi sao cho nhiều nick kịp nhất, rồi tổng số ô phải đi ít nhất. 2 nick vẫn dùng ChiaTui.
    3 nick: rơi 4 túi = 3 Rương + 1 túi thường (2 trận đầu 20/12 02:00; 2 nick: 3 túi = 2 Rương + 1).
    Mọi tiến trình cùng tính từ một bộ nhớ, không có trí nhớ về lần chia trước nên lệch nhau vài ms cũng tự khớp lại. tam = px ăn được món của từng nick: CHAC_HUT nếu mang pet hút, CHAC_CHAM nếu không (phải chạm)."""
    TU_CHOI, CHAC_HUT, CHAC_CHAM, DU_MAT = 0.45, 100, 14, 35

    def __init__(self, tam): self.tam = tuple(tam); n = len(self.tam); self.co = [0] * n; self.hong = [set() for _ in range(n)]; self.vao = {}; self.cu = set(); self.biet = set(); self.giao = [None] * n; self.kh = None

    def _buoc(self, trong, m, k):
        """{ô: số ô phải đi tới chỗ ăn được túi m} cho nick k"""
        if self.tam[k] >= self.CHAC_HUT: q = [p for p in trong if (m[0] - p[0], m[1] - p[1]) in LECH_TUI]
        else: q = [m] if m in trong else []
        kc = dict.fromkeys(q, 0)
        for p in q:
            for n in ((p[0] + 1, p[1]), (p[0] - 1, p[1]), (p[0], p[1] + 1), (p[0], p[1] - 1)):
                if n in trong and n not in kc: kc[n] = kc[p] + 1; q.append(n)
        return kc

    def co_ruong(self, k):
        """chắc chắn đã có Rương: ăn 2 túi (chỉ 1 túi là túi thường), hoặc đứng trên túi mà game không cho ăn. Không suy từ số túi đếm được: túi rơi sát chân boss mất ngay nhịp đầu nên hay đếm thiếu 1"""
        return self.co[k] > 1 or bool(self.hong[k])

    def chia(self, tui, vt, now, trong, o_v, con, tat=()):
        """tui, tat như ChiaTui.chia; vt = [(x, y) | None] theo thứ tự nick; o_v = ô / giây (1 số, hoặc riêng từng nick: nick còn Sâm đi túi xa, nick hết Sâm đi túi gần); trong = tập ô đi được -> [túi | None] của từng nick"""
        N = range(len(vt)); o_v = list(o_v) if isinstance(o_v, (list, tuple)) else [o_v] * len(vt); kc = lambda m, k: math.hypot(m[0] * 40 + 20 - vt[k][0], m[1] * 40 + 20 - vt[k][1]) if vt[k] else 1e9
        self.cu |= set(tat) - self.biet; moi = set(tat) - self.biet; self.biet |= moi
        for m in self.cu - set(tui):
            ds = [(self.co_ruong(k), kc(m, k), k) for k in N if kc(m, k) <= self.tam[k] + self.DU_MAT]
            if ds: self.co[min(ds)[2]] += 1
        self.cu = set(tui)
        for m in tui:
            for k in N:
                if kc(m, k) > self.tam[k]: self.vao.pop((m, k), None)
                elif now - self.vao.setdefault((m, k), now) > self.TU_CHOI: self.hong[k].add(m)
        o = [v and (int(v[0] // 40), int(v[1] // 40)) for v in vt]; trong = frozenset(trong) | {p for p in o if p}; ban = {}; b = {}; kh = (tuple(tui), tuple(o), trong, tuple(self.co), sum(map(len, self.hong)), int(con * 4), len(self.biet), tuple(o_v))
        if kh == self.kh: return self.giao                 # chưa ai sang ô khác, chưa túi nào mất: như nhịp trước
        self.kh = kh
        for m in tui:
            for k in N:
                if not vt[k] or m in self.hong[k]: continue
                z = (m, self.tam[k] >= self.CHAC_HUT); ban[z] = ban.get(z) or self._buoc(trong, m, k); x = ban[z].get(o[k], 99)
                if x < 99: b[k, m] = x
        can = [k for k in N if vt[k] and not self.co_ruong(k)]; tui = sorted(tui); tot = None; ds = tui + [None] * len(can)
        for p in set(itertools.permutations(ds, len(can))) if len(can) <= 4 and len(tui) <= 5 else ():
            if any(m and (k, m) not in b for k, m in zip(can, p)): continue
            kip = [(k, m) for k, m in zip(can, p) if m and b[k, m] / o_v[k] <= con]; co = [(k, m) for k, m in zip(can, p) if m]
            z = (-sum(not self.co[k] for k, _ in kip), -len(kip), -len(co), round(sum(b[k, m] / o_v[k] for k, m in co), 3), tuple(m or (99, 99) for m in p))
            if tot is None or z < tot[0]: tot = (z, p)
        ra = [None] * len(vt)
        for k, m in zip(can, tot[1] if tot else ()): ra[k] = m
        for m in tui:                                    # túi thừa (500 vàng, hoặc tính nhầm nick đã có Rương): nick rảnh gần nhất
            if m in ra: continue
            k = min((k for k in N if ra[k] is None and (k, m) in b and b[k, m] / o_v[k] <= con), key=lambda k: (b[k, m], k), default=None)
            if k is not None: ra[k] = m
        for k in can:                                    # chưa chắc có Rương mà hết phần: túi còn lại cứ cùng chạy tới, ai thiếu thì ăn được (015234: lần lượt từng nick thử thì hết giờ). Chừa túi của nick chưa có túi nào
            if ra[k] is None: ra[k] = min((m for m in tui if (k, m) in b and b[k, m] / o_v[k] <= con and not any(ra[j] == m and not self.co[j] for j in N)), key=lambda m: (b[k, m], m), default=None)
        self.giao = ra; return ra


class DiHut:
    """giữ đường đang đi của 1 nick: cho(o, mon, buoc, ban, truoc) -> đường [ô...]; chỉ tính lại khi sang ô khác hoặc món trên đường đã mất"""
    bo_lan = 0                                           # > 0: vào tầm ngần này lượt mà món vẫn còn thì thôi trông vào pet (map thưởng: nhat_thuong.py đi đạp)
    def __init__(self, di, rong=24): self.di, self.rong = di, rong; self.kh = None; self.d = []; self.gan = {}; self.bo = set(); self.hut_tu = {}; self.lan = {}

    def cho(self, o, mon, buoc, now, ban=None, truoc=True, mon_ban=None, rieng=frozenset(), hen=None, tru=None, khoa=None, giup=True):
        """mon_ban: món nick kia nhặt được (None = như mon); rieng: món CỦA MÌNH, nick kia có đi ngang cũng không nhường (Rương Hero mỗi người 1 cái);
        hen = (ô nick không đánh, túi chỉ nó lấy được): chắc chắn nó chạy tới đó, món quanh đường ấy nick đánh khỏi lo; nhiều nick phụ: danh sách các cặp đó;
        tru = hàm trả tập món các nick được ƯU TIÊN vàng sắp quét tới (chỉ gọi khi tính lại đường; khoa = dấu để biết phải tính lại), giup = False: hết phần mình thì đứng yên, không giành"""
        hen = hen if isinstance(hen, list) else [hen] if hen else []
        for m in list(self.gan):
            if m not in mon: self.gan.pop(m)
        for a, b in LECH:                                # nằm trong tầm 1 s mà không mất: không hút được, bỏ
            m = (o[0] + a, o[1] + b)
            if m in mon and now - self.gan.setdefault(m, now) > 1.0: self.bo.add(m)
        for m in list(self.gan):
            if (m[0] - o[0], m[1] - o[1]) not in LECH: self.gan.pop(m)
        for a, b in LECH_CHAC:                           # vào tầm hút là coi như đã nhặt: món biến mất TRỄ 0,05-0,35 s, không trừ thì vừa sang ô kế đã thấy "còn món" ở ô cũ nên quay lại, giật ở ranh 2 ô
            m = (o[0] + a, o[1] + b)                     # tới 4 s liền (lô 7-8: sót 9-13 món mỗi trận)
            if m in mon and now - self.hut_tu.get(m, -9.0) > DOI_HUT + 1.0:
                self.hut_tu[m] = now; self.lan[m] = self.lan.get(m, 0) + 1
                if self.bo_lan and self.lan[m] >= self.bo_lan: self.bo.add(m)      # quay lại lần nữa mà nó vẫn còn: pet không hút món này
        mon = {m: g for m, g in mon.items() if not 0 <= now - self.hut_tu.get(m, -9.0) < DOI_HUT}
        kh = (o, ban if not truoc else None, len(mon), len(self.bo), rieng, tuple(z[1] for z in hen), khoa, giup)
        if kh != self.kh:
            self.kh = kh; co_hen = frozenset().union(*(quet(duong_qua(self.di, a, b, mon, int(buoc), self.rong, self.bo, False)) - {b} for a, b in hen))
            phan = quet(duong_hut(self.di, ban, mon if mon_ban is None else mon_ban, buoc, self.rong, self.bo | co_hen)) - rieng if ban and not truoc else co_hen - rieng; phan = tru() - rieng if tru else phan; bo = frozenset(self.bo)
            moi = duong_hut(self.di, o, mon, buoc, self.rong, bo | phan) or (duong_hut(self.di, o, mon, buoc, self.rong, bo) if phan and giup else []); cu = self.d[self.d.index(o):] if o in self.d else []
            for r in (rieng - quet(moi) if rieng else ()):                               # túi của riêng mình ở xa
                z = duong_qua(self.di, o, r, mon, int(buoc), self.rong, bo | phan - {r})
                if z and self.gia_duong(z, mon, bo | phan) > self.gia_duong(moi, mon, bo | phan) * 1.001: moi = z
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
