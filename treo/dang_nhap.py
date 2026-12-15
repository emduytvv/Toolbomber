"""Tự đăng nhập 1 nick vào game rồi vào kênh, tới sảnh.

    .venv/bin/python treo/dang_nhap.py PID TEN_NICK      # TEN_NICK = "ten" hoặc "tai_khoan" trong tai_khoan.json
    (app SacNuocTool, mục Tài khoản, nút Đăng nhập gọi lệnh này)
    .venv/bin/python treo/dang_nhap.py PID --thu         # chỉ nhận màn đang hiện, không bấm
    .venv/bin/python treo/dang_nhap.py moi TEN_NICK      # MỞ TAB MỚI rồi đăng nhập nick đó (nút Đăng nhập của app)

Tài khoản ở `treo/tai_khoan.json` (chỉ trên máy này, quyền 600; KHÔNG ghi vào .md, KHÔNG in mật khẩu ra log):
    [{"ten": "nick1", "tai_khoan": "...", "mat_khau": "...", "kenh": 6}]
Màn và toạ độ: SANH.md (cửa sổ 800×632). Gõ chữ bằng `key stream` (postToPid): chữ hoa = Shift + phím.
"""
import sys, os, time, json, subprocess
import cv2, numpy as np
sys.path.insert(0, os.path.expanduser("~/SacNuocAutoClick"))
import macro as M
sys.path.insert(0, os.path.expanduser("~/BomberTool/dylib"))
import chuot

D = os.path.dirname(os.path.abspath(__file__))
MAU = {k: cv2.imread(f"{D}/mau/{k}.png") for k in ("dang_nhap", "chon_kenh", "sai_mk", "xac_minh_email")}
M._mau.update(np.load(os.path.expanduser("~/SacNuocAutoClick/tao_phong_mau.npz")))
O_TK, O_MK, NUT_DN = (448, 457), (448, 482), (454, 559)
# giữ phím / cách giữa 2 phím: game (cửa sổ nằm sau) đọc phím theo khung hình chậm, bấm nhanh là mất / gộp ký tự
GIU, CACH = float(os.environ.get("GIU", "0.12")), float(os.environ.get("CACH", "0.15"))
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


class Game:
    def __init__(self, pid):
        self.pid = pid; self.wid = M.find_wid(pid); self.cmd = M.cmd_file(pid)
        if os.path.exists(f"/tmp/sacnuoc_autoclick_{pid}"): M.ONCE.add(self.cmd)
        self.ks = subprocess.Popen([os.path.expanduser("~/SacNuocAutoClick/key"), "stream"], stdin=subprocess.PIPE, text=True)

    def anh(self):
        a = M.grab_raw(self.wid)
        return a if a is not None and a.shape[:2] == (632, 800) else None

    def bam(self, x, y): M.click(self.cmd, x, y)

    def _w(self, c, d): self.ks.stdin.write(f"{self.pid} {c} {d}\n"); self.ks.stdin.flush()

    def phim(self, code, shift=False):
        if shift: self._w(56, 1); time.sleep(0.03)
        self._w(code, 1); time.sleep(GIU); self._w(code, 0); time.sleep(0.03)
        if shift: self._w(56, 0)
        time.sleep(CACH)

    def co_chu(self, y):
        """Ô nhập ở dòng y (457 tài khoản / 482 mật khẩu) đang có chữ không: đếm điểm tối trong ô."""
        a = self.anh()
        return a is not None and int((a[y - 7:y + 8, 404:492].max(axis=2) < 120).sum()) > 15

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


def man(g):
    """Màn đang hiện: dang_nhap / chon_kenh / sanh / phong / None."""
    a = g.anh()
    if a is None: return None
    if float(cv2.matchTemplate(a[535:583, 390:518], MAU["dang_nhap"], cv2.TM_CCOEFF_NORMED).max()) > 0.9: return "dang_nhap"
    if float(cv2.matchTemplate(a[148:198, 468:572], MAU["chon_kenh"], cv2.TM_CCOEFF_NORMED).max()) > 0.9: return "chon_kenh"
    if float(np.abs(a[101:125, 272:296].astype(np.int16) - M._mau["b0_0"]).mean()) < 10: return "sanh"
    b = M.grab(g.wid)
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


def dang_nhap(g, nick):
    m = man(g)
    log(f"màn đang hiện: {m}")
    if m == "dang_nhap":
        # đưa CHỮ THƯỜNG: chữ hoa đưa thẳng vào ô thì máy chủ báo sai (thử 15/12/2026); gõ tay thì hoa / thường như nhau
        t0 = time.perf_counter()
        for lan in range(3):
            # tab vừa mở có lúc game chưa nhận cú bấm / chữ: nhìn lại từng ô, ô mật khẩu vẫn trống = chữ rơi nhầm ô
            # (thấy 15/12/2026: mật khẩu vào ô tài khoản) -> xoá cả hai, làm lại
            g.bam(*O_TK); time.sleep(0.1); g.go(nick["tai_khoan"].lower(), O_TK[1])
            g.bam(*O_MK); time.sleep(0.15); g.go(nick["mat_khau"].lower(), O_MK[1])
            if g.co_chu(O_TK[1]) and g.co_chu(O_MK[1]): break
            log(f"  ô chưa đúng (lần {lan + 1}) -> xoá, điền lại")
            g.bam(*O_MK); time.sleep(0.1); g.xoa_o(34); g.bam(*O_TK); time.sleep(0.1); g.xoa_o(34); time.sleep(0.3)
        else:
            log("điền không được ô tài khoản / mật khẩu"); LOI[0] = "không điền được ô (thử lại)"; return False
        log(f"điền xong sau {time.perf_counter() - t0:.1f}s")
        g.bam(*NUT_DN); log(f"đã gõ tài khoản '{nick['ten']}' + mật khẩu, bấm ĐĂNG NHẬP")
        end = time.perf_counter() + 20; m = None
        while time.perf_counter() < end:
            a = g.anh()
            if a is not None and float(cv2.matchTemplate(a[550:590, 270:420], MAU["sai_mk"], cv2.TM_CCOEFF_NORMED).max()) > 0.8:
                log("game báo: Sai tên đăng nhập hoặc mật khẩu -> kiểm lại tài khoản / mật khẩu trong app (game không phân biệt hoa / thường)")
                LOI[0] = "sai tài khoản / mật khẩu"; return False
            if a is not None and float(cv2.matchTemplate(a[550:590, 220:440], MAU["xac_minh_email"], cv2.TM_CCOEFF_NORMED).max()) > 0.8:
                log("game báo: Hãy xác minh email tại id.boomviet.com để chơi tiếp -> nick này phải xác minh email trước")
                LOI[0] = "chưa xác minh email (id.boomviet.com)"; return False
            m = man(g)
            if m in ("chon_kenh", "sanh", "phong"): break
            time.sleep(0.15)
        if m not in ("chon_kenh", "sanh", "phong"): log(f"đăng nhập chưa xong sau 20 s (màn: {m}; mạng?)"); return False
    if m == "chon_kenh":
        k = nick.get("kenh", 6); g.bam(*KENH[k]); log(f"bấm Kênh {k}")
        m = cho_man(g, ("sanh", "phong"), 10)
    log(f"xong: {m}")
    return m in ("sanh", "phong")


SESSION = os.path.expanduser("~/Library/Application Support/BoomViet/data/BoomViet/session.txt")


def cac_game():
    """{PID: file lệnh} của các game đang chạy."""
    out = subprocess.run(["/usr/bin/pgrep", "-f", "SacNuocOnline.app/Contents/MacOS"], capture_output=True, text=True).stdout
    return {int(p): M.cmd_file(int(p)) for p in out.split()}


def mo_tab_moi():
    """Xoá trắng phiên đăng nhập đã lưu (tab mới khỏi tự vào nick cũ, đá tab cũ), mở tab mới bằng dylib BomberTool,
    chờ tới màn đăng nhập. Trả PID hoặc None."""
    truoc = cac_game()
    dung = {os.path.basename(f) for f in truoc.values() if f}
    n = next(k for k in range(1, 50) if ("command.txt" if k == 1 else f"command{k}.txt") not in dung)
    if os.path.exists(SESSION): open(SESSION, "w").close()
    log(f"mở tab mới (bản {n})")
    subprocess.run(["/bin/zsh", os.path.expanduser("~/BomberTool/dylib/mo_game.sh"), str(n)], capture_output=True)
    end = time.perf_counter() + 30; pid = None
    while time.perf_counter() < end and pid is None:
        moi = set(cac_game()) - set(truoc)
        pid = next((p for p in moi if os.path.exists(f"/tmp/sacnuoc_autoclick_{p}")), None)
        time.sleep(0.3)
    if pid is None: log("không thấy tab mới mở lên"); return None
    end = time.perf_counter() + 45
    while time.perf_counter() < end:
        try:
            g = Game(pid); m = man(g); g.dong()
            if m in ("dang_nhap", "chon_kenh", "sanh"):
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


if __name__ == "__main__":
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
    khoa = open(f"/tmp/sacnuoc_dang_nhap_{pid}.lock", "w")
    try: fcntl.flock(khoa, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError: log(f"tab {pid} đang đăng nhập dở, bỏ qua lần bấm này"); sys.exit(1)
    if not chuot.co_go(pid) and "--thu" not in sys.argv:
        log(f"tab {pid} mở bằng dylib cũ (gõ chữ sẽ sai vì bộ gõ Telex): tắt tab này, mở lại bằng nút \"Mở thêm 1 tab game\" của app")
        sys.exit(1)
    _g = Game(pid)
    try:
        if "--thu" in sys.argv: log(f"màn đang hiện: {man(_g)}"); sys.exit(0)
        ds = json.load(open(f"{D}/tai_khoan.json"))
        nick = next((n for n in ds if sys.argv[2] in (n.get("ten"), n.get("tai_khoan"))), None)
        if nick is None: log("không thấy nick này trong tai_khoan.json"); sys.exit(1)
        if not nick.get("tai_khoan") or not nick.get("mat_khau"): log("chưa điền tài khoản / mật khẩu trong tai_khoan.json"); sys.exit(1)
        ghi_trang_thai(nick["tai_khoan"], trang_thai="dang_dang_nhap", pid=pid)
        ok = dang_nhap(_g, nick)
        ghi_trang_thai(nick["tai_khoan"], pid=pid, **({"trang_thai": "da_dang_nhap"} if ok else {"trang_thai": "loi", "loi": LOI[0] or "đăng nhập không xong"}))
        sys.exit(0 if ok else 1)
    finally:
        _g.dong()
