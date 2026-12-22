"""Kiểm / chọn nhân vật THIÊN SỨ ở phòng chờ (BOT 800 và BOT 2000).

Người dùng chốt 18/12/2026 (game 3.1.4): nhân vật đúng = **Thiên Sứ HOẶC Siêu Thiên Sứ** (đang là 1 trong 2 thì để nguyên;
chưa đúng thì chọn Thiên Sứ, nick không có Thiên Sứ thì chọn Siêu Thiên Sứ). Trước đó: Lucy / Siêu Lucy.
Thiên Sứ: tóc bạc, nơ xanh, mắt xanh to; băng rôn chữ "THIÊN SỨ" xanh lá. Siêu Thiên Sứ: tóc trắng, mắt nhỏ hơn; băng rôn
"Siêu / Thiên Sứ" chữ vàng (mẫu `ten_sieu_thien_su.png` cắt ở nick WhyNot 18/12: khớp 0,93-1,00, nhân vật khác <= 0,20).
Mặt Siêu Thiên Sứ chỉ có mẫu lúc ĐANG CHỌN (0,97-1,00, ô khác <= 0,46): lúc phải chọn nó thì bấm thử các ô giống nhất, đọc
băng rôn.

LƯỚI MỖI NICK XẾP KHÁC NHAU (18/12: bluee có Thiên Sứ ở hàng 1 cột 4; WhyNot thì ô đó là con gấu, 3 hàng đầu không có
Thiên Sứ) -> tìm ô theo HÌNH: cuộn lưới lên đầu, mỗi trang so mẫu mặt Thiên Sứ (`bieu_tuong_thien_su*.png`, cắt từ ảnh thật
3.1.4 cửa sổ 1200 thu về 800: ô Thiên Sứ 0,96-1,00, ô khác <= 0,39), thấy thì bấm, không thấy thì cuộn xuống 1 nấc.
Bấm xong kiểm băng rôn bằng mẫu tên `ten_thien_su.png` (tool tự học 18/12 trên bluee). Mẫu tên không khớp nhưng ô vừa bấm
khớp mặt Thiên Sứ và chữ tên xanh lá (Siêu Lucy / Lucy / Siêu Thiên Sứ chữ vàng) -> học lại mẫu tên (vd game đổi cỡ cửa sổ).

    import nhan_vat
    nhan_vat.la_dung(a)                      # ảnh 800x632 phòng chờ: băng rôn là Thiên Sứ? (la_sieu_lucy: tên cũ)
    nhan_vat.chon(grab8, click8, log)        # chưa phải thì tìm ô Thiên Sứ trong lưới, bấm, kiểm lại
    python nhan_vat.py debug ANH.png ...     # điểm tên, ô giống Thiên Sứ nhất (không bấm)
"""
import os, sys, time
import cv2, numpy as np

DIR = os.path.dirname(os.path.abspath(__file__))
MM = os.path.join(DIR, "mau_nhan_vat")
LUOI = (140, 292, 482, 775)          # y0, y1, x0, x1: lưới 4 cột x 3 hàng nhân vật (phòng chờ, ảnh 800x632)
XS, YS = (521, 593, 665, 737), (169, 216, 263)   # tâm ô
CUON_XUONG, CUON_LEN = (778, 275), (778, 152)
VUNG_TEN = (66, 140, 590, 785)       # y0, y1, x0, x1: phần chữ tên trên băng rôn (băng rôn x 490-770, y 52-138)
MAU_TEN, MAU_MAT = "ten_thien_su", ("bieu_tuong_thien_su", "bieu_tuong_thien_su_chon")   # mặt: ô chưa chọn / đang chọn
MAU_TEN_STS, MAU_MAT_STS = "ten_sieu_thien_su", ("bieu_tuong_sieu_thien_su_chon",)
NGUONG_MAT_STS = 0.40                # chỉ để xếp thứ tự ô bấm thử (mẫu cắt lúc đang chọn), còn kiểm bằng băng rôn
# mẫu cắt ở cửa sổ 1200 thu về 800 (18/12); game về 800x600 thì điểm có thể tụt chút -> ngưỡng nới (nhân vật khác: tên <= 0,20, mặt <= 0,39)
NGUONG_TEN, NGUONG_MAT, NGUONG_XANH = 0.70, 0.65, 0.025
_M = {}


def mau(k):
    if k not in _M:
        f = os.path.join(MM, k + ".png")
        _M[k] = cv2.imread(f) if os.path.exists(f) else None
    return _M[k]


def vung_ten(a):
    y0, y1, x0, x1 = VUNG_TEN
    return a[y0:y1, x0:x1]


def chu_xanh(r):
    """Mặt nạ điểm chữ xanh lá (chữ tên "THIÊN SỨ"; Siêu Lucy / Lucy / Siêu Thiên Sứ chữ vàng: 0,000)."""
    r = r.astype(np.int16); B, G, R = r[..., 0], r[..., 1], r[..., 2]
    return (G > 170) & (B < 110) & (G - R > 35)


def ti_le_xanh(a): return float(chu_xanh(vung_ten(a)).mean())


def diem_ten(a, k=MAU_TEN):
    t = mau(k)
    if a is None or t is None: return 0.0
    r = vung_ten(a)
    if r.shape[0] < t.shape[0] or r.shape[1] < t.shape[1]: return 0.0
    return float(cv2.matchTemplate(r, t, cv2.TM_CCOEFF_NORMED).max())


def la_thien_su(a): return a is not None and diem_ten(a) > NGUONG_TEN
def la_sieu_thien_su(a): return a is not None and diem_ten(a, MAU_TEN_STS) > NGUONG_TEN


def la_dung(a):
    """Nhân vật đang chọn là Thiên Sứ hoặc Siêu Thiên Sứ (theo mẫu tên băng rôn)."""
    return la_thien_su(a) or la_sieu_thien_su(a)


def ten_nv(a): return "Thiên Sứ" if la_thien_su(a) else "Siêu Thiên Sứ" if la_sieu_thien_su(a) else "?"


la_sieu_lucy = la_dung   # tên cũ (bot2000.py, chuan_bi.py gọi)


def tim_o(a, mats=MAU_MAT):
    """(điểm, (x, y) tâm ô) của ô giống mẫu mặt nhất (mặc định Thiên Sứ) trong lưới đang thấy."""
    y0, y1, x0, x1 = LUOI
    r = a[y0:y1, x0:x1]; tot, xy = 0.0, None
    for k in mats:
        t = mau(k)
        if t is None: continue
        m = cv2.matchTemplate(r, t, cv2.TM_CCOEFF_NORMED)
        y, x = np.unravel_index(m.argmax(), m.shape)
        if m[y, x] > tot:
            cx, cy = x0 + x + t.shape[1] // 2, y0 + y + t.shape[0] // 2   # giữa mẫu (mặt) -> tâm ô gần nhất
            tot, xy = float(m[y, x]), (min(XS, key=lambda v: abs(v - cx)), min(YS, key=lambda v: abs(v - cy)))
    return tot, xy


def hoc(a, log=print):
    """Cắt mẫu tên Thiên Sứ từ băng rôn ảnh a (vừa bấm ô khớp mặt Thiên Sứ). True = đã lưu."""
    r = vung_ten(a); m = chu_xanh(r); ti_le = float(m.mean())
    if ti_le < NGUONG_XANH:
        log(f"băng rôn không có chữ xanh lá như 'THIÊN SỨ' (tỉ lệ {ti_le:.3f}): không học mẫu tên"); return False
    hang = np.where(m.sum(1) >= 2)[0]; cot = np.where(m.sum(0) >= 2)[0]
    y0, y1 = max(0, hang.min() - 3), min(r.shape[0], hang.max() + 4)
    x0, x1 = max(0, cot.min() - 3), min(r.shape[1], cot.max() + 4)
    if y1 - y0 < 8 or x1 - x0 < 30: log(f"chữ xanh quá nhỏ ({x1 - x0}x{y1 - y0}): không học mẫu tên"); return False
    os.makedirs(MM, exist_ok=True)
    cv2.imwrite(os.path.join(MM, MAU_TEN + ".png"), r[y0:y1, x0:x1])
    cv2.imwrite(os.path.join(MM, time.strftime("hoc_thien_su_%Y%m%d_%H%M%S.png")), a)
    _M.pop(MAU_TEN, None)
    log(f"đã học mẫu tên Thiên Sứ ({x1 - x0}x{y1 - y0}, chữ xanh {ti_le:.3f}); ảnh soát: mau_nhan_vat/hoc_thien_su_*.png")
    return True


def _luoi(a):
    y0, y1, x0, x1 = LUOI
    return a[y0:y1, x0:x1].astype(np.int16)


def _cuon(grab, click, nut, toi_da):
    """Bấm nút cuộn tới khi lưới đứng yên (đầu / cuối) hoặc đủ toi_da lần. Trả số lần lưới đổi."""
    cu, doi = None, 0
    for _ in range(toi_da + 1):
        a = grab()
        if a is None: time.sleep(0.2); continue
        g = _luoi(a)
        if cu is not None:
            if float(np.abs(g - cu).mean()) < 1: break
            doi += 1
            if doi >= toi_da: break
        cu = g; click(*nut); time.sleep(0.45)
    return doi


def chon(grab, click, log=print, gioi_han=40.0):
    """Đang ở phòng chờ: chọn Thiên Sứ nếu chưa. True = băng rôn đã là Thiên Sứ."""
    a = grab()
    if la_dung(a): return True
    log("nhân vật chưa phải Thiên Sứ / Siêu Thiên Sứ -> tìm ô Thiên Sứ trong lưới")
    end = time.perf_counter() + gioi_han
    _cuon(grab, click, CUON_LEN, 10)                       # lên đầu lưới
    trang, tot_nhat, sts = 0, 0.0, []   # sts: (điểm, trang, ô) giống Siêu Thiên Sứ, để bấm thử nếu không có Thiên Sứ
    while time.perf_counter() < end and trang < 12:
        a = grab()
        if a is None: time.sleep(0.2); continue
        diem, xy = tim_o(a); tot_nhat = max(tot_nhat, diem)
        if diem >= NGUONG_MAT:
            for _ in range(2):
                click(*xy); time.sleep(1.0)   # bấm xong con trỏ về chỗ đỗ: băng rôn hiện nhân vật ĐANG CHỌN, không phải xem trước
                b = grab()
                if b is None: continue
                if la_dung(b): log(f"đã chọn Thiên Sứ (ô {xy}, khớp mặt {diem:.2f})"); return True
                if ti_le_xanh(b) >= NGUONG_XANH and hoc(b, log) and la_dung(b):
                    log(f"đã chọn Thiên Sứ (ô {xy}, học lại mẫu tên)"); return True
            log(f"bấm ô {xy} (khớp mặt {diem:.2f}) mà băng rôn chưa phải Thiên Sứ")
        d2, xy2 = tim_o(a, MAU_MAT_STS)
        if d2 >= NGUONG_MAT_STS: sts.append((d2, trang, xy2))
        if _cuon(grab, click, CUON_XUONG, 1) == 0: break     # cuộn xuống 1 nấc; lưới đứng yên = hết lưới
        trang += 1
    if sts:   # không có Thiên Sứ: bấm thử các ô giống Siêu Thiên Sứ nhất (tối đa 4), đọc băng rôn
        log(f"không thấy ô Thiên Sứ -> thử Siêu Thiên Sứ ({len(sts)} ô giống)")
        for d2, tr, xy2 in sorted(sts, reverse=True)[:4]:
            if time.perf_counter() > end + 30: break
            _cuon(grab, click, CUON_LEN, 12)
            for _ in range(tr): _cuon(grab, click, CUON_XUONG, 1)
            click(*xy2); time.sleep(1.0)
            b = grab()
            if la_dung(b): log(f"đã chọn {ten_nv(b)} (trang {tr}, ô {xy2}, khớp mặt {d2:.2f})"); return True
    try:
        a = grab()
        if a is not None: cv2.imwrite(os.path.join(MM, time.strftime("loi_chon_%Y%m%d_%H%M%S.png")), a)
    except Exception: pass
    log(f"KHÔNG CHỌN ĐƯỢC THIÊN SỨ / SIÊU THIÊN SỨ (ô Thiên Sứ giống nhất khớp {tot_nhat:.2f}; ảnh: mau_nhan_vat/loi_chon_*.png) -> không treo tab này")
    return False


if __name__ == "__main__":
    if sys.argv[1:2] == ["debug"]:
        for f in sys.argv[2:]:
            a = cv2.imread(f)
            if a is not None and a.shape[:2] == (932, 1200):
                a = cv2.resize(a[32:], (800, 600), interpolation=cv2.INTER_AREA); a = np.vstack([np.full((32, 800, 3), 236, np.uint8), a])
            d, xy = tim_o(a)
            d2, xy2 = tim_o(a, MAU_MAT_STS)
            print(os.path.basename(f), "| tên TS", round(diem_ten(a), 2), "STS", round(diem_ten(a, MAU_TEN_STS), 2), "->", ten_nv(a),
                  "| chữ xanh", round(ti_le_xanh(a), 3), "| ô giống TS", xy, round(d, 2), "| ô giống STS", xy2, round(d2, 2))
    else: print(__doc__)
