"""SLIDE "di theo ray" ban day du (23/12/2026). PY di_ray_viet.py THU_MUC_TAM RA.html      Hinh: do_dac/thu_nua_o/di_ray/ve_slide.py. In PDF: in_pdf.md.
THU_MUC_TAM chua dich_095952.json = dau ra cua di_ray/dich.py CAY_76d4c56 095952 5 178 (duong nao lo 27 tinh)."""
import sys, os, json
G = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../..")); TAM, RA = map(os.path.abspath, sys.argv[1:3]); sys.path.insert(0, G + "/do_dac/thu_nua_o/di_ray")
import ve_slide as v
from ve_slide import Hinh, M, P_, tuyen, TOC
so = lambda x, le=1: (("%." + str(le) + "f") % x).replace(".", ",")
dai = lambda V: sum(abs(a[0] - b[0]) + abs(a[1] - b[1]) for a, b in zip(V, V[1:]))
def lon_nhat(D, V, t0):
    """chong tia lon nhat (px2, dinh tu 316) khi chay V (diem xep o) tu gio t0, toc 333"""
    q = 0; L = 0
    for a, b in zip(V, V[1:]):
        d = dai([a, b])
        for k in range(int(d) + 1): u = k / max(d, 1); x, y = a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u + v.LEN; L = max(L, tuyen.chong(x, y, D.san(D.i(t0 - D.lech + (q + k) / TOC))[1]))
        q += d
    return L

# ================= trang 2: mot o phong to
h = Hinh(0, 0, 2, 2, 440); h.q = 11.0; LE = 200 / 11.0; h.W = h.H = 840; h.X = lambda x, y: (round((x + LE) * 11, 2), round((y + LE) * 11, 2))
for c in (-1, 0, 1):
    for r in (-1, 0, 1): h.hcn(c * 40, r * 40, 40, 40, "#33405A" if (c, r) == (0, 0) else M["o"], 1, M["ke"], 2)
h.net([(3, 0), (3, 40)], M["doc"], 8); h.net([(37, 0), (37, 40)], M["doc"], 8); h.net([(0, 32.5), (40, 32.5)], M["ngang"], 8)
h.than(3, 9, M["vang"], .28, 4); h.than(37, 9, M["vang"], .28, 4); h.than(20, 32.5, M["vang"], .28, 4); h.than(20, -7.5, M["do"], .12, 4, "12 8")
for x, y, t in ((7.4, 27.8, "TRÁI"), (32.2, 27.8, "PHẢI"), (20, 29.2, "DƯỚI")): h.chu(t, x, y, 30, M["trang"], 800)
h.chu("TRÊN: không có", 20, 3.2, 30, M["do"], 800); h.chu("ô trên", -9, -9, 24, M["mo"], 600); h.chu("ô dưới", -9, 49, 24, M["mo"], 600)
BA = h.svg()

# ================= trang 3: theo o / theo ray, tran 095952 giay 145,09
t_, g0 = "095952", 145.09; D = v.doan(t_, g0 - .1, g0 + 1.2); N = json.load(open(TAM + "/dich_%s.json" % t_)); n0 = min(N, key=lambda n: abs(n["gio"] - g0)); a = D.i(n0["t"])
oc = lambda q: (int(q[0] // 40), int(q[1] // 40)); DIEM = [P_(*q) for q in D.M]; duong = [(o % 15, o // 15) for o in n0["duong"]]
if duong[0] != oc(DIEM[a]): duong = [oc(DIEM[a])] + duong
nhom = [[a]]; k = 0; i = a
while i + 1 < len(DIEM):
    i += 1; o = oc(DIEM[i])
    if o == duong[k]: nhom[-1].append(i)
    elif k + 1 < len(duong) and o == duong[k + 1]: k += 1; nhom.append([i])
    else: break
b = nhom[-1][-1]; assert k + 1 == len(duong), (k, duong); THAT = [(D.t[i], *D.M[i]) for i in range(a, b + 1)]; S1 = tuyen.so(D, THAT)
RAY, ghi, diem = tuyen.tim(D, [(D.t[a], D.M[a], "dau", None), (D.t[a] + .01, D.M[b], "cuoi", None)]); V, goc = v.len_ray([r[1:] for r in RAY], [(diem[1][0][0], diem[1][0][1], duong[-1][0])]); R0 = [(RAY[0][0] - 1e-3, *D.M[a])] + RAY; S2 = tuyen.so(D, R0)
print("O/RAY", n0["gio"], duong, "that", S1[:3], "ray", S2[:3], ghi, "chong", lon_nhat(D, V, g0), D.M[a], D.M[b], V)
c0, r0, n, m, p = 5, 7, 7, 6, 120
h = Hinh(c0, r0, n, m, p); h.san(D, a, .38, tui={o: ("#3F5C86", .75) for o in duong}); h.vet(DIEM[a:b + 1], S1[3], 6, mui=False)
for j, (o, L) in enumerate(zip(duong, nhom)):
    q = DIEM[L[len(L) // 2]]; h.than(*q, M["cam"], .18, 3, cham=False)
    print("   o", j + 1, o, "lech ngang %.0f doc %.0f" % (q[0] - o[0] * 40 - 20, q[1] - o[1] * 40 - 24))
for j, o in enumerate(duong): h.cham(o[0] * 40 + 34, o[1] * 40 + 6.5, 17, "#CFE0FF", "#141822", 2, j + 1, 21)
h.cham(*DIEM[a], 9, M["vang"], "#141822", 2); h.cham(*DIEM[b], 9, M["do"], "#FFFFFF", 2); O_ = h.svg()
def hinh_ray(chay):
    h = Hinh(c0, r0, n, m, p); h.san(D, a, 1, chay=chay); f = D.san(a)[0]
    for gx in range(c0 + 1, c0 + n):
        for gy in range(r0 + 1, r0 + m):
            if all(o in f for o in ((gx - 1, gy - 1), (gx, gy - 1), (gx - 1, gy), (gx, gy))): h.cham(gx * 40, gy * 40 - 7.5, 7, "#1A1F2B", M["mo"], 3)
    d0 = DIEM[a]; h.net([d0, V[0]], "#10131B", 13); h.net([d0, V[0]], M["cam"], 7); nut = []
    for u, w in zip(goc, goc[1:]):
        d = (w[0] > u[0]) - (w[0] < u[0]), (w[1] > u[1]) - (w[1] < u[1]); L = int(dai([u, w]))
        for k in range(0, L + 1, 1):
            q = (u[0] + d[0] * k, u[1] + d[1] * k)
            if round(q[0]) % 40 == 0 and round(q[1] + 7.5) % 40 == 0 and q not in nut: nut.append(q)
    h.vet(V, None, 7, tranh=nut)
    for j, q in enumerate(nut): h.cham(*q, 16, M["trang"], "#141822", 2, j + 1, 20)
    h.cham(*d0, 9, M["vang"], "#141822", 2); h.cham(*V[-1], 9, M["do"], "#FFFFFF", 2); return h.svg()
RAY_, RAY0 = hinh_ray(True), hinh_ray(False)

# ================= doan 2, 3
D2, D3 = v.hai_khung("2", 92), v.hai_khung("3", 92)
for s, d in (("2", D2), ("3", D3)):
    print("DOAN", s, d[2][:3], d[3][:3], "cho", d[4], "re o giao diem thieu o", d[5])
    open(TAM + "/doan%s.html" % s, "w").write('<!doctype html><meta charset=utf-8><body style="margin:0;background:#1A1F2B;display:flex;gap:24px">' + d[0] + d[1])

# ================= trang giao diem: ca san, tran 100307 giay 42,62
t_, g1 = "100307", 42.627; D = v.doan(t_, 42.3, 43.4); i = D.i(g1 - D.lech); f = D.san(i)[0]; h = Hinh(0, 0, 15, 13, 62); h.san(D, i, .75, bom_con=False, chay=False, day=1.6, dich=False); dem = [0] * 5
for gx in range(1, 15):
    for gy in range(1, 13):
        n = sum(o in f for o in ((gx - 1, gy - 1), (gx, gy - 1), (gx - 1, gy), (gx, gy))); dem[n] += 1; h.cham(gx * 40, gy * 40 - 7.5, 8 if n > 2 else 5, M["xanh"] if n == 4 else M["cam"] if n == 3 else "#7B8499", "#141822", 1.5)
SAN = h.svg(); print("GIAO DIEM", D.V[i]["gio"], dem)

# ================= ca that: phong to + hai cach
PRESS = 42.647      # gio bam XUONG (nha TRAI cung luc); troi theo phim cu ~10 ms roi moi tinh la game keo
VET = [(D.t[k] + D.lech, *P_(*D.M[k])) for k in range(len(D.t)) if 42.575 <= D.t[k] + D.lech <= 42.985]; c0, r0, n, m = 3, 8, 5, 4
bam = [z for z in VET if z[0] <= PRESS + .0125][-1]; keo = next(z for z in VET if z[1] <= 220.01); print("CA", "bam", bam, "keo xong", keo)
h = Hinh(c0, r0, n, m, 190); h.san(D, i, .9, tui={(6, 10): ("#5A2530", 1)}, day=3); K = tuyen.so(D, [(z[0] - D.lech, z[1], z[2] + v.LEN) for z in VET])[3]
h.vet([z[1:] for z in VET], K, 8, min_mui=60); h.than(*bam[1:], M["vang"], .22, 5, "12 7"); h.than(*keo[1:], M["cam"], .4, 5)
h.net([(236, 377), (222, 377)], M["do"], 9); h.mui(221, 377, (-1, 0), M["do"], 17); h.chu("game kéo", 231, 371.5, 26, "#FFC9C2", 800)
h.chu("1", 248.8, 393, 34, M["vang"], 800); h.chu("2", 208, 380, 34, M["cam"], 800); KEO = h.svg()
S = (237, 384.0); A = [S, (220, 384), (220, 392.5), (197, 392.5), (197, 432.5), (180, 432.5)]; B = [S, (237, 352.5), (197, 352.5), (197, 432.5), (180, 432.5)]; dA, dB = dai(A), dai(B)
nho = {}
for ten, V, ngoai in (("A", A, 1), ("B", B, 0)):
    print(ten, "px", dai(V), "o", dai(V) / 40, "giay", dai(V) / TOC, "chong tia lon nhat", lon_nhat(D, V, g1))
    for p in (160, 70):
        h = Hinh(c0, r0, n, m, p); tui = {(6, 10): ("#5A2530", 1)}
        if ten == "A": tui[(5, 9)] = ("#8A5A22", .75)
        h.san(D, i, .9, tui=tui, day=3 if p > 100 else 1.6, bom_con=p > 100); K = [k < 2 for k in range(len(V) - 1)] if ten == "A" else [False] * 9
        if p > 100: h.than(*S, M["vang"], .2, 3)
        h.vet(V, [not k for k in K], 9 if p > 100 else 5, min_mui=40 if p > 100 else 24)
        if p > 100:
            for gx, gy in ((5, 9), (6, 9), (5, 10), (5, 11)): h.cham(gx * 40, gy * 40 - 7.5, 9, M["xanh"], "#141822", 2)
            h.them('<circle cx="%s" cy="%s" r="20" fill="none" stroke="%s" stroke-width="5" stroke-dasharray="8 5"/>' % (*h.X(240, 392.5), M["cam"]))
        h.cham(*S, 13 if p > 100 else 7, M["vang"], "#141822", 2); h.cham(*V[-1], 13 if p > 100 else 7, M["do"], "#FFFFFF", 2); nho[ten, p] = h.svg()
them = (dB - dA) / 40; tg = (dB - dA) / TOC; print("B hon A: px %.1f, o %.2f, giay %.3f" % (dB - dA, them, tg))
tia = {o: min(D.t[k] + D.lech for k in range(len(D.t)) if o in D.san(k)[1] and D.t[k] + D.lech > g1) - g1 for o in ((4, 9), (5, 9))}; print("hang H10 chay sau", tia, "B ra khoi hang H10 sau", (31.5 + 40 + 40 + 7.5) / TOC)

# ================= HTML
F = "/Users/duy/Library/Mobile Documents/com~apple~CloudDocs/Web_Interactive/Mai/src/fonts/BeVietnamPro-%s.woff2"
import base64
def phong(ten, nang):
    p = F % ten
    if not os.path.exists(p): p = p.replace("Mai/src", "20_10/assets/v6")
    return "@font-face{font-family:'Be Vietnam Pro';font-weight:%s;src:url(data:font/woff2;base64,%s) format('woff2')}" % (nang, base64.b64encode(open(p, "rb").read()).decode())
CSS = phong("Regular", 400) + phong("SemiBold", 600) + phong("Bold", "700 900") + """@page{size:1920px 1080px;margin:0}*{-webkit-print-color-adjust:exact;print-color-adjust:exact;box-sizing:border-box}body{margin:0}
section{width:1920px;height:1080px;overflow:hidden;break-after:page;break-inside:avoid;background:#1A1F2B;color:#E8ECF4;font-family:'Be Vietnam Pro',Arial,sans-serif;padding:52px 80px 40px;display:flex;flex-direction:column}section:last-of-type{break-after:auto}
h1,h2,h3,p{margin:0}h1{font-size:92px;font-weight:800;line-height:1.1;letter-spacing:-1.5px}h2{font-size:50px;font-weight:800;line-height:1.15}h3{font-size:34px;font-weight:700;line-height:1.3}p{font-size:31px;line-height:1.42}
.mo{color:#A9B3C6}.nho{font-size:24px;color:#A9B3C6;line-height:1.4}.xanh{color:#7AE681}.cam{color:#FF9F3F}.vang{color:#FFD54A}.do{color:#FF8A7E}.lam{color:#6BB6F2}.tim{color:#E39BEA}
.hai{display:flex;gap:52px;margin-top:24px}.hang{display:flex;gap:56px;margin-top:26px}.loi{flex:1;display:flex;flex-direction:column;gap:26px}
.so{display:flex;gap:44px;margin-top:12px}.so div p{font-size:23px;color:#A9B3C6}.so div b{font-size:36px;font-weight:800}
.the{background:#262C3A;border-radius:14px;padding:26px 30px}.hoi{background:#FFF1D9;color:#1E2431;border-radius:14px;padding:22px 32px}.to{font-size:76px;font-weight:800;line-height:1.05}
ul{margin:0;padding:0;list-style:none}li{font-size:34px;line-height:1.36;padding:15px 0 15px 40px;border-bottom:1px solid #313A4C;position:relative}li:before{content:'';position:absolute;left:4px;top:31px;width:14px;height:14px;border-radius:7px;background:#7AE681}
.cg{display:flex;flex-wrap:wrap;gap:8px 34px;margin-top:14px}.cg span{font-size:23px;color:#C4CCDB;display:flex;align-items:center;gap:10px}.cg i{display:inline-block;width:32px;height:6px;border-radius:3px}.cg i.t{width:20px;height:20px;border-radius:10px}.cg i.k{height:3px}
.goi{display:grid;grid-template-columns:96px 1fr;gap:20px 26px;margin-top:34px;align-items:center}.goi b{width:80px;height:80px;border-radius:40px;background:#31507A;display:flex;align-items:center;justify-content:center;font-size:38px;font-weight:800}"""
i_ = lambda mau, chu, k="": '<span><i class="%s" style="background:%s"></i>%s</span>' % (k, mau, chu)
DUONG = i_(M["doc"], "Đường trái, đường phải của ô", "k") + i_(M["ngang"], "Đường dưới của ô", "k")
T = []
T.append('<section><h1 style="margin-top:14px">Đi theo ray</h1><p class="mo" style="margin-top:8px">Giải thích bằng hình, và một câu hỏi cho bạn ở trang 9.</p><h2 style="font-size:38px;margin-top:40px" class="xanh">Bạn đã chốt hôm nay</h2><div class="hang" style="margin-top:8px"><ul style="flex:1"><li>Bot chạy trên các đường cố định, như tàu chạy trên ray.</li><li>Chỉ rẽ ở giao điểm, chỗ hai đường gặp nhau.</li><li>Chỉ rời đường khi: hai bên đều bị chặn, nhặt món, chạm máy bị nhốt hoặc dùng Đinh.</li><li>Tia không bao giờ là lý do để vào giữa ô.</li><li>Thả bom ngay trên đường, không rời đường để thả.</li></ul><div>%s<p class="nho" style="margin-top:12px;width:680px">Vẽ lại từ trận 1, giây 145,1 (không vẽ tia). Vệt xanh: tuyến theo ray. Số: các giao điểm đi qua.</p></div></div></section>' % RAY0.replace('width="840" height="720"', 'width="680" height="583"', 1))
T.append('<section><h2>Mỗi ô có đúng 3 đường: trái, phải, dưới</h2><div class="hang">%s<div class="loi" style="gap:30px;padding-top:6px"><p>Ô tô xanh là ô đang xét. <b class="vang">Khung vàng</b> là thân nhân vật. <b class="do">Chấm đỏ</b> ở mép trên của thân: chấm nằm ô nào thì nhân vật thuộc ô đó, bom rơi ô đó.</p><p><b class="lam">Đường trái, đường phải:</b> thân thò sang ô bên, chấm đỏ vẫn ở ô này.</p><p><b class="tim">Đường dưới:</b> thân thò xuống ô dưới một nửa, nhưng nhân vật vẫn thuộc ô này, tức ô trên.</p><p><b class="do">Phía trên không có đường:</b> thân vừa vắt lên là chấm đỏ đã sang ô trên. Đó là đường dưới của ô trên, không phải của ô này.</p><div class="the"><p>Bạn tự test trong game ngày 23/12: nửa ô chỉ đi được 3 phía. Khớp với số đã đo.</p></div></div></div></section>' % BA)
T.append('<section><h2>Tìm đường theo ô và tìm đường theo ray khác nhau thế nào</h2><div class="hai" style="gap:80px;margin-top:16px"><div><h3 class="cam" style="margin-bottom:8px">Theo ô (bot hiện nay)</h3>%s<p style="font-size:27px;margin-top:12px;width:840px">Bot chỉ biết đi từ ô này sang ô kế. Đứng chỗ nào trong ô thì mỗi ô tự tính lại.</p></div><div><h3 class="xanh" style="margin-bottom:8px">Theo ray</h3>%s<p style="font-size:27px;margin-top:12px;width:840px">Bot chỉ biết chạy thẳng tới giao điểm kế và rẽ ở giao điểm. Giữa hai giao điểm không có gì để tính lại.</p></div></div><p class="nho" style="margin-top:10px;font-size:21px">Vẽ lại từ trận 1, giây 145,1. Chấm vàng: bắt đầu. Chấm đỏ: đích. Ô đỏ: đang cháy lúc bắt đầu, tắt trước khi bot tới. Trái: ô xanh là đường bot tính lúc đó, khung cam là thân bot lúc qua từng ô, đổi hướng %d lần. Phải: tuyến minh hoạ, khúc cam là bước lên đường, đổi hướng %d lần.</p></section>' % (O_, RAY_, S1[1], S2[1]))
def trang_doan(s, d, tran_, gio, them):
    kh = lambda ten, mau, h, S: '<div><h3 class="%s" style="margin-bottom:8px">%s</h3>%s<div class="so"><div><p>Quãng đường</p><b>%s ô</b></div><div><p>Đổi hướng</p><b>%d lần</b></div><div><p>Nằm trên đường nâng cao</p><b>%s %%</b></div></div></div>' % (mau, ten, h, so(S[0] / 40), S[1], so(S[2], 0))
    return '<section><h2>Đoạn %s: bot đã đi, và nếu đi theo ray</h2><div class="hai" style="gap:104px;margin-top:14px">%s%s</div><div class="cg">%s</div><p class="nho" style="margin-top:12px">%s Vẽ lại từ trận %s, giây %s. Bên phải là tuyến minh hoạ, đẹp hơn thực tế.</p></section>' % (s, kh("Bot đã đi (lô 27)", "cam", d[0], d[2]), kh("Nếu đi theo ray", "xanh", d[1], d[3]), i_(M["xanh"], "Trên đường") + i_(M["cam"], "Ngoài đường") + DUONG + i_(M["trang"], "Mốc, cùng số là cùng mốc", "t") + (i_(M["vang"], "Thả bom", "t") if s == "2" else i_(M["chay"], "Ô đang cháy", "t")), them, tran_, gio)
assert len(D2[5]) == 3 and not D3[5]
T.append(trang_doan("2", D2, "1", "84,1 đến 86,5", '<b class="vang">Ba vòng tròn đứt:</b> ba chỗ rẽ sát quả bom. Game không cho rẽ gọn ở đó, chính là câu hỏi ở các trang sau.'))
T.append(trang_doan("3", D3, "3", "114,1 đến 116,5", ""))
T.append('<section><h2>Giao điểm là gì</h2><div class="hang" style="margin-top:22px">%s<div class="loi" style="gap:34px"><p>Giao điểm là chỗ đường dọc gặp đường ngang. Quanh nó có 4 ô.</p><div><p class="to xanh">78 %%</p><p><b>Chấm xanh:</b> đủ 4 ô trống. Rẽ gọn được.</p></div><div><p class="to cam">18 %%</p><p><b>Chấm cam:</b> thiếu đúng 1 ô vì bom, thùng hoặc tường.</p></div><p class="mo">Còn 4 %% chấm xám: thiếu từ 2 ô trở lên.</p><p class="nho">78, 18, 4 %% là trung bình ba trận lô 27, lúc đã farm xong. Hình vẽ lại từ trận 2, giây 42,6: %d chấm xanh, %d cam, %d xám.</p><div class="cg" style="flex-direction:column">%s</div></div></div></section>' % (SAN, dem[4], dem[3], sum(dem[:3]), DUONG + i_(M["bomdich"], "Bom", "t") + i_(M["thung"], "Thùng", "t") + i_(M["tuong"], "Tường", "t")))
T.append('<section><h2>Thiếu một ô thì vì sao không rẽ gọn được</h2><div class="hang">%s<div class="loi" style="gap:30px"><p><b class="vang">1. Khung vàng:</b> bot chạy sang trái, vừa qua đường kẻ thì bấm XUỐNG. Thân còn thò sang cột có quả bom.</p><p><b class="cam">2. Khung cam:</b> game không cho xuống ngay. Nó tự kéo thân sang trái thêm %s px, về đúng giữa cột, rồi mới cho xuống.</p><p>Kết quả: bot chạy dọc giữa ô, qua 2 ô liền, <b class="cam">ngoài đường</b>.</p><div class="the"><p>Đo riêng trước đó: 11 trên 11 lần game đều kéo như vậy, mất 0,03 đến 0,08 giây.</p></div><p class="nho">Vẽ lại từ trận 2, giây 42,58 đến 42,98. Quả bom ở ô tô đỏ. Số trên bom: giây còn lại.</p><div class="cg">%s</div></div></div></section>' % (KEO, so(bam[1] - keo[1]), i_(M["cam"], "Vệt bot thật, ngoài đường") + i_(M["xanh"], "Vệt bot thật, trên đường") + DUONG))
def cach(k, ten, mau, d, dem_o, them_):
    return '<div><h3 class="%s" style="margin-bottom:10px">%s</h3>%s<div class="so"><div><p>Quãng đường</p><b>%s ô</b></div><div><p>Thời gian thêm</p><b>%s</b></div><div><p>Số ô không nằm trên đường</p><b>%s</b></div></div></div>' % (mau, ten, nho[k, 160], so(d / 40), them_, dem_o)
T.append('<section><h2>Hai cách đi qua, cùng ca thật đó</h2><div class="hai" style="gap:104px;margin-top:16px">%s%s</div><p style="margin-top:16px;font-size:27px">Ca này hàng có chấm vàng cháy sau khoảng %s giây: đi vòng tính ra chỉ vừa kịp qua trước tia. Nếu đích nằm ngay sát góc bị chặn thì đi vòng xa thêm 2 ô, %s giây.</p><p class="nho" style="margin-top:8px;font-size:22px">Vẽ lại từ trận 2, giây 42,6. Chấm vàng: chỗ bắt đầu. Chấm đỏ: đích. Vòng cam đứt: giao điểm bị chặn. Tuyến là tính trên hình, tốc 333 px mỗi giây, chưa chạy thật.</p></section>' % (cach("A", "A. Cắt qua giữa ô bên cạnh, đúng 1 ô", "cam", dA, "1", "0 giây"), cach("B", "B. Đi vòng tới giao điểm trống", "xanh", dB, "0", "+%s giây" % so(tg, 2)), so(min(tia.values()), 2), so(80 / TOC, 2)))
nh = lambda k: nho[k, 70]
T.append('<section><h2>Câu hỏi cho bạn</h2><div class="hoi" style="margin-top:20px"><p style="font-size:35px;font-weight:700;line-height:1.35">Phải rẽ ở giao điểm có một ô bị chặn (bom, thùng, tường) thì bot làm gì?</p></div><div style="display:flex;gap:32px;margin-top:28px">%s</div><p style="margin-top:28px"><b class="cam">Đề xuất: A.</b> Quãng đường không dài thêm, và chỉ rời đường đúng 1 ô.</p><p class="mo" style="margin-top:8px">Chọn A hoặc C là thêm một lý do được rời đường, ngoài ba lý do bạn đã chốt. Bot sẽ đếm riêng các lần này.</p></section>' % "".join('<div class="the" style="width:565px;height:610px;padding:24px 26px">%s<h3 class="%s" style="margin-top:18px">%s</h3><p style="font-size:27px;margin-top:10px"><b class="xanh">Được:</b> %s</p><p style="font-size:27px;margin-top:6px"><b class="do">Mất:</b> %s</p></div>' % z for z in (
    ('<div style="display:flex;justify-content:center">%s</div>' % nh("A"), "cam", "A. Cắt qua giữa ô, đúng 1 ô", "không xa thêm, đỡ trễ giờ nối.", "đi giữa ô một đoạn, ô đó cháy là dính."),
    ('<div style="display:flex;justify-content:center">%s</div>' % nh("B"), "xanh", "B. Đi vòng tới giao điểm trống", "luôn ở trên đường nâng cao.", "xa thêm 1,6 đến 2 ô, %s đến %s giây." % (so(tg, 2), so(80 / TOC, 2))),
    ('<div style="display:flex;justify-content:center;gap:12px;align-items:center;height:280px">%s%s</div>' % tuple(nh(k).replace('width="350" height="280"', 'width="250" height="200"', 1) for k in "AB"), "vang", "C. Tuỳ lúc", "đang đi nối hoặc gấp thì cắt, thư thả thì đi vòng.", "thêm luật, bot phải biết lúc nào là gấp."))))
T.append('<section><h2>Làm theo thứ tự nào</h2><div class="goi">%s</div><p class="mo" style="margin-top:36px">Xong mỗi bước đều đưa số và hình, bàn với bạn rồi mới qua bước sau. Hiện chưa sửa code nào của bot.</p></section>' % "".join('<b%s>%d</b><div><h3>%s</h3><p class="mo">%s</p></div>' % (' style="background:#2F7A3A"' if k == 0 else "", k + 1, a_, b_) for k, (a_, b_) in enumerate((
    ("Chạy theo ray ngoài trận, ra video cho bạn xem", "Trên sân thật của lô 27, đặt cạnh vệt bot đã đi. Chưa đánh trận thật."), ("Đưa ray vào bot: thả bom gốc, né tia, nhặt món", "Thử ở trận giả trước, không dính lần nào mới đánh lô trận thật đầu tiên."), ("Nối bom ngay trên ray", "Tới đúng giờ, thả trên đường, chạy tiếp 1 ô rồi đổi bên."), ("Bỏ đứng chờ và lắc", "Giữ 2 đến 3 quả gốc để luôn có bom mà nối. Hết thật thì chạy quanh đoạn vừa nối."), ("Bóng điều khiển, Phi tiêu, đường tới chỗ chạm máy và dùng Đinh", "Báo bảng từng món trước và sau.")))))
open(RA, "w").write("<!doctype html><html lang=vi><meta charset=utf-8><title>Đi theo ray</title><style>" + CSS + "</style><body>" + "\n".join(T) + "</body></html>"); print("trang", len(T))
