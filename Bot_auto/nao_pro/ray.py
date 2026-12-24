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
from copy import copy
from math import floor
from heapq import heappush, heappop
from itertools import combinations

COT, HANG, NO = 15, 13, 195
INF = float("inf")
LOI = 25.0                                                 # px: bom hiện dưới khung thân thì được miễn, nhưng LÕI |dx| < 25 và |dy| < 25 quanh tâm nó chỉ cho đi RA: đã ở ngoài lõi thì không vào lại được
NGUONG = 316.0                                             # px²: game tính dính từ đây
CACH, LECH = 3.0, 8.5                                      # px: đường dọc cách kẻ cột; đường ngang lệch xuống so với tâm ô (SO_DO.md mục L)
VEC = ((1, 0), (-1, 0), (0, 1), (0, -1))                   # hướng 0 phải 1 trái 2 xuống 3 lên (như nao/duong.py)
# bậc an toàn, thử lần lượt: (px lệch thêm phải chịu được trên đường dọc, trên đường ngang, giây chừa thêm trước giờ cháy, giây thu bớt biên trước giờ cháy của lịch)
# lịch của San chừa sẵn 0,056-0,116 s trước giờ nổ tuỳ loại tia (người gọi quyết, ray không cộng thêm ngoài các số ở đây). Bậc 0: đường dọc phía cột cháy (285 px²) bị coi là nguy -> đứng bên xa. Bậc 2 chỉ khi không còn tuyến nào. KHÔNG bậc nào nới ngưỡng 316.
BAC = ((2.5, 1.5, 0.02, 0.0), (0.3, 0.3, 0.01, 0.0), (0.3, 0.3, 0.0, 0.04))
# lúc RẼ thân còn trôi theo phím cũ: (px hụt, px lố) so với đường mới, theo bậc an toàn; quay đầu ở giao điểm thì lố QUA px (đo lô 26 + 27: trôi giữa 2,7, p95 6,6-7,1; bù 1,5 / 2,7)
TROI = ((3.0, 12.0), (3.0, 5.6), (0.0, 1.5)); QUA = (11.0, 10.0, 3.0); LO = (0.036, 0.0285, 0.017)      # LO = s phím cũ còn ăn sau chỗ phải đổi phím (4 khung | p95 | 2 khung), xem Mang.lo
T_TROI = 0.07     # s: phải chịu được chỗ lệch đó trong chừng này trước khi nhích sửa xong
TRE_DOI = 0.0285                                           # s: p95 từ lúc đổi phím tới lúc thân thôi đi theo phím cũ
TRE_DUNG = 0.045                                           # s: đứng yên (đã nhả phím) rồi bấm lại thì game khựng 39-46 ms mới đi (SO_DO.md mục 3)
QUAY_GIUA_DOAN = True                                      # đích đổi thì quay đầu ngay GIỮA ĐOẠN nếu tới sớm hơn. Người dùng duyệt 24/12 ~06:20 ("Quay đầu ngay giữa đoạn"), thay điều chốt cũ. Đang cắt một ô thì cắt xong đã; đang sát giờ cháy (bậc 2, sân gấp, tuyến cứu) thì không
LEN_TRUOC = True                                           # 82: thân đang ở giữa ô (đang lên vạch) mà đích đổi thì lên vạch xong đã rồi mới quay
QUAY_XA = 22.0                                             # px: vừa đảo chiều (vì gì cũng vậy) thì phải chạy được chừng này mới quay đầu vì đổi đích (đích nhảy qua nhảy lại là lắc tại chỗ)
QUAY_LOI = 0.06                                            # s: đổi đích mà quay đầu ngay tới sớm hơn đi tiếp tới giao điểm từng này thì quay
DOI_NHIEU = 0.15                                           # s: tuyến bậc 0 bắt đợi quá mức này thì hỏi thêm bậc 1, tới sớm hơn từng này thì lấy
XEM_LAI = 0.05                                             # s: đang phải đợi thì chừng này xem lại tuyến một lần
BAC_LAU = 0.025                                            # s: phím của tuyến bị thước vệt bác lâu hơn mức này thì TheoRay tự tìm tuyến không cần phím đó
NGAN_DO = 14                                               # lượt thêm trong nhịp khi tìm chỗ sống chưa xong mà không có lối sẵn
# CHIA NHỊP (đếm nút chứ không bấm giờ, để chạy lại ra đúng kết quả cũ): tim_dan nhả quyền sau mỗi MO_LUOT nút
MO_LUOT = 8
NGAN, NGAN_GAP = 12, 16                               # lượt mỗi nhịp: để tìm tuyến tới đích | thêm khi tuyến đã hết an toàn (tìm chỗ sạch gần nhất)
TRAN_THOAT = 160                                           # nút: đoạn thoát nối sau khi tới đích còn cháy
TRAN, TRAN_GAN, TRAN_CUU = 480, 48, 60                     # nút: một lần tìm mở quá mức này thì lấy tuyến tới đích tốt nhất đã thấy | trần cho đoạn vòng ngắn | trần cho tuyến cứu lúc đường cùng
XE_LICH = 0.02                                             # s: lịch tia xê quá mức này (hay có đợt mới, vật cản đổi) thì bỏ kết quả tìm dở
CHO_NGAN = 0.3                                            # s: đợi trên đường quá mức này thì coi như rất đắt (CHOT: nhích chờ tối đa ~0,3 s)
GIA_DOI, DOI_RE = 3.0, 0.03                                 # giá một giây ĐỢI so với một giây chạy: > 1 thì tuyến khác không phải đợi được chọn dù tới muộn hơn; riêng DOI_RE giây đầu tính như chạy. 1,5 → 3 và 0,1 → 0,03 từ 23/12 ~23:30: người dùng coi lắc tại chỗ cũng như đứng, tuyến khác không phải đợi thì hơn
NHICH_IT, TRE_GIUA, DOI_KE = 8.0, 0.0085, 0.012           # px: quãng lùi định sẵn ngắn nhất lúc đợi (lùi hết quãng an toàn; ngắn hơn mức này thì LaiRay._tuan); s trễ phím mức giữa; s: đợi ngắn hơn mức này coi như không đợi (chạy tới luôn; nằm trong biên cuối tia của lịch)
LO_NHICH = 8.5                                             # px: nhích trong một ô (hẹn giờ): đảo phím sớm chừng này để trôi mức p95 vẫn còn trong ô
TRE_HAN = 0.015                                            # s: tuyến đang chạy tới đích muộn hơn hạn hẹn quá mức này thì coi là trễ (số lẻ của một nhịp)
DAT_GAN = 48.0                                            # px: `dat` chỉ ngắm vạch lệch vào trong ô khi còn cách điểm cuối từng này
VACH_DAT, DAI_DAT = 16.25, 1.75                             # px: ở ô SẮP THẢ, vạch dọc ngắm lệch tâm 16,25 thay cho 17 và giữ trong ±1,75 = 14,5-18: bom cách ranh cột >= 2 px mà vẫn trong dải thước (người dựng não 23/12: 22.373 lệnh thả)
LEN_LO = 5.6                                               # px: lên vạch để đợi thì trôi lố chừng này vẫn phải yên (= TROI bậc 1)
QUANH, VONG_SAU = 20.0, 0.1                              # tới đích mà đích chưa đổi: nhích dọc đường quanh điểm đích trong chừng này px; quá chừng này giây vẫn không có việc mới thì mới chạy vòng
TROI_DAO, TROI_LAC = 15.0, 20.0                            # px thân còn trôi khi đảo phím lúc nhích: đảo rất nhiều lần nên phải chịu được ca chậm nhất đo được (5 khung = 14 px), không chỉ p95 (7 px) | thêm một nhịp đọc nữa cho lắc tại chỗ
SAI_SONG = 1.5                                           # px: lệch về phía hàng sắp cháy quá mức này thì sửa ngay (sua_song)
KEO = 0.027                                            # s: khúc cắt game tự kéo thân, có thể lâu hơn tự chạy (25-78 ms so với 51): chừa thêm khi kiểm tia
GIA = {"re": 0.003, "o": 0.010, "thang": 0.120, "doi_huong_dau": 0.002, "quay_dau": 0.020}      # giây cộng vào giá để phân xử khi ngang giờ; không phải giờ thật

# ---------------------------------------------------------------- LUẬT VA VẬT: vật cản nào làm mất đường nào. CHỈ SỬA Ở ĐÂY
# Khoá (đường, vật) -> (ô bên, ô chéo trước, ô chéo sau): 1 = CÒN đường, 0 = MẤT. Mọi vị trí tính theo ô mà điểm xếp ô (x, y + 4) đang ở và hướng đang chạy:
#   "trai" / "phai" = đường trái / phải của ô, chạy dọc: ô bên = ô trái / phải kề nó; chéo trước / sau = ô bên của ô kế / ô vừa qua.
#   "duoi" = đường dưới, chạy ngang: ô bên = Ô DƯỚI; chéo trước / sau = ô dưới của ô kế / ô vừa qua.
# Chính ô đang ở và ô ngay trước mặt thì luôn phải trống (không nằm trong bảng). Rẽ ở giao điểm = phải qua luật của CẢ hai chặng. Từ giữa ô chạy vuông góc ra một đường thì ô bên phải trống thật dù bảng ghi "còn".
# ĐO XONG 23/12/2026 (183 bản ghi, 2,52 triệu mẫu; tai_lieu/phan_tich/20261223_luat_va_vat.md): khung va vật 40 x 40 không lấn được vào ô chặn dù 1 px, nên bảng dưới ĐÚNG cho vật nằm sẵn. Bom hiện ra lúc khung đang đè thì được MIỄN cả ba vị trí (mã MIEN, xem o_khung).
# "mon_hai" = ô có món hại (đi lên được nhưng não cấm). Đổi bảng lúc đang chạy: dat_luat(bang).
LUAT_CU = {
    ("trai", "tuong"): (0, 0, 0), ("trai", "thung"): (0, 0, 0), ("trai", "bom"): (0, 0, 0), ("trai", "mon_hai"): (0, 0, 0),
    ("phai", "tuong"): (0, 0, 0), ("phai", "thung"): (0, 0, 0), ("phai", "bom"): (0, 0, 0), ("phai", "mon_hai"): (0, 0, 0),
    ("duoi", "tuong"): (0, 0, 0), ("duoi", "thung"): (0, 0, 0), ("duoi", "bom"): (0, 0, 0), ("duoi", "mon_hai"): (0, 0, 0)}
LUAT = LUAT_CU                                             # bảng đang dùng
VAT = (None, "tuong", "thung", "bom", "mon_hai", None)     # mã vật trong Mang.vat: 0 trống, 5 = miễn (bom / món dưới chân, đang đi ra)
MIEN = 5
_CO_D, _CO_N, _QUA_G = {}, {}, {}                          # luật đã dịch: (mã ô mình, mã ô bên) -> 0 | 1 | 2; (bên, mã 4 ô) -> (0 | 1 | 2 | 3, các cặp hướng vào * 4 + hướng ra được phép)
BEN_CON = False                                            # bảng có dòng nào "ô bên chặn mà còn đường" không


def dat_luat(bang):
    """dùng bảng luật va vật `bang`; dịch sẵn ra bảng tra theo mã ô"""
    global LUAT, BEN_CON
    LUAT = bang; BEN_CON = any(z[0] for z in bang.values())
    con = lambda duong, v, vt: v == 0 or v == MIEN or bool(bang[duong, VAT[v]][vt])
    for p in (0, 1):
        for a in range(6):
            for b in range(6):
                z = 0 if a not in (0, MIEN) or not con("trai" if p else "phai", b, 0) else 2 if MIEN in (a, b) else 1; _CO_D[p, a, b] = z
                if not p: _CO_N[a, b] = 0 if a not in (0, MIEN) or not con("duoi", b, 0) else 2 if MIEN in (a, b) else 1
    def chang(p, o, h):                                    # một chặng đi qua giao điểm theo hướng h; o = mã 4 ô (trái trên, phải trên, trái dưới, phải dưới)
        if h > 1: minh, ben, duong = (o[p], o[2 + p]), (o[1 - p], o[3 - p]), "trai" if p else "phai"
        else: minh, ben, duong = (o[0], o[1]), (o[2], o[3]), "duoi"
        truoc = 1 if h in (0, 2) else 0; return all(v in (0, MIEN) for v in minh) and con(duong, ben[truoc], 1) and con(duong, ben[1 - truoc], 2)
    for p in (0, 1):
        for k in range(6 ** 4):
            o = (k // 216, k // 36 % 6, k // 6 % 6, k % 6)
            if not any(o): _QUA_G[(p, *o)] = 1, frozenset(range(16)); continue
            m = MIEN in o; duoc = frozenset(h * 4 + h2 for h in range(4) for h2 in range(4) if chang(p, o, h) and chang(p, o, h2))      # bom còn bị khung 40 đè (MIEN) thì đi hướng nào cũng được, rẽ cũng được
            _QUA_G[(p, *o)] = (0 if not duoc else 2 if m else 3), duoc


dat_luat(LUAT)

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


def _tap_nguy(x, y, ex, ey, chay=None):
    """các bộ ô NHỎ NHẤT (c, r) mà cùng cháy thì thân ở (x ± ex, y ± ey) có chỗ >= 316 px². chay = chỉ xét các ô này (những ô có lịch tia)"""
    c0, c1 = int((x - 16 - ex) // 40), int((x + 16 + ex - 1e-6) // 40); r0, r1 = int((y + 4 - ey) // 40), int((y + 19 + ey - 1e-6) // 40)
    o = [(c, r) for r in range(r0, r1 + 1) for c in range(c0, c1 + 1) if chay is None or (c, r) in chay]
    if not o: return ()
    goc = [(x + a, y + b) for a in {-ex, ex} for b in {-ey, ey}]; S = [{q: _dien_tich(gx, gy, *q) for q in o} for gx, gy in goc]; ra = []
    for k in range(1, len(o) + 1):
        for bo in combinations(o, k):
            if any(set(z) <= set(bo) for z in ra): continue
            if any(sum(s[q] for q in bo) >= NGUONG for s in S): ra.append(bo)
    return ra


def _tap_doan(diem, ex, ey, buoc=1.0, chay=None):
    """đi thẳng qua các điểm -> {bộ ô: [px đầu, px cuối] trên quãng mà bộ đó làm dính}. ex, ey = lệch NGANG so với đường phải chịu được (dọc theo hướng đi thì không cần)"""
    ra = {}; d0 = 0.0
    for (x0, y0), (x1, y1) in zip(diem, diem[1:]):
        dai = abs(x1 - x0) + abs(y1 - y0); n = max(int(dai / buoc + 0.999), 1); ngang = abs(x1 - x0) > abs(y1 - y0); a, b = (0.0, ey) if ngang else (ex, 0.0)
        for k in range(n + 1):
            for bo in _tap_nguy(x0 + (x1 - x0) * k / n, y0 + (y1 - y0) * k / n, a, b, chay):
                d = d0 + dai * k / n; z = ra.get(bo)
                if z is None: ra[bo] = [d, d]
                else: z[1] = d
        d0 += dai
    return ra


def _doan_chay(diem, ex, ey, chay):
    """như _tap_doan nhưng chỉ xét các ô chỉ số trong `chay` (ô có lịch tia) và GIẢI ra chỗ chạm 316 px² chứ không dò từng px: chạy mỗi nhịp nên phải nhanh -> {bộ ô chỉ số: [px đầu, px cuối]}"""
    ra = {}; d0 = 0.0
    for (x0, y0), (x1, y1) in zip(diem, diem[1:]):
        dai = abs(x1 - x0) + abs(y1 - y0); ngang = abs(x1 - x0) > abs(y1 - y0); e = ey if ngang else ex
        for lech in (-e, e) if e else (0.0,):
            if ngang:                                          # bề cao thân trên từng hàng không đổi suốt đoạn
                y = y0 + lech; k = int((y + 4) // 40); b = y + 19 - k * 40 - 40; co_dinh = ((k, 15.0),) if b <= 0 else ((k, 15.0 - b), (k + 1, b)); a0, da, rong, lui = x0, x1 - x0, 32.0, 16.0
            else: x = x0 + lech; k = int((x - 16) // 40); b = x + 16 - k * 40 - 40; co_dinh = ((k, 32.0),) if b <= 0 else ((k, 32.0 - b), (k + 1, b)); a0, da, rong, lui = y0, y1 - y0, 15.0, -4.0
            dau, cuoi = a0 - lui, a0 + da - lui; lo, hi = (dau, cuoi) if dau <= cuoi else (cuoi, dau)
            for k in range(int(lo // 40), int(hi // 40) + 1):  # mép đầu thân nằm trong ô thứ k (dọc hướng đi): phần b px lấn sang ô k + 1, còn lại ở ô k; diện tích của một bộ ô bậc nhất theo b
                s0, s1 = max(lo, k * 40.0), min(hi, k * 40.0 + 40); goc = k * 40.0 + 40 - rong; O = []
                for u in (k, k + 1):                           # các nhóm ô cháy của ô k, ô k + 1: (bộ, tổng bề ngang)
                    L = [(w * COT + u if ngang else u * COT + w, q) for w, q in co_dinh if (0 <= u < COT and 0 <= w < HANG if ngang else 0 <= w < COT and 0 <= u < HANG)]; L = [z for z in L if z[0] in chay]
                    O.append([((), 0.0)] + [((i,), q) for i, q in L] + ([((L[0][0], L[1][0]), L[0][1] + L[1][1])] if len(L) == 2 else []))
                cu = []
                for A, qa in O[0]:
                    for B, qb in O[1]:
                        if not A and not B or max(qa, qb) * rong < NGUONG: continue
                        if not B: u, w = s0, goc + (qa * rong - NGUONG) / qa                   # cả đoạn trước khi lấn, rồi tới lúc phần còn lại hết đủ 316
                        elif not A: u, w = goc + NGUONG / qb, s1
                        elif qa * rong >= NGUONG and qb * rong >= NGUONG: u, w = goc, s1
                        elif qa > qb: u, w = goc, goc + (qa * rong - NGUONG) / (qa - qb)
                        else: u, w = goc + (NGUONG - qa * rong) / (qb - qa), s1
                        u = max(u, s0); w = min(w, s1)
                        if u > w: continue
                        t = A + B
                        if any(set(z) <= set(t) and p <= u and q >= w for z, p, q in cu): continue
                        cu.append((t, u, w)); u, w = sorted((d0 + abs(u - dau), d0 + abs(w - dau))); z = ra.get(t)
                        if z is None: ra[t] = [u, w]
                        else: z[0] = min(z[0], u); z[1] = max(z[1], w)
        d0 += dai
    return ra


_NHO_DOAN = {}


def _bo_doan(diem, ex, ey):
    """hình học thuần của một đoạn (không đọc lịch tia): [(số của bộ ô, px đầu, px cuối)]. Cùng một chỗ thân thì nhiều sân, nhiều bậc, nhiều lần hỏi trong nhịp dùng chung"""
    k = (*diem, ex, ey); z = _NHO_DOAN.get(k)
    if z is None:
        if len(_NHO_DOAN) > 6000: _NHO_DOAN.clear()
        xs, ys = [p[0] for p in diem], [p[1] for p in diem]
        z = _NHO_DOAN[k] = [(_id_bo(b), d0, d1) for b, (d0, d1) in _doan_chay(diem, ex, ey, set(o_vung(min(xs) - 20, min(ys), max(xs) + 20, max(ys) + 23))).items()]
    return z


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
                        ma = ("cat", s, duoi, k); CAT[n].append((m, q, sum(abs(a[0] - b[0]) + abs(a[1] - b[1]) for a, b in zip(q, q[1:])), ma, (c, r), nut_g(gc, gr, 0 if s > 0 else 1), _huong(q[0], q[1]), _huong(q[-2], q[-1])))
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


def _mat(o):
    """tập ô -> mặt nạ bit"""
    z = 0
    for i in o: z |= 1 << i
    return z


def _mat_na():
    """mặt nạ ô của từng cạnh / nút / lần cắt: không ô nào trong đó có lịch tia thì khỏi tính giờ. Gộp luôn cờ `vg` = nút mà cạnh này đi vào / ra theo hướng VUÔNG GÓC với đường của nó (xem Mang.ho)"""
    bo_canh = lambda ma, goc: _mat(i for k in _KHUON[ma] for bo, _, _ in k for i in (_dich_bo(bo, *goc) or ()))
    for n in range(TONG):
        ten, c, r = _ten_nut(n)
        MAT_NUT.append(_mat(i for k in _KHUON_NUT[ten] for bo in k for i in (_dich_bo(bo, c, r) or ())))
        MAT_TROI.append(_mat(i for h in range(4) for b in range(3) for h2 in range(5) for bo in _KHUON_TROI[ten, h, b, h2] for i in (_dich_bo(bo, c, r) or ())) if n >= NO else 0)
        O_GAN.append(tuple(o_vung(VT[n][0] - 40, VT[n][1] - 36, VT[n][0] + 40, VT[n][1] + 43))); MAT_GAN.append(_mat(o_vung(VT[n][0] - 40, VT[n][1] - 36, VT[n][0] + 40, VT[n][1] + 43)))
        KE[n] = [(h, m, dai, ma, goc, bo_canh(ma, goc), tuple(w for w in (n, m) if _D <= w < _N and h < 2 or _N <= w < _G and h > 1)) for h, m, dai, ma, goc in KE[n]]
        CAT[n] = [(*z, bo_canh(z[3], z[4])) for z in CAT[n]]


def o_vung(x0, y0, x1, y1):
    return [r * COT + c for r in range(max(int(y0 // 40), 0), min(int(y1 // 40), HANG - 1) + 1) for c in range(max(int(x0 // 40), 0), min(int(x1 // 40), COT - 1) + 1)]


MAT_NUT, MAT_TROI, MAT_GAN, O_GAN = [], [], [], []
YEN_TRUOC = 0.3                                            # s: ô quanh đó chưa cháy trong chừng này sau lúc tới thì mọi biên (0,02 + T_TROI + trễ phím + quãng trôi 24 px + 2 khung) đều không chạm
KHONG = []                                                 # "không khoảng nào", dùng chung: KHÔNG được sửa tại chỗ
_mat_na()
_NHO = {}


_ID_BO, _O_BO, _M_BO = {}, [], []                          # mỗi bộ ô một số thứ tự: tra bằng số nhanh hơn băm lại cả bộ mỗi lần


def _id_bo(bo):
    i = _ID_BO.get(bo)
    if i is None: i = _ID_BO[bo] = len(_O_BO); _O_BO.append(bo); _M_BO.append(_mat(bo))
    return i


def _bo_that(kho, khoa, goc):
    """khuôn (bộ ô, px đầu, px cuối) | (bộ ô,) đã dời về ô `goc` -> [(số của bộ, px đầu, px cuối)] | [số của bộ]; nhớ mãi vì mạng cố định"""
    k = (khoa, goc); z = _NHO.get(k)
    if z is None:
        L = [(_id_bo(b_), *w[1:]) for w in kho if (b_ := _dich_bo(w[0], *goc))]; z = _NHO[k] = L if L and len(L[0]) > 1 else tuple([w[0] for w in L])
    return z


_NHO_VET, _NHO_LO, _BO_NUT, _BO_TROI = {}, {}, {}, {}
_RA_O = [[((r + b) * COT + c + a, ((c * 40 + 40 - VT[n][0]) if a > 0 else (VT[n][0] - c * 40) if a < 0 else (r * 40 + 36 - VT[n][1]) if b > 0 else (VT[n][1] + 4 - r * 40))) for a, b in VEC if 0 <= c + a < COT and 0 <= r + b < HANG] for n in range(TONG) for c, r in ((XEP[n] % COT, XEP[n] // COT),)]      # mỗi nút: (ô kề, px từ nút tới ranh với ô đó, theo điểm xếp ô)
_KE_O = [[(r + b) * COT + c + a for a, b in VEC if 0 <= c + a < COT and 0 <= r + b < HANG] for r in range(HANG) for c in range(COT)]
_QUANH = [[(r + b) * COT + c + a if 0 <= c + a < COT and 0 <= r + b < HANG else -1 for b in (-1, 0, 1) for a in (-1, 0, 1)] for r in range(HANG) for c in range(COT)]      # 9 ô quanh mỗi ô
_GAN_LOI = [[n for n in range(TONG) if abs(VT[n][0] - i % COT * 40 - 20) < LOI and abs(VT[n][1] - i // COT * 40 - 20) < LOI] for i in range(NO)]      # các nút nằm trong lõi của bom ở ô i


def _bo_vet(L, e):
    """số của các bộ ô làm dính trên vệt L (lệch thêm e px). Nhớ theo hình vệt trong ô: cùng hình thì chỉ dời ô"""
    c, r = int(L[0][0] // 40), int(L[0][1] // 40); k = (e, tuple([(floor((x - c * 40) * 100.0 + 0.5) / 100.0, floor((y - r * 40) * 100.0 + 0.5) / 100.0) for x, y in L])); z = _NHO_VET.get(k)
    if z is None:
        if len(_NHO_VET) > 20000: _NHO_VET.clear()
        q = [(x + 160, y + 160) for x, y in k[1]]; xs, ys = [p[0] for p in q], [p[1] for p in q]
        z = _NHO_VET[k] = [tuple((i % COT - 4, i // COT - 4) for i in bo) for bo in _doan_chay(q, e, e, set(o_vung(min(xs) - 20, min(ys), max(xs) + 20, max(ys) + 23)))], {}
    ra = z[1].get((c, r))
    if ra is None: ra = z[1][c, r] = tuple([_id_bo(b) for bo in z[0] if (b := _dich_bo(bo, c, r))])
    return ra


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


def _khoa(x): return floor(x * 1e5 + 0.5)                     # giá quy ra số nguyên phần trăm nghìn giây: ngang nhau tới 5 số lẻ thì phân xử bằng thước khác


def _o_xep(x, y): return min(max(int((y + 4) // 40), 0), HANG - 1) * COT + min(max(int(x // 40), 0), COT - 1)


def gia_doi(s): return s + max(0.0, s - DOI_RE) * (GIA_DOI - 1.0) + max(0.0, s - CHO_NGAN)


class _Do:
    """kết quả "tìm CHƯA xong" (hết trần nút): sai khi hỏi `if z`, nhưng khác None (None = đã tìm HẾT mà không có)"""
    def __bool__(self): return False
    def __repr__(self): return "DO"


DO = _Do()


class Diem:
    """một điểm của tuyến: nút (hoặc -1), chỗ, giờ tới, giờ rời, hướng chạy để tới đây"""
    __slots__ = ("n", "x", "y", "den", "roi", "h")
    def __init__(self, n, x, y, den, roi, h): self.n, self.x, self.y, self.den, self.roi, self.h = n, x, y, den, roi, h
    @property
    def doi(self): return self.den + DOI_KE < self.roi < INF      # tuyến định ĐỢI ở điểm này (không phải chỉ là chạy nhanh hơn dự tính vài ms)
    def __repr__(self): return "%s%s(%.0f,%.1f)h%s@%.3f" % (loai(self.n) if self.n >= 0 else "-", XEP[self.n] if self.n >= 0 else "", self.x, self.y, self.h, self.den)


class Tuyen:
    """d = [Diem]; k = điểm đang chạy tới (LaiRay tăng); kd = chỉ số điểm đầu tiên nằm ở ô đích; bac = bậc an toàn đã dùng; dich = ô đích; bi = không tìm được đường an toàn"""
    def __init__(self, d, dich, kd=None, bac=0, bi=False): self.d, self.dich, self.kd, self.bac, self.bi = d, dich, kd if kd is not None else len(d) - 1, bac, bi; self.k = 0; self.lech = False; self.cho = None; self.goc = None; self.no = 0; self.moi = True; self.cuu = False; self.nhich_duoc = self.yen = self.con_gio = self.ra_duoc = None; self._du = None; self.tinh_du = None; self.luc = None; self.ben = None; self.it = INF; self.tru = frozenset(); self.vet = None; self.len_vach = None; self.o_dich = self.tai_cho = False; self.sat_phim = None; self.ve_kip = self.dam_loi = self.vet_sat = self.con_song = None; self.truc = self.ve = (); self.di_that = None; self.khung = None; self.bac_tu = None; self.lui = 0.0; self.doi = None; self.song = None; self.hen = None; self.da_re = False      # hen = điểm mà LaiRay đã HẸN GIỜ bấm rẽ; da_re = phím hẹn đó đã gửi, TheoRay đã chuyển k sang đoạn kế; song = phím phải nhích ngay để sống (Mang.sua_song); doi = (điểm phải đợi, px tối thiểu phải cách nó khi đảo phím, hướng chạy tới nó) | None, TheoRay ghi mỗi nhịp; lui = px xa điểm đó nhất được lùi tới (0 = không nhích được); cho = giờ rời chỗ xuất phát `goc`; no = đích mới chưa có tuyến (đếm nhịp để thử lại); moi = LaiRay chưa chạy nhịp nào
    def bac_thuoc(self, h):
        """bậc phải đưa vào Mang.vet_chong(bac=) khi xét phím h lúc đang theo tuyến này: 2 nếu tuyến sống nhờ bớt biên VÀ h đúng là phím kế tiếp của tuyến, còn lại 0. Cửa phím của não phải dùng ĐÚNG số này.
        Phím khác (nhất là đứng yên) giữ biên đủ: tuyến bậc 2 không còn giây nào để phí"""
        if self.sat_phim == (h,): return 2                                                      # LaiRay vừa giữ phím này ở biên sát giờ vì mọi phím thay thế đều hết lối: cửa của não phải xét cùng biên
        return 2 if self.bac == 2 and not self.bi and not self.cuu and h is not None and h == next((p.h for p in self.d[self.k:] if p.h is not None), None) else 0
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
            if p.doi and p.roi > now + max(con, 0.0) / v + DOI_KE: return q, con
        return None, 0.0
    @property
    def du(self):
        """giây trễ thêm được mà cả tuyến vẫn sống (R5); chỉ tính khi có người hỏi (~0,2 ms), nhớ lại"""
        if self._du is None and self.tinh_du is not None: self._du = self.tinh_du()
        return self._du
    def phai_doi(self, now):
        """tổng số giây tuyến còn bắt ĐỨNG ĐỢI TIA trước khi tới đích (ray nhận tuyến đợi tới 4 s): nơi gọi thấy lâu thì đổi đích"""
        return _cho_lau(self, now)
    def dang_cat(self):
        """đang ở trong KHÚC CẮT MỘT Ô (từ lúc rời đường này tới lúc lên đường kia) không: đừng đổi ý giữa chừng (R8)"""
        d = self.d; k = self.k; return k < len(d) and (d[k].n < 0 or k > 0 and d[k - 1].n < 0) and any(p.n >= 0 for p in d[:k])
    def toi_luc(self):
        """giờ tới ô đích (điểm kd). Đang có hẹn thì là giờ tính lại MỖI NHỊP từ chỗ thân đang ở"""
        return self.d[self.kd].den if self.luc is None else self.luc
    def o(self, x=None, y=None, now=None):
        """[(ô bom rơi, giờ vào, giờ rời)] theo điểm xếp ô P = (x, y + 4) của cả tuyến; (x, y, now) = chỗ + giờ xuất phát (không có thì từ điểm đầu). Ô cuối: rời = INF (R5)"""
        ra = []; d = self.d; ten = lambda a, b: int((b + 4) // 40) * COT + int(a // 40)
        if x is None: x, y = d[0].x, d[0].y; t = d[0].roi if d[0].roi < INF else d[0].den; bd = 1
        else: t = max(now, self.cho or now); bd = self.k
        o = ten(x, y); vao = now if now is not None else d[0].den
        for q in range(bd, len(d)):
            p = d[q]; dai = abs(p.x - x) + abs(p.y - y)
            if dai > 1e-6:
                doc = abs(p.y - y) > abs(p.x - x); a, b = (y + 4, p.y + 4) if doc else (x, p.x); L = [40.0 * j for j in range(int(min(a, b) // 40) + 1, int(max(a, b) // 40) + 1)]
                for w in L if b > a else L[::-1]:                  # các kẻ ô trên đoạn này
                    luc = t + (p.den - t) * abs(w - a) / dai; ra.append((o, vao, luc)); u = w + (1e-3 if b > a else -1e-3); o = ten(x, u - 4) if doc else ten(u, y); vao = luc
            x, y = p.x, p.y; t = max(p.den, min(p.roi, 1e18))
        ra.append((o, vao, INF)); return [z for z in ra if z[2] > z[1]]
    def so_re(self): h = [p.h for p in self.d[self.k:]]; return sum(a != b for a, b in zip(h, h[1:]))


def _cho_lau(t, now=None):
    """tổng số giây tuyến này bắt đứng đợi trước khi tới đích"""
    return sum([max(p.roi - max(p.den, now or 0.0), 0.0) for p in t.d[t.k:t.kd] if p.doi]) + (max(t.cho - now, 0.0) if now is not None and t.cho is not None else 0.0)


def _uoc_o(XA, n):
    """px ít nhất phải đi từ nút n tới một ô đích, XA[i] = số ô phải đi từ ô i tới ô đích gần nhất: kề ô đích thì là quãng tới ranh với nó, xa hơn thì băng trọn các ô ở giữa"""
    d = XA[XEP[n]]
    return 0.0 if d <= 0 else (d - 1) * 40.0 if d > 1 else min([q for j, q in _RA_O[n] if XA[j] <= 0])


class Mang:
    """HỎI NHANH cho nơi gọi (R1-R8, ke_hoach_noi_ray.md mục 4): tu_san | thoat | toi | phim_song | Tuyen.du, .o(), .dang_cat() | TheoRay.nhip(hen=), .bo(). Tìm chưa xong thì trả DO (sai khi hỏi `if`), tìm hết mà không có thì None: không bao giờ trộn. Đếm nút, không đồng hồ, không ngẫu nhiên.
    mạng đường của MỘT nhịp. di[i] = ô i đi được (không tường / thùng / món hại); bong = ô có bom (kể cả lệnh Space chưa hiện); khoang[i] = [(từ, tới)] giờ ô i nguy; v = px/s; mien = ô có bom mà khung 40 đang đè (o_khung), hoặc món hại dưới chân: được đi ra, đi dọc, rẽ; rời hẳn thì mất"""
    def __init__(self, di, bong, khoang, now, v, mien=(), luoi=None, gap=False, troi=1.0, toc=None):
        """luoi = lưới ký tự "1" tường, "2" thùng (có thì LUAT mới phân biệt được tường / thùng / món hại; không có thì coi mọi ô không đi được là tường).
        gap = lịch đã thu biên sẵn (sân gấp của San): cấm bậc an toàn 2, vì bậc đó còn thu thêm 40 ms.
        troi = phần trễ phím phải tính cho cú bấm đầu: 1 = bấm THẬT ngay bây giờ; 0 = câu hỏi "giả sử" (nơi gọi đã đẩy thân đi trước, hoặc now ở tương lai): không có phím nào đang trôi, không được cộng lần nữa"""
        self.toc = toc or v; self.tru = frozenset(); self.gap = gap; self.tre_doi, self.tre_dung = TRE_DOI * troi, TRE_DUNG * troi; self.phim_cu = None      # phim_cu = (phím bấm TRƯỚC phím đang giữ, còn có thể ăn chừng này giây) | None, TheoRay ghi
        self.now, self.v, self.khoang = now, v, [tuple(k) if k else KHONG for k in khoang]; self.mien = frozenset(mien); self.mo = [bool(d) for d in di]
        for i in bong: self.mo[i] = False
        self.vat = vat = [0 if m else 1 for m in self.mo]                          # mã vật từng ô, xem VAT
        for i, m in enumerate(self.mo):
            if not m: vat[i] = MIEN if i in self.mien else 3 if i in bong else 1 if luoi is None else {"1": 1, "2": 2}.get(luoi[i], 4)
        self.nut = 0; self._bo = {}; self._nut = {}; self._canh = {}; self._co = [None] * TONG; self._troi = {}; self._bd = None; self._xp = {}; self._cd = {}; self._xa_ = {}; self._sq = {}; self._cr = {}; self._noi_ke = {}; self._sc = None; self._sh = {}; self._tg = {}; self._bom = set(bong); self._de_vo = [(i, g) for i, u in enumerate(vat) if (u in (2, 3) or u == MIEN and i in self._bom) and (g := self._gio_vo(i, u)) < INF]; self.lua = _mat(i for i, k in enumerate(khoang) if k)      # lua = mặt nạ các ô có lịch tia
        B = sorted(i for i in self.mien if i in self._bom)[:8]; self._lb = [(i % COT * 40 + 20.0, i // COT * 40 + 20.0) for i in B]; self._lm = None; self._q = 0      # các quả đang miễn có lõi; _lm[nút] = mặt nạ quả mà nút nằm trong lõi
        if B: self._lm = lm = bytearray(TONG); [lm.__setitem__(n, lm[n] | 1 << k) for k, i in enumerate(B) for n in _GAN_LOI[i]]

    @classmethod
    def tu_san(cls, san, cho=(), x=None, y=None, mien=(), troi=1.0, lan=(), toc=None, vo=None):
        """từ San của nao/duong.py (sân thật, sân thử, sân gấp, san.now ở tương lai đều được; không giữ gì của `san`, không sửa nó).
        cho = ô đã bấm Space mà bom chưa hiện. (x, y) = chỗ thân: bom bị khung 40 đè và món hại dưới chân được miễn. mien = thêm các ô bom được miễn: quả SẮP THẢ ở ô thân sẽ đứng, không phải chỗ đứng lúc này. troi: xem __init__.
        San.cam_qua (bom không chắc giờ nổ / chỗ nổ): các ô ấy coi như ĐANG cháy tới hết đợt, trừ ô thân đang đè (còn phải ra khỏi đó).
        lan = mọi ô trên đường bom đang lăn (từ chỗ nó tới chỗ sẽ dừng): chặn hết, KHÔNG miễn dù khung đang đè. toc = px/s THẬT của thân (San.v có thể đã nhân 0,96), chỉ dùng cho vet_chong.
        vo = {ô thùng: giờ sớm nhất nó vỡ} theo lịch nổ của não (không có thì ray tự suy từ ô kề sắp cháy)"""
        b = set(san.bong) | set(cho); lan = set(lan); luoi = getattr(san, "luoi", None); mi = set(mien); than = set()
        if x is not None: than = set(o_than(x, y)); mi |= b & set(o_khung(x, y)) | {q for q in than if not san.di[q] and q not in b and luoi is not None and luoi[q] == "0"}
        mi -= lan; b |= lan; kh = san.khoang; cq = set(getattr(san, "cam_qua", ())) - than
        if cq:
            kh = list(kh)
            for q in cq:
                if kh[q]: kh[q] = [(san.now - 1.0, kh[q][-1][1])]
        m = cls(san.di, b, kh, san.now, san.v, mi, luoi, bool(getattr(san, "gap_bien", False)), troi, toc)
        if vo: g = dict(m._de_vo); m._de_vo = [(i, min(g.get(i, INF), vo.get(i, INF))) for i in sorted({*g, *(i for i in vo if m.vat[i] == 2)})]
        return m

    # ---- vật cản
    def co(self, n):
        """nút dùng được theo LUAT: 1 = được, 2 = chỉ nhờ miễn (bom dưới chân), 3 = giao điểm thiếu ô nhưng bảng luật còn cho qua vài hướng (hỏi `qua`), 0 = không"""
        z = self._co[n]
        if z is None:
            vat = self.vat; o = O4[n]
            if n < _D: z = 1 if not vat[o[0]] else 2 if vat[o[0]] == MIEN else 0
            elif n < _N: p = (n - _D) & 1; z = _CO_D[p, vat[o[p]], vat[o[1 - p]]]
            elif n < _G: z = _CO_N[vat[o[0]], vat[o[1]]]
            else: z = _QUA_G[(n - _G) & 1, vat[o[0]], vat[o[1]], vat[o[2]], vat[o[3]]][0]
            self._co[n] = z
        return z

    def qua(self, n, h, h2):
        """vào giao điểm n theo hướng h rồi ra theo hướng h2 (h2 == h: đi thẳng) có được không"""
        o = O4[n]; vat = self.vat; return h * 4 + h2 in _QUA_G[(n - _G) & 1, vat[o[0]], vat[o[1]], vat[o[2]], vat[o[3]]][1]

    def ho(self, *nut):
        """các nút này (D / N) có trống thật cả hai bên không: từ giữa ô chạy vuông góc ra đường, hay đổi bên kẻ, thì ô bên phải trống dù bảng ghi "còn đường" """
        return not BEN_CON or all(self.vat[i] in (0, MIEN) for n in nut if _D <= n < _G for i in O4[n])

    def nut_dich(self, i):
        """các nút trên đường của ô i; ô không có đường nào thì giữa ô"""
        L = [n for n in _DAY[i] if n < _G and self.co(n) == 1]; return L or ([i] if self.co(i) == 1 else [])

    def _qua_o(self, o, vao, h):
        """ĐI THẲNG qua giữa ô o (lý do 1): vào bằng hướng `vao`, ra bằng hướng h; chỉ khi CẢ HAI phía đều không có đường nối liền (phía nào cũng thiếu ít nhất một giao điểm). Chỉ vì VẬT CẢN, không vì tia. Rẽ ở giữa ô = cắt một ô, xem CAT"""
        if vao is None or vao > 3: return True                # điểm bắt đầu
        c, r = o % COT, o // COT
        if vao != h: return False
        if h < 2: return not any(0 <= q < 12 and 0 < c < 14 and self.qua_het(nut_g(c - 1, q, 1), h) and self.qua_het(nut_g(c, q, 0), h) for q in (r - 1, r))
        return not any(0 <= q < 14 and 0 < r < 12 and self.qua_het(nut_g(q, r - 1, p), h) and self.qua_het(nut_g(q, r, p), h) for q, p in ((c - 1, 1), (c, 0)))

    def phai_cat(self, gd, h2, h3):
        """khúc cắt (vào theo h2, ra theo h3) thay cho rẽ ở giao điểm gd (tới theo h3 rồi rẽ h2): chỉ được cắt khi luật không cho rẽ ở đó"""
        z = self.co(gd); return z == 0 or z > 1 and not self.qua(gd, h3, h2)

    def qua_het(self, n, h):
        """đi thẳng qua giao điểm n theo hướng h được"""
        z = self.co(n); return z == 1 or z > 1 and self.qua(n, h, h)

    # ---- tia
    def _khoang_bo(self, i, noi):
        """bộ ô số i cùng cháy lúc nào"""
        k = 2 * i + 1 if noi else 2 * i; z = self._bo.get(k)
        if z is None:
            if _M_BO[i] & ~self.lua: z = KHONG                                                # có ô không có lịch tia: không bao giờ cháy đủ bộ
            else: bo = _O_BO[i]; z = [(a + noi, b) for a, b in (self.khoang[bo[0]] if len(bo) == 1 else _giao([self.khoang[i] for i in bo])) if b > a + noi]
            self._bo[k] = z
        return z

    def _cac_khoang(self, ids, noi, som):
        """[(từ - som, tới)] của mọi bộ ô trong ids"""
        ra = []; co = self._bo; le = 1 if noi else 0
        for i in ids:
            z = co.get(2 * i + le)
            if z is None: z = self._khoang_bo(i, noi)
            if z: ra += [(a - som, b) for a, b in z]
        return ra

    def nguy(self, n, bac=0):
        """các khoảng giờ mà ĐỨNG ở nút n là dính"""
        if not MAT_NUT[n] & self.lua: return KHONG
        k = (n, bac); z = self._nut.get(k)
        if z is None:
            _, _, du, noi = BAC[bac]; ids = _BO_NUT.get(k)
            if ids is None: ten, c, r = _ten_nut(n); ids = _BO_NUT[k] = _bo_that([(bo,) for bo in _KHUON_NUT[ten][min(bac, 1)]], (ten, min(bac, 1)), (c, r))
            z = self._nut[k] = _gop(self._cac_khoang(ids, noi, du))
        return z

    def troi(self, n, h, bac, h2=4):
        """các khoảng giờ KHÔNG được rẽ ở nút n từ hướng h sang h2: thân trôi quá / hụt vài px (và giữ độ lệch đó ~24 px đầu của đoạn mới) là dính"""
        if not MAT_TROI[n] & self.lua: return KHONG
        k = (n, h, bac, h2); z = self._troi.get(k)
        if z is None:
            ids = _BO_TROI.get(k)
            if ids is None: ten, c, r = _ten_nut(n); ids = _BO_TROI[k] = _bo_that([(bo,) for bo in _KHUON_TROI[ten, h, bac, h2]], (ten, h, bac, h2), (c, r))
            z = self._troi[k] = _gop(self._cac_khoang(ids, BAC[bac][3], T_TROI))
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
            ra += [(u - d0 / self.v, w - d0 / self.v) for u, w in self._lo_tai(b[0], b[1], h, bac)]
            for e in (-du, qua / 2, qua):
                x, y = b[0] + VEC[h][0] * e, b[1] + VEC[h][1] * e; ra += [(u - T_TROI - d0 / self.v, w - d0 / self.v) for u, w in self.cam_doan([(x, y), (x + VEC[h2][0] * xa, y + VEC[h2][1] * xa)], bac, (0.0, 0.0))]
        return _gop(ra)

    def nhich_duoc(self, x, y, h, px=15.0, le=0.0):
        """nhích một nhịp theo hướng h (có khi trôi tới `px`) có an toàn trong 0,15 s tới không; tính cả lúc game kéo / trượt thân vì vật cản. le = px lệch thêm phải chịu được theo trục kia (phím cũ / phím sau còn đẩy thân theo trục đó)"""
        return self.vet_yen(x, y, h, px, self.now + 0.15, le)

    def ve_kip(self, x, y, h, px, p):
        """đang đợi ở điểm p mà đi tuần thêm `px` theo hướng h: cả quãng đó và đường quay về p còn yên cho tới lúc đã về lại p không (`nhich_duoc` chỉ nhìn trước 0,15 s: rời chỗ yên duy nhất rồi hết đường về)"""
        u = (x + VEC[h][0] * px, y + VEC[h][1] * px); xa = px + abs(u[0] - p.x) + abs(u[1] - p.y)
        if self._lb and self.trong_loi(p.x, p.y) & ~self.trong_loi(*u): return False
        return self.vung_yen([u, (x, y), (p.x, p.y)], 1, self.now, self.now + xa / self.v + 2 * self.tre_doi + 0.025, (0.3, 0.3))

    # ---- VỆT THẬT: giữ một phím thì thân đi qua đâu, theo luật va vật đo 23/12 (kéo, trượt), không phải theo tuyến
    def _gio_vo(self, i, u):
        """giờ sớm nhất vật ở ô i có thể biến mất: bom theo lịch của ô nó; THÙNG thì lịch của não không ghi ô thùng (tia dừng trước thùng), nên lấy giờ ô kề nó bắt đầu cháy"""
        kh = self.khoang; g = kh[i][0][0] if kh[i] else INF
        return min([g] + [kh[j][0][0] for j in _KE_O[i] if kh[j]]) if u == 2 else g

    def the_gioi(self, toi):
        """các SÂN có thể gặp từ giờ tới giờ `toi`: vật như lúc này; bom đang miễn đã hết miễn (thành tường); bom / thùng sẽ nổ trước `toi` đã mất, nổ LỆCH GIỜ thì mỗi mốc nổ một sân (quả trước đã mất, quả sau còn) -> [bytearray ô nào chặn]. Món hại không chặn thân"""
        mat = tuple(i for i, g in self._de_vo if g <= toi); z = self._tg.get(mat)
        if z is None:
            goc = bytearray(1 if v in (1, 2, 3) else 0 for v in self.vat); z = [goc]              # 0 trống | 1 chặn cả ô | 2 bom đang miễn: chỉ cái LÕI của nó chặn (LOI px, xem vet)
            for i in self.mien:
                if i in self._bom: goc[i] = 2
            if self.mien:
                b = bytearray(goc)
                for i in self.mien: b[i] = 1 if i in self._bom else 0
                if b != goc: z.append(b)
            for t in sorted({g for _, g in self._de_vo if g <= toi}):
                b = bytearray(goc)
                for i, g in self._de_vo:
                    if g <= t: b[i] = 0
                z.append(b)
            self._tg[mat] = z
        return z

    @staticmethod
    def vet(x, y, h, px, tuong):
        """giữ phím h thêm `px` thì thân đi qua các điểm nào (nhiều ô). Tới giữa ô thì game mới xét vật cản: ô trước chặn thì đứng, lệch đủ thì TRƯỢT sang làn bên trống; ô bên / ô chéo trước phía lệch chặn thì KÉO về giữa làn rồi đi tiếp.
        Bom đang được miễn (tuong = 2) còn cái LÕI: thân ở ngoài lõi mà chạy vào thì đứng im ở vạch LOI px (luật đo 24/12, tai_lieu/phan_tich/20261224_luat_25px.md)"""
        dc, dr = VEC[h]; ra = [(x, y)]; chan = lambda a, b: not (0 <= a < COT and 0 <= b < HANG) or tuong[b * COT + a] == 1
        loi = [(i % COT * 40 + 20.0, i // COT * 40 + 20.0) for i, w in enumerate(tuong) if w == 2] if 2 in tuong else ()
        while px > 1e-6:
            if loi:
                gan = min([a - LOI for X, Y in loi if (a := (X - x) * dc + (Y - y) * dr) >= LOI - 0.01 and abs((X - x) * dr) + abs((Y - y) * dc) < LOI], default=INF)
                if gan <= 0.01: break
                if gan < px: px = gan
            c, r = int(x // 40), int(y // 40); e = (x - c * 40 - 20) * dc + (y - r * 40 - 20) * dr
            if e < 0: d = min(px, -e); x += dc * d; y += dr * d; px -= d; ra.append((x, y)); continue
            le = y - r * 40 - 20 if h < 2 else x - c * 40 - 20; g = 1 if le > 0 else -1; ben = (c, r + g) if h < 2 else (c + g, r); ket = chan(*ben) or chan(ben[0] + dc, ben[1] + dr)
            if chan(c + dc, r + dr):
                if not ket and abs(le) >= (6 if h > 1 else 1 if le > 0 else 15): ra.append((x, y + g * px) if h < 2 else (x + g * px, y))
                break
            if abs(le) > 0.5 and ket:
                d = min(px, abs(le)); px -= d; x, y = (x, y - g * d) if h < 2 else (x - g * d, y); ra.append((x, y)); continue
            d = min(px, 40.0 - e); x += dc * d; y += dr * d; px -= d; ra.append((x, y))
        return ra if len(ra) > 1 else ra * 2

    def vet_yen(self, x, y, h, px, toi, le=0.0, bac=2):
        """giữ phím h thêm `px`: ở đâu trên vệt thật cũng yên từ giờ tới giờ `toi`, trong mọi sân có thể gặp"""
        cu = []
        for w in self.the_gioi(toi):
            L = self.vet(x, y, h, px, w)
            if L in cu: continue
            if not self.vung_yen(L, bac, self.now, toi, (le, le)): return False
            cu.append(L)
        return True

    def ra_duoc(self, x, y, giu, h, px):
        """chỗ đang đứng sắp cháy: bấm h NGAY chạy `px` theo vệt thật có thoát không (sớm hay trễ phím đều không dính dọc đường, tới nơi yên thêm 0,25 s)"""
        tre = self.tre_dung if giu is None else self.tre_doi
        if any(a <= self.now <= b for a, b in self.lo_dau(x, y, giu, h, px)): return False
        for w in self.the_gioi(self.now + 0.1):
            L = self.vet(x, y, h, px, w); cam = self.cam_doan(L, 1, (0.0, 0.0))
            if any(a < self.now + tre and b > self.now for a, b in cam) or not self.vung_yen([L[-1], L[-1]], 1, self.now, self.now + 0.25, (0.3, 0.3)): return False
        return True

    def lo(self, n, h, bac, goc=False):
        """tới nút n theo hướng h rồi đổi phím / dừng: phím cũ còn ăn thêm tới LO[bac] giây, thân LỐ qua nút theo VỆT THẬT (thẳng, bị kéo về giữa làn, hay trượt sang bên) -> các khoảng giờ không được tới đó"""
        if n < NO and not goc or h > 3 or not MAT_GAN[n] & self.lua: return KHONG                # goc = rẽ ở giữa ô (khúc cắt)
        k = (n, h, bac, "lo"); z = self._troi.get(k)
        if z is None:
            z = []; px = round(LO[bac] * self.v, 2); da = set(); x, y = VT[n]; c, r = int(x // 40), int(y // 40); O = _QUANH[r * COT + c]
            for w in self.the_gioi(INF):                                                       # vệt chỉ dài <= 12 px nên chỉ phụ thuộc 9 ô quanh nút: nhớ các bộ ô theo hình đó
                g = (n, h, bac, px, tuple([w[i] if i >= 0 else 1 for i in O])); bo_ = _NHO_LO.get(g)
                if bo_ is None:
                    if len(_NHO_LO) > 60000: _NHO_LO.clear()
                    bo_ = _NHO_LO[g] = _bo_vet(self.vet(x, y, h, px, w), 0.3 if bac else 1.0)
                if bo_ not in da: da.add(bo_); z += self._cac_khoang(bo_, BAC[bac][3], T_TROI)
            z = self._troi[k] = _gop(z)
        return z

    def _lo_tai(self, x, y, h, bac, som=T_TROI):
        """như `lo` nhưng ở chỗ thật (x, y). som = 0: các khoảng giờ mà chỗ thân trôi tới (nhả phím h ở đây) đang cháy"""
        z = []; cu = []
        for w in self.the_gioi(INF):
            L = self.vet(x, y, h, LO[bac] * self.v, w)
            if L in cu: continue
            cu.append(L); z += self._cac_khoang(_bo_vet(L, 0.3 if bac else 1.0), BAC[bac][3], som)
        return _gop(z)

    def vet_chong(self, x, y, giu, h, bit=None, nhip=0.030, bac=0):
        """THƯỚC CHUNG cho cửa phím của não và của ray: bấm h NGAY (None = nhả) rồi giữ hết một nhịp dài nhất `nhip` s, sau đó còn trôi: px² chồng tia LỚN NHẤT trên vệt thật, theo giờ. Tính phím cũ còn ăn 0 / 8,5 / 28,5 ms (đang đứng: khựng tới 45 ms), kéo, trượt, vật sắp nổ mất.
        bit = ô (hay các ô) coi như vừa bị bom mới bịt. >= NGUONG là phím này dính.
        bac = bậc an toàn của tuyến đang chạy (Tuyen.bac_thuoc(h)): tuyến bậc 2 (sát giờ, hết lối khác) đã bớt BAC[2][3] s biên trước giờ cháy thì thước cũng phải bớt đúng chừng ấy, không thì bác chính phím của tuyến"""
        now = self.now; v = self.toc; td = self.tre_doi; bot = 0.0 if self.gap else BAC[bac][3]; dai = max(td, self.tre_dung if giu is None and h is not None else 0.0) + nhip + td
        tia = {i: [(a + bot - now, b - now) for a, b in self.khoang[i] if a + bot < now + dai and b > max(now, a + bot)] for i in o_vung(x - 16 - v * dai, y + 4 - v * dai, x + 16 + v * dai, y + 19 + v * dai)}; tia = {i: k for i, k in tia.items() if k}
        if not tia: return 0.0
        TRE = ((giu, 0.0),) if giu == h or not td else tuple((giu, s) for s in (0.0, 0.0085, td if giu is not None else self.tre_dung))
        if self.phim_cu is not None: TRE += (self.phim_cu,)
        moc = sorted({a for k in tia.values() for a, _ in k if a > 0}); lon = 0.0; san = self.the_gioi(now + dai)
        if bit is not None:
            san = [bytearray(w) for w in san]
            for w in san:
                for i in ((bit,) if isinstance(bit, int) else bit): w[i] = 1
        da = set()
        for w in san:
            for cu, tre in TRE:
                d1 = self.vet(x, y, cu, v * tre, w) if tre and cu is not None else [(x, y)]; T = tre + nhip + td; d2 = self.vet(*d1[-1], h, v * (T - tre), w) if h is not None else [d1[-1]]; k = (tre, *d1, *d2)
                if k in da: continue                                                          # sân này đi cùng một vệt với sân trước
                da.add(k)
                for t in [T * k / 16 for k in range(17)] + [z for z in moc if z < T]:
                    px, py = _tren(d1, v * t) if t < tre else _tren(d2, v * (t - tre)); o = [i for i in o_than(px, py) if i in tia and any(a <= t <= b for a, b in tia[i])]
                    if o: lon = max(lon, chong(px, py, o))
        return lon

    def lo_dau(self, x, y, giu, h0, dai):
        """đang giữ phím `giu` ở (x, y) mà bấm h0 NGAY: thân còn đi theo phím cũ (và theo phím trước đó nữa, `phim_cu`, nếu nó chưa chắc đã hết ăn) tới tre_doi giây rồi mới chạy theo h0, lệch đi chừng ấy -> các khoảng giờ KHÔNG được bấm"""
        P = tuple((p, s) for p, s in ((giu, self.tre_doi), self.phim_cu or (None, 0.0)) if p is not None and p != h0 and s > 0.001); dai = min(dai, 24.0); k = ("lo_dau", x, y, h0, P, dai); z = self._xp.get(k)
        if z is None:
            z = []; v = self.v; o = o_vung(x - 36, y - 16, x + 36, y + 39)
            if P and any(self.khoang[i] for i in o):
                for p, s in P:
                    cu = []; cu2 = []
                    for w in self.the_gioi(self.now + 0.1):
                        L = self.vet(x, y, p, s * v, w)
                        if L not in cu: cu.append(L); z += [(a - s - 0.02, b) for i, _, _ in _bo_doan(L, 0.3, 0.3) for a, b in self._khoang_bo(i, 0.0)]
                        for f in (1.0, 0.5):                       # đã lệch tới đây rồi mới đi theo h0: chừng 24 px đầu còn lệch. Trôi như nhau nhưng đi tiếp theo h0 thì mỗi sân một khác (bom hết miễn thì kéo)
                            xe, ye = L[-1] if f == 1.0 else self.vet(x, y, p, s * v * f, w)[-1]; R = self.vet(xe, ye, h0, dai, w)
                            if R not in cu2: cu2.append(R); z += [(a - s, b) for a, b in self.cam_doan(R, 1, (0.0, 0.0))]
            z = self._xp[k] = _gop(z)
        return z

    def sua_song(self, t, x, y):
        """SỬA LỆCH ĐỂ SỐNG: đang ở trên đường mà lệch về phía sẽ cháy trong lúc mình còn ở đoạn thẳng này -> phím vuông góc phải nhích NGAY | None. Đường dưới: lệch quá SAI_SONG px về phía hàng cháy (lệch 2,4 px đã là 316,8 px²).
        Đường dọc: đang đứng bên thuộc cột sẽ cháy mà cột kia không cháy (bên ấy chỉ còn dư 2,07 px) thì sang bên kia kẻ"""
        if t.k >= len(t.d): return None
        p = t.d[t.k]; h = p.h
        if h is None or p.n < 0 or not (p.n >= _G or _N <= p.n < _G and h < 2 or _D <= p.n < _N and h > 1): return None
        cuoi = p
        for q in t.d[t.k:]:
            if q.h != h: break
            cuoi = q
        z = 0 if h < 2 else 1; a0 = (x, y)[z]; a1 = (cuoi.x, cuoi.y)[z]; den = t.doi[0].roi if t.doi else self.now      # đang nhích đợi thì còn ở quanh đây tới hết đợi
        def chay(w):                                           # hàng w (đường dưới) / cột w (đường dọc) có ô cháy đúng lúc mình đi ngang nó không
            if not 0 <= w < (HANG if z == 0 else COT): return False
            nua = 36.0 if z == 0 else 28.0
            for u in range(max(int((min(a0, a1) - 16) // 40), 0), min(int((max(a0, a1) + 16) // 40), (COT if z == 0 else HANG) - 1) + 1):
                K = self.khoang[w * COT + u if z == 0 else u * COT + w]
                if K:
                    xa = (u * 40 + 20 - a0) * (1 if a1 >= a0 else -1); tu, toi = self.now + max(xa - nua, 0.0) / self.v, max(self.now + max(xa + nua, 0.0) / self.v + TRE_DOI, den)
                    if any(a < toi and b > tu for a, b in K): return True
            return False
        if h < 2:
            le = y - p.y; r = int((p.y + 4) // 40)
            return (3 if le > 0 else 2) if SAI_SONG < abs(le) <= 7.0 and chay(r + 1 if le > 0 else r) and not chay(r if le > 0 else r + 1) else None      # cả hai hàng cùng cháy thì lệch bên nào cũng thế: phải chạy dọc ra, không nhích
        k = int(round(x / 40.0)); ben = x >= 40 * k
        return (1 if ben else 0) if 1 <= k <= 14 and abs(x - 40 * k) <= 7.0 and chay(k if ben else k - 1) and not chay(k - 1 if ben else k) else None

    def yen_quanh(self, p, h, x, y, xa):
        """quãng từ p lùi `xa` px (ngược hướng h) có trống và yên tới giờ p.roi không, kể cả trôi quá hai đầu"""
        dc, dr = VEC[h]; gx, gy = (p.x, y) if h < 2 else (x, p.y); cho = lambda q: (gx - dc * q, gy - dr * q)
        return self._quang_trong(cho, -TROI_DAO, xa + TROI_DAO, (x, y)) and self.vung_yen([cho(-TROI_DAO), cho(xa + TROI_DAO)], 1, self.now, p.roi)

    def trong_loi(self, x, y):
        """mặt nạ các quả đang được miễn mà thân ở (x, y) nằm TRONG lõi (còn đi được mọi hướng)"""
        return sum([1 << k for k, (X, Y) in enumerate(self._lb) if abs(x - X) < LOI and abs(y - Y) < LOI])

    def xuyen_loi(self, diem):
        """đi lần lượt qua các điểm này (mỗi khúc theo một trục) có phải chui vào lõi quả đang miễn từ NGOÀI không, kể cả chui vào giữa khúc hay ở góc rẽ. Khúc bắt đầu từ trong lõi thì được đi ra"""
        return any(_xuyen(X, Y, diem) for X, Y in self._lb)

    def dam_loi(self, x, y, h, con=4.0):
        """bấm h ở (x, y) thì có phải ĐÂM VÀO LÕI quả đang miễn không: thân ở ngoài lõi, quả ở phía trước, và chỉ còn dưới `con` px là bị chặn đứng. Còn xa hơn thì chạy tới gần rồi rẽ là chuyện bình thường (nút trên vạch ở cách tâm bom 31,5 px vẫn dùng được)"""
        dc, dr = VEC[h]; return any(LOI - 0.01 <= (X - x) * dc + (Y - y) * dr < LOI + con and abs((X - x) * dr) + abs((Y - y) * dc) < LOI for X, Y in self._lb)

    def _quang_trong(self, cho, gan, xa, tu=None):
        """khung va vật 40 x 40 của thân đi suốt quãng cho(gan) .. cho(xa) có không chạm vật nào (ra ngoài sân = như tường); bom được miễn thì suốt quãng phải còn đè nó: rời hẳn là không vào lại được"""
        Q = [cho(q) for q in (*range(int(gan), int(xa), 13), xa)]
        if not all(20.0 <= u <= COT * 40 - 20 and 20.0 <= w <= HANG * 40 - 20 for u, w in (Q[0], Q[-1])): return False
        O = [o_vung(u - 19.9, w - 19.9, u + 19.9, w + 19.9) for u, w in Q]
        if not all(self.mo[i] or i in self.mien for o in O for i in o): return False
        if self._lb:                                                                            # ra khỏi lõi quả đang miễn rồi thì không quay vào được: cả quãng cùng ở trong hoặc cùng ở ngoài, và không ở trong khi thân (tu) đã ở ngoài
            M = {self.trong_loi(*q) for q in Q}
            if len(M) > 1 or tu is not None and any(z & ~self.trong_loi(*tu) for z in M): return False
        return all(i in o_khung(*q) for i in self.mien if any(i in o for o in O) for q in Q)

    def lui(self, p, h, den, con, x, y, mep, toi_da=150.0):
        """phải đợi ở điểm p (đang chạy tới theo hướng h, còn `con` px) tới giờ `den`: nhích dọc đường được tới chỗ cách p bao nhiêu px mà vẫn trống và an toàn suốt lúc đợi; 0 = không có quãng nào đủ NHICH_IT px.
        mep = px phải cách p khi đảo phím (p nằm sát tia thì 16; đợi ngay chỗ xuất phát thì 0). Tính theo ĐỘ LỆCH THẬT của thân, không theo đường lý tưởng"""
        dc, dr = VEC[h]; gx, gy = (p.x, y) if h < 2 else (x, p.y); cho = lambda q: (gx - dc * q, gy - dr * q); con = max(con, 0.0)
        du = max((den - self.now) * self.v - con, 28.0) / 2; it_ = min(NHICH_IT, du)                 # đợi 0,10-0,14 s thì đi về chỉ vừa 14-20 px: vẫn nhích quãng đó
        xa = min(con + du, con + 150.0, max(con, mep) + toi_da)          # lùi đúng nửa quãng dư rồi chạy lại: mỗi lần đợi chỉ quay đầu 2 lần
        def duoc(gan, xa, bac): return self._quang_trong(cho, gan, xa + 9.0, (x, y)) and self.vung_yen([cho(xa + TROI_DAO), cho(gan - TROI_DAO)], bac, self.now, den)
        for bac in (0, 1):                                                                      # bậc 0 đòi chịu được lệch thêm 2,5 px; đứng cạnh cột cháy thì chỉ đạt bậc 1, vẫn hơn lắc tại chỗ
            for gan, lon in ((con, xa), (mep, min(xa, max(con, mep) + it_))):                       # lùi ngay từ đây; không được thì chạy tới gần p rồi mới lùi
                it = gan + it_
                if lon < it or not duoc(gan, it, bac): continue
                if duoc(gan, lon, bac): return lon
                while lon - it > 8.0:                                                           # quãng càng dài càng khó: chia đôi
                    giua = (it + lon) / 2
                    if duoc(gan, giua, bac): it = giua
                    else: lon = giua
                return it
        return 0.0

    def _le_nhip(self, i):
        """ô i còn lịch tia nhưng có ô kề mà hai ô không bao giờ cháy CÙNG lúc: đứng trên đường giữa hai ô thì mỗi ô chỉ 195-285 px² -> vẫn có thể có nút sạch"""
        kh = self.khoang; now = self.now; A = [z for z in kh[i] if z[1] > now]; return any(self.vat[j] in (0, MIEN) and not any(max(a, c) + 0.04 < min(b, d) for a, b in A for c, d in kh[j] if d > now) for j in _KE_O[i])

    def _xa(self, loc=None):
        """số ô (đi qua ô trống) từ mỗi ô tới ô gần nhất thuộc `loc` | tới ô có thể có chỗ đứng sạch tới cùng (None); 99 = không tới được"""
        if type(loc) is not frozenset: loc = None if loc is None else frozenset(loc)
        z = self._xa_.get(loc)
        if z is None:
            now = self.now; vat = self.vat; kh = self.khoang; z = self._xa_[loc] = [99] * NO; q = [i for i in (range(NO) if loc is None else loc) if vat[i] in (0, MIEN) and (loc is not None or not kh[i] or kh[i][-1][1] <= now or self._le_nhip(i))]
            for i in q: z[i] = 0
            for d in range(1, 98):
                sau = []
                for i in q:
                    for j in _KE_O[i]:
                        if z[j] > d and vat[j] in (0, MIEN): z[j] = d; sau.append(j)
                q = sau
                if not q: break
        return z

    def _dung_that(self, diem, t, bac, dai=INF):
        """đoạn xuất phát kết thúc tuyến luôn: ĐỨNG ở chỗ thật cuối đoạn (thân có thể lệch vài px so với đường) có yên tới hết các đợt (hoặc `dai` giây) không"""
        return not any(b > t and a < t + dai for a, b in self.cam_doan([diem[-1], diem[-1]], max(bac, 1), (0.3, 0.3)))

    def _cam(self, bo_, bac, them=0.0):
        """[(số của bộ ô, px đầu, px cuối)] -> các khoảng giờ KHÔNG được khởi hành"""
        _, _, du, noi = BAC[bac]; v = self.v; ra = []; co = self._bo; le = 1 if noi else 0
        for i, d0, d1 in bo_:
            z = co.get(2 * i + le)
            if z is None: z = self._khoang_bo(i, noi)
            if z: ra += [(a - du - them - d1 / v, b - d0 / v) for a, b in z]
        return _gop(ra)

    def cam_canh(self, ma, goc, bac, them=0.0):
        k = (ma, goc, bac); z = self._canh.get(k)
        if z is None: z = self._canh[k] = self._cam(_bo_that(_KHUON[ma][min(bac, 1)], (ma, min(bac, 1)), goc), bac, them)
        return z

    def vung_yen(self, diem, bac, tu, toi, lech=None):
        """Ở ĐÂU CŨNG ĐƯỢC trên đoạn này, suốt từ giờ `tu` tới giờ `toi`, có yên không (nhích qua lại trong quãng đó; khác cam_doan = đi qua một lượt)"""
        xs, ys = [p[0] for p in diem], [p[1] for p in diem]; chay = {i for i in o_vung(min(xs) - 20, min(ys), max(xs) + 20, max(ys) + 23) if any(a < toi and b > tu for a, b in self.khoang[i])}
        if not chay: return True
        ex, ey = lech or tuple(min(e, 1.0) for e in BAC[bac][:2]); _, _, du, noi = BAC[bac]
        return not any(a - du < toi and b > tu for i, _, _ in _bo_doan(diem, ex, ey) for a, b in self._khoang_bo(i, noi))

    def cam_doan(self, diem, bac, lech=None):
        """như cam_canh cho một đoạn bất kỳ (từ chỗ đang đứng)"""
        k = (*diem, bac, lech); z = self._cd.get(k)
        if z is None: z = self._cd[k] = self._cam_doan(diem, bac, lech)
        return z

    def _cam_doan(self, diem, bac, lech):
        xs, ys = [p[0] for p in diem], [p[1] for p in diem]; o = o_vung(min(xs) - 20, min(ys), max(xs) + 20, max(ys) + 23)
        chay = {i for i in o if self.khoang[i]}
        if not chay: return KHONG
        ex, ey = BAC[bac][:2] if lech is None else lech; ex = min(ex, 1.0) if lech is None else ex; ey = min(ey, 1.0) if lech is None else ey
        return self._cam(_bo_doan(diem, ex, ey), bac)

    # ---- bắt đầu từ chỗ bất kỳ
    def bat_dau(self, x, y, giu):
        """-> [(nút, các điểm đi qua, hướng cuối, giá thêm, quay đầu?)]: lên đường gần nhất / đi tiếp đường đang ở"""
        k = (x, y, giu, self.tru, self.phim_cu)                                                 # có cả phim_cu: cùng một Mang mà hỏi trước rồi sau khi TheoRay ghi phim_cu thì các số nhớ ở _xp đã khác
        if self._bd is not None and self._bd[0] == k: return self._bd[1]
        self._xp = {}; self._q = ~self.trong_loi(x, y) if self._lb else 0; z = self._bat_dau(x, y, giu)
        if self._lb: q = self._q; z = [w for w in z if not self._lm[w[0]] & q and not self.xuyen_loi(w[1])]     # thân đã ở ngoài lõi quả đang miễn: không tới được nút nào trong lõi
        if self.tru: z = [w for w in z if self._huong_dau(w[1], w[2]) not in self.tru]
        self._bd = k, z; return z

    @staticmethod
    def _huong_dau(diem, h):
        """phím phải bấm đầu tiên của một đoạn xuất phát"""
        return next((_huong(a, b) for a, b in zip(diem, diem[1:]) if abs(a[0] - b[0]) + abs(a[1] - b[1]) > 0.7), h)

    def _khan(self, x, y, giu, gia=0.05, gap=False):
        """đang ở NGOÀI đường mà sát giờ: chạy THẲNG theo giữa làn sang ô kề rồi mới lên vạch ở đó, đỡ ~17 px vòng sang bên. Chỉ mở khi lên vạch ngay ở ô này không kịp (giá cao hơn), và chỉ khi thân đang ở ngoài đường sẵn"""
        if not gap and self._truc(x, y): return []
        c, r = int(x // 40), int(y // 40); ra = []
        for h, (dc, dr) in enumerate(VEC):
            a, b = c + dc, r + dr; le = y - r * 40 - 20 if h < 2 else x - c * 40 - 20
            if h in self.tru or not (0 <= a < COT and 0 <= b < HANG) or self.co(b * COT + a) != 1: continue
            if abs(le) > 12.0 or abs(le) > 0.7 and any(not (0 <= u < COT and 0 <= w < HANG) or self.vat[w * COT + u] in (1, 2, 3) for g in ((1 if le > 0 else -1),) for u, w in (((c, r + g), (a, r + g)) if h < 2 else ((c + g, r), (c + g, b)))):      # lệch làn mà bên đó bị chặn: game kéo, tới trễ
                q = (x, r * 40 + 20.0) if h < 2 else (c * 40 + 20.0, y)                          # gap: về giữa làn TRƯỚC rồi chạy thẳng sang ô kề (đỡ vòng ra vạch rồi mới quay vào)
                if gap and _huong((x, y), q) not in self.tru and not (self._lb and self.trong_loi(*q) & self._q): ra.append((b * COT + a, [(x, y), q, (a * 40 + 20.0, b * 40 + 20.0)], 4, gia, giu is not None and _huong((x, y), q) == giu ^ 1))
                continue
            cx, cy = a * 40 + 20.0, b * 40 + 20.0; ra.append((b * COT + a, [(x, y), (cx, y) if h < 2 else (x, cy)] + ([(cx, cy)] if abs(le) > 0.7 else []), 4, gia, giu is not None and h == giu ^ 1))
        return ra

    def co_vao(self, n):
        """như `co`, tính cả chỗ thân đang đứng (bat_dau ghi _q): nút trong lõi quả đang miễn mà thân đã ở ngoài lõi thì không vào được"""
        return 0 if self._lb and self._lm[n] & self._q else self.co(n)

    def _truc(self, x, y):
        """đang ở trên một đường dùng được không"""
        c, r = min(max(int(x // 40), 0), 14), min(max(int((y + 4) // 40), 0), 12); k = int((x + 20) // 40); return 1 <= k <= 14 and abs(x - 40 * k) <= 6.5 and self.co_vao(nut_d(k - 1, r, int(x >= 40 * k))) or r < 12 and abs(y - r * 40 - 28.5) <= 3.5 and self.co_vao(nut_n(c, r))

    def _bat_dau(self, x, y, giu):
        c, r = min(max(int(x // 40), 0), 14), min(max(int((y + 4) // 40), 0), 12); fy = y - r * 40 - 20; ra = []; nguoc = None if giu is None else giu ^ 1
        k = int((x + 20) // 40); tren_doc = 1 <= k <= 14 and abs(x - 40 * k) <= 6.5 and self.co_vao(nut_d(k - 1, r, int(x >= 40 * k))); tren_ngang = r < 12 and abs(fy - LECH) <= 3.5 and self.co_vao(nut_n(c, r))
        def ke(L, o):
            """nút kế; nút kế là giao điểm bị bịt (thiếu ô) mà mình đang ở sát nó thì được lùi về nút của chính ô mình"""
            if not L or self.co_vao(L[0][1]): return L[0] if L else None
            for a, n in L[1:4]:
                if n < _G: return (a, n) if abs(a - o) <= 24.0 and XEP[n] // COT == r and abs(XEP[n] % COT - c) <= 1 and self.co_vao(n) else None
        def doc(k, p, xi, gia, re, ep):                       # lên / xuống theo đường dọc kẻ k (cột k - 1 | k) bên p
            cot = [(VT[n][1], n) for q in (r - 1, r, r + 1) for n in ((nut_d(k - 1, q, p) if 0 <= q < 13 else None), (nut_g(k - 1, q, p) if 0 <= q < 12 else None)) if n is not None]; cot.sort()
            for h, z in ((2, ke([(a, n) for a, n in cot if a >= y - 0.6], y)), (3, ke([(a, n) for a, n in reversed(cot) if a <= y + 0.6], y))):
                if z and self.co_vao(z[1]): ra.append((z[1], [(x, y)] + ([(xi, y)] if abs(xi - x) > 0.05 and re else []) + [(xi if re else x, z[0])], h, gia + (abs(xi - x) / self.v if re else 0.0), ep and h == nguoc))      # khúc còn ngoài đường tính gấp đôi: lên đường GẦN NHẤT
        def ngang(yi, re, ep, r=r):
            hg = [(VT[n][0], n) for q in (c - 1, c, c + 1) for n in ((nut_g(q, r, 0) if 0 <= q < 14 else None), (nut_g(q, r, 1) if 0 <= q < 14 else None), (nut_n(q, r) if 0 <= q < 15 else None)) if n is not None]; hg.sort()
            for h, z in ((0, ke([(a, n) for a, n in hg if a >= x - 0.6], x)), (1, ke([(a, n) for a, n in reversed(hg) if a <= x + 0.6], x))):
                if z and self.co_vao(z[1]): ra.append((z[1], [(x, y)] + ([(x, yi)] if abs(yi - y) > 0.05 and re else []) + [(z[0], yi if re else y)], h, (2 * GIA["re"] + 0.004 + abs(yi - y) / self.v) if re else 0.0, ep and h == nguoc))
        if tren_doc:
            p = int(x >= 40 * k); doc(k, p, x, 0.0, False, giu is not None and giu > 1); xp = 40 * k + (CACH if p else -CACH); (abs(x - xp) > 1.2 and doc(k, p, xp, 2 * GIA["re"] + 0.004, True, giu is not None and giu > 1)); self.ho(nut_d(k - 1, r, p)) and doc(k, 1 - p, 40 * k + (CACH if 1 - p else -CACH), 2 * GIA["re"] + 0.004, True, giu is not None and giu > 1)
        if tren_ngang: ngang(y, False, giu is not None and giu < 2); (abs(fy - LECH) > 1.2 and ngang(r * 40 + 20 + LECH, True, giu is not None and giu < 2))
        if not ra: tren_doc = tren_ngang = False
        if not ra:                                            # đang ngoài đường: vào đường của ô đang đứng
            for q, p in ((c, 1), (c + 1, 0)):
                if 1 <= q <= 14 and self.co_vao(nut_d(q - 1, r, p)) and self.ho(nut_d(q - 1, r, p)): doc(q, p, 40 * q + (CACH if p else -CACH), GIA["re"], True, False)
            if r < 12 and self.co_vao(nut_n(c, r)) and self.ho(nut_n(c, r)): ngang(r * 40 + 20 + LECH, True, False)
            if r > 0 and fy < -8 and self.co_vao(nut_n(c, r - 1)) and self.ho(nut_n(c, r - 1)): ngang(r * 40 - 20 + LECH, True, False, r - 1)      # vừa rẽ lố xuống quá đường dưới của ô trên: về lại đường đó
        i = r * COT + c
        if self.co_vao(i) and not (tren_doc or tren_ngang): ra.append((i, [(x, y), (c * 40 + 20, y), (c * 40 + 20, r * 40 + 20)] if abs(x - c * 40 - 20) >= abs(fy) else [(x, y), (x, r * 40 + 20), (c * 40 + 20, r * 40 + 20)], 4, (0.25 if ra else GIA["o"]) + 2 * GIA["re"], False))      # có đường ở ngay bên thì lên đường, không cắt qua giữa ô
        return ra

    def _gio_xp(self, diem, h, giu):
        """(px, giây kể cả trễ phím) của một đoạn xuất phát; cùng phép tính với _xuat_phat"""
        dai = sum([abs(a[0] - b[0]) + abs(a[1] - b[1]) for a, b in zip(diem, diem[1:])]); T = dai / self.v
        if dai > 0.7:
            h0 = _huong(diem[0], diem[1])
            if abs(diem[1][0] - diem[0][0]) + abs(diem[1][1] - diem[0][1]) <= 0.7 and len(diem) > 2: h0 = _huong(diem[1], diem[2])
            if giu is None: T += self.tre_dung
            elif h0 != giu: T += self.tre_doi
        elif giu is not None and h < 4 and h != giu: T += self.tre_doi
        return dai, T

    def _som_vung(self, x0, y0, x1, y1):
        """giờ sớm nhất có ô nào trong vùng cháy (kể cả đợt đã qua / đang cháy: khi đó không được đi tắt)"""
        kh = self.khoang; return min([kh[i][0][0] for i in o_vung(x0, y0, x1, y1) if kh[i]], default=INF)

    def _xuat_phat(self, n, diem, h, x, y, giu, bac):
        """đoạn xuất phát tới nút n: (px, giây kể cả trễ đổi phím, các khoảng giờ không được khởi hành, các khoảng giờ không được đứng đợi ở đây). Nhớ lại vì mỗi nhịp có thể hỏi nhiều lần"""
        k = (n, h, bac, *diem); z = self._xp.get(k)
        if z is None:
            dai = sum(abs(a[0] - b[0]) + abs(a[1] - b[1]) for a, b in zip(diem, diem[1:])); T = dai / self.v; cam = self.cam_doan(diem, bac)
            hs = next((_huong(a, b) for a, b in zip(diem[-2::-1], diem[:0:-1]) if abs(a[0] - b[0]) + abs(a[1] - b[1]) > 0.7), h)      # hướng THẬT lúc tới nút
            if n >= NO and h < 4 and hs != h and dai > 0.7 and (tr := self.troi(n, hs, bac, h) + self.lo(n, hs, bac)): cam = _gop(cam + [(a - T, b - T) for a, b in tr])      # nhãn h là hướng chạy tiếp: tới nút là phải rẽ
            if n >= NO and h < 4 and (tr := self._troi_dau(diem, n, bac)): cam = _gop(cam + tr)      # vừa lên đường thì cũng còn trôi
            if ("dung", bac) not in self._xp: self._xp["dung", bac] = _gop(list(self.cam_doan([(x, y), (x, y)], bac)) + (self._lo_tai(x, y, giu, bac, 0.0) if giu is not None and self.tre_doi else []))      # đợi ngay chỗ này khi đang chạy: nhả phím thì còn trôi
            if dai > 0.7:
                h0 = _huong(diem[0], diem[1]); l1 = abs(diem[1][0] - x) + abs(diem[1][1] - y)
                if l1 <= 0.7 and len(diem) > 2: h0 = _huong(diem[1], diem[2]); l1 = abs(diem[2][0] - diem[1][0]) + abs(diem[2][1] - diem[1][1])
                if giu is not None and h0 != giu: T += self.tre_doi; cam = _gop([(a - self.tre_doi, b) for a, b in cam])      # đổi phím: thân còn đi theo phím cũ một lúc rồi mới theo tuyến này
                if tr := self.lo_dau(x, y, giu, h0, l1): cam = _gop(cam + tr)
            elif giu is not None and h < 4 and h != giu:                                        # đang ở ngay nút: chưa có px nào để chạy nhưng đổi phím vẫn trôi
                T += self.tre_doi
                if tr := self.lo_dau(x, y, giu, h, 24.0): cam = _gop(cam + tr)
            if giu is None and dai > 0.7 and self.tre_dung: T += self.tre_dung; cam = _gop([(a - self.tre_dung, b) for a, b in cam])      # đang đứng: bấm lại còn khựng; có thể khựng ít hơn nên giờ sớm nhất vẫn tính như không khựng
            z = self._xp[k] = dai, T, cam, self._xp["dung", bac]
        return z

    # ---- tìm
    def tim(self, dich, x=None, y=None, giu=None, tu=None, bac=0, quay=False, can_sach=True, gia_re=None, toi_da=4.0):
        """tuyến có giờ sớm nhất tới một nút trong `dich` (None = nút sạch hẳn gần nhất trên đường). Bắt đầu từ (x, y) đang giữ phím `giu`, hoặc từ `tu` = (nút, giờ tới, hướng) khi đang phải chạy hết đoạn.
        can_sach: tới đích mà đích còn cháy sau đó thì nối thêm đoạn thoát tới nút sạch. -> Tuyen | None. Chạy một mạch tới hết; muốn chia nhịp thì dùng `tim_dan`"""
        g = self.tim_dan(dich, x, y, giu, tu, bac, quay, can_sach, gia_re, toi_da)
        while True:
            try: next(g)
            except StopIteration as e: return e.value

    def tim_dan(self, dich, x=None, y=None, giu=None, tu=None, bac=0, quay=False, can_sach=True, gia_re=None, toi_da=4.0, tran=0, cat=0, luc=None, moi_nut=None, han=INF, loc=None, khan=0):
        """xem _tim_py (bản gốc). Có lõi C thì chạy bằng lõi C, kết quả y hệt (ray_loi.py)"""
        if self.gap: bac = min(bac, 1)
        if LOI_C is not None and not BEN_CON and LUAT is LUAT_CU:
            z = yield from ray_loi.tim(_MINH, self, dich, x, y, giu, tu, bac, quay, can_sach, GIA["re"] if gia_re is None else gia_re, toi_da, tran, cat, luc, moi_nut, han, loc, khan)
            if z != "loi": return z
            if moi_nut: moi_nut.clear()
        return (yield from self._tim_py(dich, x, y, giu, tu, bac, quay, can_sach, gia_re, toi_da, tran, cat, luc, moi_nut, han, loc, khan))

    def _xa_ke(self): return [max(q - 1, 0) for q in self._xa()]                                # nút sạch có thể nằm ở ô KỀ ô sạch

    def _cac_bd(self, x, y, giu, quay, khan): return [z for z in self.bat_dau(x, y, giu) + ([z for z in self._khan(x, y, giu, 0.05 if khan == 1 else 0.0, khan == 2) if not (self._lb and self.xuyen_loi(z[1]))] if khan else []) if quay or not z[4]]

    def _tim_py(self, dich, x=None, y=None, giu=None, tu=None, bac=0, quay=False, can_sach=True, gia_re=None, toi_da=4.0, tran=0, cat=0, luc=None, moi_nut=None, han=INF, loc=None, khan=0):
        """như `tim`, là bộ sinh: cứ mở xong MO_LUOT nút thì `yield` một lần để người gọi dừng được giữa chừng; kết quả ở StopIteration.value.
        tran = mở quá chừng này nút thì thôi, trả tuyến tới đích tốt nhất đã thấy (không có thì DO: tìm CHƯA xong, khác None = đã tìm hết mà không có); 0 = tìm tới cùng.
        cat = 1: vừa cắt một ô, chưa qua giao điểm đủ 4 ô nào (bắt đầu từ (x, y)): cấm cắt tiếp. luc = giờ bắt đầu (mặc định bây giờ).
        moi_nut = {} thì không dừng ở nút đích đầu tiên: ghi giờ tới sớm nhất của TỪNG nút trong `dich` vào đó, tới khi đủ (R6). han = bỏ mọi đường không thể tới đích trước giờ này. loc = (dich None) chỉ nhận chỗ sạch thuộc các ô này. khan = 1: được chạy thẳng sang ô kề rồi mới lên vạch (_khan), 2: coi cách đó ngang giá"""
        if self.gap: bac = min(bac, 1)
        now, v = self.now if luc is None else luc, self.v; ung = None; dong = []; S = {}; tot = {}; xong = set(); re_ = GIA["re"] if gia_re is None else gia_re; dem = 0; cat0 = cat      # cat0: cờ "vừa cắt" lúc xuất phát (biến cat bị dùng lại trong vòng lặp)
        if dich is not None:
            dich = set(dich)
            if not dich: return None
            x0, x1 = min(VT[n][0] for n in dich), max(VT[n][0] for n in dich); y0, y1 = min(VT[n][1] for n in dich), max(VT[n][1] for n in dich)
            XA = self._xa(frozenset([XEP[n] for n in dich]))
            if XA[XEP[tu[0]] if tu is not None else _o_xep(x, y)] == 99: return None      # đích nằm ở vùng bị bịt kín: biết ngay, khỏi tìm khắp sân
            UOC = {}
            def uoc(n):
                z = UOC.get(n)
                if z is None: a, b = VT[n]; z = UOC[n] = max(_uoc_o(XA, n), (x0 - a if a < x0 else a - x1 if a > x1 else 0.0) + (y0 - b if b < y0 else b - y1 if b > y1 else 0.0)) / v
                return z
        else:                                                                                  # chỗ sạch gần nhất: ước quãng tới ô sạch gần nhất theo số ô phải đi (không bao giờ ước quá)
            XA = self._xa(loc) if loc is not None else self._xa_ke(); UOC = {}
            def uoc(n):
                z = UOC.get(n)
                if z is None: z = UOC[n] = _uoc_o(XA, n) / v
                return z
        def nap(n, g, h, t, gia, cha, roi, diem=None, cat=0):
            nonlocal dem, ung
            k = (n, g, h, cat); cu = S.get(k); u = uoc(n)
            if cu is not None and gia >= cu[1] - 1e-9 or t + u > han: return                       # tới trễ hạn thì bỏ hẳn, không được để lại giá chặn đường kịp giờ mà đắt hơn
            b = tot.get((n, g, cat))
            if n >= NO:
                if b is not None and cha is not None and gia > b + 2 * re_ + 1e-6: return      # (tới rẻ hơn rồi rẽ thì hướng nào cũng có) TRỪ hai chiều xuất phát: đứng ngay trên nút giữa đường thì quay đầu không thay được bằng rẽ
                if b is None or gia < b: tot[n, g, cat] = gia
            xong.discard(k)                                                                    # ước theo số ô nhảy bậc nên có thể mở nút trước khi có đường rẻ nhất: có đường rẻ hơn thì mở lại
            S[k] = (t, gia, cha, roi, diem); dem += 1; heappush(dong, (_khoa(gia + u), u, dem, k))      # ngang giá thì mở nút gần đích trước: đỡ phải mở cả sân
            if tran and dich is not None and n in dich and (ung is None or gia < ung[0]) and g >= len(self.nguy(n, bac)) and cha is not None and self._dung_duoc(n, h, t, bac): ung = (gia, k)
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
            BD = self._cac_bd(x, y, giu, quay, khan)
            for i, (n, diem, _, them, _) in enumerate(BD): u = uoc(n); dem += 1; heappush(dong, (_khoa(now + sum(abs(a[0] - b[0]) + abs(a[1] - b[1]) for a, b in zip(diem, diem[1:])) / v + them + u), u, dem, i))      # cách lên đường nào tới lượt mới tính tia cho nó (đắt)
            def mo_bd(i):
                n, diem, h, them, nguoc = BD[i]; dai, T = self._gio_xp(diem, h, giu); xs, ys = [p[0] for p in diem], [p[1] for p in diem]
                if now + T + YEN_TRUOC < self._som_vung(min(xs) - 44, min(ys) - 40, max(xs) + 44, max(ys) + 47): cam = dung = K = KHONG      # quanh đoạn này chưa ô nào cháy trong lúc đi: đi ngay
                else: dai, T, cam, dung = self._xuat_phat(n, diem, h, x, y, giu, bac); K = self.nguy(n, bac)
                for g in range(len(K) + 1):                    # được đợi tại chỗ nếu chỗ đang đứng còn an toàn
                    roi = _som(max(now, K[g - 1][1] - dai / v + 1e-6) if g else now, cam)      # khe mở sau một đợt tia: tính như không trễ (tới sớm nhất); giờ phải qua trước đợt sau: tính cả trễ T
                    if roi > now and any(a < roi and b > now for a, b in dung) or roi > now + toi_da: break
                    if g < len(K) and roi + T >= K[g][0]: continue
                    if h < 4: h0 = _huong(diem[0], diem[1]); them_ = them + (GIA["quay_dau"] if nguoc else GIA["doi_huong_dau"] if giu is not None and h0 != giu else 0.0)
                    else: them_ = them
                    nap(n, g, h, roi + T, roi + T + them_, None, roi, diem, cat0); break
        luot = 0; lung = False; co = self.co; ha = {}; noi_ke = self._noi_ke; dd = dich or ()
        def di(k, t, gia, cha, het, cat, e, them, j0):        # đi cạnh e từ trạng thái k, thử từng khe thứ j >= j0 của nút tới
            n, _, h, _ = k; h2, m, T, *_ = e; cam = self._cam_re(n, h, bac, e); Km = self.nguy(m, bac)
            for j in range(j0, len(Km) + 1):
                roi = _som(max(t, Km[j - 1][1] - T + 1e-6) if j else t, cam)
                if roi > t + DOI_KE and not self._doi_duoc(S, k, t, roi, bac): break
                if roi >= het or roi > t + toi_da or n < NO and roi > t + DOI_KE and cha is not None: break      # không đợi ở giữa ô
                if j < len(Km) and roi + T >= Km[j][0]: continue
                nap(m, j, h2, roi + T, gia + gia_doi(roi - t) + T + them, k, roi, None, cat)
        def di_cat(k, t, gia, cha, het, cat, e, them, j0):     # CẮT MỘT Ô
            n, _, h, _ = k; m, q, dai, ma, goc, gd, h2, h3, mat = e; T = dai / v; cam = self.cam_canh(ma, goc, bac, KEO) if mat & self.lua else KHONG; Km = self.nguy(m, bac)
            if tr := self.troi(m, h3, bac): cam = _gop(cam + [(a - T, b - T) for a, b in tr])
            if h < 4 and (tr := self.lo(n, h, bac)): cam = _gop(cam + tr)
            if tr := self.lo(goc[1] * COT + goc[0], h2, bac, True): dq = (abs(q[1][0] - q[0][0]) + abs(q[1][1] - q[0][1])) / v; cam = _gop(cam + [(a - dq, b - dq) for a, b in tr])      # góc giữa ô: thân lố qua tâm rồi mới rẽ
            for j in range(j0, len(Km) + 1):
                roi = _som(max(t, Km[j - 1][1] - T + 1e-6) if j else t, cam)
                if roi >= het or roi > t + toi_da or roi > t + DOI_KE and not self._doi_duoc(S, k, t, roi, bac): break
                if j < len(Km) and roi + T + KEO >= Km[j][0]: continue
                nap(m, j, h3, roi + T, gia + gia_doi(roi - t) + T + them, k, roi, q, 1)
        def de_danh(f, k, t, gia, cha, het, cat, e, them, m, T, som):
            """quanh cạnh này chỉ bắt đầu cháy từ `som`: đã đi NGAY; còn cách ĐỢI hết đợt cháy rồi mới đi thì để dành, tới lượt (giá ít nhất = đợi tới lúc cháy) mới tính"""
            nonlocal dem
            cho = som - T - t
            if cho < toi_da: u = uoc(m); dem += 1; heappush(dong, (_khoa(gia + gia_doi(max(cho, 0.0)) + T + them + u), u, dem, [f, k, t, gia, cha, het, cat, e, them]))
        while dong:
            k = heappop(dong)[3]
            if type(k) is int: mo_bd(k); continue
            if type(k) is list:
                if S[k[1]][1] >= k[3] - 1e-9: k[0](*k[1:], 1)                                   # trạng thái ấy chưa bị thay bằng cách tới rẻ hơn
                continue
            if k in xong: continue
            luot += 1; self.nut += 1
            if luot % MO_LUOT == 0:
                yield
                if tran and luot >= tran: return self._dung(S, ung[1], None, bac) if ung else DO
            xong.add(k); n, g, h, cat = k; t, gia, cha, _, _ = S[k]; K = self.nguy(n, bac); sach = g >= len(K)
            if dich is None:
                if sach and (loc is None or XEP[n] in loc) and (NO <= n < _G or n < NO and not self.co_duong(n)) and self._dung_duoc(n, h, t, bac) and (cha is not None or not S[k][4] or self._dung_that(S[k][4], t, bac)): return self._dung(S, k, None, bac)
            elif n in dich and moi_nut is not None:
                if n not in moi_nut and (cha is not None or not S[k][4] or self._dung_that(S[k][4], t, bac, 0.1)): moi_nut[n] = t
                if len(moi_nut) == len(dich): return None
            elif n in dich:
                if (sach or not can_sach) and self._dung_duoc(n, h, t, bac) and (cha is not None or not S[k][4] or self._dung_that(S[k][4], t, bac)): return self._dung(S, k, None, bac)
                z = yield from self.tim_dan(None, tu=(n, t, h if h < 4 else 0, cat), bac=bac, tran=TRAN_THOAT)      # còn cháy sau đó (hoặc không dừng được ở đó): phải có đoạn thoát
                lung |= z is DO
                if z and len(z.d) > 1: a = self._dung(S, k, None, bac); a.d[-1].roi = z.d[0].roi; a.d += z.d[1:]; return a
            het = K[g][0] if not sach else INF
            if sach and ((n, cat) not in ha or gia < ha[n, cat][0]): ha[n, cat] = gia, t                              # từ giờ này trở đi nút n sạch hẳn: tới lại muộn hơn, đắt hơn thì khỏi xét (khỏi tính tia của cạnh)
            if cat and n >= _G and co(n) == 1: cat = 0                                    # qua một giao điểm đủ 4 ô: được cắt lần nữa
            z = noi_ke.get((n, h, cha is None)) or self._ke(n, h, cha is None); sn = z[2]
            for e in z[0]:
                h2, m, T, _, _, _, quay_, giua, _ = e
                if giua and m not in dd: continue                                         # vào giữa ô mà không đi thẳng qua được: chỉ khi đó là đích
                if (hm := ha.get((m, cat))) is not None and gia + T >= hm[0] + 2 * re_ and t + T >= hm[1]: continue
                them = (GIA["thang"] if n >= NO > m else 0.0) + (GIA["quay_dau"] if quay_ == 2 else re_ if quay_ else 0.0); som = min(sn, self._som_quanh(m))
                if t + T + YEN_TRUOC < som:                                                     # chưa ô nào quanh hai nút cháy trong lúc này: đi ngay, khỏi tính tia
                    if t < het: nap(m, 0, h2, t + T, gia + T + them, k, t, None, cat); som < INF and (n >= NO or cha is None) and de_danh(di, k, t, gia, cha, het, cat, e, them, m, T, som)
                else: di(k, t, gia, cha, het, cat, e, them, 0)
            if cat: continue
            for e in z[1]:                                                                  # CẮT MỘT Ô: chỉ khi giao điểm ở góc đó thiếu ô; không cắt hai lần liền
                m, T = e[0], e[2] / v; som = min(sn, self._som_quanh(m), self._som_quanh(e[4][1] * COT + e[4][0]))
                if t + T + KEO + YEN_TRUOC < som:
                    if t < het: nap(m, 0, e[7], t + T, gia + T + GIA["o"], k, t, e[1], 1); som < INF and de_danh(di_cat, k, t, gia, cha, het, 1, e, GIA["o"], m, T, som)
                else: di_cat(k, t, gia, cha, het, 1, e, GIA["o"], 0)
        return DO if lung else None                                                            # có đích đã tới được mà đoạn thoát sau đó chưa tìm xong: chưa phải HẾT

    def _ke(self, n, h, dau):
        """các cạnh đi tiếp được từ nút n khi tới theo hướng h, chỉ theo VẬT CẢN (không đọc tia) -> ([cạnh], [khúc cắt], giờ sớm nhất quanh n cháy). dau = trạng thái đầu tuyến. Cạnh = (hướng, nút tới, giây, mã khuôn, ô gốc, mặt nạ ô, 0 thẳng | 1 rẽ | 2 quay đầu, vào giữa ô mà không đi thẳng qua được, mặt nạ cả rẽ)"""
        co = self.co; v = self.v; cn = co(n); lm = self._lm; L = []; C = []; con_toi = NO <= n < _G and h < 4 and self._con_toi(n, h)
        for h2, m, dai, ma, goc, mat, vg in KE[n]:
            cm = co(m)
            if not cm or cm == 2 and cn != 2 and not dau or lm and lm[m] & ~lm[n]: continue      # lm: đi từ ngoài vào lõi quả đang miễn thì bị chặn
            if h2 == h ^ 1 and con_toi: continue                                              # quay đầu chỉ ở giao điểm (đầu tuyến đã xét riêng), hoặc khi trước mặt là ngõ cụt
            if n >= _G and cn > 1 and not self.qua(n, h, h2): continue                       # giao điểm không trống đủ ô: chỉ những hướng LUAT cho
            if BEN_CON and vg and not self.ho(*vg): continue
            giua = False
            if n < NO:
                if not self._qua_o(n, h, h2): continue
            elif m < NO: giua = not any(self._qua_o(m, h2, q) for q, w, *_ in KE[m] if w != n and co(w))
            re2 = h < 4 and h2 != h; L.append((h2, m, dai / v, ma, goc, mat, (2 if h2 == h ^ 1 else 1) if re2 else 0, giua, mat | MAT_TROI[n] | MAT_GAN[n] if re2 and n >= NO else mat))
        if n >= NO and cn == 1:
            for e in CAT[n]:
                m, _, _, _, _, gd, h2, h3, _ = e
                if h2 != h ^ 1 and self.phai_cat(gd, h2, h3) and co(m) == 1 and self.ho(m) and not (lm and self.xuyen_loi(e[1])): C.append(e)
        z = self._noi_ke[n, h, dau] = L, C, self._som_quanh(n); return z

    def _cam_re(self, n, h, bac, e):
        """các khoảng giờ không được rời nút n (tới theo hướng h) đi cạnh e: tia trên cạnh, cộng trôi và lố nếu là chỗ rẽ"""
        h2, _, _, ma, goc, mat, re2, _, mk = e; k = (n, h, h2, bac); z = self._cr.get(k)
        if z is None:
            if not mk & self.lua: z = KHONG
            else:
                z = self.cam_canh(ma, goc, bac) if mat & self.lua else KHONG
                if re2 and n >= NO and (tr := self.troi(n, h, bac, h2) + self.lo(n, h, bac)): z = _gop(z + tr)
            self._cr[k] = z
        return z

    def _som_quanh(self, n):
        """giờ sớm nhất có ô nào quanh nút n cháy (kể cả đợt đã qua / đang cháy: khi đó không được đi tắt)"""
        z = self._sq.get(n)
        if z is None: kh = self.khoang; z = self._sq[n] = min([kh[i][0][0] for i in O_GAN[n] if kh[i]], default=INF)
        return z

    def _doi_duoc(self, S, k, t, roi, bac):
        """tới nút rồi ĐỢI ở đó từ t tới roi: LaiRay dừng trước nút 16 px, nên chỉ lo LỐ QUA nút khi đoạn thẳng cuối ngắn hơn quãng dừng đó"""
        n, _, h, _ = k; z = self._troi.get((n, h, bac, "lo")); roi -= T_TROI
        if z is None: z = self.lo(n, h, bac)
        for a, b in z:
            if a < roi and b > t: break
        else: return True
        dai = 0.0
        while k is not None and k[2] == h:
            cha, diem = S[k][2], S[k][4]
            if diem: L = [abs(a[0] - b[0]) + abs(a[1] - b[1]) for a, b in zip(diem, diem[1:])]; dai += L[-1] if L else 0.0
            elif cha is not None: dai += abs(VT[k[0]][0] - VT[cha[0]][0]) + abs(VT[k[0]][1] - VT[cha[0]][1])
            if dai >= 28.0: return True
            k = cha
        return False

    def _dung_duoc(self, n, h, t, bac):
        """tới nút n từ hướng h lúc t rồi DỪNG ở đó: trôi quá nút vài px vẫn không dính, kể cả các đợt sau"""
        return h > 3 or n < NO or not any(b > t for a, b in self.troi(n, h, bac, h ^ 1) + self.lo(n, h, bac))

    @staticmethod
    def _het(g):
        """chạy bộ sinh tới hết"""
        while True:
            try: next(g)
            except StopIteration as e: return e.value

    # ---- hỏi nhanh (R4-R7)
    def _som_hon(self, s):
        """sân này nhưng mọi đợt tia tới sớm hơn `s` giây (tắt vẫn như cũ): tuyến sống ở đó thì ở sân thật còn trễ thêm được chừng `s`"""
        z = self._sh.get(s)
        if z is None:
            z = self._sh[s] = copy(self); z.khoang = [tuple([(a - s, b) for a, b in k]) if k else k for k in self.khoang]; z._bo = {}; z._nut = {}; z._canh = {}; z._troi = {}; z._bd = None; z._xp = {}; z._cd = {}; z._xa_ = {}; z._tg = {}; z._sh = {}; z._sc = None; z._sq = {}; z._cr = {}; z._noi_ke = {}; z._de_vo = [(i, g - s) for i, g in self._de_vo]
        return z

    def thoat(self, x, y, giu, sach=None, tran=120, cat=0, luc=None, it_du=0.0):
        """R4: tuyến sống tới một nút trên đường thuộc các ô `sach` (None = nút sạch hẳn nào cũng được) -> Tuyen (có .du, .o()) | None = HẾT, chắc chắn không có | DO = mở quá `tran` nút mà chưa kết luận.
        it_du > 0: chỉ nhận tuyến còn trễ thêm được từ chừng ấy giây (None = không có lối nào DƯ ĐỦ, có thể vẫn còn lối dư ít hơn)"""
        if it_du > 0:
            m = self._som_hon(it_du); m.tru = self.tru; m.phim_cu = self.phim_cu; z = m.thoat(x, y, giu, sach, tran, cat, luc)
            if z: z._du = None; z.tinh_du = lambda: self.du(z, x, y, giu)
            return z
        do = False; dau = self.nut; con = lambda: max(tran - (self.nut - dau), MO_LUOT)          # một trần cho CẢ lần hỏi, không phải cho từng lần tìm
        if sach is not None and len(sach) <= 12 and not any(n < _G and self.co(n) == 1 for i in sach for n in _DAY[i] or (i,)): return None      # ít ô: hỏi thẳng xem có nút nào dùng được không, khỏi đi tìm khắp sân
        for bac in (1,) if self.gap else (1, 2):
            g = self.tim_dan(None, x, y, giu, bac=bac, quay=True, tran=con(), cat=cat, luc=luc, loc=sach, khan=1)
            z = self._het(g)
            if z:
                z.dich = None; z.tinh_du = lambda: self.du(z, x, y, giu)
                if z.du < 0.03 and self._khan(x, y, giu, 0.0, True) and self.nut - dau < tran:                                     # còn quá ít dư mà đang ở ngoài đường: thử chạy thẳng đã, lên vạch sau
                    w = self._het(self.tim_dan(None, x, y, giu, bac=bac, quay=True, tran=con(), cat=cat, luc=luc, loc=sach, khan=2))
                    if w and (du := self.du(w, x, y, giu)) > z.du: w.dich = None; w._du = du; return w
                return z
            if z is DO or self.nut - dau >= tran: do = True; break                                                      # bậc hẹp còn chưa xong thì bậc rộng (nhiều nút hơn) cũng không xong
        return DO if do else None

    def du(self, t, x, y, giu=-1, tran=0.5):
        """R5: giây khởi hành TRỄ THÊM được (so với giờ định của tuyến) mà cả tuyến vẫn sống (mọi chỗ chồng < 316 px², cùng biên với `kiem`); tối đa `tran`"""
        lo = 0.0; hi = None
        for g in (0.0, tran / 16, tran / 8, tran / 4, tran / 2, tran):                          # đi từ dưới lên: trễ ít mà hỏng thì dừng, dù trễ nhiều hơn lại sống
            if not self.kiem(t, x, y, tre=g, giu=giu)[0]: hi = g; break
            lo = g
        if not hi: return lo
        for _ in range(2):
            g = (lo + hi) / 2
            if self.kiem(t, x, y, tre=g, giu=giu)[0]: lo = g
            else: hi = g
        return lo

    def toi(self, o, x, y, giu, han=None, tran=160, cat=0, bac=1, dat=False):
        """R6: mỗi ĐIỂM BẤM của ô `o` (chỗ đứng trên đường mà bom rơi đúng ô đó) -> [(x, y, "trai" | "phai" | "duoi", giờ tới sớm nhất | None = không tới được (hay quá `han`) | DO = chưa kết luận)]. Chỉ xét ĐI TỚI được, không đòi ở đó sạch sau đó. dat = True: x trả về là chỗ tay lái ngắm khi `nhip(dat=True)` (vạch dọc lệch vào trong ô)"""
        c, r = o % COT, o // COT; L = [(n, b) for n, b in ((nut_d(c - 1, r, 1) if c else None, "trai"), (nut_d(c, r, 0) if c < 14 else None, "phai"), (nut_n(c, r) if r < 12 else None, "duoi")) if n is not None]; dn = {n for n, _ in L if self.co(n) == 1}; ra = {}; do = False
        if dn:
            do = self._het(self.tim_dan(dn, x, y, giu, bac=bac, quay=True, tran=tran, cat=cat, can_sach=False, moi_nut=ra, toi_da=1.0, han=INF if han is None else han)) is DO
        kq = lambda n: None if n not in dn else ra[n] if n in ra and (han is None or ra[n] <= han) else None if n in ra else DO if do else None
        return [(VT[n][0] + (((VACH_DAT if VT[n][0] > c * 40 + 20 else -VACH_DAT) + c * 40 + 20 - VT[n][0]) if dat and n < _N else 0.0), VT[n][1], b, kq(n)) for n, b in L]

    def phim_song(self, x, y, giu, h, tran=64, nhip=0.0105, cat=0):
        """R7: bấm / giữ phím h (None = nhả, đứng yên) hết nhịp này, tính cả trôi theo phím cũ, vẫn an toàn VÀ sau đó còn tuyến sống -> True | False | DO"""
        if not self.lua: return True
        toi = self.now + nhip + self.tre_doi
        if h is None:
            if not self.vung_yen([(x, y), (x, y)], 1, self.now, toi, (0.3, 0.3)): return False
            x2, y2 = x, y
        else:
            if any(a <= self.now <= b for a, b in self.lo_dau(x, y, giu, h, 14.0)) or not self.vet_yen(x, y, h, (nhip + self.tre_doi) * self.v, toi, 0.3, 1): return False
            x2, y2 = self.vet(x, y, h, nhip * self.v, self.the_gioi(toi)[0])[-1]
        z = self.thoat(x2, y2, h, None, tran, cat, self.now + nhip); return z if z is DO else z is not None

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
                if not any(self.khoang[i] for i in o_vung(min(xa, xb) - 16, min(ya, yb) + 4, max(xa, xb) + 16, max(ya, yb) + 19)): t += q / v; tong += q / v; continue
                for k in range(n):
                    t += dt; px, py = xa + (xb - xa) * (k + 1) / n, ya + (yb - ya) * (k + 1) / n
                    tong += dt * (1 + 30 * (chong(px, py, [i for i in o_than(px, py) if any(a - 0.01 <= t <= b for a, b in self.khoang[i])]) >= NGUONG))
            return tong
        for n, diem, h, them, _ in self.bat_dau(x, y, giu):
            T = sum(abs(a[0] - b[0]) + abs(a[1] - b[1]) for a, b in zip(diem, diem[1:])) / v; g = gia(diem, now) + them; k = (n, 0, h, 0)
            if k not in S or g < S[k][1]: S[k] = (now + T, g, None, now, diem); dem += 1; heappush(dong, (g, dem, k))
        xong = set()
        while dong and len(xong) < TRAN_CUU:
            g, _, k = heappop(dong)
            if k[0] in xong: continue
            xong.add(k[0]); n, _, h, _ = k; t = S[k][0]; K = self.nguy(n, 1)
            if n < _G and not any(a < t + 0.5 and b > t for a, b in K) and (S[k][2] is not None or not any(a < t + 0.5 and b > t + 0.01 for a, b in self.cam_doan([S[k][4][-1]] * 2, 1, (0.3, 0.3)))) and (n >= NO or not self.co_duong(n)): z = self._dung(S, k, None, 1); z.cuu = True; return z
            canh = [(h2, m, dai, ma, goc, None, h2) for h2, m, dai, ma, goc, _, vg in KE[n] if (n >= NO or h > 3 or self._qua_o(n, h, h2)) and self.ho(*vg) and (n < _G or self.co(n) == 1 or self.qua(n, h, h2))] + [(h2, m, dai, ma, goc, q, h3) for m, q, dai, ma, goc, gd, h2, h3, _ in CAT[n] if self.phai_cat(gd, h2, h3) and self.ho(m) and not (self._lb and self.xuyen_loi(q))]
            for h2, m, dai, ma, goc, q, h3 in canh:
                cm = self.co(m)
                if m in xong or not cm or cm == 2 and self.co(n) != 2 or self._lm and self._lm[m] & ~self._lm[n]: continue
                T = dai / v; g2 = g + gia(q or (VT[n], VT[m]), t) + (GIA["re"] if h2 != h else 0.0) + (GIA["o"] if m < NO or q else 0.0); k2 = (m, 0, h3, 0)
                if k2 not in S or g2 < S[k2][1]: S[k2] = (t + T, g2, k, t, q); dem += 1; heappush(dong, (g2, dem, k2))
        return None

    def toi_doi(self, ds, x, y, giu, tran=120, cat=0):
        """hỏi NHIỀU ĐÍCH một lượt (não chọn việc): mỗi ô trong `ds` -> (ô, giờ tới, giây phải ĐỢI TIA dọc đường), xếp đích không phải đợi lên trước rồi tới giờ tới; không tới được / chưa tìm xong thì (ô, None | DO, None), xếp cuối. ~0,3 ms mỗi đích với lõi C"""
        ra = []
        for o in ds:
            dn = self.nut_dich(o); t = self._het(self.tim_dan(dn, x, y, giu, bac=1, quay=True, tran=tran, cat=cat)) if dn else None
            ra.append((o, t.toi_luc(), t.phai_doi(self.now)) if t else (o, t, None))
        return sorted(ra, key=lambda z: (z[2] is None, (z[2] or 0.0) > DOI_KE + 0.02, z[1] if z[2] is not None else 0.0))

    def co_duong(self, i): return any(self.co(n) == 1 for n in _DAY[i])

    def _dung(self, S, k, dich, bac):
        L = []; roi = INF; dau = None
        while k is not None:
            if S[k][2] is None: dau = S[k][3]; goc = S[k][4][0] if S[k][4] else None
            t, _, cha, r_, diem = S[k]; n = k[0]; L.append(Diem(n, *VT[n], t, roi, k[2])); roi = r_
            if diem is not None and len(diem) > 1:                      # các điểm trung gian: từ chỗ đang đứng, hoặc khúc cắt
                dai = [abs(a[0] - b[0]) + abs(a[1] - b[1]) for a, b in zip(diem, diem[1:])]; t1 = max(r_, t - sum(dai) / self.v) if S[k][2] is None else r_; Q = []      # đoạn xuất phát: trễ phím / khựng nằm TRONG giờ đi, không phải giờ đợi
                for (a, b), q in zip(zip(diem, diem[1:]), dai):
                    t1 += q / self.v
                    if q > 0.7: Q.append(Diem(-1, b[0], b[1], t1, t1, _huong(a, b)))
                if Q: Q[-1].n = n; Q[-1].roi = L[-1].roi; L[-1:] = Q[::-1]
                else: L[-1].h = k[2] if k[2] < 4 else None
                L[-1].den = max(L[-1].den, self.now)
            k = cha
        z = Tuyen(L[::-1], None, None, bac); z.cho = dau; z.goc = goc; return z

    # ---- kiểm lại một tuyến đang chạy
    def kiem(self, tuyen, x, y, lech=None, tre=0.0, giu=-1):
        """chạy hết phần còn lại của tuyến từ (x, y) ngay bây giờ (muộn thêm `tre` giây) có an toàn theo giờ, có còn trống không -> (được, lý do). Dùng LỆCH THẬT của thân ở đoạn đang chạy.
        giu = phím đang giữ (None = đang đứng; -1 = không biết): phím sắp bấm khác phím này thì thân còn trôi theo phím cũ theo VỆT THẬT (lo_dau) rồi mới chạy; đang đợi / hết tuyến thì xét ở CHỖ ĐỨNG THẬT, không ở nút"""
        t = self.now + tre if tuyen.cho is None or tuyen.k else max(self.now, tuyen.cho) + tre; bac = tuyen.bac; v = self.v; d = tuyen.d; k = tuyen.k; px, py = x, y; dau = True
        if self._lb:                                                                            # đã ở ngoài lõi quả đang miễn (vừa thả, vừa hiện) mà tuyến còn đi vào lại, kể cả điểm giữa của khúc cắt
            cu = self.trong_loi(x, y)
            for p in d[k:]:
                z = self.trong_loi(p.x, p.y)
                if z & ~cu: return False, "chan"
                cu = z
            if k < len(d) and d[k].h is not None and self.xuyen_loi([(x, y), (d[k].x, y) if d[k].h < 2 else (x, d[k].y)]): return False, "chan"      # khúc đang chạy, từ chỗ thân đứng thật
        if t > self.now and any(a < t and b > self.now for a, b in self.cam_doan([(x, y), (x, y)], max(bac, 1), (0.3, 0.3)) + (self._lo_tai(x, y, giu, max(bac, 1), 0.0) if giu not in (None, -1) and t > self.now + tre + DOI_KE else [])): return False, "tia_cho"
        if t > self.now + tre + DOI_KE and tuyen.goc is not None: px, py = tuyen.goc                      # đang nhích quanh chỗ xuất phát: tới giờ rời thì đã về lại đó
        q1 = k
        for q in range(k, len(d)):
            if not dau and q <= q1: continue
            p = d[q]
            if p.n >= 0 and (not (z := self.co(p.n)) or z > 1 and p.n >= _G and q + 1 < len(d) and p.h is not None and d[q + 1].h is not None and not self.qua(p.n, p.h, d[q + 1].h)): return False, "chan"
            if dau:
                while q1 + 1 < len(d) and d[q1 + 1].h == p.h and not d[q1].doi and abs(d[q1].x - x) + abs(d[q1].y - y) < 80.0 and (d[q1].n < 0 or self.co(d[q1].n)): q1 += 1      # cả đoạn thẳng tới chỗ rẽ / chỗ đợi: thân giữ nguyên độ lệch hiện có
                p = d[q1]
                if p.h is not None and p.n >= 0 and (abs(p.y - py) if p.h < 2 else abs(p.x - px)) > 12.0: return False, "lech"      # thân không còn ở trên đoạn này: chạy tiếp theo phím thì không tới được p
                if p.h is not None and giu != -1 and t <= self.now + tre + DOI_KE and (giu != p.h or self.phim_cu):
                    if any(a <= t and b >= self.now for a, b in self.lo_dau(x, y, giu, p.h, abs(p.x - px) + abs(p.y - py))): return False, "troi_dau"
                    if giu is not None and giu != p.h: t += self.tre_doi
                diem = [(px, py), (p.x, py) if p.h is not None and p.h < 2 else (px, p.y)]; T = (abs(p.x - px) if p.h is not None and p.h < 2 else abs(p.y - py)) / v
                cam = self.cam_doan(diem, max(bac, 1), (0.3, 0.3)); dau = False
            elif d[q - 1].n >= 0 and p.n >= 0:
                e = next((z for z in KE[d[q - 1].n] if z[1] == p.n), None)
                if e is None: continue
                T = e[2] / v; cam = self.cam_canh(e[3], e[4], max(bac, 1)) if e[5] & self.lua else KHONG
            else: T = (abs(p.x - d[q - 1].x) + abs(p.y - d[q - 1].y)) / v; cam = self.cam_doan([(d[q - 1].x, d[q - 1].y), (p.x, p.y)], max(bac, 1))
            roi = max(t, d[q - 1].roi) if q > q1 and d[q - 1].doi else t
            if _som(roi, cam) > roi + 1e-5: return False, "tia"
            if q > q1 and roi > t + 1e-3 and d[q - 1].n >= 0 and any(a < roi and b > t for a, b in self.nguy(d[q - 1].n, max(bac, 1))): return False, "tia_cho"
            if q <= q1 and d[q1].doi and d[q1].roi > t + T:                                        # sắp dừng đợi ở cuối đoạn này: xét chỗ thân SẼ đứng thật (giữ độ lệch hiện có; tới sát rồi thì đúng chỗ đang ở), suốt tới giờ rời, kể cả lố qua
                p = d[q1]; cd = (x, y) if giu is None and T * v <= 16.0 else diem[-1]
                if any(a < p.roi and b > t for a, b in self.cam_doan([cd, cd], max(bac, 1), (0.3, 0.3))) or giu is not None and giu >= 0 and T * v <= 16.0 and any(a < p.roi - T_TROI and b > self.now for a, b in self._lo_tai(x, y, giu, max(bac, 1))): return False, "cho_dung"      # còn xa hơn 16 px thì LaiRay dừng trước điểm đợi 16 px (t.doi), không lố tới
            t = roi + T; q2 = max(q, q1)                                                           # tới chỗ rẽ q2: thân còn trôi theo phím cũ, trôi tới mức p95 mà dính thì không được rẽ ở đó lúc này
            if q2 + 1 < len(d) and d[q2].n >= NO and d[q2].h is not None and d[q2 + 1].h not in (None, d[q2].h) and not d[q2].doi and any(a <= t <= b for a, b in self.troi(d[q2].n, d[q2].h, max(bac, 1), d[q2 + 1].h) + (self.lo(d[q2].n, d[q2].h, max(bac, 1)) if q > q1 or abs(diem[-1][0] - d[q2].x) + abs(diem[-1][1] - d[q2].y) < 0.7 or not MAT_GAN[d[q2].n] & self.lua else self._lo_tai(*diem[-1], d[q2].h, max(bac, 1)))): return False, "tia_troi"      # chỗ rẽ gần nhất: lố từ độ lệch THẬT của thân
            if q2 + 1 < len(d) and d[q2].n < 0 and d[q2].h is not None and d[q2 + 1].h not in (None, d[q2].h) and any(a <= t <= b for a, b in self._lo_tai(*(diem[-1] if q <= q1 else (d[q2].x, d[q2].y)), d[q2].h, max(bac, 1))): return False, "tia_troi"      # góc của khúc cắt / của đoạn lên đường
        if k >= len(d) - 1 and not dau:                                                        # đoạn cuối: tính theo chỗ SẼ ĐỨNG THẬT (giữ độ lệch hiện có so với đường; tới nơi rồi thì đúng chỗ đang ở)
            cd = diem[-1] if abs(diem[-1][0] - x) + abs(diem[-1][1] - y) > 3.0 else (x, y); z = self.cam_doan([cd, cd], 1, (0.3, 0.3))
            if z and z[-1][1] > self.now: return False, "cuoi_chay"
        if d[-1].n >= 0 and any(b > t for a, b in self.nguy(d[-1].n, max(bac, 1)) + (self.lo(d[-1].n, d[-1].h, max(bac, 1)) if d[-1].h is not None else KHONG)): return False, "cuoi_chay"
        return True, ""


def _tren(d, s):
    """điểm cách đầu đường gấp khúc d một quãng s; quá cuối thì đứng ở cuối"""
    for (a, b), (c, e) in zip(d, d[1:]):
        q = abs(c - a) + abs(e - b)
        if s <= q and q > 0: return a + (c - a) * s / q, b + (e - b) * s / q
        s -= q
    return d[-1]


def o_than(x, y): return o_vung(x - 16, y + 4, x + 16 - 1e-6, y + 19 - 1e-6)


def _xuyen(X, Y, diem):
    for (a, b), (c, d) in zip(diem, diem[1:]):
        if (abs(a - X) >= LOI or abs(b - Y) >= LOI) and min(a, c) < X + LOI and max(a, c) > X - LOI and min(b, d) < Y + LOI and max(b, d) > Y - LOI: return True
    return False


def o_khung(x, y):
    """các ô mà KHUNG VA VẬT 40 x 40 quanh (x, y) đang đè > 2 px (2 px = cỡ nhiễu của số đo). Khung không lấn được vào tường / thùng / bom nằm sẵn, nên ô có bom mà nằm trong đây = bom hiện ra lúc mình đang đè, chưa rời hẳn: được MIỄN (bom mình hay bom máy).
    Đo từ 183 bản ghi 23/12/2026: tai_lieu/phan_tich/20261223_luat_va_vat.md câu 3, 5. Bom đang lăn / bay: chưa biết, người gọi phải tự bỏ ra"""
    return o_vung(x - 18, y - 18, x + 18, y + 18)


CHOT = 8.0                                                 # px: hướng ở giao điểm chốt khi còn cách chừng này; đích đổi muộn hơn thì để giao điểm sau (B5)


class TheoRay:
    """GIỮ TUYẾN: chỉ tính lại khi đích đổi (rẽ ở giao điểm kế), tuyến hết an toàn / bị chặn, hoặc thân lệch khỏi tuyến. ly = việc nhịp này: giu | moi | doi_dich | tranh | quay_dau | thoat | quanh_dich | vong | bi | dung.
    MỖI NHỊP: kiểm sống tuyến đang chạy (rẻ, luôn làm) -> tìm tuyến mới trong ngân sách NGAN lượt, chưa xong thì để dở ở `viec`, nhịp sau tìm tiếp. Tuyến hết an toàn thì KHÔNG giữ: tìm chỗ sạch ngay trong nhịp.
    Kết quả tìm chỗ sống có BA loại, không trộn: có tuyến | HẾT (đã tìm hết mà không có: chỉ lúc này mới mở `cuu`) | DỞ (hết ngân sách nhịp: tìm thêm, vẫn chưa xong thì `_phan_xa` một nhịp rồi nhịp sau tìm lại)"""
    GAN = 9.0                                                # px: tới gần cuối tuyến chừng này thì tính tiếp đoạn sau (khỏi khựng)
    def __init__(self): self.xoa()

    def xoa(self):
        """về như mới: gọi lúc bắt đầu trận / hồi sinh; đồng hồ trận lùi hay nhảy quá 1 s thì `nhip` tự gọi"""
        self.now = None; self.giu = None; self.phim_cu = None; self.hen = None; self.tru = frozenset(); self.kt = None; self.vi_tru = False; self.dq = None; self.xem = -9.0; self.dat = self.ngay = self.tim_lai = self.lai_vach = False; self.bom_duoi = frozenset(); self.tt = ""; self.toi = None; self.cho = (0.0, 0.0); self.cat = 0; self.k_cat = 0;       # phim_cu = (phím trước phím đang giữ, giờ đổi); cat = 1: vừa cắt một ô, chưa qua giao điểm đủ 4 ô; k_cat = đã xét tới điểm nào của tuyến
        self.t = None; self.ly = ""; self.dem = {}; self.hut = None; self.bo_qua = (None, 0.0); self.lui_cu = None; self.len_cu = (None, -9.0); self.len_nha = -9.0; self.dau = None; self.lai_hoi = False; self.hoi_dich = None; self.dao = None; self.ns = 0; self.viec = None; self.den = None      # den = (đích, giờ bắt đầu ở cuối tuyến mà không có việc mới, ô để chạy vòng quanh, điểm cuối đó, hướng đầu quay của quãng nhích); viec = lần tìm tới đích đang dở (qua nhiều nhịp)

    def bo(self):
        """R3: quên tuyến (việc khác vừa lái thân đi chỗ khác); nhịp sau nhận lại từ chỗ bất kỳ, kể cả giữa ô. Giữ lại phím vừa đổi và cờ "vừa cắt" """
        self.t = self.viec = self.den = self.lui_cu = None; self.ly = ""; self.bo_qua = (None, 0.0); self.k_cat = 0

    def dang_cat(self): return self.t is not None and self.t.dang_cat()

    def _ghi(self, ly): self.ly = ly; self.dem[ly] = self.dem.get(ly, 0) + 1

    # ---- chia nhịp: mỗi nhịp chỉ mở được chừng `self.ns` lượt (mỗi lượt MO_LUOT nút)
    def _chay(self, g):
        """chạy bộ sinh g tới khi xong hoặc hết ngân sách của nhịp -> (xong, kết quả)"""
        while self.ns > 0:
            self.ns -= 1
            try: next(g)
            except StopIteration as e: self.ns += 0.7; return True, e.value
        return False, None

    def _tim_tu_cho(self, m, x, y, giu, dn, quanh=False):
        """từ chỗ đang đứng tới ĐÍCH, TRONG NGÂN SÁCH của nhịp: không quay đầu trước, quay đầu sau (đang nhích quanh đích thì chiều nào cũng như nhau); bậc an toàn cao trước. -> (tuyến | None, quay đầu?, đã thử hết chưa)"""
        du = None; do = False; rong = 1 if m.gap else 2                                          # bậc rộng nhất được dùng; sân gấp đã thu biên sẵn thì không có bậc 2
        for bac, quay in ((0, True), (2, True), (1, True)) if quanh else ((0, False), (0, True), (2, True), (1, False), (1, True), (2, False)):
            if bac > rong: continue
            xong, t = self._chay(m.tim_dan(dn, x, y, giu, bac=bac, quay=quay, tran=TRAN, cat=self.cat, han=self._han()))
            if not xong: return None, False, False      # mới có tuyến bậc 2 (sát giờ cháy) thì chưa vội theo đích: tìm chỗ sạch trước đã
            do = do or t is DO
            if bac == 2 and quay:                                                              # rộng nhất mà còn không có thì các bậc kia cũng không
                if t is None: return None, False, True
                du = t or None
            elif t:
                if bac == 0 and _cho_lau(t, m.now) > DOI_NHIEU:                                          # bậc 0 đòi đứng xa mọi cột cháy nên bắt ĐỢI lâu: bậc 1 (vẫn đủ biên giờ, chỉ bớt px đệm) đi được ngay thì đi
                    xong, z = self._chay(m.tim_dan(dn, x, y, giu, bac=1, quay=True, tran=TRAN, cat=self.cat, han=self._han()))
                    if xong and z and z.toi_luc() < t.toi_luc() - DOI_NHIEU: return z, True, True
                return t, quay, True
        if du is not None:                                                    # chỉ còn tuyến SÁT GIỜ (bậc 2): đường nhanh nhất thắng luật ở trên vạch, kể cả chạy thẳng giữa ô
            xong, z = self._chay(m.tim_dan(dn, x, y, giu, bac=2, quay=True, tran=TRAN, cat=self.cat, han=self._han(), khan=2))
            if xong and z and z.toi_luc() < du.toi_luc() - 0.02: du = z
        return du, True, du is not None or not do

    def _han(self):
        """có hẹn thì mọi tuyến tới đích SAU hạn đều bị loại ngay trong lúc tìm (quay đầu kịp thì chọn quay đầu)"""
        return self.hen[1] if self.hen else INF

    def _tre_han(self, m, t, x, y, dn, dich):
        """đang có hẹn: tính lại giờ tới đích của tuyến đang chạy (t.luc) từ chỗ thân đang ở, kể cả chỗ phải đợi -> đã trễ hạn chưa. Đã ở trong ô đích, hay tuyến này không đi tới đích thì không xét"""
        t.luc = None
        if not self.hen or not dn or t.dich != dich or int((y + 4) // 40) * COT + int(x // 40) == dich: return False
        t.luc = self._gio_toi(m, t, x, y, dn); return t.luc is not None and t.luc > self.hen[1] + TRE_HAN

    @staticmethod
    def _gio_toi(m, t, x, y, dn):
        """giờ tới đích của tuyến đang chạy tính lại từ chỗ thân đang ở, kể cả các chỗ phải đợi | None = tuyến này không đi tới đích"""
        g = m.now if t.cho is None or t.k else max(m.now, t.cho); px, py = x, y
        for p in t.d[t.k:]:
            g += (abs(p.x - px) + abs(p.y - py)) / m.v; px, py = p.x, p.y
            if p.n in dn: return g
            if p.doi: g = max(g, p.roi)
        return None

    def _xem_lai(self, m, t, x, y, giu, dn, dich):
        """đang phải ĐỢI: sân đổi (bom nổ sớm, tia mất, thân đã sang chỗ khác) thì giờ đợi cũ có khi thừa mà `kiem` chỉ hỏi còn SỐNG không. Mỗi XEM_LAI s tìm lại từ chỗ đang đứng; tới sớm hơn hẳn, không kém an toàn, còn dư giờ thì lấy -> tuyến | None"""
        if not dn or t.dich != dich or m.now - self.xem < XEM_LAI or t.phai_doi(m.now) <= 0.12 or self.dang_cat(): return None
        self.xem = m.now; g = self._gio_toi(m, t, x, y, dn)
        if g is None: return None
        self.ns = 2 * NGAN; z, _, _ = self._tim_tu_cho(m, x, y, giu, dn, True)
        return z if z is not None and z.bac <= t.bac and z.toi_luc() < g - 0.1 and (not m.lua or m.du(z, x, y, giu) >= 0.1) else None

    def _tim_song(self, m, x, y, giu):
        """chỗ SỐNG gần nhất từ chỗ đang đứng (quay đầu cũng được), bậc an toàn cao trước -> (tuyến | None, "co" | "het" | "do")"""
        do = False; them = NGAN_DO
        for cat in (self.cat, 0) if self.cat else (0,):                                      # vừa cắt một ô: cấm cắt nữa, trừ khi không còn lối sống nào khác
            for bac, quay, khan in ((0, False, 0), (0, True, 0), (0, True, 1), (1, True, 1), (2, True, 2)):      # đi tới / rẽ được thì khỏi quay đầu; ngoài đường mà lên vạch ngay không kịp thì chạy thẳng đã
                if bac == 2 and m.gap or giu is None and not quay or not bac and khan and not m._khan(x, y, giu): continue
                g = m.tim_dan(None, x, y, giu, bac=bac, quay=quay, tran=TRAN, cat=cat, khan=khan); xong, t = self._chay(g)
                if not xong and them > 0: self.ns = them; xong, t = self._chay(g); them = self.ns; self._dem("tim_them")
                if not xong: return None, "do"
                if t: return t, "co"
                do = do or t is DO
        return None, "do" if do else "het"

    def song_tren(self, m, x, y, giu, sach=None):
        """HỎI RẺ trước khi gọi m.thoat trên SÂN THỬ m (~0,1 ms): tuyến đang chạy còn sống trên sân đó và kết thúc ở ô sạch (thuộc `sach` nếu có) -> True | False = chưa biết, phải gọi thoat"""
        t = self.t
        if t is None or t.bi or t.cuu or t.k >= len(t.d) or t.d[-1].n < 0 or sach is not None and XEP[t.d[-1].n] not in sach or m.khoang[XEP[t.d[-1].n]]: return False
        return m.kiem(t, x, y, giu=giu)[0]

    def _loi_giua(self, m, x, y, truc):
        """LỐI GIỮA Ô là đường duy nhất: thân đang ngay làn giữa của trục a, đi được theo trục a, mà mọi vạch của ô mình đều bị vật cản chặn cả hai đầu (hàng dưới cùng có vật ở trên, hành lang một ô) -> (a,). Không phải vậy thì giữ nguyên `truc`"""
        cx, cy = int(x // 40) * 40 + 20.0, int(y // 40) * 40 + 20.0; kin = lambda u, w, a: all(self._di_duoc(m, u, w, h) < 4.0 for h in (2 * a, 2 * a + 1))
        if truc and not kin(x, y, truc[0]): return truc
        for a, le in ((0, y - cy), (1, x - cx)):
            if abs(le) > 6.5 or kin(x, y, a): continue
            if a == 0 and all(kin(u, cy, 1) for u in (cx - 17.0, cx + 17.0)): return (0,)
            if a == 1 and kin(cx, cy + LECH, 0) and not any(m.co(n) for n in _DAY[int(cy // 40) * COT + int(cx // 40)] if n < _N): return (1,)
        return truc

    @staticmethod
    def _di_duoc(m, x, y, h, px=12.0):
        """bấm h thì thân đi được thật bao nhiêu px dọc h trong `px` tới (vật cản, lõi bom đang miễn)"""
        e = m.vet(x, y, h, px, m.the_gioi(m.now)[0])[-1]; return (e[0] - x) * VEC[h][0] + (e[1] - y) * VEC[h][1]

    def _len_vach(self, m, t, x, y, den=None):
        """đang đợi ở giữa ô: phím đi về vạch dùng được gần nhất của ô mình mà cả quãng đi lẫn chỗ đợi trên vạch (kể cả trôi lố LEN_LO px) đều YÊN tới giờ rời, và còn kịp quay lại -> phím | None (không vạch nào yên: đợi ở giữa ô).
        Chọn MỘT vạch cho cả lượt: đang lên vạch nào thì theo tới nơi, chỉ bỏ khi vạch đó hết yên. Sát vạch mà thước vệt bác (nó tính giữ phím thêm ~58 ms nên coi như chạy lố): bấm luôn phím dọc vạch, đà trôi đưa nốt thân lên, đừng quay ra (81: 020441 giây 122, 020128 giây 87)"""
        den = den or t.cho; c, r = min(max(int(x // 40), 0), 14), min(max(int((y + 4) // 40), 0), 12); L = []
        for n in _DAY[r * COT + c]:
            if n >= NO and m.co(n) in (1, 2) and not (m._lb and m._lm[n] & ~m.trong_loi(x, y)):
                q = (x, VT[n][1]) if n >= _N else (VT[n][0], y); d = abs(q[0] - x) + abs(q[1] - y); e = LEN_LO / max(d, 1.0)
                if 2 * d / m.v + 0.06 < den - m.now and m.vung_yen([(x, y), (q[0] + (q[0] - x) * e, q[1] + (q[1] - y) * e)], 1, m.now, den): L.append((d, _huong((x, y), q)))
        L = [z for z in sorted(L) if z[1] not in m.tru and self._di_duoc(m, x, y, z[1]) >= min(z[0], 4.0)]; cu, luc = self.len_cu
        if m.now - luc < 0.06 and (g := [z for z in L if z[1] == cu]): L = g
        for d, h in L:
            g = h if m.vet_chong(x, y, self.giu, h) < NGUONG else next((g for g in ((2, 3) if h < 2 else (0, 1)) if g not in m.tru and self._di_duoc(m, x, y, g) >= 12.0 and m.nhich_duoc(x, y, g) and m.vet_chong(x, y, self.giu, g) < NGUONG), None) if d <= 9.5 else None
            if g is None and d <= 9.5 and None not in m.tru and (m.now - self.len_nha <= 0.035 or m.now - self.len_nha > 0.3) and self.giu == h: g = -1; self.len_nha = self.len_nha if m.now - self.len_nha <= 0.035 else m.now      # phím dọc vạch cũng bị bác: nhả phím 2-4 khung, đà trôi đưa nốt lên vạch
            if g is not None: self.len_cu = h, m.now; return g
        return None

    def _ve_vach(self, m, t, x, y):
        """đang phải đợi mà thân không ở trên vạch nào: các phím đi về vạch dùng được gần nhất của ô mình, gần trước. Ô không có vạch nào (hai bên là tường): đường của nó chính là lối giữa ô, ghi trục đó vào t.truc"""
        c, r = min(max(int(x // 40), 0), 14), min(max(int((y + 4) // 40), 0), 12); o = r * COT + c; L = []
        for n in _DAY[o]:
            if n >= NO and m.co(n) in (1, 2) and any(self._di_duoc(m, *((x, VT[n][1]) if n >= _N else (VT[n][0], y)), h) >= 4.0 for h in ((0, 1) if n >= _N else (2, 3))): d, k = (abs(VT[n][1] - y), 2 if VT[n][1] > y else 3) if n >= _N else (abs(VT[n][0] - x), 0 if VT[n][0] > x else 1); L.append((d, k))
        if not L and m.co(o): t.truc = tuple(sorted({e[0] // 2 for e in m._ke(o, 4, True)[0] if abs((y - r * 40 - 20) if e[0] < 2 else (x - c * 40 - 20)) <= 6.5}))
        return tuple(dict.fromkeys(k for _, k in sorted(L)))

    @staticmethod
    def _con_song(m, x, y, giu, h):
        """R7 không kể phím bị bác (đọc sau khi nhip trả về)"""
        tru, m.tru = m.tru, frozenset()
        try: return m.phim_song(x, y, giu, h)
        finally: m.tru = tru

    def _con_phim(self, m, x, y, giu):
        """mọi TUYẾN đều cần phím bị bác: còn phím ĐI nào khác bấm nhịp này rồi vẫn còn tuyến sống không (R7; nhịp sau hết bị bác). Đứng yên thì `nhip` đã xét riêng -> tuyến một nhịp | None"""
        tru = m.tru; m.tru = frozenset()
        try: h = next((h for h in dict.fromkeys((giu, 0, 1, 2, 3)) if h is not None and h not in tru and m.phim_song(x, y, giu, h) is True), -1)
        finally: m.tru = tru
        return None if h == -1 else self._mot_phim(m, x, y, h)

    @staticmethod
    def _mot_phim(m, x, y, h):
        """tuyến chỉ dùng cho nhịp này: giữ phím h (None = đứng yên)"""
        return Tuyen([Diem(-1, x, y, m.now, m.now, None) if h is None else Diem(-1, x + VEC[h][0] * 14.0, y + VEC[h][1] * 14.0, m.now, m.now, h)], None, None, 1)

    def _phan_xa(self, m, x, y, giu):
        """tìm chưa xong: chỉ cần sống tới nhịp sau. Chọn đứng yên / giữ phím / một trong 4 hướng theo VỆT THẬT, cái nào yên lâu nhất; không cái nào yên thì None"""
        for toi in (0.15, 0.08, 0.04):
            if giu is None and None not in m.tru and m.vung_yen([(x, y), (x, y)], 1, m.now, m.now + toi, (0.3, 0.3)): h = None; break
            h = next((h for h in ((giu,) if giu is not None else ()) + tuple(h for h in range(4) if h != giu) if h not in m.tru and m.vet_yen(x, y, h, 14.0 if toi > 0.05 else 9.0, m.now + toi) and not any(a <= m.now <= b for a, b in m.lo_dau(x, y, giu, h, 14.0))), -1)
            if h != -1: break
        else: return None
        return self._mot_phim(m, x, y, h)

    def _dem(self, ten): self.dem[ten] = self.dem.get(ten, 0) + 1

    def _tim_dich(self, m, dn, dich, p, den, cat, tai_cho):
        """bộ sinh: tuyến từ điểm p (sẽ tới lúc `den`) tới đích mới; đang ở ngay ô đích thì vòng quanh nó"""
        if tai_cho: return (yield from self._vong(m, p, den, dich, cat))
        for bac in (0, 1):
            z = yield from m.tim_dan(dn, tu=(p.n, den, p.h if p.h is not None else 0, cat), bac=bac, tran=TRAN, han=self._han())
            if z:
                if bac == 0 and _cho_lau(z) > DOI_NHIEU:
                    u = yield from m.tim_dan(dn, tu=(p.n, den, p.h if p.h is not None else 0, cat), bac=1, tran=TRAN, han=self._han())
                    if u and u.toi_luc() < z.toi_luc() - DOI_NHIEU: return u
                return z
        return None

    @staticmethod
    def _san_doi(a, b):
        """sân của nhịp b khác sân a (lúc bắt đầu tìm) tới mức phải bỏ kết quả dở: vật cản đổi, có đợt tia mới, hoặc lịch xê quá XE_LICH"""
        if a.vat != b.vat or a.gap != b.gap or abs(a.v - b.v) > 0.5: return True
        for i, (u, w) in enumerate(zip(a.khoang, b.khoang)):
            if w and u != w:
                for c, d in w:
                    if d > b.now and not any(abs(d - f) <= XE_LICH and (abs(c - e) <= XE_LICH or max(c, e) <= b.now) for e, f in u): return True
        return False

    def _nut_quyet(self, m, x, y, xa=0.0):
        """đang giữa đoạn: (chỉ số điểm trên tuyến mà từ đó mới được theo đích mới, giờ tới đó) = giao điểm kế còn kịp rẽ (đang cắt một ô thì cắt xong, chạy tới giao điểm sau đã); không còn giao điểm nào thì điểm cuối tuyến. xa = px phải còn ít nhất (lần tìm trước chưa kịp xong)"""
        t = self.t; d = t.d; px, py = x, y; dai = 0.0; g = m.now if t.cho is None or t.k else max(m.now, t.cho)
        for q in range(t.k, len(d)):
            p = d[q]; b = abs(p.x - px) + abs(p.y - py); dai += b; g += b / m.v; px, py = p.x, p.y
            if p.n >= _G and dai >= max(CHOT, xa) and m.co(p.n) in (1, 2): return q, g
            if p.doi: g = max(g, p.roi)
        return (len(d) - 1, g) if d[-1].n >= 0 else (None, g)

    def _doi_dich(self, m, t, x, y, dich, dn):
        """ĐÍCH ĐỔI: phần tới giao điểm kế giữ nguyên, tìm phần sau; tìm chưa xong thì để đó, nhịp sau tìm tiếp (tuyến cũ vẫn chạy, vẫn kiểm sống mỗi nhịp). -> tuyến mới | None"""
        c = self.viec; xa = 0.0
        if c is not None and (c["t"] is not t or c["dich"] != dich or self._san_doi(c["m"], m)): c = self.viec = None
        elif c is not None and t.k > c["q"]: xa = 48.0; c = self.viec = None                       # chưa xong mà đã chạy qua giao điểm đó: tìm lại từ giao điểm xa hơn
        if c is None:
            q, den = self._nut_quyet(m, x, y, xa); t.no = 1
            if q is None: t.dich = dich; return None
            p = t.d[q]; tai_cho = dich is not None and int((y + 4) // 40) * COT + int(x // 40) == dich
            c = self.viec = dict(t=t, dich=dich, m=m, q=q, g=self._tim_dich(m, dn, dich, p, den, self._cat_toi(t, q), tai_cho))
        xong, moi = self._chay(c["g"])
        if not xong: return None
        self.viec = None; t.dich = dich; t.no = 1
        if not moi: return None
        q = c["q"]; p = t.d[q]; n = Tuyen(t.d[:q] + [Diem(p.n, p.x, p.y, moi.d[0].den, moi.d[0].roi, p.h)] + moi.d[1:], dich, None, max(moi.bac, t.bac)); n.k = t.k; n.cho = t.cho; n.goc = t.goc; n.moi = t.moi
        return n if self._kiem(m, n, x, y, giu=self.giu)[0] else None

    def _cat_toi(self, t, q):
        """chạy tuyến t từ chỗ đang ở tới điểm q thì cờ "vừa cắt" (chưa qua giao điểm nào từ lần cắt gần nhất) là mấy"""
        cat = self.cat
        for i in range(t.k, q + 1): cat = self._cat_qua(t.d, i, cat)
        return cat

    @staticmethod
    def _cat_qua(d, i, cat):
        p = d[i]; return 0 if p.n >= _G else 1 if p.n < 0 and i and d[i - 1].n >= 0 else cat

    def _nho_nhip(self, m, x, y, giu):
        """đầu mỗi nhịp: phím vừa đổi còn có thể trôi theo phím cũ bao lâu; tuyến đã đi qua khúc cắt / giao điểm nào"""
        if self.now is not None and not -1e-6 <= m.now - self.now <= 1.0: self.xoa()
        if giu is not None and self.giu == giu ^ 1: self.dao = x, y, m.now                       # chỗ vừa đảo chiều
        if giu != self.giu: self.phim_cu = (self.giu, self.now if self.now is not None else m.now)      # bấm ở cuối nhịp trước
        if self.phim_cu is not None:
            cu, luc = self.phim_cu; con = m.tre_doi - (m.now - luc); dx, dy = x - self.cho[0], y - self.cho[1]
            theo_moi = giu is not None and dx * VEC[giu][0] + dy * VEC[giu][1] > 0.7                 # đã thấy thân đi theo phím mới
            if con <= 0.0 or cu is None or cu == giu or theo_moi: self.phim_cu = None
            else: m.phim_cu = cu, con
        self.now = m.now; self.giu = giu; self.cho = (x, y); t = self.t
        if t is not None:
            for i in range(self.k_cat, min(t.k, len(t.d))): self.cat = self._cat_qua(t.d, i, self.cat)
            self.k_cat = max(self.k_cat, min(t.k, len(t.d)))
            if t.k < len(t.d) and t.d[t.k].n < 0 and t.k and t.d[t.k - 1].n >= 0: self.cat = 1          # đang chạy vào giữa ô

    @staticmethod
    def _truc_duong(x, y):
        """trục của đường đi qua chỗ (x, y): 0 = đường dưới (chạy ngang), 1 = đường dọc, None = giao điểm (trục nào cũng được) hoặc ngoài đường"""
        doc = abs(x - 40.0 * round(x / 40.0)) <= 6.5; ngang = abs((y - 28.5 + 20.0) % 40.0 - 20.0) <= 3.5; return None if doc == ngang else 1 if doc else 0

    def nhip(self, m, x, y, giu, dich, hen=None, tru=(), dat=False, ngay=False):
        """như _mot_nhip (xem đó), thêm:
        tru = các phím (0..3, None = nhả) mà cửa của nơi gọi vừa BÁC ở chính nhịp này: tuyến và phím trả lại không dùng chúng. Gọi lại cùng nhịp bao nhiêu lần cũng được (rồi gọi lại LaiRay.nhip).
        dat = True: `dich` là ô SẮP THẢ BOM, đoạn dọc cuối ngắm lệch vào trong ô (VACH_DAT). ngay = True: đích vừa đổi vì việc cũ đã xong, theo đích mới NGAY từ chỗ đang đứng (quay đầu cũng được), không đợi tới giao điểm; bom mới hiện ngay dưới khung thân (vừa thả) thì tự coi là ngay. Đang cắt một ô thì vẫn cắt xong đã.
        Sau khi gọi, đọc: tt = "co" (đang theo tuyến sống) | "khong_toi" (đích này đã tìm hết mà không tới được; tuyến trả về vẫn SỐNG) | "do" (chưa kết luận; tuyến trả về chỉ để sống qua nhịp này) | "het" (đã tìm hết, không còn tuyến sống: tuyến trả về, nếu có, là tuyến CỨU);
        toi = True (tuyến này tới đích) | False (không) | None (đích còn đang tìm)"""
        if not tru and self.t is not None and self.t.bac_tu is not None and m.now - self.t.bac_tu[1] > BAC_LAU:      # thước vệt bác phím của tuyến này suốt BAC_LAU s: tay lái đang phải đứng / đi phím khác mà tuyến thì vẫn "sống", không ai xin tuyến khác -> tự xin
            h = self.t.bac_tu[0]; self.t.bac_tu = None; self._dem("tu_xin"); z = self.nhip(m, x, y, giu, dich, hen, {h}, dat, ngay)
            if self.tt in ("co", "khong_toi"): return z
        if self.vi_tru and not tru: self.t = self.viec = None; self.k_cat = 0; self.vi_tru = False; self.ly = ""      # nhịp trước HẾT vì phím bị bác: bỏ tuyến cứu ấy, hỏi lại từ đầu
        self.lai_hoi = self.dau is not None and self.dau[0] == m.now                            # lần hỏi thứ hai trở đi trong cùng một nhịp
        if not tru and self.dau is not None and self.dau[0] == m.now and self.dau[1] is self.t: self.t.k = self.dau[2]      # hỏi lại cùng nhịp: tính lại từ ĐẦU nhịp. LaiRay của lần hỏi trước có thể đã sang đoạn kế; để nguyên thì t.doi tính theo đoạn kế mà LaiRay lại trả k về đoạn cũ, nhịp nào cũng lùi một đoạn, thân lắc tại chỗ (lô 28, 020722 giây 154,45)
        self.dat = dat; b = m._bom & m.mien; ngay = (ngay or bool(b - self.bom_duoi)) and not self.dang_cat(); self.bom_duoi = b
        m.tru = self.tru = frozenset(tru); t = self.t; self.ngay = ngay and t is not None and t.dich != dich
        if self.ngay: self.t = self.viec = self.den = None; self.k_cat = 0; t = None
        if self.tru and t is not None and (t.k >= len(t.d) or t.d[t.k].h in self.tru): self.t = self.viec = None; self.k_cat = 0      # phím bị bác là phím của tuyến: tìm tuyến khác
        cu = self.t; t = self._mot_nhip(m, x, y, giu, dich, hen); dn = m.nut_dich(dich) if dich is not None else None
        if t is not None and cu is not None and t is not cu and cu.bac_tu is not None and cu.bac_tu[0] == next((p.h for p in t.d[t.k:] if p.h is not None), None): t.bac_tu = cu.bac_tu      # tuyến mới mà vẫn đòi đúng phím đang bị bác
        if self.hut: self.kt = dich if self.hut != "tre_han" else None
        elif dich is None or dich != self.kt or t is not None and dn and any(p.n in dn for p in t.d[t.k:]): self.kt = None
        toi = t is not None and (dich is None or bool(dn) and any(p.n in dn for p in t.d[max(t.k - 1, 0):])); self.toi = False if self.hut == "tre_han" else toi or (False if self.kt is not None else None)
        self.tt = "do" if self.ly == "do" else "het" if t is None or t.bi or t.cuu else "khong_toi" if self.toi is False else "co"
        if self.tru and self.tt not in ("het", "do"):                                          # các phím còn được phép có đi nổi tuyến này không
            h = next((p.h for p in t.d[t.k:] if p.h is not None), None)
            if (h is None or h in self.tru) and (None in self.tru or not m.vung_yen([(x, y), (x, y)], 1, m.now, m.now + 0.15, (0.3, 0.3))): self.tt = "het"
        if self.tru and self.tt == "het" and (z := self._con_phim(m, x, y, giu)) is not None: t = z; self.t = self.viec = None; self.ly = self.tt = "do"; self.toi = None      # tuyến thì hết nhưng còn phím sống qua nhịp này: chưa phải HẾT, nhịp sau tìm lại
        self.vi_tru = bool(self.tru) and self.tt == "het"                                      # HẾT chỉ vì phím bị bác: chỉ đúng trong nhịp này
        if t is not None: t.tru = self.tru; t.vet = lambda h: m.vet_chong(x, y, giu, h, bac=t.bac_thuoc(h)) if m.lua else 0.0; t.sat_phim = None; t.vet_sat = lambda h: m.vet_chong(x, y, giu, h, bac=2) if m.lua else 0.0; t.con_song = lambda h: self._con_song(m, x, y, giu, h)
        self.hoi_dich = dich
        self.dau = (m.now, t, t.k) if t is not None else None                                   # đầu nhịp này của tuyến, xem đầu hàm
        m.tru = frozenset()                                                                     # phím bị bác chỉ có nghĩa trong lần gọi này: để lại trên Mang thì phim_song / thoat hỏi sau đó báo HẾT oan
        return t

    def _mot_nhip(self, m, x, y, giu, dich, hen=None):
        """m = Mang nhịp này; giu = phím đang giữ (0..3 | None); dich = ô đích | None (= chỉ cần chỗ sạch) -> Tuyen | None.
        hen = (từ, đến) (R2): phải CÓ MẶT ở ô đích trong khoảng giờ đó. Tới sớm thì ở lại TRONG ô (điểm xếp ô cách mép >= 2 px): nhích dọc đường quãng dài nhất ô cho phép (>= NHICH_IT khi đủ chỗ), còn dưới 0,1 s hoặc không đủ chỗ thì đứng. Tuyen.toi_luc() = giờ tới, nơi gọi tự so với `đến`"""
        cu = self._han(); self.hen = hen if hen is not None and dich is not None and m.now < hen[1] else None
        if self._han() > cu + 0.02: self.bo_qua = (None, 0.0); self.kt = None                      # bỏ hẹn / hẹn muộn hơn: kết luận "không tới kịp" cũ hết hiệu lực
        t = self.t; da_re = False
        if t is not None and t.hen is not None:                                                # phím rẽ hẹn giờ ở nhịp trước đã gửi chưa
            if t.hen == t.k and t.k + 1 < len(t.d) and giu is not None and giu == t.d[t.k + 1].h != t.d[t.k].h: t.k += 1; da_re = True
            t.hen = None
        self._nho_nhip(m, x, y, giu); cu = self.t; t = self._nhip(m, x, y, giu, dich)
        if t is not None and da_re and t.k < len(t.d) and t.d[t.k].h == giu: t.da_re = True
        if self.t is not None and self.t is not cu: self.k_cat = self.t.k                      # tuyến nối vào tuyến cũ giữ nguyên k; tuyến mới bắt đầu từ 0
        if t is not None: t.nhich_duoc = lambda h, px=15.0, le=0.0: m.nhich_duoc(x, y, h, px, le); t.ra_duoc = lambda h, px: m.ra_duoc(x, y, giu, h, px); t.dam_loi = lambda h, con: m.dam_loi(x, y, h, con); t.ve_kip = lambda h, px, p: m.ve_kip(x, y, h, px, p); t.di_that = lambda h, px: self._di_duoc(m, x, y, h, px); t.con_gio = lambda s: not m.lua or m.kiem(t, x, y, tre=s)[0]; t.yen = lambda: m.vung_yen([(x, y), (x, y)], 1, m.now, m.now + 0.12, (0.3, 0.3))
        if t is None: self.lui_cu = None; return None
        t.ben = None; t.it = INF; tr = self._truc_duong(x, y); t.khung = None
        t.truc = (tr,) if tr is not None else (0, 1) if abs(x - 40.0 * round(x / 40.0)) <= 6.5 else ()      # các trục có vạch đi qua chỗ đang đứng (LaiRay._tuan chỉ đi trên đó)
        if len(t.truc) < 2: t.truc = self._loi_giua(m, x, y, t.truc)
        t.o_dich = False; t.ve = ()
        if t.truc and all(self._di_duoc(m, x, y, h) < 4.0 for a in t.truc for h in (2 * a, 2 * a + 1)): t.truc = ()      # vạch đang đứng bị vật chặn cả hai đầu: sang vạch khác của ô
        if not t.truc:
            t.ve = tuple(h for h in self._ve_vach(m, t, x, y) if self._di_duoc(m, x, y, h) >= 4.0)
            if not t.truc and not t.ve: t.truc = tuple(a for a, le in ((0, y - int(y // 40) * 40 - 20), (1, x - int(x // 40) * 40 - 20)) if abs(le) <= 6.5 and any(self._di_duoc(m, x, y, h) >= 4.0 for h in (2 * a, 2 * a + 1)))      # không vạch nào tới được từ đây: lối giữa ô
        if (self.hen or self.dat) and int((y + 4) // 40) * COT + int(x // 40) == dich: c, r = dich % COT, dich // COT; t.khung = c * 40 + 2.0, c * 40 + 38.0, r * 40 - 2.0, r * 40 + 34.0      # đang ở ô hẹn / sắp thả: đi tuần không ra khỏi ô
        if (self.hen or self.dat) and _D <= t.d[-1].n < _N and XEP[t.d[-1].n] == dich:                         # có hẹn ở ô đích: đoạn dọc cuối phải bám ĐÚNG vạch của ô đó, vạch bên kia kẻ là ô khác
            q = len(t.d) - 1
            while q > 0 and t.d[q].h is not None and t.d[q].h > 1 and t.d[q - 1].h == t.d[q].h: q -= 1
            dat = self.dat and t.k >= q and abs(t.d[-1].x - x) + abs(t.d[-1].y - y) <= DAT_GAN      # còn xa ô thả thì chạy như thường (được chọn vạch, được sửa để sống)
            if self.hen or dat: t.ben = (q, t.d[-1].x, None) if not dat else (q, dich % COT * 40 + 20.0 + (VACH_DAT if t.d[-1].x > dich % COT * 40 + 20 else -VACH_DAT), DAI_DAT)
        if self.hen and self._cho_trong_o(m, t, x, y, giu, dich): return t
        t.len_vach = None
        if t.k == 0 and t.cho is not None and t.cho > m.now + 0.06 and not self.lai_vach:          # phải ĐỢI ngay chỗ xuất phát
            if not t.truc: t.len_vach = self._len_vach(m, t, x, y)                                # đang ở giữa ô mà có vạch yên trong tầm: lên vạch đã, đợi ở đó
            elif t.goc is not None and self._truc_duong(*t.goc) is None and abs(t.goc[0] - 40.0 * round(t.goc[0] / 40.0)) > 6.5 and self.t is t:      # vừa lên tới vạch mà tuyến còn xuất phát từ giữa ô: tìm lại từ trên vạch
                cu, ly = self.t, self.ly; self.lai_vach = True; self.t = self.viec = None; self.bo_qua = (None, 0.0); u = self._mot_nhip(m, x, y, giu, dich, hen); self.lai_vach = False
                if u is not None and not u.bi and not u.cuu and self.ly != "do": return u
                self.t, self.ly = cu, ly
        t.doi = None; t.tai_cho = False; t.lui = 0.0; xa = 150.0; k = min(t.k, len(t.d) - 1); h = t.d[k].h; con = 0.0
        if h is None: h = next((p.h for p in t.d[k:] if p.h is not None), giu)                        # điểm đang đứng ngay trên đó: theo hướng sắp chạy
        if h is None: h = next(z[0] for z in KE[t.d[-1].n if t.d[-1].n >= 0 else 0])
        if t.k == 0 and t.cho is not None and t.cho > m.now + DOI_KE: p = Diem(-1, *(t.goc or (x, y)), m.now, t.cho, h); t.doi = p, 0.0; t.tai_cho = True      # đợi ngay chỗ xuất phát
        elif self.ly in ("dung", "quanh_dich") or t.k >= len(t.d): p = Diem(-1, t.d[-1].x, t.d[-1].y, m.now, m.now + 0.4, h); t.doi = p, 0.0; xa = QUANH; t.o_dich = t.tai_cho = True; t.len_vach = self._len_vach(m, t, x, y, m.now + 0.4) if not t.truc else None      # hết tuyến: nhích dọc đường quanh điểm cuối
        else:
            q, _ = t.diem_doi(x, y, m.now, m.v)
            if q is None and t.d[k].h is None and t.d[k].doi and t.d[k].roi > m.now + DOI_KE: q = k
            if q is None: self.lui_cu = None; t.song = m.sua_song(t, x, y); return t
            p = t.d[q]; mep = self._mep(m, p, h, x, y)
            if mep is None:                                                                       # quanh điểm đợi chỗ nào cũng cháy trước giờ rời: bỏ tuyến, tìm lại một lần từ chỗ đang đứng
                if not self.tim_lai: self.t = self.viec = None; self.tim_lai = True; self._dem("mep"); z = self._mot_nhip(m, x, y, giu, dich, hen); self.tim_lai = False; return z
                mep = 0.0
            t.doi = p, mep
        con = lambda h: (p.x - x) * VEC[h][0] + (p.y - y) * VEC[h][1]
        i = next((i for i, z in enumerate(t.d) if z is p), None); giua = bool(i) and 0 <= t.d[i - 1].n < NO and t.k >= i      # đang đi thẳng giữa ô (bị kẹp hai bên): nhích dọc chính lối đó
        if not giua and (tr := self._truc_duong(p.x, p.y)) is not None and tr != h // 2:         # tới điểm đợi theo hướng VUÔNG GÓC với đường của nó: nhích dọc ĐƯỜNG, không nhích ngang ra giữa ô
            if con(h) > 10.0 and not (t.tai_cho and p.roi - m.now > (con(h) + 34.0) / m.v + 0.1): t.doi = None; self.lui_cu = None; t.song = m.sua_song(t, x, y); return t      # còn xa: cứ tới đó đã. p là chỗ XUẤT PHÁT của tuyến mà còn lâu mới tới giờ rời thì vẫn là đang đợi: xoá hẹn đợi thì LaiRay chạy về p, tới gần lại đi lên vạch / sang ô bên, lắc +-10 px mãi (212222 giây 59,4)
            h = next((z.h for z in t.d[t.k:] if z.h is not None and z.h // 2 == tr), 2 * tr); t.doi = p, 0.0; t.tai_cho = True      # nút p yên; dọc đường của nó thì lùi phía nào cũng được, m.lui tự kiểm
        if xa == QUANH:                                                                           # quanh đích: cứ CHẠY TỚI quá đích QUANH px rồi mới quay lại, về quá đích QUANH px nữa... (đích mới thường có trong ~50 ms: đa số khỏi quay đầu lần nào)
            g = self.den[4] if self.den and self.den[4] is not None else giu if giu is not None and giu // 2 == h // 2 else h; p2 = Diem(-1, p.x + VEC[g][0] * QUANH, p.y + VEC[g][1] * QUANH, m.now, p.roi, g)
            if m.yen_quanh(p2, g, x, y, 2 * QUANH):
                if self.den: self.den[4] = g
                t.doi = (p2, 0.0, g); t.lui = 2 * QUANH; self.lui_cu = None; t.song = m.sua_song(t, x, y); return t
        mep = t.doi[1]
        if True:                                                                                  # tính lại MỖI nhịp: trước 24/12 nhớ 30 ms theo (điểm đợi, trục) mà không kể lịch tia / hướng / giờ rời, sân thêm tia thì vẫn lùi theo quãng cũ (Codex soi 4 #60)
            goc = h, mep                                                                          # mep = 0 có HAI nghĩa, phân biệt bằng t.tai_cho: True = p chỉ là chỗ đang đứng / chỗ xuất phát, lui phía nào cũng được (sát tia cả hai phía thì nhích ở quãng xa hơn); False = `_mep` nói CHỈ ĐÚNG NÚT p mới yên
            for h, mep in ((h, mep), (h ^ 1, 0.0), (h, 16.0)) if t.tai_cho else ((h, mep),):
                t.lui = m.lui(p, h, p.roi, con(h), x, y, mep, xa)
                if t.lui: break
            if not t.lui: h, mep = goc                                                            # không cách nào có quãng lùi: đợi đúng cách ban đầu, không phải cách thử cuối cùng
        t.doi = (p, mep, h)
        t.song = m.sua_song(t, x, y); return t

    @staticmethod
    def _mep(m, p, h, x, y):
        """phải đợi ở điểm p: dừng trước p bao nhiêu px. 16 (khỏi lố qua p) nếu chỗ đó yên tới lúc rời; không thì sát p hơn, miễn là lố qua cũng yên"""
        dc, dr = VEC[h]; gx, gy = (p.x, y) if h < 2 else (x, p.y)
        for mep in (16.0, 9.0, 3.0):
            if m.vung_yen([(gx - dc * (mep + 5.0), gy - dr * (mep + 5.0)), (gx - dc * (mep - 9.5), gy - dr * (mep - 9.5))], 1, m.now, p.roi, (0.3, 0.3)): return mep
        for mep in (16.0, 9.0):                                                                 # lố qua thì không yên ở đâu cả: chỉ xét chỗ sẽ đứng
            if m.vung_yen([(gx - dc * (mep + 4.0), gy - dr * (mep + 4.0)), (gx - dc * (mep - 3.0), gy - dr * (mep - 3.0))], 1, m.now, p.roi, (0.3, 0.3)): return mep
        return next((mep for mep in (3.0, 0.0) if m.vung_yen([(gx - dc * mep, gy - dr * mep)] * 2, 1, m.now, p.roi, (0.3, 0.3))), None)      # đứng càng sát nút p càng tốt; ngay nút cũng cháy: None

    def _cho_trong_o(self, m, t, x, y, giu, dich):
        """có hẹn mà đã ở trong ô đích, hết tuyến: đặt t.doi / t.lui để LaiRay nhích qua lại TRONG ô tới giờ hẹn -> đã đặt chưa"""
        c, r = dich % COT, dich // COT; px, py = x - c * 40, y + 4 - r * 40
        if self.ly not in ("quanh_dich", "dung") or not (-12.0 <= px <= 52.0 and -6.0 <= py <= 46.0): return False      # lệch sang ô bên vài px (vạch bên kia kẻ): vẫn đợi ở đây, LaiRay vừa nhích vừa về đúng vạch t.ben
        self.lui_cu = None; t.song = m.sua_song(t, x, y); den = self.hen[1]; tr = 0 if _N <= t.d[-1].n < _G else 1; TR = [tr]
        if tr and r < 12 and m.co(nut_n(c, r)) == 1 and abs(y - r * 40 - 28.5) <= 7.0: TR.append(0)      # đường dọc trong ô không đủ chỗ mà đang ở ngay đường dưới của ô: nhích dọc đường dưới
        if not tr: TR += [1] * any(m.co(n) == 1 and abs(x - VT[n][0]) <= 7.0 for n in _DAY[dich] if n < _N)
        for tr, h in ((tr, h) for tr in TR for h in ((2 * tr, 2 * tr + 1) if giu != 2 * tr + 1 else (2 * tr + 1, 2 * tr))):      # đang chạy chiều nào thì chạy nốt chiều ấy
            lo, hi = (c * 40 + 2.0, c * 40 + 38.0) if tr == 0 else (r * 40 - 2.0, r * 40 + 34.0)
            d = 1 if h in (0, 2) else -1; mut = (hi if d > 0 else lo) - d * LO_NHICH; dai = hi - lo - 2 * LO_NHICH                                 # đảo phím sớm LO_NHICH px để trôi tới mức p95 vẫn cách mép ô 2 px
            p = Diem(-1, mut, y, m.now, den, h) if tr == 0 else Diem(-1, x, mut, m.now, den, h); dau, cuoi = ((mut + d * LO_NHICH, y), (mut - d * (dai + LO_NHICH), y)) if tr == 0 else ((x, mut + d * LO_NHICH), (x, mut - d * (dai + LO_NHICH)))
            if m._quang_trong(lambda q: (dau[0] + (cuoi[0] - dau[0]) * q / 100.0, dau[1] + (cuoi[1] - dau[1]) * q / 100.0), 0, 100, (x, y)) and m.vung_yen([dau, cuoi], 1, m.now, den): t.doi = p, 0.0, h; t.lui = t.it = dai; return True
        if not (1.0 <= px <= 39.0 and 1.0 <= py <= 39.0):                                       # không nhích được mà điểm xếp ô còn ở ô bên: bước vào ô hẹn đã
            g = 0 if px < 1.0 else 1 if px > 39.0 else 2 if py < 1.0 else 3; p = Diem(-1, c * 40 + (3.0 if g == 0 else 37.0), y, m.now, den, g) if g < 2 else Diem(-1, x, r * 40 + (0.0 if g == 2 else 32.0), m.now, den, g); t.doi = p, 0.0, g; t.lui = 0.0; return True
        tr = TR[0]; h0 = 2 * tr
        t.doi = Diem(-1, x, y, m.now, den, giu if giu is not None and giu // 2 == tr else h0), 0.0, giu if giu is not None and giu // 2 == tr else h0; t.lui = 0.0; return True      # không có quãng yên trong ô: đứng (LaiRay._dung tự né nếu chỗ này sắp cháy)

    def _nhip(self, m, x, y, giu, dich):
        t = self.t; dn = m.nut_dich(dich) if dich is not None else None; self.hut = None
        if dn == []: dn = None; self.hut = "o_dich_chan"
        if t is not None and t.k == len(t.d) - 1 and t.d[-1].h is not None:                     # đoạn cuối mà thân lệch hẳn khỏi đường (bị kéo, vừa quay lui lúc bí): tính lại từ chỗ đang đứng
            p = t.d[-1]; doc, ngang = (abs(p.x - x), abs(p.y - y)) if p.h < 2 else (abs(p.y - y), abs(p.x - x)); t.lech = t.lech or ngang > (7.0 if doc <= self.GAN or t.k and t.d[t.k - 1].h == p.h else 11.0)
        if t is not None and (t.lech or t.k >= len(t.d)): t = self.t = None
        self.ns = NGAN; quanh = self.ngay or self.ly in ("quanh_dich", "dung") and t is not None and not t.bi
        if quanh and self.den and dich != self.den[0] and dn: t = self.t = None                 # đang nhích quanh chỗ tới mà có đích mới: đi luôn từ đây, quay đầu cũng được
        if dich != (self.den[0] if self.den else None): self.den = None
        if t is not None and not t.bi and (t.dich != dich or self.viec is not None or t.no and t.no % 6 == 0 and not self.lai_hoi):
            moi = self._doi_dich(m, t, x, y, dich, dn)
            if QUAY_GIUA_DOAN and dn and self.viec is None and not self.dang_cat() and self.dq != (dich, t.dich) and t.bac < 2 and not t.cuu and not m.gap and (not LEN_TRUOC or abs(x - 40.0 * round(x / 40.0)) <= 6.5 or abs((y - 28.5 + 20.0) % 40.0 - 20.0) <= 3.5) and not (self.lai_hoi and dich == self.hoi_dich) and (self.dao is None or abs(x - self.dao[0]) + abs(y - self.dao[1]) >= QUAY_XA or m.now - self.dao[2] > 0.3):      # đích vừa đổi: đi tiếp tới giao điểm rồi mới vòng lại thì có khi lâu hơn hẳn quay ngay từ đây -> so giờ tới, sớm hơn QUAY_LOI s thì quay
                self.dq = dich, t.dich; self.ns = max(self.ns, NGAN); z, _, _ = self._tim_tu_cho(m, x, y, giu, dn, True)
                if z is not None and z.bac < 2 and (moi is None or z.toi_luc() < next((p.den for p in moi.d if p.n in dn), INF) - QUAY_LOI): z.dich = dich; self.viec = None; self.t = z; self._ghi("quay_ngay"); return z
            if moi is not None: self.t = moi; self._ghi("doi_dich"); return moi
        if t is not None:
            t.no += t.no > 0 and not self.lai_hoi; ok, vi = self._kiem(m, t, x, y, giu is None, giu); con = abs(t.d[-1].x - x) + abs(t.d[-1].y - y); cuoi = t.k >= len(t.d) - 1 and con <= (QUANH + 18.0 if self.den and self.den[3] is t.d[-1] else self.GAN)      # đang nhích quanh điểm cuối thì xa hơn vẫn là đang ở đó
            if ok and self._tre_han(m, t, x, y, dn, dich):                                       # tuyến vẫn sống mà tới đích SAU hạn: tìm tuyến kịp (quay đầu cũng được); không có thì chạy tiếp nhưng báo KHÔNG TỚI để nơi gọi bỏ hẹn sớm
                self.hut = "tre_han"
                if not (self.bo_qua[0] == dich and m.now <= self.bo_qua[1]) and not self.dang_cat():
                    self.ns = 2 * NGAN; moi, _, het = self._tim_tu_cho(m, x, y, giu, dn)
                    if moi is not None: moi.dich = dich; self.viec = self.hut = None; self.t = moi; self._ghi("kip_hen"); return moi
                    if het: self.bo_qua = (dich, m.now + 0.05)
            if ok: t.bi = t.cuu = False                                                       # tuyến cứu mà nay kiểm thấy sống thì là tuyến thường
            if ok and (z := self._xem_lai(m, t, x, y, giu, dn, dich)) is not None: z.dich = dich; self.viec = None; self.t = z; self._ghi("xem_lai"); return z
            if ok and not cuoi: self._ghi("giu"); return t
            if ok:                                                                            # hết tuyến mà chưa có đoạn sau (tới đích rồi / không có đích / đích mới còn đang tìm): nhích quanh đây, lâu quá mới chạy vòng
                if self.den is None or self.den[0] != dich: self.den = [dich, m.now, XEP[t.d[-1].n] if dich is None and t.d[-1].n >= 0 else dich, t.d[-1], None]
                elif self.den[3] is not t.d[-1]: self.den[3:] = t.d[-1], None
                if m.now - self.den[1] < VONG_SAU or self.hen: self._ghi("quanh_dich"); return t
                self.ns += NGAN; xong, z = self._chay(self._vong(m, t.d[-1], m.now + con / m.v, self.den[2], self._cat_toi(t, len(t.d) - 1)))
                if z:
                    n = self._noi(t, z, t.dich, "vong")
                    if dn and t.d[-1].n not in dn: n.dich = -1                                    # -1 = chưa tới đích này: nhịp sau tìm tiếp
                    return n
                self._ghi("dung"); return t
            self.vi = vi
        self.viec = None; bo = dn is not None and self.bo_qua[0] == dich and m.now <= self.bo_qua[1]; het = True; moi = None      # tuyến cũ hỏng / chưa có: phải có tuyến sống NGAY nhịp này
        bo = bo or self.ly in ("bi", "do") and dn is not None                                 # nhịp trước đã đường cùng / tìm dở: dồn ngân sách tìm chỗ sống, khoan tìm đích
        song = "het"
        if not bo and dn is not None: self.ns = NGAN if t is not None else 2 * NGAN; moi, quay, het = self._tim_tu_cho(m, x, y, giu, dn, quanh)
        ly = "quay_dau" if moi and quay and not quanh else "tranh" if t is not None else "moi"
        if moi is None:
            if dn is not None:
                if het and not bo: self.bo_qua = (dich, m.now + 0.05)                           # vừa thử không tới được: 50 ms sau mới thử lại
                if het: self.hut = self.hut or "khong_toi_dich"
                ly = "thoat" if het else "tranh"; dich = -1                                    # chưa kịp / không tới được đích: chạy tới chỗ sạch đã, đích tìm tiếp nhịp sau
            self.ns = NGAN_GAP; moi, song = self._tim_song(m, x, y, giu)
        if moi is None and song == "do":                                                     # chưa tìm hết thì KHÔNG được coi là đường cùng: sống qua nhịp này đã
            self._ghi("do"); z = self._phan_xa(m, x, y, giu)
            if z is not None: self.t = None; return z
        if moi is None:
            self._ghi("bi")
            if t is not None and t.cuu and t.k < len(t.d) - 1 and m.kiem(t, x, y)[1] != "chan": t.bi = True; return t      # đang chạy tuyến cứu: chạy cho hết, không đổi ý
            z = m.cuu(x, y, giu)
            if z is not None: z.dich = dich; z.bi = True; self.t = z; return z
            if t is not None and m.kiem(t, x, y)[1] != "chan": t.bi = True; return t
            self.t = None; return None
        moi.dich = dich; self.t = moi; self._ghi(ly); return moi

    def _noi(self, t, z, dich, ly):
        """nối tuyến z (bắt đầu ở nút cuối của t) vào sau t"""
        n = Tuyen(t.d[:-1] + [Diem(t.d[-1].n, t.d[-1].x, t.d[-1].y, t.d[-1].den, z.d[0].roi, t.d[-1].h)] + z.d[1:], dich, None, max(t.bac, z.bac)); n.k = t.k; n.cho = t.cho; n.goc = t.goc; n.moi = t.moi
        self.t = n; self._ghi(ly); return n

    @staticmethod
    def _kiem(m, t, x, y, dung=False, giu=-1):
        """tuyến lấy ở bậc gấp mà nay kiểm ở bậc thường đã đạt thì trả về bậc thường. dung = đang đứng yên: bấm lại còn khựng, có thể khựng ít hơn -> phải sống cả hai mức"""
        if dung and t.bac < 2 and not (z := m.kiem(t, x, y, tre=m.tre_dung, giu=giu))[0]: return z
        if t.bac < 2: return m.kiem(t, x, y, giu=giu)
        t.bac = 1; z = m.kiem(t, x, y, giu=giu)
        if z[0] or m.gap: return z
        t.bac = 2; return m.kiem(t, x, y, giu=giu)

    def _vong(self, m, p, den, dich, cat):
        """bộ sinh: đã ở ô đích mà đích chưa đổi: chạy VÒNG quanh khối 2 x 2 ô có ô đích (không đứng, không lắc); không được thì tới nút sạch thẳng trước mặt"""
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
            z = yield from m.tim_dan(dn, tu=(p.n, den, h if dn != [n for k, n in self._thang(m, p.n, h ^ 1)][-1:] else h ^ 1, cat), tran=TRAN_GAN)
            if z and len(z.d) > 1: return z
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


_CAT_XUYEN = {}


def cat_xuyen(i):
    """các khúc cắt (4 * nút + thứ tự) chui vào lõi 25 px của bom ở ô i từ ngoài; chỉ phụ thuộc ô bom nên tính một lần rồi nhớ"""
    z = _CAT_XUYEN.get(i)
    if z is None:
        X, Y = i % COT * 40 + 20.0, i // COT * 40 + 20.0; z = _CAT_XUYEN[i] = frozenset(4 * n + k for n in range(TONG) if CAT[n] and abs(VT[n][0] - X) < 70 and abs(VT[n][1] - Y) < 70 for k, e in enumerate(CAT[n]) if _xuyen(X, Y, e[1]))
    return z


import os as _os, sys as _sys, ray_loi                                # cuối tệp: ray_loi đọc các bảng cố định ở trên
_MINH = _sys.modules.get(__name__)
LOI_C = ray_loi.nap(_MINH) if _MINH is not None else None                                 # lõi C của tim_dan | None = dùng bản Python (_tim_py)


def trang_thai_loi():
    """ghi vào log đầu trận (`ray_bat`): đang chạy lõi nào. Hai lõi cho cùng kết quả TỪNG LẦN TÌM, nhưng bản Python bị giảm ngân sách nhịp nên bot QUYẾT KHÁC và chậm hơn: trận thật phải là C."""
    return dict(loi="Python" if LOI_C is None else "C", ngan=(NGAN, NGAN_GAP), bam=ray_loi.BAM, vi=ray_loi.LY_DO)


if LOI_C is None and _os.environ.get("RAY_NGAN") != "C": NGAN, NGAN_GAP = 4, 10             # bản Python chậm hơn ~10 lần: mỗi nhịp tìm ít hơn (đích đổi thì theo chậm hơn). RAY_NGAN=C: giữ ngân sách như bản C để so kết quả
