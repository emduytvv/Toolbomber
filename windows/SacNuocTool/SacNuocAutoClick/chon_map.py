"""Chọn bản đồ trong bảng CHỌN BẢN ĐỒ bằng cách TÌM CHỮ (bản Windows, game 3.1.1, 16/12/2026; sửa 18/12 cho 3.1.4).

18/12/2026 (game 3.1.4): mẫu chữ kiểu mặt nạ điểm sáng (dl2, sk2, nhom_*) KHÔNG còn khớp (chữ vẽ khác chút là mất chấm) nên
không mở được nhóm. Cách mới, theo ảnh XÁM:
1. Tìm dòng NHÓM bằng chữ "Đấu loại" / "Sự kiện" cắt từ tieu_de_* (thử trên bảng 3.1.4 chụp qua AnyDesk: đúng dòng 0,82 / 0,83,
   dòng khác <= 0,67). Chữ nhóm bắt đầu ở x ~358, dòng map con thụt vào ~12 px nên không lẫn.
2. Dòng ngay dưới vẫn có ô +/- là nhóm đang thu -> bấm "+".
3. Map số 2 = dòng thứ 3 dưới nhóm (+42 px: "chọn ngẫu nhiên", 1, 2; đo 3.1.1: "-" ở 413, Đấu loại 2 ở 455). Bấm rồi đọc tiêu
   đề khung trái, kiểm riêng chữ số "2". Chưa chắc thì bấm thử các dòng bên cạnh, lấy dòng có chữ số giống "2" nhất.
4. Chỉ XÁC NHẬN khi tiêu đề đúng. Hỏng thì lưu ảnh bảng vào spawn_log/ (GOM_LOI.bat gom).

Bản Mac bấm mù theo toạ độ (cuộn cuối -> Đấu loại 2 ở (398, 384)): game 3.1.1 thêm 6 nhóm map dưới nhóm Đấu loại nên
toạ độ đó sai. Ở đây: thấy dòng map thì bấm; thấy nhóm của nó đang thu ("+") thì mở; không thấy thì cuộn. Bấm xong kiểm
tiêu đề khung trái (tên map đang chọn) rồi mới XÁC NHẬN.

    import chon_map
    chon_map.chon(grab8, click8, "dl2")   # grab8() -> ảnh 800x632; click8(x, y) bấm toạ độ 800
    python chon_map.py cat                # cắt lại mẫu từ ảnh (xem CAT bên dưới)
    python chon_map.py debug ANH.png      # in vị trí các dòng / nhóm tìm thấy
Mẫu: SacNuocAutoClick/mau_map/*.png (mặt nạ chữ sáng; tieu_de_* là ảnh màu).
"""
import os, sys, time
import cv2, numpy as np

DIR = os.path.dirname(os.path.abspath(__file__))
MM = os.path.join(DIR, "mau_map")
X0, X1, Y0, Y1 = 325, 470, 205, 512        # khung danh sách (chỉ cột tên, bỏ cột số người / sao)
CUON_XUONG, CUON_LEN = (637, 470), (637, 232)   # bấm rãnh cuộn: xuống / lên 1 trang
XAC_NHAN, HUY = (340, 547), (457, 547)
MAP = {"dl2": ("dl2", "nhom_dl", "Đấu loại 2"), "sk2": ("sk2", "nhom_sk", "Sự kiện 2")}
_M = {}


def mat_na(a):
    r = a[Y0:Y1, X0:X1]
    return ((r[..., 2] > 200) & (r[..., 1] > 170)).astype(np.uint8) * 255


def mau(k):
    if k not in _M:
        f = os.path.join(MM, k + ".png")
        _M[k] = cv2.imread(f, 1 if k.startswith(("tieu", "dau")) else 0)   # tieu_* / dau_*: ảnh màu; còn lại: mặt nạ chữ
    return _M[k]


def tim(a, k, th=0.9):
    """(x, y) giữa dòng chữ mẫu k trong danh sách, hoặc None. Nhiều chỗ khớp thì lấy chỗ cao điểm nhất."""
    t = mau(k)
    if t is None: return None
    r = cv2.matchTemplate(mat_na(a), t, cv2.TM_CCOEFF_NORMED)
    y, x = np.unravel_index(r.argmax(), r.shape)
    if r[y, x] < th: return None
    return int(x) + X0, int(y) + Y0 + t.shape[0] // 2


def nhom_thu(a, y):
    """Nhóm ở dòng y đang thu ("+") hay mở ("-"): ô dấu sáng, nét dấu tối (< 90). Đếm điểm tối ở 3 cột giữa (x 331-333)
    trong 8 hàng: "-" chỉ có nét ngang (~3 điểm), "+" thêm nét dọc (>= 6). Đo 16/12/2026."""
    r = a[y - 9:y + 9, 324:344]
    s = lambda k: float(cv2.matchTemplate(r, mau(k), cv2.TM_SQDIFF_NORMED).min())
    return s("dau_cong") < s("dau_tru")      # giống ô "+" hơn ô "-" (mẫu cắt từ ảnh thật)


def bang_mo(a):
    """Bảng CHỌN BẢN ĐỒ đang mở (tiêu đề chữ to góc trên trái bảng)."""
    t = mau("tieu_bang")
    return a is not None and t is not None and float(cv2.matchTemplate(a[100:150, 140:360], t, cv2.TM_CCOEFF_NORMED).max()) > 0.8


DONG = 14                        # chiều cao 1 dòng danh sách
CON_THU_2 = 42                   # map số 2: dòng thứ 3 dưới dòng nhóm
CON_KHAC = (28, 56, 70)          # các dòng con khác, bấm thử khi chưa chắc
MUI_XUONG = (637, 501)           # mũi tên cuộn xuống (1 nấc)
CHU_NHOM = {"dl2": (20, 63), "sk2": (22, 60)}   # cột chữ "Đấu loại" / "Sự kiện" trong mẫu tieu_de_*
NGUONG_NHOM = 0.72


def _xam(a): return cv2.cvtColor(a, cv2.COLOR_BGR2GRAY)


def tim_nhom(a, ma):
    """(điểm, y giữa dòng) của dòng nhóm giống nhất trong danh sách (ảnh xám; chỉ nhận chữ bắt đầu ở cột của nhóm)."""
    x0, x1 = CHU_NHOM[ma]; t = _xam(mau("tieu_de_" + ma))[:, x0:x1]
    r = _xam(a[Y0 - 4:Y1 + 4, 348:364 + t.shape[1]])
    m = cv2.matchTemplate(r, t, cv2.TM_CCOEFF_NORMED)
    y, _ = np.unravel_index(m.argmax(), m.shape)
    return float(m.max()), int(y) + Y0 - 4 + t.shape[0] // 2


def _cum_so(t):
    """Cột bắt đầu / kết thúc của cụm chữ cuối cùng (chữ số "2") trong mẫu tiêu đề."""
    c = np.where((t.max(2) > 180).sum(0) > 1)[0]
    e = b = int(c[-1])
    for x in reversed(c[:-1]):
        if b - x > 3: break
        b = int(x)
    return max(0, b - 1), min(t.shape[1], e + 3)


def diem_tieu_de(a, ma):
    """(điểm phần chữ, điểm riêng chữ số "2") của tiêu đề khung trái so với map `ma`."""
    t = _xam(mau("tieu_de_" + ma)); b, e = _cum_so(mau("tieu_de_" + ma))
    r = _xam(a[146:174, 150:312])
    chu = t[:, :b - 1]; m = cv2.matchTemplate(r, chu, cv2.TM_CCOEFF_NORMED)
    y, x = np.unravel_index(m.argmax(), m.shape)
    so = r[max(0, y - 1):y + t.shape[0] + 1, max(0, x + b - 2):x + e + 2]
    if so.shape[0] < t.shape[0] or so.shape[1] < e - b: return float(m.max()), 0.0
    return float(m.max()), float(cv2.matchTemplate(so, t[:, b:e], cv2.TM_CCOEFF_NORMED).max())


def dang_chon(a, ma):
    """Khung trái đang hiện đúng map `ma`: phần chữ đúng VÀ chữ số đúng là "2" (tách riêng kẻo nhầm map 1 / 3 / 4)."""
    chu, so = diem_tieu_de(a, ma)
    return chu > 0.8 and so > 0.85


def co_hop(a, y):
    """Dòng y có ô +/- của NHÓM ở đầu dòng (dòng map con thì không): so mẫu ô "+" / "-" (SQDIFF chuẩn hoá, 0 = giống hệt)."""
    if a is None or y - 9 < Y0 - 10 or y + 9 > Y1 + 5: return None
    r = a[y - 9:y + 9, 324:344]
    return min(float(cv2.matchTemplate(r, mau(k), cv2.TM_SQDIFF_NORMED).min()) for k in ("dau_cong", "dau_tru"))


def diem(a, ma="dl2"):
    """Điểm khớp trên ảnh a, để ghi nhật ký khi lỗi."""
    try:
        d, y = tim_nhom(a, ma); chu, so = diem_tieu_de(a, ma)
        h = [co_hop(a, y + k * DONG) for k in (0, 1)]
        return (f"bảng mở {bang_mo(a)}, nhóm {d:.2f} ở y {y}, ô +/- {h[0] if h[0] is None else round(h[0], 2)} dưới "
                f"{h[1] if h[1] is None else round(h[1], 2)}, tiêu đề {chu:.2f}, chữ số {so:.2f}")
    except Exception as e: return f"lỗi đo: {e}"


def _luu_anh(anh, log):
    """Lỗi: lưu các khung bảng CHỌN BẢN ĐỒ đã thấy (mỗi lần cuộn / bấm 1 ảnh) vào spawn_log/ (GOM_LOI.bat gom) để cắt lại mẫu."""
    try:
        d = os.path.join(DIR, "spawn_log"); os.makedirs(d, exist_ok=True); g = time.strftime("%Y%m%d_%H%M%S")
        for i, a in enumerate(anh[-10:]): cv2.imwrite(os.path.join(d, f"{g}_bang_map_{i}.png"), a)
        log(f"đã lưu {min(len(anh), 10)} ảnh bảng CHỌN BẢN ĐỒ: SacNuocAutoClick/spawn_log/{g}_bang_map_*.png")
    except Exception as e: log(f"không lưu được ảnh bảng: {e}")


def chon(grab, click, ma="dl2", gioi_han=20.0, log=print, xac_nhan=True):
    """Bảng CHỌN BẢN ĐỒ đang mở -> chọn map `ma` -> XÁC NHẬN. True = đã chọn (khung trái đúng tên map)."""
    ten = MAP[ma][2]; end = time.perf_counter() + gioi_han
    anh, cuoi = [], None                     # khung đã thấy (lưu khi lỗi)
    huong, cu, lan_mo = 1, None, 0
    thu = {}                                 # độ lệch dòng con -> (điểm chữ, điểm chữ số) sau khi bấm
    chot = None                              # dòng con chọn theo so sánh (khi không dòng nào qua ngưỡng chặt)

    def xong():
        if xac_nhan: click(*XAC_NHAN)
        return True

    while time.perf_counter() < end:
        a = grab()
        if a is None or not bang_mo(a): time.sleep(0.1); continue   # bảng chưa mở / đang hiện: chưa bấm gì
        cuoi = a
        if not anh or float(np.abs(a.astype(np.int16) - anh[-1]).mean()) > 0.3: anh.append(a.copy())
        if dang_chon(a, ma): return xong()
        d, y = tim_nhom(a, ma)
        if d < NGUONG_NHOM:                  # chưa thấy nhóm: cuộn 1 trang (danh sách không đổi = chạm đầu / đáy -> đổi hướng)
            g = _xam(a[Y0:Y1, X0:X1]).astype(np.int16)
            if cu is not None and float(np.abs(g - cu).mean()) < 1: huong = -huong
            cu = g; click(*(CUON_XUONG if huong > 0 else CUON_LEN)); time.sleep(0.4); continue
        if y + CON_THU_2 + 6 > Y1: click(*MUI_XUONG); time.sleep(0.3); continue   # nhóm sát đáy: cuộn cho thấy dòng con
        tren, duoi = co_hop(a, y), co_hop(a, y + DONG)
        if tren is not None and duoi is not None and duoi < tren + 0.2:           # dòng dưới cũng là nhóm: nhóm này đang thu
            if lan_mo >= 4: break
            lan_mo += 1; log(f"nhóm của {ten} đang thu: mở ra"); click(333, y); time.sleep(0.6); continue
        con = [k for k in (CON_THU_2,) + CON_KHAC if k not in thu and y + k + 6 <= Y1]
        if con: k = con[0]
        elif chot is None:                   # đã thử hết: lấy dòng có chữ số giống "2" hơn hẳn các dòng khác
            xep = sorted(((so, chu, k) for k, (chu, so) in thu.items()), reverse=True)
            log(f"{ten}: điểm các dòng (chữ, chữ số): " + ", ".join(f"+{k}: {c:.2f}/{s:.2f}" for k, (c, s) in sorted(thu.items())))
            if len(xep) < 2 or xep[0][1] < 0.7 or xep[0][0] < 0.6 or xep[0][0] - xep[1][0] < 0.1: break
            k = chot = xep[0][2]
        else: break
        click(X0 + 70, y + k); time.sleep(0.5)
        b = grab()
        if b is None or not bang_mo(b): continue
        cuoi = b; anh.append(b.copy()); thu[k] = diem_tieu_de(b, ma)
        if dang_chon(b, ma): return xong()
        if chot is not None and thu[k][0] >= 0.7 and thu[k][1] >= 0.6: log(f"chọn {ten} theo dòng giống nhất (+{k})"); return xong()
    log(f"không chọn được {ten} ({diem(cuoi, ma) if cuoi is not None else 'không thấy bảng CHỌN BẢN ĐỒ'})")
    _luu_anh(anh, log)
    return False


# ---- cắt mẫu (chạy 1 lần từ ảnh 800x632 đã chụp) ----
def _cat_dong(a, y, x0, x1, ra):
    m = mat_na(a)[y - 7 - Y0:y + 8 - Y0, x0 - X0:x1 - X0]
    cols = np.where(m.any(0))[0]; rows = np.where(m.any(1))[0]
    m = m[rows.min():rows.max() + 1, cols.min():cols.max() + 1]
    os.makedirs(MM, exist_ok=True); cv2.imwrite(os.path.join(MM, ra + ".png"), m); print("cắt", ra, m.shape)


def cat(d):
    a3, a4, a5 = (cv2.imread(os.path.join(d, f)) for f in ("bando3.png", "bando4.png", "bando5.png"))
    _cat_dong(a3, 455, 368, 430, "dl2")             # "Đấu loại 2" (dòng chưa chọn)
    _cat_dong(a5, 385, 368, 425, "sk2")             # "Sự kiện 2"
    _cat_dong(a5, 259, 356, 425, "nhom_dl")         # "Đấu loại (4)"
    _cat_dong(a5, 343, 356, 420, "nhom_sk")         # "Sự kiện (5)"
    cv2.imwrite(os.path.join(MM, "tieu_de_dl2.png"), a4[152:168, 190:282]); print("cắt tieu_de_dl2")
    cv2.imwrite(os.path.join(MM, "tieu_bang.png"), a4[108:140, 150:340]); print("cắt tieu_bang")
    a2 = cv2.imread(os.path.join(d, "bando2.png"))
    cv2.imwrite(os.path.join(MM, "dau_cong.png"), a2[413 - 6:413 + 4, 328:338]); print("cắt dau_cong")   # ô "+" (10x10)
    cv2.imwrite(os.path.join(MM, "dau_tru.png"), a3[413 - 6:413 + 4, 328:338]); print("cắt dau_tru")     # ô "-"


if __name__ == "__main__":
    if sys.argv[1:2] == ["cat"]: cat(sys.argv[2])
    elif sys.argv[1:2] == ["debug"]:
        for f in sys.argv[2:]:
            a = cv2.imread(f)
            for ma in MAP: print(os.path.basename(f), ma, "|", diem(a, ma), "| đang chọn", dang_chon(a, ma))
    else: print(__doc__)
