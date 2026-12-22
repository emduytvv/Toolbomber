#!/usr/bin/env python3
"""Ghi phím khi tự chơi một nick, rồi phát lại ngầm vào nhiều nick (bản Mac của ToolGhiPhim Windows, cùng kiểu file).

Ghi:  python3 macro.py rec FILE SYNC TRIGGER PID [PID2]  chỉ ghi phím bấm vào bản game PID (và PID2); dừng (Ctrl+C / kill) là lưu FILE
      có PID2 = ghi cặp: PID là tab chủ, PID2 tab phụ, mỗi phím ghi kèm tab nào bấm (0 chủ, 1 phụ), chung một mốc giờ
Phát: python3 macro.py play|cap FILE SYNC TRIGGER GAP PID [PID ...]  lặp tới khi bị dừng
      macro cặp: PID theo từng cặp "chủ phụ chủ phụ ...", phím tab chủ phát vào mọi tab chủ, phím tab phụ vào mọi tab phụ;
      macro thường: mọi phím phát vào mọi PID
  SYNC 1: ghi / mỗi lần phát bắt đầu lúc đồng hồ góc phải chuyển sang TRIGGER (giây, 80 = 01:20); 0: bắt đầu ngay
  GAP   số giây nghỉ giữa hai lần phát khi macro không đồng bộ theo round
  PID   bản game; PID đầu là bản đọc đồng hồ (cửa sổ đủ cỡ 1200x932, không thu nhỏ)
File: {"trigger": 80, "sync": true, "events": [["k", giây, VK, scan, ext, nhấn?(, tab)], ["c", giây, x, y], ...]}
Phím lưu bằng mã VK của Windows nên file ghi ở Windows phát được ở Mac và ngược lại.
Click ("c", bấm nút BẮT ĐẦU lúc ghi) phát thành phím F5 ngầm (F5 = BẮT ĐẦU trong game), như bản Windows.
"""
import json, os, signal, subprocess, sys, threading, time

DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, DIR)
sys.path.insert(0, os.path.join(os.path.dirname(DIR), "BomberTool", "dylib"))
import win_game as W  # bản Windows: chụp / chuột / phím ngầm (thay Quartz + dylib + key.swift)

# mã VK Windows -> mã phím Mac
VK2MAC = {32: 49, 13: 36, 27: 53, 9: 48, 8: 51, 37: 123, 38: 126, 39: 124, 40: 125,
          16: 56, 160: 56, 161: 60, 17: 59, 162: 59, 163: 62, 18: 58, 164: 58, 165: 61}
VK2MAC.update(zip(range(65, 91), [0, 11, 8, 2, 14, 3, 5, 4, 34, 38, 40, 37, 46, 45, 31, 35, 12, 15, 1, 17, 32, 9, 13, 7, 16, 6]))  # A-Z
VK2MAC.update(zip(range(48, 58), [29, 18, 19, 20, 21, 23, 22, 26, 28, 25]))           # 0-9
VK2MAC.update(zip(range(96, 106), [82, 83, 84, 85, 86, 87, 88, 89, 91, 92]))          # số bàn phím phụ 0-9
VK2MAC.update(zip(range(112, 124), [122, 120, 99, 118, 96, 97, 98, 100, 101, 109, 103, 111]))  # F1-F12
F5 = VK2MAC[116]
MAC2VK = {}
for vk, mac in VK2MAC.items(): MAC2VK.setdefault(mac, vk)


def log(msg):
    print(time.strftime("%H:%M:%S"), msg, flush=True)


def mmss(s): return f"{s // 60:02d}:{s % 60:02d}"


signal.signal(signal.SIGTERM, lambda *_: sys.exit(0))  # bị tắt thì vẫn chạy finally: nhả phím / lưu file


class Clock(threading.Thread):
    """Đọc đồng hồ liên tục; mỗi lần thấy đồng hồ chuyển sang TRIGGER là một round mới (round += 1, round_t = lúc đó)."""

    def __init__(self, pid, trigger):
        super().__init__(daemon=True)
        self.pid, self.trigger = pid, trigger
        self.sec, self.round, self.round_t = None, 0, 0.0
        self.cv = threading.Condition()

    def run(self):
        from clock import read_window  # cần PIL: chỉ nạp khi thật sự đọc đồng hồ (chế độ --spawn chạy bằng .venv không có PIL)
        prev = None
        while True:
            t = time.perf_counter()  # ponytail: chụp cửa sổ mất 1–2 s lúc máy lag nên mốc round lệch tới chừng ấy; muốn chuẩn hơn thì đọc đồng hồ nhanh hơn
            s = read_window(self.pid)
            if s is False:  # không chụp được: giữ số cũ, không tính là đổi round
                time.sleep(1); continue
            self.sec = s
            if s == self.trigger and prev != s:
                with self.cv:
                    self.round, self.round_t = self.round + 1, t
                    self.cv.notify_all()
            prev = s
            time.sleep(0.05)


def rec(path, sync, trigger, watch):
    pair = len(watch) > 1
    def ev(t, code, down, slot):  # macro thường giữ 6 cột như bản Windows; macro cặp thêm cột tab
        return ["k", t, MAC2VK[code], 0, False, down] + ([slot] if pair else [])
    clk = Clock(watch[0], trigger)
    if sync:
        clk.start()
        log(f"chờ đồng hồ chuyển sang {mmss(trigger)} rồi mới ghi (PID {watch})...")
    p = subprocess.Popen([f"{DIR}/keyrec", *watch], stdout=subprocess.PIPE, text=True, bufsize=1)
    t0 = None if sync else time.perf_counter()
    if not sync: log("BẮT ĐẦU GHI - " + (f"tab chủ PID {watch[0]}, tab phụ PID {watch[1]}" if pair else f"vào cửa sổ game PID {watch[0]} mà chơi"))
    held, events = {}, []  # phím đang giữ -> tab đã nhấn
    try:
        for line in p.stdout:
            t = time.perf_counter()
            if line.startswith("ERR"): log(line.strip()); return
            slot, code, down = map(int, line.split())
            if code not in MAC2VK: continue
            if t0 is None and clk.round:  # round đầu tiên vừa bắt đầu: phím đang giữ lúc đó tính là nhấn ở giây 0
                t0 = clk.round_t
                events = [ev(0.0, c, True, s) for c, s in held.items()]
                log(f"round bắt đầu ({mmss(trigger)}) -> BẮT ĐẦU GHI")
            if down: held[code] = slot
            elif code in held: slot = held.pop(code)  # giữ phím rồi đổi cửa sổ: nhả về đúng tab đã nhấn
            if t0 is not None and t >= t0:
                events.append(ev(round(t - t0, 4), code, bool(down), slot))
    except (KeyboardInterrupt, SystemExit):
        pass
    finally:
        p.terminate()
        if not events:
            log("chưa ghi được phím nào, không lưu"); return
        end = events[-1][1]
        events += [ev(end, c, False, s) for c, s in held.items()]  # còn giữ phím lúc dừng: nhả ở cuối
        if not sync and events[0][1] > 0:  # không đồng bộ: cắt khoảng chờ ở đầu
            cut = events[0][1]
            for e in events: e[1] = round(e[1] - cut, 4)
            log(f"cắt {cut:.1f}s chờ ở đầu macro")
        os.makedirs(f"{DIR}/ban_ghi", exist_ok=True)  # giữ mọi bản ghi, lần ghi sau không đè mất bản trước
        keep = f"{DIR}/ban_ghi/{'cap_' if pair else ''}{time.strftime('%Y%m%d_%H%M%S')}_{events[-1][1]:.0f}s.json"
        for out in (path, keep):
            with open(out, "w", encoding="utf-8") as f:
                json.dump({"trigger": trigger, "sync": bool(sync), "events": events}, f)
        tabs = f" (chủ {sum(e[6] == 0 for e in events)}, phụ {sum(e[6] == 1 for e in events)})" if pair else ""
        log(f"dừng ghi: {len(events)} phím{tabs}, dài {events[-1][1]:.1f}s -> {os.path.basename(path)} (bản lưu: ban_ghi/{os.path.basename(keep)})")


class Abort(Exception): pass


# ---- nhận diện spawn (--spawn): map có 2 điểm spawn trên / dưới, macro ghi ở spawn TRÊN ----
# Spawn DƯỚI phát bản đảo dọc: đổi S <-> W và mũi tên xuống <-> lên (mã VK Windows), phím khác giữ nguyên.
MIRROR = {83: 87, 87: 83, 40: 38, 38: 40}


def find_wid(pid):
    """Windows: hwnd cửa sổ game của PID (thay số cửa sổ Quartz)."""
    return W.tim_cua_so(int(pid))


def grab(wid):
    """Chụp cửa sổ -> mảng BGR 932x1200 (kiểu cửa sổ Mac 1200x932), hoặc None (thu nhỏ / sai cỡ).
    Game 800x600 thì phóng nội dung lên 1,5 lần (thanh tiêu đề 32 px giữ nguyên) cho khớp toạ độ đo ở 1200x932."""
    import numpy as np
    a = W.chup(wid)
    if a is None: return None
    h, w = a.shape[:2]
    if (w, h) == (800, 600):
        a = np.vstack([np.full((32, 800, 3), 236, np.uint8), a]); w, h = 800, 632
    if (w, h) not in ((1200, 932), (800, 632)): return None
    if w == 1200: return a
    import cv2
    title = cv2.resize(np.ascontiguousarray(a[:32]), (1200, 32), interpolation=cv2.INTER_NEAREST)
    body = cv2.resize(np.ascontiguousarray(a[32:]), (1200, 900), interpolation=cv2.INTER_NEAREST)
    return np.vstack([title, body])


def spawn_side(a):
    """'tren' / 'duoi' theo mũi tên đỏ trên đầu nhân vật mình; None = chưa thấy bàn đấu / chưa chắc."""
    b = a[100:860:4, 40:920:4].astype("int16")
    if ((b[..., 0] > b[..., 2] + 40) & (b[..., 0] > b[..., 1] + 15)).mean() > 0.15: return None  # còn xanh giao diện: chưa vào trận
    r = a[93:873, 30:930]
    red = (r[..., 2] > 200) & (r[..., 1] < 70) & (r[..., 0] < 70)
    top, bot = int(red[:390].sum()), int(red[390:].sum())  # bàn 780 px cao, nửa trên / nửa dưới
    if max(top, bot) < 300 or min(top, bot) * 4 > max(top, bot): return None
    return "tren" if top > bot else "duoi"


def in_room(a):  # phòng chờ: nút BẮT ĐẦU màu cam
    r = a[785:850, 780:1050]
    return ((r[..., 2] > 200) & (r[..., 1] > 80) & (r[..., 1] < 190) & (r[..., 0] < 90)).mean() > 0.3


def wait_room(pid, timeout=180.0):
    """Chờ game về phòng chờ trước khi bấm F5: trận trước hỏng (macro trượt) thì chờ nó kết thúc, khỏi bấm F5 giữa trận
    và khỏi nhận nhầm bàn đấu của trận trước đang hiện kết quả. 180 s: đủ cho trận chạy hết giờ."""
    wid, end = find_wid(int(pid)), time.perf_counter() + timeout
    while time.perf_counter() < end:
        a = grab(wid) if wid else None
        if a is not None and in_room(a): return True
        time.sleep(0.2)
    return False


def snap(pid, tag):
    """Lỗi nhận diện: lưu ảnh cửa sổ lúc đó vào spawn_log/ để xem lại (giữ 50 ảnh mới nhất)."""
    try:
        import cv2, glob
        wid = find_wid(int(pid)); a = grab(wid) if wid else None
        if a is None: return
        d = f"{DIR}/spawn_log"; os.makedirs(d, exist_ok=True)
        cv2.imwrite(f"{d}/{time.strftime('%Y%m%d_%H%M%S')}_{tag}.jpg", a)
        for f in sorted(glob.glob(f"{d}/*.jpg"))[:-50]: os.remove(f)
    except Exception as ex:
        log(f"không lưu được ảnh lỗi: {ex}")


BOARD = {}  # pid -> perf_counter lúc đầu tiên thấy bàn đấu của lần detect gần nhất


def detect(pids, timeout=8.0, refire=None):
    """Chờ tới khi mỗi PID cho cùng một kết quả 2 khung liền; trả {pid: 'tren'|'duoi'} (PID không nhận ra thì thiếu).
    refire(pid): gọi khi sau F5 1,5 s mà PID vẫn ở phòng chờ (game thỉnh thoảng bỏ qua F5) -> bấm F5 lại."""
    res, last, t0 = {}, {}, time.perf_counter()
    BOARD.clear()
    end, fired, nfire = t0 + timeout, {p: t0 for p in pids}, {p: 0 for p in pids}
    wids = {p: find_wid(int(p)) for p in pids}
    while len(res) < len(pids) and time.perf_counter() < end:
        for p in pids:
            if p in res or wids[p] is None: continue
            a = grab(wids[p])
            if refire and nfire[p] < 2 and a is not None and time.perf_counter() - fired[p] > 1.5 and in_room(a):
                log(f"PID {p}: F5 chưa ăn (vẫn ở phòng chờ) -> bấm F5 lại"); refire(p)  # tối đa 2 lần mỗi trận
                nfire[p] += 1; fired[p] = time.perf_counter(); end = max(end, fired[p] + 4.0)
            s = spawn_side(a) if a is not None else None
            if s and p not in BOARD: BOARD[p] = time.perf_counter()  # lúc đầu tiên thấy bàn đấu (để neo giờ macro)
            if s and last.get(p) == s: res[p] = s
            last[p] = s
        time.sleep(0.05)
    return res


# ---- tạo lại phòng (--spawn, cửa sổ 800x632): hết macro -> chờ THẮNG (tối đa 3 s, không thấy thì bỏ trận) -> THOÁT RA
# -> TẠO PHÒNG -> ĐẤU TRƯỜNG -> XÁC NHẬN -> ô trống (thêm máy) -> CHỌN BẢN ĐỒ -> cuộn xuống -> Đấu loại 2 -> XÁC NHẬN.
# Bấm bằng bộ tự bấm trong game (file lệnh AUTOCLICK_FILE). Trước mỗi cú bấm chờ vùng quanh nút khớp ảnh mẫu
# (tao_phong_mau.npz, mẩu 24x24 chụp ngày 14/12/2026), quá 5 s thì thôi. Toạ độ của cửa sổ 800x632.
REMAKE = [  # (tên, điểm bấm, các điểm phải khớp mẫu b<i>_<j>)
    ("TẠO PHÒNG", (284, 113), [(284, 113)]),
    ("ĐẤU TRƯỜNG", (546, 280), [(546, 214), (680, 214)]),
    ("XÁC NHẬN", (341, 510), [(546, 214), (341, 510)]),
    ("ô trống -> thêm máy", (75, 318), [(75, 318), (181, 237)]),
    ("CHỌN BẢN ĐỒ", (706, 484), [(75, 382), (706, 484)]),
    ("cuộn xuống", (637, 460), [(245, 122), (400, 216)]),
    ("Đấu loại 2", (398, 384), [(400, 342), (400, 412)]),
    ("XÁC NHẬN", (340, 547), [(560, 384)]),  # chỉ cần dòng Đấu loại 2 sáng: vừa thêm máy thì dòng nhắc
]                                         # "Đấu với máy..." đè lên nút XÁC NHẬN ~1,7 s, nút vẫn bấm được
# bấm nối tiếp, không chờ màn: chỉ là thao tác trong bảng (chọn thẻ / chọn map rồi XÁC NHẬN), game xử lý cú bấm theo
# thứ tự. Không nối "Đấu loại 2": mở lại game thì nhóm Đấu loại bị thu, bấm mù sẽ chọn nhầm map
# bước cuối kiểm tra phòng đã có máy (nối "CHỌN BẢN ĐỒ" ngay sau ô trống đã thử: không nhanh hơn)
CHAIN = {2, 7}
BOT_PTS = [(75, 382)]  # nhãn "[Máy] Zom Kang" ở ô hàng dưới (mẫu b4_0)
EXIT_XY = (717, 609)  # THOÁT RA trong trận. Ở phòng chờ chỗ này là nút Tin nhắn: chỉ bấm khi chắc đang trong trận
CONFIRM_XY, CONFIRM_PTS = (340, 427), [(270, 241)]  # ĐỒNG Ý của bảng hỏi thoát trận (mẫu dy_<j>)
# bảng NHẬN KỸ NĂNG (quà hết trận, chọn 1 trong 3 lá): mẫu qua_0 = tiêu đề, cắt từ ảnh lỗi jpg nên ngưỡng nới 30
GIFT_PTS, GIFT_CARD, GIFT_OK = [(395, 296)], (271, 411), (397, 483)
# mở lại game thì nhóm "Đấu loại" trong CHỌN BẢN ĐỒ bị thu: mẫu dl_0 = dấu "+" của nhóm (đã cuộn xuống cuối).
# Gặp thì bấm "+" rồi bấm rãnh cuộn lần nữa. Ngưỡng chặt 4: nhóm đã mở (dấu "-") chỉ lệch 11,9
DL_PTS, DL_PLUS = [(340, 413)], (333, 413)
_mau = {}


def grab_raw(wid):
    """Chụp cửa sổ cỡ thật kiểu Mac (1200x932 hoặc 800x632: client + 32 dòng tiêu đề giả) -> mảng BGR hoặc None."""
    import numpy as np
    a = W.chup(wid)
    if a is not None and a.shape[:2] == (600, 800):
        a = np.vstack([np.full((32, 800, 3), 236, np.uint8), a])
    return a


def grab8(wid):
    """Ảnh 800x632 để đọc (cửa sổ 1200 thu về bằng cua_so.ve_800), hoặc None. Code đo ở 800 (remake, BOT 2000) dùng hàm này."""
    import cua_so
    a, lon = cua_so.sang_800(grab_raw(wid))
    return a if lon is not None else None


def is_lon(wid):
    """Cửa sổ game là 1200x900 (True) hay 800x600 (False)."""
    w, h = W._client(wid)
    return w >= 1000


def click8(cmd, x, y):
    """Bấm theo toạ độ đo ở cửa sổ 800x632 (đổi sang cửa sổ thật nếu game 1200x900)."""
    import cua_so
    click(cmd, *cua_so.toa_do(x, y, is_lon(cmd)))


def in_match(a):  # nút THOÁT RA xanh của màn trận (800x632)
    c = a[597:622, 650:785].reshape(-1, 3).mean(0)
    return abs(c[0] - 222) < 15 and abs(c[1] - 154) < 15 and abs(c[2] - 88) < 15


def won(a):  # chữ "THẮNG !!" xanh giữa bàn (trận thường kể cả tia nước: 0%; khung đầu của chữ: 2%, đủ chữ: 14–20%)
    r = a[270:340, 150:500]  # chỉ tin khi in_match: sảnh / bảng khác cũng có màu này
    return ((r[..., 0] > 220) & (r[..., 1] > 190) & (r[..., 2] < 190)).mean() > 0.015



def cmd_file(pid):
    """Windows: "file lệnh" của bản Mac giờ chính là hwnd cửa sổ game (bấm thẳng bằng win_game)."""
    return W.tim_cua_so(int(pid))


def click(cmd, x, y):
    """Bấm trái đúng 1 lần, toạ độ cửa sổ thật kiểu Mac (gồm 32 px tiêu đề). cmd = hwnd."""
    W.bam(cmd, x, y)


def co_dylib(pid):
    """Bản Mac kiểm /tmp/sacnuoc_autoclick_<pid>. Windows: luôn bấm được (móc GetCursorPos)."""
    return True


ONCE = set()  # giữ cho code cũ (bản Windows bấm luôn 1 lần)


class _KeyIn:
    """Thay stdin của tiến trình `key stream` (Mac): mỗi dòng "PID MÃ_MAC 1|0" -> gửi phím ngầm vào game PID."""
    def __init__(self): self.buf = ""; self.hw = {}

    def write(self, s):
        self.buf += s
        while "\n" in self.buf:
            line, self.buf = self.buf.split("\n", 1)
            f = line.split()
            if len(f) != 3: continue
            pid, code, down = int(f[0]), int(f[1]), f[2] == "1"
            vk = MAC2VK.get(code)
            if vk is None: continue
            h = self.hw.get(pid)
            if not h or not W.con_song(h): h = self.hw[pid] = W.tim_cua_so(pid)
            if h: W.phim(h, vk, down)

    def flush(self): pass
    def close(self): pass


class KeyStream:
    """Thay subprocess.Popen([".../key", "stream"]): có .stdin.write / .flush / .close, .wait, .terminate."""
    def __init__(self): self.stdin = _KeyIn()
    def wait(self, timeout=None): return 0
    def terminate(self): pass
    def poll(self): return None


def remake(pid):
    """Thắng (hoặc hết macro) -> THOÁT RA -> tạo phòng Đấu trường + máy + Đấu loại 2. True = xong, phòng sẵn sàng."""
    import numpy as np
    cmd, wid = cmd_file(pid), find_wid(int(pid))
    if not cmd or not wid: log(f"PID {pid}: không thấy cửa sổ game"); return False
    if not _mau: _mau.update(np.load(f"{DIR}/tao_phong_mau.npz"))
    # Windows: ảnh đọc là 800x632 (cửa sổ 1200 thu về), bấm theo toạ độ 800 (click8 đổi sang cửa sổ thật)
    grab_raw, click = grab8, click8
    a = grab_raw(wid)
    if a is None or a.shape[:2] != (632, 800): log(f"PID {pid}: không chụp được cửa sổ game (thu nhỏ / sai cỡ)"); return False
    t0 = time.perf_counter()
    while time.perf_counter() - t0 < 3.0 and a is not None and in_match(a) and not won(a):
        time.sleep(0.05); a = grab_raw(wid)
    if a is not None and in_match(a):
        win = won(a)
        click(cmd, *EXIT_XY)
        msg = "THẮNG -> THOÁT RA" if win else "3 s chưa thấy THẮNG -> bỏ trận, THOÁT RA"
    elif (r := grab(wid)) is not None and in_room(r):
        log(f"PID {pid}: đã ở phòng chờ, không tạo lại phòng"); return True
    else:
        msg = "không thấy màn trận"
    import cua_so
    lon = is_lon(wid)

    def match(a, pts, key, th=10, cur=None):
        """Vùng 24x24 quanh từng điểm khớp mẫu (cua_so.khop_mau). cur = điểm vừa bấm: game vẽ con trỏ (~27 px) xuống-phải từ đó
        -> thử thêm cách bỏ phần ấy. 18/12/2026: game 3.1.4 nút CHỌN BẢN ĐỒ / nhãn [Máy] lệch 10,1 / 11,7 (ngưỡng 10) nên
        bản cũ "chờ 'CHỌN BẢN ĐỒ' quá 6 s"; giờ lệch sát ngưỡng mà hình giống thì nhận."""
        if a is None or a.shape[:2] != (632, 800): return False
        for j, (x, y) in enumerate(pts):
            m = _mau[f"{key}_{j}"]
            if cua_so.khop_mau(a, m, x, y, lon, th): continue
            if not cur: return False
            d = np.abs(a[y - 12:y + 12, x - 12:x + 12].astype(np.int16) - m).mean(2)
            ok = np.ones_like(d, bool)
            ok[max(0, cur[1] - 3 - (y - 12)):max(0, cur[1] + 30 - (y - 12)), max(0, cur[0] - 3 - (x - 12)):max(0, cur[0] + 30 - (x - 12))] = False
            d = d[ok]
            if d.size >= 100 and float(d.mean()) >= th: return False
        return True

    def ready(i, a):  # màn đã sẵn cho bước i; i == len(REMAKE): đã vào phòng chờ (nút BẮT ĐẦU)
        if i < len(REMAKE): return match(a, REMAKE[i][2], f"b{i}")
        r = grab(wid); return r is not None and in_room(r) and match(a, BOT_PTS, "b4")  # phòng chờ + đã có máy

    last, start, t_dy, t_qua = EXIT_XY, 0, 0.0, 0.0  # last = cú bấm gần nhất: game thỉnh thoảng nuốt cú bấm -> bấm lại
    import chon_map  # Windows / game 3.1.1: chọn Đấu loại 2 bằng chữ thay cho 3 bước bấm mù 5-7
    if msg == "không thấy màn trận":  # đang dở giữa chừng (lần trước hỏng): làm tiếp từ bước đang hiện
        a = grab_raw(wid)
        if a is not None and chon_map.bang_mo(a): start = 5
        else: start = next((i for i in reversed(range(5)) if ready(i, a)), 0)
        if start: msg += f", đang ở bước '{REMAKE[start][0]}'"
    for i in range(start, len(REMAKE) + 1):
        if 5 <= i < len(REMAKE):   # bảng CHỌN BẢN ĐỒ: chọn Đấu loại 2 bằng chữ rồi XÁC NHẬN (bước 6, 7 gộp vào đây)
            if i > 5: continue
            if not chon_map.chon(lambda: grab_raw(wid), lambda x, y: click(cmd, x, y), "dl2",
                                 log=lambda s: log(f"PID {pid}: {s}")):
                log(f"PID {pid}: {msg}; không chọn được Đấu loại 2 (ảnh: spawn_log/)"); snap(pid, "chon_map"); return False
            last = chon_map.XAC_NHAN; continue
        name = REMAKE[i][0] if i < len(REMAKE) else "phòng chờ"
        t1 = t2 = time.perf_counter()
        while not (i in CHAIN and i > start):  # bước nối: bấm luôn, khỏi chờ chụp thấy màn
            a = grab_raw(wid)
            if ready(i, a): break
            # bảng hỏi / bảng quà còn hiện lúc đang mờ dần: bấm xong thì 1,5 s không bấm lại bảng đó, kẻo cú bấm rơi xuống
            # danh sách phòng ở sảnh (vào nhầm phòng người khác)
            if i == 0 and time.perf_counter() - t_dy > 1.5 and match(a, CONFIRM_PTS, "dy"):  # trận chưa xong: game hỏi "Bạn có chắc muốn thoát khỏi trận đấu?"
                click(cmd, *CONFIRM_XY); t_dy = t2 = time.perf_counter(); continue
            if i == 6 and match(a, DL_PTS, "dl", 4):  # nhóm Đấu loại đang thu -> mở ra, cuộn xuống cuối lại
                log(f"PID {pid}: nhóm Đấu loại đang thu -> bấm '+', cuộn lại")
                click(cmd, *DL_PLUS); time.sleep(0.3); last = REMAKE[5][1]; click(cmd, *last)
                t1 = t2 = time.perf_counter(); continue
            if time.perf_counter() - t_qua > 1.5 and match(a, GIFT_PTS, "qua", 30):  # thỉnh thoảng hết trận có bảng NHẬN KỸ NĂNG (chọn 1 trong 3 lá)
                log(f"PID {pid}: bảng NHẬN KỸ NĂNG -> chọn lá đầu, XÁC NHẬN")
                click(cmd, *GIFT_CARD); time.sleep(0.6); click(cmd, *GIFT_OK)
                t_qua = t1 = t2 = time.perf_counter(); continue
            if i == len(REMAKE) and time.perf_counter() - t2 > 1.5 and not match(a, BOT_PTS, "b4") \
                    and (r := grab(wid)) is not None and in_room(r):  # vào phòng rồi mà chưa có máy -> thêm máy lại
                log(f"PID {pid}: phòng chưa có máy -> bấm ô trống lại")
                click(cmd, *REMAKE[3][1]); t2 = time.perf_counter(); continue
            if time.perf_counter() - t2 > 1.5 and (  # 1,5 s mà vẫn ở màn của cú bấm trước: game nuốt cú bấm -> bấm lại
                    match(a, REMAKE[i - 1][2], f"b{i - 1}", cur=last) if i else a is not None and in_match(a)):
                log(f"PID {pid}: bấm '{REMAKE[i - 1][0] if i else 'THOÁT RA'}' không ăn -> bấm lại")
                click(cmd, *last); t2 = time.perf_counter(); continue
            if time.perf_counter() - t1 > 6.0:
                log(f"PID {pid}: {msg}; chờ '{name}' quá 6 s -> thôi tạo phòng (ảnh: spawn_log/)")
                snap(pid, "tao_phong_" + str(i)); return False
            time.sleep(0.02)  # chụp ~15 ms: nghỉ ngắn để bấm ngay khi màn sẵn
        if i < len(REMAKE):
            last = REMAKE[i][1]; click(cmd, *last)
    log(f"PID {pid}: {msg} -> đã tạo phòng Đấu loại 2 ({time.perf_counter() - t0:.1f}s)")
    return True


LUI_SANH = (116, 615)   # nút "←" ở phòng chờ: về sảnh (ban_do.py dùng, thử 16/12/2026)
KET_TOI_DA = 3          # số lần liền bấm F5 mà kẹt ở phòng chờ (đã sửa phòng mỗi lần) thì thôi treo tab đó
LAC_TOI_DA = 4          # số trận liền vào được trận mà không nhận ra spawn (map lạ) thì thôi treo tab đó


def chon_nhan_vat(pid):
    """Phòng chờ: nhân vật phải là Thiên Sứ (người dùng chốt 18/12/2026). True = đúng / đã chọn được."""
    import nhan_vat
    cmd, wid = cmd_file(pid), find_wid(int(pid))
    if not cmd or not wid: return False
    return nhan_vat.chon(lambda: grab8(wid), lambda x, y: click8(cmd, x, y), log=lambda s: log(f"PID {pid}: {s}"))


def sua_phong(pid, lan):
    """Bấm F5 mà game vẫn ở phòng chờ (18/12/2026, game 3.1.4: phòng KHÔNG CÓ MÁY + map "Làng - ngẫu nhiên" -> F5 không
    vào trận, bản cũ thấy "đã ở phòng chờ" là thôi nên lặp mãi). Sửa: (1) ban_do.py: chọn Đấu loại 2 + thêm máy trong
    phòng này; (2) không được thì "←" ra sảnh, tạo phòng mới như sau mỗi trận. Xong thì kiểm nhân vật. True = phòng đã sửa."""
    log(f"PID {pid}: bấm F5 mà vẫn ở phòng chờ (phòng thiếu máy / sai map / có bảng che?) -> sửa phòng (lần {lan}/{KET_TOI_DA})")
    snap(pid, "ket_phong_cho")
    f = os.path.join(os.path.dirname(DIR), "BomberTool", "treo", "ban_do.py")
    try:
        r = subprocess.run([sys.executable, "-I", "-X", "utf8", f, str(pid)], capture_output=True, text=True, encoding="utf-8",
                           errors="replace", creationflags=0x08000000, timeout=90)
        for dong in r.stdout.splitlines()[-10:]: log(f"PID {pid}:   " + dong)
        ok = r.returncode == 0
    except Exception as ex:
        log(f"PID {pid}: chạy ban_do.py lỗi: {ex}"); ok = False
    if not ok:
        log(f"PID {pid}: sửa trong phòng không được -> '←' ra sảnh, tạo phòng mới")
        cmd, wid = cmd_file(pid), find_wid(int(pid))
        if not cmd or not wid: log(f"PID {pid}: không thấy cửa sổ game"); return False
        import chon_map
        a = grab8(wid)
        if a is not None and chon_map.bang_mo(a): click8(cmd, *chon_map.HUY); time.sleep(0.8)   # bảng CHỌN BẢN ĐỒ che nút
        click8(cmd, *LUI_SANH)
        end = time.perf_counter() + 8
        while time.perf_counter() < end:
            r8 = grab(wid)
            if r8 is not None and not in_room(r8): break
            time.sleep(0.2)
        else:
            log(f"PID {pid}: bấm '←' mà chưa ra sảnh (ảnh: spawn_log/)"); snap(pid, "khong_ra_sanh"); return False
        time.sleep(0.8)
        ok = remake(pid)
    if not ok: return False
    if not chon_nhan_vat(pid): return False
    log(f"PID {pid}: đã sửa phòng")
    return True


def watch_win(pids, stop):
    """Luồng nền: chụp các PID liên tục, khi PID nào cũng đang trong trận và có chữ THẮNG thì bật cờ (Event) trả về."""
    import threading
    ev, wids = threading.Event(), {p: find_wid(int(p)) for p in pids}

    def run():
        while not stop.is_set():
            if all(w and (a := grab8(w)) is not None and in_match(a) and won(a)
                   for w in wids.values()):
                ev.set(); return
            time.sleep(0.03)
    threading.Thread(target=run, daemon=True).start()
    return ev


def slot(e): return e[6] if e[0] == "k" and len(e) > 6 else 0  # tab của phím trong macro cặp: 0 chủ, 1 phụ


def play(path, sync, trigger, gap, pids, spawn=False, taophong=False):
    """taophong (tab BOT 800, cần spawn): thấy THẮNG là dừng macro, rồi THOÁT RA + tạo lại phòng Đấu loại 2 thay cho nghỉ gap."""
    taophong = taophong and spawn
    m = json.load(open(path, encoding="utf-8"))
    keys = [e for e in m["events"] if e[0] == "c" or e[0] == "k" and e[2] in VK2MAC]
    other = len(m["events"]) - len(keys)
    if not keys: log("macro không có phím nào để phát"); return
    clicks = sum(e[0] == "c" for e in keys)
    pair = any(slot(e) for e in keys)
    if pair and (not pids or len(pids) % 2): log("macro cặp: mỗi cặp cần đủ 2 tab (chủ, phụ)"); return
    to = lambda e: tuple(pids[slot(e)::2]) if pair else tuple(pids)  # tab nhận phím này; nhiều cặp: chủ, phụ, chủ, phụ...
    f5 = clicks + sum(e[0] == "k" and e[2] == 116 and e[5] for e in keys)  # bấm F5 thật + click BẮT ĐẦU của bản Windows
    log(f"macro {os.path.basename(path)}: {len(keys) - clicks} phím, {f5} lần F5 (BẮT ĐẦU), dài {keys[-1][1]:.1f}s"
        + (f", bỏ {other} phím lạ" if other else "")
        + (" -> " + "; ".join(f"cặp {i // 2 + 1}: chủ {pids[i]}, phụ {pids[i + 1]}" for i in range(0, len(pids), 2))
           if pair else f" -> PID {', '.join(pids)}"))
    out = KeyStream()  # Windows: gửi phím ngầm bằng PostMessage (thay tiến trình key stream của Mac)

    def send(code, down, dest):
        out.stdin.write("".join(f"{p} {code} {int(down)}\n" for p in dest)); out.stdin.flush()

    # --spawn: phần trước = tới hết lần bấm F5 đầu tiên (nhấn + nhả); phần sau mới nhận diện rồi phát bản gốc / bản đảo
    body = 0
    if spawn:
        if pair: log("--spawn không dùng cho macro cặp"); return
        i5 = next((i for i, e in enumerate(keys) if e[0] == "c" or e[2] == 116 and e[5]), None)
        if i5 is not None:
            body = i5 + 1 if keys[i5][0] == "c" else next(
                (j + 1 for j in range(i5 + 1, len(keys)) if keys[j][0] == "k" and keys[j][2] == 116 and not keys[j][5]), i5 + 1)
        log(f"nhận diện spawn: {'sau F5' if i5 is not None else 'ngay đầu macro (không có F5)'}; "
            f"TRÊN = macro gốc, DƯỚI = đảo S<->W, lên<->xuống")

    clk = Clock(pids[0], trigger)
    if sync: clk.start()
    done, n = 0, 0
    # BOT 800 (Windows, người dùng chốt 16/12/2026): đang treo mà hết món thì ra shop mua tiếp 2 × 999. Món về 0 là ô vật
    # phẩm trống luôn -> chạy lại treo/chuan_bi.py (mua món < 1000, xếp ô, chọn lại Đấu loại 2) mỗi KIEM_DO giây (30 phút).
    # Người dùng chốt 16/12/2026: chỉ kiểm theo giờ, KHÔNG kiểm theo số trận thua (KIEM_THUA=0 = tắt; đặt số > 0 để bật lại).
    KIEM_DO, KIEM_THUA = float(os.environ.get("KIEM_DO", "1800")), int(os.environ.get("KIEM_THUA", "0"))
    t_kiem, thua = time.perf_counter(), {p: 0 for p in pids}
    ket_lien = {p: 0 for p in pids}   # số lần liền bấm F5 mà vẫn ở phòng chờ (18/12/2026)
    lac_lien = {p: 0 for p in pids}   # số lần liền vào trận mà không nhận ra spawn (map lạ: chọn map hỏng) (18/12/2026)

    def chuan_bi(p, ly_do):
        log(f"PID {p}: {ly_do} -> kiểm / mua đồ, xếp ô (chuan_bi.py)")
        f = os.path.join(os.path.dirname(DIR), "BomberTool", "treo", "chuan_bi.py")
        r = subprocess.run([sys.executable, "-I", "-X", "utf8", f, str(p), "bot800"], capture_output=True, text=True,
                           encoding="utf-8", errors="replace", creationflags=0x08000000)
        for dong in r.stdout.splitlines()[-12:]: log("  " + dong)
        log(f"PID {p}: chuẩn bị {'xong' if r.returncode == 0 else 'CHƯA ĐỦ ĐỒ (mã ' + str(r.returncode) + ')'}")
        thua[p] = 0
    while True:
        if taophong and not sync:
            if time.perf_counter() - t_kiem > KIEM_DO:
                for p in pids: chuan_bi(p, f"đã {KIEM_DO / 60:.0f} phút")
                t_kiem = time.perf_counter()
            for p in pids:
                if KIEM_THUA and thua[p] >= KIEM_THUA: chuan_bi(p, f"{thua[p]} trận liền không thắng (hết đồ?)")
        if sync:
            log(f"chờ đồng hồ chuyển sang {mmss(trigger)}...")
            with clk.cv: clk.cv.wait_for(lambda: clk.round > done)
            done, t0 = clk.round, clk.round_t
        else:
            if taophong:
                for p in pids:  # chưa ở phòng chờ (kẹt ở sảnh, bảng quà, lần tạo phòng trước hỏng...) -> tạo phòng luôn
                    wid = find_wid(int(p)); r = grab(wid) if wid else None
                    if r is not None and not in_room(r):
                        log(f"PID {p}: chưa ở phòng chờ -> tạo phòng"); remake(p)
                w0 = time.perf_counter()
                if not wait_room(pids[0]): log("3 phút chưa thấy phòng chờ -> vẫn phát (ảnh lúc đó: spawn_log/)"); snap(pids[0], "khong_thay_phong")
                elif time.perf_counter() - w0 > 1: log(f"đã về phòng chờ (chờ {time.perf_counter() - w0:.1f}s - trận trước chưa xong, có thể macro bị trượt)")
            t0 = time.perf_counter()
        n += 1
        log(f"phát lần {n}")
        held, side, win, stop = set(), {}, None, __import__("threading").Event()
        ket = set()   # tab bấm F5 mà vẫn ở phòng chờ lần này -> sửa phòng thay cho tạo lại
        lac = set()   # tab vào trận mà không nhận ra spawn (map lạ)
        try:
            for i, e in enumerate(keys):
                if spawn and i == body:
                    t_det = time.perf_counter()
                    refired = []  # game bỏ qua F5 -> bấm lại: tính giờ macro từ lần F5 mới
                    side = detect(pids, refire=None if i5 is None else lambda p: (
                        refired.append(time.perf_counter()), send(F5, True, (p,)), time.sleep(0.05), send(F5, False, (p,))))
                    if refired and i5 is not None: t0 = refired[-1] - keys[i5][1]
                    if BOARD: log(f"thấy bàn đấu sau F5 {min(BOARD.values()) - t0:.2f}s")
                    late = time.perf_counter() - (t0 + e[1])
                    if late > 0: t0 += late  # nhận diện chậm hơn phím đầu: lùi cả phần sau, không bỏ phím
                    for p in pids:
                        log(f"PID {p}: " + ({"tren": "spawn TRÊN -> macro gốc", "duoi": "spawn DƯỚI -> macro đảo"}[side[p]]
                                             if p in side else "không nhận ra spawn -> bỏ lần này")
                            + f" ({time.perf_counter() - t_det:.1f}s" + (f", trễ {late:.1f}s" if late > 0 else "") + ")")
                        if p not in side:
                            snap(p, "khong_nhan_ra_spawn")
                            wid_p = find_wid(int(p)); r_p = grab(wid_p) if wid_p else None
                            if r_p is not None and in_room(r_p): ket.add(p)
                            elif r_p is not None and spawn_side(r_p) is None and (g8 := grab8(wid_p)) is not None and in_match(g8): lac.add(p)
                    if not side: raise Abort("không nhận ra spawn ở nick nào -> dừng lần này")
                    win = watch_win(list(side), stop) if taophong else None  # thấy THẮNG ở mọi nick -> bỏ phần macro còn lại, thoát luôn
                while (w := t0 + e[1] - time.perf_counter()) > 0:
                    if win and win.is_set(): raise Abort(f"thấy THẮNG -> bỏ phần macro còn lại ({time.perf_counter() - t0:.2f}s)")
                    if sync and clk.round != done: raise Abort("round mới bắt đầu giữa chừng -> phát lại từ đầu")
                    if sync and clk.sec is None: raise Abort("round kết thúc giữa chừng (về phòng) -> dừng lần này")
                    time.sleep(min(w, 0.02))
                if e[0] == "c":  # click BẮT ĐẦU -> F5 (macro cặp: tab chủ bấm)
                    send(F5, True, to(e)); time.sleep(0.05); send(F5, False, to(e)); continue
                if spawn and i >= body:  # mỗi nick phát bản của spawn mình; nick không nhận ra thì thôi
                    for s in ("tren", "duoi"):
                        dest = tuple(p for p in to(e) if side.get(p) == s)
                        if not dest: continue
                        code = VK2MAC[MIRROR.get(e[2], e[2]) if s == "duoi" else e[2]]
                        send(code, e[5], dest)
                        (held.add if e[5] else held.discard)((code, dest))
                    continue
                code, dest = VK2MAC[e[2]], to(e)
                send(code, e[5], dest)
                (held.add if e[5] else held.discard)((code, dest))
            log(f"xong lần {n} ({time.perf_counter() - t0:.1f}s)")
        except Abort as a:
            log(str(a))
        finally:
            stop.set()
            for c, dest in held: send(c, False, dest)
        if taophong:  # đếm trận liền không thắng của từng nick (để biết hết đồ)
            thang_ca = win is not None and win.is_set()
            for p in pids: thua[p] = 0 if thang_ca else thua[p] + 1
        if taophong:  # tạo lại phòng ngay, khỏi chờ; nick nào không làm được thì nghỉ như cũ
            import threading
            for p in pids: ket_lien[p] = ket_lien[p] + 1 if p in ket else 0
            for p in pids: lac_lien[p] = lac_lien[p] + 1 if p in lac else 0
            for p in [p for p in pids if lac_lien[p] >= LAC_TOI_DA]:   # vào trận map lạ mãi (chọn map hỏng): thôi treo
                log(f"PID {p}: {LAC_TOI_DA} trận liền không nhận ra spawn (map không phải Đấu loại 2?) -> THÔI TREO TAB NÀY "
                    f"(ảnh: SacNuocAutoClick/spawn_log/, gửi bằng GOM_LOI.bat)")
                snap(p, "thoi_treo_map"); pids.remove(p)
            for p in [p for p in pids if ket_lien[p] > KET_TOI_DA]:   # sửa phòng mấy lần vẫn kẹt: thôi treo tab này
                log(f"PID {p}: {KET_TOI_DA} lần sửa phòng mà bấm F5 vẫn không vào trận -> THÔI TREO TAB NÀY "
                    f"(ảnh: SacNuocAutoClick/spawn_log/, gửi bằng GOM_LOI.bat)")
                snap(p, "thoi_treo"); pids.remove(p)
            if not pids: log("không còn tab nào treo được -> dừng BOT 800"); return
            ok = {}
            ts = [threading.Thread(target=lambda p=p: ok.__setitem__(p, sua_phong(p, ket_lien[p]) if p in ket else remake(p)))
                  for p in pids]
            for t in ts: t.start()
            for t in ts: t.join()
            if all(ok.values()): continue
        if not sync: time.sleep(max(0.0, gap))


if __name__ == "__main__":
    a = sys.argv
    if a[1:] == ["test"]:  # tự kiểm: bảng mã phím hai chiều khớp nhau
        assert len(set(VK2MAC[v] for v in range(65, 91))) == 26
        assert all(MAC2VK[VK2MAC[v]] == v for v in [*range(65, 91), *range(48, 58), *range(96, 106), 32, 37, 38, 39, 40])
        print("ok")
    elif len(a) >= 6 and a[1] == "rec":
        rec(a[2], a[3] == "1", int(a[4]), a[5:7])
    elif len(a) >= 7 and a[1] in ("play", "cap"):  # "cap" = như play, chỉ để bảng tool tách tiến trình cặp với tiến trình treo khác
        sp = "--spawn" in a  # nhận diện spawn trên/dưới (cần Quartz + numpy: chạy bằng .venv/bin/python)
        tp = "--taophong" in a  # tab BOT 800: thắng xong tự THOÁT RA + tạo lại phòng (cần --spawn, cửa sổ 800x632)
        play(a[2], a[3] == "1", int(a[4]), float(a[5]), [p for p in a[6:] if not p.startswith("--")], spawn=sp, taophong=tp)
    elif len(a) >= 3 and a[1] == "spawn":  # kiểm: macro.py spawn PID|ẢNH.png -> in tren / duoi / None, không gửi phím
        if a[2].isdigit(): print(detect([a[2]], 3.0).get(a[2]))
        else:
            import cv2; print(spawn_side(cv2.imread(a[2])))
    else:
        print(__doc__)
