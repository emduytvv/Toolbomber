"""MOT trang hoi: doan vach con di duoc rat ngan thi lam gi. PY hoi_vach_ngan.py LAN.pkl RA.html    (LAN.pkl: lay_mot.py ... 081804)
Canh that: 20261224_081804, giay 144,6 -> 145,66: ray_lan o 146 (144,89 -> 145,06, x 445,8 .. 470,9), roi nhich doc vach x = 482 (145,1 -> 145,66)."""
import sys, os, pickle
sys.dont_write_bytecode = True
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
from hinh import *
t = open(D + "/viet.py").read(); a = t.index("F = \"/Users"); b = t.index("i_ = lambda"); import base64; exec(t[a:b])      # chi lay font + CSS
i_ = lambda mau, c, k="": '<span><i class="%s" style="background:%s"></i>%s</span>' % (k, mau, c)
R = pickle.load(open(sys.argv[1], "rb")); S = R["S081804"]; V = max(R["081804"], key=len); s0 = min(S, key=lambda s: abs(s["gio"] - 145.20)); bom = {b[2] * 15 + b[1] for b in s0["bom"]}
W = lambda g0, g1: [(z[2], z[3] + 4, 1) for z in V if g0 <= z[1] <= g1]
truoc, mA, mB = W(144.55, 144.735), W(144.73, 145.075), W(145.10, 145.66); xa, xb = min(p[0] for p in mA), max(p[0] for p in mA); ya, yb = min(p[1] for p in mB), max(p[1] for p in mB)
print("giay canh %.2f | A: x %.1f..%.1f = %.1f px | B: y %.1f..%.1f = %.1f px, x %s" % (s0["gio"], xa, xb, xb - xa, ya, yb, yb - ya, sorted({p[0] for p in mB}))); print("tia", s0["tia"])
def ten(x0, y0, x1, y1, mau, d, k):      # mui ten hai dau, toa do hinh
    ng = abs(x1 - x0) > abs(y1 - y0)
    p = (x0 + k, y0, x1 - k, y1) if ng else (x0, y0 + k, x1, y1 - k); L = '<path d="M%.1f %.1fL%.1f %.1f" stroke="%s" stroke-width="%d"/>' % (*p, mau, d)
    for x, y, h in ((x0, y0, -1), (x1, y1, 1)): L += ('<path d="M%.1f %.1fl%.1f %.1fv%.1fz" fill="%s"/>' % (x, y, -h * k * 1.2, -k, 2 * k, mau)) if ng else ('<path d="M%.1f %.1fl%.1f %.1fh%.1fz" fill="%s"/>' % (x, y, -k, -h * k * 1.2, 2 * k, mau))
    return L
def nen(k, P):
    z = San(*k, P).nen(s0["luoi"], bom, day=2.4, mo=.75); z.tia(s0["tia"], .55)
    for _, c, r, minh, hien in s0["bom"]:
        if k[0] <= c < k[0] + k[2] and k[1] <= r < k[1] + k[3]: z.bom(c, r, minh, so(max(2.975 - (s0["gio"] - hien), 0), 1), .27)
    return z
z = nen((9, 7, 5, 5), 156); z.vet(truoc, 5, "#C4CCDB"); z.vet(mA, 9, CAM); z.vet(mB, 9, XANH); z.than(mB[-1][0], mB[-1][1], dac=.22, cham=False)
z.them(chu(z.X(420), z.Y(341) + 8, "lửa", 30, "#FFD9D4", 700, "middle"), chu(z.X(460), z.Y(341) + 8, "lửa", 30, "#FFD9D4", 700, "middle"), chu(z.X(460), z.Y(421) + 8, "lửa", 30, "#FFD9D4", 700, "middle"), chu(z.X(500), z.Y(421) + 8, "lửa", 30, "#FFD9D4", 700, "middle"),
  chu(z.X(449), z.Y(374), "1", 40, CAM, 800, "middle"), chu(z.X(490), z.Y(374), "2", 40, XANH, 800, "middle"))
def nho(kieu):
    q = nen((10, 8, 4, 3), 118); x = 477; q.than(x, 374, dac=.3, cham=False)
    if kieu == "A": q.them(ten(q.X(443), q.Y(374), q.X(477), q.Y(374), CAM, 11, 15))
    else: q.them(ten(q.X(477), q.Y(367), q.X(477), q.Y(381), XANH, 9, 11))
    return q.svg(380)
the = lambda k, mau, td, duoc, mat, kieu: '<div class="the" style="padding:22px 26px;display:flex;gap:26px;align-items:center">%s<div><h3 style="font-size:32px" class="%s">Cách %s</h3><p style="font-size:27px;margin-top:4px">%s</p><p style="font-size:25px;margin-top:12px"><b class="xanh">Được:</b> %s</p><p style="font-size:25px;margin-top:4px"><b class="do">Mất:</b> %s</p></div></div>' % (nho(kieu), mau, k, td, duoc, mat)
H = '''<section><h2>Đoạn vạch còn đi được quá ngắn thì chờ lửa tắt kiểu nào?</h2>
<p style="margin-top:10px">Bạn dặn: phải chờ thì đi qua lại trên vạch, không đứng yên, không vào giữa ô.<br>Ở đây lửa chặn cả trên lẫn dưới, trên vạch chỉ còn nhích được vài bước, chưa tới nửa ô.</p>
<div style="display:flex;gap:40px;margin-top:18px"><div style="width:670px;flex:none">%s<p style="font-size:25px;margin-top:12px">Trong đúng cảnh này bot làm <b>cả hai</b>: <b class="cam">1</b> đi qua lại ngang ô, rồi <b class="xanh">2</b> nhích lên xuống trên vạch.</p></div>
<div style="flex:1;min-width:0;display:flex;flex-direction:column;gap:20px">%s%s<p style="font-size:46px;font-weight:800;margin-top:10px" class="vang">Bạn chọn A hay B?</p></div></div>
<div class="day"><div class="cg" style="margin-bottom:6px">%s</div><p class="nho" style="padding-right:0">Ca kẹt cứng (không nhích được) bạn đã chọn băng qua giữa ô; câu này chỉ hỏi ca còn nhích được vài bước. Hình trái: trận tập sáng nay (08:18), giây 144,6 đến 145,7.</p></div></section>''' % (z.svg(670),
  the("A", "cam", "Rời vạch, đi qua lại ngang qua giữa ô. Bản lô 29 đang làm thế này.", "đi được dài hơn, đỡ giống lắc.", "có lúc ở giữa ô.", "A") , the("B", "xanh", "Ở lại trên vạch, nhích lên xuống.", "không rời vạch.", "trông như lắc tại chỗ.", "B"),
  i_("#fff", "Thân bot", "v") + i_("#C4CCDB", "Vệt trước đó") + i_(TIA, "Đang cháy", "v") + i_(BOMD, "Bom máy (giây còn lại)", "t") + i_(DOC, "Vạch trái, phải", "k") + i_(NGANG, "Vạch dưới", "k"))
open(sys.argv[2], "w").write("<!doctype html><html lang=vi><meta charset=utf-8><title>Vạch ngắn</title><style>" + CSS + "</style><body>" + H + "</body></html>")
