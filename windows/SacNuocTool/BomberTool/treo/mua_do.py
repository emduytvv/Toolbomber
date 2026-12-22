"""Tự mua đồ trong shop (SIÊU THỊ → ĐẶC BIỆT → Vật phẩm) cho kiểu treo: chỉ lúc bật tool, mua bằng VÀNG:
BOT 2000: món "có N" < 500 thì mua 1 × 999; BOT 800: món < 1000 thì mua 2 × 999; Dark Hero: món < 30 thì mua 1 × 99
(QUY_TAC).

    .venv/bin/python treo/mua_do.py PID bot2000|bot800|darkhero # đọc số + mua món thiếu
    .venv/bin/python treo/mua_do.py PID KIEU --nguong 999 --so-mua 999   # đè quy tắc cho riêng nick (món < 999 → 1 × 999)
    .venv/bin/python treo/mua_do.py PID KIEU --thu              # chỉ mở shop, đọc "có N", in ra; không mua
    .venv/bin/python treo/mua_do.py PID KIEU --thu-bang         # như --thu, thêm: mở bảng mua từng món, gõ 999 / 99,
                                                                    # kiểm Vàng / Tổng rồi bấm HỦY (không mua)
    .venv/bin/python treo/mua_do.py debug ANH.png               # đọc 10 ô của ảnh shop chụp sẵn (không bấm gì)

Chỉ trả bằng vàng (kiểm nút Vàng đang chọn + dòng "Tổng: … vàng"), không bao giờ bấm Tặng / Xu / XÓA, không mua trang 05.
Gặp gì lạ (bảng lạ, không đủ vàng, số không tăng) thì DỪNG, lưu ảnh vào /tmp/sacnuoc_mua_do/, không đoán bấm.
Toạ độ, cách đọc số: SHOP.md (cửa sổ 800×632). Mẫu ảnh: treo/mau/shop/.
Cửa sổ 1200×932 (15/12/2026): chụp thu về 800×632 và bấm nhân toạ độ 1,5 qua dylib/cua_so.py (Shop.cs); mẫu / ngưỡng chưa
đo lại ở 1200 (xem SHOP.md mục 1200).
"""
import sys, os, time, subprocess
_GOC = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))  # thư mục chứa BomberTool + SacNuocAutoClick
_TMP = __import__("tempfile").gettempdir()  # thay /tmp của Mac
import cv2, numpy as np
sys.path.insert(0, os.path.join(_GOC, "SacNuocAutoClick"))
sys.path.insert(0, os.path.join(_GOC, "BomberTool/dylib"))
import macro as M
import cua_so

D = os.path.dirname(os.path.abspath(__file__))
MD = f"{D}/mau/shop"
ANH_LOI = _TMP + "/sacnuoc_mua_do"
M._mau.update(np.load(os.path.join(_GOC, "SacNuocAutoClick/tao_phong_mau.npz")))

KIEU = {"bot2000": ["bong_dieu_khien", "dinh", "khien_tu_dong_doi", "khien_tu_dong", "khien", "khien_plus"],
        "bot800": ["khoan", "lo_xo", "dinh", "nhan_sam", "khien_tu_dong"],   # + Khiên tự động (bị động, ô góc; 16/12/2026)
        # Dark Hero (15/12/2026): 8 ô số + 2 món AUTO ở ô góc; xếp theo trang shop cho đỡ lật trang
        "darkhero": ["kim", "khien_plus", "khien", "khien_tu_dong_doi", "nhan_sam", "dinh", "khien_tu_dong",
                     "khien_doi", "radar", "bong_dieu_khien"]}
TEN = {"bong_dieu_khien": "Bóng điều khiển", "dinh": "Đinh bẫy", "khien_tu_dong_doi": "Khiên tự động đôi",
       "khien_tu_dong": "Khiên tự động", "khien": "Khiên", "khien_plus": "Khiên Plus", "lo_xo": "Lò xo",
       "khoan": "Khoan", "nhan_sam": "Nhân sâm", "radar": "Radar", "kim_plus": "Kim Plus", "kim": "Kim", "khien_doi": "Khiên đội"}
# món -> (trang 1–4, hàng 1–5, cột 0 trái / 1 phải, giá vàng) theo SHOP.md 15/12/2026; lệch thì tool tự dò cả 4 trang
# Bản 3.1.1 (Windows, đo 16/12/2026, mẫu cắt lại bằng treo/cat_mau_shop.py): thứ tự món đổi so với 2.9.6
VI_TRI = {"lo_xo": (2, 1, 1, 18), "khien_plus": (2, 4, 1, 96), "khien": (2, 5, 0, 50), "khien_tu_dong_doi": (3, 1, 0, 96),
          "nhan_sam": (3, 1, 1, 50), "dinh": (3, 4, 0, 15), "khien_tu_dong": (3, 5, 0, 96), "khoan": (4, 1, 1, 25),
          "bong_dieu_khien": (4, 2, 1, 48), "kim_plus": (2, 4, 0, 36), "kim": (2, 1, 0, 24), "khien_doi": (3, 5, 1, 120), "radar": (4, 2, 0, 25)}
# kiểu treo -> (ngưỡng, số lần mua, số cái mỗi lần mua). Người dùng chốt 15/12/2026, chỉ kiểm lúc bật tool:
# BOT 2000: món < 500 thì mua 1 × 999; Dark Hero: món < 30 thì mua 1 × 99
# BOT 800: người dùng đổi 16/12/2026 (bản Windows): món < 1000 thì mua 2 × 999 (trước: < 5000 thì 7 × 999)
QUY_TAC = {"bot2000": (500, 1, 999), "bot800": (1000, 2, 999), "darkhero": (30, 1, 99)}

SIEU_THI, VAT_PHAM, VE, DAC_BIET = (176, 615), (100, 122), (116, 615), (45, 86)
TRANG = {1: (185, 570), 2: (220, 570), 3: (254, 570), 4: (288, 570)}  # trang 05 = đồ premium: không vào
XS, YS = (225, 453), (220, 300, 380, 460, 540)  # nút MUA: cột trái / phải, hàng 1–5
O_SO, NUT_VANG, XAC_NHAN, HUY = (387, 343), (460, 289), (340, 427), (456, 427)

_r = lambda f: cv2.imread(f"{MD}/{f}.png")
MAU = {k: _r(k) for k in ("kho_do", "vat_pham", "bang_mua", "tieu_de", "o_so_999", "o_so_99", "tong_vang")}
VAT_PHAM_TRAI = MAU["vat_pham"][:, :30].copy()
MAU_MON = {m: (_r(f"{m}__anh"), _r(f"{m}__ten")) for m in VI_TRI}
SO = {k: v.astype(bool) for k, v in np.load(f"{MD}/so.npz").items()}  # chữ số 0–9 + "c", "o" (chữ "có"), 8 hàng × rộng


def log(*a): print(time.strftime("%H:%M:%S"), "[mua đồ]", *a, flush=True)


def khop(a, t, x, y, le=4):
    """Điểm khớp mẫu t ở góc (x, y), cho lệch ±le px."""
    h, w = t.shape[:2]
    r = a[max(0, y - le):y + h + le, max(0, x - le):x + w + le]
    return float(cv2.matchTemplate(r, t, cv2.TM_CCOEFF_NORMED).max())


# ---------- đọc chữ số "có N" (chữ vàng nhỏ ngay trái nút MUA) ----------

def _chu(a, X, Y):
    """Tách các chữ trong dải chữ "có N" của ô có nút MUA ở (X, Y): [(cột, mặt nạ 8×w)]."""
    r = a[Y - 2:Y + 6, X - 90:X - 18].astype(int)
    m = (r[..., 2] > 150) & (r[..., 1] > 140)  # chữ vàng nhạt trên nền xanh
    cols = m.any(0); out = []; i = 0
    while i < len(cols):
        if cols[i]:
            j = i
            while j < len(cols) and cols[j]: j += 1
            out.append((i, m[:, i:j])); i = j
        else: i += 1
    return out


def _nhan(g):
    """Mặt nạ 1 chữ -> ký tự (0–9, c, o) hoặc None. Phông chữ điểm ảnh cố định: khớp gần như tuyệt đối."""
    best, bk = 99, None
    for k, t in SO.items():
        W = max(g.shape[1], t.shape[1])
        for dx in range(W - g.shape[1] + 1):
            for tx in range(W - t.shape[1] + 1):
                A = np.zeros((8, W), bool); B = np.zeros((8, W), bool)
                A[:, dx:dx + g.shape[1]] = g; B[:, tx:tx + t.shape[1]] = t
                s = int((A != B).sum())
                if s < best: best, bk = s, k
    return bk if best <= 2 else None


def _tach(m, sau=0):
    """Khối chữ -> danh sách ký tự. Phông 3.1.1 (Windows 16/12/2026): 2 chữ sát nhau (vd "44") dính thành 1 khối không
    có cột trống -> thử cắt khối ở mọi chỗ thành chữ nhận được + phần còn lại (tối đa 3 chữ một khối)."""
    k = _nhan(m)
    if k is not None: return [k]
    if sau >= 2 or m.shape[1] < 6: return [None]
    for x in range(3, m.shape[1] - 2):
        trai = _nhan(m[:, :x])
        if trai is None: continue
        phai = _tach(m[:, x:] if m[:, x].any() else m[:, x + 1:], sau + 1)
        if None not in phai: return [trai] + phai
    return [None]


# Game 3.1.4 (18/12/2026) đổi cách vẽ chữ: nét mờ, đổi theo vị trí lẻ, tụt xuống 1 px -> mẫu so.npz (3.1.1) không đọc được.
# Đọc kiểu mới: so ảnh xám từng chữ với nhiều mẫu cắt từ ảnh thật 3.1.4 (so_314.npz, khoá "<chữ>_<số thứ tự>").
SO314 = {k: v for k, v in np.load(f"{MD}/so_314.npz").items()} if os.path.exists(f"{MD}/so_314.npz") else {}


def _chu314(a, X, Y, x0=-90, x1=-18):
    """[(cột, ảnh xám 7×w 0..1)] các chữ trong dải "có N" (7 hàng từ Y)."""
    r = a[Y:Y + 7, X + x0:X + x1].astype(np.float32)
    v = np.clip((np.minimum(r[..., 2], r[..., 1]) - 90) / 130, 0, 1)
    m = ((r[..., 2] > 150) & (r[..., 1] > 140)).any(0); out = []; i = 0
    while i < len(m):
        if not m[i]: i += 1; continue
        j = i
        while j < len(m) and m[j]: j += 1
        out.append((i, v[:, i:j])); i = j
    return out


def _nhan314(g, bo=()):
    """Ảnh xám 1 chữ -> ký tự, hoặc None nếu không đủ giống / lẫn giữa 2 chữ. bo: khoá mẫu bỏ qua (để kiểm chéo)."""
    d = {}
    for k, t in SO314.items():
        if k in bo: continue
        W = max(g.shape[1], t.shape[1]) + 1
        for dx in range(W - g.shape[1] + 1):
            A = np.zeros((7, W), np.float32); A[:, dx:dx + g.shape[1]] = g
            for tx in range(W - t.shape[1] + 1):
                B = np.zeros((7, W), np.float32); B[:, tx:tx + t.shape[1]] = t
                e = float(np.abs(A - B).sum())
                if e < d.get(k[0], 99): d[k[0]] = e
    x = sorted((e, c) for c, e in d.items())
    return x[0][1] if x and x[0][0] < 7.5 and (len(x) < 2 or x[1][0] - x[0][0] > 0.8) else None


def doc_co_314(a, X, Y, bo=()):
    """Như doc_co, cho chữ kiểu 3.1.4."""
    g = _chu314(a, X, Y)
    nh = [_nhan314(m, bo) for _, m in g]
    for i in range(len(nh) - 2, -1, -1):
        if nh[i] == "c" and nh[i + 1] == "o":
            so = nh[i + 2:]
            return int("".join(so)) if so and all(c is not None and c.isdigit() for c in so) else None
    return 0 if not any(c >= 40 for c, _ in g) else None


def doc_co(a, X, Y):
    """Số "có N" của ô (X, Y): int; 0 nếu chưa có món; None nếu đọc không ra. Thử chữ kiểu 3.1.4 trước, rồi kiểu cũ."""
    n = doc_co_314(a, X, Y) if SO314 else None
    return n if n is not None else doc_co_cu(a, X, Y)


def doc_co_cu(a, X, Y):
    """Số "có N", chữ kiểu 3.1.1 (so.npz)."""
    g = _chu(a, X, Y)
    nh = [c for _, m in g for c in _tach(m)]
    for i in range(len(nh) - 2, -1, -1):
        if nh[i] == "c" and nh[i + 1] == "o":
            so = nh[i + 2:]
            if so and all(s is not None and s.isdigit() for s in so): return int("".join(so))
            return None
    # không thấy "có": phần bên phải (chỗ của "có N") phải trống thì mới là 0
    return 0 if not any(c >= 40 for c, _ in g) else None


# ---------- số vàng (đèn 7 đoạn xanh lá) ----------
CHU_VANG = (642, 652, 666, 676, 686, 700, 710, 720, 734, 744, 754)  # cột trái mỗi chữ số, đoạn trên ở y 250
DOAN = {"a": (4, 250), "b": (8, 253), "c": (8, 259), "d": (4, 262), "e": (0, 259), "f": (0, 253), "g": (4, 256)}
SO7 = {"abcdef": 0, "bc": 1, "abdeg": 2, "abcdg": 3, "bcfg": 4, "acdfg": 5, "acdefg": 6, "abc": 7, "abcdefg": 8,
       "abcdfg": 9}


def doc_vang(a):
    """Số vàng đang có (int) hoặc None."""
    s = ""
    for x0 in CHU_VANG:
        on = ""
        for k, (dx, y) in DOAN.items():
            r = a[y - 1:y + 2, x0 + dx - 1:x0 + dx + 2].astype(int)
            if ((r[..., 1] > 170) & (r[..., 0] < 150)).any(): on += k
        if not on: s += "_" ; continue
        if on not in SO7: return None
        s += str(SO7[on])
    s = s.lstrip("_")
    return int(s) if s and "_" not in s else None


# ---------- màn ----------

class Shop:
    def __init__(self, pid, thu):
        self.pid, self.thu = pid, thu
        self.wid, self.cmd = M.find_wid(pid), M.cmd_file(pid)
        if not self.wid or not self.cmd: raise SystemExit(log(f"PID {pid}: không thấy cửa sổ / game mở ngoài tool (không bấm được)") or 1)
        if os.path.exists(f"{_TMP}/sacnuoc_autoclick_{pid}"): M.ONCE.add(self.cmd)
        self.ks = None; self.trang = None; self.so_mua = 999
        self.cs = cua_so.CuaSo(self.wid, self.cmd, M.click, pid)   # chụp về 800×632, bấm theo toạ độ 800 (cả cửa sổ 1200×932)

    def anh(self):
        for _ in range(20):
            a = self.cs.chup()   # cửa sổ 1200×932 thu về 800×632
            if a is not None and a.shape[:2] == (632, 800): return a
            time.sleep(0.2)
        raise SystemExit(log("không chụp được cửa sổ 800×632 / 1200×932 (thu nhỏ? đổi cỡ?)") or 1)

    def bam(self, x, y): self.cs.bam(x, y)

    def luu(self, ten, a=None):
        os.makedirs(ANH_LOI, exist_ok=True)
        f = f"{ANH_LOI}/{time.strftime('%H%M%S')}_{self.pid}_{ten}.png"
        cv2.imwrite(f, self.anh() if a is None else a); return f

    def dung(self, ly_do, a=None):
        f = self.luu("loi", a); log(f"DỪNG: {ly_do} (ảnh: {f})"); raise RuntimeError(ly_do)

    def phim(self, code):
        if self.ks is None:
            self.ks = M.KeyStream()
        w = lambda d: (self.ks.stdin.write(f"{self.pid} {code} {d}\n"), self.ks.stdin.flush())
        w(1); time.sleep(0.12); w(0); time.sleep(0.2)

    def dong(self):
        if self.ks: self.ks.stdin.close(); self.ks.wait()

    # nhận màn
    def trong_shop(self, a): return khop(a, MAU["kho_do"], 655, 340) > 0.9
    # chỉ so 30 cột trái của nút "Vật phẩm": con trỏ game đứng ở chỗ vừa bấm (100, 122) che nửa phải (maingx 15/12)
    def o_vat_pham(self, a): return self.trong_shop(a) and khop(a, VAT_PHAM_TRAI, 66, 112) > 0.9
    def co_bang_mua(self, a): return khop(a, MAU["bang_mua"], 288, 333) > 0.9
    def co_bang(self, a): return khop(a, MAU["tieu_de"], 260, 228) > 0.85   # BẢNG THÔNG BÁO (mua hoặc báo lỗi)

    def man_ngoai(self, a):
        """sanh / phong / None (màn ngoài shop)."""
        if cua_so.la_b0(a, M._mau, self.cs.lon): return "sanh"   # cửa sổ 1200: độ lệch ~14 > 10, thêm tương quan
        b = M.grab(self.wid)
        return "phong" if b is not None and M.in_room(b) else None

    def cho(self, dk, gioi_han=5.0):
        end = time.perf_counter() + gioi_han
        while True:
            a = self.anh()
            if dk(a): return a
            if time.perf_counter() > end: return None
            time.sleep(0.08)

    def trang_dang_mo(self, a):
        s = [int((a[563:578, x - 12:x + 12].min(2) > 220).sum()) for x, _ in TRANG.values()]
        return 1 + int(np.argmax(s)) if max(s) > 60 else None

    def lat(self, n):
        """Bấm số trang n (bấm cả khi đang ở trang n: để dời con trỏ game khỏi lưới, tắt chú thích che chữ).
        Game vẽ chậm: chờ trang đổi đúng rồi vùng lưới đứng yên 2 khung mới đọc."""
        vung = lambda a: a[160:555, 30:480].astype(np.int16)
        # thông báo "Đã mua …" (~3 s) che nút trang 03–05: chờ thấy lại số trang đang mở rồi mới bấm
        a0 = self.cho(lambda a: self.trang_dang_mo(a) is not None, 6)
        if a0 is None: a0 = self.anh()
        doi = self.trang_dang_mo(a0) == n; truoc = vung(a0)
        self.bam(*TRANG[n]); bam_luc = time.perf_counter()
        end = time.perf_counter() + 8.0; cu = None; on = 0
        while time.perf_counter() < end:
            time.sleep(0.08); a = self.anh()
            if self.trang_dang_mo(a) != n:
                cu = None; on = 0
                # cú bấm số trang có lúc bị nuốt (BLUEE 15/12 05:37: vẫn ở trang 03 sau 8 s): 2,5 s chưa đổi thì bấm lại
                if time.perf_counter() - bam_luc > 2.5: log(f"  trang {n} chưa mở, bấm lại"); self.bam(*TRANG[n]); bam_luc = time.perf_counter()
                continue
            v = vung(a)
            if not doi:  # sang trang khác: lưới phải đổi khác lúc trước khi bấm đã
                doi = float(np.abs(v - truoc).mean()) > 3
                if not doi: continue
            if cu is not None and float(np.abs(v - cu).mean()) < 0.5:
                on += 1
                if on >= 2: self.trang = n; return a
            else: on = 0
            cu = v
        self.dung(f"lật sang trang {n} không được")

    def mo(self):
        a = self.anh()
        if not self.trong_shop(a):
            m = self.man_ngoai(a)
            if m is None: self.dung("không ở sảnh / phòng chờ / shop (đang trong trận?)", a)
            self.man_dau = m
            if m == "phong": log("đang ở phòng chờ: mua được nhưng sau khi thoát shop sẽ kiểm lại phòng (từng thấy cú bấm lọt xuống phòng)")
            self.phong_truoc = a
            self.bam(*SIEU_THI)
            if self.cho(self.trong_shop, 8) is None: self.dung("bấm SIÊU THỊ mà không thấy shop")
        else: self.man_dau = None
        a = self.anh()
        if not self.o_vat_pham(a):
            # shop nhớ thẻ mở lần trước (thấy 15/12: mở ra ở NHÂN VẬT → Thú cưng, chỗ (100, 122) thành "Thú cưng"):
            # bấm thẻ ĐẶC BIỆT trước (khi chưa chọn thẻ hẹp, x ~42; đang chọn thì rộng: (45, 86) trúng cả 2)
            self.bam(*DAC_BIET); time.sleep(0.6)
            self.bam(*VAT_PHAM)
            if self.cho(self.o_vat_pham, 5) is None: self.dung("không mở được thẻ Vật phẩm")
        log("đã mở shop → Vật phẩm")

    def thoat(self):
        a = self.anh()
        if self.co_bang(a): self.dung("còn bảng thông báo đang mở, không tự thoát shop", a)
        self.bam(*VE)
        a = self.cho(lambda a: not self.trong_shop(a), 6)
        if a is None: self.dung("bấm ← mà chưa thoát shop")
        time.sleep(0.5); a = self.anh(); m = self.man_ngoai(a)
        log(f"đã thoát shop, màn: {m}")
        if self.man_dau and m != self.man_dau:
            f = self.luu("sau_shop", a); log(f"CHÚ Ý: trước khi mở shop ở {self.man_dau}, giờ là {m}: kiểm lại (ảnh {f})")
        elif m == "phong":
            p = self.phong_truoc[60:330, 20:520].astype(np.int16)
            if float(np.abs(a[60:330, 20:520].astype(np.int16) - p).mean()) > 6:
                f = self.luu("phong_sau_shop", a)
                log(f"CHÚ Ý: phòng chờ khác lúc trước khi mở shop (có thể thêm / bớt máy): kiểm lại (ảnh {f})")

    # ô hàng
    def mon_o(self, a, X, Y):
        """Tên món ở ô có nút MUA (X, Y) hoặc None: khớp cả biểu tượng lẫn tên."""
        for m, (t_anh, t_ten) in MAU_MON.items():
            if khop(a, t_anh, X - 173, Y - 45) > 0.9 and khop(a, t_ten, X - 117, Y - 54, 3) > 0.9: return m
        return None

    def tim(self, mon):
        """Lật tới trang của món, trả (X, Y, ảnh). Không ở chỗ ghi trong SHOP.md thì dò cả 4 trang."""
        tr, h, c, _ = VI_TRI[mon]
        thu_tu = [tr] + [t for t in TRANG if t != tr]
        for t in thu_tu:
            a = self.lat(t)
            if t == tr and self.mon_o(a, XS[c], YS[h - 1]) == mon: return XS[c], YS[h - 1], a
            for Y in YS:
                for X in XS:
                    if self.mon_o(a, X, Y) == mon:
                        log(f"  {TEN[mon]} không ở chỗ cũ, thấy ở trang {t} (MUA {X},{Y}): sửa SHOP.md / VI_TRI")
                        return X, Y, a
        return None

    def doc(self, X, Y):
        """Đọc "có N" 2 khung liền khớp nhau."""
        v = None
        for _ in range(10):
            n = doc_co(self.anh(), X, Y)
            if n is not None and n == v: return n
            v = n; time.sleep(0.1)
        return None

    def mua_1(self, mon, X, Y, co_truoc):
        """Mua self.so_mua cái (999 / 99) bằng vàng. Trả số "có" mới. Lạ thì dừng (RuntimeError)."""
        gia, SO_MUA = VI_TRI[mon][3], self.so_mua
        a = self.anh(); vang = doc_vang(a)
        if vang is None: self.dung("không đọc được số vàng", a)
        if vang < gia * SO_MUA: raise ThieuVang(f"không đủ vàng ({vang:,} < {gia * SO_MUA:,})")
        self.bam(X, Y)
        a = self.cho(self.co_bang_mua, 4)
        if a is None: self.dung("bấm MUA mà không thấy bảng mua")
        time.sleep(0.2); a = self.anh()
        # bảng mua đúng món: so tên món trong bảng (biểu tượng trong bảng bị thu nhỏ tuỳ món, không so được)
        if ten_bang(a) != mon:
            self.bam(*HUY); self.dung(f"bảng mua không phải {TEN[mon]} (đọc ra {ten_bang(a)}) → đã HỦY", a)
        vang_chon = lambda a: (int(((a[283:297, 437:484, 2] > 200) & (a[283:297, 437:484, 1] > 180) & (a[283:297, 437:484, 0] < 120)).sum()) > 25
                              and int(((a[303:318, 437:484, 2] > 200) & (a[303:318, 437:484, 1] > 180) & (a[303:318, 437:484, 0] < 120)).sum()) < 10)
        if not vang_chon(a):
            self.bam(*NUT_VANG); time.sleep(0.4); a = self.anh()
            if not vang_chon(a): self.bam(*HUY); self.dung("nút Vàng không được chọn → đã HỦY", a)
        for lan in range(2):
            self.bam(*O_SO); time.sleep(0.25)
            for _ in range(4): self.phim(51)          # Backspace
            for _ in str(SO_MUA): self.phim(25); time.sleep(0.15)  # 9 9 9 / 9 9 (2 phím giống nhau sát nhau dễ bị nuốt)
            self.bam(*NUT_VANG); time.sleep(0.4)      # bấm lại Vàng: chắc trả vàng + dời con trỏ khỏi ô số / dòng Tổng
            a = self.anh()
            ok_so = khop(a, MAU[f"o_so_{SO_MUA}"], 359, 336, 3) > 0.9
            ok_tong = float(cv2.matchTemplate(a[360:390, 330:475], MAU["tong_vang"], cv2.TM_CCOEFF_NORMED).max()) > 0.85
            if ok_so and ok_tong and vang_chon_sau(a): break
            log(f"  ô số / dòng Tổng chưa đúng ({SO_MUA}: {ok_so}, '… vàng': {ok_tong}), gõ lại")
        else:
            self.bam(*HUY); self.dung(f"không gõ được {SO_MUA} / Tổng không phải vàng → đã HỦY", a)
        if self.thu:  # chế độ thử: không mua
            self.bam(*HUY)
            if self.cho(lambda a: not self.co_bang(a), 4) is None: self.dung("bấm HỦY mà bảng vẫn còn")
            return co_truoc
        self.bam(*XAC_NHAN)
        a = self.cho(lambda a: not self.co_bang(a), 6)
        if a is None: self.dung("bấm XÁC NHẬN mà bảng vẫn còn (bảng báo lỗi?)")
        if os.environ.get("MUA_DO_ANH"): self.luu(f"sau_mua_{mon}", a)  # lưu ảnh kiểm (thông báo "Đã mua …")
        # thông báo "Đã mua 999 <món>! Xem ở Cá nhân > Vật phẩm." hiện ~0,2 s sau khi bảng tắt, ~3 s, ở dưới lưới (y ~568)
        tb = self.cho(co_thong_bao, 2) is not None
        # dời con trỏ khỏi lưới (chú thích của ô dưới con trỏ che chữ): bấm số trang đang mở (trang không đổi),
        # đợi nút trang hiện lại nếu thông báo đang che
        self.cho(lambda a: self.trang_dang_mo(a) == self.trang, 6)
        self.bam(*TRANG[self.trang]); time.sleep(0.4)
        end = time.perf_counter() + 8; moi = None
        while time.perf_counter() < end:
            a = self.anh()
            if self.co_bang(a): self.dung("hiện bảng lạ sau khi mua", a)
            tb = tb or co_thong_bao(a)
            if self.mon_o(a, X, Y) == mon:
                moi = self.doc(X, Y)
                if moi is not None and moi != co_truoc: break
            time.sleep(0.3)
        a = self.anh(); vang2 = doc_vang(a)
        if moi != co_truoc + SO_MUA:
            self.dung(f"số {TEN[mon]} sau khi mua là {moi}, cần {co_truoc + SO_MUA}", a)
        tru = None if vang2 is None else vang - vang2
        log(f"  đã mua {SO_MUA} {TEN[mon]}: có {co_truoc} → {moi}; vàng {vang:,} → {vang2:,} (trừ {tru:,}, dự tính {gia * SO_MUA:,})"
            if vang2 is not None else f"  đã mua {SO_MUA} {TEN[mon]}: có {co_truoc} → {moi}; không đọc được số vàng")
        if not tb: log("  (không thấy thông báo \"Đã mua 999 …\", nhưng số món và số vàng đã đổi đúng)")
        if tru is not None and tru <= 0: self.dung("số vàng không giảm sau khi mua", a)
        return moi


class ThieuVang(Exception):
    """Không đủ vàng cho 1 lần mua: người dùng chốt 16/12/2026 "mua được món nào thì mua" -> bỏ món này, thử món sau."""


def _mat_na_ten(m):
    """Mặt nạ chữ trắng của mẫu tên ở lưới, cắt tới hết chữ + 8 px trống (để "Khiên" không khớp "Khiên Plus")."""
    t = (MAU_MON[m][1].min(2) > 190).astype(np.float32)
    return t[:, :np.where(t.any(0))[0].max() + 9]


def ten_bang(a):
    """Món đang hiện trong bảng mua (tên ở ~(320, 291)), so mặt nạ chữ trắng với tên ở lưới: cùng phông, khớp 0 lệch."""
    r = (a[280:304, 316:460].min(2) > 190).astype(np.float32)
    d = {m: float(cv2.matchTemplate(r, _mat_na_ten(m), cv2.TM_SQDIFF).min()) for m in MAU_MON}
    m = min(d, key=d.get)
    return m if d[m] <= 4 else None


# mặt nạ chữ trắng "Đã mua 99" (cắt bỏ chữ 9 cuối của mẫu "Đã mua 999": khớp cả khi mua 999 lẫn 99)
TB = (cv2.imread(f"{MD}/da_mua_999.png", 0) > 0).astype(np.float32)[:, :67]


def co_thong_bao(a):
    """Có thông báo "Đã mua 999 …" / "Đã mua 99 …" ở dưới lưới không (chữ trắng; vị trí ngang đổi theo độ dài tên món).
    Lệch: có 0–36 điểm, không có ≥ 180."""
    r = (a[550:590, 150:650].min(2) > 190).astype(np.float32)
    return float(cv2.matchTemplate(r, TB, cv2.TM_SQDIFF).min()) < 60


def vang_chon_sau(a):
    """Sau khi bấm lại nút Vàng, con trỏ game che nút Vàng: chỉ kiểm nút Xu không sáng chữ vàng."""
    r = a[303:318, 437:484]
    return int(((r[..., 2] > 200) & (r[..., 1] > 180) & (r[..., 0] < 120)).sum()) < 10


def chay(pid, kieu, thu, quy_tac=None):
    """quy_tac = (ngưỡng, số lần, số cái) để đè QUY_TAC của kiểu treo cho riêng nick này (vd. HLM36: (999, 1, 999))."""
    s = Shop(pid, thu); kq = {}; ok = True
    NGUONG, LAN_MUA, SO_MUA = quy_tac or QUY_TAC[kieu]; s.so_mua = SO_MUA
    if SO_MUA not in (99, 999): raise SystemExit(log(f"số mua {SO_MUA}: chỉ có mẫu ô số cho 99 / 999") or 2)
    log(f"quy tắc {kieu}: món < {NGUONG} thì mua {LAN_MUA} × {SO_MUA} bằng vàng")
    try:
        s.mo()
        vang0 = doc_vang(s.anh()); log(f"vàng: {vang0:,}" if vang0 is not None else "vàng: (không đọc được)")
        for mon in KIEU[kieu]:
            t = s.tim(mon)
            if t is None: log(f"{TEN[mon]}: không thấy trong 4 trang shop"); ok = False; continue
            X, Y, _ = t
            n = s.doc(X, Y)
            if n is None:   # 18/12/2026: bỏ món này (không mua mù), xem món khác; trước đây dừng cả lượt mua
                log(f"{TEN[mon]}: không đọc được số 'có' -> bỏ qua món này"); s.luu("loi", None); ok = False; continue
            kq[mon] = [n, n]
            can = n < NGUONG
            log(f"{TEN[mon]}: có {n}" + (" → cần mua" if can else ""))
            if thu == "bang": s.mua_1(mon, X, Y, n); log(f"  thử bảng mua: đúng món, Vàng, {SO_MUA}, Tổng … vàng → đã HỦY"); continue
            if not can or thu: continue
            try:
                for _ in range(LAN_MUA): n = s.mua_1(mon, X, Y, n)
            except ThieuVang as e:
                log(f"  {TEN[mon]}: {e} -> bỏ món này, mua món khác")
            kq[mon][1] = n
        vang1 = doc_vang(s.anh())
        if not thu and vang0 is not None and vang1 is not None: log(f"vàng: {vang0:,} → {vang1:,} (tiêu {vang0 - vang1:,})")
    except RuntimeError: ok = False
    finally:
        try:
            if s.trong_shop(s.anh()):
                # bảng mua vừa HỦY còn mờ dần: chờ tắt; bảng lạ (báo lỗi) thì để nguyên cho người xem
                if s.cho(lambda a: not s.co_bang(a), 2) is not None: s.thoat()
                else: log("còn bảng thông báo đang mở: không tự thoát shop")
        except Exception as e: log(f"thoát shop lỗi: {e}")
        s.dong()
    log("tóm tắt: " + ", ".join(f"{TEN[m]} {a}" + (f"→{b}" if b != a else "") for m, (a, b) in kq.items()))
    thieu = [m for m in KIEU[kieu] if m not in kq or kq[m][1] < NGUONG]
    if thieu: log(f"còn dưới {NGUONG}: " + ", ".join(TEN[m] for m in thieu))
    return ok and not thieu


def debug(f):
    a, _ = cua_so.sang_800(cv2.imread(f))   # ảnh chụp cửa sổ 1200×932 thì thu về 800×632
    print("vàng:", doc_vang(a))
    for Y in YS:
        for X in XS:
            m = Shop.mon_o(None, a, X, Y)
            print(X, Y, TEN.get(m, "-"), doc_co(a, X, Y))


if __name__ == "__main__":
    if sys.argv[1] == "debug": debug(sys.argv[2]); sys.exit(0)
    if len(sys.argv) < 3 or sys.argv[2] not in KIEU: print(__doc__); sys.exit(2)
    import fcntl
    pid = int(sys.argv[1])
    khoa = open(f"{_TMP}/sacnuoc_mua_do_{pid}.lock", "w")
    try: fcntl.flock(khoa, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError: log(f"tab {pid} đang mua đồ dở, bỏ qua"); sys.exit(1)
    thu = "bang" if "--thu-bang" in sys.argv else "--thu" in sys.argv
    # --nguong N --so-mua S: đè quy tắc của kiểu treo cho riêng nick này (mua 1 × S khi món < N)
    qt = None
    if "--nguong" in sys.argv:
        qt = (int(sys.argv[sys.argv.index("--nguong") + 1]), 1,
              int(sys.argv[sys.argv.index("--so-mua") + 1]) if "--so-mua" in sys.argv else QUY_TAC[sys.argv[2]][2])
    sys.exit(0 if chay(pid, sys.argv[2], thu, qt) else 1)
