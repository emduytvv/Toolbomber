"""win_game.py: lớp Windows thay cho Quartz + dylib + key.swift của bản Mac.

Toạ độ: mọi code cũ đo trên cửa sổ Mac 1200x932 (tiêu đề 32 px + game 1200x900). Trên Windows vùng client là 1200x900
nên chup() trả ảnh 1200x932 (đệm 32 dòng trên đầu) và bấm thì trừ 32 theo y. Nhờ vậy cua_so.ve_800 / toa_do dùng nguyên.

    hwnd = tim_cua_so(pid)
    a = chup(hwnd)                  # BGR 932x1200 (hoặc None: thu nhỏ / đóng / cỡ lạ)
    bam(hwnd, x, y)                 # chuột trái ngầm, toạ độ kiểu Mac 1200x932
    phai / keo / di / go_chu        # chuột phải, kéo thả, chỉ di, gõ chữ (WM_CHAR)
    phim(hwnd, vk, nhan)            # phím ngầm (mã Virtual-Key Windows), kèm scan code
Không chiếm chuột / bàn phím thật: chỉ PostMessage vào cửa sổ game, cửa sổ bị che vẫn chạy.
"""
import ctypes, os, sys, time, threading
from ctypes import wintypes
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))   # moc_chuot.py nằm cạnh

user32 = ctypes.windll.user32
gdi32 = ctypes.windll.gdi32
try: user32.SetProcessDpiAwarenessContext(ctypes.c_void_p(-4))  # per-monitor v2: kích thước thật, không bị phóng DPI
except Exception:
    try: ctypes.windll.shcore.SetProcessDpiAwareness(2)
    except Exception: pass

TIEU_DE = 32          # thanh tiêu đề Mac giả lập
CO_GAME = (1200, 900)  # client game phải đúng cỡ này
TEN_EXE = "BoomViet.exe"

WM_MOUSEMOVE, WM_LBUTTONDOWN, WM_LBUTTONUP = 0x200, 0x201, 0x202
WM_RBUTTONDOWN, WM_RBUTTONUP = 0x204, 0x205
WM_KEYDOWN, WM_KEYUP, WM_CHAR = 0x100, 0x101, 0x102
MK_LBUTTON, MK_RBUTTON = 1, 2
EXT_VK = {33, 34, 35, 36, 37, 38, 39, 40, 45, 46, 163, 165, 91, 92, 111, 144}  # phím mở rộng (mũi tên, Ins/Del...)

_lock = threading.Lock()


# ---------- DPI ----------
# Game để "DPI unaware" (khoá AppCompat ~ DPIUNAWARE cho BoomViet.exe): game vẽ 800x600, Windows phóng lên màn 150%.
# Tool phải đo / chụp / đặt chuột theo đúng hệ toạ độ của game: mỗi lần gọi API cửa sổ thì đổi luồng sang chế độ DPI
# của chính cửa sổ game (game aware 1200x900 thì cũng theo luôn).
try:
    user32.GetWindowDpiAwarenessContext.restype = ctypes.c_void_p
    user32.SetThreadDpiAwarenessContext.restype = ctypes.c_void_p
    user32.SetThreadDpiAwarenessContext.argtypes = [ctypes.c_void_p]
    _CO_DPI = True
except AttributeError:
    _CO_DPI = False


class _theo_dpi:
    def __init__(self, hwnd): self.h = hwnd; self.cu = None
    def __enter__(self):
        if _CO_DPI and self.h:
            ctx = user32.GetWindowDpiAwarenessContext(self.h)
            if ctx: self.cu = user32.SetThreadDpiAwarenessContext(ctx)
    def __exit__(self, *a):
        if self.cu: user32.SetThreadDpiAwarenessContext(self.cu)


# ---------- tìm cửa sổ ----------
def _pid_cua(hwnd):
    p = wintypes.DWORD(); user32.GetWindowThreadProcessId(hwnd, ctypes.byref(p)); return p.value


def _client(hwnd):
    r = wintypes.RECT()
    with _theo_dpi(hwnd): user32.GetClientRect(hwnd, ctypes.byref(r))
    return r.right, r.bottom


def tim_cua_so(pid):
    """Cửa sổ top-level lớn nhất của tiến trình pid (bỏ cửa sổ phụ nhỏ) hoặc None."""
    pid = int(pid); ds = []
    @ctypes.WINFUNCTYPE(wintypes.BOOL, wintypes.HWND, wintypes.LPARAM)
    def cb(h, _):
        if user32.IsWindowVisible(h) and _pid_cua(h) == pid: ds.append(h)
        return True
    user32.EnumWindows(cb, 0)
    to = [h for h in ds if _client(h)[1] > 30]
    if to: return max(to, key=lambda h: _client(h)[0] * _client(h)[1])
    # cửa sổ đang thu nhỏ (client 0x0): vẫn trả về để tool báo "đang thu nhỏ" và chờ, thay vì "không thấy game"
    nho = [h for h in ds if user32.IsIconic(h)]
    return nho[0] if nho else None


def thu_nho(hwnd): return bool(hwnd) and bool(user32.IsIconic(hwnd))


def bo_thu_nho(hwnd):
    """Mở lại cửa sổ game đang thu nhỏ mà không lấy focus (SW_SHOWNOACTIVATE)."""
    if thu_nho(hwnd): user32.ShowWindow(hwnd, 4)


def ds_game():
    """[(pid, hwnd, tiêu đề)] của mọi bản game đang mở."""
    import subprocess
    out = subprocess.run(["tasklist", "/FI", f"IMAGENAME eq {TEN_EXE}", "/FO", "CSV", "/NH"],
                         capture_output=True, text=True, creationflags=0x08000000).stdout
    kq = []
    for dong in out.splitlines():
        cot = [c.strip('"') for c in dong.split('","')]
        if len(cot) > 1 and cot[1].isdigit():
            h = tim_cua_so(int(cot[1]))
            if h:
                n = user32.GetWindowTextLengthW(h); b = ctypes.create_unicode_buffer(n + 1)
                user32.GetWindowTextW(h, b, n + 1)
                kq.append((int(cot[1]), h, b.value))
    return kq


def con_song(hwnd): return bool(hwnd) and bool(user32.IsWindow(hwnd))


# ---------- đường dẫn game (máy khác cài chỗ khác) ----------
_NHO_EXE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "duong_dan_game.txt")


def exe_cua_pid(pid):
    """Đường dẫn file exe của tiến trình pid (QueryFullProcessImageNameW) hoặc None."""
    k32 = ctypes.windll.kernel32
    h = k32.OpenProcess(0x1000, False, int(pid))   # PROCESS_QUERY_LIMITED_INFORMATION
    if not h: return None
    try:
        buf = ctypes.create_unicode_buffer(1024); n = wintypes.DWORD(1024)
        return buf.value if k32.QueryFullProcessImageNameW(h, 0, buf, ctypes.byref(n)) else None
    finally:
        k32.CloseHandle(h)


def duong_dan_game():
    """BoomViet.exe: biến BOOMVIET_EXE -> game đang chạy (rồi nhớ vào duong_dan_game.txt) -> đường dẫn đã nhớ ->
    các chỗ cài hay gặp. Không thấy thì None."""
    f = os.environ.get("BOOMVIET_EXE")
    if f and os.path.exists(f): return f
    for pid, _, _ in ds_game():
        f = exe_cua_pid(pid)
        if f and os.path.exists(f):
            try:
                with open(_NHO_EXE, "w", encoding="utf-8") as h: h.write(f)
            except OSError: pass
            return f
    try:
        with open(_NHO_EXE, encoding="utf-8") as h: f = h.read().strip()
        if f and os.path.exists(f): return f
    except OSError: pass
    nha = os.path.expanduser("~")
    for f in (os.path.join(os.environ.get("LOCALAPPDATA", ""), "BoomViet", "BoomViet.exe"),
              os.path.join(nha, "Desktop", "BoomViet", "BoomViet.exe"), os.path.join(nha, "Desktop", "BoomViet.exe"),
              os.path.join(nha, "Downloads", "BoomViet", "BoomViet.exe"),
              r"C:\BoomViet\BoomViet.exe", r"D:\BoomViet\BoomViet.exe", r"C:\BoomViet.exe", r"D:\BoomViet.exe",
              r"C:\Program Files\BoomViet\BoomViet.exe", r"C:\Program Files (x86)\BoomViet\BoomViet.exe"):
        if os.path.exists(f): return f
    return None


def dat_dpi_800(exe):
    """Đặt chế độ tương thích "DPI unaware" cho exe (HKCU, khoá theo đúng đường dẫn): game vẽ 800x600, Windows phóng lên.
    Trả True nếu vừa đặt mới (phải tắt game mở lại), False nếu đã có sẵn / không đặt được."""
    import winreg
    key = r"Software\Microsoft\Windows NT\CurrentVersion\AppCompatFlags\Layers"
    try:
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, key) as h: v = winreg.QueryValueEx(h, exe)[0]
    except OSError: v = ""
    if "DPIUNAWARE" in v: return False
    try:
        with winreg.CreateKey(winreg.HKEY_CURRENT_USER, key) as h:
            winreg.SetValueEx(h, exe, 0, winreg.REG_SZ, (v + " DPIUNAWARE").strip() if v.startswith("~") else "~ DPIUNAWARE")
        return True
    except OSError: return False


# ---------- chụp ----------
class BITMAPINFOHEADER(ctypes.Structure):
    _fields_ = [("biSize", wintypes.DWORD), ("biWidth", wintypes.LONG), ("biHeight", wintypes.LONG),
                ("biPlanes", wintypes.WORD), ("biBitCount", wintypes.WORD), ("biCompression", wintypes.DWORD),
                ("biSizeImage", wintypes.DWORD), ("biXPelsPerMeter", wintypes.LONG), ("biYPelsPerMeter", wintypes.LONG),
                ("biClrUsed", wintypes.DWORD), ("biClrImportant", wintypes.DWORD)]


def chup_client(hwnd):
    """Ảnh BGR vùng client cỡ thật (PrintWindow cờ PW_CLIENTONLY|PW_RENDERFULLCONTENT: chụp được khi bị che)."""
    import numpy as np
    if not con_song(hwnd): return None
    if user32.IsIconic(hwnd):
        # người dùng chốt 16/12/2026: game thu nhỏ thì tool tự mở lại (không lấy focus), rồi chụp tiếp
        bo_thu_nho(hwnd); time.sleep(0.4)
        if user32.IsIconic(hwnd): return None
    w, h = _client(hwnd)
    if w < 10 or h < 10: return None
    with _lock, _theo_dpi(hwnd):
        hdc = user32.GetDC(hwnd); mdc = gdi32.CreateCompatibleDC(hdc)
        bmp = gdi32.CreateCompatibleBitmap(hdc, w, h); old = gdi32.SelectObject(mdc, bmp)
        try:
            ok = user32.PrintWindow(hwnd, mdc, 3)
            bi = BITMAPINFOHEADER(ctypes.sizeof(BITMAPINFOHEADER), w, -h, 1, 32, 0, 0, 0, 0, 0, 0)
            buf = (ctypes.c_ubyte * (w * h * 4))()
            gdi32.GetDIBits(mdc, bmp, 0, h, buf, ctypes.byref(bi), 0)
        finally:
            gdi32.SelectObject(mdc, old); gdi32.DeleteObject(bmp); gdi32.DeleteDC(mdc); user32.ReleaseDC(hwnd, hdc)
    if not ok: return None
    a = np.frombuffer(buf, np.uint8).reshape(h, w, 4)[:, :, :3].copy()
    return a


_TF = {}


def chuan_mau(a):
    """sRGB (ảnh Windows) -> hồ sơ màu màn Mac lúc cắt mẫu (BomberTool/dylib/man_hinh_chuan.icc), để mọi mẫu / ngưỡng màu
    đo trên Mac dùng nguyên. Đo 16/12/2026: nút TẠO PHÒNG lệch 18,0 -> 7,1 (ngưỡng 10). CHUAN_MAU=0 để tắt."""
    import numpy as np
    if os.environ.get("CHUAN_MAU", "1") == "0": return a
    if "tf" not in _TF:
        try:
            from PIL import ImageCms
            f = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "BomberTool", "dylib", "man_hinh_chuan.icc")
            _TF["tf"] = ImageCms.buildTransform(ImageCms.createProfile("sRGB"), ImageCms.ImageCmsProfile(f), "RGB", "RGB")
        except Exception as e:
            print("không nạp được hồ sơ màu, dùng màu gốc:", e); _TF["tf"] = None
    if _TF["tf"] is None: return a
    from PIL import Image, ImageCms
    b = ImageCms.applyTransform(Image.fromarray(np.ascontiguousarray(a[:, :, ::-1])), _TF["tf"])
    return np.ascontiguousarray(np.asarray(b)[:, :, ::-1])


def chup(hwnd):
    """Ảnh BGR kiểu cửa sổ Mac (32 dòng tiêu đề xám giả + game 800x600 / 1200x900), màu đổi về hồ sơ màn Mac.
    Cỡ khác: trả ảnh client nguyên (để báo lỗi)."""
    import numpy as np
    a = chup_client(hwnd)
    if a is None: return None
    a = chuan_mau(a)
    if (a.shape[1], a.shape[0]) not in ((1200, 900), (800, 600)): return a
    tieu_de = np.full((TIEU_DE, a.shape[1], 3), 236, np.uint8)
    return np.vstack([tieu_de, a])


# ---------- chuột ----------
def _lp(x, y): return (int(y) & 0xFFFF) << 16 | (int(x) & 0xFFFF)


def _xy(x, y):
    """Toạ độ kiểu Mac (1200x932) -> client Windows."""
    return int(round(x)), int(round(y)) - TIEU_DE


def _post(hwnd, msg, wp, lp): user32.PostMessageW(hwnd, msg, wp, lp)


_MOC = {}         # pid -> MocChuot
_MOC_LOCK = {}    # hwnd -> khoá (một cú bấm một lúc trên mỗi cửa sổ)


_KHOA = set()    # hwnd đang bị khoá chuột / phím thật (EnableWindow False)


def khoa_game(hwnd, khoa=True):
    """Khoá / mở cửa sổ game với chuột + bàn phím THẬT (EnableWindow). Lệnh ngầm của tool (PostMessage) vẫn tới game.
    Lý do (16/12/2026): chuột thật di trên game gửi WM_MOUSEMOVE thật xen giữa cú bấm của tool -> bấm lệch; gõ vào ô
    chat của game thì ô chat giữ bàn phím. Tắt: biến môi trường KHOA_GAME=0."""
    if khoa and os.environ.get("KHOA_GAME", "1") == "0": return
    if not con_song(hwnd): return
    user32.EnableWindow(hwnd, not khoa)
    (_KHOA.add if khoa else _KHOA.discard)(hwnd)


def _moc(hwnd):
    pid = _pid_cua(hwnd)
    if pid not in _MOC:
        from moc_chuot import MocChuot
        _MOC[pid] = MocChuot(pid)
        khoa_game(hwnd, True)
    return _MOC[pid]


def _tro(hwnd, cx, cy):
    """Đặt chuột ảo của game tại toạ độ client (cx, cy): GetCursorPos trong game trả điểm này + WM_MOUSEMOVE."""
    p = wintypes.POINT(int(cx), int(cy))
    with _theo_dpi(hwnd): user32.ClientToScreen(hwnd, ctypes.byref(p))
    _moc(hwnd).dat(p.x, p.y)
    if user32.IsWindowEnabled(hwnd): khoa_game(hwnd, True)   # tiến trình con thoát có thể đã mở khoá: khoá lại


def _khoa(hwnd):
    return _MOC_LOCK.setdefault(hwnd, threading.Lock())


RE = 0.2        # rê chuột trên nút chừng này giây trước khi nhấn
SAU_BAM = 0.12   # giữ chuột ảo thêm chừng này sau cú nhả: game xử lý cú bấm ở khung hình sau
_DO = {}         # hwnd -> chỗ đỗ con trỏ (client) do di() đặt; không có thì sau cú bấm trả chuột thật


def _cho_do_mac_dinh(hwnd):
    """Chỗ đỗ con trỏ game mặc định: dải tối trên cùng (client (500, 13) ở cửa sổ 800, như MOUSE_PARK của BOT 2000)."""
    w, h = _client(hwnd); k = w / 800.0
    return int(500 * k), int(13 * k)


def _tha(hwnd):
    """Hết cú bấm: con trỏ game về chỗ đỗ (di() đặt, không thì dải trên cùng), để chuột thật của người dùng không che
    hình tool đang đọc. Tool thoát thì atexit trả chuột thật (tha_het)."""
    p = _DO.get(hwnd) or _cho_do_mac_dinh(hwnd)
    _tro(hwnd, *p); _post(hwnd, WM_MOUSEMOVE, 0, _lp(*p))


def tha_het():
    """Trả chuột thật cho mọi cửa sổ game tiến trình này đã móc (gọi lúc thoát)."""
    for pid, m in list(_MOC.items()):
        try: m.tha()
        except Exception: pass
    for h in list(_KHOA): khoa_game(h, False)
    _DO.clear()


import atexit
atexit.register(tha_het)


def tha_pid(pid):
    """Trả chuột thật cho game PID từ tiến trình khác (vd app tắt bot bằng cách kill): ghi cờ tắt vào móc."""
    from moc_chuot import MocChuot
    h = tim_cua_so(pid)
    if h: user32.EnableWindow(h, True)     # mở khoá chuột / phím thật
    try: MocChuot(pid).tha(); return True
    except Exception: return False


def di(hwnd, x, y):
    """Đỗ con trỏ game ở (x, y): từ giờ GetCursorPos của game trả điểm này (con trỏ thật không đổi). tha_chuot() để trả lại."""
    cx, cy = _xy(x, y)
    with _khoa(hwnd):
        _DO[hwnd] = (cx, cy); _tro(hwnd, cx, cy); _post(hwnd, WM_MOUSEMOVE, 0, _lp(cx, cy)); time.sleep(0.03)
    return True


def tha_chuot(hwnd):
    """Trả chuột thật cho cửa sổ game + mở khoá chuột / phím thật (dùng lúc tắt tool)."""
    _DO.pop(hwnd, None)
    try: _moc(hwnd).tha()
    except Exception: pass
    khoa_game(hwnd, False)


def _nut(hwnd, x, y, down, up, mk, giu):
    cx, cy = _xy(x, y); lp = _lp(cx, cy)
    with _khoa(hwnd):
        try:
            _tro(hwnd, cx, cy)
            # rê chuột vài khung hình trước khi nhấn: nút của game chỉ nhận bấm khi đã "sáng" vì chuột đứng trên nó
            # (thử 16/12/2026: rê 0,04 s thì nút ĐĂNG NHẬP không ăn, rê 0,4 s thì ăn)
            for _ in range(4):
                _post(hwnd, WM_MOUSEMOVE, 0, lp); time.sleep(RE / 4)
            _post(hwnd, down, mk, lp); time.sleep(giu)
            _post(hwnd, WM_MOUSEMOVE, mk, lp)
            _post(hwnd, up, 0, lp); time.sleep(SAU_BAM)
        finally:
            _tha(hwnd)
    return True


def bam(hwnd, x, y, giu=0.06): return _nut(hwnd, x, y, WM_LBUTTONDOWN, WM_LBUTTONUP, MK_LBUTTON, giu)


def phai(hwnd, x, y, giu=0.06): return _nut(hwnd, x, y, WM_RBUTTONDOWN, WM_RBUTTONUP, MK_RBUTTON, giu)


def keo(hwnd, x1, y1, x2, y2, buoc=12, tong=0.45):
    a, b = _xy(x1, y1), _xy(x2, y2)
    with _khoa(hwnd):
        try:
            _tro(hwnd, *a)
            _post(hwnd, WM_MOUSEMOVE, 0, _lp(*a)); time.sleep(0.05)
            _post(hwnd, WM_LBUTTONDOWN, MK_LBUTTON, _lp(*a)); time.sleep(0.08)
            for i in range(1, buoc + 1):
                x = round(a[0] + (b[0] - a[0]) * i / buoc); y = round(a[1] + (b[1] - a[1]) * i / buoc)
                _tro(hwnd, x, y); _post(hwnd, WM_MOUSEMOVE, MK_LBUTTON, _lp(x, y)); time.sleep(tong / buoc)
            time.sleep(0.08)
            _post(hwnd, WM_LBUTTONUP, 0, _lp(*b)); time.sleep(SAU_BAM)
        finally:
            _tha(hwnd)
    return True


# ---------- phím ----------
def _lparam_phim(vk, nhan):
    sc = user32.MapVirtualKeyW(vk, 0) & 0xFF
    if vk == 37: sc = 0x4B
    elif vk == 38: sc = 0x48
    elif vk == 39: sc = 0x4D
    elif vk == 40: sc = 0x50
    lp = 1 | (sc << 16)
    if vk in EXT_VK: lp |= 1 << 24
    if not nhan: lp |= (1 << 30) | (1 << 31)
    return lp


def phim(hwnd, vk, nhan):
    """Gửi một lần nhấn hoặc nhả phím (mã VK Windows) vào cửa sổ game."""
    _post(hwnd, WM_KEYDOWN if nhan else WM_KEYUP, vk, _lparam_phim(vk, nhan))


def nhap_phim(hwnd, vk, giu=0.03):
    phim(hwnd, vk, True); time.sleep(giu); phim(hwnd, vk, False)


PHIM_BOT = [37, 38, 39, 40, 32, 65, 68, 83, 87, 116] + list(range(96, 106))   # mũi tên, Space, A D S W, F5, số phụ 0-9


def nha_phim_het(hwnd):
    """Gửi lệnh nhả mọi phím bot hay dùng (bot bị tắt ngang lúc đang giữ phím). Kèm nhấp nhanh mũi tên: SDL bỏ qua lệnh
    nhả khi nó tưởng phím đã nhả, nên nhấn + nhả cho chắc (bài học bản Mac)."""
    for vk in PHIM_BOT: phim(hwnd, vk, False)
    for vk in (37, 38, 39, 40): nhap_phim(hwnd, vk, 0.03)


def go_chu(hwnd, text, nghi=0.02):
    """Đưa chuỗi vào ô nhập đang chọn (WM_CHAR, không qua bộ gõ). SDL nhận qua SDL_TEXTINPUT."""
    for ch in text:
        _post(hwnd, WM_CHAR, ord(ch), 1); time.sleep(nghi)
    return True


# ---------- khoá file (thay fcntl) ----------
THU_MUC_TAM = os.path.join(os.environ.get("TEMP", "."), "sacnuoc")
os.makedirs(THU_MUC_TAM, exist_ok=True)


def tam(ten): return os.path.join(THU_MUC_TAM, ten)


def khoa_file(f, cho=True):
    """Khoá độc quyền file đã mở (giống fcntl.flock LOCK_EX [| LOCK_NB]). Trả True nếu khoá được."""
    import msvcrt
    f.seek(0)
    while True:
        try:
            msvcrt.locking(f.fileno(), msvcrt.LK_NBLCK, 1); return True
        except OSError:
            if not cho: return False
            time.sleep(0.05)


def mo_khoa(f):
    import msvcrt
    try: f.seek(0); msvcrt.locking(f.fileno(), msvcrt.LK_UNLCK, 1)
    except OSError: pass


# ---------- kiểm nhanh ----------
if __name__ == "__main__":
    import cv2
    if len(sys.argv) >= 3 and sys.argv[1] == "tha":   # trả chuột thật cho game PID (tool bị tắt ngang)
        print("đã trả chuột" if tha_pid(int(sys.argv[2])) else "không trả được")
    elif len(sys.argv) >= 2 and sys.argv[1] == "ds":
        for p, h, t in ds_game():
            print(p, hex(h), t, _client(h))
    elif len(sys.argv) >= 4 and sys.argv[1] == "chup":
        h = tim_cua_so(int(sys.argv[2])); t = time.perf_counter(); a = chup(h)
        print("cỡ", None if a is None else a.shape, f"{(time.perf_counter() - t) * 1000:.0f} ms")
        if a is not None: cv2.imwrite(sys.argv[3], a)
    else:
        print(__doc__)
