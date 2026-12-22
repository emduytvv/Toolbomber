"""Đọc đồng hồ góc phải (chế độ đặt bom) theo kiểu đèn 7 đoạn: xem đoạn nào sáng vàng."""
import os, subprocess
from PIL import Image

DIR = os.path.dirname(os.path.abspath(__file__))
BOX = (1020, 105, 1180, 170)               # vùng đồng hồ trên cửa sổ 1200x932
DIGITS_X = (17, 47, 89, 119)                # mép trái 4 chữ số trong vùng trên, mỗi số rộng 25, cao 34 từ y=20
SEG = {"a": (12, 1), "b": (23, 9), "c": (23, 25), "d": (12, 32), "e": (1, 25), "f": (1, 9), "g": (12, 16)}
CODE = {"abcdef": 0, "bc": 1, "abdeg": 2, "abcdg": 3, "bcfg": 4, "acdfg": 5, "acdefg": 6,
        "abc": 7, "abcdefg": 8, "abcdfg": 9, "abcf": 7}


def lit(im, x, y):
    for dx in (-1, 0, 1):
        for dy in (-1, 0, 1):
            r, g, b = im.getpixel((x + dx, y + dy))[:3]
            if r > 180 and b < 90: return True
    return False


def read(crop):
    """crop: ảnh RGB vùng BOX. Trả về số giây còn lại, hoặc None nếu không phải đồng hồ."""
    ds = []
    for x0 in DIGITS_X:
        code = "".join(s for s, (dx, dy) in SEG.items() if lit(crop, x0 + dx, 20 + dy))
        if code not in CODE: return None
        ds.append(CODE[code])
    return (ds[0] * 10 + ds[1]) * 60 + ds[2] * 10 + ds[3]


def read_window(pid):
    """Số giây trên đồng hồ của bản game PID; None nếu không thấy đồng hồ; False nếu không chụp được cửa sổ."""
    import sys; sys.path.insert(0, DIR)
    import macro
    wid = macro.find_wid(int(pid))
    a = macro.grab(wid) if wid else None   # BGR 932x1200 kiểu cửa sổ Mac
    if a is None: return False
    im = Image.fromarray(a[:, :, ::-1].copy())
    return read(im.crop(BOX))


if __name__ == "__main__":
    import sys
    for f in sys.argv[1:]:
        s = read(Image.open(f).convert("RGB"))
        print(f.rsplit("/", 1)[-1], None if s is None else f"{s // 60:02d}:{s % 60:02d}")
