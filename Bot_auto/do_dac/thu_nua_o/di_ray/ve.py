#!/usr/bin/env python3
"""HINH hai khung: vet that (trai) / tuyen minh hoa theo ray (phai). Khong dung game, khong goi nao moi. Ve theo TAM THAN (x, y + 11,5) nhu ../ly_do_ngoai_khe/video.py.
   PY ve.py SO_DOAN(2|3) DICH.json RA.png [RA.mp4]        DICH.json = dau ra cua dich.py (cung doan)"""
import sys, os, json, glob
sys.path = [p for p in sys.path if "scratchpad" not in p]; sys.dont_write_bytecode = True
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../..")); sys.path[:0] = [R + "/nao_pro/do", R + "/do_dac/thu_nua_o/di_ray"]; RA = [os.path.abspath(a) for a in sys.argv[2:]]; os.chdir(R + "/nao_pro/do")
import numpy as np, cv2, canh, tuyen
from Quartz import CGBitmapContextCreate, CGColorSpaceCreateDeviceRGB, kCGImageAlphaPremultipliedLast, CGContextSetTextPosition, CGColorCreateGenericRGB
from CoreText import CTFontCreateWithName, CTLineCreateWithAttributedString, CTLineDraw, CTLineGetTypographicBounds, kCTFontAttributeName, kCTForegroundColorAttributeName
from Foundation import NSAttributedString
NHO = {}
def chu(im, s, x, y, co=22, mau=(232, 236, 244), dam=False, giua=False):
    k = (s, co, mau, dam)
    if k not in NHO:
        f = CTFontCreateWithName("HelveticaNeue-Bold" if dam else "HelveticaNeue", co, None); l = CTLineCreateWithAttributedString(NSAttributedString.alloc().initWithString_attributes_(s, {kCTFontAttributeName: f, kCTForegroundColorAttributeName: CGColorCreateGenericRGB(*(z / 255 for z in mau), 1)}))
        w = int(CTLineGetTypographicBounds(l, None, None, None)[0]) + 4; h = int(co * 1.5); d = bytearray(w * h * 4); c = CGBitmapContextCreate(d, w, h, 8, w * 4, CGColorSpaceCreateDeviceRGB(), kCGImageAlphaPremultipliedLast)
        CGContextSetTextPosition(c, 1, co * .42); CTLineDraw(l, c); NHO[k] = np.frombuffer(bytes(d), np.uint8).reshape(h, w, 4).copy()
    a = NHO[k]; h, w = a.shape[:2]; x, y = int(x - (w / 2 if giua else 0)), int(y - (h / 2 if giua else 0)); r = w
    if x < 0 or y < 0 or x >= im.shape[1] or y >= im.shape[0]: return r
    w = min(w, im.shape[1] - x); h = min(h, im.shape[0] - y); v = im[y:y + h, x:x + w].astype(np.float32); al = a[:h, :w, 3:4] / 255.; im[y:y + h, x:x + w] = (v * (1 - al) + a[:h, :w, 2::-1]).clip(0, 255).astype(np.uint8); return r
BG, O, TUONG, THUNG = (43, 31, 26), (58, 44, 38), (115, 98, 90), (60, 95, 140); DOC, NGANG = (190, 130, 40), (150, 60, 140); XANH, CAM, TRANG = (129, 230, 122), (40, 150, 255), (244, 236, 232); MO_ = (169, 179, 198)
P, N, Hv = 92, 9, 7; q = P / 40.; TREN, HO = 128, 36; W, H = 2 * N * P + 3 * HO, TREN + Hv * P + 226
CH = {"2": ("095952", 84.1, 86.5, {6: (440, 330)}), "3": ("100621", 114.1, 116.5, {5: (480, 285)})}
t_, g0, g1, doi = CH[sys.argv[1]]; C = canh.Canh(glob.glob(R + "/do_dac/ban_ghi/20261223_%s_pro.jsonl.gz" % t_)[0]); D = tuyen.Doan(C, g0, g1); g0 = D.V[0]["gio"]      # mo dau dung mau dau cua hinh cu
moc, tho = tuyen.lay_moc(D, json.load(open(RA[0])), g0, g1); RAY, ghi, diem = tuyen.tim(D, moc, doi); a, b = D.i(moc[0][0]), D.i(moc[-1][0]); THAT = [(D.t[i], *D.M[i]) for i in range(a, b + 1)]
RAY = [(RAY[0][0] - 1e-3, *moc[0][1])] + RAY                              # ca buoc nho tu cho dung that len duong
S1, S2 = tuyen.so(D, THAT), tuyen.so(D, RAY); cho = sum(z[1:] == w[1:] for z, w in zip(RAY, RAY[1:])) * tuyen.DT
mx = (min(p[0] for p in D.M) + max(p[0] for p in D.M)) / 2; my = (min(p[1] for p in D.M) + max(p[1] for p in D.M)) / 2 - tuyen.THAN; c0 = int(min(max(round(mx / 40 - N / 2), 0), 15 - N)); r0 = int(min(max(round(my / 40 - Hv / 2), 0), 13 - Hv))
X = lambda x, y: (int(round((x - c0 * 40) * q)), int(round((y - r0 * 40) * q)))
print("\n".join(ghi)); print("doi dich tho", tho, "| moc", [(round(m[0] + D.lech, 2), m[2], m[3], [round(z, 1) for z in m[1]], d) for m, d in zip(moc, diem)]); print("THAT", S1[:3]); print("RAY", S2[:3], "cho %.2f" % cho)
# --- tu kiem tuyen phai: long o tuong / thung / bom, dien tich chong tia
xau = []; lon = 0.
for t, x, y in RAY[1:]:
    i = D.i(t); lon = max(lon, tuyen.chong(x, y, D.san(i)[1])); o = (int(x // 40), int(y // 40)); assert x % 40 == 0 or y % 40 == 0, (x, y)
    if x % 40 and y % 40 and o not in D.san(i)[0]: xau.append((t, o))
print("tu kiem: diem trong o chan", xau, "| chong tia lon nhat %.0f px2 (dinh tu 316)" % lon)

def san(i):
    v = D.V[i]; im = np.full((Hv * P, N * P, 3), BG, np.uint8); f = D.san(i)[0]
    for r in range(Hv):
        for c in range(N):
            k = v["luoi"][(r + r0) * 15 + c + c0]; cv2.rectangle(im, (c * P + 1, r * P + 1), (c * P + P - 2, r * P + P - 2), TUONG if k == "1" else THUNG if k == "2" else O, -1)
    lop = im.copy(); m = int(5 * q)
    for r in range(Hv + 1):                                               # duong NGANG: dung tren duong ke giua hai hang
        for c in range(N):
            if (c + c0, r + r0 - 1) in f and (c + c0, r + r0) in f: cv2.rectangle(lop, (c * P, r * P - m), (c * P + P, r * P + m), NGANG, -1)
    for c in range(N + 1):                                                # duong DOC: dung tren duong ke giua hai cot
        for r in range(Hv):
            if (c + c0 - 1, r + r0) in f and (c + c0, r + r0) in f: cv2.rectangle(lop, (c * P - m, r * P), (c * P + m, r * P + P), DOC, -1)
    im = cv2.addWeighted(lop, .5, im, .5, 0)
    for r in range(1, Hv): cv2.line(im, (0, r * P), (N * P, r * P), (110, 92, 84), 1)
    for c in range(1, N): cv2.line(im, (c * P, 0), (c * P, Hv * P), (110, 92, 84), 1)
    for w in v["tia"]:
        c, r = w[0] - c0, w[1] - r0
        if 0 <= c < N and 0 <= r < Hv and w[2] > 0: cv2.rectangle(im, (c * P + 14, r * P + 14), (c * P + P - 15, r * P + P - 15), (70, 80, 230), -1)
    for z in v["bong"]:
        c, r = z[1] - c0, z[2] - r0
        if 0 <= c < N and 0 <= r < Hv: p = (c * P + P // 2, r * P + P // 2); cv2.circle(im, p, 27, (245, 140, 70) if z[0] in C.minh else (200, 70, 140), -1, cv2.LINE_AA); chu(im, ("%.1f" % max(2.95 - (v["t"] - C.hien[z[0]]), 0)).replace(".", ","), *p, 20, (255, 255, 255), True, True)
    for n in v["nguoi"]:
        if n["minh"] or n.get("guc"): continue
        p = X(n["x2"], n["y2"] + tuyen.THAN); cv2.circle(im, p, 30, (70, 70, 210), 4 if not n["nhot"] else -1, cv2.LINE_AA); chu(im, "địch" if not n["nhot"] else "nhốt", *p, 17, (255, 215, 210), True, True)
    return im

def khung(im, V, K, t, diem_, doan_cuoi, het):
    """ve vet toi luc t"""
    n = len(V) if het else sum(z[0] <= t + 1e-6 for z in V); tach = set()
    if doan_cuoi:                                                         # duong di hai luot nguoc chieu tren cung mot doan ray: tach nhe 6 px man hinh cho de nhin
        B = {(p[1:], w[1:]) for p, w in zip(V[1:], V[2:]) if p[1:] != w[1:]}; tach = {k for k in B if (k[1], k[0]) in B}
    L = []
    for j in range(1, n):
        p, w = V[j - 1][1:], V[j][1:]; e = (0, 0)
        if (p, w) in tach: dx, dy = np.sign(w[0] - p[0]), np.sign(w[1] - p[1]); e = (int(-dy * 6), int(dx * 6))
        u, z = X(*p), X(*w); L.append(((u[0] + e[0], u[1] + e[1]), (z[0] + e[0], z[1] + e[1]), XANH if K[j - 1] else CAM))
    for u, z, _ in L: cv2.line(im, u, z, (24, 18, 14), 9, cv2.LINE_AA)
    for u, z, m in L: cv2.line(im, u, z, m, 5, cv2.LINE_AA)
    Q = []                                                                # mui ten: mot cai moi quang thang >= 40 px man hinh, tranh cham moc
    for u, z, m in L:
        h = (int(np.sign(z[0] - u[0])), int(np.sign(z[1] - u[1])))
        if h == (0, 0): continue
        if Q and Q[-1][0] == h: Q[-1][2] = z
        else: Q.append([h, u, z])
    cham = [X(*d) for tm, d in diem_]
    for h, u, z in Q:
        u, z = np.array(u, float), np.array(z, float)
        if np.abs(z - u).sum() < 40: continue
        o = max((u + (z - u) * f for f in (.36, .5, .62, .25)), key=lambda o: min(min(np.hypot(*(o - c)) for c in cham), 26)); e = np.array(h, float); e /= np.hypot(*e); k = np.array([-e[1], e[0]]); cv2.fillPoly(im, [np.array([o + e * 10, o - e * 6 + k * 8, o - e * 6 - k * 8]).round().astype(np.int32)], (255, 255, 255), cv2.LINE_AA)
    p = X(*V[max(n - 1, 0)][1:]); aa, bb = int(16 * q), int(7.5 * q); m = (XANH if K[n - 2] else CAM) if n > 1 else CAM; cv2.rectangle(im, (p[0] - aa, p[1] - bb), (p[0] + aa, p[1] + bb), m, 3, cv2.LINE_AA)
    for j, (tm, d) in enumerate(diem_):
        if tm > t + 1e-6 and not (doan_cuoi and het): continue
        o = X(*d); bom = moc[j][2] == "bom"; cv2.circle(im, o, 13, (24, 18, 14), -1, cv2.LINE_AA); cv2.circle(im, o, 12, (60, 215, 255) if bom else TRANG, -1, cv2.LINE_AA); chu(im, str(j + 1), o[0], o[1] + 1, 16, (20, 24, 32), True, True)
    return im

def so_(v, le=0): return (("%." + str(le) + "f") % v).replace(".", ",")
G1 = [(m[0], m[1]) for m in moc]; G2 = []; k0 = 0                         # gio tuyen ray toi tung moc
for j, (m, d) in enumerate(zip(moc, diem)):
    k0 = next(k for k in range(max(k0, 1), len(RAY)) if RAY[k][1:] == tuple(d[0]) and RAY[k][0] >= m[0] - tuyen.DT); G2.append((RAY[k0][0], d[0]))
def trang(t, cuoi=False):
    im = np.full((H, W, 3), BG, np.uint8); i = D.i(t); nen = san(i); x1, x2 = HO, 2 * HO + N * P
    chu(im, "Cùng một quãng đi: bot đã chạy và nếu đi theo ray", HO, 10, 32, dam=True); chu(im, "Đoạn %s · trận %s · giây %s → %s%s" % (sys.argv[1], t_[:2] + ":" + t_[2:4], so_(CH[sys.argv[1]][1], 1), so_(g1, 1), "" if cuoi else " · đang ở giây %s (chậm 6 lần)" % so_(t + D.lech, 2)), HO, 52, 20, MO_)
    chu(im, "Bot đã đi (lô 27)", x1, TREN - 40, 26, dam=True); w = chu(im, "Đi theo ray", x2, TREN - 40, 26, dam=True); chu(im, "tuyến minh hoạ theo luật mới, chưa phải não chạy thật", x2 + w + 16, TREN - 34, 20, (255, 205, 120))
    im[TREN:TREN + Hv * P, x1:x1 + N * P] = khung(nen.copy(), THAT, S1[3], t, G1, 0, cuoi); im[TREN:TREN + Hv * P, x2:x2 + N * P] = khung(nen, RAY, S2[3], t, G2, 1, cuoi); y = TREN + Hv * P + 14
    for x, s in ((x1, S1), (x2, S2)):
        for k, (ten, v) in enumerate((("Quãng đường", "%s px · %s ô" % (so_(s[0]), so_(s[0] / 40, 1))), ("Đổi hướng", "%d lần" % s[1]), ("Nằm trên đường nâng cao", "%s %%" % so_(s[2])))): xx = x + (0, 270, 460)[k]; chu(im, ten, xx, y, 20, MO_); chu(im, v, xx, y + 26, 30, dam=True)
    chu(im, "Tới mốc sớm hơn bot thật nên đứng chờ trên đường tổng cộng %s giây" % so_(cho, 1), x2, y + 74, 19, MO_)
    y += 112; cv2.line(im, (HO, y - 6), (W - HO, y - 6), (78, 62, 54), 1)
    def muc(x, y, m, s, kieu="o"):
        if kieu == "o": cv2.rectangle(im, (x, y + 6), (x + 20, y + 24), m, -1)
        elif kieu == "v": cv2.line(im, (x, y + 15), (x + 22, y + 15), m, 6, cv2.LINE_AA)
        else: cv2.circle(im, (x + 11, y + 15), 11, m, -1, cv2.LINE_AA)
        chu(im, s, x + 32, y, 19, (205, 212, 226))
    tr = lambda m: tuple(int(.5 * u + .5 * v) for u, v in zip(m, O))
    muc(HO, y, XANH, "Chạy trên đường nâng cao", "v"); muc(HO, y + 34, CAM, "Chạy ngoài đường", "v"); muc(HO + 330, y, tr(DOC), "Đường nâng cao dọc (dùng được)"); muc(HO + 330, y + 34, tr(NGANG), "Đường nâng cao ngang (dùng được)")
    muc(HO + 720, y, TRANG, "Mốc: đầu, cuối, lúc não đổi đích (cùng số = cùng mốc)", "c")
    if any(m[2] == "bom" for m in moc): muc(HO + 720, y + 34, (60, 215, 255), "Mốc thả bom", "c")
    if any(0 <= z[0] - c0 < N and 0 <= z[1] - r0 < Hv for v in D.V for z in v["tia"]): muc(HO + 930, y + 34, (70, 80, 230), "Ô đang cháy")
    chu(im, "Số trên bom: giây còn lại", HO + 1110, y + 34, 19, (205, 212, 226))
    chu(im, "Sân, bom, địch vẽ ở giây cuối đoạn" if cuoi else "Sân, bom, địch vẽ đúng giây đang chiếu", HO + 1290, y, 19, (205, 212, 226)); return im
cv2.imwrite(RA[1], trang(moc[-1][0], True))
if len(RA) > 2:
    FPS = 30; vw = cv2.VideoWriter(RA[2], cv2.VideoWriter_fourcc(*"avc1"), FPS, (W, H)); assert vw.isOpened(); n = int((moc[-1][0] - moc[0][0]) * 6 * FPS)
    for k in range(n + 1): vw.write(trang(moc[0][0] + k / FPS / 6))
    z = trang(moc[-1][0], True)
    for _ in range(2 * FPS): vw.write(z)
    vw.release(); print("mp4", n)
