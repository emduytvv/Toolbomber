"""Chọn map Đấu loại 2 cho BOT 800, xếp lại cây CHỌN BẢN ĐỒ trước (SANH.md, mục chọn map).

    .venv/bin/python treo/ban_do.py PID          # ở sảnh: tạo phòng Đấu trường + thêm máy; rồi chọn Đấu loại 2
    .venv/bin/python treo/ban_do.py debug ANH.png  # nhìn ảnh bảng CHỌN BẢN ĐỒ: nhóm nào đang mở (không bấm)

Vì sao: mở bảng CHỌN BẢN ĐỒ thì chỉ nhóm của map chọn lần trước là mở sẵn. Macro BOT 800 (tool cũ, không sửa được) bấm
Đấu loại 2 theo toạ độ cố định, chỉ đúng khi nhóm Đấu loại mở và các nhóm khác thu. Vừa treo BOT 2000 (nhóm Sự kiện mở)
thì lần đầu macro chọn nhầm Sự kiện 2 (thấy 15/12/2026). Chọn Đấu loại 2 một lần ở đây thì các lần sau macro chạy đúng.
"""
import sys, os, time
_GOC = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))  # thư mục chứa BomberTool + SacNuocAutoClick
_TMP = __import__("tempfile").gettempdir()  # thay /tmp của Mac
import cv2, numpy as np
sys.path.insert(0, os.path.join(_GOC, "SacNuocAutoClick"))
import macro as M
sys.path.insert(0, os.path.join(_GOC, "BomberTool/dylib"))
import chuot  # chuột phải (đá máy)
import cua_so    # chụp / bấm ở cả cửa sổ 800x632 và 1200x932 (15/12/2026): ảnh thu về 800, toạ độ nhân 1,5

D = os.path.dirname(os.path.abspath(__file__))
B2K = os.path.join(os.path.dirname(D), "bot2000")
M._mau.update(np.load(os.path.join(_GOC, "SacNuocAutoClick/tao_phong_mau.npz")))
import chon_map   # chọn map bằng chữ (Windows, game 3.1.1)
SK2 = [cv2.imread(f"{B2K}/mau_sukien2.png", 0), cv2.imread(f"{B2K}/mau_sukien2_b.png", 0)]  # chữ dòng "Sự kiện 2"
NHOM_SK = cv2.imread(f"{B2K}/mau_nhom_sukien.png", 0)  # chữ nhóm "Sự kiện (5)"
CUON, DL2, XAC_NHAN, HUY, CHON_BAN_DO = (637, 460), (398, 384), (340, 547), (457, 547), (706, 484)
O_TRONG = (75, 318)
SLOT_X = (75, 181, 287, 395)  # 4 ô hàng dưới (ô máy)
LV_CK = cv2.imread(f"{B2K}/mau_level_cuc_kho.png")  # biểu tượng LEVEL Cực khó trên ô máy đầu (phòng của BOT 2000)


def log(*a): print(time.strftime("%H:%M:%S"), "[bản đồ]", *a, flush=True)


LON = False  # BanDo.anh() đặt: ảnh vừa chụp thu từ cửa sổ 1200x932 (mỗi tiến trình 1 tab; các hàm bên dưới chỉ nhận ảnh). Chưa thử ở 1200


def khop(a, key, pts, th=10, lon=None):
    """Vùng 24×24 quanh từng điểm khớp mẫu key_<j> của tao_phong_mau.npz (mẫu của macro.py); ảnh nguồn 1200: thêm tương quan."""
    if a is None or a.shape[:2] != (632, 800): return False
    return cua_so.khop_diem(a, M._mau, key, pts, LON if lon is None else lon, th)


def tim_chu(a, Ts, th=0.9):
    """Tìm mẫu chữ (mặt nạ chữ sáng) trong khung danh sách bản đồ -> (x, y) giữa dòng hoặc None."""
    m = ((a[205:510, 325:630, 2] > 200) & (a[205:510, 325:630, 1] > 170)).astype(np.uint8) * 255
    for T in (Ts if isinstance(Ts, list) else [Ts]):
        r = cv2.matchTemplate(m, T, cv2.TM_CCOEFF_NORMED)
        y, x = np.unravel_index(r.argmax(), r.shape)
        if r[y, x] > th: return int(x) + 325, int(y) + 205 + T.shape[0] // 2
    return None


def bang_mo(a, lon=None):   # tiêu đề CHỌN BẢN ĐỒ: mẫu game 3.1.1 (chon_map) hoặc mẫu cũ b5
    return (a is not None and a.shape[:2] == (632, 800) and chon_map.bang_mo(a)) or khop(a, "b5", M.REMAKE[5][2][:1], lon=lon)
def dl2_dung_cho(a): return khop(a, "b6", M.REMAKE[6][2])         # cuộn cuối, chỉ nhóm Đấu loại mở (như macro cần)
def dl2_sang(a): return khop(a, "b7", M.REMAKE[7][2])             # dòng Đấu loại 2 đang chọn
def dl_thu(a): return khop(a, "dl", M.DL_PTS, 4)                  # nhóm Đấu loại đang thu (đã cuộn cuối)
def sk_mo(a): return a is not None and tim_chu(a, SK2) is not None  # thấy dòng Sự kiện 2 = nhóm Sự kiện đang mở
def co_may(a): return khop(a, "b4", M.BOT_PTS)                    # phòng chờ đã có máy ở ô đầu hàng dưới
def cuc_kho(a): return a is not None and float(cv2.matchTemplate(a[318:356, 82:121], LV_CK, cv2.TM_CCOEFF_NORMED).max()) > 0.9
def o_co_may(a): return [x for x in SLOT_X if float(a[285:360, x - 40:x + 40].std()) > 70]  # ô trống ~62,8, có máy >= 76


class BanDo:
    def __init__(self, pid):
        self.pid = pid; self.wid = M.find_wid(pid); self.cmd = M.cmd_file(pid)
        if not self.wid or not self.cmd: raise RuntimeError("không thấy cửa sổ game / game mở ngoài tool")
        if os.path.exists(f"{_TMP}/sacnuoc_autoclick_{pid}"): M.ONCE.add(self.cmd)
        self.cs = cua_so.CuaSo(self.wid, self.cmd, M.click, pid)

    def anh(self):
        global LON
        a = self.cs.chup(); LON = self.cs.lon; return a
    def bam(self, x, y): self.cs.bam(x, y)
    def o_phong(self):
        r = M.grab(self.wid); return r is not None and M.in_room(r)

    def cho(self, dk, gioi_han):
        end = time.perf_counter() + gioi_han
        while time.perf_counter() < end:
            a = self.anh()
            if a is not None and dk(a): return a
            time.sleep(0.05)
        return None

    def buoc(self, i):
        """Bước i của M.REMAKE (tạo phòng): chờ màn khớp mẫu rồi bấm; 1,5 s chưa sang màn kế thì bấm lại."""
        if self.cho(lambda a: khop(a, f"b{i}", M.REMAKE[i][2]), 6) is None:
            raise RuntimeError(f"không thấy màn '{M.REMAKE[i][0]}'")
        self.bam(*M.REMAKE[i][1])

    def vao_phong(self):
        """Ở sảnh thì tạo phòng Đấu trường (như macro). Bảng CHỌN BẢN ĐỒ đang mở thì để nguyên."""
        a = self.anh()
        if bang_mo(a): return
        if not self.o_phong():
            log("đang ở sảnh: tạo phòng Đấu trường")
            for i in (0, 1, 2): self.buoc(i)
            if self.cho(lambda a: self.o_phong(), 6) is None: raise RuntimeError("tạo phòng xong mà chưa vào phòng chờ")
            time.sleep(0.5)

    def sua_may(self):
        """Phòng chờ phải có đúng 1 máy Thường ở ô đầu. Gọi sau khi đóng bảng CHỌN BẢN ĐỒ (bảng che ô máy)."""
        time.sleep(0.3)
        # phòng cũ của BOT 2000: máy Cực khó (BOT 800 cần Thường) / máy thừa -> đá hết rồi thêm 1 máy mới (mặc định Thường)
        a = self.anh(); x_may = o_co_may(a)
        if x_may and (cuc_kho(a) or len(x_may) > 1 or x_may[0] != SLOT_X[0]):
            log(f"phòng có máy {'Cực khó' if cuc_kho(a) else 'thừa'} (ô {x_may}): đá ra rồi thêm máy Thường")
            self.da_may(x_may)
        if not co_may(self.anh()):
            log("phòng chưa có máy: bấm ô trống")
            self.bam(*O_TRONG)
            if self.cho(co_may, 5) is None: raise PhongSai("bấm ô trống mà chưa có máy (phòng thường / ô bị khoá?)")

    def da_may(self, xs):
        """Chuột phải ô máy -> "Đá người chơi" (+64 px) -> ĐỒNG Ý (340, 427). Cần dylib BomberTool (chuột phải)."""
        if not chuot.co_phai(self.pid): raise RuntimeError("dylib không bấm chuột phải được (mở game bằng dylib/mo_game.sh)")
        for x in xs:
            # Windows / game 3.1.1: menu chuột phải và bảng hỏi hiện chậm hơn (mờ dần vào) -> chờ lâu hơn bản Mac (0,3 / 2 s)
            self.cs.phai(x, 318); time.sleep(0.6); self.bam(x + 64, 318)
            if self.cho(lambda a: khop(a, "dy", M.CONFIRM_PTS), 5) is not None: time.sleep(0.3); self.bam(*M.CONFIRM_XY)
            time.sleep(1.0)
        con = o_co_may(self.anh())
        if con: raise RuntimeError(f"đá máy chưa hết (còn ô {con})")

    def chon(self):
        self.vao_phong()
        if not bang_mo(self.anh()):
            self.bam(*CHON_BAN_DO)
            if self.cho(bang_mo, 5) is None: raise RuntimeError("bấm CHỌN BẢN ĐỒ mà không thấy bảng")
        # Windows / game 3.1.1: tìm dòng "Đấu loại 2" bằng chữ (SacNuocAutoClick/chon_map.py), không bấm mù theo toạ độ
        if not chon_map.chon(self.anh, self.bam, "dl2", log=log): raise RuntimeError("không chọn được Đấu loại 2")
        if self.cho(lambda a: not bang_mo(a) and self.o_phong(), 5) is None: raise RuntimeError("XÁC NHẬN mà chưa về phòng chờ")
        log("đã chọn Đấu loại 2")
        self.sua_may(); return True


class PhongSai(RuntimeError):
    """Phòng không thêm được máy: không phải phòng Đấu trường (vd phòng thường tạo tay) -> ra sảnh, tạo lại."""


def chon_dau_loai2(pid):
    """True nếu phòng chờ đã chọn Đấu loại 2 (và có máy). Lỗi thì đóng bảng (HỦY) và trả False.
    Phòng không thêm được máy (phòng thường): bấm "←" ra sảnh rồi tạo lại phòng Đấu trường 1 lần (16/12/2026)."""
    try:
        try:
            return BanDo(pid).chon()
        except PhongSai as e:
            log(f"{e} -> ra sảnh, tạo lại phòng Đấu trường")
            b = BanDo(pid); b.bam(116, 615)   # "←": phòng chờ -> sảnh
            if b.cho(lambda a: not b.o_phong() and khop(a, "b0", M.REMAKE[0][2]), 8) is None:
                raise RuntimeError("bấm ← mà chưa về sảnh")
            return BanDo(pid).chon()
    except RuntimeError as e:
        log(f"DỪNG: {e}")
        try:
            b = BanDo(pid)
            if bang_mo(b.anh()): b.bam(*HUY)
            f = f"{_TMP}/sacnuoc_ban_do_{pid}_{time.strftime('%H%M%S')}.png"; cv2.imwrite(f, b.anh()); log(f"ảnh: {f}")
        except Exception: pass
        return False


def debug(f):
    global LON
    a, lon = cua_so.sang_800(cv2.imread(f)); LON = bool(lon)
    print("phòng: ô có máy", o_co_may(a), "| máy đầu Cực khó:", cuc_kho(a))
    print("bảng mở:", bang_mo(a), "| Sự kiện mở:", sk_mo(a), "| Đấu loại thu:", dl_thu(a),
          "| Đấu loại 2 đúng chỗ macro:", dl2_dung_cho(a), "| Đấu loại 2 sáng:", dl2_sang(a))


if __name__ == "__main__":
    if len(sys.argv) < 2: print(__doc__); sys.exit(2)
    if sys.argv[1] == "debug": debug(sys.argv[2]); sys.exit(0)
    sys.exit(0 if chon_dau_loai2(int(sys.argv[1])) else 1)
