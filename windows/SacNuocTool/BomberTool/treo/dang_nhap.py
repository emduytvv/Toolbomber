"""Tự đăng nhập 1 nick vào game rồi vào kênh, tới sảnh.

    .venv/bin/python treo/dang_nhap.py PID TEN_NICK      # TEN_NICK = "ten" hoặc "tai_khoan" trong tai_khoan.json
    (app SacNuocTool, mục Tài khoản, nút Đăng nhập gọi lệnh này)
    .venv/bin/python treo/dang_nhap.py PID --thu         # chỉ nhận màn đang hiện, không bấm
    .venv/bin/python treo/dang_nhap.py moi TEN_NICK      # MỞ TAB MỚI rồi đăng nhập nick đó (nút Đăng nhập của app)
    .venv/bin/python treo/dang_nhap.py debug ANH.png...  # chỉ nhìn ảnh tĩnh (800x632 hoặc 1200x932): màn + điểm mẫu

Mã thoát: 0 xong, 1 hỏng (thử lại được), 2 hỏng vì sai tài khoản / mật khẩu / chưa xác minh email (không thử lại).
Tài khoản ở `treo/tai_khoan.json` (chỉ trên máy này, quyền 600; KHÔNG ghi vào .md, KHÔNG in mật khẩu ra log):
    [{"ten": "nick1", "tai_khoan": "...", "mat_khau": "...", "kenh": 6}]
Màn và toạ độ: SANH.md (đo ở cửa sổ 800×632). Cửa sổ 1200×932 (15/12/2026): Game.anh() thu ảnh về 800×632 (ve_800),
Game.bam() nhân toạ độ 800 lên 1,5 như cap/phong.Tab. Gõ chữ bằng `key stream` (postToPid): chữ hoa = Shift + phím.
"""
import sys, os, time, json, subprocess
_GOC = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))  # thư mục chứa BomberTool + SacNuocAutoClick
_TMP = __import__("tempfile").gettempdir()  # thay /tmp của Mac
import cv2, numpy as np
sys.path.insert(0, os.path.join(_GOC, "SacNuocAutoClick"))
import macro as M
sys.path.insert(0, os.path.join(_GOC, "BomberTool/dylib"))
import chuot

D = os.path.dirname(os.path.abspath(__file__))
# dang_nhap_1200: nút ĐĂNG NHẬP cắt từ ảnh cửa sổ 1200×932 đã thu về 800 (15/12/2026): game 1200 vẽ gói ảnh nét cao,
# mẫu cũ (cắt ở 800) chỉ khớp 0,87–0,89 < ngưỡng 0,9. Cửa sổ 1200 thì lấy điểm cao hơn của 2 mẫu; cửa sổ 800 chỉ dùng mẫu cũ.
MAU = {k: cv2.imread(f"{D}/mau/{k}.png") for k in ("dang_nhap", "dang_nhap_1200", "chon_kenh", "sai_mk", "sai_mk_1200", "xac_minh_email", "cap_nhat")}
M._mau.update(np.load(os.path.join(_GOC, "SacNuocAutoClick/tao_phong_mau.npz")))
O_TK, O_MK, NUT_DN = (448, 457), (448, 482), (454, 559)
# giữ phím / cách giữa 2 phím: game (cửa sổ nằm sau) đọc phím theo khung hình chậm, bấm nhanh là mất / gộp ký tự
GIU, CACH = float(os.environ.get("GIU", "0.12")), float(os.environ.get("CACH", "0.15"))
CHO_CHUOT = (1150, 60)  # chỗ đỗ con trỏ game sau mỗi cú bấm ở cửa sổ 1200 (toạ độ thật): trời / góc trên phải, không có nút
KENH = {1: (512, 336), 2: (676, 336), 3: (512, 392), 4: (676, 392), 5: (512, 442), 6: (676, 442)}  # thẻ TỰ DO, trang 1

# bàn phím Mac (US): ký tự -> (mã phím, cần Shift)
_K = dict(zip("asdfhgzxcvbqweryt123465=97-80]ou[ip", [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 12, 13, 14, 15, 16, 17, 18, 19,
          20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35]))
_K.update({"l": 37, "j": 38, "'": 39, "k": 40, ";": 41, "\\": 42, ",": 43, "/": 44, "n": 45, "m": 46, ".": 47, "`": 50,
           " ": 49})
_SHIFT = dict(zip('!@#$%^&*()_+{}|:"<>?~', "1234567890-=[]\\;',./`"))
_SHIFT["+"] = "="


def phim_cua(ch):
    if ch in _K: return _K[ch], False
    if ch.isalpha() and ch.lower() in _K: return _K[ch.lower()], True
    if ch in _SHIFT: return _K[_SHIFT[ch]], True
    raise ValueError("ký tự không gõ được (chỉ hỗ trợ bàn phím US, không dấu)")


def log(*a): print(time.strftime("%H:%M:%S"), *a, flush=True)


TRANG_THAI = f"{D}/trang_thai.json"  # {tài khoản viết thường: {pid, trang_thai, loi, luc}}: app đọc để hiện nick nào ở tab nào


def ghi_trang_thai(tk, **kw):
    """trang_thai: dang_dang_nhap / da_dang_nhap / loi. Không ghi mật khẩu."""
    import fcntl
    with open(TRANG_THAI + ".lock", "w") as k:
        fcntl.flock(k, fcntl.LOCK_EX)
        try: d = json.load(open(TRANG_THAI))
        except Exception: d = {}
        v = d.setdefault(tk.lower(), {}); v.update(kw); v["luc"] = time.strftime("%H:%M:%S")
        if kw.get("trang_thai") != "loi": v.pop("loi", None)
        json.dump(d, open(TRANG_THAI + ".tmp", "w"), ensure_ascii=False, indent=1); os.replace(TRANG_THAI + ".tmp", TRANG_THAI)


def ve_800(a):
    """Chép nguyên từ ve_800 trong cap/phong.py (15/12/2026; sửa ở đó thì sửa cả đây). Không import phong vì nó kéo theo
    man_hinh, mua_do, xep_do, ban_do và hàng chục mẫu ảnh: một file mẫu của tool khác hỏng là đăng nhập hỏng theo.
    Ảnh cửa sổ 1200x932 -> 800x632: thanh tiêu đề 32 px giữ chiều cao, phần game thu 1,5 lần (INTER_AREA) rồi làm nét 0,6."""
    t = cv2.resize(np.ascontiguousarray(a[:32]), (800, 32), interpolation=cv2.INTER_AREA)
    b = cv2.resize(np.ascontiguousarray(a[32:]), (800, 600), interpolation=cv2.INTER_AREA)
    b = cv2.addWeighted(b, 1.6, cv2.GaussianBlur(b, (0, 0), 1.0), -0.6, 0)
    return np.vstack([t, b])


class Game:
    def __init__(self, pid):
        self.pid = pid; self.wid = M.find_wid(pid); self.cmd = M.cmd_file(pid)
        if os.path.exists(f"{_TMP}/sacnuoc_autoclick_{pid}"): M.ONCE.add(self.cmd)
        self.ks = M.KeyStream()
        self.lon = False  # cửa sổ 1200x932: anh() thu về 800x632, bam() nhân toạ độ 800 lên 1,5 (như cap/phong.Tab)
        self.co_di = chuot.co_di(pid)
        if self.wid: self.anh()

    def anh(self):
        """ảnh BGR 800x632 (cửa sổ 1200x932 thì thu về, xem ve_800); cỡ khác (thu nhỏ, đổi cỡ) -> None"""
        a = M.grab_raw(self.wid)
        if a is None: return None
        if a.shape[:2] == (932, 1200): self.lon = True; return ve_800(a)
        if a.shape[:2] == (632, 800): self.lon = False; return a
        return None

    def bam(self, x, y):
        """(x, y) đo ở cửa sổ 800x632; cửa sổ 1200x932 thì đổi sang toạ độ thật (thanh tiêu đề 32 px không phóng)"""
        if self.lon: x, y = round(x * 1.5), round(32 + (y - 32) * 1.5)
        M.click(self.cmd, x, y)
        if self.lon and self.co_di:
            # cửa sổ 1200: con trỏ chuột của game (mũi tên xanh to, viền tối, đứng ở chỗ bấm cuối) đè lên 2 ô nhập ->
            # co_chu tưởng ô có chữ, xoá ô trống bằng Backspace -> game "dựng lại ô nhận chữ" -> dylib gõ vào ô cũ đã
            # bị huỷ -> game văng (thử thật 15/12/2026). Bấm xong (chờ dylib nhả chuột) thì dời con trỏ lên góc trời.
            time.sleep(0.1); chuot.di(self.cmd, *CHO_CHUOT)

    def _w(self, c, d): self.ks.stdin.write(f"{self.pid} {c} {d}\n"); self.ks.stdin.flush()

    def phim(self, code, shift=False):
        if shift: self._w(56, 1); time.sleep(0.03)
        self._w(code, 1); time.sleep(GIU); self._w(code, 0); time.sleep(0.03)
        if shift: self._w(56, 0)
        time.sleep(CACH)

    def co_chu(self, y):
        """Ô nhập ở dòng y (457 tài khoản / 482 mật khẩu) đang có chữ không: đếm điểm tối trong ô.
        Cửa sổ 1200 (đo 15/12/2026 trên ảnh thu về 800): con trỏ nhập nhấp nháy = 1 cột × 12–13 điểm, mỗi dấu "*" của ô
        mật khẩu chỉ ~3 điểm, nên mật khẩu ngắn lúc con trỏ tắt có thể <= 15 điểm: thêm điều kiện >= 3 cột có điểm tối."""
        a = self.anh()
        if a is None: return False
        v = a[y - 7:y + 8, 404:492].max(axis=2) < 170   # Windows 800: dấu "*" xám 141-171 (Mac < 120); ô trống = 255
        # Windows 800 (16/12/2026): ô mật khẩu 8 dấu "*" cũng ít điểm tối -> điều kiện cột dùng cho mọi cỡ cửa sổ
        return int(v.sum()) > 15 or int(v.any(axis=0).sum()) >= 3

    def go(self, text, y=None):
        """Đưa chữ vào ô đang chọn, nhanh như dán. Có dylib BomberTool thì đưa thẳng (bỏ qua bộ gõ Telex), không thì gõ phím.
        y = dòng của ô (để nhìn ô): ô còn chữ cũ thì xoá trước; đưa vào mà ô vẫn trống (ô nhận chữ của game đang tắt, vd.
        sau lần đăng nhập hỏng) thì gõ 2 phím số thật để game bật lại, xoá, đưa lại."""
        if not chuot.co_go(self.pid): self.go_phim(text); return
        if y is not None and self.co_chu(y): self.xoa_o(34)
        chuot.go_chu(self.cmd, text); time.sleep(0.08)
        if y is None or self.co_chu(y): return
        self._w(18, 1); time.sleep(0.03); self._w(18, 0); time.sleep(0.05)
        self._w(19, 1); time.sleep(0.03); self._w(19, 0); time.sleep(0.1)
        self.xoa_o(6); chuot.go_chu(self.cmd, text); time.sleep(0.08)

    def go_phim(self, text):
        """Gõ từng ký tự bằng phím ảo (bộ gõ tiếng Việt Telex đang bật thì sai chữ: "BLUEE" -> "YBLUEE"). Thử 15/12/2026: 2 ký tự giống nhau gõ sát (cách ~0,05 s, có Shift) thì game nuốt 1 ký tự
        ("BLUEE" thành "BLUE"): giữ Shift suốt cụm chữ hoa liền nhau, mỗi phím cách >= 0,1 s, ký tự lặp lại thì chờ thêm."""
        shift_on = False; prev = None
        for ch in text:
            code, sh = phim_cua(ch)
            if sh != shift_on: self._w(56, 1 if sh else 0); shift_on = sh; time.sleep(0.04)
            if ch == prev: time.sleep(0.15)
            self._w(code, 1); time.sleep(GIU); self._w(code, 0); time.sleep(CACH)
            prev = ch
        if shift_on: self._w(56, 0); time.sleep(0.03)

    def xoa_o(self, n=30):
        """Xoá ô: Backspace nhanh (0,02 s nhấn / 0,02 s nghỉ: thử 15/12/2026 không mất phím nào). Sau khi đăng xuất game
        tự điền sẵn tài khoản + mật khẩu cũ nên luôn phải xoá."""
        for _ in range(n): self._w(51, 1); time.sleep(0.02); self._w(51, 0); time.sleep(0.02)

    def dong(self): self.ks.stdin.close(); self.ks.wait()


def _khop(a, y0, y1, x0, x1, m): return float(cv2.matchTemplate(a[y0:y1, x0:x1], m, cv2.TM_CCOEFF_NORMED).max())


def diem(a, lon=False):
    """Điểm các mẫu nhận màn trên ảnh 800x632; lon = ảnh thu từ cửa sổ 1200x932. Ngưỡng: dang_nhap / chon_kenh > 0,9,
    sai_mk / xac_minh_email > 0,8, sanh_lech < 10, sanh_tq > 0,9."""
    d = {"dang_nhap": _khop(a, 535, 583, 390, 518, MAU["dang_nhap"]), "chon_kenh": _khop(a, 148, 198, 468, 572, MAU["chon_kenh"]),
         "sai_mk": _khop(a, 550, 590, 270, 420, MAU["sai_mk"]), "xac_minh_email": _khop(a, 550, 590, 220, 440, MAU["xac_minh_email"]),
         "cap_nhat": _khop(a, 205, 285, 280, 520, MAU["cap_nhat"]),
         "sanh_lech": float(np.abs(a[101:125, 272:296].astype(np.int16) - M._mau["b0_0"]).mean())}
    if lon:
        d["dang_nhap_1200"] = _khop(a, 535, 583, 390, 518, MAU["dang_nhap_1200"])
        # "Sai tên đăng nhập…" ở game 1200 (Windows, bản 3.1.1): mẫu cũ chỉ 0,69; mẫu cắt từ ảnh 1200 thu về (16/12/2026)
        d["sai_mk"] = max(d["sai_mk"], _khop(a, 550, 590, 270, 420, MAU["sai_mk_1200"]))
        # sảnh 1200: mẫu b0_0 (nút TẠO PHÒNG, cắt ở 800) lệch màu ~14 > 10 nhưng hình vẫn khớp: so tương quan, xê dịch ±2 px
        # (ảnh sảnh 1200 thu về: 0,986; 1500 ảnh trận + màn đăng nhập / chọn kênh: <= 0,30)
        d["sanh_tq"] = _khop(a, 99, 127, 270, 298, M._mau["b0_0"])
    return d


def nhan_anh(a, lon=False):
    """dang_nhap / chon_kenh / sanh / None từ ảnh 800x632 (phòng chờ thì man() kiểm riêng)."""
    d = diem(a, lon)
    # hộp "Có bản mới 2.9.9" (16/12/2026): chặn hết màn dưới, chỉ có nút CẬP NHẬT, không đóng được -> nhận trước mọi màn
    if d["cap_nhat"] > 0.8: return "cap_nhat"
    if max(d["dang_nhap"], d.get("dang_nhap_1200", 0.0)) > 0.9: return "dang_nhap"
    if d["chon_kenh"] > 0.9: return "chon_kenh"
    if d["sanh_lech"] < 10 or d.get("sanh_tq", 0.0) > 0.9: return "sanh"
    return None


def man(g):
    """Màn đang hiện: dang_nhap / chon_kenh / sanh / phong / None."""
    a = g.anh()
    if a is None: return None
    m = nhan_anh(a, g.lon)
    if m: return m
    b = M.grab(g.wid)  # macro.grab trả ảnh 1200x932 cho cả 2 cỡ cửa sổ, in_room đo ở 1200
    if b is not None and M.in_room(b): return "phong"
    return None


def cho_man(g, muon, gioi_han):
    end = time.perf_counter() + gioi_han
    while time.perf_counter() < end:
        m = man(g)
        if m in muon: return m
        time.sleep(0.1)
    return man(g)


LOI = [None]  # lý do hỏng gần nhất (hiện trong app)


KHONG_THU_LAI = [False]   # True: hỏng vì sai tài khoản / mật khẩu / chưa xác minh email -> thử lại cũng vô ích (thoát mã 2)
CHO_BAM_LAI = float(os.environ.get("CHO_DN", "7"))   # s chờ sau mỗi cú bấm ĐĂNG NHẬP; còn ở màn đăng nhập thì bấm lại (16/12/2026)
SO_LAN_BAM = 3


def dien_o(g, nick):
    """Điền ô tài khoản + mật khẩu (chữ THƯỜNG: chữ hoa đưa thẳng vào ô thì máy chủ báo sai, thử 15/12/2026; gõ tay thì hoa / thường như nhau).
    Tab vừa mở có lúc game chưa nhận cú bấm / chữ: nhìn lại từng ô, ô mật khẩu vẫn trống = chữ rơi nhầm ô (thấy 15/12/2026:
    mật khẩu vào ô tài khoản) -> xoá cả hai, làm lại. True nếu cả 2 ô có chữ."""
    for lan in range(3):
        g.bam(*O_TK); time.sleep(0.1); g.go(nick["tai_khoan"].lower(), O_TK[1])
        # Windows: WM_CHAR giữ đúng hoa / thường (bản Mac phải hạ chữ thường vì insertText làm sai chữ hoa)
        g.bam(*O_MK); time.sleep(0.15); g.go(nick["mat_khau"], O_MK[1])
        if g.co_chu(O_TK[1]) and g.co_chu(O_MK[1]): return True
        log(f"  ô chưa đúng (lần {lan + 1}) -> xoá, điền lại")
        g.bam(*O_MK); time.sleep(0.1); g.xoa_o(34); g.bam(*O_TK); time.sleep(0.1); g.xoa_o(34); time.sleep(0.3)
    return False


def hop_cap_nhat():
    """Game báo bản mới (vd 2.9.9) thì hiện hộp chặn hết, chỉ nút CẬP NHẬT (tải bản mới, cài đè, tự mở lại): Esc / bấm
    ra ngoài / bấm Kênh đều không ăn. Tool KHÔNG tự bấm (đổi bản game có thể hỏng dylib, mẫu ảnh, toạ độ): dừng, thoát mã 2."""
    log("game báo CÓ BẢN MỚI (hộp chỉ có nút CẬP NHẬT, chặn hết màn): tool không tự cập nhật -> người dùng quyết (xem LOI_HAY_GAP.md)")
    LOI[0] = "game đòi cập nhật bản mới (hộp CẬP NHẬT)"; KHONG_THU_LAI[0] = True; return False


def dang_nhap(g, nick):
    m = man(g)
    log(f"màn đang hiện: {m}")
    if m == "cap_nhat": return hop_cap_nhat()
    if m == "dang_nhap":
        t0 = time.perf_counter()
        if not dien_o(g, nick):
            log("điền không được ô tài khoản / mật khẩu"); LOI[0] = "không điền được ô (thử lại)"; return False
        log(f"điền xong sau {time.perf_counter() - t0:.1f}s")
        g.bam(*NUT_DN); log(f"đã gõ tài khoản '{nick['ten']}' + mật khẩu, bấm ĐĂNG NHẬP (1/{SO_LAN_BAM})")
        # 16/12/2026 01:40: bấm ĐĂNG NHẬP mà 20 s vẫn ở màn đăng nhập (ô đã điền đủ; cú bấm bị nuốt?), chạy lại thì vào ngay ->
        # sau CHO_BAM_LAI s còn ở màn đăng nhập thì bấm lại (điền lại nếu ô trống), tối đa SO_LAN_BAM lần. Sai mật khẩu / email: dừng ngay.
        t_bam = time.perf_counter(); so_bam = 1; m = None; t_dau = t_bam
        while True:
            now = time.perf_counter()
            a = g.anh()
            d = diem(a, g.lon) if a is not None else {}
            if d.get("sai_mk", 0.0) > 0.8:
                log("game báo: Sai tên đăng nhập hoặc mật khẩu -> kiểm lại tài khoản / mật khẩu trong app (game không phân biệt hoa / thường)")
                LOI[0] = "sai tài khoản / mật khẩu"; KHONG_THU_LAI[0] = True; return False
            if d.get("xac_minh_email", 0.0) > 0.8:
                log("game báo: Hãy xác minh email tại id.boomviet.com để chơi tiếp -> nick này phải xác minh email trước")
                LOI[0] = "chưa xác minh email (id.boomviet.com)"; KHONG_THU_LAI[0] = True; return False
            m = man(g)
            if m == "cap_nhat": return hop_cap_nhat()
            if m in ("chon_kenh", "sanh", "phong"): break
            if m == "dang_nhap" and now - t_bam > CHO_BAM_LAI:
                if so_bam >= SO_LAN_BAM: break
                if not (g.co_chu(O_TK[1]) and g.co_chu(O_MK[1])):
                    log("  ô trống (game xoá sau lần bấm hỏng) -> điền lại")
                    if not dien_o(g, nick): LOI[0] = "không điền được ô (thử lại)"; return False
                so_bam += 1; t_bam = time.perf_counter()
                log(f"vẫn ở màn đăng nhập sau {now - t_dau:.0f} s -> bấm lại ĐĂNG NHẬP ({so_bam}/{SO_LAN_BAM})"); g.bam(*NUT_DN)
            elif m != "dang_nhap" and now - t_bam > 25: break   # màn lạ / đang tải quá lâu
            time.sleep(0.15)
        if m not in ("chon_kenh", "sanh", "phong"):
            log(f"đăng nhập chưa xong sau {time.perf_counter() - t_dau:.0f} s, đã bấm {so_bam} lần (màn: {m}; mạng?)"); LOI[0] = "đăng nhập chưa xong (mạng / game không nhận)"; return False
    if m == "chon_kenh":
        k = nick.get("kenh", 6); g.bam(*KENH[k]); log(f"bấm Kênh {k}")
        m = cho_man(g, ("sanh", "phong", "cap_nhat"), 10)
        if m == "cap_nhat": return hop_cap_nhat()
    log(f"xong: {m}")
    return m in ("sanh", "phong")


SESSION = os.path.join(os.environ.get("APPDATA", ""), "BoomViet", "session.txt")   # Windows: %APPDATA%\BoomViet\session.txt


def cac_game():
    """{PID: hwnd} của các game đang chạy (BoomViet.exe có cửa sổ)."""
    return {p: h for p, h, _ in M.W.ds_game()}


def duong_dan_game():
    """Đường dẫn BoomViet.exe: biến môi trường BOOMVIET_EXE, không thì lấy từ game đang chạy, cuối cùng D:\\BoomViet.exe."""
    f = M.W.duong_dan_game()   # biến BOOMVIET_EXE / game đang chạy / đường dẫn đã nhớ / chỗ cài hay gặp
    if f: M.W.dat_dpi_800(f)   # máy mới: đặt chế độ 800x600 trước khi mở game
    return f or r"D:\BoomViet.exe"


def mo_tab_moi():
    """Xoá trắng phiên đăng nhập đã lưu (tab mới khỏi tự vào nick cũ, đá tab cũ), mở thêm 1 bản BoomViet.exe,
    chờ tới màn đăng nhập. Trả PID hoặc None."""
    truoc = cac_game()
    exe = duong_dan_game()
    if os.path.exists(SESSION): open(SESSION, "w").close()
    log(f"mở tab mới ({exe})")
    subprocess.Popen([exe], cwd=os.path.dirname(exe))
    end = time.perf_counter() + 30; pid = None
    while time.perf_counter() < end and pid is None:
        moi = set(cac_game()) - set(truoc)
        pid = next(iter(moi), None)
        time.sleep(0.3)
    if pid is None: log("không thấy tab mới mở lên"); return None
    end = time.perf_counter() + 45
    while time.perf_counter() < end:
        try:
            g = Game(pid); m = man(g); g.dong()
            if m in ("dang_nhap", "chon_kenh", "sanh", "cap_nhat"):
                log(f"tab mới PID {pid}: {m}"); time.sleep(1.0)  # vừa hiện màn: game còn bận, chờ thêm cho chắc
                return pid
        except Exception: pass
        time.sleep(0.5)
    log(f"tab mới PID {pid} chưa tới màn đăng nhập sau 45 s"); return pid


def chon_tab(pids):
    """Trong các tab (PID), lấy tab đầu tiên đang ở màn đăng nhập / chọn kênh."""
    for p in sorted(pids, key=lambda p: not chuot.co_go(p)):  # tab có dylib BomberTool (gõ chữ đúng) trước
        try:
            g = Game(p); m = man(g); g.dong()
            if m in ("dang_nhap", "chon_kenh"): return p
        except Exception: pass
    return None


def in_diem(a, lon):
    return " ".join(f"{k} {v:.3f}" for k, v in diem(a, lon).items())


if __name__ == "__main__":
    if sys.argv[1] == "debug":  # chỉ nhìn ảnh tĩnh, không bấm, không mở game
        for f in sys.argv[2:]:
            a = cv2.imread(f)
            if a is None or a.shape[:2] not in ((932, 1200), (632, 800)): print(f, "| không đọc được / cỡ lạ"); continue
            lon = a.shape[:2] == (932, 1200); b = ve_800(a) if lon else a
            m = nhan_anh(b, lon) or ("phong" if lon and M.in_room(a) else None)
            print(os.path.basename(f), f"| {a.shape[1]}x{a.shape[0]} | màn {m} |", in_diem(b, lon))
        sys.exit(0)
    TK = sys.argv[2] if len(sys.argv) > 2 and not sys.argv[2].startswith("--") else None
    if sys.argv[1] == "moi":  # mở tab mới cho nick này
        if TK: ghi_trang_thai(TK, trang_thai="dang_dang_nhap", pid=None)
        pid = mo_tab_moi()
        if pid is None:
            if TK: ghi_trang_thai(TK, trang_thai="loi", loi="không mở được tab game")
            sys.exit(1)
        sys.argv[1] = str(pid)
    pids = [int(x) for x in sys.argv[1].split(",") if x]
    if len(pids) > 1 and "--thu" not in sys.argv:
        pid = chon_tab(pids)
        if pid is None: log("không tab nào đang ở màn đăng nhập (tab đã đăng nhập rồi?)"); sys.exit(1)
        log(f"chọn tab PID {pid} (đang ở màn đăng nhập)")
    else: pid = pids[0]
    import fcntl
    khoa = open(f"{_TMP}/sacnuoc_dang_nhap_{pid}.lock", "w")
    try: fcntl.flock(khoa, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError: log(f"tab {pid} đang đăng nhập dở, bỏ qua lần bấm này"); sys.exit(1)
    _g = Game(pid)
    try:
        if "--thu" in sys.argv:
            log(f"màn đang hiện: {man(_g)} (cửa sổ {'1200x932, thu về 800' if _g.lon else '800x632'})")
            a = _g.anh()
            if a is not None: log("điểm:", in_diem(a, _g.lon))
            sys.exit(0)
        ds = json.load(open(f"{D}/tai_khoan.json"))
        nick = next((n for n in ds if sys.argv[2] in (n.get("ten"), n.get("tai_khoan"))), None)
        if nick is None: log("không thấy nick này trong tai_khoan.json"); sys.exit(1)
        if not nick.get("tai_khoan") or not nick.get("mat_khau"): log("chưa điền tài khoản / mật khẩu trong tai_khoan.json"); sys.exit(1)
        ghi_trang_thai(nick["tai_khoan"], trang_thai="dang_dang_nhap", pid=pid)
        ok = dang_nhap(_g, nick)
        ghi_trang_thai(nick["tai_khoan"], pid=pid, **({"trang_thai": "da_dang_nhap"} if ok else {"trang_thai": "loi", "loi": LOI[0] or "đăng nhập không xong"}))
        sys.exit(0 if ok else (2 if KHONG_THU_LAI[0] else 1))   # 2 = sai mật khẩu / chưa xác minh email: gọi lại cũng vô ích
    finally:
        _g.dong()
