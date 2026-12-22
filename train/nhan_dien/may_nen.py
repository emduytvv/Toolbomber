"""may_nen.py (16/12/2026): nhận MÁY (và mọi nhân vật khác) theo NỀN, không theo chữ tên. Đấu trường KHÔNG hiện tên máy trên đầu nên `ke_dich` (chữ đỏ) gần như là nhiễu
(bộ nhãn tay nd_than/may.json: bắt 44 %, đúng 30 %). Ở đây: ô SÀN mà ảnh khác mẫu sàn (nhan_dien/ban_hoc.py) từng khối 5x5 điểm = có vật đứng / bay trên sàn;
loại bóng, nước, mình, mũ đỏ (nick bạn); nối khối thành mảng; mảng đủ lớn (nhân vật ~ 40 x 55 điểm; đồ rơi ~ 25 x 35) và đứng trên ô sàn = 1 nhân vật,
ô chân = đáy mảng. Mảng rộng (2 máy sát nhau) tách theo bề rộng. Cần BanHoc đã có mẫu sàn (đi vài ô / nhớ từ trận trước). Thuần numpy / cv2."""
import os
import cv2, numpy as np
from chung.hang_so import COT, HANG
from nhan_dien.ban_hoc import SAN, mo_ta_o

NEN_NGUONG = float(os.environ.get("MAY_NEN_NGUONG", "40"))   # sai khác (0–255, TB 3 kênh) của khối 5x5 so với mẫu sàn gần nhất để là "vật lạ"
MAY_DT_MIN = int(os.environ.get("MAY_DT_MIN", "26"))         # số khối 5x5 tối thiểu của mảng (nhân vật ~ 60–90; đồ rơi ~ 20–35)
MAY_RONG_MIN = int(os.environ.get("MAY_RONG_MIN", "6"))      # bề rộng tối thiểu (khối): 6 = 30 điểm
MAY_CAO_MIN = int(os.environ.get("MAY_CAO_MIN", "8"))        # chiều cao tối thiểu (khối): 7 = 35 điểm


def mat_na_vat_la(a, bh):
    """(104,120) bool: khối 5x5 điểm của bàn khác mẫu sàn (chỉ ô SÀN theo bh); None nếu bh chưa có mẫu"""
    if not bh.mau: return None
    D = mo_ta_o(a).reshape(HANG * COT, 192)
    M = np.stack([m[0] for m in bh.mau])
    d = np.abs(D[:, None, :] - M[None]).mean(axis=2)              # (195, k)
    j = d.argmin(axis=1)
    S = M[j]                                                       # mẫu sàn gần nhất của từng ô
    kh = np.abs(D - S).reshape(HANG, COT, 8, 8, 3).mean(axis=4)    # (13,15,8,8) sai khác từng khối
    mask = (kh > NEN_NGUONG).transpose(0, 2, 1, 3).reshape(HANG * 8, COT * 8)   # (104,120)
    san = np.zeros((HANG, COT), bool)
    for r in range(HANG):
        for c in range(COT):
            san[r, c] = bh.t[r, c] == SAN
    san_px = np.kron(san.astype(np.uint8), np.ones((8, 8), np.uint8)).astype(bool)
    return mask & san_px


def ke_may(a, p=None, bh=None, bong=(), nuoc=(), mu=()):
    """[(cột, hàng chân)] các nhân vật khác mình trên ô sàn. bh = BanHoc (mẫu sàn + trạng thái ô). bong / nuoc: ô bóng / nước (loại). mu: [(cột, hàng) số thực] mũ đỏ (mình / bạn)."""
    if bh is None: return []
    m = mat_na_vat_la(a, bh)
    if m is None: return []
    m = m.copy()
    for (c, r) in list(bong) + list(nuoc):
        if 0 <= c < COT and 0 <= r < HANG: m[r * 8:r * 8 + 8, c * 8:c * 8 + 8] = False
    for q in ([p] if p is not None else []) + list(mu):   # mình / bạn: thân ~ 1 ô rộng, cao 1,5 ô quanh chân (q = chân, số thực)
        x0, x1 = int((q[0] - 0.9) * 8), int((q[0] + 0.9) * 8) + 1
        y0, y1 = int((q[1] - 1.7) * 8), int((q[1] + 0.9) * 8) + 1
        m[max(0, y0):max(0, y1), max(0, x0):max(0, x1)] = False
    m8 = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8))
    n, lab, st, cen = cv2.connectedComponentsWithStats(m8, connectivity=8)
    out = []
    for i in range(1, n):
        x, y, w, h, area = st[i]
        if area < MAY_DT_MIN or w < MAY_RONG_MIN or h < MAY_CAO_MIN: continue
        k = max(1, int(round(w / 9.0))) if w > 13 else 1          # mảng rộng > 13 khối (65 điểm): >= 2 nhân vật
        for t in range(k):
            xa = x + w * t / k; xb = x + w * (t + 1) / k
            cx = (xa + xb) / 2 / 8; fy = (y + h - 1) / 8
            out.append((int(max(0, min(COT - 1, cx))), int(max(0, min(HANG - 1, fy)))))
    return out
