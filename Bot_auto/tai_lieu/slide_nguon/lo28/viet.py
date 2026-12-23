"""Slide ket qua LO 28. PY viet.py DU_LIEU.pkl RA.html   (du lieu: lay.py). Moi so co nguon ghi canh; hinh ve tu ban ghi tran that."""
import sys, os, pickle, base64, bisect
sys.dont_write_bytecode = True
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
from hinh import *
R = pickle.load(open(sys.argv[1], "rb"))
F = "/Users/duy/Library/Mobile Documents/com~apple~CloudDocs/Web_Interactive/%s/BeVietnamPro-%s.woff2"
def phong(ten, nang):
    p = next(q for q in (F % (z, ten) for z in ("Mai/src/fonts", "20_10/assets/v6")) if os.path.exists(q)); return "@font-face{font-family:'Be Vietnam Pro';font-weight:%s;src:url(data:font/woff2;base64,%s) format('woff2')}" % (nang, base64.b64encode(open(p, "rb").read()).decode())
CSS = phong("Medium", "400 500") + phong("SemiBold", 600) + phong("Bold", "700 900") + """@page{size:1920px 1080px;margin:0}*{-webkit-print-color-adjust:exact;print-color-adjust:exact;box-sizing:border-box}body{margin:0}
section{position:relative;width:1920px;height:1080px;overflow:hidden;break-after:page;break-inside:avoid;background:#1A1F2B;color:#E8ECF4;font-family:'Be Vietnam Pro',Arial,sans-serif;padding:46px 72px 34px;display:flex;flex-direction:column}section:last-of-type{break-after:auto}
h2,h3,p{margin:0}h2{font-size:46px;font-weight:800;line-height:1.18}h3{font-size:30px;font-weight:700;line-height:1.3}p{font-size:28px;line-height:1.42}
.xanh{color:#7AE681}.cam{color:#FF9F3F}.vang{color:#FFD54A}.do{color:#FF8A7E}.mo{color:#A9B3C6}
.hai{display:flex;gap:48px;margin-top:26px}.loi{flex:1;min-width:0;display:flex;flex-direction:column;gap:22px}.nho{font-size:21px;color:#A9B3C6;line-height:1.45;padding-right:110px}
.to p{font-size:32px;line-height:1.5}.to h3{font-size:34px}.day{margin-top:auto}.tr{position:absolute;right:72px;bottom:30px;font-size:20px;color:#7B8499}.the{background:#262C3A;border-radius:14px;padding:28px 32px}
.cg{display:flex;flex-wrap:wrap;gap:6px 30px}.cg span{font-size:21px;color:#C4CCDB;display:flex;align-items:center;gap:10px}.cg i{display:inline-block;width:32px;height:6px;border-radius:3px}.cg i.t{width:20px;height:20px;border-radius:10px}.cg i.k{height:3px}.cg i.v{width:20px;height:20px;border-radius:4px}
table{border-collapse:collapse;width:100%}td,th{font-size:27px;line-height:1.3;padding:11px 16px;border-bottom:1px solid #313A4C;text-align:right}td:first-child,th:first-child{text-align:left;padding-left:0}th{font-size:23px;color:#A9B3C6;font-weight:600}td b{font-weight:700}
table.gon td{padding-top:8px;padding-bottom:8px}.cau{flex:1;background:#262C3A;border-radius:14px;padding:22px 26px;display:flex;flex-direction:column;gap:14px}.cau h3{font-size:30px;line-height:1.28}.lc{background:#FFF1D9;color:#1E2431;border-radius:10px;padding:9px 18px}.lc p{font-size:26px;line-height:1.32}.lc b{font-weight:800}"""
i_ = lambda mau, chu_, k="": '<span><i class="%s" style="background:%s"></i>%s</span>' % (k, mau, chu_)
T = []; TONG = int(os.environ.get("TONG", "11"))
def trang(td, than, chan="", cg=""): T.append('<section><h2>%s</h2>%s<div class="day">%s%s</div><div class="tr">%d / %d</div></section>' % (td, than, '<div class="cg" style="margin-bottom:6px">%s</div>' % cg if cg else "", '<p class="nho">%s</p>' % chan if chan else "", len(T) + 1, TONG))
lc = lambda k, c: '<div class="lc"><p><b>%s</b> %s</p></div>' % (k, c)
VACH = i_(DOC, "Đường trái, phải", "k") + i_(NGANG, "Đường dưới", "k"); XC = i_(XANH, "Đang trên đường nâng cao") + i_(CAM, "Ngoài đường")

# ================= 1. ket luan.   Nguon: lo28_thuoc.txt (68,7), 20261224_lo28_dung_yen.md (gop 9,0 / 381 s = 2,4), cham/dung_yen.py (lo 27: 1,9), lo28_bang_diem.txt
the = lambda nhan, mau, so_, ten, duoi: '<div class="the" style="flex:1;padding:32px 34px"><p style="font-size:24px;font-weight:700" class="%s">%s</p><p style="font-size:92px;font-weight:800;line-height:1.15;margin-top:6px">%s</p><p style="font-size:29px;font-weight:600">%s</p><p class="mo" style="font-size:25px;margin-top:12px">%s</p></div>' % (mau, nhan, so_, ten, duoi)
trang('<span style="font-size:43px">Lô 28: đi đúng đường nâng cao, không dính. Đứng yên + lắc còn 8 %, chưa hết</span>',
  '<div style="display:flex;gap:30px;margin-top:34px">%s%s%s</div><div class="to" style="display:flex;gap:44px;margin-top:52px"><div style="flex:1"><h3>Báo kèm, chưa sửa trong lô này</h3><p style="margin-top:12px">Thắng <b>1 / 3</b>, <b>8 máy chết</b>: bằng lô 27.</p><p>Nối bom <b class="cam">tụt</b>: gốc múa nối được 22,6 → 17,0 %%.</p><p>Bóng điều khiển: 9 lần dùng, <b class="cam">0 trúng</b>.</p></div><div style="flex:1"><h3>Trong slide này</h3><p style="margin-top:12px"><b class="vang">Trang 6</b> là điều mới đo ra, khác cách mình đang nghĩ: ra khỏi quả bom vừa thả thì không quay vào lại được.</p><p style="margin-top:8px"><b class="vang">Trang 10</b>: Codex thấy 3 lỗi an toàn, chưa gây dính trong lô.</p><p style="margin-top:8px"><b class="vang">Trang 11</b> có 4 câu cần bạn chọn.</p></div></div>' % (
  the("ĐẠT · bạn nhắm 60 đến 75 %", "xanh", "68,7 %", "thời gian ở trên đường nâng cao", "Lô 27: 45,3 % · Lô 26: 24,5 %"), the("CHƯA ĐẠT · bạn dặn không đứng yên", "cam", "8,0 %", "đứng yên (2,4) + lắc tại chỗ (5,6)", "Lô 27: 14,7 % · Đầu đêm: 8,0 %"), the("ĐẠT", "xanh", "0", "lần dính bom", "Bị nhốt 0, mất khiên tự động 0. Bật Khiên tay 5 lần (lô 27: 2), xem trang 10")),
  "Lô 28: 3 trận ngày 24/12, từ 02:01 đến 02:10, 4 máy Cực khó, Thuyền Chiến 15, mạng sạch. % tính từ lúc farm xong tới hết trận.")

# ================= 2. hai san canh nhau: 30 giay lien, chon doan co % gan muc chung cua lo (cua.py)
def doan(t, a, b):
    m = max(R[t], key=len); W = [z for z in m if a <= z[1] < b]; g = sum(z[5] for z in W); return W, 100 * sum(z[5] for z in W if z[4]) / g
def san30(t, a, b, w):
    W, pt = doan(t, a, b); s = San(0, 0, 15, 13, 56).nen(W[-1][6], day=1.8, mo=.6).vet([(z[2], z[3] + 4, z[4]) for z in W], 4.2); return s.svg(w), pt, W
A27, A28 = ("095952", 57.3, 87.3), ("020722", 73.9, 103.9)
s1, p1, W1 = san30(*A27, 826); s2, p2, W2 = san30(*A28, 826); print("trang 2: %.1f %.1f" % (p1, p2))
trang("Vệt chạy lô 28 bám đường nâng cao hơn hẳn lô 27", '<div style="display:flex;gap:44px;margin-top:20px"><div><h3 style="margin-bottom:10px">Lô 27 · 30 giây này trên đường <span class="cam">%s %%</span></h3>%s</div><div><h3 style="margin-bottom:10px">Lô 28 · 30 giây này trên đường <span class="xanh">%s %%</span></h3>%s</div></div>' % (so(p1), s1, so(p2), s2),
  "<b class=\"vang\">Video 20 giây, tốc độ thật: tai_lieu/di_ray/lo28_20giay.mp4</b> (trận 02:07, giây 79 đến 99). Vệt trong hình là vệt đi thật. Lô 27: trận 09:59, giây 57 đến 87. Lô 28: trận 02:07, giây 74 đến 104. Hai đoạn được chọn vì có % gần bằng mức chung của cả lô, không phải đoạn đẹp nhất.", XC + VACH + i_(TUONG, "Tường", "v"))

# ================= 3. gop moi o vao mot o + cot.   % : do_ray.py (24,5 / 45,3 / 68,7; tung tran lo28_thuoc.txt); lien mot o 23,5 / 17,5 / 13,8
def gop_o(lo, w=330, B=20):
    H = [[0.] * B for _ in range(B)]; g = 0.
    for t, l in (("040054", 26), ("040409", 26), ("040723", 26), ("041037", 26), ("095952", 27), ("100307", 27), ("100621", 27), ("020128", 28), ("020441", 28), ("020722", 28)):
        if l != lo: continue
        for m in R[t]:
            for z in m: H[min(int((z[3] + 4) % 40 / 40 * B), B - 1)][min(int(z[2] % 40 / 40 * B), B - 1)] += z[5]; g += z[5]
    q = w / B; L = ['<rect width="%d" height="%d" fill="%s"/>' % (w, w, O)]
    for r in range(B):
        for c in range(B):
            v = H[r][c] / g * 100
            if v > .02: L.append('<rect x="%.2f" y="%.2f" width="%.2f" height="%.2f" fill="%s" fill-opacity="%.3f"/>' % (c * q, r * q, q + .3, q + .3, VANG, min(1, (v / 1.1) ** 1.15)))
    u = w / 40
    for x in (3, 37): L.append('<path d="M%.1f 0V%d" stroke="%s" stroke-width="2.5"/>' % (x * u, w, DOC))
    L.append('<path d="M0 %.1fH%d" stroke="%s" stroke-width="2.5"/><rect x="1" y="1" width="%d" height="%d" fill="none" stroke="#7B8499" stroke-width="2"/>' % (32.5 * u, w, NGANG, w - 2, w - 2)); return '<svg width="%d" height="%d" style="display:block" shape-rendering="crispEdges" xmlns="http://www.w3.org/2000/svg">%s</svg>' % (w, w, "".join(L))
def cot_ngang(ds, mx, rong, cao=30, le=1, nhan=230, dv="%"): return "".join('<div style="display:flex;align-items:center;margin-top:%dpx"><p style="width:%dpx;font-size:25px;line-height:1.2;flex:none">%s</p><div style="width:%.0fpx;height:%dpx;background:%s;border-radius:0 5px 5px 0;flex:none"></div><p style="font-size:29px;font-weight:700;margin-left:14px;line-height:1.2;white-space:nowrap">%s %s%s</p></div>' % (kc, nhan, t, v / mx * rong, cao, mau, so(v, le), dv, them) for t, v, mau, them, kc in ds)
XAM = "#7B8499"
trang("Từ 24,5 % lên 68,7 % thời gian ở trên đường", '<div style="display:flex;gap:46px;margin-top:22px">%s</div><div style="display:flex;gap:56px;margin-top:28px"><div style="flex:1"><h3>Từng trận của lô 28</h3>%s</div><div style="flex:1"><h3>Nán trong một ô quá 0,3 giây (%% thời gian)</h3>%s</div></div>' % (
  "".join('<div style="width:562px"><h3 style="margin-bottom:10px">Lô %d: <span class="%s">%s %%</span></h3>%s</div>' % (l, k, so(v), gop_o(l, 400)) for l, v, k in ((26, 24.5, "cam"), (27, 45.3, "cam"), (28, 68.7, "xanh"))),
  cot_ngang([("Trận 1", 71.9, XANH, "", 12), ("Trận 2 (thắng)", 61.3, XANH, "", 12), ("Trận 3", 71.0, XANH, "", 12)], 80, 380), cot_ngang([("Lô 26", 23.5, XAM, "", 12), ("Lô 27", 17.5, XAM, "", 12), ("Lô 28", 13.8, XANH, "", 12)], 26, 380, nhan=130)),
  "Ba ô phía trên: gộp mọi ô trên sân vào một ô. Càng vàng là bot ở chỗ đó càng lâu. Lô 26 dồn ở giữa ô; lô 28 dồn vào ba vạch, giữa ô còn một ít.", i_(VANG, "Chỗ bot hay ở", "v") + VACH)

# ================= 4. dung yen + lac.   cham/dung_yen.py (dong DUNG YEN + dong LAC), gop theo giay ca lo; Codex #67: 21,6 s lac, doi tia 4,66 s, quanh dich 1,21 s
LAM = "#6BB6F2"
hang = [("Lô 26", 4.9, 7.1, 14), ("Lô 27 (lái cũ)", 1.9, 12.8, 12), ("Trận tập 4, 23:11", 5.2, 2.8, 30), ("Trận tập 5, 00:16", 10.5, 6.7, 12), ("Trận tập 6, 01:57", 1.2, 6.0, 12), ("<b>LÔ 28, 02:01</b>", 2.4, 5.6, 30)]
chong = "".join('<div style="display:flex;align-items:center;margin-top:%dpx"><p style="width:250px;font-size:25px;line-height:1.2;flex:none">%s</p><div style="width:%.0fpx;height:36px;background:%s;flex:none;margin-right:2px"></div><div style="width:%.0fpx;height:36px;background:%s;border-radius:0 5px 5px 0;flex:none"></div><p style="font-size:29px;font-weight:700;margin-left:14px;line-height:1.2;white-space:nowrap">%s %% <span class="mo" style="font-size:22px;font-weight:500">%s + %s</span></p></div>' % (k, a, u * 25, CAM, v * 25, LAM, so(u + v), so(u), so(v)) for a, u, v, k in hang)
def lac_hinh():      # tran 020128, dot lac dai nhat: 2,48 s tu giay 38,02 (cham/dung_yen.py)
    g0, g1 = 38.02, 40.50; W = [z for z in max(R["020128"], key=len) if g0 <= z[1] <= g1]; z = San(11, 0, 3, 2, 110).nen(W[0][6], W[0][7], day=1.8); s0 = min(R["S020128"], key=lambda s: abs(s["gio"] - 39.2))
    z.tia(s0["tia"], .5); y0, y1 = min(q[3] for q in W) + 4, max(q[3] for q in W) + 4; x = W[0][2]; z.than(x, (y0 + y1) / 2, dac=.2, cham=False); X = z.X(x); z.L.append('<path d="M%.1f %.1fV%.1f" stroke="%s" stroke-width="6"/><path d="M%.1f %.1fl-11 15h22zM%.1f %.1fl-11 -15h22z" fill="%s"/>' % (X, z.Y(y0) + 6, z.Y(y1) - 6, VANG, X, z.Y(y0) - 8, X, z.Y(y1) + 8, VANG))
    w, h = 420, 213; px = lambda q: 14 + (q[1] - g0) / (g1 - g0) * (w - 28); py = lambda q: 34 + (q[3] + 4 - y0) / (y1 - y0) * 130; dao = 0; huong = 0; goc = W[0][3]
    for q in W:      # dem lan doi chieu, moi luot >= 2 px
        if huong >= 0 and q[3] > goc or huong <= 0 and q[3] < goc: huong = huong or (1 if q[3] > goc else -1); goc = q[3]
        elif abs(q[3] - goc) >= 2: dao += 1; huong = -huong or 1; goc = q[3]
    print("trang 4: lac bien do %.1f px, doi chieu %d lan" % (y1 - y0, dao))
    G = '<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" font-family="Be Vietnam Pro" style="display:block;border-radius:8px;flex:none"><rect width="%d" height="%d" fill="%s"/><path d="M%s" fill="none" stroke="%s" stroke-width="3" stroke-linejoin="round"/>%s%s%s</svg>' % (w, h, w, h, O, "L".join("%.1f %.1f" % (px(q), py(q)) for q in W), VANG, chu(14, 24, "lên", 18, "#C4CCDB"), chu(14, 200, "xuống", 18, "#C4CCDB"), chu(w - 14, 200, "2,5 giây →", 18, "#C4CCDB", 600, "end"))
    return z.svg(320), G, dao
l1, l2, dao = lac_hinh()
trang("Đứng yên + lắc: giảm gần nửa so với lô 27, nhưng chỉ bằng đầu đêm", '<div class="hai" style="gap:50px"><div style="width:960px"><h3>%% thời gian đứng yên và lắc tại chỗ</h3>%s<p style="margin-top:34px"><b class="vang">Nói thật, phần này chưa đạt điều bạn dặn.</b></p><p style="margin-top:6px">So với lô 27: 14,7 → 8,0 %%. So với đầu đêm (trận tập 4): vẫn 8,0 %%. Bot chỉ đổi “đứng” thành “nhích qua lại quãng ngắn”.</p></div><div class="loi" style="gap:14px"><h3>Lắc là thế này: trận 1, giây 38</h3><div style="display:flex;gap:16px">%s%s</div><p style="font-size:25px">Đổi chiều <b>%d lần</b> trong 2,5 giây, chỉ quanh quẩn trong nửa ô. Đây là lần lắc dài nhất của lô.</p><p style="font-size:25px">Codex đếm cả lô lắc 21,6 giây, chỉ khoảng 4,7 giây là đang đợi lửa. Phần lớn còn lại là lúc farm, múa, chờ: <b class="cam">lỗi cần sửa</b>.</p><p style="font-size:25px"><b>Đứng từ 0,3 giây trở lên: 6 lần.</b> Trận 1 giây 48,3 · 87,6 · 139,8. Trận 2 giây 140,0 · 141,3. Trận 3 giây 45,1.</p></div></div>' % (chong, l1, l2, dao),
  "Lắc = đổi chiều qua lại ba lượt liền trong khung nửa ô, mỗi lượt dưới 0,5 giây. Đứng yên = không nhích quá 1 px trong 0,08 giây. Tính từ lúc farm xong. Tập 4, 5, 6 là ba bản khác nhau của bộ lái mới; ở trên đường 73,4 / 69,6 / 65,9 %, đều dính 0. Tập 5 mạng không sạch.",
  i_(CAM, "Đứng yên", "v") + i_(LAM, "Lắc tại chỗ", "v") + i_(THUNG, "Thùng", "v") + i_(TUONG, "Tường", "v"))

# ================= 5. dung yen con lai: noi dung o trang5.py khi co bao cao mo
if os.path.exists(D + "/trang5.py"): exec(open(D + "/trang5.py").read())
else: trang("Sáu lần đứng còn lại nằm ở đâu: đang mổ", '<p style="margin-top:40px">Đang mổ.</p>')

# ================= 6. loi 25 px.   Ca that 20261224_001646 giay 148,45 (luat_25px.md muc 6); toa do doc tu ban ghi
S = R["S001646"]; ng = lambda s: next(n for n in s["nguoi"] if n[0]); k0 = min(S, key=lambda s: abs(s["gio"] - 149.0)); V = [(ng(s)[2], ng(s)[3] + 4, 1) for s in S if 148.33 <= s["gio"] <= 148.47]; bx, by, ty = 180, 420, 429.8
s = San(3, 9, 5, 4, 180); s.nen(k0["luoi"], day=2.2, mo=.5); q = s.q
s.them('<rect x="%.1f" y="%.1f" width="180" height="180" fill="%s" fill-opacity=".22"/>' % (s.X(160), s.Y(400), BOM)); s.bom(4, 10, True, "", .27)
s.them('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="none" stroke="%s" stroke-width="4" stroke-dasharray="12 8"/>' % (s.X(bx - 25), s.Y(by + 4 - 25), 50 * q, 50 * q, DO))
s.than(205, ty + 4)
s.them('<path d="M%.1f %.1fh-108" stroke="%s" stroke-width="13"/><path d="M%.1f %.1fl30 -24v48z" fill="%s"/>' % (s.X(205) + 218, s.Y(ty + 4) + 28, VANG, s.X(205) + 84, s.Y(ty + 4) + 28, VANG), chu(s.X(205) + 84, s.Y(ty + 4) + 84, "đang giữ phím TRÁI", 25, VANG, 700),
  chu(s.X(205) - 8, s.Y(ty + 4) - 122, "bị chặn ở đây 2,1 giây", 29, "#fff", 800), '<path d="M%.1f %.1fL%.1f %.1f" stroke="#fff" stroke-width="2.5"/>' % (s.X(205) + 40, s.Y(ty + 4) - 112, s.X(205) + 5, s.Y(ty + 4) - 12), chu(s.X(bx), s.Y(by + 4 - 25) - 14, "khung lõi", 24, "#FF9A90", 700, "middle"), chu(s.X(bx), s.Y(442) + 60, "bom mình vừa thả", 22, "#BFD7FF", 600, "middle"))
def nho(tx, kq, mau, mt, kieu):
    z = San(0, 0, 2, 1, 118); z.L.append('<rect width="236" height="118" fill="%s"/><path d="M118 0V118" stroke="%s"/><rect width="118" height="118" fill="%s" fill-opacity=".2"/>' % (O, KE, BOM)); z.bom(0, 0, True, "", .25); u = z.q
    z.them('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="none" stroke="%s" stroke-width="3" stroke-dasharray="8 6"/>' % (max(1.5, -5 * u), max(1.5, -5 * u), 45 * u - 1.5, 115, DO))
    m = {"trong": 38, "ngoai": 45, "luot": 48}[kieu]; z.than(m, 20 if kieu != "luot" else 24, cham=True)
    z.them({"trong": '<path d="M%.0f 34h-42" stroke="%s" stroke-width="8"/><path d="M%.0f 34l18 -14v28z" fill="%s"/>', "ngoai": '<path d="M%.0f 34h-30" stroke="%s" stroke-width="8"/><path d="M%.0f 34l18 -14v28z" fill="%s"/>', "luot": '<path d="M%.0f 64V24" stroke="%s" stroke-width="8"/><path d="M%.0f 6l-14 20h28z" fill="%s"/>'}[kieu] % ((m * u + 58, VANG, m * u + 2, VANG) if kieu == "ngoai" else (m * u - 6, VANG, m * u - 62, VANG) if kieu == "trong" else (m * u, VANG, m * u, VANG)))
    return '<div style="display:flex;gap:26px;align-items:center">%s<div><p style="font-weight:700" class="%s">%s</p><p style="font-size:25px" class="mo">%s</p></div></div>' % (z.svg(212), mau, kq, mt)
trang("Mới đo ra: đã ra khỏi quả bom vừa thả thì không quay vào lại được", '<div class="hai" style="gap:46px;margin-top:20px">%s<div class="loi" style="gap:20px"><p>Lâu nay mình vẫn nghĩ: thân còn chạm ô bom vừa thả thì đi hướng nào cũng được. <b class="vang">Không đúng.</b></p><p>Khung đỏ đứt cách tâm bom <b>hơn nửa ô một chút</b>. Chấm đỏ đã ra khỏi khung thì không vào lại được.</p>%s%s%s<p style="margin-top:2px">Hai người đo riêng: 17 / 17 và 27 / 27 lần bị chặn đều dừng đúng mốc này.</p><p>Đây là lý do chính trận tập 5 đứng yên 10,5 %%. <b class="xanh">Bot đã biết luật này</b> từ trận tập 6.</p></div></div>' % (
  s.svg(900), nho("", "Còn trong khung: đi đâu cũng được", "xanh", "Quay lại tâm bom vẫn được.", "trong"), nho("", "Đã ra khỏi khung: bị chặn", "do", "Giữ phím về phía bom là đứng im.", "ngoai"), nho("", "Lướt ngang bên ngoài khung: đi được", "xanh", "Miễn là không chen vào khung.", "luot")),
  "Hình lớn: trận tập 5 (00:16), giây 148,4 đến 150,5, vị trí thật. Khung lõi cách tâm bom 25 px mỗi phía, một ô là 40 px. Có 6 lần vẫn đi qua được dù chạm khung, chưa rõ vì sao.",
  i_("#fff", "Thân nhân vật", "v") + i_("#FF3B30", "Điểm game dùng để xếp ô", "t") + i_(VANG, "Phím đang giữ") + i_(DO, "Khung lõi", "k"))

# ================= 7. loi sua trong dem.   20261224_noi_ray_code_soi3.md (51, 52) + NOI_TIEP 24/12 02:05
loi = [("Đợi nhầm chỗ sắp cháy", "Phải đợi, bot dừng cách chỗ an toàn gần nửa ô, đúng chỗ tia sắp quét.", "Đã sửa, còn sót một lỗi nhỏ cùng chỗ (trang 10)."), ("Không biết luật lõi bom", "Giữ phím về quả bom vừa thả, đứng im tới 2,2 giây.", "Trang 6. Nay còn cấm hơi quá tay (trang 10)."), ("Lắc tại chỗ", "Hai phần của bot cãi nhau về phím, lắc tới 0,9 giây.", "Hết kiểu này, nhưng vẫn còn lắc vì lý do khác (trang 4)."), ("Báo “kẹt” oan", "Ở hàng dưới cùng của sân, bot tưởng hết đường nên đứng.", "Đã sửa chỗ này, nhưng còn đứng ở chỗ khác (trang 5)."), ("Đang chạy thoát mà bị giành lái", "Việc nối bom chen vào giữa lúc đang chạy.", "Giờ chạy thoát xong mới được nối."), ("Sát giờ vẫn cố vòng ra vạch", "Chạy thoát bị chậm vì phải bám đường.", "Giờ sát giờ thì được chạy thẳng.")]
trang("Sáu lỗi đã sửa trong đêm trước lô 28, vài chỗ còn sót", '<div style="display:grid;grid-template-columns:1fr 1fr;gap:24px 28px;margin-top:34px">%s</div>' % "".join('<div class="the" style="display:flex;gap:24px;min-height:232px"><p style="font-size:54px;font-weight:800;line-height:1;color:#6BB6F2;width:44px;flex:none">%d</p><div><h3>%s</h3><p style="margin-top:10px">%s</p><p class="mo" style="margin-top:6px;font-size:25px">%s</p></div></div>' % (k + 1, *z) for k, z in enumerate(loi)),
  "Lỗi 1 và 3 do người soi bắt trên bàn thử. Lỗi 2 thấy trong trận tập 5.")

# ================= 8. bang truoc / sau.   lo28_bang_diem.txt; lo 26, 27 = chay lai cham/bang_diem.py 24/12 02:1x
b = [("Thời gian trên đường nâng cao", "24,5 %", "45,3 %", "68,7 %", "xanh"), ("Thời gian đứng yên", "4,9 %", "1,9 %", "2,4 %", ""), ("Lắc tại chỗ", "7,1 %", "12,8 %", "5,6 %", ""), ("Dính bom / bị nhốt", "0 / 0", "0 / 0", "0 / 0", ""), ("Trận thắng", "0 / 4", "1 / 3", "1 / 3", ""), ("Máy chết, mỗi trận", "1,75", "2,67", "2,67", ""), ("Nhốt máy bằng bom mình, mỗi phút", "1,33", "1,84", "2,71", ""), ("Gốc múa đã nối", "21,8 % (61/280)", "22,6 % (40/177)", "17,0 % (32/188)", "cam")]
mon = [("Đinh", "12 · 11 · 0 · 1", "9 · 9 · 0 · 0", "9 · 8 · 0 · 1", ""), ("Phi tiêu", "1 · 0 · 1 · 0", "0 · 0 · 0 · 0", "0 · 0 · 0 · 0", ""), ("Bóng điều khiển", "12 · 1 · 3 · 8", "9 · 0 · 3 · 6", "9 · 0 · 4 · 5", "cam")]
dg = lambda z: '<tr><td>%s</td><td>%s</td><td>%s</td><td><b class="%s">%s</b></td></tr>' % (z[0], z[1], z[2], z[4], z[3])
trang("Trước và sau: đi đúng đường hơn nhiều, nối bom ít hơn, món vẫn vậy", '<table class="gon" style="margin-top:14px;table-layout:fixed"><tr><th style="width:40%%"></th><th>Lô 26 (4 trận)</th><th>Lô 27 (3 trận)</th><th>Lô 28 (3 trận)</th></tr>%s<tr><td style="padding-top:26px;color:#FFD54A;font-weight:700" colspan="4">Từng món: dùng · trúng · gặp khiên · hụt</td></tr>%s</table>' % ("".join(map(dg, b)), "".join(map(dg, mon))),
  "Ba trận còn ít: thắng, nhốt máy, nối bom mới chỉ thấy chiều hướng. Phi tiêu có mang theo ở cả ba trận lô 28 nhưng bot không ném lần nào. Món và nối bom để lại, đợi bạn dạy.")

# ================= 9, 10. con vuong.   lo28_bang_diem.txt, lo28.log, 20261224_lo28_dung_yen.md muc 3; 20261224_noi_ray_code_soi4_codex.md #60 #61 #62 #68 + phan quyet; NOI_TIEP 24/12 03:15 (ban bu)
dong = lambda ds, cam, pad: '<div style="margin-top:26px">%s</div>' % "".join('<div style="display:flex;gap:40px;padding:%dpx 0;border-bottom:1px solid #313A4C;align-items:baseline"><h3 style="width:520px;flex:none"%s>%s</h3><p style="flex:1">%s</p></div>' % (pad, ' class="cam"' if k in cam else "", a, c) for k, (a, c) in enumerate(ds))
trang("Còn vướng về cách chơi: nối bom và Bóng điều khiển", dong([("Nối bom tụt", "Gốc múa nối được 22,6 → 17,0 %. Phần nối trên đường nâng cao chưa làm, đợi bạn dạy."), ("Bóng điều khiển không trúng", "9 lần dùng, 0 trúng: 4 lần gặp khiên, 5 lần hụt. Lô 27 cũng 0 / 9."), ("Lúc đợi vẫn còn ở giữa ô", "Ba trận: 15 / 24 / 9 % thời gian đợi. Trên vạch: 68 / 57 / 74 %. Bạn đã dặn đợi thì ở trên vạch."), ("Bot nghĩ chậm hơn một chút", "Từ lúc đọc game tới lúc bấm phím, 100 nhịp có 1 nhịp quá 11 phần nghìn giây. Lô 27: khoảng 9 đến 10."), ("Thả quả nối lúc còn ít đường lui", "Một cảnh trên bàn thử, khi có máy sát bên. Trong trận thật chưa kiểm riêng.")], (0, 1), 26),
  "Số lúc đợi: tính bằng cách cho bot chạy lại ba trận lô 28 đã ghi; phần còn lại là đang băng ngang. “Bàn thử”: chạy lại cảnh của trận đã ghi, không vào game.")
trang("Còn vướng về an toàn: không dính, nhưng còn 3 lỗi phải sửa", dong([("Không dính, có lúc nhờ Khiên", "Bot bật Khiên tay <b>5 lần</b> (3 có ích, 2 phí); lô 27: 2 lần. Có lúc thân nằm trong lửa khi Khiên đang bật. Trận 2 giây 99,6: lối thoát chỉ dư dưới 0,1 giây rồi bật Khiên."), ("Bot tự báo hết đường", "4 lần, đều ở trận 2. Lô 27: 1 lần. Tức lô 28 phải cứu nhiều hơn lô 27."),
  ("Codex kiểm chéo: 3 lỗi an toàn", "Chưa lỗi nào gây dính trong lô.<br><b>1.</b> Lửa đã đổi mà bot còn nhớ quãng lùi cũ thêm 0,03 giây.<br><b>2.</b> Có lúc vẽ lối thoát xuyên qua quả bom vừa thả, lối này không đi được: 1 / 4 / 3 lần trong ba trận.<br><b>3.</b> Cấm nhầm phím khi còn sát quả bom vừa thả, có thể làm bot đứng trong lửa."),
  ("Codex kết luận", "Giữ bản lô 28 làm nền, <b>sửa ba lỗi này trước khi dạy nối</b>. Bản sửa đang chuẩn bị ở chỗ riêng: chưa ghép, chưa đánh, chờ bạn."),
  ("Kiểm an toàn làm muộn", "Bộ bàn thử ngẫu nhiên của bộ lái mới <b>không chạy</b> trước khi đánh (lỗi kỹ thuật, báo muộn). Chạy bù sau lô: bảy bàn đều không dính khi bot báo còn lối. Lộ thêm một lỗi, đã có bản sửa, chưa ghép.")], (0, 2, 4), 17),
  "Dính = mất khiên tự động hoặc bị nhốt. Ba lần Khiên lúc đánh: trận 1 giây 52,9; trận 2 giây 99,7; trận 3 giây 171,8.")

# ================= 10. cau hoi
def h2(kieu):
    w, h = 400, 128; y = 74; L = ['<rect width="%d" height="%d" rx="8" fill="#1A1F2B"/><path d="M20 %dH380" stroke="%s" stroke-width="3"/><path d="M70 22V118M330 22V118" stroke="%s" stroke-width="3"/>' % (w, h, y, NGANG, DOC)]
    L += ['<circle cx="70" cy="%d" r="8" fill="#E8ECF4"/><circle cx="330" cy="%d" r="8" fill="#E8ECF4"/>' % (y, y)]
    if kieu == "a": L.append('<path d="M120 66H322V84H100" fill="none" stroke="%s" stroke-width="6" stroke-linejoin="round"/><path d="M84 84l20 -11v22z" fill="%s"/>' % (XANH, XANH))
    else: L.append('<path d="M120 66H214V84H100" fill="none" stroke="%s" stroke-width="6" stroke-linejoin="round"/><path d="M84 84l20 -11v22z" fill="%s"/>' % (CAM, CAM))
    L.append('<path d="M210 30V56" stroke="%s" stroke-width="3" stroke-dasharray="5 4"/>' % VANG + chu(210, 24, "đích đổi ở đây", 17, VANG, 600, "middle") + chu(322, 114, "giao điểm", 16, "#A9B3C6", 600, "end") + chu(34, 58, "đích", 17, "#fff", 700, "middle"))
    return '<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d" font-family="Be Vietnam Pro" style="display:block">%s</svg>' % (w - 10, round(h * (w - 10) / w), w, h, "".join(L))
c1 = '<div class="cau"><h3><span class="vang">Câu 1.</span> Phần đi trên đường, không đứng yên của lô 28?</h3>%s%s%s</div>' % (lc("A.", "Đạt, nếu xem trận thấy ổn. Chuyển sang dạy nối bom."), lc("B (đề xuất).", "Chưa đạt, còn đứng + lắc 8 %. Sửa tiếp phần đi (bản sửa đang chuẩn bị, cần một trận tập)."), lc("C.", "Cần xem thêm trận trực tiếp rồi mới nói."))
c2 = '<div class="cau"><h3><span class="vang">Câu 2.</span> Đang chạy giữa đoạn mà đích đổi thì sao?</h3><div style="display:flex;gap:18px"><div style="flex:1;display:flex;flex-direction:column;gap:10px">%s%s</div><div style="flex:1;display:flex;flex-direction:column;gap:10px">%s%s</div></div></div>' % (h2("a"), lc("A (đề xuất).", "Giữ như đã chốt: tới giao điểm rồi mới quay."), h2("b"), lc("B.", "Quay đầu ngay. Bàn thử: tới đích nhanh hơn 16 %, chưa thử trận thật."))
def nho3(z): z.them(chu(z.X(580), z.Y(100) - 6, "ô trống", 30, XANH, 700, "middle"), chu(z.X(540), z.Y(60) + 11, "tường", 30, "#fff", 700, "middle"), chu(z.X(540), z.Y(140) + 11, "lửa", 30, "#fff", 700, "middle"))
c3 = '<div class="cau"><h3><span class="vang">Câu 3.</span> Vạch đang đứng bị cụt hai đầu (tường trên, lửa dưới), ô bên cạnh còn trống. Phải chờ lửa tắt thì làm gì?</h3><div style="display:flex;gap:24px;align-items:center">%s<div style="flex:1;display:flex;flex-direction:column;gap:12px">%s%s%s</div></div></div>' % (canh(R, "020128", 48.6, (12, 1, 3, 3), 300, truoc=0, them=nho3), lc("A (đề xuất).", "Băng qua giữa ô sang ô trống rồi đi qua lại ở đó. Chỉ riêng ca này được qua giữa ô."), lc("B.", "Đứng yên trên vạch tới khi lửa tắt, như lô 28."), lc("C.", "Đi qua lại trên vạch dưới của ô. Không vào giữa ô, nhưng sát hàng cháy hơn mức an toàn bot đang giữ."))
c4 = '<div class="cau"><h3><span class="vang">Câu 4.</span> Sao lưu lên GitHub và iCloud?</h3>%s%s</div>' % (lc("A.", "Đã xem xong, cho đẩy lên."), lc("B.", "Chưa, đợi tôi báo dừng."))
trang("Bốn câu cần bạn chọn", '<div style="display:flex;gap:22px;margin-top:18px"><div style="flex:1;display:flex">%s</div><div style="flex:1;display:flex">%s</div></div><div style="display:flex;gap:22px;margin-top:20px"><div style="flex:1.75;display:flex">%s</div><div style="flex:1;display:flex">%s</div></div>' % (c1, c2, c3, c4), "Bot đã dừng đánh, đợi bạn. Câu 3: hình là trận 1, giây 48. Ở đây hai điều bạn dặn chọi nhau (“không đứng yên” và “không vào giữa ô”) nên phải hỏi. Cách A đã viết sẵn, đang tắt.")
assert len(T) == TONG, len(T)
open(sys.argv[2], "w").write("<!doctype html><html lang=vi><meta charset=utf-8><title>Kết quả lô 28</title><style>" + CSS + "</style><body>" + "\n".join(T) + "</body></html>"); print("trang", len(T))
