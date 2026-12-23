"""BUOC 6 cua goi 1: VIDEO hai khung cung gio, trai = bot da di (lo 27), phai = bot di theo ray (mo_phong.py, bat dau CUNG CHO voi bot that o giay dau). Khong dung game.
    PY -I video_ray.py SAN.pkl DICH.json GIO_DAU GIO_CUOI CHAM(6 | 1) TIEU_DE RA.mp4 RA.png [--hat 1] [--ca-san]
QUY UOC VE (SO_DO muc L): ve theo diem xep o (x, y + 4); moi o co BA vach manh: trai, phai (cach ke cot 3 px), duoi (cach ke hang duoi 7,5 px); mep tren khong co. Chi ve khi o ben phia do di duoc."""
import sys, os, json, pickle, bisect, argparse
D = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [D, os.path.abspath(os.path.join(D, "../../../nao_pro"))]; sys.dont_write_bytecode = True
import numpy as np, cv2
import mo_phong
from do_goi1 import ly_ray
from Quartz import CGBitmapContextCreate, CGColorSpaceCreateDeviceRGB, kCGImageAlphaPremultipliedLast, CGContextSetTextPosition, CGColorCreateGenericRGB
from CoreText import CTFontCreateWithName, CTLineCreateWithAttributedString, CTLineDraw, CTLineGetTypographicBounds, kCTFontAttributeName, kCTForegroundColorAttributeName
from Foundation import NSAttributedString
NHO = {}; GAN = 4.0                                         # px: coi la "tren duong" khi lech khong qua chung nay so voi toa do duong (hai ben cung mot thuoc)
BG, O, KE_, TUONG, THUNG = (43, 31, 26), (58, 44, 38), (92, 78, 70), (115, 98, 90), (58, 116, 169); DOC, NGANG = (232, 163, 79), (224, 123, 215); XANH, CAM, TRANG, MO, VANG = (129, 230, 122), (40, 150, 255), (244, 236, 232), (190, 200, 214), (77, 224, 255)


def chu(im, s, x, y, co=22, mau=(232, 236, 244), dam=False, giua=False):
    """chu co dau (CoreText); mau = RGB"""
    k = (s, co, mau, dam)
    if k not in NHO:
        f = CTFontCreateWithName("HelveticaNeue-Bold" if dam else "HelveticaNeue", co, None); l = CTLineCreateWithAttributedString(NSAttributedString.alloc().initWithString_attributes_(s, {kCTFontAttributeName: f, kCTForegroundColorAttributeName: CGColorCreateGenericRGB(*(z / 255 for z in mau), 1)}))
        w = int(CTLineGetTypographicBounds(l, None, None, None)[0]) + 4; h = int(co * 1.5); d = bytearray(w * h * 4); c = CGBitmapContextCreate(d, w, h, 8, w * 4, CGColorSpaceCreateDeviceRGB(), kCGImageAlphaPremultipliedLast)
        CGContextSetTextPosition(c, 1, co * .42); CTLineDraw(l, c); NHO[k] = np.frombuffer(bytes(d), np.uint8).reshape(h, w, 4).copy()
        if len(NHO) > 3000: NHO.pop(next(iter(NHO)))
    a = NHO[k] if k in NHO else None
    if a is None: return 0
    h, w = a.shape[:2]; r = w; x, y = int(x - (w / 2 if giua else 0)), int(y - (h / 2 if giua else 0))
    if x < 0 or y < 0 or x >= im.shape[1] or y >= im.shape[0]: return r
    w = min(w, im.shape[1] - x); h = min(h, im.shape[0] - y); v = im[y:y + h, x:x + w].astype(np.float32); al = a[:h, :w, 3:4] / 255.; im[y:y + h, x:x + w] = (v * (1 - al) + a[:h, :w, 2::-1]).clip(0, 255).astype(np.uint8); return r


def so_(v, le=0): return (("%." + str(le) + "f") % v).replace(".", ",")


def tren_duong(n, x0, y0, x1, y1):
    """buoc nay co nam tren duong cua truc dang chay khong (o ben kia duong phai di duoc)"""
    bom = {b[1] for b in n["bom"]}; di = lambda c, r: 0 <= c < 15 and 0 <= r < 13 and n["luoi"][r * 15 + c] == "0" and (r * 15 + c not in bom or (c, r) == o)
    o = (int(x1 // 40), int((y1 + 4) // 40)); c, r = o; dx, dy = abs(x1 - x0), abs(y1 - y0)
    if dy >= dx: s = 1 if x1 % 40 > 20 else -1; return min(abs(x1 % 40 - 3), abs(x1 % 40 - 37)) <= GAN and di(c + s, r)
    return abs((y1 + 4) % 40 - 32.5) <= GAN and di(c, r + 1)


class Vet:
    """L = [(t, x, y, nhip)]; tinh san quang duong, doi huong, px tren duong cong don theo tung mau"""
    def __init__(s, L, N, ly=None):
        s.L = L; s.t = [v[0] for v in L]; s.dai, s.doi, s.tren, s.K = [0.], [0], [0.], [True]; h = None; a = L[0]
        for v in L[1:]:
            dx, dy = v[1] - a[1], v[2] - a[2]; d = abs(dx) + abs(dy); g = 0; k = s.K[-1]; u = 0.
            if max(abs(dx), abs(dy)) >= .5:
                g2 = (0, dx > 0) if abs(dx) >= abs(dy) else (1, dy > 0); g = h is not None and g2 != h; h = g2; k = tren_duong(N[v[3]], a[1], a[2], v[1], v[2]); u = d * k; a = v; k = 1 if k else 2 if ly and ly[len(s.K)] in ("cat", "thang") else 0
            else: d = 0.
            s.dai.append(s.dai[-1] + d); s.doi.append(s.doi[-1] + g); s.tren.append(s.tren[-1] + u); s.K.append(k)
    def i(s, t): return min(max(bisect.bisect_right(s.t, t) - 1, 0), len(s.t) - 1)
    def cho(s, t):
        i = s.i(t); a = s.L[i]
        if i + 1 < len(s.L): b = s.L[i + 1]; u = min(max((t - a[0]) / max(b[0] - a[0], 1e-6), 0), 1); return a[1] + (b[1] - a[1]) * u, a[2] + (b[2] - a[2]) * u
        return a[1], a[2]


class Khung:
    def __init__(s, N, c0, r0, n, m, P): s.N, s.c0, s.r0, s.n, s.m, s.P = N, c0, r0, n, m, P; s.q = P / 40.; s.nen = {}
    def X(s, x, y): return int(round((x - s.c0 * 40) * s.q)), int(round((y + 4 - s.r0 * 40) * s.q))
    def san(s, i, dich=True):
        n = s.N[i]; P, q = s.P, s.q; bom = {b[1] for b in n["bom"]}; k = (n["luoi"], frozenset(bom)); mo = lambda c, r: 0 <= c < 15 and 0 <= r < 13 and n["luoi"][r * 15 + c] == "0" and r * 15 + c not in bom
        if k not in s.nen:
            im = np.full((s.m * P, s.n * P, 3), BG, np.uint8)
            for r in range(s.m):
                for c in range(s.n):
                    z = n["luoi"][(r + s.r0) * 15 + c + s.c0]; cv2.rectangle(im, (c * P, r * P), (c * P + P, r * P + P), KE_, 1); cv2.rectangle(im, (c * P + 1, r * P + 1), (c * P + P - 1, r * P + P - 1), TUONG if z == "1" else THUNG if z == "2" else O, -1)
                    if z == "2": cv2.line(im, (c * P + 6, r * P + 6), (c * P + P - 6, r * P + P - 6), (88, 154, 211), 2, cv2.LINE_AA); cv2.line(im, (c * P + P - 6, r * P + 6), (c * P + 6, r * P + P - 6), (88, 154, 211), 2, cv2.LINE_AA)
            for r in range(s.m):
                for c in range(s.n):
                    a, b = c + s.c0, r + s.r0
                    if not mo(a, b): continue
                    e = max(1, int(round(1.1 * q / 1.6)))
                    if mo(a - 1, b): cv2.line(im, (int((c * 40 + 3) * q), r * P), (int((c * 40 + 3) * q), r * P + P), DOC, e)
                    if mo(a + 1, b): cv2.line(im, (int((c * 40 + 37) * q), r * P), (int((c * 40 + 37) * q), r * P + P), DOC, e)
                    if mo(a, b + 1): cv2.line(im, (c * P, int((r * 40 + 32.5) * q)), (c * P + P, int((r * 40 + 32.5) * q)), NGANG, e)
            s.nen[k] = im
            if len(s.nen) > 40: s.nen.pop(next(iter(s.nen)))
        im = s.nen[k].copy()
        for o in n["tia"]:
            c, r = o % 15 - s.c0, o // 15 - s.r0
            if 0 <= c < s.n and 0 <= r < s.m: v = im[r * P + 5:r * P + P - 5, c * P + 5:c * P + P - 5]; v[:] = (v * .45 + np.array((60, 68, 215)) * .55).astype(np.uint8)
        for _, o, tuoi, minh in n["bom"]:
            c, r = o % 15 - s.c0, o // 15 - s.r0
            if 0 <= c < s.n and 0 <= r < s.m: p = (c * P + P // 2, r * P + P // 2); cv2.circle(im, p, int(P * .3), (224, 123, 61) if minh else (200, 70, 139), -1, cv2.LINE_AA); cv2.circle(im, p, int(P * .3), (255, 230, 220), 2, cv2.LINE_AA); chu(im, so_(max(2.975 - tuoi, 0), 1), *p, max(15, int(P * .23)), (255, 255, 255), True, True)
        for x, y, nhot, chet in n["may"]:
            if chet: continue
            p = s.X(x, y + 7.5)
            if 8 < p[0] < s.n * P - 8 and 8 < p[1] < s.m * P - 8: cv2.circle(im, p, int(P * .29), (48, 37, 90), -1, cv2.LINE_AA); cv2.circle(im, p, int(P * .29), (94, 107, 255), 3, cv2.LINE_AA); chu(im, "nhốt" if nhot else "địch", *p, max(14, int(P * .19)), (255, 217, 212), True, True)
        if dich and n.get("dich_o") is not None:
            c, r = n["dich_o"] % 15 - s.c0, n["dich_o"] // 15 - s.r0
            if 0 <= c < s.n and 0 <= r < s.m:
                a, b, e = c * P + 5, r * P + 5, P - 10; g = P // 5
                for u, v, du, dv in ((a, b, 1, 1), (a + e, b, -1, 1), (a, b + e, 1, -1), (a + e, b + e, -1, -1)): cv2.line(im, (u, v), (u + du * g, v), (255, 255, 255), 3); cv2.line(im, (u, v), (u, v + dv * g), (255, 255, 255), 3)
        return im
    def vet(s, im, V, t, dai=None, day=5):
        i1 = V.i(t); i0 = 0 if dai is None else V.i(t - dai); L = [V.L[j] for j in range(i0, i1 + 1)]; p = V.cho(t)
        D_ = [(s.X(*a[1:3]), s.X(*b[1:3]), V.K[i0 + k + 1]) for k, (a, b) in enumerate(zip(L, L[1:])) if a[1:3] != b[1:3]] + [(s.X(*L[-1][1:3]), s.X(*p), V.K[min(i1 + 1, len(V.K) - 1)])]
        for a, b, _ in D_: cv2.line(im, a, b, (24, 18, 14), day + 4, cv2.LINE_AA)
        for a, b, k in D_: cv2.line(im, a, b, (CAM, XANH, VANG)[int(k)], day, cv2.LINE_AA)
        a = s.X(p[0] - 16, p[1]); b = s.X(p[0] + 16, p[1] + 15); v = im[max(a[1], 0):b[1], max(a[0], 0):b[0]]; v[:] = (v * .55 + np.array(TRANG) * .45).astype(np.uint8); cv2.rectangle(im, a, b, (255, 255, 255), 2, cv2.LINE_AA); cv2.circle(im, s.X(*p), max(4, int(s.P * .06)), (70, 80, 255), -1, cv2.LINE_AA); return im


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("san"); ap.add_argument("dich"); ap.add_argument("g0", type=float); ap.add_argument("g1", type=float); ap.add_argument("cham", type=float); ap.add_argument("tieu"); ap.add_argument("mp4"); ap.add_argument("png"); ap.add_argument("--hat", type=int, default=1); ap.add_argument("--ca-san", action="store_true"); ap.add_argument("--chi-png", action="store_true"); a = ap.parse_args()
    S = pickle.load(open(a.san, "rb")); dich = json.load(open(a.dich)); N = [n for n in S["N"] if a.g0 <= n["gio"] <= a.g1]; S2 = dict(S, N=N); tg = [d[0] for d in dich]
    for n in N: z = dich[max(bisect.bisect_right(tg, n["t"] + 1e-6) - 1, 0)]; n["dich_o"] = z[3] if isinstance(z[3], int) and z[3] >= 0 else None
    r = mo_phong.chay(S2, dich, a.hat); LY = ly_ray(r); RAY = Vet([(v[0], v[2], v[3], v[4]) for v in r["V"]], N, LY); THAT = Vet([(n["t"], n["x"], n["y"], i) for i, n in enumerate(N) if n["t"] <= r["V"][-1][0]], N); t0, t1 = RAY.t[0], RAY.t[-1]; le = N[0]["gio"] - N[0]["t"]
    print(a.tieu, "| THAT px %.0f doi %d tren %.0f%% | RAY px %.0f doi %d tren %.0f%% | chong lon nhat %.0f, ca >= 316: %d | hut %s" % (THAT.dai[-1], THAT.doi[-1], 100 * THAT.tren[-1] / max(THAT.dai[-1], 1), RAY.dai[-1], RAY.doi[-1], 100 * RAY.tren[-1] / max(RAY.dai[-1], 1), r["lon"], len(r["ca"]), r["hut"]))
    if a.ca_san: c0 = r0 = 0; n_, m_, P = 15, 13, 58
    else:
        n_, m_, P = 9, 7, 92; X_ = [v[1] for v in THAT.L + RAY.L]; Y_ = [v[2] for v in THAT.L + RAY.L]; w = (max(X_) - min(X_)) / 40 + 1.2; h = (max(Y_) - min(Y_)) / 40 + 1.2
        if w > 9 or h > 7: n_, m_ = min(max(int(w + 1), 9), 15), min(max(int(h + 1), 7), 13); P = min(92, 860 // n_, 720 // m_)
        c0 = int(min(max(round((min(X_) + max(X_)) / 80 - n_ / 2), 0), 15 - n_)); r0 = int(min(max(round((min(Y_) + max(Y_)) / 80 - m_ / 2), 0), 13 - m_))
    K = Khung(N, c0, r0, n_, m_, P); TREN, HO = 132, 30; W, H = 2 * n_ * P + 3 * HO, TREN + m_ * P + 178; W += W % 2; H += H % 2; x1, x2 = HO, 2 * HO + n_ * P; tn = [n["t"] for n in N]
    def trang(t, cuoi=False):
        im = np.full((H, W, 3), BG, np.uint8); i = min(max(bisect.bisect_right(tn, t) - 1, 0), len(N) - 1); nen = K.san(i); chu(im, a.tieu, HO, 8, 32, dam=True)
        chu(im, "Giây %s%s" % (so_(t + le, 2), "" if a.cham == 1 else " · chậm %d lần" % a.cham), W - HO - (150 if a.cham == 1 else 285), 12, 26, (255, 213, 74), True); chu(im, "Phải: chạy thử ngoài trận, đích lấy từ bot thật, chưa phải bot mới đánh thật. Bom, tia, địch là của trận thật.", HO, 52, 21, (255, 205, 120))
        chu(im, "Bot đã đi (lô 27)", x1, TREN - 42, 27, dam=True); chu(im, "Bot đi theo ray (chạy thử ngoài trận)", x2, TREN - 42, 27, dam=True); y = TREN + m_ * P + 10
        for x, V, im2 in ((x1, THAT, nen.copy()), (x2, RAY, nen)):
            im[TREN:TREN + m_ * P, x:x + n_ * P] = K.vet(im2, V, t, None if cuoi or not a.ca_san else 2.0, 3 if cuoi and a.ca_san else 5); i = V.i(t); d = V.dai[i]
            for k, (ten, v) in enumerate((("Quãng đường", "%s px" % so_(d)), ("Đổi hướng", "%d lần" % V.doi[i]), ("Chạy trên đường", "%s %%" % so_(100 * V.tren[i] / d if d > 1 else 100)))): xx = x + int((0, .32, .58)[k] * n_ * P); chu(im, ten, xx, y, 21, MO); chu(im, v, xx, y + 25, 34, dam=True)
        y += 92; cv2.line(im, (HO, y - 6), (W - HO, y - 6), (78, 62, 54), 1); x = HO
        for m, s_ in ((XANH, "Trên đường (lệch ≤ 4 px)"), (CAM, "Ngoài đường"), (VANG, "Ngoài đường, có lý do (khung phải): giao điểm thiếu ô / hai bên chặn"), (DOC, "Đường trái / phải"), (NGANG, "Đường dưới"), ((60, 68, 215), "Đang cháy")):
            cv2.line(im, (x, y + 16), (x + 26, y + 16), m, 7 if m in (XANH, CAM, VANG) else 3 if m in (DOC, NGANG) else 18, cv2.LINE_AA); x += 38 + chu(im, s_, x + 36, y, 20, (215, 222, 234)) + 26
        chu(im, "Khung trắng mảnh: thân nhân vật. Bốn góc trắng: ô đích lúc này. Số trên bom: giây còn lại (xanh: bom của bot thật, tím: bom địch)." + (" Vệt trong video giữ 2 giây gần nhất." if a.ca_san and not cuoi else ""), HO, y + 34, 20, (190, 200, 214)); return im
    cv2.imwrite(a.png, trang(t1, True))
    if a.chi_png: return
    FPS = 30; vw = cv2.VideoWriter(a.mp4, cv2.VideoWriter_fourcc(*"avc1"), FPS, (W, H)); assert vw.isOpened(); n = int((t1 - t0) * a.cham * FPS)
    for k in range(n + 1): vw.write(trang(t0 + k / FPS / a.cham))
    z = trang(t1, True)
    for _ in range(3 * FPS): vw.write(z)
    vw.release(); print("mp4", n, W, H)


if __name__ == "__main__": main()
