"""Video vet di that cua bot o mot tran lo 28, toc that. PY video.py DU_LIEU.pkl TRAN GIO_DAU GIO_CUOI "tieu de" RA.mp4 RA.png      Du lieu: lay.py. Chi doc."""
import sys, pickle, bisect
sys.dont_write_bytecode = True
import numpy as np, cv2
from Quartz import CGBitmapContextCreate, CGColorSpaceCreateDeviceRGB, kCGImageAlphaPremultipliedLast, CGContextSetTextPosition, CGColorCreateGenericRGB
from CoreText import CTFontCreateWithName, CTLineCreateWithAttributedString, CTLineDraw, CTLineGetTypographicBounds, kCTFontAttributeName, kCTForegroundColorAttributeName
from Foundation import NSAttributedString
NHO = {}; h = lambda s: tuple(int(s[i:i + 2], 16) for i in (5, 3, 1))      # "#RRGGBB" -> BGR
BG, O, KE, TUONG, THUNG, DOC, NGANG, XANH, CAM, VANG, DO, BOM, BOMD, TIA = map(h, ("#1A1F2B", "#262C3A", "#3A4458", "#5A6273", "#A97440", "#3F7FB5", "#9A5CA3", "#7AE681", "#FF9F3F", "#FFD54A", "#FF6B5E", "#3D7BE0", "#8B46C8", "#D7443C"))
def chu(im, s, x, y, co=22, mau="#E8ECF4", dam=False, giua=False):
    k = (s, co, mau, dam)
    if k not in NHO:
        m = h(mau); f = CTFontCreateWithName("HelveticaNeue-Bold" if dam else "HelveticaNeue", co, None); l = CTLineCreateWithAttributedString(NSAttributedString.alloc().initWithString_attributes_(s, {kCTFontAttributeName: f, kCTForegroundColorAttributeName: CGColorCreateGenericRGB(m[2] / 255, m[1] / 255, m[0] / 255, 1)}))
        w = int(CTLineGetTypographicBounds(l, None, None, None)[0]) + 4; H = int(co * 1.5); d = bytearray(w * H * 4); c = CGBitmapContextCreate(d, w, H, 8, w * 4, CGColorSpaceCreateDeviceRGB(), kCGImageAlphaPremultipliedLast); CGContextSetTextPosition(c, 1, co * .42); CTLineDraw(l, c); NHO[k] = np.frombuffer(bytes(d), np.uint8).reshape(H, w, 4).copy()
    a = NHO[k]; H, w = a.shape[:2]; x, y = int(x - (w / 2 if giua else 0)), int(y - (H / 2 if giua else 0)); w2, H2 = min(w, im.shape[1] - x), min(H, im.shape[0] - y)
    if x < 0 or y < 0 or w2 <= 0 or H2 <= 0: return
    v = im[y:y + H2, x:x + w2].astype(np.float32); al = a[:H2, :w2, 3:4] / 255.; im[y:y + H2, x:x + w2] = (v * (1 - al) + a[:H2, :w2, 2::-1]).clip(0, 255).astype(np.uint8)
so = lambda v, le=1: (("%." + str(le) + "f") % v).replace(".", ",")
R = pickle.load(open(sys.argv[1], "rb")); T, g0, g1, tieu, mp4, png = sys.argv[2], float(sys.argv[3]), float(sys.argv[4]), *sys.argv[5:8]
S = [s for s in R["S" + T] if g0 - 4 <= s["gio"] <= g1 + .1]; gs = [s["gio"] for s in S]; V = [z for z in max(R[T], key=len) if g0 - 4 <= z[1] <= g1 + .1]; gv = [z[1] for z in V]
P, TR, LE = 64, 76, 24; W, H = 15 * P + 2 * LE + 430, 13 * P + TR + LE; X = lambda x: int(round(LE + x * P / 40)); Y = lambda y: int(round(TR + y * P / 40))
yen = []      # dung yen theo dung cach cua cham/dung_yen.py
for i in range(len(V)):
    a, b = bisect.bisect_left(gv, gv[i] - .04), bisect.bisect_right(gv, gv[i] + .04); L = V[a:b]; yen.append(max(z[2] for z in L) - min(z[2] for z in L) <= 1 and max(z[3] for z in L) - min(z[3] for z in L) <= 1)
def trang(g, het=False):
    im = np.full((H, W, 3), BG, np.uint8); s = S[max(bisect.bisect_right(gs, g) - 1, 0)]; L = s["luoi"]; bom = {b[2] * 15 + b[1] for b in s["bom"]}; mo = lambda c, r: 0 <= c < 15 and 0 <= r < 13 and L[r * 15 + c] == "0" and r * 15 + c not in bom
    for r in range(13):
        for c in range(15):
            z = L[r * 15 + c]; p, q = (LE + c * P, TR + r * P), (LE + c * P + P, TR + r * P + P); cv2.rectangle(im, p, q, O, -1); cv2.rectangle(im, p, q, KE, 1)
            if z != "0": cv2.rectangle(im, (p[0] + 2, p[1] + 2), (q[0] - 2, q[1] - 2), TUONG if z == "1" else THUNG, -1)
    for r in range(13):
        for c in range(15):
            if not mo(c, r): continue
            x, y = c * 40, r * 40
            if mo(c - 1, r): cv2.line(im, (X(x + 3), Y(y)), (X(x + 3), Y(y + 40)), DOC, 1)
            if mo(c + 1, r): cv2.line(im, (X(x + 37), Y(y)), (X(x + 37), Y(y + 40)), DOC, 1)
            if mo(c, r + 1): cv2.line(im, (X(x), Y(y + 32.5)), (X(x + 40), Y(y + 32.5)), NGANG, 1)
    for o in s["tia"]: c, r = o % 15, o // 15; v = im[TR + r * P + 4:TR + r * P + P - 4, LE + c * P + 4:LE + c * P + P - 4]; v[:] = (v * .5 + np.array(TIA) * .5).astype(np.uint8)
    i0 = bisect.bisect_left(gv, g0 if het else g - 3.); i1 = bisect.bisect_right(gv, g); D = [z for z in V[i0:i1]]
    for lop in (1, 0):
        for a, b in zip(D, D[1:]):
            if a[2:4] != b[2:4] and abs(a[2] - b[2]) + abs(a[3] - b[3]) < 26: cv2.line(im, (X(a[2]), Y(a[3] + 4)), (X(b[2]), Y(b[3] + 4)), (24, 18, 14) if lop else XANH if a[4] else CAM, 7 if lop else 4, cv2.LINE_AA)
    for _, c, r, minh, hien in s["bom"]: p = (LE + c * P + P // 2, TR + r * P + P // 2); cv2.circle(im, p, 19, BOM if minh else BOMD, -1, cv2.LINE_AA); cv2.circle(im, p, 19, (255, 240, 230), 2, cv2.LINE_AA)
    for minh, ten, x, y, nhot, guc, song, _ in s["nguoi"]:
        if minh or guc or not song: continue
        p = (X(x), Y(y + 11.5)); cv2.circle(im, p, 18, (48, 37, 90), -1, cv2.LINE_AA); cv2.circle(im, p, 18, DO, 2, cv2.LINE_AA); chu(im, "nhốt" if nhot else "máy", *p, 14, "#FFD9D4", True, True)
    m = V[max(i1 - 1, 0)]; a, b = (X(m[2] - 16), Y(m[3] + 4)), (X(m[2] + 16), Y(m[3] + 19)); v = im[a[1]:b[1], a[0]:b[0]]; v[:] = (v * .5 + 127).astype(np.uint8); cv2.rectangle(im, a, b, (255, 255, 255), 2, cv2.LINE_AA); cv2.circle(im, (X(m[2]), Y(m[3] + 4)), 5, (48, 59, 255), -1, cv2.LINE_AA)
    chu(im, tieu, LE, 18, 30, dam=True); x = 15 * P + LE + 34; k0 = bisect.bisect_left(gv, g0); K = V[k0:i1]; tg = sum(z[5] for z in K) or 1e-9; tr = 100 * sum(z[5] for z in K if z[4]) / tg; dy = sum(z[5] for z, u in zip(K, yen[k0:i1]) if u)
    chu(im, "Giây của trận", x, 90, 22, "#A9B3C6"); chu(im, so(g), x, 116, 54, "#FFD54A", True); chu(im, "Trên đường nâng cao", x, 214, 22, "#A9B3C6"); chu(im, so(tr) + " %", x, 240, 54, "#7AE681", True); chu(im, "Đứng yên, cộng dồn", x, 338, 22, "#A9B3C6"); chu(im, so(dy, 2) + " giây", x, 364, 54, dam=True)
    y = 480
    for mau, s_, day in ((XANH, "Đang trên đường", 6), (CAM, "Ngoài đường", 6), (DOC, "Đường trái, phải", 2), (NGANG, "Đường dưới", 2), (BOM, "Bom của bot", 18), (BOMD, "Bom máy", 18), (TIA, "Đang cháy", 18), ((255, 255, 255), "Thân bot", 18)): cv2.line(im, (x, y + 15), (x + 26, y + 15), mau, day); chu(im, s_, x + 42, y, 22); y += 38
    chu(im, "Vệt giữ 3 giây gần nhất." if not het else "Cả đoạn 20 giây.", x, y + 14, 20, "#A9B3C6"); return im, tr, dy
FPS = 30; vw = cv2.VideoWriter(mp4, cv2.VideoWriter_fourcc(*"avc1"), FPS, (W + W % 2, H + H % 2)); assert vw.isOpened(); n = int(round((g1 - g0) * FPS))
bu = lambda im: cv2.copyMakeBorder(im, 0, H % 2, 0, W % 2, cv2.BORDER_CONSTANT, value=BG)
for k in range(n + 1): vw.write(bu(trang(g0 + k / FPS)[0]))
im, tr, dy = trang(g1, True)
for _ in range(2 * FPS): vw.write(bu(im))
vw.release(); cv2.imwrite(png, im); print("xong", n, "khung; tren duong %.1f %%, dung yen %.2f giay" % (tr, dy))
