#!/usr/bin/env python3
"""HINH MAU quy uoc ve moi (23/12/2026): moi o co 3 duong (trai, phai, duoi), khong co duong o mep tren. Ve theo DIEM XEP O (x, y + 4). So do: do_dac/SO_DO.md muc L.
   PY ve_ba_phia.py RA.png"""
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
DOC, NGANG, VANG, TRANG, MO, DO = (235, 170, 90), (220, 120, 200), (80, 200, 255), (244, 236, 232), (176, 160, 150), (90, 90, 235)
S = 6; W, H = 1900, 1080; im = np.full((H, W, 3), BG, np.uint8)
chu(im, "Vẽ lại đường nâng cao: mỗi ô có 3 đường, mép trên không có", 40, 24, 36, TRANG, True)
chu(im, "Vạch xanh = đường trái và đường phải của ô. Vạch hồng = đường dưới của ô. Phía dưới mỗi đường kẻ hàng không có vạch nào.", 40, 78, 22, MO)

def luoi(x0, y0, cot, hang, ten):
    P = lambda x, y: (int(x0 + x * S), int(y0 + y * S))
    for r in range(hang):
        for c in range(cot):
            cv2.rectangle(im, P(c * 40, r * 40), P(c * 40 + 40, r * 40 + 40), O, -1); cv2.rectangle(im, P(c * 40, r * 40), P(c * 40 + 40, r * 40 + 40), KE, 2)
    chu(im, ten, x0, y0 - 44, 26, TRANG, True)
    return P

# ---- trai: 3 x 3 o, moi o 3 vach (chi ve o noi o ben kia ton tai)
P = luoi(60, 190, 3, 3, "Trên sân (9 ô)")
for r in range(3):
    for c in range(3):
        cv2.line(im, P(c * 40 + 3, r * 40 + 2), P(c * 40 + 3, r * 40 + 38), DOC, 4)
        cv2.line(im, P(c * 40 + 37, r * 40 + 2), P(c * 40 + 37, r * 40 + 38), DOC, 4)
        cv2.line(im, P(c * 40 + 2, r * 40 + 32.5), P(c * 40 + 38, r * 40 + 32.5), NGANG, 4)
chu(im, "Quanh mỗi đường kẻ cột có 2 vạch xanh, cách nhau 6 px:", 60, 190 + 120 * S + 18, 22, TRANG)
chu(im, "đứng vạch nào thì nhân vật thuộc ô bên đó.", 60, 190 + 120 * S + 48, 22, TRANG)
chu(im, "Phía trên mỗi đường kẻ hàng có 1 vạch hồng, phía dưới không có.", 60, 190 + 120 * S + 84, 22, TRANG)

# ---- phai: mot o phong to
S2 = 13; x0, y0 = 980, 190
P = lambda x, y: (int(x0 + x * S2), int(y0 + y * S2))
cv2.rectangle(im, P(0, 0), P(40, 40), O, -1); cv2.rectangle(im, P(0, 40), P(40, 56), (52, 40, 35), -1)
cv2.rectangle(im, P(0, 0), P(40, 40), KE, 3); cv2.line(im, P(0, 40), P(0, 56), KE, 2); cv2.line(im, P(40, 40), P(40, 56), KE, 2)
chu(im, "Một ô phóng to", x0, y0 - 44, 26, TRANG, True)
cv2.line(im, P(3, 2), P(3, 38), DOC, 6); cv2.line(im, P(37, 2), P(37, 38), DOC, 6); cv2.line(im, P(2, 32.5), P(38, 32.5), NGANG, 6)
chu(im, "đường", P(3, 0)[0] + 12, P(0, 14)[1], 22, DOC, True); chu(im, "trái", P(3, 0)[0] + 12, P(0, 14)[1] + 28, 22, DOC, True)
chu(im, "đường", P(37, 0)[0] - 84, P(0, 14)[1], 22, DOC, True); chu(im, "phải", P(37, 0)[0] - 84, P(0, 14)[1] + 28, 22, DOC, True)
chu(im, "đường dưới", P(13, 0)[0], P(0, 32.5)[1] - 40, 22, NGANG, True)
chu(im, "mép trên: KHÔNG có đường", P(6, 0)[0], P(0, 2)[1], 22, DO, True)
# than nhan vat dang dung tren duong duoi: diem xep o = mep tren cua than
a, b = P(20 - 16, 32.5), P(20 + 16, 32.5 + 15); lop = im.copy(); cv2.rectangle(lop, a, b, VANG, -1); cv2.addWeighted(lop, .30, im, .70, 0, im); cv2.rectangle(im, a, b, VANG, 2)
cv2.circle(im, P(20, 32.5), 9, DO, -1); cv2.circle(im, P(20, 32.5), 9, TRANG, 2)
chu(im, "ô bên dưới", P(14, 0)[0], P(0, 49)[1], 22, MO)
chu(im, "Khung vàng = thân nhân vật khi đứng trên đường dưới. Chấm đỏ = điểm game dùng để xếp", x0 - 40, y0 + 56 * S2 + 16, 22, MO)
chu(im, "nhân vật vào ô (mép trên của thân). Thân thò xuống ô dưới một nửa, nhưng nhân vật", x0 - 40, y0 + 56 * S2 + 46, 22, MO)
chu(im, "vẫn thuộc ô trên, bom rơi ô trên. Vì vậy ô dưới không có đường ở mép trên của nó.", x0 - 40, y0 + 56 * S2 + 76, 22, MO)
cv2.imwrite(sys.argv[1], im); print("xong", sys.argv[1])
