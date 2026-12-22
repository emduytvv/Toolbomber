"""nhin_ban.py: NHÌN bàn từ ảnh cửa sổ 800x632 (không bấm gì): vị trí mình (mũi tên / mũ đỏ), bóng, tia nước, làn Radar,
máy / boss (tên chữ đỏ), hộp map Dark Hero, khối Thuyền chiến 15, bị nhốt. Thanh vật phẩm + đồ rơi: nhin_hud.py.
Kiểm bằng kiem_tra/kiem.py (bộ ảnh có đáp án). Hằng số / ngưỡng: chung/hang_so.py."""
import os
import cv2, numpy as np
from chung.hang_so import (COT, HANG, HUONG, TUONG_DI, NUOC_O, MANH_N, MANH_R, BONG_N, BONG_R, BONG_TRANG, ER5_MIN,
                           BONG_DAC, KEO_CHAT, LOC_MU_DIEM, DICH_BO_TEN_MINH, BONG_GAN_NGUOI, BONG_KIEU2, SAN_TRUOC, MU_MEP_RONG, TACH_NICK, BONG_LEGO, LEGO_N, LEGO_Q,
                           BONG_CHE, CHE_R, CHE_TRANG, CHE_E3, CHE_E5_IT, BONG_TRU, TRU_N, TRU_E3, TRU_R, BONG_SAT_NUOC, SAT_N, SAT_E5, MAY_NEN, THAN_RIENG, PHONG_RIENG)
from chung.khop_mau import doc_mau, diem_khop
from chung import hang_so as _hs   # cờ gán lúc chạy (PHONG_RIENG: chay.py tap1 đặt sau khi import)
from chung.hang_so import RADAR_MAU_NC, RADAR_MAU_DC   # 17/12 chiều (5c) làn Radar theo sắc
from chung.hang_so import RADAR_VAN, RADAR_VAN_A, RADAR_VAN_B, RADAR_VAN_XANH, RADAR_VAN_NGUOI, RADAR_VAN_NC   # 17/12 tối: làn Radar theo VÂN hạt R − G
from chung.hang_so import BONG_LECH, LECH_LEGO   # 17/12 chiều (4) bóng mình rơi lệch 1 ô (GHI_CHU "Đường né / bóng lệch / Radar che")
import nhin   # cap/nhin.py (mũi tên mình MT / MT_MASK); hang_so đã thêm ../cap vào sys.path

# SAN_TRUOC (đợt 1B, 15/12/2026; công tắc trong chung/hang_so.py, tắt = y hệt nhin7): (1) toi_o nhận mình trên mép trên khi mũi tên bị cắt (loại trừ theo mũ đỏ),
# (2) khoi() chỉ che cột 6–8 (hình tàu đè), cột 5 và 9 hàng 3–6 đọc như ô thường (trước đây bị xoá trắng -> húc (5,5), (5,6)).

HOP = [m for m in (doc_mau("hop_vang"), doc_mau("hop_xanh1"), doc_mau("hop_xanh2")) if m is not None]
TEN_DH = doc_mau("ten_dark_hero")  # chữ "Dark Hero" trong danh sách người chơi bên phải
DONG3_TRONG = doc_mau("dong3_trong")

def co_dark_hero(a):
    if TEN_DH is None or a is None: return False
    return diem_khop(a[110:500, 640:800], TEN_DH) > 0.75


def o_xy(c, r): return 20 + 40 * c, 70 + 40 * r   # góc trên-trái ô


def hop(a):
    """tập ô có hộp (phá được) – so mẫu từng ô"""
    s = set()
    for r in range(HANG):
        for c in range(COT):
            if (c, r) in TUONG_DI: continue
            x, y = o_xy(c, r); v = a[y + 8:y + 38, x + 2:x + 38]
            for m in HOP:
                if diem_khop(v, m) > 0.75: s.add((c, r)); break
    return s


def mat_xanh(a):
    """điểm xanh sáng của bóng / tia nước. Quái giọt nước xanh trên map Dark Hero G ~135 (bóng G ~200): bị loại"""
    v = a[70:590, 20:620].astype(np.int16)
    return ((v[..., 0] > 200) & (v[..., 1] > 160) & (v[..., 0] - v[..., 2] > 80)).astype(np.uint8)




def bong_lego(a):
    """tập ô (cột, hàng) có bóng skin LEGO (khối xanh đậm, MxD / BLUEE): điểm B > 180, R < 90, B - R > 130, G < 170 (màu nước / tia G > 160 bị loại)
    >= LEGO_N ở lõi 32x32 của ô VÀ mỗi góc phần tư 16x16 của lõi >= LEGO_Q (khối lego phủ đều cả ô: áo choàng xanh của Dark Hero chỉ phủ nửa
    ô nên bị loại). Bóng thường (quả bóng bay xanh, R <= 114) có thể trùng: vẫn là bóng thật."""
    v = a[70:590, 20:620].astype(np.int16)
    m = ((v[..., 0] > 180) & (v[..., 2] < 90) & (v[..., 0] - v[..., 2] > 130) & (v[..., 1] < 170)).reshape(13, 40, 15, 40)[:, 4:36, :, 4:36]
    n = m.sum(axis=(1, 3))
    q = m.reshape(13, 2, 16, 15, 2, 16).sum(axis=(2, 5)).min(axis=(1, 3))
    return {(int(c), int(r)) for r, c in zip(*np.nonzero((n >= LEGO_N) & (q >= LEGO_Q)))}


def dac_trung_o(a, mx):
    """mỗi ô (lõi 32x32): số điểm xanh, R trung bình của điểm xanh, tỉ lệ điểm trắng. Mảng 13x15."""
    v = a[70:590, 20:620].reshape(13, 40, 15, 40, 3)[:, 4:36, :, 4:36].astype(np.float32)
    m = mx.reshape(13, 40, 15, 40)[:, 4:36, :, 4:36].astype(np.float32)
    n = m.sum(axis=(1, 3))
    r = (v[..., 2] * m).sum(axis=(1, 3)) / np.maximum(n, 1)
    trang = (v.min(-1) > 215).mean(axis=(1, 3))
    return n, r, trang


class DsBong(list):
    """danh sách ô bóng (như list) + .lego: tập ô trong đó là bóng skin lego (Ban.cap_nhat LEGO_T0 dùng để lùi giờ gốc)
    + .nghi: ô CÓ THỂ là bóng bị che (không nằm trong danh sách; BONG_NGHI trong hang_so, não chưa dùng)"""
    lego = frozenset()
    nghi = frozenset()
    lech = frozenset()   # 17/12 BONG_LECH: ô CÓ THỂ có bóng bị che (nghi + lego che một phần): chỉ để dời bóng MÌNH ghi lệch 1 ô (Ban.cap_nhat)


def bong_va_nuoc(a, toi=None, bo_toi=False, p=None):
    """(ô có bóng, ô đang có tia nước).
    BÓNG: xét từng ô (bóng luôn nằm giữa ô): >= BONG_N điểm xanh ở lõi ô, R trung bình <= 114 (tia nước 118–126, đồ rơi
    125–141), điểm trắng <= 6% (tia nước có vân trắng). Kiểm 15/12 chiều trên bộ ảnh: 52/54 bóng, 0 nhầm (kiem_tra/).
    NƯỚC: khối xanh (nở 7x7 nối khúc) rộng / cao > 52 px; ô nước = ô có >= NUOC_O điểm xanh gốc, trừ ô bóng.
    Bóng ở ô mình chỉ bỏ khi bo_toi (đang bị nhốt: khối xanh là bong bóng nhốt mình)."""
    mx = mat_xanh(a)
    mxu = mx.copy() if BONG_LECH else None   # BONG_LECH: ảnh xanh TRƯỚC khi xoá vùng quanh thân (bóng mình dưới mũi tên đỏ / sát thân bị xoá cùng cánh)
    if p is not None:   # cánh xanh / hào quang quanh mình bị nối thành "tia nước" (phân tích HLM36 11:57)
        fx, fy = int(40 * p[0]), int(40 * p[1])   # chân, toạ độ trong vùng bàn
        y0, y1, x0, x1 = max(0, fy - 75), max(0, fy + 32), max(0, fx - 44), max(0, fx + 44)
        vung = mx[y0:y1, x0:x1]
        if int(vung.sum()) < 700:   # cánh = chấm thưa; bóng thật dưới chân = khối đặc (giữ)
            if BONG_GAN_NGUOI:   # nhin6: bóng thật KỀ chân (20:12 BLUEE 119,26 s: bóng (4,7) kề (3,7) bị xoá cùng cánh -> bot đẩy phím vào bóng): giữ ô có khối bóng đặc
                mx0 = mx.copy(); n0, r0, t0 = dac_trung_o(a, mx0)
                e0 = cv2.erode(mx0, np.ones((5, 5), np.uint8)).reshape(13, 40, 15, 40)[:, 4:36, :, 4:36].sum(axis=(1, 3))
                giu0 = (n0 >= BONG_N) & (r0 <= BONG_R) & (t0 <= BONG_TRANG) & (e0 >= 100)
                vung[:] = 0
                for rr, cc in zip(*np.nonzero(giu0)):
                    ya, yb, xa, xb = max(int(rr) * 40, y0), min(int(rr) * 40 + 40, y1), max(int(cc) * 40, x0), min(int(cc) * 40 + 40, x1)
                    if ya < yb and xa < xb: mx[ya:yb, xa:xb] = mx0[ya:yb, xa:xb]
            else: vung[:] = 0
    n, r, trang = dac_trung_o(a, mx)
    la_bong = (n >= BONG_N) & (r <= BONG_R) & (trang <= BONG_TRANG)
    if ER5_MIN > 0:   # nhin4 (phân tích BLUEE 18:34): điểm xanh còn sau co 5x5 trong lõi 32x32: bóng thật 125–345, mảnh tia tan 0–17
        e = cv2.erode(mx, np.ones((5, 5), np.uint8)).reshape(13, 40, 15, 40)[:, 4:36, :, 4:36].sum(axis=(1, 3))
        e3 = cv2.erode(mx, np.ones((3, 3), np.uint8)).reshape(13, 40, 15, 40)[:, 4:36, :, 4:36].sum(axis=(1, 3))
        # PNG 18:34: thật e5 57–345, giả 0–7. Bóng bị che một phần (jpg, cột buồm / người): e5 0–16 nhưng e3 39–126 với n nhỏ
        giu = (e >= ER5_MIN) | ((e3 >= 70) & (n < 330)) | ((e3 >= 36) & (n < 200))
        tau = np.zeros((HANG, COT), bool); tau[3:7, 5:10] = True   # vùng tàu (cột buồm / buồm che bóng)
        la_bong = (la_bong & giu) | (tau & (n >= 100) & (e >= 40) & (r <= BONG_R) & (trang <= BONG_TRANG))
    k2 = set()
    if BONG_KIEU2:   # nhin6: kiểu bóng thứ 2 (20:12 HLM36: bóng mình + 3 bom túi 106,5 s: R 113–128, trắng 0,08–0,12, e5 >= 100, n 400–700) – KHÔNG được thuộc dãy nước dài (xét ở vòng khối bên dưới)
        e5 = cv2.erode(mx, np.ones((5, 5), np.uint8)).reshape(13, 40, 15, 40)[:, 4:36, :, 4:36].sum(axis=(1, 3))
        kieu2 = (n >= 400) & (n <= 700) & (r <= 128) & (trang <= 0.12) & (e5 >= 100) & ~la_bong
        k2 = {(int(c), int(rr)) for rr, c in zip(*np.nonzero(kieu2))}
        for o in k2: la_bong[o[1], o[0]] = True
    m = cv2.dilate(mx, np.ones((7, 7), np.uint8))
    k, lab, st, cen = cv2.connectedComponentsWithStats(m)
    nuoc = set(); khong_bong = set()
    for i in range(1, k):
        x, y, w, h, s_ = st[i]
        if s_ < 200 or (w <= 52 and h <= 52): continue
        ys, xs = np.nonzero((lab[y:y + h, x:x + w] == i) & (mx[y:y + h, x:x + w] > 0))
        dem = {}
        for cc, rr in zip((xs + x) // 40, (ys + y) // 40): dem[(int(cc), int(rr))] = dem.get((int(cc), int(rr)), 0) + 1
        ds = [o for o, kk in dem.items() if kk >= NUOC_O]
        for o in ds: nuoc.add(o)   # tạm: tính cả ô la_bong; ô bóng còn lại sau lọc bị trừ ở dưới (phân tích 15:02: tia bị đếm thiếu ô)
        if len(ds) >= 3:   # khối xanh dài: ô trông như bóng nằm TRONG dãy thẳng (kẹp 2 bên, hoặc có >= 2 ô liền một bên) là thân tia
            S = set(ds)
            for o in ds:
                for dc, dr in ((1, 0), (0, 1)):
                    a1 = (o[0] + dc, o[1] + dr) in S; b1 = (o[0] - dc, o[1] - dr) in S
                    a2 = (o[0] + 2 * dc, o[1] + 2 * dr) in S; b2 = (o[0] - 2 * dc, o[1] - 2 * dr) in S
                    if ((a1 and b1) or (a1 and a2) or (b1 and b2)) and (n[o[1], o[0]] < BONG_DAC or o in k2): khong_bong.add(o)
    for o in khong_bong:
        if la_bong[o[1], o[0]]: la_bong[o[1], o[0]] = False   # ô bị loại khỏi bóng: ở lại trong nước
    nghi = set()
    if BONG_CHE:   # 16/12 chiều: bóng bị che MỘT PHẦN (lẫn màu vật che: R / trắng cao hơn, ít điểm hơn) nhưng lõi còn đặc, ô không thuộc khối nước dài, hàng >= 1
        if ER5_MIN > 0: e5c, e3c = e, e3   # đã tính ở trên (cùng mx)
        else:
            e5c = cv2.erode(mx, np.ones((5, 5), np.uint8)).reshape(13, 40, 15, 40)[:, 4:36, :, 4:36].sum(axis=(1, 3))
            e3c = cv2.erode(mx, np.ones((3, 3), np.uint8)).reshape(13, 40, 15, 40)[:, 4:36, :, 4:36].sum(axis=(1, 3))
        che = (((n >= BONG_N) & (r <= CHE_R) & (trang <= CHE_TRANG) & (e3c >= CHE_E3)) |
               ((n >= 100) & (r <= BONG_R) & (trang <= BONG_TRANG) & (e5c >= CHE_E5_IT))) & ~la_bong
        che[0, :] = False
        manh0 = (n >= MANH_N) & (r <= MANH_R) & ~la_bong   # ô kề nước / kề mảnh tia sẽ thành "mảnh tia đang vỡ" (dưới): không nhận
        for rr, c in zip(*np.nonzero(che)):
            o = (int(c), int(rr))
            if o in nuoc or o in khong_bong: continue
            if any((o[0] + dc, o[1] + dr) in nuoc or (0 <= o[1] + dr < HANG and 0 <= o[0] + dc < COT and manh0[o[1] + dr, o[0] + dc]) for dc, dr in HUONG): continue
            la_bong[rr, c] = True
        for rr, c in zip(*np.nonzero((n >= 80) & (r <= 118) & (trang <= 0.10) & (e3c >= 40) & ~la_bong)):   # BONG_NGHI: chỉ đánh dấu
            o = (int(c), int(rr))
            if o not in nuoc: nghi.add(o)
    if BONG_SAT_NUOC:   # 16/12 tối: bóng đặc sát tia (xem hang_so BONG_SAT_NUOC)
        e5s = e if ER5_MIN > 0 else cv2.erode(mx, np.ones((5, 5), np.uint8)).reshape(13, 40, 15, 40)[:, 4:36, :, 4:36].sum(axis=(1, 3))
        sat = (n >= SAT_N) & (r <= 121) & (trang <= 0.08) & (e5s >= SAT_E5) & ~la_bong
        sat[0, :] = False
        for rr, c in zip(*np.nonzero(sat)):
            if (int(c), int(rr)) not in khong_bong: la_bong[rr, c] = True
    if BONG_TRU:   # 16/12 tối: bóng sau ĐỈNH TRỤ đá (chỉ lộ vòng xanh); xem hang_so BONG_TRU
        for rr, c in zip(*np.nonzero((n >= TRU_N) & (r <= TRU_R) & (trang <= 0.05) & ~la_bong)):
            o = (int(c), int(rr))
            if o in khong_bong or not la_dinh_tru(a, o): continue
            e5t = e if ER5_MIN > 0 else cv2.erode(mx, np.ones((5, 5), np.uint8)).reshape(13, 40, 15, 40)[:, 4:36, :, 4:36].sum(axis=(1, 3))
            e3t = e3 if ER5_MIN > 0 else cv2.erode(mx, np.ones((3, 3), np.uint8)).reshape(13, 40, 15, 40)[:, 4:36, :, 4:36].sum(axis=(1, 3))
            if e5t[rr, c] < 10 or e3t[rr, c] < TRU_E3: continue
            if any(0 <= c + dc < COT and 0 <= rr + dr < HANG and n[rr + dr, c + dc] >= 100 and r[rr + dr, c + dc] <= 126
                   for dc, dr in ((-1, 0), (1, 0), (0, -1))): continue   # tia đi qua đỉnh trụ: ô kề cũng xanh
            la_bong[rr, c] = True
    lego_o = set()
    if BONG_LEGO:   # bóng skin lego (BLUEE): khối xanh đậm; ô nằm giữa tia nước vẫn là nước (như bóng thường)
        for o in bong_lego(a):
            if o not in khong_bong: la_bong[o[1], o[0]] = True; lego_o.add(o)
    nuoc = {o for o in nuoc if not la_bong[o[1], o[0]]}      # ô vẫn là bóng thì không tính nước (bóng thật sát tia; giữ mốc kiem.py)
    bong = DsBong((int(c), int(rr)) for rr, c in zip(*np.nonzero(la_bong)))
    if bo_toi and toi: bong = DsBong(o for o in bong if o != toi)
    bong.lego = frozenset(o for o in bong if o in lego_o)
    bong.nghi = frozenset(o for o in nghi if not la_bong[o[1], o[0]])
    if BONG_LECH:   # 17/12 chiều (4): dấu bóng bị che: nghi + khối lego bị che một phần (vd đỉnh trụ bánh đè nửa dưới: 380 điểm < LEGO_N 440)
        vl = a[70:590, 20:620].astype(np.int16)
        ml = ((vl[..., 0] > 180) & (vl[..., 2] < 90) & (vl[..., 0] - vl[..., 2] > 130) & (vl[..., 1] < 170)).reshape(13, 40, 15, 40)[:, 4:36, :, 4:36].sum(axis=(1, 3))
        nu, ru, tu = dac_trung_o(a, mxu); e3u = cv2.erode(mxu, np.ones((3, 3), np.uint8)).reshape(13, 40, 15, 40)[:, 4:36, :, 4:36].sum(axis=(1, 3))
        ng = (nu >= 80) & (ru <= 118) & (tu <= 0.10) & (e3u >= 40)   # như BONG_NGHI nhưng trên ảnh chưa xoá vùng quanh thân
        bong.lech = frozenset(o for o in set(nghi) | {(int(c), int(rr)) for rr, c in zip(*np.nonzero(ng | (ml >= LECH_LEGO)))} if not la_bong[o[1], o[0]] and o not in nuoc)
    # mảnh tia đang vỡ (khối nhỏ đứt khúc, màu nước): ô có >= MANH_N điểm xanh, R <= MANH_R, nằm thành dãy >= 2 ô liền
    # nhau (hoặc liền ô nước) -> nước. Đồ rơi (R 125–141) thường nằm riêng 1 ô. Chưa đo mảnh vỡ còn gây nước không: coi là có.
    manh = (n >= MANH_N) & (r <= MANH_R) & ~la_bong
    for rr, c in zip(*np.nonzero(manh)):
        o = (int(c), int(rr))
        if o in nuoc: continue
        if any((o[0] + dc, o[1] + dr) in nuoc or (0 <= o[1] + dr < HANG and 0 <= o[0] + dc < COT and manh[o[1] + dr, o[0] + dc])
               for dc, dr in HUONG): nuoc.add(o)
    return bong, nuoc


def la_dinh_tru(a, o):
    """ô o = (cột, hàng) ngay TRÊN trụ đá (vòm xám đen của trụ đè nửa dưới ô): nửa dưới ô tối >= 45 %, nửa trên ô dưới tối >= 20 %, nửa dưới
    ô dưới (dây trắng quấn trụ) tối < 30 %. Thuyền chiến 15: (1,0) (13,0) (1,10) (13,10) (đo 16/12: 0,58 / 0,33 / 0,12). Máy đen (Ghost...) đứng
    2 ô thì nửa dưới ô dưới cũng tối nên không lẫn. Chỉ xét từng ô (rẻ, ~0,1 ms)."""
    c, r = o
    if not (0 <= c < COT and 0 <= r < HANG - 1): return False
    x0, y0 = 20 + 40 * c, 70 + 40 * r
    v = a[y0 + 20:y0 + 78, x0:x0 + 40].astype(np.int16)
    mxv = v.max(-1); t = (mxv < 95) & (mxv - v.min(-1) < 30)
    return t[0:18].mean() >= 0.45 and t[22:40].mean() >= 0.20 and t[40:58].mean() < 0.30


def keo_dai_tia(nuoc, che, chan=()):
    """đầu tia nước bị mũ / người che hoặc sát mép bàn: kéo dài thêm 1 ô mỗi đầu của đoạn nước thẳng >= 2 ô (phân tích
    HLM36 15:02: đầu tia (0,5) nằm dưới 2 mũ đỏ nên tool bước vào rồi bị nhốt). che = [(cột, hàng)] vị trí mũ / người / máy
    (số thực hoặc nguyên, ô = int). chan = ô tường (tia không qua). Trả tập ô nước ĐÃ kéo dài."""
    ch = [(int(q[0]), int(q[1])) for q in che]
    them = set()
    def xet(o):
        c, r = o
        if not (0 <= c < COT and 0 <= r < HANG) or o in nuoc or o in chan: return
        if KEO_CHAT:   # nhin4: mép chỉ tính theo HƯỚNG tia (tia ngang chạm cột 0 / 14, dọc chạm hàng 0 / 12); che = ô mũ / người
            mep = (c in (0, COT - 1)) if huong[0] else (r in (0, HANG - 1))
            if mep or any(abs(c + 0.5 - q[0]) < 0.8 and -0.3 < q[1] - (r + 0.5) < 1.6 for q in che): them.add(o)
        elif c in (0, COT - 1) or r in (0, HANG - 1) or any(abs(c - q[0]) <= 1 and abs(r - q[1]) <= 1 for q in ch): them.add(o)
    for dc, dr in ((1, 0), (0, 1)):
        huong = (dc, dr)
        for o in nuoc:
            if (o[0] - dc, o[1] - dr) in nuoc: continue   # chỉ xét đầu đoạn
            k = 0
            while (o[0] + dc * (k + 1), o[1] + dr * (k + 1)) in nuoc: k += 1
            if k < 1: continue   # đoạn < 2 ô
            xet((o[0] - dc, o[1] - dr)); xet((o[0] + dc * (k + 1), o[1] + dr * (k + 1)))
    return set(nuoc) | them


def lan_radar(a, nen, nen_c=None):
    """ô Radar đang vẽ làn (mảng bool 13×15). Radar làm sáng nền thành sọc / chấm: so với ảnh nền (trung vị các khung
    trước khi bật Radar), điểm sáng hơn > 18 mà không phải màu xanh nước; ô có 33–80% điểm như vậy = làn.
    Đo 15/12/2026: map Dark Hero và Thuyền chiến 15 làn ~44%, nhiễu (người, đồ, hộp vỡ) thường < 30%."""
    if nen is None: return np.zeros((HANG, COT), bool)
    v = a[70:590, 20:620].astype(np.int16)
    g = v.mean(-1) - nen
    m = (g > 18) & (v[..., 0] - v[..., 2] < 25)
    if nen_c is not None:   # 17/12 RADAR_MAU: nền hồng (xk6, R − G > 70): làn Radar là ô ca rô xám xanh, KHÔNG sáng hơn (sáng TB ~ như cũ) mà R − G giảm > 30 (đo 103805 22,5 s: sàn (237,135,191) -> làn (192,149,180))
        m = m | ((nen_c > RADAR_MAU_NC) & (nen_c - (v[..., 2] - v[..., 1]) > RADAR_MAU_DC) & (v[..., 0] - v[..., 2] < 25))
    f = m.reshape(13, 40, 15, 40)[:, 4:36, :, 4:36].mean(axis=(1, 3))
    return (f > 0.33) & (f < 0.80)



def lan_radar_van(a, nen, nen_c, mau=False, nguoi=()):
    """17/12 tối RADAR_VAN: ô Radar đang vẽ làn (bool 13×15) theo VÂN: làn Radar là chấm ca rô li ti (hồng / xanh ngọc / trắng xen từng điểm ảnh)
    nên |đạo hàm| của R − G rất lớn; sàn / thùng / người mịn hơn nhiều. Ô làn: TB lõi ô (|dx| + |dy|) / 2 của R − G > RADAR_VAN_A + RADAR_VAN_B ×
    TB |dx| R − G của NỀN ô đó (nen_c: ô nền có vân sẵn như chấm bánh quy thì đòi cao hơn). Không cần nền SÁNG (xk6: làn không sáng hơn nền).
    Bàn không nền hồng (trung vị R − G ô nền <= RADAR_VAN_NC, vd gỗ tc15): trả luật cũ lan_radar. RADAR_VAN = 2: hợp thêm luật cũ (mau: kèm luật sắc).
    nguoi = các ô có hình người (chân + ô trên đầu; hàm thì gọi khi cần): hình nhân vật có vân -> ô đó đòi |Laplace| R − G TB > RADAR_VAN_NGUOI
    (chấm li ti, không phải nét vẽ). Đo nhãn nước thật 16 trận (ô): xk6 bắt 0,85 / đúng 0,88 (luật cũ 0,13 / 0,33)."""
    if nen is None or nen_c is None: return np.zeros((HANG, COT), bool)
    def o(m): return m.reshape(13, 40, 15, 40)[:, 4:36, :, 4:36].mean(axis=(1, 3))
    if RADAR_VAN_NC > -255 and np.median(o(nen_c.astype(np.float32))) <= RADAR_VAN_NC: return lan_radar(a, nen, nen_c if mau else None)   # bàn không nền hồng (tc15 gỗ): luật cũ
    v = a[70:590, 20:620].astype(np.int16)
    rg = v[..., 2] - v[..., 1]
    h = np.zeros(rg.shape, np.float32)
    h[:, :-1] += np.abs(np.diff(rg, axis=1)); h[:-1, :] += np.abs(np.diff(rg, axis=0))
    nh = np.zeros(rg.shape, np.float32); nh[:, :-1] = np.abs(np.diff(nen_c, axis=1))
    lr = o(h) / 2 > RADAR_VAN_A + RADAR_VAN_B * o(nh)
    if callable(nguoi): nguoi = nguoi()   # chỉ tính (mũ / máy) khi bàn dùng vân
    if nguoi and RADAR_VAN_NGUOI > 0:
        pr = np.pad(rg, 1, mode="edge")
        lap = o(np.abs(4 * rg - pr[:-2, 1:-1] - pr[2:, 1:-1] - pr[1:-1, :-2] - pr[1:-1, 2:]).astype(np.float32))
        for c, r in nguoi:
            if 0 <= c < COT and 0 <= r < HANG: lr[r, c] = lap[r, c] > RADAR_VAN_NGUOI
    if RADAR_VAN_XANH <= 1.0: lr &= o((v[..., 0] - v[..., 2] >= 25).astype(np.float32)) < RADAR_VAN_XANH
    if RADAR_VAN == 2: lr |= lan_radar(a, nen, nen_c if mau else None)
    return lr


def co_boss(a):
    """dòng người chơi thứ 3 bên phải không trống (2 nick chung phòng -> dòng 3 là boss: Dark Hero, Super Fighter…)"""
    if a is None or DONG3_TRONG is None: return False
    return diem_khop(a[218:258, 650:790], DONG3_TRONG) < 0.8


def ke_dich(a, p=None):
    """các ô có tên chữ đỏ trên đầu (máy trong Đấu trường, Dark Hero): [(cột, hàng chân)].
    MAY_NEN: nao đã đặt nền (dat_nen_may: BanHoc có mẫu sàn + bóng / nước / mũ khung này) thì nhận theo NỀN (nhan_dien/may_nen.py), không theo chữ tên."""
    ctx = getattr(_TL, "nen_may", None)
    if ctx is not None and MAY_NEN:
        from nhan_dien.may_nen import ke_may
        return ke_may(a, p, *ctx)[:6]
    v = a[40:590, 20:620].astype(np.int16)   # chữ đỏ: R > 150, G < 110 (sàn gỗ Thuyền chiến G ~136 không dính)
    m = ((v[..., 2] > 150) & (v[..., 1] < 110) & (v[..., 2] - v[..., 1] > 80) & (v[..., 0] < 140)).astype(np.uint8)
    if LOC_MU_DIEM:   # nhin4: xoá ĐIỂM mũ đỏ (khối mũ to) thay vì bỏ mọi máy trong ±1 cột quanh mũ (máy sát mình bị lọc mất)
        w = a[40:590, 20:620].astype(np.int16)
        mu = ((w[..., 2] > 160) & (w[..., 1] < 80) & (w[..., 0] < 90)).astype(np.uint8)
        mu = cv2.morphologyEx(mu, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
        k_, lab_, st_, _ = cv2.connectedComponentsWithStats(mu)
        to = np.isin(lab_, [i for i in range(1, k_) if st_[i][4] > 700])
        m[cv2.dilate(to.astype(np.uint8), np.ones((21, 21), np.uint8)) > 0] = 0
    m = cv2.dilate(m, np.ones((3, 15), np.uint8))   # gộp tên 2 chữ ("Zom Kang") thành 1 khối (phân tích 11:44)
    n, lab, st, cen = cv2.connectedComponentsWithStats(m)
    tot = []
    for i in range(1, n):
        if 30 <= st[i][2] <= 95 and 6 <= st[i][3] <= 20 and st[i][4] > 60:
            cx, cy = cen[i]; y = cy + 30
            if cy < 26 and 210 <= cx <= 390: continue   # đồng hồ cam trên đầu bàn (kiem_tra 15/12 chiều)
            if p is not None and abs(20 + cx - (20 + 40 * p[0])) < 35 and abs(40 + cy - (70 + 40 * p[1] - 78)) < 35: continue  # mũi tên mình   # tên ở trên đầu ~ chân - 40 px; vùng dò bắt đầu ở y 40 (bàn ở 70)
            tot.append((st[i][4], (int(cx // 40), int(max(0, min(HANG - 1, y // 40)))), 20 + cx, 40 + cy))
    mu = cac_mu(a)   # đồ đỏ của người đội mũ đỏ (2 nick tập đều đội) = đồng đội, không phải máy
    if DICH_BO_TEN_MINH and p is not None:   # nhin5 (chỉ khi đã biết vị trí mình: ảnh kiem_tra 115550_hlm36_0029.04 p=None, khối dưới mũ ở đó trùng đúng 1 máy thật) (BLUEE 19:26: khối đỏ ở chân / đầu của chính mình, và nick bạn, thành máy giả (12,12) 8–58 s): bỏ khối
        # nằm trong 35 px ngang và từ 105 px trên chân tới 25 px dưới chân của MỌI người đội mũ đỏ (chân = tâm mũ + 37 px) và của mình (p)
        chan = [(20 + 40 * q[0], 70 + 40 * q[1]) for q in mu] + [(20 + 40 * p[0], 70 + 40 * p[1])]
        tot = [t_ for t_ in tot if not any(abs(t_[2] - fx) < 35 and -105 <= t_[3] - fy <= 25 for fx, fy in chan)]
    tot = [(k, o) for k, o, _, _ in tot]
    if LOC_MU_DIEM:   # nhin4: chỉ bỏ khối ngay trên mũ (tên chữ đỏ của nick đội mũ, áo đỏ): cùng cột, không lấn ô bên cạnh
        tot = [(k, o) for k, o in tot if not any(-0.5 <= o[1] + 0.5 - q[1] <= 2.0 and abs(o[0] + 0.5 - q[0]) <= (1.0 if o[1] + 0.5 - q[1] >= 1.2 else 0.6) for q in mu)]
    else: tot = [(k, o) for k, o in tot if not any(abs(o[0] + 0.5 - q[0]) <= 1.0 and -0.5 <= o[1] + 0.5 - q[1] <= 2.0 for q in mu)]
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


def toi_o(a, gan=None):
    """vị trí mình (cột, hàng) số thực, tâm ô = k + 0,5. Dò mũi tên đỏ từ mép trên cửa sổ (đứng hàng 0 thì mũi tên nằm
    trên vùng bàn: nhin.mui_ten chỉ dò từ y 70 nên mất – lỗi gặp 15/12/2026)"""
    v = a[30:560, 20:620]
    r = cv2.matchTemplate(v, nhin.MT, cv2.TM_CCORR_NORMED, mask=nhin.MT_MASK)
    _, s, _, p = cv2.minMaxLoc(r)
    if s < 0.93: return toi_o_vien(a, gan) if (SAN_TRUOC or _hs.MU_VIEN) else None   # MU_VIEN: cả map ≠ tc15 (SAN_TRUOC=0)
    x = 20 + p[0] + nhin.MT.shape[1] // 2; y = 30 + p[1] + nhin.MT.shape[0] // 2 + 78
    return (x - 20) / 40, (y - 70) / 40


HANG_VIEN = 2.3   # mũ có hàng chân < 2.3 (tâm mũ y < 125) thì mũi tên bị mép bàn cắt: không thấy mũi tên cũng không loại được


def mu_cat_mep(a):
    """mũ đỏ bị mép trên bàn (y ảnh 56) cắt: các mảng đỏ nhỏ chạm mép (đầu trận, nhân vật ở hàng 0: mũ chỉ còn 2 mảng hai bên chữ tên).
    Trả [(cột, 0,5)] số thực. cac_mu bỏ sót vì diện tích < 700 px."""
    v = a[30:590, 20:620].astype(np.int16)
    m = ((v[..., 2] > 160) & (v[..., 1] < 80) & (v[..., 0] < 90)).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    n, lab, st, cen = cv2.connectedComponentsWithStats(m)
    cao = 28 if MU_MEP_RONG else 20   # MU_MEP_RONG (16/12): nghiêng mặt / hàng 1 mũ còn mảng cao 21–28 px (031053 HLM36, 030210 BLUEE: mất vị trí 30–40 s)
    bl = [(st[i][0], st[i][0] + st[i][2], st[i][4]) for i in range(1, n) if st[i][1] <= 28 and st[i][4] >= 100 and st[i][3] <= cao and st[i][2] <= 60]
    bl.sort()
    nhom = []
    for x0, x1, dt in bl:   # gộp mảng cách nhau <= 40 px (hai bên chữ tên)
        if nhom and x0 - nhom[-1][1] <= 40: nhom[-1][1] = max(nhom[-1][1], x1); nhom[-1][2] += dt
        else: nhom.append([x0, x1, dt])
    hep = getattr(_hs, "MU_MEP_HEP", False)   # đọc lúc gọi
    return [((g[0] + g[1]) / 2 / 40, 0.5) for g in nhom if (g[2] >= 250 and 30 <= g[1] - g[0] <= 110) or (hep and g[2] >= 300 and 22 <= g[1] - g[0] <= 110)]


def toi_o_vien(a, gan=None):
    """SAN_TRUOC: vị trí mình khi mũi tên bị mép bàn cắt (nhân vật hàng 0–2). Mũi tên CHỈ hiện trên đầu mình: mũ đỏ nằm đủ thấp
    (hàng >= 2.3) mà không có mũi tên là nick bạn; mũ nằm cao (mũi tên bị cắt) hoặc bị cắt mép thì chưa loại được. Còn đúng 1 mũ
    chưa loại -> đó là mình. 0 hoặc >= 2 -> None (nao.py _vi_tri tự ước theo vị trí cũ). 21:45 BLUEE: 41 s đầu mất dấu, 82 lệnh mò."""
    mu = cac_mu(a)
    ds = [q for q in mu if q[1] < HANG_VIEN] + mu_cat_mep(a)
    loai = [q for q in mu if q[1] >= HANG_VIEN]   # mũ đủ thấp mà không có mũi tên: nick bạn (kiểm cách loại trừ còn đúng ở khung này)
    # phải THẤY nick bạn: nick mình gục (mất mũi tên + mũ) mà bạn ở hàng cao thì bạn là mũ duy nhất, không được nhận nhầm là mình (H45 sau 45 s)
    if len(ds) != 1 or (not loai and not (THAN_RIENG and (PHONG_RIENG or _hs.PHONG_RIENG))): return None   # THAN_RIENG: phòng riêng không có nick bạn -> không đòi thấy mũ bạn. 17/12: đọc hs.PHONG_RIENG LÚC GỌI (chay.py tap1 / tim.chay_tap1 gán hang_so.PHONG_RIENG = True SAU khi import module này -> bản chép lúc import luôn False: THAN_RIENG chưa từng chạy trong trận thật, tu12 vẫn mù 60 s đầu trận ở hốc hàng 0–1)
    q = ds[0]
    if gan is not None and abs(q[0] - gan[0]) + abs(q[1] - gan[1]) > 2.5: return None   # đã biết vị trí cũ (nao truyền gan = p_cu): mũ xa quá là nick bạn
    return q



# ---------------- nhin4 (15/12/2026 tối): khối Thuyền chiến 15, thanh vật phẩm, đồ rơi ----------------

def khoi(a):
    """ô có KHỐI (gạch vàng 3D / hộp gỗ chữ X) map Thuyền chiến 15: dải đáy ô (y+30..38, x+3..36) có >= 60% điểm sáng
    < 112 (dải nâu đậm ở đáy khối; sàn gỗ 118–148, khối 67–100). Đo 15/12/2026 trên PNG trận 18:34 (phân tích HLM36).
    Người / mũ đè lên đáy ô làm sai: nao.py giữ trạng thái cũ cho ô quanh người. Trả mảng bool 13x15."""
    v = a[70:590, 20:620].astype(np.int16).mean(-1).reshape(13, 40, 15, 40)[:, 30:38, :, 3:36]
    k = (v < 112).mean(axis=(1, 3)) >= 0.6
    # màu dải đáy a[y+30:y+37, x+4:x+14] (phân tích BLUEE 18:34): khối vàng R 120–158 G < 115 B < 50; thùng X R 90–110 B < 40;
    # sàn R 164–190 G 120–145 B 42–58. Màu rõ thì theo màu, không rõ (người, bóng, nước, Radar) theo dải tối.
    m = a[70:590, 20:620].astype(np.float32).reshape(13, 40, 15, 40, 3)[:, 30:37, :, 4:14].mean(axis=(1, 3))
    B, G, R = m[..., 0], m[..., 1], m[..., 2]
    khoi_m = ((R >= 120) & (R <= 158) & (G < 115) & (B < 50)) | ((R >= 90) & (R <= 110) & (B < 40))
    san_m = (R >= 164) & (R <= 190) & (G >= 120) & (G <= 145) & (B >= 42) & (B <= 58)
    k = (k | khoi_m) & ~san_m
    if SAN_TRUOC:   # hình tàu (buồm, cột buồm, thân) chỉ phủ cột 6–8: cột 5 và 9 hàng 3–6 là ô thường (khối vàng thật đầu trận, ảnh 214545_hlm36/0001.65)
        k[3:7, 6:9] = False   # chỉ che phần tàu: trạng thái từng ô ở đó do nao/dia_hinh.py giữ (bố cục gốc + chứng cứ sàn)
    else: k[3:7, 5:10] = False   # vùng tàu giữa bàn: dải tối là thân tàu / cột buồm, không phải khối (cột buồm: TRU_TAU)
    return k


def bang_chung_o(a):
    """bằng chứng từng ô cho nao/dia_hinh.py (3 mảng bool 13x15): (san, khoi_mau, toi). san = màu dải đáy ĐÚNG sàn gỗ (chặt hơn khoi():
    hình tàu, mũ, hiệu ứng không khớp); khoi_mau = màu đúng khối vàng / thùng X; toi = dải đáy tối (không phải sàn). khoi() cũ = khoi_mau | toi.
    Cả ba False = chưa rõ (người, nước, Radar, hình tàu)."""
    v = a[70:590, 20:620].astype(np.int16).mean(-1).reshape(13, 40, 15, 40)[:, 30:38, :, 3:36]
    toi = (v < 112).mean(axis=(1, 3)) >= 0.6
    m = a[70:590, 20:620].astype(np.float32).reshape(13, 40, 15, 40, 3)[:, 30:37, :, 4:14].mean(axis=(1, 3))
    B, G, R = m[..., 0], m[..., 1], m[..., 2]
    khoi_m = ((R >= 120) & (R <= 158) & (G < 115) & (B < 50)) | ((R >= 90) & (R <= 110) & (B < 40))
    san = (R >= 164) & (R <= 190) & (G >= 120) & (G <= 145) & (B >= 42) & (B <= 58)
    return san, khoi_m & ~san, toi & ~san


def loai_khoi_mau(a):
    """DAY_THUNG (16/12/2026): phân biệt thùng gỗ X với khối vàng V theo MÀU dải đáy ô (cùng vùng với bang_chung_o). Trả (x_mau, v_mau): 2 mảng bool 13x15.
    Thùng X: R 90-112, G 60-90, B < 45 (đo 4,8 nghìn ô: X nhận đúng 71%, 0% nhầm thành V; phần còn lại "chưa rõ" do người / mũ / bóng đè).
    Khối V: R 120-158, G < 115, B < 50 (V nhận 82%, 0,2% nhầm thành X). Cả hai False = chưa rõ: nao/day_thung.py quay về bố cục gốc."""
    m = a[70:590, 20:620].astype(np.float32).reshape(13, 40, 15, 40, 3)[:, 30:37, :, 4:14].mean(axis=(1, 3))
    B, G, R = m[..., 0], m[..., 1], m[..., 2]
    x_mau = (R >= 90) & (R <= 112) & (G >= 60) & (G <= 90) & (B < 45)
    v_mau = (R >= 120) & (R <= 158) & (G < 115) & (B < 50) & ~x_mau
    return x_mau, v_mau


# ---- đợt 2b bước 1 (TACH_NICK): cac_mu / ke_dich nặng (~6 + 2 ms) mà não gọi 3–4 lần cho CÙNG 1 ảnh trong 1 khung. Nhớ kết quả ảnh cuối của TỪNG LUỒNG (mỗi nick 1 luồng:
# không dùng chung giữa 2 nick). Hàm thuần theo (ảnh, tham số) nên kết quả y hệt; trả bản sao danh sách. TACH_NICK=0: không bọc.
import threading as _threading
_TL = _threading.local()
def dat_nen_may(ctx):
    """nao đặt (BanHoc, ô bóng, ô nước, mũ đỏ) của khung này cho luồng hiện tại (None = ke_dich theo chữ tên như cũ); ke_dich nhớ theo ảnh nên đặt TRƯỚC mọi ke_dich của khung"""
    _TL.nen_may = ctx
def _nho_theo_anh(f):
    ten = f.__name__
    def g(a, *args):
        c = getattr(_TL, ten, None)
        if c is not None and c[0] is a and c[1] == args: return list(c[2])
        r = f(a, *args); setattr(_TL, ten, (a, args, r)); return list(r)
    g.__name__ = ten; g.__doc__ = f.__doc__
    return g
if TACH_NICK:
    cac_mu = _nho_theo_anh(cac_mu)
    ke_dich = _nho_theo_anh(ke_dich)
