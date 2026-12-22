"""Bấm chuột ngầm vào game. Bản Windows: cmd = hwnd cửa sổ game (macro.cmd_file(pid)), bấm bằng win_game (PostMessage +
móc GetCursorPos), không cần dylib.
    chuot.phai(cmd, x, y)    # chuột phải 1 lần
    chuot.di(cmd, x, y)      # đỗ con trỏ game ở (x, y) (con trỏ thật không đổi)
phai / keo / di nhận toạ độ THẬT của cửa sổ (kiểu Mac, gồm 32 px tiêu đề); thêm lon=True thì (x, y) là toạ độ đo ở
800x632 và được đổi sang cửa sổ 1200x932 (cua_so.toa_do)."""
import os, sys, time
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, D)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(D)), "SacNuocAutoClick"))
from cua_so import toa_do
import win_game as W


def co_phai(pid): return True
def co_go(pid): return True
def co_di(pid): return True


def phai(cmd, x, y, cho=3.0, lon=False):
    x, y = toa_do(x, y, lon)
    return W.phai(cmd, x, y)


def go_chu(cmd, text, cho=3.0):
    """Đưa chuỗi vào ô nhập đang chọn của game (WM_CHAR, không qua bộ gõ tiếng Việt)."""
    return W.go_chu(cmd, text)


def keo(cmd, x1, y1, x2, y2, cho=3.0, lon=False):
    """Kéo thả chuột trái từ (x1,y1) tới (x2,y2) (~0,5 s)."""
    x1, y1 = toa_do(x1, y1, lon); x2, y2 = toa_do(x2, y2, lon)
    return W.keo(cmd, x1, y1, x2, y2)


def di(cmd, x, y, cho=1.0, lon=False):
    """Đỗ con trỏ game ở (x, y): sau mỗi cú bấm con trỏ game về đây (không về chỗ chuột thật), khỏi che nhân vật."""
    x, y = toa_do(x, y, lon)
    return W.di(cmd, x, y)
