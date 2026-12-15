"""BOT 2000: đánh máy level Cực khó ở map Sự kiện 2, lặp nhiều trận.

bot2000.py PID [SO_TRAN] [--anh]
  SO_TRAN mặc định 0 = chạy mãi. --anh: lưu ảnh từng trận vào bot2000/log/<giờ>/ (để xem lại).
Cần: phòng chờ Đấu trường đã có máy Cực khó + map Sự kiện 2, game mở bằng tool (có dylib để bấm chuột).
Ô vật phẩm: 1 bóng điều khiển x3, 2 đinh x3, 4 khiên tự động, 5 khiên x2, 6 khiên Plus x3.
Mỗi trận:
  1. F5. 2. Dồn góc (0,0) -> xuống 1 ô -> sang phải tới khi thùng vàng chặn = đứng trên lỗ đen (1,1).
  3. Chờ máy vào ô dính nước mà phải đi >= 3 bước mới né được -> bật khiên -> đinh/bóng điều khiển -> Space:
     cả 27 lỗ đen nổ. Sau khi máy dính, chờ 4 s (máy bật khiên) mới đánh tiếp.
  4. Thấy THẮNG thì chờ game tự về phòng chờ. Hết 6 lần nổ mà máy chưa chết thì bỏ trận (THOÁT RA + ĐỒNG Ý).
Ghi chú đầy đủ: GHI_CHU.md.
"""
import sys, os, time, subprocess, signal, collections, json
import cv2, numpy as np
sys.path.insert(0, os.path.expanduser("~/SacNuocAutoClick"))
import macro as M
import b2k
sys.path.insert(0, os.path.expanduser("~/BomberTool/dylib"))
import chuot  # chuột phải (đá máy thừa)
sys.path.insert(0, os.path.expanduser("~/BomberTool/treo"))
import xep_do  # xếp ô vật phẩm 1-6 theo kiểu BOT 2000 trước khi treo
import man_hinh  # về sảnh / phòng chờ từ màn lạ lúc bật
import mua_do  # lúc bật: món < 500 thì mua 1 × 999 bằng vàng (QUY_TAC trong mua_do.py; không mua trong lúc treo)

D = os.path.dirname(os.path.abspath(__file__))
# đi bằng phím MŨI TÊN (không phải W/A/S/D): ô chat đang giữ bàn phím thì nuốt phím chữ (gõ thành "awsd"),
# còn mũi tên, số phụ, Space vẫn tới game (thấy 14/12/2026)
K = {"W": 126, "A": 123, "S": 125, "D": 124, "SP": 49, "F5": 96, 1: 83, 2: 84, 3: 85, 4: 86, 5: 87, 6: 88}
ESC = int(os.environ.get("ESC", "1"))          # máy phải đi >= ESC bước mới né được thì mới nổ (1: tốt nhất khi thử 14/12)
WAIT = float(os.environ.get("WAIT", "1.5"))    # chờ sau khi máy dính (máy mờ ~0,6 s, không bị dính)
T1 = float(os.environ.get("T1", "0.14"))       # giữ S bao lâu để đi đúng 1 ô
STATS = f"{D}/thong_ke_o.json"  # theo ô máy đứng lúc bấm: [số lần trúng (dính hoặc khiên), số lần nổ]
try: stats = json.load(open(STATS))
except Exception: stats = {}
LAT = float(os.environ.get("LAT", "0.12"))     # đoán trước vị trí máy sau LAT giây (trễ chụp + bấm + nổ)
THANG = cv2.imread(f"{D}/mau_thang.png")

pid = int(sys.argv[1])


class _Tee:  # ghi mọi dòng in ra (cả [mua đồ] / [xếp đồ], cả lỗi văng ra) vào log/chay_<PID>.txt: app chỉ giữ log trên màn
    def __init__(self, *f): self.f = f
    def write(self, s):
        for f in self.f: f.write(s); f.flush()
    def flush(self):
        for f in self.f: f.flush()


os.makedirs(f"{D}/log", exist_ok=True)
_flog = open(f"{D}/log/chay_{pid}.txt", "a", encoding="utf-8")
_flog.write(f"\n===== {time.strftime('%d/%m %H:%M:%S')} bật BOT 2000 PID {pid} =====\n")
sys.stdout = _Tee(sys.__stdout__, _flog); sys.stderr = _Tee(sys.__stderr__, _flog)
so_tran = int(sys.argv[2]) if len(sys.argv) > 2 and not sys.argv[2].startswith("--") else 0
luu_anh = "--anh" in sys.argv
wid = M.find_wid(pid)
cmd = M.cmd_file(pid)
if os.path.exists(f"/tmp/sacnuoc_autoclick_{pid}"): M.ONCE.add(cmd)
# chỗ đỗ con trỏ game: dải tối trên cùng cửa sổ (trên bàn đấu / phòng chờ, không có nút). Con trỏ (mũi tên xanh) đứng ở
# cú bấm cuối và có lúc che nhân vật mình; dời bằng lệnh "di" của dylib (chỉ di, không bấm) trước mỗi lần F5.
# Dylib cũ không có "di" (nó sẽ hiểu thành bấm lặp!) -> chỉ dùng khi chuot.co_di(pid).
MOUSE_PARK = (500, 45)
CAN_DI = chuot.co_di(pid)
M._mau.update(np.load(os.path.expanduser("~/SacNuocAutoClick/tao_phong_mau.npz")))
ks = subprocess.Popen([os.path.expanduser("~/SacNuocAutoClick/key"), "stream"], stdin=subprocess.PIPE, text=True)
held = set(); T0 = [time.perf_counter()]; out = [None]


def now(): return time.perf_counter() - T0[0]


def log(*a): print(time.strftime("%H:%M:%S"), *a, flush=True)


def key(k, d):
    c = K[k]; ks.stdin.write(f"{pid} {c} {d}\n"); ks.stdin.flush()
    (held.add if d else held.discard)(c)


def tap(k, ms=40):
    key(k, 1); time.sleep(ms / 1000); key(k, 0)


def release_all():
    for c in list(held): ks.stdin.write(f"{pid} {c} 0\n")
    ks.stdin.flush(); held.clear()


def shot():
    a = M.grab_raw(wid)
    if a is None or a.shape[:2] != (632, 800): return None
    if out[0]: cv2.imwrite(f"{out[0]}/{now():07.3f}.jpg", a, [cv2.IMWRITE_JPEG_QUALITY, 80])
    return a


def chain_on(a):
    """Đang nổ dây chuyền: nước phủ nhiều ô (lúc thường ~5 nghìn điểm sáng do băng chuyền bạc, lúc nổ ~40 nghìn)."""
    b = a[72:592:2, 20:620:2].astype(np.int16)
    return int(((b[..., 0] > 225) & (b[..., 1] > 205) & (b[..., 2] > 150) & (b[..., 2] < 240)).sum()) * 4 > 15000


def bubble_under(a):
    """Có bóng nước nằm ở ô mình (lỗ (1,1)): đếm điểm xanh đậm nửa dưới ô. Bóng ~700-830, lúc thường < 280
    (hiệu ứng khiên), mình bị nhốt ~300 (đo ảnh 14/12)."""
    h = cv2.cvtColor(a[120:158, 56:104], cv2.COLOR_BGR2HSV)
    return int(((h[..., 0] > 100) & (h[..., 0] < 125) & (h[..., 1] > 150) & (h[..., 2] > 150)).sum()) > 450


def won(a):
    r = a[250:360, 140:520]
    return float(cv2.matchTemplate(r, THANG, cv2.TM_CCOEFF_NORMED).max()) > 0.6


def hold(k, sec):
    key(k, 1); t = now() + sec
    while now() < t: shot(); time.sleep(0.005)
    key(k, 0)


def route_hole(spawn=None):
    """Tới lỗ đen (1,1): dồn góc (0,0) -> S 1 ô -> D 0,3 s (thùng vàng (2,1) chặn; giữ lâu hơn là đẩy thùng đi).
    Game cho đi lúc ~3,25 s nhưng có trận tới ~3,55 s: các phím dồn vào tường giữ dư 0,4 s (đi quá thì tường chặn),
    và luôn giữ W >= 0,55 s để lúc bấm S (bước tính giờ duy nhất) nhân vật chắc chắn đã được đi.
    Tới nơi nhìn lại (b2k.me_nen: so nền khu spawn), lệch 1 ô thì chỉnh."""
    while now() < 3.25: time.sleep(0.005)
    if spawn != (1, 1):
        # thùng vàng (2,1) ĐẨY ĐƯỢC nếu giữ D lâu: D chỉ giữ 0,3 s, và chỉ bấm sau khi chắc đã được đi
        if spawn is None or spawn[0] == 1: hold("A", 0.7)
        r = 3 if spawn is None else spawn[1]
        hold("W", max(0.55, 0.145 * r + 0.25) + (0.4 if spawn is None or spawn[0] == 0 else 0))
        time.sleep(0.05); hold("S", T1); time.sleep(0.05)
        hold("D", 0.3)
    return verify_hole()


def verify_hole():
    """Nhìn khu spawn (b2k.me_nen, không phụ thuộc trang phục) xem có đứng trên lỗ (1,1) không; lệch thì đi bù (tối
    đa 3 lần). Trả về ô đang đứng. (Trước 15/12/2026 nhìn băng đô: nick mặc đồ Noel bị nhận nhầm "lệch (1,2)" rồi tự
    đi lên (1,0), cả trận không nổ được.)"""
    fix = {(1, 2): ("W", T1), (1, 0): ("S", T1), (0, 1): ("D", 0.3), (0, 2): ("D", 0.3), (0, 0): ("S", T1)}
    c = None
    for _ in range(3):
        time.sleep(0.1)
        seen = collections.Counter()
        for _ in range(15):
            a = shot(); p = a is not None and b2k.me(a, src=True)
            if p and p[2] == "nen": seen[b2k.cell_of(p[0], p[1])] += 1
            if sum(seen.values()) >= 4: break
            time.sleep(0.02)
        c = seen.most_common(1)[0][0] if seen else None
        if c == (1, 1) or c is None: return c
        if c not in fix: log(f"  đứng ở {c}, không biết chỉnh"); return c
        log(f"  đứng lệch ở {c} -> chỉnh"); hold(*fix[c])
        if c in ((0, 2), (0, 0)): time.sleep(0.05); hold(*fix[(1, 2) if c == (0, 2) else (0, 1)])
    return c


def wait_room(limit):
    end = time.perf_counter() + limit
    while time.perf_counter() < end:
        a = M.grab(wid)
        if a is not None and M.in_room(a): return True
        time.sleep(0.2)
    return False


def is_dialog(a):
    """Bảng hỏi "Bạn có chắc muốn thoát khỏi trận đấu?" (mẫu dy_0 của macro.py)."""
    x, y = M.CONFIRM_PTS[0]
    return float(np.abs(a[y - 12:y + 12, x - 12:x + 12].astype(np.int16) - M._mau["dy_0"]).mean()) < 10


CUC_KHO = cv2.imread(f"{D}/mau_cuc_kho.png")
# chữ "Sự kiện 2" trong danh sách CHỌN BẢN ĐỒ (mặt nạ chữ sáng): lúc dòng đang chọn / chưa chọn
SK2 = [cv2.imread(f"{D}/mau_sukien2.png", 0), cv2.imread(f"{D}/mau_sukien2_b.png", 0)]
NHOM_SK = cv2.imread(f"{D}/mau_nhom_sukien.png", 0)  # chữ nhóm "Sự kiện (5)"
LV_UP = (107, 307)
CHAT_LOG = (230, 480)  # khung lịch sử chat ở phòng chờ: bấm vào đây để ô nhập chat nhả bàn phím (vô hại)


def patch_ok(a, i):
    """Màn của bước i trong M.REMAKE (mẫu b<i>_<j> của macro.py) đang hiện?"""
    pts = M.REMAKE[i][2][:1] if i == 5 else M.REMAKE[i][2]  # bảng CHỌN BẢN ĐỒ: chỉ tiêu đề (danh sách khác bản 800)
    for j, (x, y) in enumerate(pts):
        if float(np.abs(a[y - 12:y + 12, x - 12:x + 12].astype(np.int16) - M._mau[f"b{i}_{j}"]).mean()) >= 10: return False
    return True


def find_text(a, Ts, th=0.9):
    """Tìm mẫu chữ trong khung danh sách bản đồ -> (x, y) giữa dòng hoặc None. Sự kiện 1/3 giống ~0,77."""
    m = ((a[205:510, 325:630, 2] > 200) & (a[205:510, 325:630, 1] > 170)).astype(np.uint8) * 255
    for T in (Ts if isinstance(Ts, list) else [Ts]):
        r = cv2.matchTemplate(m, T, cv2.TM_CCOEFF_NORMED)
        y, x = np.unravel_index(r.argmax(), r.shape)
        if r[y, x] > th: return int(x) + 325, int(y) + 205 + T.shape[0] // 2
    return None


def is_cuc_kho(a):
    return float(cv2.matchTemplate(a[268:298, 70:134], CUC_KHO, cv2.TM_CCOEFF_NORMED).max()) > 0.8


def steps(idx, chain=(2,)):
    """Làm lần lượt các bước M.REMAKE[i] (như BOT 800): thấy màn của bước là bấm ngay; bước trong chain thì bấm nối
    luôn sau cú trước. 1,5 s chưa sang màn kế mà màn của cú trước vẫn còn thì bấm lại (game nuốt cú bấm)."""
    prev = None; t_prev = 0
    for k, i in enumerate(idx):
        if i in chain and prev is not None:
            time.sleep(0.12); M.click(cmd, *M.REMAKE[i][1]); prev, t_prev = i, time.perf_counter(); continue
        end = time.perf_counter() + 6.0
        while True:
            a = M.grab_raw(wid)
            if a is not None and patch_ok(a, i): break
            if time.perf_counter() > end: log(f"tạo phòng: không thấy màn '{M.REMAKE[i][0]}'"); return False
            if prev is not None and a is not None and time.perf_counter() - t_prev > 1.5 and patch_ok(a, prev):
                M.click(cmd, *M.REMAKE[prev][1]); t_prev = time.perf_counter()
            time.sleep(0.02)
        M.click(cmd, *M.REMAKE[i][1]); prev, t_prev = i, time.perf_counter()
    return True


def handle_popups(a):
    """Bảng hỏi thoát trận / bảng quà NHẬN KỸ NĂNG ở sảnh."""
    if is_dialog(a): M.click(cmd, *M.CONFIRM_XY); time.sleep(1.5); return True
    x, y = M.GIFT_PTS[0]
    if float(np.abs(a[y - 12:y + 12, x - 12:x + 12].astype(np.int16) - M._mau["qua_0"]).mean()) < 30:
        M.click(cmd, *M.GIFT_CARD); time.sleep(0.6); M.click(cmd, *M.GIFT_OK); time.sleep(1.5); return True
    return False


def pick_map():
    """Bảng CHỌN BẢN ĐỒ đang mở: cuộn xuống cuối -> Sự kiện 2 (nhóm thu thì mở '+') -> XÁC NHẬN -> phòng chờ."""
    if not steps([5], chain=()): return False
    end = time.perf_counter() + 3; tried_plus = False; t_scroll = time.perf_counter()
    while time.perf_counter() < end:
        a = M.grab_raw(wid)
        p = a is not None and find_text(a, SK2)
        if p: M.click(cmd, p[0] + 25, p[1]); break
        h = a is not None and find_text(a, NHOM_SK, 0.8)
        if h and not tried_plus: M.click(cmd, 333, h[1]); M.click(cmd, 637, 460); tried_plus = True
        elif time.perf_counter() - t_scroll > 1.0: M.click(cmd, 637, 460); t_scroll = time.perf_counter()
        time.sleep(0.03)
    else:
        log("tạo phòng: không tìm thấy Sự kiện 2"); return False
    time.sleep(0.12)
    a = M.grab_raw(wid)
    if a is not None and patch_ok(a, 5): M.click(cmd, 340, 547)  # bảng đã đóng thì đừng bấm: chỗ đó sát ô chat
    return wait_room(5)


def has_bot(a):
    """Phòng chờ có máy ở ô đầu hàng dưới (chữ [Máy] dưới ô, mẫu b4_0 của macro.py)."""
    return a is not None and float(np.abs(a[370:394, 63:87].astype(np.int16) - M._mau["b4_0"]).mean()) < 10


LV_CK = cv2.imread(f"{D}/mau_level_cuc_kho.png")      # biểu tượng LEVEL Cực khó trên ô máy (mũ nâu hồng)
MAP_SK2 = cv2.imread(f"{D}/mau_phong_sukien2.png")    # chữ "Sự kiện 2" ở khung BẢN ĐỒ của phòng chờ
SLOT_X = (75, 181, 287, 395)                          # 4 ô hàng dưới (ô máy)


def extra_bots(a):
    """Các ô hàng dưới thứ 2-4 đang có máy (ô trống: độ lệch điểm ảnh ~62,8; có máy >= 76; đo 15/12/2026)."""
    return [x for x in SLOT_X[1:] if float(a[285:360, x - 40:x + 40].std()) > 70]


def room_wrong(a):
    """Phòng chờ có đúng 1 máy Cực khó + map Sự kiện 2 chưa? Trả "" nếu đúng, không thì lý do. Phòng tạo tay hoặc cú
    bấm lọt từ shop (thêm máy) thì phòng có máy nhưng sai level / map / thừa máy (15/12/2026)."""
    if a is None or not has_bot(a): return "chưa có máy"
    if extra_bots(a): return "thừa máy"
    if float(cv2.matchTemplate(a[318:356, 82:121], LV_CK, cv2.TM_CCOEFF_NORMED).max()) < 0.9: return "máy chưa Cực khó"
    if float(cv2.matchTemplate(a[370:402, 640:775], MAP_SK2, cv2.TM_CCOEFF_NORMED).max()) < 0.9: return "map chưa Sự kiện 2"
    return ""


def kick_extra():
    """Đá máy thừa: chuột phải ô máy -> "Đá người chơi" (hiện ngay phải chỗ bấm, +64 px) -> ĐỒNG Ý (340, 427).
    Cần dylib BomberTool (game mở bằng ~/BomberTool/dylib/mo_game.sh); dylib cũ không có chuột phải."""
    if not chuot.co_phai(pid): log("thừa máy mà dylib không bấm chuột phải được (mở game bằng dylib/mo_game.sh)"); return False
    for x in extra_bots(M.grab_raw(wid)):
        chuot.phai(cmd, x, 318); time.sleep(0.3); M.click(cmd, x + 64, 318)
        end = time.perf_counter() + 2
        while time.perf_counter() < end:
            a = M.grab_raw(wid)
            if a is not None and is_dialog(a): time.sleep(0.05); M.click(cmd, *M.CONFIRM_XY); break
            time.sleep(0.03)
        time.sleep(0.6)
    left = extra_bots(M.grab_raw(wid)); log(f"đá máy thừa: {'xong' if not left else 'còn ' + str(len(left))}")
    return not left


def set_level():
    """Máy ở ô đầu hàng dưới: bấm mũi tên lên liền 6 lần (Bình thường -> Cực khó; Cực khó là trần) rồi kiểm chữ."""
    end = time.perf_counter() + 4
    while time.perf_counter() < end:  # chờ máy vào ô (chữ [Máy] dưới ô, mẫu b4_0)
        a = M.grab_raw(wid)
        if a is not None and float(np.abs(a[370:394, 63:87].astype(np.int16) - M._mau["b4_0"]).mean()) < 10: break
        time.sleep(0.02)
    for k in range(6): M.click(cmd, *LV_UP)
    for k in range(4):
        time.sleep(0.15); a = M.grab_raw(wid)
        if a is not None and is_cuc_kho(a): return True
        M.click(cmd, *LV_UP)
    log("tạo phòng: không thấy chữ Cực khó"); return False


def make_room():
    """Vào lại phòng, làm tiếp từ màn đang hiện: sảnh -> TẠO PHÒNG -> ĐẤU TRƯỜNG -> XÁC NHẬN -> ô trống (thêm máy)
    -> LEVEL tới Cực khó -> CHỌN BẢN ĐỒ -> Sự kiện 2 -> XÁC NHẬN. Đang ở phòng chờ thì chỉ chỉnh level + map."""
    t0 = time.perf_counter(); end = t0 + 10; where = None
    while time.perf_counter() < end and where is None:
        a = M.grab_raw(wid)
        if a is None: time.sleep(0.2); continue
        if M.in_room(M.grab(wid)): where = "room"
        elif handle_popups(a): continue
        elif patch_ok(a, 5): where = "map"
        elif patch_ok(a, 1) or patch_ok(a, 2): where = "mode"
        elif patch_ok(a, 0): where = "lobby"
        else: time.sleep(0.05)
    if where is None: log("tạo phòng: không nhận ra màn đang hiện"); return False
    if where == "lobby" and not steps([0, 1, 2, 3]): return False
    if where == "mode" and not steps([1, 2, 3]): return False
    if where == "room":
        why = room_wrong(M.grab_raw(wid))
        if not why:  # trận tự hết -> về lại phòng cũ: máy, level, map vẫn còn
            log(f"vào lại phòng (phòng cũ còn máy) xong sau {time.perf_counter() - t0:.1f}s"); return True
        log(f"phòng chờ sai: {why} -> sửa")
        if why == "thừa máy":
            kick_extra(); why = room_wrong(M.grab_raw(wid))
            if not why: return True
    if where == "room":  # mạng lag có thể làm mất cú bấm thêm máy: phòng trống thì bấm ô trống lại
        for _ in range(3):
            if has_bot(M.grab_raw(wid)): break
            M.click(cmd, *M.REMAKE[3][1]); time.sleep(0.8)
    if where in ("lobby", "mode", "room"):
        if not set_level(): return False
        if not steps([4], chain=()): return False
    ok = pick_map()
    log(f"vào lại phòng ({where}) {'xong' if ok else 'HỎNG'} sau {time.perf_counter() - t0:.1f}s")
    return ok


def forfeit():
    """Ra khỏi trận: THOÁT RA (thắng rồi thì game ra sảnh luôn; chưa xong thì hỏi -> ĐỒNG Ý). Ra khỏi trận là
    trả về ngay. Chỉ bấm THOÁT RA khi chắc đang trong trận (ở phòng chờ chỗ đó là nút Tin nhắn)."""
    a = M.grab_raw(wid)
    if a is None or not M.in_match(a): return
    M.click(cmd, *M.EXIT_XY); t_click = time.perf_counter(); t_dy = 0.0
    end = time.perf_counter() + 6
    while time.perf_counter() < end:
        a = M.grab_raw(wid)
        if a is None: time.sleep(0.02); continue
        if is_dialog(a):
            # bảng mờ dần vẫn khớp mẫu ~0,3 s: bấm rồi chờ 1,2 s, bảng còn thì cú bấm bị nuốt -> bấm lại (15/12 06:33
            # bấm ĐỒNG Ý 1 lần bị nuốt, bảng nằm đó, bot tưởng xong rồi dừng: tab BLUEE đứng trong trận)
            if time.perf_counter() - t_dy > 1.2: time.sleep(0.05); M.click(cmd, *M.CONFIRM_XY); t_dy = time.perf_counter()
        elif not M.in_match(a): return
        elif time.perf_counter() - t_click > 1.5:  # cú bấm bị nuốt
            M.click(cmd, *M.EXIT_XY); t_click = time.perf_counter(); confirmed = False
        time.sleep(0.02)


def park_mouse():
    """Dời con trỏ game ra khỏi bàn đấu (MOUSE_PARK). Dylib không có lệnh "di" thì thôi."""
    if CAN_DI: chuot.di(cmd, *MOUSE_PARK)


def one_match(i):
    if luu_anh:
        out[0] = f"{D}/log/{time.strftime('%Y%m%d_%H%M%S')}_{pid}"; os.makedirs(out[0], exist_ok=True)
    # rời phòng chờ chưa? (game thỉnh thoảng bỏ qua F5, mạng chậm thì vào trận muộn). Đầu trận màn tối nên chưa dùng
    # in_match được. Giờ trận tính theo lúc THẤY rời phòng (game rời phòng ~0,1 s sau F5), không theo lúc bấm F5:
    # F5 vào muộn mà tính theo lúc bấm thì cả phần đi bị lệch giờ.
    park_mouse()
    t_f5 = time.perf_counter(); tap("F5", 80); n_f5 = 1; left_at = None
    while time.perf_counter() - t_f5 < 6.0:
        a = M.grab(wid)
        if a is not None and not M.in_room(a): left_at = time.perf_counter(); break
        if time.perf_counter() - t_f5 > 1.5 * n_f5:
            if n_f5 == 1:  # lưu màn để xem vì sao F5 không ăn
                b = M.grab_raw(wid)
                if b is not None: cv2.imwrite(f"{D}/log/f5_{time.strftime('%Y%m%d_%H%M%S')}_{pid}.png", b)
                if b is not None and handle_popups(b): log("  F5: có bảng che -> đã đóng")
            log(f"F5 không ăn ({n_f5}), bấm lại"); park_mouse(); tap("F5", 80); n_f5 += 1
        time.sleep(0.03)
    if left_at is None: return "F5 không vào trận", []
    T0[0] = left_at - 0.1
    if n_f5 > 1: log(f"  vào trận sau {left_at - t_f5:.1f}s ({n_f5} lần F5)")
    # ô spawn: nhân vật đứng yên tới lúc đi được (~3,25 s). So nền khu spawn (nền tối lúc đếm ngược) cho đúng ô, không
    # phụ thuộc trang phục; chỉ khi không đủ khung mới tin mũi tên (mũi tên bị cắt ở mép trên: hàng 0/1 dễ lẫn).
    seen = {"nen": collections.Counter(), "mui_ten": collections.Counter()}
    while now() < 3.2:
        a = shot()
        if a is not None and now() > 1.0:
            p = b2k.me(a, src=True); c = p and b2k.cell_of(p[0], p[1])
            if c and c[0] <= 1 and c[1] <= 3: seen[p[2]][c] += 1
        time.sleep(0.03)
    v = seen["nen"] if sum(seen["nen"].values()) >= 5 else seen["mui_ten"]
    sp = v.most_common(1)[0][0] if v and v.most_common(1)[0][1] >= 5 else None
    c = route_hole(sp)
    if os.environ.get("CHI_DI"):  # thử riêng phần đi: ghi vị trí + ảnh rồi bỏ trận
        time.sleep(0.3); a = shot()
        if a is not None: cv2.imwrite(f"{D}/thu_di_{time.strftime('%H%M%S')}_spawn{sp}.png", a[40:240, 0:200])
        forfeit(); make_room() or make_room()
        return f"thử đi: spawn {sp} -> đứng {c}", []
    if sp and sp != (1, 1) and c == sp:  # không nhích: bàn phím đang ở ô chat
        log(f"  nhân vật không đi ({c}) -> đi lại")
        route_hole(sp)
    left = {6: 3, 5: 2, 2: 3, 1: 3}
    n = 0; last = -10; last_pop = None; shield_until = 0; shield_at = -10; kq = []; hist = []
    ub = [None]  # lúc bắt đầu thấy bóng của mình nằm dưới chân

    def guard(a):
        """Bóng thường của mình còn nằm dưới chân (Space thừa / Space đến muộn) sẽ tự nổ sau ~3 s và nổ dây chuyền
        cả lỗ của mình: khiên hết lúc đó là bị nhốt (trận 14/12 19:58 thua vì vậy). Thấy bóng >= 0,4 s thì giữ khiên
        bật tới khi bóng nổ (khiên cũ còn thì bấm khiên mới không ăn: chờ hết rồi bấm ngay)."""
        nonlocal shield_until, shield_at
        if not bubble_under(a): ub[0] = None; return
        ub[0] = ub[0] or now()
        if now() - ub[0] >= 0.4 and now() >= shield_until + 0.05:
            sl = 6 if left[6] else 5 if left[5] else None
            if sl:
                tap(sl, 40); left[sl] -= 1; shield_until = now() + 3.0; shield_at = now()
                log(f"  bóng của mình nằm dưới chân -> bật khiên (ô {sl})")

    while now() < 180:
        a = shot()
        if a is None: time.sleep(0.05); continue
        if won(a): return "THẮNG", kq
        if not M.in_match(a): return "hết trận (thua?)", kq
        guard(a)
        if n >= 6:  # hết 6 lần nổ: chờ thêm 3 s xem máy chết chưa rồi bỏ trận
            if now() - last > 0.3:  # lần nổ cuối đã chấm xong (đã chờ lúc máy bị nhốt): bỏ trận luôn
                forfeit()
                if not make_room(): make_room()
                return "bỏ trận (hết đồ)", kq
            time.sleep(0.03); continue
        b = b2k.bot(a); bc = b and b2k.cell_of(*b)
        if b: hist.append((now(), b[0], b[1])); del hist[:-6]
        pc = bc; ppos = b
        if b and len(hist) >= 3 and hist[-1][0] - hist[0][0] > 0.05:  # đoán ô máy sẽ tới sau LAT giây
            dt = hist[-1][0] - hist[0][0]
            vx, vy = (hist[-1][1] - hist[0][1]) / dt, (hist[-1][2] - hist[0][2]) / dt
            if abs(vx) + abs(vy) < 600:
                ppos = (b[0] + vx * LAT, b[1] + vy * LAT)
                pc = b2k.cell_of(*ppos) or bc
                p3 = (b[0] + vx * 0.3, b[1] + vy * 0.3)  # lúc nước tới: máy còn trong vùng nước không
                if b2k.cell_of(*p3) not in b2k.DANGER and b2k.escape_steps(bc) < 3: pc = b2k.cell_of(*p3) or pc; ppos = p3
        ready = now() - last > 1.5 and (last_pop is None or now() - last_pop > WAIT)
        whole = b is not None and b2k.fully_in(*b) and (ppos is None or b2k.fully_in(*ppos))  # vắt nửa ô khô: không dính
        hs = stats.get(f"{bc[0]},{bc[1]}") if bc else None
        bad = hs is not None and hs[1] >= 3 and hs[0] < 0.4 * hs[1]  # ô hay xịt: máy thường thoát
        shield_gap = shield_until - 0.5 < now() < shield_until + 0.15  # khiên cũ sắp hết: bấm khiên mới không ăn
        if bc and ready and whole and not bad and not shield_gap and min(b2k.escape_steps(bc), b2k.escape_steps(pc)) >= ESC:
            n += 1; last = now(); t_press = now()
            if now() >= shield_until + 0.15:
                sl = 6 if left[6] else 5 if left[5] else None
                if sl: tap(sl, 40); left[sl] -= 1; shield_until = now() + 3.0; shield_at = now(); time.sleep(0.02)
            first, second = (1, 2) if os.environ.get("DIEU_KHIEN_TRUOC") else (2, 1)
            bomb = first if left[first] else second
            left[bomb] -= 1
            if bomb == 1 and os.environ.get("DK_CHONG"):
                # thử 14/12: nhấn Space khi ô 1 còn giữ -> game chưa đặt bóng kịp, lần nào cũng phải bấm lại: 0/12 dính
                key(1, 1); time.sleep(0.016); key("SP", 1); time.sleep(0.035); key(1, 0); key("SP", 0)
            elif bomb == 1:
                # bóng điều khiển: dùng 1 món xong game ~0,2-0,25 s mới cho dùng món tiếp. Vừa bật khiên thì chờ hết
                # khoảng đó (máy chưa thấy gì để sợ) rồi đặt bóng + Space liền, để bóng nằm trên lỗ ít nhất có thể.
                # (Đợi bóng hiện rồi mới Space thì bóng nằm lâu hơn, máy né: 3/9 trận thắng.)
                while now() - shield_at < 0.25: time.sleep(0.005)
                a0 = M.grab_raw(wid); r0 = a0[606:630, 244:284].astype(np.int16) if a0 is not None else None
                tap(1, 40); time.sleep(0.02); tap("SP", 40)
                # mạng chậm thì bóng đặt muộn, Space đầu mất (game chưa cho dùng đồ / chưa biết có bóng điều khiển).
                # Từ 0,2 s cứ 0,1 s Space lại tới khi nổ (tối đa 1 s): Space lúc game chưa cho dùng thì bị bỏ qua (ảnh 15/12
                # 03:29: bóng đặt muộn ~1 s, không có bóng thường nào), có bóng là nổ ngay. Không chờ nhận ra bóng: số
                # trên ô 1 đổi quá ít, có lần không nhận ra -> bóng nằm 1 s, máy bật khiên. Lỡ đặt thành bóng thường
                # thì guard() giữ khiên tới khi nó nổ.
                t1 = now(); t_set = None; t_boom = None; n_sp = 0; t_sp_last = now() + 0.1  # thường nổ ở 120-175 ms: Space thêm từ 0,2 s
                while now() - t1 < 1.0:
                    a = M.grab_raw(wid)
                    if a is None: continue
                    if chain_on(a): t_boom = now(); break
                    if t_set is None and r0 is not None and float(np.abs(a[606:630, 244:284].astype(np.int16) - r0).mean()) > 2:
                        t_set = now()
                    if now() - t_sp_last > 0.1: tap("SP", 40); n_sp += 1; t_sp_last = now()
                    time.sleep(0.005)
                ms = lambda t: f"{(t - t1) * 1000:.0f}ms" if t else "-"
                log(f"  bóng điều khiển: đặt {ms(t_set)}, nổ {ms(t_boom)}, Space thêm {n_sp}")
            else:
                tap(bomb, 40); time.sleep(0.02); tap("SP", 40)  # giữ < 40 ms thì game hay bỏ phím (bóng nằm đó không nổ)
            t_sp = now(); boom = False
            while now() - t_sp < 0.3:
                a = shot()
                if a is not None and chain_on(a): boom = True; break
                time.sleep(0.01)
            if not boom:
                log("  chưa nổ -> bấm Space lại"); tap("SP", 50)
                c = verify_hole()  # không nổ dây chuyền: có thể không đứng trên lỗ
                if c != (1, 1): log(f"  kiểm vị trí: {c}")
            # chấm kết quả: bị nhốt thì thân máy biến mất khỏi nhận diện (bóng che màu); khiên thì thấy vòng hồng
            res = "trượt"; pos = b; t_end = now() + 1.2; miss_from = None; hidden = False; seen_from = None
            while now() < t_end or (hidden and now() < t_end + 4):
                a = shot()
                if a is None: continue
                if won(a): return "THẮNG", kq + ["DÍNH"]
                guard(a)
                bb = b2k.bot(a)
                if bb is None:
                    miss_from = miss_from or now(); seen_from = None
                    if now() - miss_from >= 0.25: res = "DÍNH"; hidden = True
                else:
                    seen_from = seen_from or now()
                    if hidden and now() - seen_from > 0.1: break  # máy hiện lại: bóng đã vỡ
                    miss_from = None; pos = bb
                    if res == "trượt" and b2k.bot_state(a, pos) == "hong": res = "khiên"
                time.sleep(0.01)
            if res == "DÍNH": last_pop = now()
            if res == "khiên": last_pop = now() - WAIT + 3.5  # khiên máy ~3 s: chờ hết rồi mới nổ tiếp
            kq.append(res)
            if boom:  # chỉ ghi khi bóng nổ dây chuyền ngay (không thì lỗi ở mình, không phải ở ô); khiên cũng là trúng
                k = f"{bc[0]},{bc[1]}"; v = stats.setdefault(k, [0, 0]); v[1] += 1; v[0] += res in ("DÍNH", "khiên")
                luu_thong_ke(k, res in ("DÍNH", "khiên"))
            log(f"  lần {n} (bấm {t_press:.2f}s, spawn {sp}, máy ở {bc} -> {pc}, cần {b2k.escape_steps(bc)}/{b2k.escape_steps(pc)} bước, {'đinh' if bomb == 2 else 'điều khiển'}): {res}")
        time.sleep(0.02)
    forfeit(); return "quá 180 s", kq


def luu_thong_ke(k, trung):
    """Cộng 1 lần nổ vào file thống kê chung. Nhiều nick treo cùng lúc: đọc lại file mới nhất rồi cộng (khoá file),
    kẻo bot này ghi đè số của bot kia."""
    import fcntl
    try:
        with open(STATS + ".lock", "w") as kh:
            fcntl.flock(kh, fcntl.LOCK_EX)
            try: f = json.load(open(STATS))
            except Exception: f = {}
            v = f.setdefault(k, [0, 0]); v[1] += 1; v[0] += trung
            json.dump(f, open(STATS + ".tmp", "w")); os.replace(STATS + ".tmp", STATS)
    except Exception as e: log(f"lưu thống kê lỗi: {e}")


def ra_khoi_tran(gioi_han=60):
    """Lúc bật / trước khi mua đồ, xếp ô: về màn quen (sảnh / phòng chờ) từ bất kỳ màn nào (trong trận, bảng hỏi thoát,
    bảng quà, shop, CÁ NHÂN, chọn map…): treo/man_hinh.py. True = đã ở phòng chờ / sảnh."""
    m = man_hinh.ve_man_quen(pid, gioi_han)
    if m == "dang_nhap": log("game đang ở màn đăng nhập (bị đá ra?): bấm Đăng nhập lại trong app")
    return m in ("sanh", "phong")


def main():
    thang = tong = 0
    log(f"BOT 2000 bắt đầu (PID {pid})" + ("" if CAN_DI else " - dylib chưa có lệnh di: con trỏ game không dời được (mở lại game bằng dylib/mo_game.sh)"))
    # kiểm + xếp ô vật phẩm (mỗi nick xếp khác nhau): đang trong trận thì bỏ trận trước
    # mua đồ chỉ lúc bật tool (người dùng chốt 15/12): BOT 2000 món < 500 thì 1 × 999 bằng vàng. Mua hỏng (vd không đủ vàng)
    # thì vẫn đi tiếp: xếp đồ bên dưới tự dừng nếu thật sự thiếu món. Hỏng vì màn lạ (kẹt trận / bảng) thì ra lại, thử lại
    for lan in range(3):
        if not ra_khoi_tran(): log("chưa về được sảnh / phòng chờ sau 60 s -> thử lại"); continue
        try:
            if not mua_do.chay(pid, "bot2000", False): log("mua đồ chưa xong hết (xem log [mua đồ]) - vẫn kiểm ô vật phẩm")
        except Exception as e: log(f"mua đồ lỗi: {e} - vẫn kiểm ô vật phẩm")
        if not ra_khoi_tran(): continue
        if xep_do.xep(pid, "bot2000"): break
        a = M.grab_raw(wid)
        if a is not None and not M.in_match(a) and not is_dialog(a) and xep_do.thieu_cuoi:
            log("ô vật phẩm chưa đủ cho BOT 2000 (xem dòng THIẾU ở trên): mua / mang thêm đồ rồi bật lại"); return
        log(f"xếp ô chưa xong (lần {lan + 1}) -> ra phòng rồi thử lại")
    else:
        log("3 lần chưa chuẩn bị xong (ra trận / mua / xếp ô) -> dừng, xem ảnh lỗi"); return
    while not so_tran or tong < so_tran:
        if not wait_room(8):
            a = M.grab_raw(wid)
            if a is not None and M.in_match(a): forfeit()
            if not wait_room(2) and not make_room() and not make_room() and not make_room():
                log("không vào lại phòng được -> dừng"); break
        time.sleep(0.3)
        why = room_wrong(M.grab_raw(wid))
        if why:
            log(f"phòng chờ: {why} -> làm lại phòng")
            if not make_room() and not make_room(): log("không làm lại phòng được -> dừng"); break
            continue
        t = time.perf_counter()
        kq, lan = one_match(tong + 1)
        if kq == "THẮNG":  # như BOT 800: thấy THẮNG là THOÁT RA ngay rồi tạo phòng, khỏi chờ bảng kết quả ~10 s
            forfeit()
            if not make_room(): make_room()
        if kq == "F5 không vào trận":
            log("F5 không vào trận -> kiểm lại phòng"); make_room(); continue
        release_all()
        tong += 1; thang += kq == "THẮNG"
        log(f"trận {tong}: {kq} ở {time.perf_counter() - t:.1f}s, {lan} | thắng {thang}/{tong}")
        out[0] = None


signal.signal(signal.SIGTERM, lambda *a: sys.exit(0))  # app tắt bằng SIGTERM: vẫn chạy finally (nhả phím)
try:
    main()
except SystemExit: log("BOT 2000 dừng (tắt từ app / SIGTERM)"); raise
except BaseException as e: log(f"BOT 2000 LỖI, dừng: {type(e).__name__}: {e}"); raise
else: log("BOT 2000 dừng (main xong: xem dòng ngay trên)")
finally:
    release_all(); ks.stdin.close(); ks.wait()
