"""mon.py: NHÌN hình món đồ hiện trên thùng khi dùng KÍNH SOI (đợt 1C, 15/12/2026). Thuần (không bấm). Hằng số / công tắc: đầu file.

Đo 15/12/2026 trên ảnh ghi 5 lượt có Kính soi (214805 / 201231 / 192654 bluee: soi từ ~4,4 s; 205602 / 214545: soi giữa trận, gần hết thùng):
- Hình món qua Kính nằm TRÊN thùng, cỡ ~0,85 hình đồ rơi trên sàn (mau/do_*.png) nên `nhin_hud.do_roi` không thấy gì (điểm khớp 0,4–0,6).
  Mẫu riêng cắt từ ảnh soi: mau/soi_bom.png (Bóng, mặt xanh có mắt), soi_giay.png (Giày trượt đỏ), soi_nuoc.png (bình Nước).
- Tâm hình nằm ~5 px dưới mép trên ô của thùng (Bóng (3,12) tâm y = mép + 5; Giày (3,10) + 6; phi tiêu (0,11) + 2) -> ô = ((cx − 20) // 40,
  (cy − 70 + SOI_DY) // 40) với SOI_DY = 15: dư ±20 px mỗi bên. Đối chiếu sự thật B48: Bóng (3,12), Giày (3,10), phi tiêu (0,11).
- Hình món là mảng KHÔNG-gỗ (HSV: hue ngoài 8–30 hoặc S < 60) nằm gọn trong ô thùng; người / bóng / thú là mảng to hơn 44 px; trụ đá, buồm,
  cờ ở vùng cố định (ô trụ + vùng tàu) bị loại. Phần cam / đỏ của Giày lẫn màu gỗ nên mảng chỉ lấy một phần: loại món theo MẪU, không theo mảng.
- Món LẠ (phi tiêu, đĩa bay, nhẫn, mặt quỷ…) = mảng không khớp 3 mẫu: loại "la" -> ô cấm (người dùng: thú cưỡi, món lạ / hại tránh hẳn).

Hàm chính:
  doc_soi(a, hop, tru=())  -> [{"o": ô, "loai": bom|nuoc|giay|la, "diem": điểm mẫu, "bx": (x, y, w, h)}]  (1 khung, chưa lọc thời gian)
  che_mon(a, mon)          -> ảnh đã xoá hình món (inpaint) để đưa vào nhin_ban.ke_dich: Giày đỏ hết bị nhận nhầm là MÁY (B48: 61/61 ảnh)
  o_cua_tam(cx, cy)        -> ô của thùng ứng với tâm hình
Kiểm: cong_cu / script kiểm đợt 1C (báo cáo), kiem_tra/kiem.py không đụng tới file này."""
import cv2, numpy as np
from chung.hang_so import COT, HANG, TUONG_THUYEN, NHAT_ULTRA, NHAT_KIM, NHAT_QUY_DO, NHAT_KINH_DUONG
from chung.khop_mau import doc_mau
from nhan_dien.nhin_ban import khoi

SOI_DY = 15           # px: tâm hình món nằm ~5 px dưới mép trên ô thùng -> cộng 15 trước khi chia 40 (xem đầu file)
SOI_NGUONG = 0.72     # điểm mẫu tối thiểu để gọi là bom / nuoc / giay (điểm thật 0,85–1,00; mảnh người / sàn < 0,6)
MON_TOT = ("bom", "nuoc", "giay")                       # món ba loại farm (ngang giá)
MON_ULTRA = ("ultra",) if NHAT_ULTRA else ()           # Nhím tím đầu lâu (NHAT_ULTRA, luật 47): nhặt là Sức nước lên trần; ưu tiên số 1 (GIA_TRI khai_cuoc, kinh_soi.muc_tieu); khác "la" nên KHÔNG bị cấm
MON_UU2 = (("kim",) if NHAT_KIM else ()) + (("quydo",) if NHAT_QUY_DO else ())   # luật 49: Kim, Quỷ đỏ thấy trong thùng qua Kính (soi_kim / soi_quydo.png): khác "la" nên KHÔNG bị cấm; ưu tiên như Ultra
MON_KINH = ("kinh",) if NHAT_KINH_DUONG else ()   # Kính rơi thấy trong thùng: khác "la" (không cấm), không là mục tiêu thùng (chỉ tiện đường khi đã rơi)
MON_MAX = {"bom": 9, "nuoc": 8, "giay": 10}             # trần: Bóng 9, Sức nước 8, Tốc 10 (người dùng 15/12/2026)
MON_DAU = {"bom": 2, "nuoc": 2, "giay": 6}              # khởi đầu mỗi trận (2 Bóng / 2 Sức / 6 Tốc)

SOI_MAU = {k: doc_mau("soi_" + k) for k in MON_TOT + MON_ULTRA + MON_UU2 + MON_KINH}   # soi_ultra.png = giữa do_ultra.png (hình qua Kính cỡ như đồ rơi: 38 x 39 px, đo 2 ảnh 16/12 182000 (6,10), 135501 (12,5))
SOI_MAU = {k: v for k, v in SOI_MAU.items() if v is not None}
SOI_MASK = {}
for _k, _t in SOI_MAU.items():   # mặt nạ elip nội tiếp: bỏ góc mẫu (màu thùng / sàn đổi theo chỗ)
    _m = np.zeros(_t.shape[:2], np.uint8)
    cv2.ellipse(_m, (_t.shape[1] // 2, _t.shape[0] // 2), (int(_t.shape[1] * 0.47), int(_t.shape[0] * 0.47)), 0, 0, 360, 255, -1)
    SOI_MASK[_k] = _m

# vùng px KHÔNG xét (trong ảnh 800x632): vùng tàu giữa bàn (buồm / cờ / cột), 4 trụ đá
_TAU_PX = (245, 185, 405, 350)          # x0, y0, x1, y1
_TRU_PX = [(20 + 40 * c + 2, 70 + 40 * r - 26, 20 + 40 * c + 38, 70 + 40 * r + 42) for c, r in TUONG_THUYEN]   # trụ đá cao ~58 px (mảng (62, 88, 36, 58) ở trụ (1,1))


def o_cua_tam(cx, cy):
    """ô thùng ứng với tâm hình món (px trong ảnh 800x632)"""
    return int((cx - 20) // 40), int((cy - 70 + SOI_DY) // 40)


def _mang_khong_go(a):
    """mặt nạ mảng KHÔNG-gỗ trong vùng bàn (người, bóng, hình món, trụ, buồm…), đã mở 3x3"""
    h = cv2.cvtColor(a, cv2.COLOR_BGR2HSV)
    hue, sat = h[..., 0], h[..., 1]
    non = ~((hue >= 8) & (hue <= 30) & (sat >= 60))
    non[:70] = False; non[590:] = False; non[:, :20] = False; non[:, 620:] = False
    return cv2.morphologyEx(non.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))


def _giao(x, y, w, h, r):
    return not (x + w < r[0] or x > r[2] or y + h < r[1] or y > r[3])


def doc_soi(a, hop=None, tru=()):
    """hình món hiện qua Kính soi trong 1 ảnh. Chỉ xét hình có tâm rơi vào ô THÙNG: ô thùng = hop (nao.ban.hop, bộ nhớ) HỢP `khoi(a)` của chính ảnh
    này (hop của nao bỏ ô quanh người nên có thể thiếu: B48 5,03 s thiếu (3,12)). tru = [(x0, y0, x1, y1)] vùng px loại thêm (mặc định không:
    người / mũ là mảng > 44 px nên đã bị loại theo cỡ; vùng rộng quanh mũ làm mất phi tiêu sát người). Trả [{"o", "loai", "diem", "bx"}]; mỗi ô tối đa 1 hình."""
    k_ = khoi(a); hop = set(hop or ()) | {(c, r) for r in range(HANG) for c in range(COT) if k_[r, c]}
    out = {}
    k, lab, st, cen = cv2.connectedComponentsWithStats(_mang_khong_go(a))
    H, W = a.shape[:2]
    for i in range(1, k):
        x, y, w, h, ar = (int(v) for v in st[i])
        if ar < 120 or w < 12 or h < 12 or w > 44 or h > 44: continue
        cx, cy = x + w / 2, y + h / 2
        if _giao(x, y, w, h, _TAU_PX) or any(_giao(x, y, w, h, r) for r in _TRU_PX) or any(_giao(x, y, w, h, r) for r in tru): continue
        # tìm mẫu quanh mảng (Giày chỉ lấy được một phần mảng nên cửa sổ rộng ±22 px quanh tâm mảng)
        best = (0.0, None, None)
        for ten, mau in SOI_MAU.items():
            th, tw = mau.shape[:2]
            x0, y0 = max(0, int(cx) - 22 - tw // 2), max(0, int(cy) - 22 - th // 2)
            v = a[y0:min(H, int(cy) + 22 + th // 2), x0:min(W, int(cx) + 22 + tw // 2)]
            if v.shape[0] < th or v.shape[1] < tw: continue
            r = np.nan_to_num(cv2.matchTemplate(v, mau, cv2.TM_CCOEFF_NORMED, mask=SOI_MASK[ten]), nan=0, posinf=0, neginf=0)
            _, mx, _, pt = cv2.minMaxLoc(r)
            if mx > best[0]: best = (float(mx), ten, (x0 + pt[0], y0 + pt[1], tw, th))
        if best[0] >= SOI_NGUONG: loai, bx = best[1], best[2]; cx, cy = bx[0] + bx[2] / 2, bx[1] + bx[3] / 2
        else: loai, bx = "la", (x, y, w, h)
        o = o_cua_tam(cx, cy)
        if o not in hop: continue
        diem = best[0] if loai != "la" else 0.0
        if o not in out or (loai != "la" and (out[o]["loai"] == "la" or out[o]["diem"] < diem)) or (loai == "la" and out[o]["loai"] == "la" and bx[2] * bx[3] > out[o]["bx"][2] * out[o]["bx"][3]):
            out[o] = {"o": o, "loai": loai, "diem": round(diem, 3), "bx": bx}
    return list(out.values())


def che_mon(a, mon, le=4):
    """ảnh bản sao đã xoá hình món (mon = danh sách của doc_soi hoặc NhoSoi.bx_hien()): inpaint khung bx mở rộng `le` px. Đưa ảnh này vào
    nhin_ban.ke_dich (Giày đỏ qua Kính hết bị nhận nhầm là máy). Không có món thì trả chính ảnh a (không sao chép)."""
    if not mon: return a
    H, W = a.shape[:2]; m = np.zeros((H, W), np.uint8)
    for d in mon:
        x, y, w, h = d["bx"] if isinstance(d, dict) else d
        m[max(0, y - le):min(H, y + h + le), max(0, x - le):min(W, x + w + le)] = 255
    return cv2.inpaint(a, m, 3, cv2.INPAINT_TELEA)


def con_can(loai, chi_so=None):
    """còn cần món `loai` không: chi_so = {loai: giá trị hiện có}; chưa biết thì lấy khởi đầu. Đã MAX (Bóng 9 / Sức 8 / Tốc 10) thì thôi."""
    if loai == "quydo": return NHAT_QUY_DO and (chi_so or {}).get("giay", MON_DAU["giay"]) < MON_MAX["giay"]   # Quỷ đỏ = Tốc lên 10: Giày đã trần thì vô ích
    if loai == "kim": return NHAT_KIM   # (nao quyết trần Kim theo HUD ô 4)
    if loai == "ultra": return NHAT_ULTRA and (chi_so or {}).get("nuoc", MON_DAU["nuoc"]) < MON_MAX["nuoc"]   # Ultra chỉ đẩy Sức nước lên 8: Nước đã trần thì vô ích
    if loai not in MON_MAX: return False
    return (chi_so or {}).get(loai, MON_DAU[loai]) < MON_MAX[loai]
