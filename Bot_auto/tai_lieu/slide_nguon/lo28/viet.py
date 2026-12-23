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
.cau{background:#262C3A;border-radius:14px;padding:26px 28px;display:flex;flex-direction:column;gap:14px}.cau h3{font-size:30px;line-height:1.28}.lc{background:#FFF1D9;color:#1E2431;border-radius:10px;padding:9px 18px}.lc p{font-size:26px;line-height:1.32}.lc b{font-weight:800}"""
i_ = lambda mau, chu_, k="": '<span><i class="%s" style="background:%s"></i>%s</span>' % (k, mau, chu_)
T = []; TONG = int(os.environ.get("TONG", "10"))
def trang(td, than, chan="", cg=""): T.append('<section><h2>%s</h2>%s<div class="day">%s%s</div><div class="tr">%d / %d</div></section>' % (td, than, '<div class="cg" style="margin-bottom:6px">%s</div>' % cg if cg else "", '<p class="nho">%s</p>' % chan if chan else "", len(T) + 1, TONG))
lc = lambda k, c: '<div class="lc"><p><b>%s</b> %s</p></div>' % (k, c)
VACH = i_(DOC, "Đường trái, phải", "k") + i_(NGANG, "Đường dưới", "k"); XC = i_(XANH, "Đang trên đường nâng cao") + i_(CAM, "Ngoài đường")

# ================= 1. ket luan.   Nguon: lo28_thuoc.txt (68,7), 20261224_lo28_dung_yen.md (gop 9,0 / 381 s = 2,4), cham/dung_yen.py (lo 27: 1,9), lo28_bang_diem.txt
the = lambda nhan, mau, so_, ten, duoi: '<div class="the" style="flex:1;padding:32px 34px"><p style="font-size:24px;font-weight:700" class="%s">%s</p><p style="font-size:92px;font-weight:800;line-height:1.15;margin-top:6px">%s</p><p style="font-size:29px;font-weight:600">%s</p><p class="mo" style="font-size:25px;margin-top:12px">%s</p></div>' % (mau, nhan, so_, ten, duoi)
trang("Lô 28: đi đúng đường nâng cao, không dính. Đứng yên còn 2,4 %, chưa hết",
  '<div style="display:flex;gap:30px;margin-top:34px">%s%s%s</div><div class="to" style="display:flex;gap:44px;margin-top:52px"><div style="flex:1"><h3>Báo kèm, chưa sửa trong lô này</h3><p style="margin-top:12px">Thắng <b>1 / 3</b>, <b>8 máy chết</b>: bằng lô 27.</p><p>Nối bom <b class="cam">tụt</b>: gốc múa nối được 22,6 → 17,0 %%.</p><p>Bóng điều khiển: 9 lần dùng, <b class="cam">0 trúng</b>.</p></div><div style="flex:1"><h3>Trong slide này</h3><p style="margin-top:12px"><b class="vang">Trang 6</b> là điều mới đo ra, khác cách mình đang nghĩ: ra khỏi quả bom vừa thả thì không quay vào lại được.</p><p style="margin-top:8px"><b class="vang">Trang 9</b>: còn vướng, có phần kiểm an toàn chưa chạy đủ.</p><p style="margin-top:8px"><b class="vang">Trang 10</b> có 4 câu cần bạn chọn.</p></div></div>' % (
  the("ĐẠT · bạn nhắm 60 đến 75 %", "xanh", "68,7 %", "thời gian ở trên đường nâng cao", "Lô 27: 45,3 % · Lô 26: 24,5 %"), the("CHƯA HẾT · bạn muốn không đứng yên", "cam", "2,4 %", "thời gian đứng yên", "Ngang lô 27 (1,9 %). Còn 6 lần đứng từ 0,3 giây trở lên"), the("ĐẠT", "xanh", "0", "lần dính bom", "Bị nhốt 0, mất khiên 0. Có một lần suýt dính (trang 9)")),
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

# ================= 4. dung yen.   cham/dung_yen.py; sau dot tu de bai (chay lai khop)
dd = [("020128", "Trận 1", 48.31, .73), ("020128", "Trận 1", 87.64, .33), ("020128", "Trận 1", 139.78, .36), ("020441", "Trận 2", 139.95, 1.32), ("020441", "Trận 2", 141.33, .96), ("020722", "Trận 3", 45.05, .76)]
print("trang 4: tong 6 dot %.2f s" % sum(z[3] for z in dd))
trang("Đứng yên giảm mạnh so với đầu đêm, nhưng chưa ít hơn lô 27", '<div class="hai" style="gap:64px"><div style="width:930px"><h3>%% thời gian đứng yên</h3>%s</div><div class="loi" style="gap:14px"><h3>Sáu lần đứng từ 0,3 giây trở lên</h3><table><tr><th>Trận</th><th>Giây thứ</th><th>Đứng bao lâu</th></tr>%s</table><p style="margin-top:14px">Lần dài nhất ở cuối trận 2: giây 140 đến 142, hai lần liền nhau.</p><p><b class="vang">Nói thật:</b> bộ lái cũ ở lô 27 đã đứng ít sẵn (1,9 %%). Bộ lái mới đi đúng đường hơn, nhưng chưa đứng ít hơn.</p></div></div>' % (
  cot_ngang([("Lô 26", 4.9, XAM, "", 18), ("Lô 27 (lái cũ)", 1.9, XAM, "", 14), ("Trận tập 4, 23:11", 5.2, "#C98545", "", 34), ("Trận tập 5, 00:16", 10.5, "#C98545", "", 14), ("Trận tập 6, 01:57", 1.2, "#C98545", "", 14), ("Lô 28, 02:01", 2.4, XANH, "", 34)], 10.5, 520, 38, nhan=260),
  "".join('<tr><td%s>%s</td><td>%s</td><td><b>%s giây</b></td></tr>' % (' ', b, so(g + 1e-6, 1), so(v, 2)) for a, b, g, v in dd)),
  "Đứng yên = không nhích quá 1 px trong 0,08 giây, tính từ lúc farm xong. Ba trận tập là ba bản khác nhau của bộ lái mới, sửa dần trong đêm; tập 4, 5, 6 ở trên đường 73,4 / 69,6 / 65,9 %, cả ba dính 0. Trận tập 5 mạng không sạch.",
  i_(XAM, "Lô cũ", "v") + i_("#C98545", "Trận tập trong đêm", "v") + i_(XANH, "Lô 28", "v"))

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
loi = [("Đợi nhầm chỗ sắp cháy", "Phải đợi, bot dừng cách chỗ an toàn gần nửa ô, đúng chỗ tia sắp quét.", "Người soi tìm ra trên bàn thử, sửa trước lô."), ("Không biết luật lõi bom", "Giữ phím về quả bom vừa thả, đứng im tới 2,2 giây.", "Trang 6."), ("Lắc tại chỗ", "Hai phần của bot cãi nhau về phím, lắc tới 0,9 giây.", "Lắc cũng là đứng yên."), ("Báo “kẹt” oan", "Ở hàng dưới cùng của sân, bot tưởng hết đường nên đứng.", "Đã sửa chỗ này, nhưng còn kiểu báo kẹt oan khác (trang 5)."), ("Đang chạy thoát mà bị giành lái", "Việc nối bom chen vào giữa lúc đang chạy.", "Giờ chạy thoát xong mới được nối."), ("Sát giờ vẫn cố vòng ra vạch", "Chạy thoát bị chậm vì phải bám đường.", "Giờ sát giờ thì được chạy thẳng.")]
trang("Sáu lỗi tìm ra và đã sửa trong đêm, trước khi đánh lô 28", '<div style="display:grid;grid-template-columns:1fr 1fr;gap:24px 28px;margin-top:34px">%s</div>' % "".join('<div class="the" style="display:flex;gap:24px;min-height:232px"><p style="font-size:54px;font-weight:800;line-height:1;color:#6BB6F2;width:44px;flex:none">%d</p><div><h3>%s</h3><p style="margin-top:10px">%s</p><p class="mo" style="margin-top:6px;font-size:25px">%s</p></div></div>' % (k + 1, *z) for k, z in enumerate(loi)),
  "Lỗi 1 và 3 do người soi bắt trên bàn thử. Lỗi 2 thấy trong trận tập 5.")

# ================= 8. bang truoc / sau.   lo28_bang_diem.txt; lo 26, 27 = chay lai cham/bang_diem.py 24/12 02:1x
b = [("Thời gian trên đường nâng cao", "24,5 %", "45,3 %", "68,7 %", "xanh"), ("Thời gian đứng yên", "4,9 %", "1,9 %", "2,4 %", ""), ("Dính bom / bị nhốt", "0 / 0", "0 / 0", "0 / 0", ""), ("Trận thắng", "0 / 4", "1 / 3", "1 / 3", ""), ("Máy chết, mỗi trận", "1,75", "2,67", "2,67", ""), ("Nhốt máy bằng bom mình, mỗi phút", "1,33", "1,84", "2,71", ""), ("Gốc múa đã nối", "21,8 % (61/280)", "22,6 % (40/177)", "17,0 % (32/188)", "cam")]
mon = [("Đinh", "12 · 11 · 0 · 1", "9 · 9 · 0 · 0", "9 · 8 · 0 · 1", ""), ("Phi tiêu", "1 · 0 · 1 · 0", "0 · 0 · 0 · 0", "0 · 0 · 0 · 0", ""), ("Bóng điều khiển", "12 · 1 · 3 · 8", "9 · 0 · 3 · 6", "9 · 0 · 4 · 5", "cam")]
dg = lambda z: '<tr><td>%s</td><td>%s</td><td>%s</td><td><b class="%s">%s</b></td></tr>' % (z[0], z[1], z[2], z[4], z[3])
trang("Trước và sau: đi đúng đường hơn nhiều, nối bom ít hơn, món vẫn vậy", '<table style="margin-top:20px;table-layout:fixed"><tr><th style="width:40%%"></th><th>Lô 26 (4 trận)</th><th>Lô 27 (3 trận)</th><th>Lô 28 (3 trận)</th></tr>%s<tr><td style="padding-top:26px;color:#FFD54A;font-weight:700" colspan="4">Từng món: dùng · trúng · gặp khiên · hụt</td></tr>%s</table>' % ("".join(map(dg, b)), "".join(map(dg, mon))),
  "Ba trận còn ít: thắng, nhốt máy, nối bom mới chỉ thấy chiều hướng. Phi tiêu có mang theo ở cả ba trận lô 28 nhưng bot không ném lần nào. Món và nối bom để lại, đợi bạn dạy.")

# ================= 9. con vuong
vg = [("Nối bom tụt", "Gốc múa nối được 22,6 → 17,0 %. Phần nối trên đường nâng cao chưa làm, đợi bạn dạy."), ("Bóng điều khiển không trúng", "9 lần dùng, 0 trúng: 4 lần gặp khiên, 5 lần hụt. Lô 27 cũng 0 / 9."), ("Một lần suýt dính", "Trận 2, giây 99,6: múa sát quả bom sắp nổ, lối thoát chỉ dư dưới 0,1 giây. Bot đã bật khiên, không dính."), ("Lúc đợi vẫn còn ở giữa ô", "Ba trận: 15 / 24 / 9 % thời gian đợi. Trên vạch: 68 / 57 / 74 %. Bạn đã dặn đợi thì ở trên vạch. Xem câu 3."), ("Bot nghĩ chậm hơn một chút", "Từ lúc đọc game tới lúc bấm phím, 100 nhịp có 1 nhịp quá 11 phần nghìn giây. Lô 27: khoảng 9 đến 10."), ("Thả quả nối lúc còn ít đường lui", "Một cảnh trên bàn thử, khi có máy sát bên. Trong trận thật chưa kiểm riêng."), ("Kiểm an toàn chưa đủ", "Bộ bàn thử ngẫu nhiên của bộ lái mới <b>chưa chạy</b> trước khi đánh lô 28 (lỗi kỹ thuật, báo muộn): đang chạy bù. Lúc đánh mới qua 187 cảnh trận thật và trận tập 6, đều dính 0. Codex cũng chưa kiểm chéo.")]
trang("Còn vướng: nối bom, món, và kiểm an toàn chưa đủ", '<div style="margin-top:30px">%s</div>' % "".join('<div style="display:flex;gap:40px;padding:15px 0;border-bottom:1px solid #313A4C;align-items:baseline"><h3 style="width:560px;flex:none"%s>%s</h3><p style="flex:1">%s</p></div>' % (' class="cam"' if k in (0, 1, 6) else "", a, c) for k, (a, c) in enumerate(vg)), "Số lúc đợi: tính bằng cách cho bot chạy lại ba trận lô 28 đã ghi; phần còn lại là đang băng ngang. “Bàn thử”: chạy lại cảnh của trận đã ghi, không vào game.")

# ================= 10. cau hoi
def h2(kieu):
    w, h = 400, 128; y = 74; L = ['<rect width="%d" height="%d" rx="8" fill="#1A1F2B"/><path d="M20 %dH380" stroke="%s" stroke-width="3"/><path d="M70 22V118M330 22V118" stroke="%s" stroke-width="3"/>' % (w, h, y, NGANG, DOC)]
    L += ['<circle cx="70" cy="%d" r="8" fill="#E8ECF4"/><circle cx="330" cy="%d" r="8" fill="#E8ECF4"/>' % (y, y)]
    if kieu == "a": L.append('<path d="M120 66H322V84H100" fill="none" stroke="%s" stroke-width="6" stroke-linejoin="round"/><path d="M84 84l20 -11v22z" fill="%s"/>' % (XANH, XANH))
    else: L.append('<path d="M120 66H214V84H100" fill="none" stroke="%s" stroke-width="6" stroke-linejoin="round"/><path d="M84 84l20 -11v22z" fill="%s"/>' % (CAM, CAM))
    L.append('<path d="M210 30V56" stroke="%s" stroke-width="3" stroke-dasharray="5 4"/>' % VANG + chu(210, 24, "đích đổi ở đây", 17, VANG, 600, "middle") + chu(322, 114, "giao điểm", 16, "#A9B3C6", 600, "end") + chu(34, 58, "đích", 17, "#fff", 700, "middle"))
    return '<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d" font-family="Be Vietnam Pro" style="display:block">%s</svg>' % (w - 10, round(h * (w - 10) / w), w, h, "".join(L))
c1 = '<div class="cau"><h3><span class="vang">Câu 1.</span> Phần đi trên đường và không đứng yên của lô 28?</h3>%s%s%s</div>' % (lc("A (đề xuất).", "Đạt, nếu xem trận thấy ổn. Chuyển sang dạy nối bom."), lc("B.", "Chưa đạt, còn đứng hoặc lắc. Sửa tiếp phần đi (trang 5)."), lc("C.", "Cần xem thêm trận trực tiếp rồi mới nói."))
c2 = '<div class="cau"><h3><span class="vang">Câu 2.</span> Đang chạy giữa đoạn mà đích đổi thì sao?</h3><div style="display:flex;gap:18px"><div style="flex:1;display:flex;flex-direction:column;gap:10px">%s%s</div><div style="flex:1;display:flex;flex-direction:column;gap:10px">%s%s</div></div></div>' % (h2("a"), lc("A (đề xuất).", "Giữ như đã chốt: tới giao điểm rồi mới quay."), h2("b"), lc("B.", "Quay đầu ngay. Bàn thử: tới đích nhanh hơn 16 %, chưa thử trận thật."))
def h3():
    P = 96; z = San(0, 0, 3, 2, P); z.L.append('<rect width="%d" height="%d" fill="%s"/><path d="M%d 0V%dM%d 0V%dM0 %dH%d" stroke="%s" stroke-width="2"/>' % (3 * P, 2 * P, O, P, 2 * P, 2 * P, 2 * P, P, 3 * P, KE)); z.tia([1], .6); z.bom(0, 1, False, "", .27); z.L.append('<rect x="%d" y="%d" width="%d" height="%d" rx="5" fill="%s"/>' % (2 * P + 3, P + 3, P - 6, P - 6, TUONG)); z.than(60, 58, cham=False)
    z.L.append(chu(1.5 * P, 40, "đang cháy", 17, "#FFD9D4", 700, "middle") + '<path d="M%.0f %.0fV%.0f" stroke="%s" stroke-width="5"/><path d="M%.0f %.0fl-9 13h18zM%.0f %.0fl-9 -13h18z" fill="%s"/>' % (1.5 * P, P + 18, 2 * P - 16, VANG, 1.5 * P, P + 8, 1.5 * P, 2 * P - 6, VANG)); return z.svg(264)
c3 = '<div class="cau"><h3><span class="vang">Câu 3.</span> Buộc phải đợi mà không ra được vạch nào (bị chặn, hoặc ra rồi không kịp chạy tiếp)?</h3><div style="display:flex;gap:20px;align-items:center"><div style="flex:1;display:flex;flex-direction:column;gap:12px">%s%s%s</div>%s</div></div>' % (lc("A (đề xuất).", "Được ở giữa ô, vẫn phải di chuyển."), lc("B.", "Phải tìm vạch khác, dù xa hơn."), lc("C.", "Riêng chỗ này cho đứng yên."), h3())
c4 = '<div class="cau"><h3><span class="vang">Câu 4.</span> Sao lưu lên GitHub và iCloud?</h3>%s%s</div>' % (lc("A.", "Đã xem xong, cho đẩy lên."), lc("B.", "Chưa, đợi tôi báo dừng."))
trang("Bốn câu cần bạn chọn", '<div style="display:grid;grid-template-columns:1fr 1fr;gap:24px 26px;margin-top:24px">%s</div>' % (c1 + c2 + c3 + c4), "Bot đã dừng đánh, đợi bạn. Câu 3 A là nới điều bạn dặn tối qua (“đợi thì đi trên vạch, không vào giữa ô”), nên phải hỏi lại.")
assert len(T) == TONG, len(T)
open(sys.argv[2], "w").write("<!doctype html><html lang=vi><meta charset=utf-8><title>Kết quả lô 28</title><style>" + CSS + "</style><body>" + "\n".join(T) + "</body></html>"); print("trang", len(T))
