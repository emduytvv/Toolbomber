#!/usr/bin/env python3
"""HINH GIAI THICH: vi sao o goc sat qua bom khong di tiep theo duong duoc: than nhan vat co be rong (32 x 15 px), dung tren duong thi mot phan than nam o o ben canh.
   Ve theo DIEM XEP O (x, y + 4), quy uoc 3 duong moi o (SO_DO.md muc L).   PY ve_than_cham_bom.py RA.png"""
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
DOC, NGANG, VANG, TRANG, MO, DO, XANH, BOM = (235, 170, 90), (220, 120, 200), (80, 200, 255), (244, 236, 232), (176, 160, 150), (90, 90, 235), (129, 230, 122), (200, 80, 135)
S = 6; W, H = 1760, 900; im = np.full((H, W, 3), BG, np.uint8)
chu(im, "Vì sao ở góc sát quả bom không chạy tiếp theo đường được", 40, 24, 36, TRANG, True)
chu(im, "Khung vàng = thân nhân vật (rộng 32, cao 15 px). Đứng trên đường thì một phần thân nằm ở ô bên cạnh. Quả bom chặn như tường: thân không được đè lên ô có bom.", 40, 78, 21, MO)

def canh(x0, y0, ten, mau):
    P = lambda x, y: (int(x0 + x * S), int(y0 + y * S))
    for r in range(2):
        for c in range(2):
            cv2.rectangle(im, P(c * 40, r * 40), P(c * 40 + 40, r * 40 + 40), (60, 45, 110) if (c, r) == (1, 1) else O, -1); cv2.rectangle(im, P(c * 40, r * 40), P(c * 40 + 40, r * 40 + 40), KE, 2)
    cv2.circle(im, P(60, 60), 60, BOM, -1); cv2.circle(im, P(60, 60), 60, TRANG, 3); chu(im, "bom", P(60, 60)[0] - 26, P(60, 60)[1] - 18, 26, TRANG, True)
    # duong: o tren trai co duong phai + duong duoi; o duoi trai KHONG co duong phai (ben kia la bom); o tren phai co duong trai, KHONG co duong duoi (ben duoi la bom)
    cv2.line(im, P(37, 2), P(37, 38), DOC, 4); cv2.line(im, P(43, 2), P(43, 38), DOC, 4); cv2.line(im, P(2, 32.5), P(38, 32.5), NGANG, 4)
    chu(im, ten, x0, y0 - 46, 25, mau, True)
    return P

def than(P, x, y, ok):
    a, b = P(x - 16, y), P(x + 16, y + 15); lop = im.copy(); cv2.rectangle(lop, a, b, VANG, -1); cv2.addWeighted(lop, .35, im, .65, 0, im)
    if not ok:                                                    # phan de len o bom
        a2, b2 = P(max(x - 16, 40), max(y, 40)), P(x + 16, y + 15); cv2.rectangle(im, a2, b2, DO, -1)
    cv2.rectangle(im, a, b, VANG, 3); cv2.circle(im, P(x, y), 8, DO, -1); cv2.circle(im, P(x, y), 8, TRANG, 2)

Y0 = 200
P = canh(50, Y0, "1. Đang ở đường phải của ô (điểm vàng)", XANH); than(P, 37, 14, True)
chu(im, "Thân thò 13 px sang ô bên phải.", 50, Y0 + 80 * S + 16, 22, TRANG); chu(im, "Ô đó trống nên đứng được.", 50, Y0 + 80 * S + 46, 22, TRANG)
P = canh(620, Y0, "2. Chạy thẳng xuống theo đường đó", DO); than(P, 37, 32.5, False)
chu(im, "Tới góc, phần dưới bên phải của thân", 620, Y0 + 80 * S + 16, 22, TRANG); chu(im, "(tô đỏ) đè lên ô có bom.", 620, Y0 + 80 * S + 46, 22, TRANG)
chu(im, "Game không cho. Bên dưới, cạnh quả bom,", 620, Y0 + 80 * S + 82, 22, MO); chu(im, "cũng không còn đường phải nữa.", 620, Y0 + 80 * S + 112, 22, MO)
P = canh(1190, Y0, "3. Phải lùi sang trái 13 px mới xuống được", XANH); than(P, 24, 32.5, True)
cv2.arrowedLine(im, P(37, 26), P(25, 26), TRANG, 3, tipLength=.35)
chu(im, "Lùi tới khi thân hết đè lên cột có bom", 1190, Y0 + 80 * S + 16, 22, TRANG); chu(im, "thì xuống đường dưới của ô được.", 1190, Y0 + 80 * S + 46, 22, TRANG)
chu(im, "Đoạn lùi này là khúc cam trong slide:", 1190, Y0 + 80 * S + 82, 22, MO); chu(im, "bot rời đường phải một chút ở giữa ô.", 1190, Y0 + 80 * S + 112, 22, MO)
cv2.imwrite(sys.argv[1], im); print("xong", sys.argv[1])
