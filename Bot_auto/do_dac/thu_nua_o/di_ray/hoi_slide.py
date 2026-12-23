"""SLIDE "hoi sau soi" (23/12/2026), 4 trang. PY hoi_slide.py RA.html     Chi doc ban ghi, khong goi nao. Hinh: ve_slide.py (quy uoc 3 vach moi o). So: hoi_cut.py, hoi_noi.py, hoi_sat_vat.py + tinh ngay trong day.
In PDF: tai_lieu/slide_nguon/in_pdf.md."""
import sys, os, glob, json, gzip, base64, bisect
sys.dont_write_bytecode = True
import ve_slide as v, hoi_cut, hoi_noi, hoi_sat_vat
from ve_slide import Hinh, M, P_, tuyen, TOC, R
so = lambda x, le=1: (("%." + str(le) + "f") % x).replace(".", ",")
dai = lambda V: sum(abs(a[0] - b[0]) + abs(a[1] - b[1]) for a, b in zip(V, V[1:]))
LO26, LO27 = "040054 040409 040723 041037".split(), hoi_noi.LO27; TAT = sorted(f.split("_")[-2] for f in glob.glob(R + "/do_dac/ban_ghi/2026122[23]_*_pro.jsonl.gz"))
P4 = lambda D, a, b: [(D.t[k] + D.lech, D.M[k][0], D.M[k][1] - v.LEN) for k in range(len(D.t)) if a <= D.t[k] + D.lech <= b]      # vet that, diem xep o (x, y + 4)
def nhan(h, bo=()):
    """ten hang / cot trong le hinh: goc tren trai moi o"""
    for r in range(h.r0, h.r0 + h.m):
        for c in range(h.c0, h.c0 + h.n):
            if (c, r) not in bo: h.chu("H%dC%d" % (r + 1, c + 1), c * 40 + 11.5, r * 40 + 4.6, max(13, 3.6 * h.q), "#C4CCDB", 700)
def de(h, x, y, o):
    """to do phan than (diem xep o x, y) de len o; tra (rong, cao) px"""
    a, b, c, d = max(x - 16, o[0] * 40), min(x + 16, o[0] * 40 + 40), max(y, o[1] * 40), min(y + 15, o[1] * 40 + 40)
    if b > a and d > c: h.hcn(a, c, b - a, d - c, "#FF3B30", 1, "#FFFFFF", 1.5)
    return b - a, d - c

# ================= 1. duong cut: 040723 giay 112,38 - 112,63, Q = H5C8
D = v.doan("040723", 112.2, 112.8); VET = P4(D, 112.383, 112.626); i = D.i(112.384 - D.lech); f = D.san(i)[0]
assert (8, 4) not in f and (6, 5) not in f and {(7, 3), (7, 4), (7, 5), (6, 4)} <= f            # ben phai Q chan, ben trai trong, goc trai duoi chan
S, E = VET[0][1:], VET[-1][1:]; A = [S, (300, S[1]), (300, E[1])]; B = [S, (283, S[1]), (283, 184), (300, 184), (300, E[1])]; dA, dB = dai(A), dai(B); tA = VET[-1][0] - VET[0][0]
print("1. A px %.1f o %.2f giay that %.3f tinh %.3f | B px %.1f o %.2f giay %.3f | hon %.1f px %.3f s" % (dA, dA / 40, tA, dA / TOC, dB, dB / 40, dB / TOC, dB - dA, (dB - dA) / TOC), "lech ngang vet that", max(abs(z[1] - 300) for z in VET))
CUT = {t: len({(z[1], z[2]) for z in hoi_cut.tim(t)}) for t in LO26 + LO27}; c26, c27 = sum(CUT[t] for t in LO26), sum(CUT[t] for t in LO27); print("   chay doc xuyen o kieu nay: lo 26", c26, "lo 27", c27, "(bot cu, khong dua len slide)")
RAY_CUT, RAY_GIAY = 108, 371      # tai_lieu/ban_giao/ray_goi1_ban_giao.md dong 32: bot ray chay thu tren san that 3 tran lo 27, hat 1
ngA = dA      # px ngoai duong: A di giua o suot; B tru khuc doc tren duong trai
ngB = dB - dai(B[1:3]); print("   ngoai duong px: A %.1f B %.1f | bot ray gap %.1f lan / phut" % (ngA, ngB, RAY_CUT * 60 / RAY_GIAY))
H1 = {}
for ten, V, K in (("A", [z[1:] for z in VET], [False] * 99), ("B", B, [False, True, False, False])):
    h = Hinh(6, 2, 4, 4, 142); h.san(D, i, 1, tui={(7, 4): ("#33405A", 1)}, day=3, dich=False); nhan(h)
    h.vet(V, K, 9, min_mui=50)
    if ten == "B": h.net([(273, 190), (293, 190)], M["do"], 7); h.chu("cụt", 263, 189.5, 26, M["do"], 800)
    h.cham(*S, 12, M["vang"], "#141822", 2); h.cham(*V[-1], 12, M["do"], "#FFFFFF", 2); H1[ten] = h.svg()

# ================= 2. day thung: 040723 giay 7,08
D2 = v.doan("040723", 6.2, 7.3); L2 = D2.V; k = next(k for k in range(1, len(L2)) if L2[k - 1]["luoi"][9 * 15 + 5] == "2" and L2[k]["luoi"][9 * 15 + 5] == "0"); assert L2[k]["luoi"][9 * 15 + 6] == "2"
g2 = L2[k]["gio"]; dung0 = next(D2.t[j] + D2.lech for j in range(k) if all(abs(D2.M[q][0] - 180) < 3 for q in range(j, k))); print("2. thung dich giay %.3f" % g2, "bot dung giua o tu %.3f = %.2f s" % (dung0, g2 - dung0))
DAY = []; DANH = {}
for t in TAT:
    C = v.canh.Canh(glob.glob(R + "/do_dac/ban_ghi/202612*_%s_pro.jsonl.gz" % t)[0]); sk = hoi_noi.su_kien(t); qd = [(d["t"], d.get("viec")) for d in sk if d["sk"] == "qd"]; tq = [z[0] for z in qd]; tt = [s["t"] for s in C.S]
    for a, b in zip(C.S, C.S[1:]):
        if a["luoi"] == b["luoi"]: continue
        mat = [q for q in range(195) if a["luoi"][q] == "2" and b["luoi"][q] == "0"]; them = [q for q in range(195) if a["luoi"][q] == "0" and b["luoi"][q] == "2"]; m = next((n for n in b["nguoi"] if n["minh"]), None)
        if len(them) != 1 or len(mat) != 1 or not m: continue
        c, r, x, y = hoi_noi.lech(m); mc, mr = mat[0] % 15, mat[0] // 15; dc, dr = them[0] % 15 - mc, them[0] // 15 - mr
        if (c + dc, r + dr) == (mc, mr): DAY.append((t, b["gio"], abs(y if dc else x), a["luoi"].count("2")))
    def danh(ten): return sum(C.S[max(bisect.bisect_right(tt, d["t"]) - 1, 0)]["luoi"].count("2") <= 14 for d in sk if d["sk"] == ten)
    DANH[t] = (danh("pro_khoan"), danh("pro_lo_xo"), sum(z[0] == t and z[3] <= 14 for z in DAY))
print("   lan day duoc:", len(DAY), "lech khoi giua lan nhieu nhat %.1f px" % max(z[2] for z in DAY), "| lo 26:", sum(z[0] in LO26 for z in DAY), "lo 27:", sum(z[0] in LO27 for z in DAY)); print("   PHA DANH (khoan, lo xo, day): lo 26", [DANH[t] for t in LO26], "lo 27", [DANH[t] for t in LO27], "| tran khac co:", {t: z for t, z in DANH.items() if any(z)})
assert not any(any(DANH[t]) for t in LO26 + LO27)
assert max(z[2] for z in DAY) < 6.2      # duoi mep dai duong duoi (6,2) va duong trai / phai (14,5)
h = Hinh(2, 7, 5, 5, 150); i2 = D2.i(D2.t[k - 1]); h.san(D2, i2, 1, day=3, dich=True); nhan(h); VT = P4(D2, 6.66, g2 - .004); h.vet([z[1:] for z in VT], tuyen.so(D2, [(z[0] - D2.lech, z[1], z[2] + v.LEN) for z in VT])[3], 7, min_mui=60)
h.hcn(243, 363, 34, 34, "#D39A58", .25, "#FFD54A", 4, "12 8", 4); h.net([(222, 380), (252, 380)], M["vang"], 8); h.mui(254, 380, (1, 0), M["vang"], 20); h.than(*VT[-1][1:], M["vang"], .4, 4); H2 = h.svg()

# ================= 3. noi kieu cu: 095952 giay 147,21
T3 = [z for t in LO27 for z in hoi_noi.chuyen(t)[0]]; n3, ng3 = len(T3), sum(z["ngoai"] for z in T3); ca = next(z for z in T3 if z["ten"] == "095952" and abs(z["gio"] - 147.214) < .01); assert ca["duong"] == "trai" and ca["dich"] == (9, 6)
THA = []
for t in LO27:
    C = v.tran(t); tt = [s["t"] for s in C.S]; sk = hoi_noi.su_kien(t); qd = [d for d in sk if d["sk"] == "qd"]; tq = [d["t"] for d in qd]
    for d in sk:
        j = bisect.bisect_right(tq, d["t"] + 1e-6) - 1
        if d["sk"] != "dat" or j < 0 or qd[j].get("viec") != "noi": continue
        s = C.S[bisect.bisect_right(tt, d["t"] + 1e-6) - 1]; m = next(n for n in s["nguoi"] if n["minh"])
        if s["luoi"].count("2") <= 14: u = hoi_noi.lech(m); THA.append(max(abs(u[2]), abs(u[3])))
trong = sum(x <= 15 for x in THA); D3 = v.doan("095952", 147.0, 147.6); V3 = P4(D3, 147.105, 147.36); i3 = D3.i(ca["t"]); v0 = next(z for z in V3 if z[1] <= 397.5); v1 = next(z for z in V3 if z[1] <= 380.6)
print("3. doi sang noi", n3, "ngoai hop", ng3, "| qua noi", len(THA), "tha trong hop giua o", trong, "| tu vach phai H7C10 (%.1f luc %.3f) toi giua o (%.1f luc %.3f) = %.3f s, %.1f px" % (v0[1], v0[0], v1[1], v1[0], v1[0] - v0[0], v0[1] - v1[1]), "| 17 px = %.3f-%.3f s" % (17 / 333, 17 / 290))
h = Hinh(8, 5, 5, 4, 188); h.san(D3, i3, 1, day=3.5, tui={(9, 6): ("#33405A", 1)}); nhan(h)
h.hcn(365, 249, 30, 30, "#FF9F3F", .10, M["cam"], 4, "10 7"); K3 = [abs(abs((a[1] + b[1]) / 2 % 40 - 20) - 17) < 2.6 and abs(b[2] - a[2]) > abs(b[1] - a[1]) for a, b in zip(V3, V3[1:])]; h.vet([z[1:] for z in V3], K3, 7, min_mui=50)
x3, y3 = ca["x"], ca["y"] + 4; h.than(x3, y3, M["vang"], .28, 4); h.cham(x3, y3, 12, M["vang"], "#141822", 2); h.cham(397, y3, 12, M["xanh"], "#141822", 2); h.cham(*V3[-1][1:], 12, M["cam"], "#141822", 2); H3 = h.svg()

# ================= 4. than de len o chan
D4 = v.doan("100307", 42.3, 43.4); i4 = D4.i(42.627 - D4.lech); h = Hinh(4, 8, 3, 3, 205); h.san(D4, i4, 1, bom_con=False, chay=False, day=3.5, dich=False, tui={(6, 10): ("#5A2530", 1)}); nhan(h)
TROI = 4.; h.net([(237, 362), (237, 384)], "#10131B", 14); h.net([(237, 362), (237, 384)], M["xanh"], 9); h.than(237, 384, M["trang"], .06, 3, "9 7", cham=False); h.than(237, 384 + TROI, M["vang"], .28, 5); r4 = de(h, 237, 384 + TROI, (6, 10)); h.cham(237, 384 + TROI, 9, M["do"], "#FFFFFF", 2); H4 = h.svg()
D5 = v.doan("040723", 43.2, 43.8); V5 = P4(D5, 43.366, 43.584); i5 = D5.i(43.475 - D5.lech); p5 = min(V5, key=lambda z: abs(z[1] - 260)); h = Hinh(5, 3, 3, 3, 205); h.san(D5, i5, 1, bom_con=False, chay=False, day=3.5, dich=False, tui={(6, 5): ("#5A2530", 1)}); nhan(h)
h.vet([z[1:] for z in V5], [True] * 99, 8, mui=False); h.than(*p5[1:], M["vang"], .28, 5); r5 = de(h, *p5[1:], (6, 5)); h.cham(*p5[1:], 9, M["do"], "#FFFFFF", 2); h.mui(289, V5[-3][2], (1, 0), M["xanh"], 16); H5 = h.svg()
N5 = [z for t in TAT for z in hoi_sat_vat.luot(t)]; Q5 = [z for z in N5 if z["h"][0] == "x" and z["k"] == "bom" and abs(z["P"][-1][0] - z["P"][0][0]) >= 36]; keo5 = sum(max(p[1] for p in z["P"]) - min(p[1] for p in z["P"]) > 1 for z in Q5)
print("4. hinh trai: troi", TROI, "de len o chan (rong, cao)", r4, "| hinh phai giay %.3f de" % p5[0], r5, "doc doi %.1f px" % (max(z[2] for z in V5) - min(z[2] for z in V5)), "| chay ngang canh bom tron o:", len(Q5), "bi keo", keo5, "tran", len({z["ten"] for z in Q5}), "| chay doc canh o chan >= 20 px:", sum(z["h"][0] == "y" and abs(z["P"][-1][1] - z["P"][0][1]) >= 20 for z in N5))

# ================= HTML
F = "/Users/duy/Library/Mobile Documents/com~apple~CloudDocs/Web_Interactive/Mai/src/fonts/BeVietnamPro-%s.woff2"
def phong(ten, nang):
    p = F % ten
    if not os.path.exists(p): p = p.replace("Mai/src", "20_10/assets/v6")
    return "@font-face{font-family:'Be Vietnam Pro';font-weight:%s;src:url(data:font/woff2;base64,%s) format('woff2')}" % (nang, base64.b64encode(open(p, "rb").read()).decode())
CSS = phong("Regular", 400) + phong("SemiBold", 600) + phong("Bold", "700 900") + """@page{size:1920px 1080px;margin:0}*{-webkit-print-color-adjust:exact;print-color-adjust:exact;box-sizing:border-box}body{margin:0}
section{width:1920px;height:1080px;overflow:hidden;break-after:page;break-inside:avoid;background:#1A1F2B;color:#E8ECF4;font-family:'Be Vietnam Pro',Arial,sans-serif;padding:44px 72px 32px;display:flex;flex-direction:column}section:last-of-type{break-after:auto}
h2,h3,p{margin:0}h2{font-size:48px;font-weight:800;line-height:1.15}h3{font-size:32px;font-weight:700;line-height:1.3}p{font-size:30px;line-height:1.4}
.xanh{color:#7AE681}.cam{color:#FF9F3F}.vang{color:#FFD54A}.do{color:#FF8A7E}.lam{color:#6BB6F2}.tim{color:#E39BEA}
.hai{display:flex;gap:48px;margin-top:22px}.loi{flex:1;display:flex;flex-direction:column;gap:24px}.nho{font-size:21px;color:#A9B3C6;line-height:1.4}
.so{font-size:25px;margin-top:10px;color:#C4CCDB}.so b{color:#fff;font-size:29px}
.lc{background:#FFF1D9;color:#1E2431;border-radius:14px;padding:18px 26px}.lc p{font-size:28px;line-height:1.34}.lc b{font-weight:800}.day{margin-top:auto}.cao .lc{flex:1}
.cg{display:flex;flex-wrap:wrap;gap:6px 30px}.cg span{font-size:21px;color:#C4CCDB;display:flex;align-items:center;gap:10px}.cg i{display:inline-block;width:32px;height:6px;border-radius:3px}.cg i.t{width:20px;height:20px;border-radius:10px}.cg i.k{height:3px}"""
i_ = lambda mau, chu, k="": '<span><i class="%s" style="background:%s"></i>%s</span>' % (k, mau, chu)
DUONG = i_(M["doc"], "Đường trái, phải", "k") + i_(M["ngang"], "Đường dưới", "k"); XC = i_(M["xanh"], "Đi trên đường") + i_(M["cam"], "Đi ngoài đường")
chan = lambda cg, chu: '<div class="day"><div class="cg">%s</div><p class="nho" style="margin-top:6px">%s</p></div>' % (cg, chu)
lc = lambda k, chu: '<div class="lc"><p><b>%s</b> %s</p></div>' % (k, chu)
T = []
o1 = lambda q, g, n, px: '<p class="so"><b>%s ô</b> · <b>%s giây</b> · đổi hướng <b>%d lần</b><br>Ngoài đường: <b class="cam">%.0f px</b></p>' % (so(q / 40), so(g, 2), n, px)
T.append('<section><h2>Câu 1. Gặp đường cụt: đi thẳng qua giữa ô, hay lách?</h2><div class="hai" style="gap:40px"><div>%s%s</div><div>%s%s</div><div class="loi" style="gap:22px"><p>Bot ở H4C8, cần xuống H6C8. Bên phải ô H5C8 có bom: mất đường.</p><p>Bên trái còn đường, nhưng xuống tới góc thì bom H6C7 chặn: <b class="do">cụt</b>.</p><p>Bot ray gặp <b class="vang">khoảng %d lần mỗi phút</b>, nên lựa chọn này ảnh hưởng nhiều tới việc bot có ở trên đường hay không.</p><p><b>B không tránh được giữa ô:</b> đường cụt không có lối ra, tới góc vẫn phải về giữa ô mới xuống được.</p></div></div><div style="display:flex;gap:40px;margin-top:14px"><div style="width:568px;display:flex" class="cao">%s</div><div style="width:568px;display:flex" class="cao">%s</div></div>%s</section>' % (
    H1["A"], o1(dA, tA, 0, ngA), H1["B"], o1(dB, dB / TOC, 4, ngB), RAY_CUT * 60 // RAY_GIAY, lc("A (đề xuất).", "Đi thẳng qua giữa ô, tính là “hai bên bị chặn”."), lc("B.", "Lách sang đường cụt rồi lách về. Chỉ bớt %.0f px ngoài đường, mà chậm hơn %s giây." % (ngA - ngB, so((dB - dA) / TOC, 2))),
    chan(XC + DUONG + i_(M["bom"], "Bom của bot", "t") + i_(M["bomdich"], "Bom địch", "t"), "Trận 040723 (lô 26), giây 112,4, không vẽ máy địch ở H4C8. Trái: vệt thật. Phải: tính trên hình. Bot ray: chạy thử ngoài trận trên 3 trận lô 27, %d lần trong %d giây đánh." % (RAY_CUT, RAY_GIAY))))
T.append('<section><h2>Câu 2. Việc mà game bắt đứng giữa ô thì tính sao?</h2><div class="hai">%s<div class="loi"><p>Ví dụ: bot ở H10C5 đẩy thùng H10C6 sang H10C7. Nó đứng giữa ô, ép sang phải <b>%s giây</b> thì thùng đi.</p><p>%d trên %d lần bot đẩy được thùng, thân đều nằm <b>giữa hàng hoặc cột</b>, không lần nào đứng trên đường.</p><p>Khoan và Lò xo cũng thuộc nhóm này.</p><p>Lô 26 và 27, lúc đánh (thùng gần hết): <b>không có lần nào</b>. Chỉ có lúc phá thùng đầu trận.</p><div style="height:4px"></div>%s%s</div></div>%s</section>' % (
    H2, so(g2 - dung0, 2), len(DAY), len(DAY), lc("A (đề xuất).", "Cho phép, và đếm riêng."), lc("B.", "Tính là lỗi rời đường."), chan(i_(M["vang"], "Thân bot, hướng đẩy") + i_("#D39A58", "Khung đứt: chỗ thùng sẽ tới", "t") + XC + DUONG, "Trận 040723 (lô 26), giây %s, lúc còn phá thùng. %d lần là của %d trận ngày 22 và 23/12." % (so(g2, 1), len(DAY), len(TAT)))))
T.append('<section><h2>Câu 3. Lô trận thật đầu tiên: đánh lúc nào?</h2><div class="hai">%s<div class="loi" style="gap:20px"><p><b class="vang">Chấm vàng:</b> bot đang đứng đúng trên đường, thì chuyển sang nối bom ở H7C10.</p><p><b class="xanh">Chấm xanh:</b> đi ray thì chỉ cần nhích tới đây là thả được vào H7C10.</p><p><b class="cam">Khung cam:</b> nối kiểu cũ bắt vào giữa ô, thêm <b>%s giây</b>.</p><p>Lô 27: <b>%d trên %d</b> lần chuyển sang nối, bot đang ở ngoài vùng giữa ô.</p>%s%s</div></div>%s</section>' % (
    H3, so(v1[0] - v0[0], 2), ng3, n3, lc("A (đề xuất).", "Làm xong cả nối trên ray rồi mới đánh. Lô tới muộn hơn một bước, nhưng bạn xem đúng bản đi ray."), lc("B.", "Đánh sớm. Múa, né, nhặt đi ray; còn mỗi lần nối vẫn vào giữa ô, có thể nối trễ."),
    chan(i_(M["cam"], "Chấm cam: chỗ thả thật", "t") + XC + DUONG, "Trận 095952 (lô 27, trận 1), giây 147,1 đến 147,4, vệt thật. Lô 27 có %d quả thả lúc đang nối, %d quả thả khi thân ở vùng giữa ô." % (len(THA), trong))))
T.append('<section><h2>Xin mượn game khoảng 5 phút: thử cắt góc ở ô xuất phát</h2><div class="hai" style="gap:44px"><div style="width:615px">%s<p style="font-size:25px;margin-top:12px"><b class="vang">Cách A bạn chọn:</b> chạy xuống tới khung trắng rồi cắt sang trái. Khung trắng chỉ dư 1 px. Trôi thêm %d px (khung vàng) là đè lên ô bom (đỏ).</p></div><div style="width:615px">%s<p style="font-size:25px;margin-top:12px"><b class="xanh">Trận thật:</b> chạy ngang, thân cũng đè lên ô bom (đỏ), mà game vẫn cho chạy thẳng qua.</p></div><div class="loi" style="gap:26px"><p>Bot rẽ thường trôi khoảng 3 px, có lúc hơn 6 px.</p><p>Chạy ngang sát bom: <b>%d lần</b> đi trọn một ô, %s.</p><p>Chạy dọc sát bom: đã thấy game <b class="do">tự kéo</b> thân về giữa ô.</p><p>Bot chưa bấm trọn bài cắt này lần nào, nên cần thử thật.</p></div></div>%s</section>' % (
    H4, TROI, H5, len(Q5), "<b class=\"xanh\">không lần nào bị kéo</b>. Khác với hình trước tôi nói “bom chặn như tường”" if not keo5 else "bị kéo %d lần" % keo5, chan(i_(M["vang"], "Thân nhân vật", "t") + i_("#FF3B30", "Phần đè lên ô có bom", "t") + DUONG, "Trang này không cần chọn A / B. Trái: sân thật trận 100307 (lô 27), giây 42,6, thân vẽ minh hoạ. Phải: trận 040723 (lô 26), giây 43,5, vệt thật. Đếm trên %d trận 22–23/12." % len(TAT))))
open(sys.argv[1], "w").write("<!doctype html><html lang=vi><meta charset=utf-8><title>Ba câu hỏi: đi theo ray</title><style>" + CSS + "</style><body>" + "\n".join(T) + "</body></html>"); print("trang", len(T))
