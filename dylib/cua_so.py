"""cua_so.py: chụp và bấm game ở MỌI cỡ cửa sổ (800x632 gốc hoặc 1200x932 khi game để 1200x900) mà code khác vẫn
viết theo toạ độ / mẫu / ngưỡng đo ở 800x632. Không phụ thuộc macro.py (tool cũ): hàm bấm chuột truyền vào. Một nguồn
duy nhất cho `ve_800` (cap/phong.py dùng lại, treo/dang_nhap.py còn bản chép riêng, KHÔNG sửa ở đó).

    import sys, os; sys.path.insert(0, os.path.expanduser("~/BomberTool/dylib")); import cua_so
    a, lon = cua_so.chup(wid)             # ảnh BGR 800x632 (cửa sổ 1200x932 thì thu về) + lon (True 1200 / False 800 /
                                          #   None: cỡ lạ hoặc chụp hỏng, ảnh là cỡ thật hoặc None)
    cua_so.toa_do(x, y, lon)              # toạ độ đo ở 800x632 -> toạ độ thật (1200: x*1,5; y = 32 + (y-32)*1,5)
    cs = cua_so.CuaSo(wid, cmd, M.click, pid)   # gói: cs.chup() / cs.bam(x, y) / cs.keo(...) / cs.phai(...) / cs.di(...)
    cua_so.khop_diem(a, M._mau, "b0", pts, lon)  # mẩu 24x24 khớp mẫu của macro: độ lệch < 10, hoặc (cửa sổ 1200) tương quan > 0,9
    cua_so.la_b0(a, M._mau, lon)          # sảnh (nút TẠO PHÒNG)

Cửa sổ 1200: game phóng x1,5 kiểu MỊN nên ảnh thu về chỉ gần giống ảnh 800 (không giống từng điểm): mẫu / ngưỡng so
điểm ảnh có thể tụt (dang_nhap_1200.png, la_b0). Con trỏ chuột của game (mũi tên xanh to, đứng ở chỗ bấm cuối) che chữ /
ô ở gần cú bấm: CuaSo.bam dời nó lên góc trời (CHO_CHUOT) sau mỗi cú bấm ở cửa sổ 1200 nếu dylib có lệnh "di".
Toạ độ cửa sổ 800 không đổi gì (lon False: ảnh và toạ độ đi nguyên).
"""
import os, sys, time

CHO_CHUOT = (1150, 60)   # chỗ đỗ con trỏ game ở cửa sổ 1200 (toạ độ thật): trời / góc trên phải, không có nút
KICH_800, KICH_1200 = (632, 800), (932, 1200)   # (cao, rộng)
HE_SO = 1.5


def toa_do(x, y, lon):
    """(x, y) đo ở cửa sổ 800x632 -> toạ độ thật. lon False: giữ nguyên. Thanh tiêu đề 32 px không phóng."""
    if not lon: return x, y
    return round(x * HE_SO), round(32 + (y - 32) * HE_SO)


def ve_800(a):
    """Ảnh cửa sổ 1200x932 (game chọn 1200x900) -> 800x632 như lúc game 800x600, để mọi toạ độ / ngưỡng / mẫu đo ở 800
    dùng được nguyên (15/12/2026, máy iMac màn to). Thanh tiêu đề 32 px giữ chiều cao, phần game thu 1,5 lần.
    Game phóng x1,5 kiểu MỊN (linear, không lặp điểm ảnh) nên thu nhỏ xong làm nét nhẹ 0,6. Thử trên bộ ảnh
    train/kiem_tra đưa qua vòng 800 -> 1200 -> 800: mình / mũ / nhốt / nước như mốc; bóng 53/1/1 (mốc 52/1/2);
    máy 20/22/45 (mốc 16/19/49). Không làm nét thì bóng sót 7 (R trung bình của bóng nhích quá ngưỡng 114)."""
    import cv2, numpy as np
    t = cv2.resize(np.ascontiguousarray(a[:32]), (800, 32), interpolation=cv2.INTER_AREA)
    b = cv2.resize(np.ascontiguousarray(a[32:]), (800, 600), interpolation=cv2.INTER_AREA)
    b = cv2.addWeighted(b, 1.6, cv2.GaussianBlur(b, (0, 0), 1.0), -0.6, 0)
    return np.vstack([t, b])


def gia_1200(a):
    """CHỈ ĐỂ THỬ NGOÀI MÁY: ảnh 800x632 -> ảnh "như game 1200" (phóng linear x1,5 phần game, tiêu đề giữ 32 px) rồi qua
    ve_800. Ảnh thật 1200 còn nét hơn / khác chút (game vẽ gói ảnh nét cao), nên dùng thêm ảnh chụp thật để so."""
    import cv2, numpy as np
    t = cv2.resize(np.ascontiguousarray(a[:32]), (1200, 32), interpolation=cv2.INTER_LINEAR)
    b = cv2.resize(np.ascontiguousarray(a[32:]), (1200, 900), interpolation=cv2.INTER_LINEAR)
    return ve_800(np.vstack([t, b]))


def sang_800(a):
    """Ảnh thật (mảng BGR hoặc None) -> (ảnh để đọc, lon): 1200x932 thu về 800x632 (lon True); 800x632 giữ (lon False);
    cỡ khác / None giữ nguyên ảnh, lon None (thu nhỏ, đổi cỡ: người gọi tự quyết)."""
    if a is None: return None, None
    if a.shape[:2] == KICH_1200: return ve_800(a), True
    if a.shape[:2] == KICH_800: return a, False
    return a, None


# ---- CHUẨN MÀU (16/12/2026, sự cố tu1: in_match sai 12 s, xem train/GHI_CHU.md + LOI_HAY_GAP.md) ----
# CGWindowListCreateImage trả byte theo HỒ SƠ MÀU CỦA MÀN HÌNH đang chứa cửa sổ. Máy này có 2 màn: màn chính (Studio Display,
# hồ sơ P3 rộng, nơi đo mọi mẫu / ngưỡng) và màn trái (hồ sơ sRGB 520 byte). Cửa sổ game kéo sang màn trái thì cả ảnh đậm màu
# hơn (nút THOÁT RA (B,G,R) 222,154,88 -> 219,147,35; sàn gỗ R 159 -> 179), mọi ngưỡng màu (macro.in_match ±15, nhận bóng / nước...)
# hỏng. Sửa: đổi màu ảnh chụp từ hồ sơ màn chứa cửa sổ về hồ sơ chuẩn (man_hinh_chuan.icc = hồ sơ màn chính lúc đo). Cửa sổ ở màn
# chuẩn thì không đổi gì (không tốn thời gian). Thử số (không chụp game): ảnh trận ở màn trái đổi về chuẩn khớp ảnh màn chính
# (nút 221,154,99 so với 221,154,87). CHUAN_MAU=0 tắt.
_CS = {"chuan": None, "icc_chuan": None, "man": {}}   # cache: hồ sơ chuẩn; wid -> (giờ, (ICC màn chứa, cs màn))


def _hoso_chuan():
    import Quartz as Q
    if _CS["chuan"] is None:
        f = os.path.join(os.path.dirname(os.path.abspath(__file__)), "man_hinh_chuan.icc")
        try: d = open(f, "rb").read()
        except OSError: d = b""
        _CS["icc_chuan"] = d
        _CS["chuan"] = (Q.CGColorSpaceCreateWithICCData(d) if d else False) or False
    return _CS["chuan"]


def _hoso_man_chua(wid):
    """(ICC bytes, CGColorSpace) của màn hình chứa tâm cửa sổ wid; cache 2 s. None nếu không biết."""
    import Quartz as Q
    now = time.time(); c = _CS["man"].get(wid)
    if c and now - c[0] < 2.0: return c[1]
    r = None
    try:
        ws = Q.CGWindowListCopyWindowInfo(Q.kCGWindowListOptionIncludingWindow, wid)
        if ws:
            b = ws[0]["kCGWindowBounds"]
            ids = Q.CGGetDisplaysWithPoint(Q.CGPointMake(b["X"] + b["Width"] / 2, b["Y"] + b["Height"] / 2), 4, None, None)[1]
            if ids:
                cs = Q.CGDisplayCopyColorSpace(ids[0]); d = Q.CGColorSpaceCopyICCData(cs)
                r = (bytes(d) if d else b"", cs)
    except Exception: r = None
    _CS["man"][wid] = (now, r)
    return r


def doi_mau(a, cs_nguon, cs_dich):
    """Đổi màu ảnh BGR a từ không gian màu cs_nguon sang cs_dich (CoreGraphics, ~8 ms cho 1200x932)."""
    import Quartz as Q, numpy as np
    h, w = a.shape[:2]
    rgba = np.empty((h, w, 4), np.uint8); rgba[..., 0], rgba[..., 1], rgba[..., 2], rgba[..., 3] = a[..., 2], a[..., 1], a[..., 0], 255
    prov = Q.CGDataProviderCreateWithData(None, rgba.tobytes(), rgba.nbytes, None)
    img = Q.CGImageCreate(w, h, 8, 32, w * 4, cs_nguon, Q.kCGImageAlphaNoneSkipLast, prov, None, False, Q.kCGRenderingIntentDefault)
    buf = np.zeros((h, w * 4), np.uint8)
    ctx = Q.CGBitmapContextCreate(buf, w, h, 8, w * 4, cs_dich, Q.kCGImageAlphaNoneSkipLast)
    if img is None or ctx is None: return a
    Q.CGContextDrawImage(ctx, Q.CGRectMake(0, 0, w, h), img)
    o = buf.reshape(h, w, 4)
    return np.ascontiguousarray(o[..., 2::-1])


def chuan_mau(a, wid):
    """Ảnh BGR (mảng cỡ thật vừa chụp từ cửa sổ wid) -> ảnh theo hồ sơ màu chuẩn (xem trên). Không đổi được thì trả nguyên ảnh."""
    if a is None or os.environ.get("CHUAN_MAU", "1") == "0": return a
    chuan = _hoso_chuan()
    if not chuan: return a
    m = _hoso_man_chua(wid)
    if not m or not m[0] or m[0] == _CS["icc_chuan"]: return a
    return doi_mau(a, m[1], chuan)


def chup_tho(wid):
    """Chụp cửa sổ cỡ thật (không phóng, kể cả khi bị che) -> mảng BGR hoặc None. Như macro.grab_raw, thêm chuẩn màu (chuan_mau)."""
    import Quartz as Q, numpy as np
    img = Q.CGWindowListCreateImage(Q.CGRectNull, Q.kCGWindowListOptionIncludingWindow, wid,
                                    Q.kCGWindowImageBoundsIgnoreFraming | Q.kCGWindowImageNominalResolution)
    if img is None: return None
    w, h, bpr = Q.CGImageGetWidth(img), Q.CGImageGetHeight(img), Q.CGImageGetBytesPerRow(img)
    a = np.frombuffer(Q.CGDataProviderCopyData(Q.CGImageGetDataProvider(img)), np.uint8).reshape(h, bpr // 4, 4)[:, :w, :3]
    return chuan_mau(a, wid)


def chup(wid, tho=None):
    """(ảnh 800x632 hoặc cỡ khác / None, lon). tho: ảnh thật đã chụp sẵn (không chụp lại), không thì tự chụp."""
    return sang_800(chup_tho(wid) if tho is None else tho)


def khop_le(a, mau, cx, cy, le=2):
    """Điểm TM_CCOEFF_NORMED lớn nhất của mẫu đặt quanh tâm (cx, cy) của vùng mẫu (lệch ±le px), 0..1."""
    import cv2
    h, w = mau.shape[:2]
    x0, y0 = max(cx - w // 2 - le, 0), max(cy - h // 2 - le, 0)
    r = a[y0:y0 + h + 2 * le, x0:x0 + w + 2 * le]
    if r.shape[0] < h or r.shape[1] < w: return 0.0
    return float(cv2.matchTemplate(r, mau, cv2.TM_CCOEFF_NORMED).max())


def khop_diem(a, mau, key, pts, lon=False, th=10):
    """Các mẩu 24x24 quanh từng điểm pts (tâm) khớp mẫu mau[f"{key}_{j}"] (tao_phong_mau.npz của macro.py): độ lệch tuyệt đối
    trung bình < th (cách cũ, đủ ở 800). Ảnh nguồn 1200 thu về (lon True): màu có lúc lệch hơn (sảnh: 14 một lần, 7,5 lần
    khác, hình vẫn khớp) nên thêm điều kiện tương quan > 0,9 khi xê dịch ±2 px (mẩu có nét: độ lệch chuẩn >= 6; mẩu phẳng
    thì nới độ lệch 1,6 lần). Ngưỡng chặt (th < 10, vd nhóm Đấu loại "+"/"-") chỉ nới độ lệch 1,6 lần, không dùng tương quan
    (dấu + và − chỉ khác một nét, tương quan vẫn cao). Ảnh 800 (lon False): y như cũ."""
    import numpy as np
    for j, (x, y) in enumerate(pts):
        m = mau[f"{key}_{j}"]
        d = float(np.abs(a[y - 12:y + 12, x - 12:x + 12].astype(np.int16) - m).mean())
        if d < th: continue
        if not lon: return False
        if th < 10 or float(m.std()) < 6:
            if d < th * 1.6: continue
            return False
        if khop_le(a, m, x, y, 2) > 0.9: continue
        return False
    return True


def la_b0(a, mau, lon=False):
    """Sảnh (ảnh 800x632) theo mẫu b0_0 (nút TẠO PHÒNG quanh (284, 113)); mau = macro._mau. Cửa sổ 1200 thu về: độ lệch ~14
    nhưng tương quan 0,986 (trận / đăng nhập / chọn kênh <= 0,30; xem treo/dang_nhap.py)."""
    return khop_diem(a, mau, "b0", [(284, 113)], lon)


class CuaSo:
    """Một cửa sổ game: chụp về 800x632 và bấm theo toạ độ 800 ở mọi cỡ. click = hàm bấm trái (macro.click(cmd, x, y)).
    pid: để biết dylib có lệnh "di" (dời con trỏ) không; dep=False: không dời con trỏ sau mỗi cú bấm ở cửa sổ 1200."""

    def __init__(self, wid, cmd, click, pid=None, dep=True):
        self.wid, self.cmd, self.click, self.pid = wid, cmd, click, pid
        self.lon = False
        self.dep = dep
        self.co_di = False
        if pid is not None and dep:
            import chuot
            self.co_di = chuot.co_di(pid)
        if wid: self.chup()

    def chup(self):
        a, lon = chup(self.wid)
        if lon is not None: self.lon = lon
        return a

    def bam(self, x, y, dep=True):
        """Bấm trái (x, y đo ở 800x632). Cửa sổ 1200: đổi toạ độ, rồi dời con trỏ khỏi chỗ vừa bấm (nếu dylib có "di")."""
        self.click(self.cmd, *toa_do(x, y, self.lon))
        if self.lon and self.co_di and self.dep and dep: self.dep_chuot()

    def dep_chuot(self):
        """Chỉ di con trỏ game lên góc trời (không bấm). Chờ 0,1 s cho dylib nhả chuột xong (như dang_nhap.py)."""
        import chuot
        time.sleep(0.1); chuot.di(self.cmd, *CHO_CHUOT)

    def keo(self, x1, y1, x2, y2):
        import chuot
        return chuot.keo(self.cmd, x1, y1, x2, y2, lon=self.lon)

    def phai(self, x, y):
        import chuot
        return chuot.phai(self.cmd, x, y, lon=self.lon)

    def di(self, x, y):
        import chuot
        return chuot.di(self.cmd, x, y, lon=self.lon)
