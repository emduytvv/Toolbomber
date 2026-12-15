"""Thử bấm: g.py shot [ten]  -> chụp cửa sổ game (cỡ thật) ra scratchpad/ten.png
            g.py click X Y [ten] -> bấm 1 lần tại X,Y (toạ độ cửa sổ thật, gồm thanh tiêu đề) rồi chụp sau 0,6 s"""
import sys, os, time, subprocess
import Quartz as Q, numpy as np, cv2

S = os.path.dirname(os.path.abspath(__file__))
CMD = os.path.expanduser("~/SacNuocAutoClick/command.txt")


def pid():
    return int(subprocess.run(["pgrep", "-f", "SacNuocOnline.app/Contents/MacOS"], capture_output=True, text=True).stdout.split()[0])


def wid(p):
    ws = [w for w in Q.CGWindowListCopyWindowInfo(Q.kCGWindowListOptionAll, Q.kCGNullWindowID)
          if w.get("kCGWindowOwnerPID") == p and w.get("kCGWindowLayer") == 0 and w["kCGWindowBounds"]["Height"] > 30]
    return max(ws, key=lambda w: w["kCGWindowBounds"]["Width"] * w["kCGWindowBounds"]["Height"])["kCGWindowNumber"]


_W = {}


def grab_raw():
    p = _W.get("pid") or _W.setdefault("pid", pid())
    w = _W.get("wid") or _W.setdefault("wid", wid(p))
    img = Q.CGWindowListCreateImage(Q.CGRectNull, Q.kCGWindowListOptionIncludingWindow, w,
                                    Q.kCGWindowImageBoundsIgnoreFraming | Q.kCGWindowImageNominalResolution)
    W, H, b = Q.CGImageGetWidth(img), Q.CGImageGetHeight(img), Q.CGImageGetBytesPerRow(img)
    return np.frombuffer(Q.CGDataProviderCopyData(Q.CGImageGetDataProvider(img)), np.uint8).reshape(H, b // 4, 4)[:, :W, :3]


def shot(name="s"):
    img = Q.CGWindowListCreateImage(Q.CGRectNull, Q.kCGWindowListOptionIncludingWindow, wid(pid()),
                                    Q.kCGWindowImageBoundsIgnoreFraming | Q.kCGWindowImageNominalResolution)
    w, h, b = Q.CGImageGetWidth(img), Q.CGImageGetHeight(img), Q.CGImageGetBytesPerRow(img)
    a = np.frombuffer(Q.CGDataProviderCopyData(Q.CGImageGetDataProvider(img)), np.uint8).reshape(h, b // 4, 4)[:, :w, :3]
    cv2.imwrite(f"{S}/{name}.png", a)
    print(name, w, h)
    return a


def click(x, y):
    tmp = CMD + ".tmp"
    open(tmp, "w").write(f"{x} {y} 0.3")
    os.rename(tmp, CMD)  # ghi một lần, game không đọc nửa chừng
    time.sleep(0.35)     # đúng 1 nhịp 0,2 s rơi vào; nhịp sau bị chặn bởi khoảng 0,3 s
    os.remove(CMD)


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "shot": shot(a[1] if len(a) > 1 else "s")
    elif a[0] == "click":
        click(int(a[1]), int(a[2])); time.sleep(0.6); shot(a[3] if len(a) > 3 else "s")
