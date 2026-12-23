#!/usr/bin/env python3
"""HINH GIAI THICH: duong doc co 2 duong (trai / phai), duong ngang chi co 1. So do: do_dac/SO_DO.md muc L (hop than 32 x 15 tu y + 4 toi y + 19; bom roi o chua (x, y + 4) = mep TREN cua than; dinh khi >= 316 / 480 px2 than nam tren o co tia).
   PY ve_hai_duong.py RA.png"""
import sys
import numpy as np, cv2
from Quartz import CGBitmapContextCreate, CGColorSpaceCreateDeviceRGB, kCGImageAlphaPremultipliedLast, CGContextSetTextPosition, CGColorCreateGenericRGB
from CoreText import CTFontCreateWithName, CTLineCreateWithAttributedString, CTLineDraw, CTLineGetTypographicBounds, kCTFontAttributeName, kCTForegroundColorAttributeName
from Foundation import NSAttributedString

def chu(im, s, x, y, co=22, mau=(232, 236, 244), dam=False):
    f = CTFontCreateWithName("HelveticaNeue-Bold" if dam else "HelveticaNeue", co, None)
    l = CTLineCreateWithAttributedString(NSAttributedString.alloc().initWithString_attributes_(s, {kCTFontAttributeName: f, kCTForegroundColorAttributeName: CGColorCreateGenericRGB(mau[2] / 255., mau[1] / 255., mau[0] / 255., 1)}))
    w = int(CTLineGetTypographicBounds(l, None, None, None)[0]) + 4; h = int(co * 1.5); d = bytearray(w * h * 4)
    c = CGBitmapContextCreate(d, w, h, 8, w * 4, CGColorSpaceCreateDeviceRGB(), kCGImageAlphaPremultipliedLast); CGContextSetTextPosition(c, 1, co * .42); CTLineDraw(l, c)
    a = np.frombuffer(bytes(d), np.uint8).reshape(h, w, 4); w = min(w, im.shape[1] - x); h = min(h, im.shape[0] - y)
    if w <= 0 or h <= 0: return
    v = im[y:y + h, x:x + w].astype(np.float32); al = a[:h, :w, 3:4] / 255.; im[y:y + h, x:x + w] = (v * (1 - al) + a[:h, :w, 2::-1]).clip(0, 255).astype(np.uint8)

BG, O, KE = (43, 31, 26), (62, 48, 42), (120, 104, 96)
XANH, DO, VANG, TRANG, MO = (129, 230, 122), (90, 90, 235), (80, 200, 255), (244, 236, 232), (176, 160, 150)
S = 6                                    # 1 px game = 6 px hinh
W, H = 2040, 1010; im = np.full((H, W, 3), BG, np.uint8)
chu(im, "Vì sao đường dọc có 2 đường mà đường ngang chỉ có 1", 40, 24, 36, TRANG, True)
chu(im, "Khung vàng = thân nhân vật theo số đã đo (rộng 32, cao 15 px). Chấm đỏ = điểm game dùng để quyết bom rơi ô nào: nó nằm ở MÉP TRÊN của thân, không ở giữa.", 40, 76, 21, MO)
chu(im, "Dính khi từ 2/3 thân trở lên nằm trên ô có tia. Đứng vắt hai ô thì tia của riêng một ô không trúng.", 40, 106, 21, MO)

def canh(x0, y0, cot, hang, tieu, mau_tieu):
    """ve luoi cot x hang o tai (x0, y0); tra ham doi toa do game (goc luoi = 0, 0) -> px hinh"""
    for r in range(hang):
        for c in range(cot):
            cv2.rectangle(im, (x0 + c * 40 * S, y0 + r * 40 * S), (x0 + (c + 1) * 40 * S, y0 + (r + 1) * 40 * S), O, -1)
            cv2.rectangle(im, (x0 + c * 40 * S, y0 + r * 40 * S), (x0 + (c + 1) * 40 * S, y0 + (r + 1) * 40 * S), KE, 2)
    chu(im, tieu, x0, y0 - 44, 25, mau_tieu, True)
    return lambda x, y: (int(x0 + x * S), int(y0 + y * S))

def than(P, cx, cy, o_bom, ok):
    """cx, cy = tam than (toa do game trong canh); o_bom = (cot, hang) bom roi: to do nhat"""
    c, r = o_bom; a, b = P(c * 40, r * 40), P(c * 40 + 40, r * 40 + 40); lop = im.copy(); cv2.rectangle(lop, a, b, (70, 70, 190), -1); cv2.addWeighted(lop, .35, im, .65, 0, im)
    a, b = P(cx - 16, cy - 7.5), P(cx + 16, cy + 7.5); lop = im.copy(); cv2.rectangle(lop, a, b, VANG, -1); cv2.addWeighted(lop, .55, im, .45, 0, im); cv2.rectangle(im, a, b, VANG, 3)
    cv2.circle(im, P(cx, cy - 7.5), 9, DO, -1); cv2.circle(im, P(cx, cy - 7.5), 9, TRANG, 2)

Y0 = 230
# ---- canh 1, 2: duong doc (2 cot x 1 hang)
for k, (dx, ten, cot_bom, pt) in enumerate(((-3, "Đường dọc, bên TRÁI đường kẻ", 0, "59 % thân ở cột trái, 41 % ở cột phải"), (3, "Đường dọc, bên PHẢI đường kẻ", 1, "41 % thân ở cột trái, 59 % ở cột phải"))):
    x0 = 40 + k * 520; P = canh(x0, Y0, 2, 1, ten, XANH)
    cv2.line(im, P(40, 0), P(40, 40), TRANG, 3); than(P, 40 + dx, 20, (cot_bom, 0), True)
    chu(im, "Bom rơi cột " + ("trái" if cot_bom == 0 else "phải") + " (ô tô đỏ).", x0, Y0 + 40 * S + 16, 22, TRANG)
    chu(im, pt + ":", x0, Y0 + 40 * S + 48, 22, MO); chu(im, "chưa tới 2/3, tia dọc của riêng một cột không trúng.", x0, Y0 + 40 * S + 78, 22, MO)
    chu(im, "DÙNG ĐƯỢC", x0, Y0 + 40 * S + 116, 24, XANH, True)
chu(im, "Hai đường này cách nhau 6 px. Muốn bom rơi cột nào thì đứng bên đó.", 40, Y0 + 40 * S + 170, 23, TRANG)
# ---- canh 3, 4: duong ngang (1 cot x 2 hang)
x0 = 1110; P = canh(x0, Y0, 1, 2, "Đường ngang: thân vắt hai hàng", XANH)
cv2.line(im, P(0, 40), P(40, 40), TRANG, 3); than(P, 20, 40, (0, 0), True)
chu(im, "Mép trên của thân còn ở hàng trên", x0, Y0 + 80 * S + 16, 22, TRANG); chu(im, "nên bom rơi HÀNG TRÊN.", x0, Y0 + 80 * S + 46, 22, TRANG)
chu(im, "50 % thân ở mỗi hàng: tia ngang của", x0, Y0 + 80 * S + 78, 22, MO); chu(im, "riêng một hàng không trúng.", x0, Y0 + 80 * S + 108, 22, MO)
chu(im, "DÙNG ĐƯỢC", x0, Y0 + 80 * S + 146, 24, XANH, True)
x0 = 1570; P = canh(x0, Y0, 1, 2, "Muốn bom rơi hàng dưới", DO)
cv2.line(im, P(0, 40), P(40, 40), TRANG, 3); than(P, 20, 40 + 7.5 + .6, (0, 1), False)
chu(im, "Mép trên của thân phải xuống", x0, Y0 + 80 * S + 16, 22, TRANG); chu(im, "dưới đường kẻ thì bom mới rơi", x0, Y0 + 80 * S + 46, 22, TRANG); chu(im, "hàng dưới.", x0, Y0 + 80 * S + 76, 22, TRANG)
chu(im, "Lúc đó 100 % thân đã nằm ở hàng", x0, Y0 + 80 * S + 108, 22, MO); chu(im, "dưới: không còn vắt hai hàng.", x0, Y0 + 80 * S + 138, 22, MO)
chu(im, "KHÔNG PHẢI ĐƯỜNG NÂNG CAO", x0, Y0 + 80 * S + 176, 24, DO, True)
chu(im, "Giữa hai hàng chỉ có một đường. Đứng trên đó bom rơi hàng trên; muốn bom rơi hàng dưới thì nhích xuống 8 px, thả, rồi lên lại.", 40, 950, 23, TRANG)
cv2.imwrite(sys.argv[1], im); print("xong", sys.argv[1])
