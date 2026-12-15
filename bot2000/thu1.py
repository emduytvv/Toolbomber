"""Thử 1 trận BOT 2000 có nhìn màn: đi tới lỗ đen gần khu spawn, chờ máy đứng cạnh lỗ đen thì bật khiên + kích nổ.

thu1.py THU_MUC [SO_LAN_DAME]
Ảnh mọi khung lưu THU_MUC/<giây từ F5>.jpg, nhật ký THU_MUC/log.txt.
Ô vật phẩm (14/12/2026): 1 bóng điều khiển, 2 đinh, 5 khiên, 6 khiên Plus (số phụ 1..6 = mã Mac 83..88).
"""
import sys, os, time, subprocess, collections
import cv2, numpy as np
sys.path.insert(0, os.path.expanduser("~/SacNuocAutoClick"))
import macro as M
import b2k

K = {"W": 13, "A": 0, "S": 1, "D": 2, "SP": 49, "F5": 96, 1: 83, 2: 84, 3: 85, 4: 86, 5: 87, 6: 88}
DIRS = {(0, -1): "W", (0, 1): "S", (-1, 0): "A", (1, 0): "D"}
SPAWN = {(c, r) for c in (0, 1) for r in range(4)}

out = sys.argv[1]; NDAME = int(sys.argv[2]) if len(sys.argv) > 2 else 6
os.makedirs(out, exist_ok=True)
logf = open(f"{out}/log.txt", "w")
pid = int(subprocess.run(["pgrep", "-f", "SacNuocOnline.app/Contents/MacOS"], capture_output=True, text=True).stdout.split()[0])
wid = M.find_wid(pid)
ks = subprocess.Popen([os.path.expanduser("~/SacNuocAutoClick/key"), "stream"], stdin=subprocess.PIPE, text=True)
held = set(); T0 = [None]


def now(): return time.perf_counter() - T0[0] if T0[0] else 0.0


def log(*a):
    s = f"{now():7.3f} " + " ".join(str(x) for x in a)
    print(s, flush=True); logf.write(s + "\n"); logf.flush()


def key(k, d):
    c = K[k]; ks.stdin.write(f"{pid} {c} {d}\n"); ks.stdin.flush()
    (held.add if d else held.discard)(c)


def tap(k, ms=80):
    key(k, 1); time.sleep(ms / 1000); key(k, 0)


def release_all():
    for c in list(held): ks.stdin.write(f"{pid} {c} 0\n")
    ks.stdin.flush(); held.clear()


def shot():
    a = M.grab_raw(wid)
    if a is not None and a.shape[:2] == (632, 800) and T0[0]:
        cv2.imwrite(f"{out}/{now():07.3f}.jpg", a, [cv2.IMWRITE_JPEG_QUALITY, 85])
    return a


def me_cell(a):
    p = b2k.me(a)
    return (p, b2k.cell_of(*p)) if p else (None, None)


def bfs(start, goal, ok):
    q = collections.deque([start]); prev = {start: None}
    while q:
        u = q.popleft()
        if u == goal: break
        for d in DIRS:
            v = (u[0] + d[0], u[1] + d[1])
            if v in ok and v not in prev: prev[v] = u; q.append(v)
    if goal not in prev: return None
    path = [goal]
    while prev[path[-1]] is not None: path.append(prev[path[-1]])
    return path[::-1]


GAP = float(os.environ.get("GAP", "2.5"))
SPEED = 210.0  # px/s, Siêu Lucy (đo 14/12/2026)


def go_axis(k, axis, goal, limit=2.0):
    """Giữ phím k cho tới khi toạ độ trục axis (0 = x, 1 = y) của mình tới goal.
    Thấy mình thì đo trực tiếp; mất dấu (sát mép trên bàn) thì tính theo tốc độ."""
    sign = {"W": -1, "S": 1, "A": -1, "D": 1}[k]
    t_end = now() + limit; last = None; t_last = None; pressed = False
    while now() < t_end:
        a = shot(); p = b2k.me(a) if a is not None else None
        if p is not None: last, t_last = p[axis], now()
        if last is None: time.sleep(0.02); continue
        est = last + (sign * SPEED * (now() - t_last) if pressed else 0)
        rem = (goal - est) * sign
        if rem <= 4:
            break
        if not pressed: key(k, 1); pressed = True
        if rem < 30 or p is None:  # đoạn cuối: giữ đúng thời gian còn lại rồi nhả
            time.sleep(max(0.0, rem / SPEED - 0.03)); break
        time.sleep(0.01)
    if pressed: key(k, 0)
    time.sleep(0.05)


T1 = float(os.environ.get("T1", "0.14"))  # giữ S bao lâu để đi đúng 1 ô từ (0,0) xuống (0,1)


def hold(k, sec):
    key(k, 1); t = now() + sec
    while now() < t: shot(); time.sleep(0.005)
    key(k, 0)


def route_hole():
    """Tới lỗ đen (1,1) không cần nhìn: dồn góc (0,0) -> S 1 ô -> D tới khi thùng (2,1) chặn."""
    hold("A", 0.35); hold("W", 0.6)
    time.sleep(0.05); hold("S", T1); time.sleep(0.05)
    hold("D", 0.4)
    return True


def go(target, ok=None, limit=4.0):
    """Đi trong khu spawn tới target: ngang trước (về cột target), rồi dọc."""
    a = shot(); p = b2k.me(a)
    if p is None: return False
    tx, ty = b2k.center(*target)
    if abs(p[0] - tx) > 6: go_axis("D" if tx > p[0] else "A", 0, tx)
    a = shot(); p2 = b2k.me(a)
    py = p2[1] if p2 else p[1]
    if abs(py - ty) > 6: go_axis("S" if ty > py else "W", 1, ty)
    return True


def main():
    log("chờ phòng chờ")
    while True:
        a = M.grab_raw(wid)
        if a is not None and M.in_room(M.grab(wid)): break
        time.sleep(0.2)
    T0[0] = time.perf_counter(); tap("F5"); log("F5")
    while now() < 3.2: shot(); time.sleep(0.03)
    a = shot(); holes = set(b2k.HOLES); p, c = me_cell(a); b = b2k.bot(a)
    log("lỗ đen", sorted(holes)); log("mình", c, "máy", b and b2k.cell_of(*b))
    # lỗ đen trong khu spawn hoặc sát khu spawn
    near = [h for h in holes if h in SPAWN or any((h[0] + d[0], h[1] + d[1]) in SPAWN for d in DIRS)]
    log("lỗ đen gần spawn", near)
    stand = c
    if near:
        h = (1, 1) if (1, 1) in near else near[0]
        ok = SPAWN | {h}
        r = route_hole() if h == (1, 1) else go(h, ok)
        a = shot(); p2, c2 = me_cell(a)
        log("đi tới lỗ đen", h, "->", "tới" if r else "không tới", "đang ở", c2, p2 and (int(p2[0]), int(p2[1])))
        stand = h  # sát mép trên thì hay mất dấu: tin đường đi, kiểm lại bằng ảnh
    holes_now = holes
    WAIT = float(os.environ.get("WAIT", "4.0"))  # chờ sau khi bóng nhốt máy vỡ (máy bật khiên sau khi dính)
    left = {6: 3, 5: 2, 2: 3, 1: 3}
    n = 0; last = -10; last_pop = None; shield_until = 0; kq = []; t_end = now() + 90
    while now() < t_end and n < int(os.environ.get("NMAX", "6")):
        a = shot()
        if a is None: continue
        if not M.in_match(a): log("hết trận / không ở trong trận"); break
        b = b2k.bot(a); bc = b and b2k.cell_of(*b)
        ESC = int(os.environ.get("ESC", "3"))
        near_hole = bc and b2k.escape_steps(bc) >= ESC
        ready = now() - last > 1.5 and (last_pop is None or now() - last_pop > WAIT)
        if near_hole and ready:
            n += 1; last = now()
            if now() > shield_until - 0.3:
                sl = 6 if left[6] else 5 if left[5] else None
                if sl: tap(sl, 40); left[sl] -= 1; shield_until = now() + 3.0; time.sleep(0.08)
            else: sl = "còn khiên cũ"
            bomb = 2 if left[2] else 1
            if os.environ.get("CHI_SPACE") and n > 1: bomb = "SP"  # thử: đinh lần 1 còn nằm trên lỗ không
            else: left[bomb] -= 1
            log(f"dame {n}: máy ở {bc} (cần {b2k.escape_steps(bc)} bước để né), khiên {sl}, kích nổ bằng {dict([(2, 'đinh'), (1, 'điều khiển'), ('SP', 'chỉ Space')])[bomb]}")
            if bomb == "SP": tap("SP", 40)
            else: tap(bomb, 40); time.sleep(0.03); tap("SP", 40)
            # xem kết quả 1,5 s: bóng nhốt máy = dính, vòng hồng = khiên chặn
            res = "trượt"; pos = b; t_chk = now() + 1.5; t_bub = None
            while now() < t_chk or (t_bub and now() < t_bub + 3):
                a = shot()
                if a is None: continue
                bb = b2k.bot(a)
                if bb: pos = bb
                st = b2k.bot_state(a, pos)
                if st == "bong": res = "DÍNH"; t_bub = now()
                elif st == "hong" and res == "trượt": res = "khiên chặn"
                elif t_bub and st != "bong" and now() - t_bub > 0.15: break
                time.sleep(0.01)
            if res == "DÍNH": last_pop = now()
            kq.append(res); log(f"  -> {res}" + (f", bóng vỡ lúc {last_pop:.2f}" if res == "DÍNH" else ""))
        time.sleep(0.02)
    log("tổng:", kq, "| còn", left)
    t2 = now() + 25
    while now() < t2:
        a = shot()
        if a is not None and not M.in_match(a): log("hết trận"); break
        time.sleep(0.05)
    log("xong")


try:
    main()
finally:
    release_all(); ks.stdin.close(); ks.wait()
