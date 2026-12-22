"""mo_lai.py: TỰ MỞ LẠI GAME của 1 nick khi bộ dò (nao/phim_chet.py) báo "phím mũi tên chết" (16/12/2026: game HLM36 nuốt mũi tên, đánh tiếp vô ích).
Cách chữa đã kiểm 16/12 02:33 (LOI_HAY_GAP.md): TẮT HẲN game (SIGTERM KHÔNG tắt được, phải kill -9) -> dylib/mo_game.sh N -> treo/dang_nhap.py PID NICK.
  N = bản của nick: lấy từ biến AUTOCLICK_FILE của tiến trình cũ (command.txt = bản 1 = HLM36, command2.txt = bản 2 = BLUEE).
Gọi sau khi trận đã HẾT (tim.chay_tap), không bao giờ giữa trận. Không chiếm chuột / bàn phím máy: chỉ kill PID game của tool, `open` game mới, đăng nhập ngầm.
Mở lại giữa lúc cả 2 nick đang trong phòng thì máy chủ văng CẢ 2 về màn đăng nhập: người gọi chạy phuc_hoi sau đó (tim.xu_ly_phim_chet).
Chế độ THỬ KHÔ (MO_LAI_KHO=1 hoặc `python mo_lai.py --kho PID NICK`): chỉ in lệnh sẽ chạy, KHÔNG kill / mở gì.

    ~/SacNuocAutoClick/.venv/bin/python ~/BomberTool/train/dieu_khien/mo_lai.py --kho 88799 hlm36      # in kế hoạch (chỉ đọc `ps`)"""
import os, sys, re, time, signal, subprocess
GOC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if GOC not in sys.path: sys.path.insert(0, GOC)
from chung import hang_so as hs
from chung.hang_so import log
import phong, cap
M = phong.M

MO_GAME = os.path.expanduser("~/BomberTool/dylib/mo_game.sh")
DANG_NHAP = os.path.expanduser("~/BomberTool/treo/dang_nhap.py")
MAU_GAME = "SacNuocOnline.app/Contents/MacOS"
CHO_TAT_S, CHO_MO_S, CHO_CUA_SO_S = 10.0, 90.0, 60.0


def kho(): return os.environ.get("MO_LAI_KHO", "0") not in ("", "0")


def so_ban(cmd):
    """bản game từ đường file lệnh: .../command.txt -> 1, .../command2.txt -> 2. None nếu không đúng dạng"""
    m = re.search(r"command(\d*)\.txt$", cmd or "")
    return None if m is None else (int(m.group(1)) if m.group(1) else 1)


def la_game(pid):
    r = subprocess.run(["/bin/ps", "-p", str(pid), "-o", "command="], capture_output=True, text=True)
    return MAU_GAME in r.stdout


def ds_game():
    r = subprocess.run(["/usr/bin/pgrep", "-f", MAU_GAME], capture_output=True, text=True)
    return {int(x) for x in r.stdout.split()}


def con_song(pid):
    try: os.kill(pid, 0); return True
    except ProcessLookupError: return False
    except PermissionError: return True


def ke_hoach(pid, ten, cmd=None):
    """các bước sẽ chạy (danh sách dòng chữ + (N, cmd)). Không chạy gì. cmd None thì đọc từ tiến trình (ps)."""
    cmd = cmd or M.cmd_file(pid)
    n = so_ban(cmd)
    if n is None: return None, None, [f"KHÔNG biết bản game của PID {pid} (AUTOCLICK_FILE = {cmd!r}): không mở lại được"]
    return n, cmd, [f"kill -9 {pid}   (kiểm trước: tiến trình là {MAU_GAME}; SIGTERM không tắt được game)",
                    f"chờ PID {pid} biến mất (tối đa {CHO_TAT_S:.0f} s)",
                    f"/bin/zsh {MO_GAME} {n}   (bản {n} = file lệnh {cmd})",
                    f"chờ tiến trình game MỚI có AUTOCLICK_FILE={cmd} + cửa sổ (tối đa {CHO_MO_S:.0f} s) -> PID mới",
                    f"{sys.executable} {DANG_NHAP} <PID mới> {ten.upper()}   (tối đa 2 lần)",
                    "cập nhật PID trong bộ nhớ tool (Tab.doi_pid), bỏ phím đang giữ của PID cũ; ghi log PID mới (sửa TEN_PID trong chay.py + DANG_LAM.md mục 4)"]


def mo_lai(t, dry=None):
    """mở lại game của nick t (cap.Nick / phong.Tab). Trả PID mới (đã đăng nhập tới sảnh, t đã đổi sang PID mới); None nếu hỏng (lý do ở log).
    dry (mặc định theo MO_LAI_KHO): chỉ in kế hoạch, trả None và KHÔNG làm gì."""
    dry = kho() if dry is None else dry
    pid = t.pid; cmd = getattr(t, "cmd", None) if getattr(t, "cmd", None) else None
    n, cmd, buoc = ke_hoach(pid, t.ten, cmd)
    for b in buoc: log(f"[mở lại game {t.ten}]{' [THỬ KHÔ, không chạy]' if dry else ''} {b}")
    if dry or n is None: return None
    if getattr(t, "cap_nhat", False): log(f"[mở lại game {t.ten}] game đã đòi CẬP NHẬT (hộp bản mới) ở lần trước: DỪNG hẳn, KHÔNG kill / mở lại nữa (người dùng bấm CẬP NHẬT, xem LOI_HAY_GAP.md)"); return None
    if not la_game(pid): log(f"[mở lại game {t.ten}] PID {pid} không phải game ({MAU_GAME}): không kill, bỏ"); return None
    try:
        os.kill(pid, signal.SIGKILL)
        end = time.time() + CHO_TAT_S
        while con_song(pid) and time.time() < end: time.sleep(0.3)
        if con_song(pid): log(f"[mở lại game {t.ten}] PID {pid} vẫn sống sau kill -9 {CHO_TAT_S:.0f} s -> bỏ"); return None
        time.sleep(1.0)
        truoc = ds_game()
        r = subprocess.run(["/bin/zsh", MO_GAME, str(n)], capture_output=True, text=True, timeout=60)
        log(f"[mở lại game {t.ten}] mo_game.sh {n}: mã {r.returncode} {(r.stdout + r.stderr).strip()[:120]}")
        if r.returncode != 0: return None
        moi = None; end = time.time() + CHO_MO_S
        while time.time() < end and moi is None:
            for p in sorted(ds_game() - truoc):
                if M.cmd_file(p) == cmd and M.find_wid(p): moi = p; break
            else: time.sleep(1.0)
        if moi is None: log(f"[mở lại game {t.ten}] {CHO_MO_S:.0f} s chưa thấy game mới (bản {n}) có cửa sổ -> bỏ"); return None
        time.sleep(4.0)   # màn khởi động
        for k in list(cap.PHIM.giu_) if cap.PHIM is not None else []:
            if k[0] == pid: cap.PHIM.giu_.discard(k)
        t.doi_pid(moi)
        log(f"[mở lại game {t.ten}] game mới PID {moi} (cũ {pid}) -> đăng nhập; SỬA TEN_PID trong train/chay.py + train/DANG_LAM.md mục 4: {t.ten} = {moi}")
        for lan in (1, 2):
            if t.dang_nhap(toi_da=2): return moi
            if t.dn_het: break
            time.sleep(3.0)
        if getattr(t, "cap_nhat", False):
            log(f"[mở lại game {t.ten}] game mới (PID {moi}) hiện hộp CÓ BẢN MỚI chỉ có nút CẬP NHẬT (dang_nhap.py mã 2): DỪNG HẲN, không thử lại, không kill tiếp. Người dùng bấm CẬP NHẬT (tool không tự bấm), rồi mở game bằng dylib/mo_game.sh")
            return None
        log(f"[mở lại game {t.ten}] đăng nhập game mới (PID {moi}) không được -> bỏ"); return None
    except Exception as e:
        import traceback
        log(f"[mở lại game {t.ten}] LỖI {e!r}\n{traceback.format_exc()}"); return None


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) == 3 and a[0] == "--kho":
        pid, ten = int(a[1]), a[2]
        n, cmd, buoc = ke_hoach(pid, ten)
        print(f"PID {pid} ({ten}): là game = {la_game(pid)}, AUTOCLICK_FILE = {cmd}, bản N = {n}")
        for b in buoc: print("  [THỬ KHÔ] sẽ chạy:", b)
        sys.exit(0 if n is not None else 1)
    print(__doc__); sys.exit(2)
