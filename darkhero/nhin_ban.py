"""nhin_ban.py: NHÌN bàn từ ảnh cửa sổ 800x632 (không bấm gì): vị trí mình (mũi tên / mũ đỏ), bóng, tia nước, làn Radar,
máy / boss (tên chữ đỏ), hộp map Dark Hero, bị nhốt. Kiểm bằng kiem_tra/kiem.py (bộ ảnh có đáp án)."""
import os
import cv2, numpy as np
from hang_so import *
import nhin

def _mau(t): return cv2.imread(os.path.join(MAU, t + ".png"))
HOP = [m for m in (_mau("hop_vang"), _mau("hop_xanh1"), _mau("hop_xanh2")) if m is not None]
TEN_DH = _mau("ten_dark_hero")  # chữ "Dark Hero" trong danh sách người chơi bên phải
DONG3_TRONG = _mau("dong3_trong")

def co_dark_hero(a):
    if TEN_DH is None or a is None: return False
    return float(cv2.matchTemplate(a[110:500, 640:800], TEN_DH, cv2.TM_CCOEFF_NORMED).max()) > 0.75


def o_xy(c, r): return 20 + 40 * c, 70 + 40 * r   # góc trên-trái ô


def hop(a):
    """tập ô có hộp (phá được) – so mẫu từng ô"""
    s = set()
    for r in range(HANG):
        for c in range(COT):
            if (c, r) in TUONG_DI: continue
            x, y = o_xy(c, r); v = a[y + 8:y + 38, x + 2:x + 38]
            for m in HOP:
                if float(cv2.matchTemplate(v, m, cv2.TM_CCOEFF_NORMED).max()) > 0.75: s.add((c, r)); break
    return s


def mat_xanh(a):
    """điểm xanh sáng của bóng / tia nước. Quái giọt nước xanh trên map Dark Hero G ~135 (bóng G ~200): bị loại"""
    v = a[70:590, 20:620].astype(np.int16)
    return ((v[..., 0] > 200) & (v[..., 1] > 160) & (v[..., 0] - v[..., 2] > 80)).astype(np.uint8)


NUOC_O = 120   # điểm xanh tối thiểu trong 1 ô (40x40 = 1600) để tính là ô nước
MANH_N, MANH_R = int(os.environ.get("MANH_N", "100")), int(os.environ.get("MANH_R", "130"))
BONG_N, BONG_R, BONG_TRANG = int(os.environ.get("BONG_N", "150")), 114, 0.06


def dac_trung_o(a, mx):
    """mỗi ô (lõi 32x32): số điểm xanh, R trung bình của điểm xanh, tỉ lệ điểm trắng. Mảng 13x15."""
    v = a[70:590, 20:620].reshape(13, 40, 15, 40, 3)[:, 4:36, :, 4:36].astype(np.float32)
    m = mx.reshape(13, 40, 15, 40)[:, 4:36, :, 4:36].astype(np.float32)
    n = m.sum(axis=(1, 3))
    r = (v[..., 2] * m).sum(axis=(1, 3)) / np.maximum(n, 1)
    trang = (v.min(-1) > 215).mean(axis=(1, 3))
    return n, r, trang


def bong_va_nuoc(a, toi=None, bo_toi=False, p=None):
    """(ô có bóng, ô đang có tia nước).
    BÓNG: xét từng ô (bóng luôn nằm giữa ô): >= BONG_N điểm xanh ở lõi ô, R trung bình <= 114 (tia nước 118–126, đồ rơi
    125–141), điểm trắng <= 6% (tia nước có vân trắng). Kiểm 15/12 chiều trên bộ ảnh: 52/54 bóng, 0 nhầm (kiem_tra/).
    NƯỚC: khối xanh (nở 7x7 nối khúc) rộng / cao > 52 px; ô nước = ô có >= NUOC_O điểm xanh gốc, trừ ô bóng.
    Bóng ở ô mình chỉ bỏ khi bo_toi (đang bị nhốt: khối xanh là bong bóng nhốt mình)."""
    mx = mat_xanh(a)
    if p is not None:   # cánh xanh / hào quang quanh mình bị nối thành "tia nước" (phân tích HLM36 11:57)
        fx, fy = int(40 * p[0]), int(40 * p[1])   # chân, toạ độ trong vùng bàn
        y0, y1, x0, x1 = max(0, fy - 75), max(0, fy + 32), max(0, fx - 44), max(0, fx + 44)
        vung = mx[y0:y1, x0:x1]
        if int(vung.sum()) < 700: vung[:] = 0   # cánh = chấm thưa; bóng thật dưới chân = khối đặc (giữ)
    n, r, trang = dac_trung_o(a, mx)
    la_bong = (n >= BONG_N) & (r <= BONG_R) & (trang <= BONG_TRANG)
    bong = [(int(c), int(rr)) for rr, c in zip(*np.nonzero(la_bong))]
    if bo_toi and toi: bong = [o for o in bong if o != toi]
    m = cv2.dilate(mx, np.ones((7, 7), np.uint8))
    k, lab, st, cen = cv2.connectedComponentsWithStats(m)
    nuoc = set()
    for i in range(1, k):
        x, y, w, h, s_ = st[i]
        if s_ < 200 or (w <= 52 and h <= 52): continue
        ys, xs = np.nonzero((lab[y:y + h, x:x + w] == i) & (mx[y:y + h, x:x + w] > 0))
        dem = {}
        for cc, rr in zip((xs + x) // 40, (ys + y) // 40): dem[(int(cc), int(rr))] = dem.get((int(cc), int(rr)), 0) + 1
        for o, kk in dem.items():
            if kk >= NUOC_O and not la_bong[o[1], o[0]]: nuoc.add(o)
    # mảnh tia đang vỡ (khối nhỏ đứt khúc, màu nước): ô có >= MANH_N điểm xanh, R <= MANH_R, nằm thành dãy >= 2 ô liền
    # nhau (hoặc liền ô nước) -> nước. Đồ rơi (R 125–141) thường nằm riêng 1 ô. Chưa đo mảnh vỡ còn gây nước không: coi là có.
    manh = (n >= MANH_N) & (r <= MANH_R) & ~la_bong
    for rr, c in zip(*np.nonzero(manh)):
        o = (int(c), int(rr))
        if o in nuoc: continue
        if any((o[0] + dc, o[1] + dr) in nuoc or (0 <= o[1] + dr < HANG and 0 <= o[0] + dc < COT and manh[o[1] + dr, o[0] + dc])
               for dc, dr in HUONG): nuoc.add(o)
    return bong, nuoc


def lan_radar(a, nen):
    """ô Radar đang vẽ làn (mảng bool 13×15). Radar làm sáng nền thành sọc / chấm: so với ảnh nền (trung vị các khung
    trước khi bật Radar), điểm sáng hơn > 18 mà không phải màu xanh nước; ô có 33–80% điểm như vậy = làn.
    Đo 15/12/2026: map Dark Hero và Thuyền chiến 15 làn ~44%, nhiễu (người, đồ, hộp vỡ) thường < 30%."""
    if nen is None: return np.zeros((HANG, COT), bool)
    v = a[70:590, 20:620].astype(np.int16)
    g = v.mean(-1) - nen
    m = (g > 18) & (v[..., 0] - v[..., 2] < 25)
    f = m.reshape(13, 40, 15, 40)[:, 4:36, :, 4:36].mean(axis=(1, 3))
    return (f > 0.33) & (f < 0.80)



def co_boss(a):
    """dòng người chơi thứ 3 bên phải không trống (2 nick chung phòng -> dòng 3 là boss: Dark Hero, Super Fighter…)"""
    if a is None or DONG3_TRONG is None: return False
    return float(cv2.matchTemplate(a[218:258, 650:790], DONG3_TRONG, cv2.TM_CCOEFF_NORMED).max()) < 0.8


def ke_dich(a, p=None):
    """các ô có tên chữ đỏ trên đầu (máy trong Đấu trường, Dark Hero): [(cột, hàng chân)]"""
    v = a[40:590, 20:620].astype(np.int16)   # chữ đỏ: R > 150, G < 110 (sàn gỗ Thuyền chiến G ~136 không dính)
    m = ((v[..., 2] > 150) & (v[..., 1] < 110) & (v[..., 2] - v[..., 1] > 80) & (v[..., 0] < 140)).astype(np.uint8)
    m = cv2.dilate(m, np.ones((3, 15), np.uint8))   # gộp tên 2 chữ ("Zom Kang") thành 1 khối (phân tích 11:44)
    n, lab, st, cen = cv2.connectedComponentsWithStats(m)
    tot = []
    for i in range(1, n):
        if 30 <= st[i][2] <= 95 and 6 <= st[i][3] <= 20 and st[i][4] > 60:
            cx, cy = cen[i]; y = cy + 30
            if cy < 26 and 210 <= cx <= 390: continue   # đồng hồ cam trên đầu bàn (kiem_tra 15/12 chiều)
            if p is not None and abs(20 + cx - (20 + 40 * p[0])) < 35 and abs(40 + cy - (70 + 40 * p[1] - 78)) < 35: continue  # mũi tên mình   # tên ở trên đầu ~ chân - 40 px; vùng dò bắt đầu ở y 40 (bàn ở 70)
            tot.append((st[i][4], (int(cx // 40), int(max(0, min(HANG - 1, y // 40))))))
    mu = cac_mu(a)   # đồ đỏ của người đội mũ đỏ (2 nick tập đều đội) = đồng đội, không phải máy
    tot = [(k, o) for k, o in tot if not any(abs(o[0] + 0.5 - q[0]) <= 1.0 and -0.5 <= o[1] + 0.5 - q[1] <= 2.0 for q in mu)]
    out = []
    for _, o in sorted(tot, reverse=True):   # gộp khối cùng cột lệch ≤ 1 hàng (tên + phần đỏ trên người = 1 máy)
        if any(o[0] == q[0] and abs(o[1] - q[1]) <= 1 for q in out): continue
        out.append(o)
    return out[:6]


def dark_hero(a):
    """ô Dark Hero theo chữ tên đỏ trên đầu (None nếu không thấy, vd đang bật khiên trứng vẫn có chữ)"""
    v = a[70:590, 20:620].astype(np.int16)
    m = ((v[..., 2] > 120) & (v[..., 2] - v[..., 1] > 35) & (v[..., 2] - v[..., 0] > 15)).astype(np.uint8)
    m = cv2.dilate(m, np.ones((3, 9), np.uint8))
    n, lab, st, cen = cv2.connectedComponentsWithStats(m)
    tot = [(st[i][4], cen[i]) for i in range(1, n) if 30 <= st[i][2] <= 80 and st[i][3] <= 22 and st[i][4] > 80]
    if not tot: return None
    _, (cx, cy) = max(tot, key=lambda t: t[0])
    return int(cx // 40), int(min(HANG - 1, (cy + 40) // 40))


def bong_bong_xy(a, x, y):
    """như cap.bong_bong nhưng ở toạ độ chân (x, y) cho trước (vị trí đoán khi mất mũi tên)"""
    x, y = int(x), int(y)
    v = a[max(0, y - 55):y + 22, max(0, x - 32):x + 32].astype(np.int16)
    if v.size == 0: return 0.0
    return float(((v[..., 0] > 170) & (v[..., 0] - v[..., 2] > 50) & (v[..., 1] > 120)).mean())


def cac_mu(a):
    """mọi MŨ ĐỎ to (Mũ Bóng Chày) trên bàn: khối đỏ R>160, G<80, B<90 diện tích > 700 px; chân = tâm mũ + 37 px
    (đo 81 khung, 10–90%: 33–44 px). Trả [(cột, hàng) số thực]. Cả 2 nick đều đội (15/12) -> phải chọn theo vị trí cũ."""
    v = a[30:590, 20:620].astype(np.int16)
    m = ((v[..., 2] > 160) & (v[..., 1] < 80) & (v[..., 0] < 90)).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    n, lab, st, cen = cv2.connectedComponentsWithStats(m)
    return [(cen[i][0] / 40, (30 + cen[i][1] + 37 - 70) / 40) for i in range(1, n)
            if st[i][4] > 700 and 30 <= st[i][2] <= 80 and 25 <= st[i][3] <= 60]


def toi_o_mu(a, gan=None, xa=1.5):
    """vị trí mình theo mũ đỏ. gan = vị trí mình biết gần nhất: chỉ nhận mũ cách đó <= xa ô (mũ kia là nick bạn).
    Không có gan: chỉ nhận khi trên bàn có đúng 1 mũ. Dùng khi mất mũi tên (hàng 0–1 bị thanh trên che)."""
    c = cac_mu(a)
    if gan is None: return c[0] if len(c) == 1 else None
    c = [q for q in c if abs(q[0] - gan[0]) + abs(q[1] - gan[1]) <= xa]
    return min(c, key=lambda q: abs(q[0] - gan[0]) + abs(q[1] - gan[1])) if c else None


def toi_o_nguyen(p): return (int(p[0]), int(p[1]))


def toi_o(a):
    """vị trí mình (cột, hàng) số thực, tâm ô = k + 0,5. Dò mũi tên đỏ từ mép trên cửa sổ (đứng hàng 0 thì mũi tên nằm
    trên vùng bàn: nhin.mui_ten chỉ dò từ y 70 nên mất – lỗi gặp 15/12/2026)"""
    v = a[30:560, 20:620]
    r = cv2.matchTemplate(v, nhin.MT, cv2.TM_CCORR_NORMED, mask=nhin.MT_MASK)
    _, s, _, p = cv2.minMaxLoc(r)
    if s < 0.93: return None
    x = 20 + p[0] + nhin.MT.shape[1] // 2; y = 30 + p[1] + nhin.MT.shape[0] // 2 + 78
    return (x - 20) / 40, (y - 70) / 40

