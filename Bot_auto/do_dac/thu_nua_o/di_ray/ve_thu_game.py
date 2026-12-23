#!/usr/bin/env python3
"""HINH cua bo thu tay lai (thu_game_ray.py), ve theo DIEM XEP O (x, y + 4), moi o 3 vach (do_dac/SO_DO.md muc L). Vach chi ve o cho DUONG THAT SU CO (o ben kia di duoc).
   PY ve_thu_game.py hoc RA.png                          san luc vao tran + 8 cho sinh
   PY ve_thu_game.py vet BAN_GHI_thu_game_ray.jsonl.gz RA.png [luot]     vet that cua mot luot de len vach"""
import gzip, json, os, sys
import numpy as np, cv2
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
from thu_game_ray import SAN_DAU, CHO_SINH, COT, HANG
BG, O, KE, HOP, TUONG = (43, 31, 26), (92, 72, 62), (120, 104, 96), (58, 45, 39), (30, 22, 18)
DOC, NGANG, VANG, TRANG, MO, DO = (235, 170, 90), (220, 120, 200), (80, 200, 255), (244, 236, 232), (190, 176, 168), (90, 90, 235)


def chu(im, s, x, y, co=22, mau=TRANG, dam=False):
    from Quartz import CGBitmapContextCreate, CGColorSpaceCreateDeviceRGB, kCGImageAlphaPremultipliedLast, CGContextSetTextPosition, CGColorCreateGenericRGB
    from CoreText import CTFontCreateWithName, CTLineCreateWithAttributedString, CTLineDraw, CTLineGetTypographicBounds, kCTFontAttributeName, kCTForegroundColorAttributeName
    from Foundation import NSAttributedString
    f = CTFontCreateWithName("HelveticaNeue-Bold" if dam else "HelveticaNeue", co, None)
    l = CTLineCreateWithAttributedString(NSAttributedString.alloc().initWithString_attributes_(s, {kCTFontAttributeName: f, kCTForegroundColorAttributeName: CGColorCreateGenericRGB(mau[2] / 255., mau[1] / 255., mau[0] / 255., 1)}))
    w = int(CTLineGetTypographicBounds(l, None, None, None)[0]) + 4; h = int(co * 1.5); d = bytearray(w * h * 4)
    c = CGBitmapContextCreate(d, w, h, 8, w * 4, CGColorSpaceCreateDeviceRGB(), kCGImageAlphaPremultipliedLast); CGContextSetTextPosition(c, 1, co * .42); CTLineDraw(l, c)
    a = np.frombuffer(bytes(d), np.uint8).reshape(h, w, 4); w = min(w, im.shape[1] - x); h = min(h, im.shape[0] - y)
    if w <= 0 or h <= 0: return
    v = im[y:y + h, x:x + w].astype(np.float32); al = a[:h, :w, 3:4] / 255.; im[y:y + h, x:x + w] = (v * (1 - al) + a[:h, :w, 2::-1]).clip(0, 255).astype(np.uint8)


def san(im, luoi, x0, y0, S, c0=0, r0=0, c1=COT, r1=HANG, chan=()):
    P = lambda x, y: (int(x0 + (x - c0 * 40) * S), int(y0 + (y - r0 * 40) * S)); mo = lambda c, r: 0 <= c < COT and 0 <= r < HANG and luoi[r * COT + c] == "0" and r * COT + c not in chan
    for r in range(r0, r1):
        for c in range(c0, c1): i = r * COT + c; cv2.rectangle(im, P(c * 40, r * 40), P(c * 40 + 40, r * 40 + 40), O if luoi[i] == "0" else TUONG if luoi[i] == "1" else HOP, -1); cv2.rectangle(im, P(c * 40, r * 40), P(c * 40 + 40, r * 40 + 40), KE, 1)
    for r in range(r0, r1):
        for c in range(c0, c1):
            if not mo(c, r): continue
            if mo(c - 1, r): cv2.line(im, P(c * 40 + 3, r * 40 + 2), P(c * 40 + 3, r * 40 + 38), DOC, 2, cv2.LINE_AA)
            if mo(c + 1, r): cv2.line(im, P(c * 40 + 37, r * 40 + 2), P(c * 40 + 37, r * 40 + 38), DOC, 2, cv2.LINE_AA)
            if mo(c, r + 1): cv2.line(im, P(c * 40 + 2, r * 40 + 32.5), P(c * 40 + 38, r * 40 + 32.5), NGANG, 2, cv2.LINE_AA)
    return P


def hoc(ra):
    S = 1.75; im = np.full((1130, 1620, 3), BG, np.uint8); P = san(im, SAN_DAU, 40, 130, S); tong = sum(CHO_SINH.values())
    for (c, r), n in CHO_SINH.items(): cv2.circle(im, P(c * 40 + 20, r * 40 + 24), 11, DO, -1, cv2.LINE_AA); cv2.circle(im, P(c * 40 + 20, r * 40 + 24), 11, TRANG, 2, cv2.LINE_AA)
    chu(im, "Đầu trận: 8 chỗ sinh ra đều chưa có đoạn đường nâng cao nào dài quá một ô", 40, 26, 34, TRANG, True); chu(im, "Sân Thuyền Chiến 15 lúc vào trận. Chấm đỏ = chỗ HLM36 sinh ra. Ô sáng = đi được, ô tối = thùng, ô đen = tường.", 40, 76, 21, MO)
    x = 1130; chu(im, "Vạch xanh: đường trái / phải", x, 140, 22, DOC, True); chu(im, "(chỉ có khi ô bên cạnh cũng trống)", x, 170, 20, MO); chu(im, "Vạch hồng: đường dưới", x, 212, 22, NGANG, True); chu(im, "(chỉ có khi ô dưới cũng trống)", x, 242, 20, MO)
    chu(im, "Lái thử cần gì, đầu trận có gì", x, 310, 24, TRANG, True)
    for k, (a, b) in enumerate((("Chạy thẳng trên vạch ≥ 2 ô", "0 / 8 chỗ"), ("Giao điểm trống đủ 4 ô", "0 / 8 chỗ"), ("Góc chữ L", "2 / 8 chỗ"), ("Không có ô kề nào trống", "2 / 8 chỗ"))): chu(im, a, x, 360 + 40 * k, 21, TRANG); chu(im, b, x + 330, 360 + 40 * k, 21, VANG, True)
    chu(im, f"Số trận đã đếm: {tong} trận gần nhất", x, 550, 20, MO); chu(im, "Chỗ sinh ra (cột, hàng): số trận", x, 600, 21, TRANG, True)
    for k, ((c, r), n) in enumerate(CHO_SINH.items()): chu(im, f"C{c} H{r}: {n}", x + 200 * (k % 2), 640 + 34 * (k // 2), 20, MO)
    chu(im, "Phải phá thùng trước thì mới có đường để lái.", 40, 1062, 24, VANG, True); cv2.imwrite(ra, im)


def vet(f, ra, luot=0):
    e = None; k = 0; L = None
    for l in gzip.open(f, "rt"):
        d = json.loads(l)
        if d.get("luoi") and (e is None): L = d["luoi"]
        if d.get("sk") == "thu_ray":
            if k == luot: e = d; break
            k += 1
    if e is None: sys.exit(f"khong co luot {luot}")
    V = [(z[1], z[2] + 4) for z in e["dong"]]; c0 = max(int(min(v[0] for v in V) // 40) - 1, 0); c1 = min(int(max(v[0] for v in V) // 40) + 2, COT); r0 = max(int(min(v[1] for v in V) // 40) - 1, 0); r1 = min(int(max(v[1] for v in V) // 40) + 2, HANG)
    S = min(1500 / ((c1 - c0) * 40), 850 / ((r1 - r0) * 40)); im = np.full((int((r1 - r0) * 40 * S) + 150, max(int((c1 - c0) * 40 * S) + 80, 1100), 3), BG, np.uint8); P = san(im, L, 40, 110, S, c0, r0, c1, r1)
    for a, b in zip(V, V[1:]): cv2.line(im, P(*a), P(*b), VANG, 3, cv2.LINE_AA)
    chu(im, "Vệt thật trong game (vàng) đè lên các đường nâng cao", 40, 20, 30, TRANG, True); chu(im, f"{os.path.basename(f)}, lượt {luot}, {len(V)} nhịp, trả phím vì: {e['ly']}", 40, 64, 20, MO); cv2.imwrite(ra, im)


if __name__ == "__main__":
    if sys.argv[1] == "hoc": hoc(sys.argv[2])
    else: vet(sys.argv[2], sys.argv[3], int(sys.argv[4]) if len(sys.argv) > 4 else 0)
