"""TÌM ĐƯỜNG THEO RAY (gói 1, 23/12/2026): bot chạy trên các ĐƯỜNG CỐ ĐỊNH, chỉ rẽ ở giao điểm. Không đọc game, không bấm. CHƯA nối vào não (gói 2 mới nối).

    m = Mang(di, bong, khoang, now, v)            # hoặc Mang.tu_san(san, cho): mạng đường của nhịp này
    r = TheoRay(); t = r.nhip(m, x, y, giu, o_dich)      # tuyến đang theo (Tuyen); r.ly = vừa làm gì. lai_ray.LaiRay đổi tuyến thành phím.

Luật (CHOT.md mục 3, dòng "ĐI THEO ĐƯỜNG NÂNG CAO NHƯ ĐI TRÊN RAY"):
  - Mỗi ô 3 đường: trái, phải (cách kẻ cột 3 px), dưới (điểm xếp ô (x, y + 4) cách kẻ hàng dưới 7,5 px = lệch xuống 8,5). Đường phía nào chỉ có khi ô bên phía đó đi được; giao điểm phải trống cả 4 ô.
  - Rời đường chỉ khi hai bên đều chặn, hoặc rẽ ở giao điểm thiếu ô: cắt qua giữa ô bên cạnh đúng một ô (nút O). Nhặt món, chạm máy, Đinh: việc của gói 2.
  - Đích đổi giữa đoạn: chạy tới giao điểm kế rồi mới theo đích mới. Quay đầu giữa đoạn chỉ khi phía trước hết an toàn / bị chặn.
  - An toàn = tổng diện tích thân trên các ô có tia theo giờ < 316 px² (công thức game). Tia không phải lý do vào giữa ô: nút O chỉ mở theo VẬT CẢN, không bao giờ mở theo tia.
Toạ độ (x, y) = vị trí HÌNH như mọi file não. Nút (c = cột, r = hàng):
  O giữa ô · DT / DP hai đường dọc ở kẻ c | c+1 (DT bên trái kẻ = "đường phải" của ô c; DP bên phải kẻ = "đường trái" của ô c+1) · N đường dưới của ô (c, r) · GT / GP giao điểm của DT / DP với đường dưới hàng r."""
from heapq import heappush, heappop
from itertools import combinations

COT, HANG, NO = 15, 13, 195
INF = float("inf")
NGUONG = 316.0                                             # px²: game tính dính từ đây
CACH, LECH = 3.0, 8.5                                      # px: đường dọc cách kẻ cột; đường ngang lệch xuống so với tâm ô (SO_DO.md mục L)
VEC = ((1, 0), (-1, 0), (0, 1), (0, -1))                   # hướng 0 phải 1 trái 2 xuống 3 lên (như nao/duong.py)
# bậc an toàn, thử lần lượt: (px lệch thêm phải chịu được trên đường dọc, trên đường ngang, giây chừa thêm trước giờ cháy, giây thu bớt biên trước giờ cháy của lịch)
# lịch của San đã chừa sẵn ~0,116 s trước giờ nổ. Bậc 0: đường dọc phía cột cháy (285 px²) bị coi là nguy -> đứng bên xa. Bậc 2 chỉ khi không còn tuyến nào. KHÔNG bậc nào nới ngưỡng 316.
BAC = ((2.5, 1.5, 0.02, 0.0), (0.3, 0.3, 0.01, 0.0), (0.3, 0.3, 0.0, 0.04))
# lúc RẼ thân còn trôi theo phím cũ: (px hụt, px lố) so với đường mới, theo bậc an toàn; quay đầu ở giao điểm thì lố QUA px (đo lô 26 + 27: trôi giữa 2,7, p95 6,6-7,1; bù 1,5 / 2,7)
TROI = ((3.0, 12.0), (3.0, 4.5), (0.0, 1.5)); QUA = (11.0, 10.0, 3.0); T_TROI = 0.07      # s: phải chịu được chỗ lệch đó trong chừng này trước khi nhích sửa xong
TRE_DOI = 0.0285                                           # s: p95 từ lúc đổi phím tới lúc thân thôi đi theo phím cũ
CHO_NGAN = 0.3                                             # s: đợi trên đường quá mức này thì coi như rất đắt (CHOT: nhích chờ tối đa ~0,3 s)
KEO = 0.027                                                # s: khúc cắt game tự kéo thân, có thể lâu hơn tự chạy (25-78 ms so với 51): chừa thêm khi kiểm tia
GIA = {"re": 0.003, "o": 0.010, "doi_huong_dau": 0.002, "quay_dau": 0.020}      # giây cộng vào giá để phân xử khi ngang giờ; không phải giờ thật

# ---------------------------------------------------------------- mạng cố định
_D, _N, _G = NO, NO + 2 * 14 * HANG, NO + 2 * 14 * HANG + COT * 12
TONG = _G + 2 * 14 * 12
def nut_d(c, r, p): return _D + 2 * (r * 14 + c) + p       # p = 0 bên trái kẻ (ô c), 1 bên phải kẻ (ô c + 1)
def nut_n(c, r): return _N + r * COT + c
def nut_g(c, r, p): return _G + 2 * (r * 14 + c) + p
def loai(n): return "O" if n < _D else "D" if n < _N else "N" if n < _G else "G"

VT = [None] * TONG                                         # (x, y)
O4 = [None] * TONG                                         # các ô phải trống
XEP = [0] * TONG                                           # ô của điểm xếp ô (x, y + 4) = ô bom sẽ rơi
KE = [[] for _ in range(TONG)]                             # (hướng, nút kề, dài px, mã khuôn, ô gốc)
CAT = [[] for _ in range(TONG)]                            # CẮT MỘT Ô (B1, bốn ca): (nút kề, các điểm đi qua, dài px, mã khuôn, ô chung Q, giao điểm phải THIẾU ô, hướng đầu, hướng cuối)
_DAY = [[] for _ in range(NO)]                             # nút trên đường của từng ô


def _dien_tich(x, y, c, r):
    a = min(x + 16, c * 40 + 40) - max(x - 16, c * 40); b = min(y + 19, r * 40 + 40) - max(y + 4, r * 40)
    return a * b if a > 0 and b > 0 else 0.0


def chong(x, y, chay):
    """tổng px² thân chồng lên các ô (chỉ số) đang cháy"""
    return sum(_dien_tich(x, y, i % COT, i // COT) for i in chay)


def _tap_nguy(x, y, ex, ey):
    """các bộ ô NHỎ NHẤT (c, r) mà cùng cháy thì thân ở (x ± ex, y ± ey) có chỗ >= 316 px²"""
    c0, c1 = int((x - 16 - ex) // 40), int((x + 16 + ex - 1e-6) // 40); r0, r1 = int((y + 4 - ey) // 40), int((y + 19 + ey - 1e-6) // 40)
    o = [(c, r) for r in range(r0, r1 + 1) for c in range(c0, c1 + 1)]; goc = [(x + a, y + b) for a in {-ex, ex} for b in {-ey, ey}]; S = [{q: _dien_tich(gx, gy, *q) for q in o} for gx, gy in goc]; ra = []
    for k in range(1, len(o) + 1):
        for bo in combinations(o, k):
            if any(set(z) <= set(bo) for z in ra): continue
            if any(sum(s[q] for q in bo) >= NGUONG for s in S): ra.append(bo)
    return ra


def _tap_doan(diem, ex, ey, buoc=1.0):
    """đi thẳng qua các điểm -> {bộ ô: [px đầu, px cuối] trên quãng mà bộ đó làm dính}. ex, ey = lệch NGANG so với đường phải chịu được (dọc theo hướng đi thì không cần)"""
    ra = {}; d0 = 0.0
    for (x0, y0), (x1, y1) in zip(diem, diem[1:]):
        dai = abs(x1 - x0) + abs(y1 - y0); n = max(int(dai / buoc + 0.999), 1); ngang = abs(x1 - x0) > abs(y1 - y0); a, b = (0.0, ey) if ngang else (ex, 0.0)
        for k in range(n + 1):
            for bo in _tap_nguy(x0 + (x1 - x0) * k / n, y0 + (y1 - y0) * k / n, a, b):
                d = d0 + dai * k / n; z = ra.get(bo)
                if z is None: ra[bo] = [d, d]
                else: z[1] = d
        d0 += dai
    return ra


_KHUON = {}                                                # khuôn nguy của từng loại cạnh, tính 1 lần ở ô (5, 5) rồi dời
_KHUON_NUT = {}
_KHUON_TROI = {}                                          # (loại nút, hướng tới, bậc, hướng đi tiếp) -> các bộ ô làm dính khi thân trôi quá / hụt lúc rẽ


def _huong(a, b): return (0 if b[0] > a[0] else 1) if abs(b[0] - a[0]) > abs(b[1] - a[1]) else (2 if b[1] > a[1] else 3)


def _dung():
    def dat(n, x, y, o, day=None):
        VT[n] = (float(x), float(y)); O4[n] = tuple(r * COT + c for c, r in o); XEP[n] = int((y + 4) // 40) * COT + int(x // 40)
        if n >= NO: _DAY[XEP[n]].append(n)
    for r in range(HANG):
        for c in range(COT):
            dat(r * COT + c, c * 40 + 20, r * 40 + 20, [(c, r)])
            if c < 14:
                for p in (0, 1): dat(nut_d(c, r, p), c * 40 + 40 + (CACH if p else -CACH), r * 40 + 20, [(c, r), (c + 1, r)])
            if r < 12: dat(nut_n(c, r), c * 40 + 20, r * 40 + 20 + LECH, [(c, r), (c, r + 1)])
            if c < 14 and r < 12:
                for p in (0, 1): dat(nut_g(c, r, p), c * 40 + 40 + (CACH if p else -CACH), r * 40 + 20 + LECH, [(c, r), (c + 1, r), (c, r + 1), (c + 1, r + 1)])
    def noi(kh, a, b, c, r):
        for k, (n, m) in enumerate(((a, b), (b, a))):
            ma = (kh, k); KE[n].append((_huong(VT[n], VT[m]), m, abs(VT[n][0] - VT[m][0]) + abs(VT[n][1] - VT[m][1]), ma, (c, r)))
            if ma not in _KHUON and 3 <= c <= 10 and 3 <= r <= 8:
                _KHUON[ma] = tuple([(tuple((q[0] - c, q[1] - r) for q in bo), d0, d1) for bo, (d0, d1) in _tap_doan([VT[n], VT[m]], ex, ey).items()] for ex, ey, _, _ in BAC[:2])
    for r in range(HANG):
        for c in range(COT):
            if c < 14:
                noi("d-d", nut_d(c, r, 0), nut_d(c, r, 1), c, r); noi("o-dt", r * COT + c, nut_d(c, r, 0), c, r); noi("dp-o", nut_d(c, r, 1), r * COT + c + 1, c, r)
            if r < 12:
                noi("o-n", r * COT + c, nut_n(c, r), c, r); noi("n-o", nut_n(c, r), (r + 1) * COT + c, c, r)
            if c < 14 and r < 12:
                for p in (0, 1): noi(("d-g", p), nut_d(c, r, p), nut_g(c, r, p), c, r); noi(("g-d", p), nut_g(c, r, p), nut_d(c, r + 1, p), c, r)
                noi("n-g", nut_n(c, r), nut_g(c, r, 0), c, r); noi("g-g", nut_g(c, r, 0), nut_g(c, r, 1), c, r); noi("g-n", nut_g(c, r, 1), nut_n(c + 1, r), c, r)
    for r in range(HANG):
        for c in range(COT):
            for s in (1, -1):
                if not 0 <= (c if s > 0 else c - 1) < 14: continue
                gc = c if s > 0 else c - 1; D = nut_d(gc, r, 0 if s > 0 else 1); cx, cy = c * 40 + 20.0, r * 40 + 20.0; xd = VT[D][0]
                for duoi in (1, 0):
                    gr = r if duoi else r - 1
                    if not 0 <= gr < 12: continue
                    N_ = nut_n(c, gr); di = [(xd, cy), (cx, cy), (cx, cy + LECH)] if duoi else [(xd, cy), (cx, cy), (cx, cy - 40 + LECH)]      # ca 2, 4 cũng cắt ở ĐÚNG tâm ô (cx, cy), không ở cy - 20: bản ghi thật cho thấy game kéo thân về giữa làn ngay tại cy (Codex soi 23/12 #3)
                    for k, (n, m, q) in enumerate(((D, N_, di), (N_, D, di[::-1]))):
                        ma = ("cat", s, duoi, k); CAT[n].append((m, q, sum(abs(a[0] - b[0]) + abs(a[1] - b[1]) for a, b in zip(q, q[1:])), ma, (c, r), nut_g(gc, gr, 0), _huong(q[0], q[1]), _huong(q[-2], q[-1])))
                        if ma not in _KHUON and 3 <= c <= 10 and 3 <= r <= 8: _KHUON[ma] = tuple([(tuple((o[0] - c, o[1] - r) for o in bo), d0, d1) for bo, (d0, d1) in _tap_doan(q, min(ex, 1.0), min(ey, 1.0)).items()] for ex, ey, _, _ in BAC[:2])
    for ten, n in (("O", 5 * COT + 5), ("D0", nut_d(5, 5, 0)), ("D1", nut_d(5, 5, 1)), ("N", nut_n(5, 5)), ("G0", nut_g(5, 5, 0)), ("G1", nut_g(5, 5, 1))):
        _KHUON_NUT[ten] = tuple([tuple((q[0] - 5, q[1] - 5) for q in bo) for bo in _tap_nguy(*VT[n], *(e if ten != "O" else 1.0 for e in ((ex if ten[0] in "DG" else 0.0), (ey if ten[0] in "NG" else 0.0))))] for ex, ey, _, _ in BAC[:2])
        if ten == "O": continue
        for h in range(4):
            for b in range(3):
                for h2 in range(5):                           # h2 = hướng chạy tiếp; 4 = chưa biết (vừa lên đường xong)
                    L = (QUA[b] / 2, QUA[b]) if h2 == h ^ 1 else (-TROI[b][0], TROI[b][1] / 2, TROI[b][1]); a = VEC[h2] if h2 < 4 else (abs(VEC[h][1]), abs(VEC[h][0])); F = (0.0,) if h2 in (h, h ^ 1) else (0.0, 12.0, 24.0) if h2 < 4 else (-10.0, 0.0, 10.0)
                    _KHUON_TROI[ten, h, b, h2] = tuple({tuple((q[0] - 5, q[1] - 5) for q in bo) for e in L for g in F for bo in _tap_nguy(VT[n][0] + VEC[h][0] * e + a[0] * g, VT[n][1] + VEC[h][1] * e + a[1] * g, 0.0, 0.0)})


def _ten_nut(n):
    """-> (tên khuôn, cột, hàng)"""
    if n < _D: return "O", n % COT, n // COT
    if _N <= n < _G: return "N", (n - _N) % COT, (n - _N) // COT
    t, k = ("D", n - _D) if n < _N else ("G", n - _G); return t + str(k % 2), k // 2 % 14, k // 2 // 14


_dung()


def _dich_bo(bo, c, r):
    """dời bộ ô của khuôn về chỗ thật; có ô ra ngoài bàn thì bộ đó không bao giờ cháy đủ -> None"""
    ra = []
    for a, b in bo:
        a += c; b += r
        if not (0 <= a < COT and 0 <= b < HANG): return None
        ra.append(b * COT + a)
    return tuple(ra)


_NHO = {}


def _bo_that(kho, khoa, goc):
    """khuôn (bộ ô, px đầu, px cuối) | (bộ ô,) đã dời về ô `goc`; nhớ mãi vì mạng cố định"""
    k = (khoa, goc); z = _NHO.get(k)
    if z is None:
        z = _NHO[k] = [(b_, *w[1:]) for w in kho() if (b_ := _dich_bo(w[0], *goc))]
    return z


def _giao(L):
    """giao của nhiều danh sách khoảng"""
    ra = L[0]
    for K in L[1:]:
        ra = [(max(a, c), min(b, d)) for a, b in ra for c, d in K if max(a, c) < min(b, d)]
        if not ra: break
    return ra


def _gop(k):
    if len(k) < 2: return k
    k.sort(); ra = [k[0]]
    for a, b in k[1:]:
        if a <= ra[-1][1] + 0.004: ra[-1] = (ra[-1][0], max(ra[-1][1], b))
        else: ra.append((a, b))
    return ra


def _som(t, cam):
    """giờ sớm nhất >= t không nằm trong khoảng cấm"""
    for a, b in cam:
        if t < a: return t
        if t <= b: t = b + 1e-6
    return t


class Diem:
    """một điểm của tuyến: nút (hoặc -1), chỗ, giờ tới, giờ rời, hướng chạy để tới đây"""
    __slots__ = ("n", "x", "y", "den", "roi", "h")
    def __init__(self, n, x, y, den, roi, h): self.n, self.x, self.y, self.den, self.roi, self.h = n, x, y, den, roi, h
    def __repr__(self): return "%s%s(%.0f,%.1f)h%s@%.3f" % (loai(self.n) if self.n >= 0 else "-", XEP[self.n] if self.n >= 0 else "", self.x, self.y, self.h, self.den)


class Tuyen:
    """d = [Diem]; k = điểm đang chạy tới (LaiRay tăng); kd = chỉ số điểm đầu tiên nằm ở ô đích; bac = bậc an toàn đã dùng; dich = ô đích; bi = không tìm được đường an toàn"""
    def __init__(self, d, dich, kd=None, bac=0, bi=False): self.d, self.dich, self.kd, self.bac, self.bi = d, dich, kd if kd is not None else len(d) - 1, bac, bi; self.k = 0; self.lech = False; self.het = False; self.cho = None; self.no = 0; self.moi = True; self.cuu = False; self.nhich_duoc = None; self.lui = 0.0      # lui = px được nhích lui khi đợi ở điểm d[k]; cho = giờ rời chỗ xuất phát; no = đích mới chưa có tuyến (đếm nhịp để thử lại); moi = LaiRay chưa chạy nhịp nào
    def vua_cat(self):
        """1 = từ lần cắt một ô gần nhất tới cuối tuyến chưa qua giao điểm nào (cấm cắt lần nữa)"""
        for q in range(len(self.d) - 1, 0, -1):
            if self.d[q].n >= _G: return 0
            if self.d[q].n < 0 and self.d[q - 1].n >= 0: return 1
        return 0
    def diem_doi(self, x, y, now, v):
        """điểm phải ĐỢI (giờ rời muộn hơn giờ tới) gần nhất trên đoạn thẳng đang chạy -> (chỉ số | None, px còn lại)"""
        d = self.d; h = d[self.k].h if self.k < len(d) else None
        if h is None: return None, 0.0
        for q in range(self.k, len(d)):
            p = d[q]
            if p.h != h: break
            con = (p.x - x) * VEC[h][0] + (p.y - y) * VEC[h][1]
            if p.roi < INF and p.roi > now + max(con, 0.0) / v + 0.012: return q, con
        return None, 0.0
    def so_re(self): h = [p.h for p in self.d[self.k:]]; return sum(a != b for a, b in zip(h, h[1:]))


class Mang:
    """mạng đường của MỘT nhịp. di[i] = ô i đi được (không tường / thùng / món hại); bong = ô có bom (kể cả lệnh Space chưa hiện); khoang[i] = [(từ, tới)] giờ ô i nguy; v = px/s; mien = ô có bom mà thân đang đè (được đi ra)"""
    def __init__(self, di, bong, khoang, now, v, mien=()):
        self.now, self.v, self.khoang = now, v, khoang; self.mien = frozenset(mien); self.mo = [bool(d) for d in di]
        for i in bong: self.mo[i] = False
        self._bo = {}; self._nut = {}; self._canh = {}; self._co = {}; self._troi = {}

    @classmethod
    def tu_san(cls, san, cho=(), x=None, y=None):
        """từ San của nao/duong.py; cho = ô đã bấm Space mà bom chưa hiện"""
        b = set(san.bong) | set(cho); return cls(san.di, b, san.khoang, san.now, san.v, b & set(o_than(x, y)) if x is not None else ())

    # ---- vật cản
    def co(self, n):
        """nút dùng được: 1 = trống đủ ô, 2 = chỉ nhờ miễn (bom dưới chân), 0 = không"""
        z = self._co.get(n)
        if z is None:
            mo = self.mo; z = 1
            for i in O4[n]:
                if not mo[i]:
                    if i in self.mien: z = 2
                    else: z = 0; break
            self._co[n] = z
        return z

    def nut_dich(self, i):
        """các nút trên đường của ô i; ô không có đường nào thì giữa ô"""
        L = [n for n in _DAY[i] if n < _G and self.co(n) == 1]; return L or ([i] if self.co(i) == 1 else [])

    def _qua_o(self, o, vao, h):
        """ĐI THẲNG qua giữa ô o (lý do 1): vào bằng hướng `vao`, ra bằng hướng h; chỉ khi CẢ HAI phía đều không có đường nối liền (phía nào cũng thiếu ít nhất một giao điểm). Chỉ vì VẬT CẢN, không vì tia. Rẽ ở giữa ô = cắt một ô, xem CAT"""
        if vao is None or vao > 3: return True                # điểm bắt đầu
        c, r = o % COT, o // COT
        if vao != h: return False
        if h < 2: return not any(0 <= q < 12 and 0 < c < 14 and self.co(nut_g(c - 1, q, 1)) and self.co(nut_g(c, q, 0)) for q in (r - 1, r))
        return not any(0 <= q < 14 and 0 < r < 12 and self.co(nut_g(q, r - 1, 0)) and self.co(nut_g(q, r, 0)) for q in (c - 1, c))

    # ---- tia
    def _khoang_bo(self, bo, noi):
        k = (bo, noi); z = self._bo.get(k)
        if z is None:
            L = [self.khoang[i] for i in bo]; z = self._bo[k] = [(a + noi, b) for a, b in _giao(L) if b > a + noi] if all(L) else []
        return z

    def nguy(self, n, bac=0):
        """các khoảng giờ mà ĐỨNG ở nút n là dính"""
        k = (n, bac); z = self._nut.get(k)
        if z is None:
            _, _, du, noi = BAC[bac]; ten, c, r = _ten_nut(n); z = []
            for b_, in _bo_that(lambda: [(bo,) for bo in _KHUON_NUT[ten][min(bac, 1)]], (ten, min(bac, 1)), (c, r)): z += [(a - du, b) for a, b in self._khoang_bo(b_, noi)]
            z = self._nut[k] = _gop(z)
        return z

    def troi(self, n, h, bac, h2=4):
        """các khoảng giờ KHÔNG được rẽ ở nút n từ hướng h sang h2: thân trôi quá / hụt vài px (và giữ độ lệch đó ~24 px đầu của đoạn mới) là dính"""
        k = (n, h, bac, h2); z = self._troi.get(k)
        if z is None:
            ten, c, r = _ten_nut(n); noi = BAC[bac][3]; z = self._troi[k] = _gop([(a - T_TROI, b) for b_, in _bo_that(lambda: [(bo,) for bo in _KHUON_TROI[ten, h, bac, h2]], (ten, h, bac, h2), (c, r)) for a, b in self._khoang_bo(b_, noi)])
        return z

    def _troi_dau(self, diem, n, bac):
        """các khoảng giờ KHÔNG được khởi hành của đoạn XUẤT PHÁT vì trôi: ở mỗi chỗ rẽ của nó, và ở nút n nếu tới đó theo hướng vuông góc với đường"""
        ra = []; d0 = 0.0; du, qua, _ = TROI[bac][0], TROI[bac][1], 0
        for q, (a, b) in enumerate(zip(diem, diem[1:])):
            dai = abs(a[0] - b[0]) + abs(a[1] - b[1]); d0 += dai
            if dai < 0.7: continue
            h = _huong(a, b)
            c = diem[q + 2] if q + 2 < len(diem) else b; d2 = abs(c[0] - b[0]) + abs(c[1] - b[1])
            if d2 >= 0.7:
                h2 = _huong(b, c); xa = max(min(d2, 24.0), 12.0)
            elif _N <= n < _G and h > 1 or n < _N and h < 2: h2 = 0 if h > 1 else 2; xa = 0.0
            else: continue
            for e in (-du, qua / 2, qua):
                x, y = b[0] + VEC[h][0] * e, b[1] + VEC[h][1] * e; ra += [(u - T_TROI - d0 / self.v, w - d0 / self.v) for u, w in self.cam_doan([(x, y), (x + VEC[h2][0] * xa, y + VEC[h2][1] * xa)], bac, (0.0, 0.0))]
        return _gop(ra)

    def nhich_duoc(self, x, y, h):
        """nhích một nhịp theo hướng h (có khi trôi tới 15 px) có an toàn trong 0,15 s tới không"""
        return not any(a < self.now + 0.15 and b > self.now for a, b in self.cam_doan([(x, y), (x + VEC[h][0] * 15.0, y + VEC[h][1] * 15.0)], 2, (0.0, 0.0)))

    def lui(self, p, den, con, x, y):
        """đợi ở điểm p tới giờ `den`: lùi lại được bao nhiêu px dọc đường vừa chạy tới mà vẫn trống và an toàn suốt lúc đợi (9,5 = chỉ đủ dừng trước p 16 px, không đủ nhích). Tính theo ĐỘ LỆCH THẬT của thân, không theo đường lý tưởng"""
        dc, dr = VEC[p.h]; gx, gy = (p.x, y) if p.h < 2 else (x, p.y); cho = lambda q: (gx - dc * q, gy - dr * q)
        xa = min(max((den - self.now) * self.v / 2 + 16.0, 33.0), 150.0)                    # lùi đúng nửa quãng đợi rồi chạy lại: mỗi lần đợi chỉ quay đầu 2 lần
        while xa >= 33.0 and den - self.now >= 0.2:                                        # đợi ngắn hơn 0,2 s thì chỉ dừng trước nút, không nhích qua lại
            if all(self.mo[i] or i in self.mien for q in (*range(0, int(xa), 13), xa + 9.0, xa + 29.0) for i in o_than(*cho(q))):      # + 9 px trôi lúc đảo phím; + 20 vì game dừng / trượt làn ngay ở GIỮA ô khi ô kế bị chặn
                if not any(a < den and b > self.now for a, b in self.cam_doan([cho(xa + 9.0), cho(3.0)], 0)): return xa
            xa -= 20.0
        toi = self.now + max(con - 16.0, 0.0) / self.v                                      # chỗ dừng trước nút: chỉ cần an toàn từ lúc tới đó
        return 9.5 if not any(a < den and b > toi for a, b in self.cam_doan([cho(16.0), cho(16.0)], 1)) else 0.0

    def _dung_that(self, diem, t, bac):
        """đoạn xuất phát kết thúc tuyến luôn: ĐỨNG ở chỗ thật cuối đoạn (thân có thể lệch vài px so với đường) có yên tới hết các đợt không"""
        z = self.cam_doan([diem[-1], diem[-1]], max(bac, 1), (0.3, 0.3)); return not (z and z[-1][1] > t)

    def _cam(self, bo_, bac, them=0.0):
        """[(bộ ô, px đầu, px cuối)] -> các khoảng giờ KHÔNG được khởi hành"""
        _, _, du, noi = BAC[bac]; v = self.v; return _gop([(a - du - them - d1 / v, b - d0 / v) for b_, d0, d1 in bo_ for a, b in self._khoang_bo(b_, noi)])

    def cam_canh(self, ma, goc, bac, them=0.0):
        k = (ma, goc, bac); z = self._canh.get(k)
        if z is None: z = self._canh[k] = self._cam(_bo_that(lambda: _KHUON[ma][min(bac, 1)], (ma, min(bac, 1)), goc), bac, them)
        return z

    def cam_doan(self, diem, bac, lech=None):
        """như cam_canh cho một đoạn bất kỳ (từ chỗ đang đứng)"""
        xs, ys = [p[0] for p in diem], [p[1] for p in diem]; o = o_vung(min(xs) - 20, min(ys), max(xs) + 20, max(ys) + 23)
        if not any(self.khoang[i] for i in o): return []
        ex, ey = BAC[bac][:2] if lech is None else lech; ex = min(ex, 1.0) if lech is None else ex; ey = min(ey, 1.0) if lech is None else ey; bo = []
        for b, (d0, d1) in _tap_doan(diem, ex, ey, 2.0).items():
            b_ = _dich_bo(b, 0, 0)
            if b_: bo.append((b_, d0, d1))
        return self._cam(bo, bac)

    # ---- bắt đầu từ chỗ bất kỳ
    def bat_dau(self, x, y, giu):
        """-> [(nút, các điểm đi qua, hướng cuối, giá thêm, quay đầu?)]: lên đường gần nhất / đi tiếp đường đang ở"""
        c, r = min(max(int(x // 40), 0), 14), min(max(int((y + 4) // 40), 0), 12); fy = y - r * 40 - 20; ra = []; nguoc = None if giu is None else giu ^ 1
        k = int((x + 20) // 40); tren_doc = 1 <= k <= 14 and abs(x - 40 * k) <= 6.5 and self.co(nut_d(k - 1, r, 0)); tren_ngang = r < 12 and abs(fy - LECH) <= 3.5 and self.co(nut_n(c, r))
        def ke(L, o):
            """nút kế; nút kế là giao điểm bị bịt (thiếu ô) mà mình đang ở sát nó thì được lùi về nút của chính ô mình"""
            if not L or self.co(L[0][1]): return L[0] if L else None
            for a, n in L[1:4]:
                if n < _G: return (a, n) if abs(a - o) <= 24.0 and XEP[n] // COT == r and abs(XEP[n] % COT - c) <= 1 and self.co(n) else None
        def doc(k, p, xi, gia, re, ep):                       # lên / xuống theo đường dọc kẻ k (cột k - 1 | k) bên p
            cot = [(VT[n][1], n) for q in (r - 1, r, r + 1) for n in ((nut_d(k - 1, q, p) if 0 <= q < 13 else None), (nut_g(k - 1, q, p) if 0 <= q < 12 else None)) if n is not None]; cot.sort()
            for h, z in ((2, ke([(a, n) for a, n in cot if a >= y - 0.6], y)), (3, ke([(a, n) for a, n in reversed(cot) if a <= y + 0.6], y))):
                if z and self.co(z[1]): ra.append((z[1], [(x, y)] + ([(xi, y)] if abs(xi - x) > 0.05 and re else []) + [(xi if re else x, z[0])], h, gia + (abs(xi - x) / self.v if re else 0.0), ep and h == nguoc))      # khúc còn ngoài đường tính gấp đôi: lên đường GẦN NHẤT
        def ngang(yi, re, ep, r=r):
            hg = [(VT[n][0], n) for q in (c - 1, c, c + 1) for n in ((nut_g(q, r, 0) if 0 <= q < 14 else None), (nut_g(q, r, 1) if 0 <= q < 14 else None), (nut_n(q, r) if 0 <= q < 15 else None)) if n is not None]; hg.sort()
            for h, z in ((0, ke([(a, n) for a, n in hg if a >= x - 0.6], x)), (1, ke([(a, n) for a, n in reversed(hg) if a <= x + 0.6], x))):
                if z and self.co(z[1]): ra.append((z[1], [(x, y)] + ([(x, yi)] if abs(yi - y) > 0.05 and re else []) + [(z[0], yi if re else y)], h, (2 * GIA["re"] + 0.004 + abs(yi - y) / self.v) if re else 0.0, ep and h == nguoc))
        if tren_doc:
            p = int(x >= 40 * k); doc(k, p, x, 0.0, False, giu is not None and giu > 1); xp = 40 * k + (CACH if p else -CACH); (abs(x - xp) > 1.2 and doc(k, p, xp, 2 * GIA["re"] + 0.004, True, giu is not None and giu > 1)); doc(k, 1 - p, 40 * k + (CACH if 1 - p else -CACH), 2 * GIA["re"] + 0.004, True, giu is not None and giu > 1)
        if tren_ngang: ngang(y, False, giu is not None and giu < 2); (abs(fy - LECH) > 1.2 and ngang(r * 40 + 20 + LECH, True, giu is not None and giu < 2))
        if not ra: tren_doc = tren_ngang = False
        if not ra:                                            # đang ngoài đường: vào đường của ô đang đứng
            for q, p in ((c, 1), (c + 1, 0)):
                if 1 <= q <= 14 and self.co(nut_d(q - 1, r, p)): doc(q, p, 40 * q + (CACH if p else -CACH), GIA["re"], True, False)
            if r < 12 and self.co(nut_n(c, r)): ngang(r * 40 + 20 + LECH, True, False)
            if r > 0 and fy < -8 and self.co(nut_n(c, r - 1)): ngang(r * 40 - 20 + LECH, True, False, r - 1)      # vừa rẽ lố xuống quá đường dưới của ô trên: về lại đường đó
        i = r * COT + c
        if self.co(i) and not (tren_doc or tren_ngang): ra.append((i, [(x, y), (c * 40 + 20, y), (c * 40 + 20, r * 40 + 20)] if abs(x - c * 40 - 20) >= abs(fy) else [(x, y), (x, r * 40 + 20), (c * 40 + 20, r * 40 + 20)], 4, (0.03 if ra else GIA["o"]) + 2 * GIA["re"], False))      # có đường ở ngay bên thì lên đường, không cắt qua giữa ô
        return ra

    # ---- tìm
    def tim(self, dich, x=None, y=None, giu=None, tu=None, bac=0, quay=False, can_sach=True, gia_re=None, toi_da=4.0):
        """tuyến có giờ sớm nhất tới một nút trong `dich` (None = nút sạch hẳn gần nhất trên đường). Bắt đầu từ (x, y) đang giữ phím `giu`, hoặc từ `tu` = (nút, giờ tới, hướng) khi đang phải chạy hết đoạn.
        can_sach: tới đích mà đích còn cháy sau đó thì nối thêm đoạn thoát tới nút sạch. -> Tuyen | None"""
        now, v = self.now, self.v; dong = []; S = {}; tot = {}; re_ = GIA["re"] if gia_re is None else gia_re; dem = 0
        if dich is not None:
            dich = set(dich)
            if not dich: return None
            x0, x1 = min(VT[n][0] for n in dich), max(VT[n][0] for n in dich); y0, y1 = min(VT[n][1] for n in dich), max(VT[n][1] for n in dich)
            def uoc(n): a, b = VT[n]; return ((x0 - a if a < x0 else a - x1 if a > x1 else 0.0) + (y0 - b if b < y0 else b - y1 if b > y1 else 0.0)) / v
        else:
            def uoc(n): return 0.0
        def nap(n, g, h, t, gia, cha, roi, diem=None, cat=0):
            nonlocal dem
            k = (n, g, h, cat); cu = S.get(k)
            if cu is not None and gia >= cu[1] - 1e-9: return
            b = tot.get((n, g, cat))
            if n >= NO:
                if b is not None and gia > b + 2 * re_ + 1e-6: return
                if b is None or gia < b: tot[n, g, cat] = gia
            S[k] = (t, gia, cha, roi, diem); dem += 1; heappush(dong, (gia + uoc(n), dem, k))
        def khe(n, t):
            K = self.nguy(n, bac)
            for g, (a, b) in enumerate(K):
                if t < a: return g
                if t <= b: return None
            return len(K)
        if tu is not None:
            g = khe(tu[0], tu[1])
            if g is None: return None
            nap(tu[0], g, tu[2], tu[1], tu[1], None, tu[1], None, tu[3] if len(tu) > 3 else 0)
        else:
            for n, diem, h, them, nguoc in self.bat_dau(x, y, giu):
                if nguoc and not quay: continue
                dai = sum(abs(a[0] - b[0]) + abs(a[1] - b[1]) for a, b in zip(diem, diem[1:])); T = dai / v; cam = self.cam_doan(diem, bac)
                if n >= NO and h < 4 and (tr := self._troi_dau(diem, n, bac)): cam = _gop(cam + tr)      # vừa lên đường thì cũng còn trôi
                dung = self.cam_doan([(x, y), (x, y)], bac) if cam else []; K = self.nguy(n, bac)
                if h < 4 and giu is not None and _huong(diem[0], diem[1]) != giu and dai > 0.7: T += TRE_DOI; cam = _gop([(a - TRE_DOI, b) for a, b in cam])      # đổi phím: thân còn đi theo phím cũ một lúc rồi mới theo tuyến này
                for g in range(len(K) + 1):                    # được đợi tại chỗ nếu chỗ đang đứng còn an toàn
                    roi = _som(max(now, K[g - 1][1] - T + 1e-6) if g else now, cam)
                    if roi > now and any(a < roi and b > now for a, b in dung) or roi > now + toi_da: break
                    if g < len(K) and roi + T >= K[g][0]: continue
                    if h < 4: h0 = _huong(diem[0], diem[1]); them_ = them + (GIA["quay_dau"] if nguoc else GIA["doi_huong_dau"] if giu is not None and h0 != giu else 0.0)
                    else: them_ = them
                    nap(n, g, h, roi + T, roi + T + them_, None, roi, diem); break
        xong = set(); dau = None; pha2 = set()
        while dong:
            _, _, k = heappop(dong)
            if k in xong: continue
            xong.add(k); n, g, h, cat = k; t, gia, cha, _, _ = S[k]; K = self.nguy(n, bac); sach = g >= len(K)
            if dich is None:
                if sach and (NO <= n < _G or n < NO and not self.co_duong(n)) and self._dung_duoc(n, h, t, bac) and (cha is not None or not S[k][4] or self._dung_that(S[k][4], t, bac)): return self._dung(S, k, None, bac)
            elif n in dich:
                if (sach or not can_sach) and self._dung_duoc(n, h, t, bac) and (cha is not None or not S[k][4] or self._dung_that(S[k][4], t, bac)): return self._dung(S, k, None, bac)
                z = self.tim(None, tu=(n, t, h if h < 4 else 0, cat), bac=bac)      # còn cháy sau đó (hoặc không dừng được ở đó): phải có đoạn thoát
                if z is not None and len(z.d) > 1: a = self._dung(S, k, None, bac); a.d[-1].roi = z.d[0].roi; a.d += z.d[1:]; return a
            het = K[g][0] if not sach else INF; cn = self.co(n)
            if n >= _G and cn == 1: cat = 0                                               # qua một giao điểm đủ 4 ô: được cắt lần nữa
            for h2, m, dai, ma, goc in KE[n]:
                if h < 4 and h2 == h ^ 1 and NO <= n < _G and self._con_toi(n, h): continue      # quay đầu chỉ ở giao điểm (đầu tuyến đã xét riêng), hoặc khi trước mặt là ngõ cụt
                cm = self.co(m)
                if n >= _G and cn == 2 and h2 != h: continue                           # giao điểm còn dính bom dưới chân: chạy thẳng qua rồi mới rẽ
                if not cm or (cm == 2 and cn != 2 and cha is not None): continue
                them = 0.0
                if n < NO:
                    if not self._qua_o(n, h, h2): continue
                elif m < NO:
                    if m not in (dich or ()):
                        if not any(self._qua_o(m, h2, q) for q, w, _, _, _ in KE[m] if w != n and self.co(w)): continue
                    them = GIA["o"]
                T = dai / v; cam = self.cam_canh(ma, goc, bac); Km = self.nguy(m, bac); re2 = h < 4 and h2 != h
                if re2 and n >= NO and (tr := self.troi(n, h, bac, h2)): cam = _gop(cam + tr)
                for j in range(len(Km) + 1):
                    roi = _som(max(t, Km[j - 1][1] - T + 1e-6) if j else t, cam)
                    if roi >= het or roi > t + toi_da: break
                    if j < len(Km) and roi + T >= Km[j][0]: continue
                    nap(m, j, h2, roi + T, gia + (roi - t) * 1.5 + max(0.0, roi - t - CHO_NGAN) + T + them + ((GIA["quay_dau"] if h2 == h ^ 1 else re_) if re2 else 0.0), k, roi, None, cat)
                    if not cam and j == 0 and not Km: break
            if n < NO or cat or cn != 1: continue
            for m, q, dai, ma, goc, gd, h2, h3 in CAT[n]:                                  # CẮT MỘT Ô: chỉ khi giao điểm ở góc đó thiếu ô; không cắt hai lần liền
                if self.co(m) != 1 or self.co(gd) or h < 4 and h2 == h ^ 1: continue
                T = dai / v; cam = self.cam_canh(ma, goc, bac, KEO); Km = self.nguy(m, bac)
                if tr := self.troi(m, h3, bac): cam = _gop(cam + [(a - T, b - T) for a, b in tr])
                for j in range(len(Km) + 1):
                    roi = _som(max(t, Km[j - 1][1] - T + 1e-6) if j else t, cam)
                    if roi >= het or roi > t + toi_da: break
                    if j < len(Km) and roi + T + KEO >= Km[j][0]: continue
                    nap(m, j, h3, roi + T, gia + (roi - t) * 1.5 + max(0.0, roi - t - CHO_NGAN) + T + GIA["o"], k, roi, q, 1)
                    if not cam and j == 0 and not Km: break
        return None

    def _dung_duoc(self, n, h, t, bac):
        """tới nút n từ hướng h lúc t rồi DỪNG ở đó: trôi quá nút vài px vẫn không dính, kể cả các đợt sau"""
        return h > 3 or n < NO or not any(b > t for a, b in self.troi(n, h, bac, h ^ 1))

    def _con_toi(self, n, h):
        """từ nút n còn chạy thẳng tiếp theo hướng h trên đường được không"""
        return any(z[0] == h and z[1] >= NO and self.co(z[1]) for z in KE[n])

    def cuu(self, x, y, giu, mien=0.0):
        """ĐƯỜNG CÙNG: không còn tuyến nào an toàn hết -> tuyến tới nút yên được >= 0,5 s mà thân nằm trong tia ÍT GIÂY NHẤT. Không nới ngưỡng: chỉ dùng khi mọi bậc đã thất bại, mỗi lần đều bị đếm"""
        S = {}; dong = []; dem = 0; v = self.v; now = self.now
        def gia(diem, t):                                     # giây đi + 30 x giây thân nằm trong tia (>= 316 px²)
            tong = 0.0
            for (xa, ya), (xb, yb) in zip(diem, diem[1:]):
                q = abs(xb - xa) + abs(yb - ya); n = int(q // 3) + 1; dt = q / n / v
                for k in range(n):
                    t += dt; px, py = xa + (xb - xa) * (k + 1) / n, ya + (yb - ya) * (k + 1) / n
                    tong += dt * (1 + 30 * (chong(px, py, [i for i in o_than(px, py) if any(a - 0.01 <= t <= b for a, b in self.khoang[i])]) >= NGUONG))
            return tong
        for n, diem, h, them, _ in self.bat_dau(x, y, giu):
            T = sum(abs(a[0] - b[0]) + abs(a[1] - b[1]) for a, b in zip(diem, diem[1:])) / v; g = gia(diem, now) + them; k = (n, 0, h, 0)
            if k not in S or g < S[k][1]: S[k] = (now + T, g, None, now, diem); dem += 1; heappush(dong, (g, dem, k))
        xong = set()
        while dong:
            g, _, k = heappop(dong)
            if k[0] in xong: continue
            xong.add(k[0]); n, _, h, _ = k; t = S[k][0]; K = self.nguy(n, 1)
            if n < _G and not any(a < t + 0.5 and b > t for a, b in K) and (S[k][2] is not None or not any(a < t + 0.5 and b > t + 0.01 for a, b in self.cam_doan([S[k][4][-1]] * 2, 1, (0.3, 0.3)))) and (n >= NO or not self.co_duong(n)): z = self._dung(S, k, None, 1); z.cuu = True; return z
            canh = [(h2, m, dai, ma, goc, None, h2) for h2, m, dai, ma, goc in KE[n] if n >= NO or h > 3 or self._qua_o(n, h, h2)] + [(h2, m, dai, ma, goc, q, h3) for m, q, dai, ma, goc, gd, h2, h3 in CAT[n] if not self.co(gd)]
            for h2, m, dai, ma, goc, q, h3 in canh:
                cm = self.co(m)
                if m in xong or not cm or cm == 2 and self.co(n) != 2: continue
                T = dai / v; g2 = g + gia(q or (VT[n], VT[m]), t) + (GIA["re"] if h2 != h else 0.0) + (GIA["o"] if m < NO or q else 0.0); k2 = (m, 0, h3, 0)
                if k2 not in S or g2 < S[k2][1]: S[k2] = (t + T, g2, k, t, q); dem += 1; heappush(dong, (g2, dem, k2))
        return None

    def co_duong(self, i): return any(self.co(n) == 1 for n in _DAY[i])

    def _dung(self, S, k, dich, bac):
        L = []; roi = INF; dau = None
        while k is not None:
            if S[k][2] is None: dau = S[k][3]
            t, _, cha, r_, diem = S[k]; n = k[0]; L.append(Diem(n, *VT[n], t, roi, k[2])); roi = r_
            if diem is not None and len(diem) > 1:                      # các điểm trung gian: từ chỗ đang đứng, hoặc khúc cắt
                dai = [abs(a[0] - b[0]) + abs(a[1] - b[1]) for a, b in zip(diem, diem[1:])]; t1 = r_; Q = []
                for (a, b), q in zip(zip(diem, diem[1:]), dai):
                    t1 += q / self.v
                    if q > 0.7: Q.append(Diem(-1, b[0], b[1], t1, t1, _huong(a, b)))
                if Q: Q[-1].n = n; Q[-1].roi = L[-1].roi; L[-1:] = Q[::-1]
                else: L[-1].h = k[2] if k[2] < 4 else None
                L[-1].den = max(L[-1].den, self.now)
            k = cha
        z = Tuyen(L[::-1], None, None, bac); z.cho = dau; return z

    # ---- kiểm lại một tuyến đang chạy
    def kiem(self, tuyen, x, y, lech=None):
        """chạy hết phần còn lại của tuyến từ (x, y) ngay bây giờ có an toàn theo giờ, có còn trống không -> (được, lý do). Dùng LỆCH THẬT của thân ở đoạn đang chạy"""
        t = self.now if tuyen.cho is None or tuyen.k else max(self.now, tuyen.cho); bac = tuyen.bac; v = self.v; d = tuyen.d; k = tuyen.k; px, py = x, y; dau = True
        if t > self.now and any(a < t and b > self.now for a, b in self.cam_doan([(x, y), (x, y)], max(bac, 1), (0.3, 0.3))): return False, "tia_cho"
        q1 = k
        for q in range(k, len(d)):
            if not dau and q <= q1: continue
            p = d[q]
            if p.n >= 0 and not self.co(p.n): return False, "chan"
            if dau:
                while q1 + 1 < len(d) and d[q1 + 1].h == p.h and not (t + 0.012 < d[q1].roi < INF) and (d[q1].n < 0 or self.co(d[q1].n)): q1 += 1      # cả đoạn thẳng tới chỗ rẽ / chỗ đợi: thân giữ nguyên độ lệch hiện có
                p = d[q1]
                diem = [(px, py), (p.x, py) if p.h is not None and p.h < 2 else (px, p.y)]; T = (abs(p.x - px) if p.h is not None and p.h < 2 else abs(p.y - py)) / v
                cam = self.cam_doan(diem, max(bac, 1), (0.3, 0.3)); dau = False
            elif d[q - 1].n >= 0 and p.n >= 0:
                e = next((z for z in KE[d[q - 1].n] if z[1] == p.n), None)
                if e is None: continue
                T = e[2] / v; cam = self.cam_canh(e[3], e[4], max(bac, 1))
            else: T = (abs(p.x - d[q - 1].x) + abs(p.y - d[q - 1].y)) / v; cam = self.cam_doan([(d[q - 1].x, d[q - 1].y), (p.x, p.y)], max(bac, 1))
            roi = max(t, d[q - 1].roi) if q > q1 and d[q - 1].roi < INF else t
            if _som(roi, cam) > roi + 1e-5: return False, "tia"
            if q > q1 and roi > t + 1e-3 and d[q - 1].n >= 0 and any(a < roi and b > t for a, b in self.nguy(d[q - 1].n, max(bac, 1))): return False, "tia_cho"
            t = roi + T
        if k >= len(d) - 1 and abs(d[-1].x - x) + abs(d[-1].y - y) <= 9.0:                     # sắp đứng ở điểm cuối: tính theo chỗ ĐỨNG THẬT (lệch vài px so với đường)
            z = self.cam_doan([(x, y), (x, y)], 1, (0.3, 0.3))
            if z and z[-1][1] > self.now: return False, "cuoi_chay"
        if d[-1].n >= 0 and self.nguy(d[-1].n, max(bac, 1)) and self.nguy(d[-1].n, max(bac, 1))[-1][1] > t: return False, "cuoi_chay"
        return True, ""


def o_vung(x0, y0, x1, y1):
    return [r * COT + c for r in range(max(int(y0 // 40), 0), min(int(y1 // 40), HANG - 1) + 1) for c in range(max(int(x0 // 40), 0), min(int(x1 // 40), COT - 1) + 1)]


def o_than(x, y): return o_vung(x - 16, y + 4, x + 16 - 1e-6, y + 19 - 1e-6)


CHOT = 8.0                                                 # px: hướng ở giao điểm chốt khi còn cách chừng này; đích đổi muộn hơn thì để giao điểm sau (B5)


class TheoRay:
    """GIỮ TUYẾN: chỉ tính lại khi đích đổi (rẽ ở giao điểm kế), tuyến hết an toàn / bị chặn, hoặc thân lệch khỏi tuyến. ly = việc nhịp này: giu | moi | doi_dich | tranh | quay_dau | thoat | vong | bi | dung"""
    GAN = 9.0                                                # px: tới gần cuối tuyến chừng này thì tính tiếp đoạn sau (khỏi khựng)
    def __init__(self): self.t = None; self.ly = ""; self.vong_k = 0; self.dem = {}; self.hut = None; self.bo_qua = (None, 0.0); self.lui_cu = None

    def _ghi(self, ly): self.ly = ly; self.dem[ly] = self.dem.get(ly, 0) + 1

    def _tim_tu_cho(self, m, x, y, giu, dn):
        """từ chỗ đang đứng: thử từng bậc an toàn; trong mỗi bậc không quay đầu trước, quay đầu sau"""
        for bac in range(len(BAC)):
            for quay in (False, True):
                t = m.tim(dn, x, y, giu, bac=bac, quay=quay)
                if t is not None: return t, quay
        return None, False

    def _nut_quyet(self, m, x, y):
        """đang giữa đoạn: chỉ số điểm trên tuyến mà từ đó mới được theo đích mới = giao điểm kế còn kịp rẽ (đang cắt một ô thì cắt xong, chạy tới giao điểm sau đã)"""
        t = self.t; d = t.d; px, py = x, y; dai = 0.0
        for q in range(t.k, len(d)):
            p = d[q]; dai += abs(p.x - px) + abs(p.y - py); px, py = p.x, p.y
            if p.n >= _G and dai >= CHOT and m.co(p.n) == 1: return q, dai
        return None, dai

    def nhip(self, m, x, y, giu, dich):
        t = self._nhip(m, x, y, giu, dich)
        if t is not None: t.nhich_duoc = lambda h: m.nhich_duoc(x, y, h)
        if t is not None and t.k < len(t.d):
            q, con = t.diem_doi(x, y, m.now, m.v); p = t.d[q] if q is not None else None
            if p is None: t.lui = 0.0; self.lui_cu = None
            elif self.lui_cu and self.lui_cu[0] == (p.x, p.y, p.h) and m.now - self.lui_cu[1] < 0.03: t.lui = self.lui_cu[2] if self.lui_cu[2] < 20.0 else max(min(self.lui_cu[2], (p.roi - m.now) * m.v / 2 + 16.0), 9.5)      # tính lại mỗi 30 ms
            else: t.lui = m.lui(p, p.roi, con, x, y); self.lui_cu = ((p.x, p.y, p.h), m.now, t.lui)
        return t

    def _nhip(self, m, x, y, giu, dich):
        """m = Mang nhịp này; giu = phím đang giữ (0..3 | None); dich = ô đích của não | None (= chỉ cần chỗ sạch)"""
        t = self.t; dn = m.nut_dich(dich) if dich is not None else None; self.hut = None
        if dn == []: dn = None; self.hut = "o_dich_chan"
        if t is not None and t.k == len(t.d) - 1 and t.d[-1].h is not None:                     # đoạn cuối mà thân lệch hẳn khỏi đường (bị kéo, vừa quay lui lúc bí): tính lại từ chỗ đang đứng
            p = t.d[-1]; doc, ngang = (abs(p.x - x), abs(p.y - y)) if p.h < 2 else (abs(p.y - y), abs(p.x - x)); t.lech = t.lech or ngang > 7.0 and doc <= self.GAN
        if t is not None and (t.lech or t.k >= len(t.d)): t = self.t = None
        if t is not None and not t.bi and (t.dich != dich or t.no and t.no % 6 == 0):                                      # ĐÍCH ĐỔI: phần tới giao điểm kế giữ nguyên
            q, dai = self._nut_quyet(m, x, y); t.dich = dich; t.no = 1
            if q is not None:
                p = t.d[q]; den = m.now + dai / m.v; moi = None
                if dich is not None and int((y + 4) // 40) * COT + int(x // 40) == dich: moi = self._vong(m, p, den, dich, 0)      # đang ở ngay ô đích mới rồi: cứ chạy tới giao điểm kế, rồi vòng quanh đó
                else:
                    for bac in (0, 1):
                        moi = m.tim(dn, tu=(p.n, den, p.h), bac=bac)
                        if moi is not None: break
                if moi is not None:
                    n = Tuyen(t.d[:q] + [Diem(p.n, p.x, p.y, den, moi.d[0].roi, p.h)] + moi.d[1:], dich, None, max(moi.bac, t.bac)); n.k = t.k; n.cho = t.cho; n.moi = t.moi
                    if self._kiem(m, n, x, y)[0]: t = self.t = n; self.vong_k = 0; self._ghi("doi_dich"); return t
            else: t.het = True                                                                # tuyến sắp hết, không còn giao điểm: tính ở dưới
        if t is not None:
            t.no += t.no > 0; ok, vi = self._kiem(m, t, x, y); cuoi = t.k >= len(t.d) - 1 and abs(t.d[-1].x - x) + abs(t.d[-1].y - y) <= self.GAN
            if ok: t.bi = False
            if ok and not cuoi and not t.het: self._ghi("giu"); return t
            if ok and cuoi or ok and t.het:
                if dich is not None and dn and t.d[-1].n not in dn:                             # tuyến cũ xong nhưng đích đã khác: đi tiếp từ điểm cuối
                    p = t.d[-1]; z = m.tim(dn, tu=(p.n, m.now + (abs(p.x - x) + abs(p.y - y)) / m.v, p.h if p.h is not None else 0, t.vua_cat())) if p.n >= 0 else None
                    if z is not None: return self._noi(t, z, dich, "moi")
                if cuoi:
                    z = self._vong(m, t.d[-1], m.now + (abs(t.d[-1].x - x) + abs(t.d[-1].y - y)) / m.v, dich, t.vua_cat()) if dich is not None else None      # không có đích (việc phải rời đường, gói này chưa làm): đứng ở nút sạch
                    if z is not None: return self._noi(t, z, dich, "vong")
                    t.het = False; self._ghi("dung"); return t
                self._ghi("giu"); return t
            if not ok: self.vi = vi
        moi, quay = self._tim_tu_cho(m, x, y, giu, dn) if dn is None or self.bo_qua[0] != dich or m.now > self.bo_qua[1] else (None, False)
        if moi is None and dn is not None and self.bo_qua[1] < m.now: self.bo_qua = (dich, m.now + 0.05)      # vừa thử không tới được: 50 ms sau mới thử lại
        if moi is None and dn is not None: self.hut = self.hut or "khong_toi_dich"; moi, quay = self._tim_tu_cho(m, x, y, giu, None); ly = "thoat"
        else: ly = "quay_dau" if quay else "tranh" if t is not None else "moi"
        if moi is None:
            self._ghi("bi")
            if t is not None and t.cuu and t.k < len(t.d) - 1 and m.kiem(t, x, y)[1] != "chan": t.bi = True; return t      # đang chạy tuyến cứu: chạy cho hết, không đổi ý
            z = m.cuu(x, y, giu)
            if z is not None: z.dich = dich; z.bi = True; self.t = z; return z
            if t is not None and m.kiem(t, x, y)[1] != "chan": t.bi = True; return t
            self.t = None; return None
        moi.dich = dich; self.t = moi; self.vong_k = 0; self._ghi(ly); return moi

    def _noi(self, t, z, dich, ly):
        """nối tuyến z (bắt đầu ở nút cuối của t) vào sau t"""
        n = Tuyen(t.d[:-1] + [Diem(t.d[-1].n, t.d[-1].x, t.d[-1].y, t.d[-1].den, z.d[0].roi, t.d[-1].h)] + z.d[1:], dich, None, max(t.bac, z.bac)); n.k = t.k; n.cho = t.cho; n.moi = t.moi
        self.t = n; self._ghi(ly); return n

    @staticmethod
    def _kiem(m, t, x, y):
        """tuyến lấy ở bậc gấp mà nay kiểm ở bậc thường đã đạt thì trả về bậc thường"""
        if t.bac < 2: return m.kiem(t, x, y)
        t.bac = 1; z = m.kiem(t, x, y)
        if z[0]: return z
        t.bac = 2; return m.kiem(t, x, y)

    def _vong(self, m, p, den, dich, cat):
        """đã ở ô đích mà đích chưa đổi: chạy VÒNG quanh khối 2 x 2 ô có ô đích (không đứng, không lắc); không được thì tới nút sạch thẳng trước mặt"""
        if p.n < 0: return None
        o = dich if dich is not None else XEP[p.n]; c, r = o % COT, o // COT; h = p.h if p.h is not None else 0; tot = None
        for gc, gr in ((c, r), (c - 1, r), (c, r - 1), (c - 1, r - 1)):                         # khối có góc giữa là giao điểm (gc, gr): 4 góc ngoài cách 1 ô
            G = [(gc + a, gr + b) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
            if not all(0 <= a < 14 and 0 <= b < 12 and m.co(nut_g(a, b, 0)) == 1 and not m.nguy(nut_g(a, b, 0)) for a, b in G): continue
            for a, b in G:
                n = nut_g(a, b, 0 if a >= gc else 1); d = abs(VT[n][0] - p.x) + abs(VT[n][1] - p.y)
                if d < 30: continue
                h2 = _huong((p.x, p.y), VT[n]); g = (min(abs(VT[n][0] - p.x), abs(VT[n][1] - p.y)) > 8, d + (0 if h2 == h else 130 if h2 == h ^ 1 else 40), n)
                if tot is None or g < tot: tot = g
        for dn in ([[tot[2]]] if tot else []) + [[n for k, n in self._thang(m, p.n, h)][-1:], [n for h2 in range(4) if h2 != h ^ 1 for k, n in self._thang(m, p.n, h2)][-1:], [n for k, n in self._thang(m, p.n, h ^ 1)][-1:]]:
            if not dn or dn == [p.n]: continue
            z = m.tim(dn, tu=(p.n, den, h if dn != [n for k, n in self._thang(m, p.n, h ^ 1)][-1:] else h ^ 1, cat))
            if z is not None and len(z.d) > 1: return z
        return None

    @staticmethod
    def _thang(m, n, h, xa=80.0):
        """các nút sạch, trống, nằm thẳng trước mặt trên cùng đường, trong `xa` px"""
        ra = []; d = 0.0
        while True:
            e = next((z for z in KE[n] if z[0] == h and z[1] >= NO), None)
            if e is None or m.co(e[1]) != 1 or d + e[2] > xa: return ra
            d += e[2]; n = e[1]
            if not m.nguy(n) and loai(n) == "G": ra.append((d, n))
