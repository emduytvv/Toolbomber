"""Bấm chuột ngầm vào game qua dylib (BomberTool/dylib). Dùng chung cho mọi tool.
    import sys; sys.path.insert(0, os.path.expanduser("~/BomberTool/dylib")); import chuot
    chuot.phai(cmd, x, y)    # chuột phải 1 lần (cần game mở bằng mo_game.sh)
    chuot.di(cmd, x, y)      # chỉ di chuột (dời con trỏ game), cần dylib có "di" (chuot.co_di(pid))
cmd = file lệnh của game (macro.cmd_file(pid)). Bấm trái thì dùng macro.click như cũ.
phai / keo / di nhận toạ độ THẬT của cửa sổ; thêm lon=True thì (x, y) là toạ độ đo ở 800x632 và được đổi sang cửa sổ
1200x932 (cua_so.toa_do). lon=False (mặc định): không đổi gì."""
import os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cua_so import toa_do


def co_phai(pid):
    """Dylib đang nạp trong game có hiểu chuột phải không (file /tmp/sacnuoc_autoclick_<pid> chứa "phai")."""
    try: return "phai" in open(f"/tmp/sacnuoc_autoclick_{pid}").read()
    except OSError: return False


def phai(cmd, x, y, cho=3.0, lon=False):
    """Ghi "X Y 1lan phai", chờ dylib bấm xong (file lệnh biến mất). True = đã bấm."""
    x, y = toa_do(x, y, lon)
    open(cmd + ".tmp", "w").write(f"{x} {y} 1lan phai")
    os.rename(cmd + ".tmp", cmd)
    end = time.perf_counter() + cho
    while os.path.exists(cmd) and time.perf_counter() < end: time.sleep(0.01)
    return not os.path.exists(cmd)


def co_go(pid):
    """Dylib có lệnh "go" (đưa chữ thẳng vào ô nhập, bỏ qua bộ gõ macOS) không."""
    try: return "go" in open(f"/tmp/sacnuoc_autoclick_{pid}").read().split()
    except OSError: return False


def go_chu(cmd, text, cho=3.0):
    """Đưa chuỗi vào ô nhập đang chọn của game. Gõ bằng phím ảo thì bộ gõ tiếng Việt (Telex) của macOS làm sai chữ."""
    open(cmd + ".tmp", "w").write("go " + text.encode("utf-8").hex())
    os.rename(cmd + ".tmp", cmd)
    end = time.perf_counter() + cho
    while os.path.exists(cmd) and time.perf_counter() < end: time.sleep(0.01)
    return not os.path.exists(cmd)


def keo(cmd, x1, y1, x2, y2, cho=3.0, lon=False):
    """Kéo thả chuột trái từ (x1,y1) tới (x2,y2) (~0,5 s). Cần dylib BomberTool có "keo"."""
    x1, y1 = toa_do(x1, y1, lon); x2, y2 = toa_do(x2, y2, lon)
    open(cmd + ".tmp", "w").write(f"keo {x1} {y1} {x2} {y2}")
    os.rename(cmd + ".tmp", cmd)
    end = time.perf_counter() + cho
    while os.path.exists(cmd) and time.perf_counter() < end: time.sleep(0.01)
    time.sleep(0.55)  # chờ dylib kéo xong
    return not os.path.exists(cmd)


def co_di(pid):
    """Dylib có lệnh "di" (chỉ di chuột, không bấm) không. Cần game mở bằng dylib BomberTool bản 15/12/2026 trở đi."""
    try: return "di" in open(f"/tmp/sacnuoc_autoclick_{pid}").read().split()
    except OSError: return False


def di(cmd, x, y, cho=1.0, lon=False):
    """Chỉ di chuột tới (x, y), không bấm: con trỏ của game (mũi tên xanh, SDL vẽ ở chỗ di chuột cuối) đứng ở cú bấm
    cuối cùng của tool và có lúc che mũi tên đỏ trên đầu nhân vật mình -> dời nó ra ngoài bàn đấu. True = đã di."""
    x, y = toa_do(x, y, lon)
    open(cmd + ".tmp", "w").write(f"di {x} {y}")
    os.rename(cmd + ".tmp", cmd)
    end = time.perf_counter() + cho
    while os.path.exists(cmd) and time.perf_counter() < end: time.sleep(0.01)
    return not os.path.exists(cmd)
