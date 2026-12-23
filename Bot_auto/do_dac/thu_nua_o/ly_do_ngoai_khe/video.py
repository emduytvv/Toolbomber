#!/usr/bin/env python3
"""VIDEO doan tran THAT, phong to + cham, to mau vet theo ly do ngoai khe. Khong dung game.
   PY video.py RA.mp4 NHIP.json LY_DO TIEU_DE  TRAN:GIO_DAU:GIAY[:CHU THICH] ...      LY_DO = cac nhan (phay) to CAM; o khe = XANH; con lai = XAM"""
import sys, os, json, glob, bisect
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../..")); sys.path[:0] = [R + "/nao_pro/do"]; os.chdir(R + "/nao_pro/do"); sys.dont_write_bytecode = True
import numpy as np, cv2, canh
from Quartz import CGBitmapContextCreate, CGColorSpaceCreateDeviceRGB, kCGImageAlphaPremultipliedLast, CGContextSetTextPosition, CGColorCreateGenericRGB
from CoreText import CTFontCreateWithName, CTLineCreateWithAttributedString, CTLineDraw, CTLineGetTypographicBounds, kCTFontAttributeName, kCTForegroundColorAttributeName
from Foundation import NSAttributedString
NHO = {}
def chu(im, s, x, y, co=22, mau=(232, 236, 244), dam=False):
    k = (s, co, mau, dam)
    if k not in NHO:
        f = CTFontCreateWithName("HelveticaNeue-Bold" if dam else "HelveticaNeue", co, None); l = CTLineCreateWithAttributedString(NSAttributedString.alloc().initWithString_attributes_(s, {kCTFontAttributeName: f, kCTForegroundColorAttributeName: CGColorCreateGenericRGB(*(z / 255 for z in mau), 1)}))
        w = int(CTLineGetTypographicBounds(l, None, None, None)[0]) + 4; h = int(co * 1.5); d = bytearray(w * h * 4); c = CGBitmapContextCreate(d, w, h, 8, w * 4, CGColorSpaceCreateDeviceRGB(), kCGImageAlphaPremultipliedLast)
        CGContextSetTextPosition(c, 1, co * .42); CTLineDraw(l, c); NHO[k] = np.frombuffer(bytes(d), np.uint8).reshape(h, w, 4).copy()
    if x < 0 or y < 0 or x >= im.shape[1] or y >= im.shape[0]: return
    a = NHO[k]; h, w = a.shape[:2]; w = min(w, im.shape[1] - x); h = min(h, im.shape[0] - y); v = im[y:y + h, x:x + w].astype(np.float32); al = a[:h, :w, 3:4] / 255.; im[y:y + h, x:x + w] = (v * (1 - al) + a[:h, :w, 2::-1]).clip(0, 255).astype(np.uint8)
BG, O, TUONG, KE = (43, 31, 26), (58, 44, 38), (115, 98, 90), (78, 62, 54); THAN = 11.5      # tâm hộp THÂN (32 x 15 px, từ y + 4 tới y + 19) thấp hơn toạ độ hình 11,5 px: vẽ theo thân thì đường ngang (lệch xuống 8,5) nằm đúng đường kẻ ô
XANH, CAM, XAM = (129, 230, 122), (40, 150, 255), (170, 160, 150)
ra, nhip, ly, tieu = sys.argv[1:5]; G = json.load(open(nhip)); LY = set(ly.split(",")); P = 92; N = 9; Hv = 7; W, H = N * P + 350, Hv * P + 70; FPS = 30; CHAM = 6.0
vw = cv2.VideoWriter(ra, cv2.VideoWriter_fourcc(*"avc1"), FPS, (W, H)); assert vw.isOpened(); CA = {}
for so, doan in enumerate(sys.argv[5:], 1):
    z = doan.split(":"); t, g0, dai = z[0], float(z[1]), float(z[2]); ghi = z[3].split("|") if len(z) > 3 else []
    if t not in CA: CA[t] = canh.Canh(glob.glob(R + "/do_dac/ban_ghi/2026*_%s_pro.jsonl.gz" % t)[0])
    C = CA[t]; V = [s for s in C.S if g0 - .05 <= s["gio"] <= g0 + dai + .05 and any(n["minh"] for n in s["nguoi"])]; R_ = G[t]; rt = [r[0] for r in R_]
    M = [next((n["x"], n["y"]) for n in s["nguoi"] if n["minh"]) for s in V]; L = [R_[max(bisect.bisect_right(rt, s["t"]) - 1, 0)] for s in V]
    mx, my = (min(p[0] for p in M) + max(p[0] for p in M)) / 2, (min(p[1] for p in M) + max(p[1] for p in M)) / 2; c0 = int(min(max(round(mx / 40 - N / 2), 0), 15 - N)); r0 = int(min(max(round(my / 40 - Hv / 2), 0), 13 - Hv)); q = P / 40.
    X = lambda x, y: (int((x - c0 * 40) * q), int((y + THAN - r0 * 40) * q) + 70); tg = [s["gio"] for s in V]; tong = [0., 0., 0.]; cu = None
    def ve(i, vet=True):
        s = V[i]; im = np.full((H, W, 3), BG, np.uint8); lu = s["luoi"]
        for r in range(Hv):
            for c in range(N):
                a, b = c * P, r * P + 70; k = lu[(r + r0) * 15 + c + c0]; cv2.rectangle(im, (a + 1, b + 1), (a + P - 2, b + P - 2), TUONG if k == "1" else (60, 95, 140) if k == "2" else O, -1)
        lop = im.copy()
        bom = {b[2] * 15 + b[1] for b in s["bong"]}; mo = lambda c, r: 0 <= c + c0 < 15 and 0 <= r + r0 < 13 and lu[(r + r0) * 15 + c + c0] == "0" and (r + r0) * 15 + c + c0 not in bom
        for r in range(Hv):                                                  # khe chi ve o cho DI DUOC: cot = hai o ke ngang cung trong; hang = o nay va o duoi cung trong (nhu do_buoc2)
            for c in range(N):
                a, b = c * P, r * P + 70
                if mo(c, r) and mo(c, r + 1): cv2.rectangle(lop, (a, b + int((26.2 + THAN) * q)), (a + P, b + int((36 + THAN) * q)), (150, 60, 140), -1)
        for r in range(Hv):
            for c in range(-1, N):
                a, b = (c + 1) * P, r * P + 70
                if mo(c, r) and mo(c + 1, r): cv2.rectangle(lop, (max(a - int(5 * q), 0), b), (min(a + int(5 * q), N * P), b + P), (190, 130, 40), -1)
        im = cv2.addWeighted(lop, .42, im, .58, 0)
        for w in s["tia"]:
            c, r = w[0] - c0, w[1] - r0
            if 0 <= c < N and 0 <= r < Hv and w[2] > .2: cv2.rectangle(im, (c * P + 6, r * P + 76), (c * P + P - 7, r * P + 64 + P), (70, 80, 230), -1)
        for b in s["bong"]:
            c, r = b[1] - c0, b[2] - r0
            if 0 <= c < N and 0 <= r < Hv:
                con = max(2.95 - (s["t"] - C.hien[b[0]]), 0); m = (c * P + P // 2, r * P + 70 + P // 2); cv2.circle(im, m, 27, (245, 140, 70) if b[0] in C.minh else (200, 70, 140), -1, cv2.LINE_AA); chu(im, ("%.1f" % con).replace(".", ","), m[0] - 14, m[1] - 14, 19, (255, 255, 255), True)
        for n in s["nguoi"]:
            if n["minh"] or n.get("guc"): continue
            p = X(n["x2"], n["y2"])
            if 0 < p[0] < N * P and 70 < p[1] < H: cv2.circle(im, p, 30, (70, 70, 210), 4 if not n["nhot"] else -1, cv2.LINE_AA); chu(im, "địch" if not n["nhot"] else "nhốt", p[0] - 19, p[1] - 15, 17, (255, 215, 210), True)
        for j in range(1, i + 1):
            r = L[j]; m = XANH if r[5] else CAM if r[6] in LY else XAM; cv2.line(im, X(*M[j - 1]), X(*M[j]), m, 5, cv2.LINE_AA)
        r = L[i]; m = XANH if r[5] else CAM if r[6] in LY else XAM; p = X(*M[i]); a = int(16 * q); b = int(7.5 * q); cv2.rectangle(im, (p[0] - a, p[1] - b), (p[0] + a, p[1] + b), m, 3, cv2.LINE_AA); cv2.circle(im, p, 7, m, -1, cv2.LINE_AA)
        im[:70] = BG; im[:, N * P:] = BG; chu(im, tieu, 18, 6, 26, dam=True); chu(im, "Đoạn %d · trận %s · giây %.2f · chậm %d lần" % (so, t[:2] + ":" + t[2:4], s["gio"], CHAM), 18, 38, 18, (169, 179, 198)); x = N * P + 22
        for k, (ten, mau, sec) in enumerate((("Ở khe (đi nửa ô)", XANH, tong[0]), (TEN, CAM, tong[1]), ("Lý do khác", XAM, tong[2]))):
            y = 96 + k * 66; cv2.rectangle(im, (x, y + 4), (x + 18, y + 22), mau, -1); chu(im, ten, x + 28, y - 2, 20); chu(im, ("%.2f giây" % sec).replace(".", ","), x + 28, y + 24, 20, (169, 179, 198), True)
        cv2.rectangle(im, (x, 300), (x + 18, 318), (116, 80, 38), -1); chu(im, "Đường nâng cao dọc", x + 28, 294, 18, (169, 179, 198)); cv2.rectangle(im, (x, 332), (x + 18, 350), (97, 51, 81), -1); chu(im, "Đường nâng cao ngang", x + 28, 326, 18, (169, 179, 198)); chu(im, "Số trên bom: giây còn lại", x, 360, 18, (169, 179, 198))
        for k, w in enumerate(ghi): chu(im, w, x, 410 + 28 * k, 19)
        return im
    TEN = {"vao": "Đang lách vào khe", "du_mong": "Sát giờ, chạy thẳng", "duoi_chay": "Hàng / phía khe cháy", "(khong qua loi)": "Code khác lái"}[ly.split(",")[0]]
    i = 0; khung = int(dai * CHAM * FPS)
    for k in range(khung):
        g = g0 + k / FPS / CHAM
        while i + 1 < len(V) and tg[i + 1] <= g:
            r = L[i]; tong[0 if r[5] else 1 if r[6] in LY else 2] += min(tg[i + 1] - tg[i], .1) if tg[i] >= g0 else 0; i += 1
        im = ve(i); vw.write(im)
    for _ in range(int(1.6 * FPS)): vw.write(im)
    cv2.imwrite(ra[:-4] + "_%d.png" % so, im); print(so, t, g0, [round(z, 2) for z in tong], "khung", khung)
vw.release()
