"""LUAT VA VAT: 2 hinh cho nguoi dung -> tai_lieu/di_ray/luat_va_vat_1.png (vet that), luat_va_vat_2.png (luat cho 3 duong). Chi doc ban ghi.  PY va_ve.py THU_MUC_TAM
   Quy uoc ve: SO_DO muc L (diem xep o (x, y + 4), moi o 3 vach). O vang net dut = khung va vat 40 x 40 quanh (x, y); do = phan de len o chan."""
import sys, os, glob, base64, subprocess
sys.dont_write_bytecode = True
import ve_slide as v
from ve_slide import Hinh, M, R
F = "/Users/duy/Library/Mobile Documents/com~apple~CloudDocs/Web_Interactive/Mai/src/fonts/BeVietnamPro-%s.woff2"
def phong(ten, nang):
    p = F % ten
    if not os.path.exists(p): p = p.replace("Mai/src", "20_10/assets/v6")
    return "@font-face{font-family:'Be Vietnam Pro';font-weight:%s;src:url(data:font/woff2;base64,%s) format('woff2')}" % (nang, base64.b64encode(open(p, "rb").read()).decode()) if os.path.exists(p) else ""
CSS = phong("Regular", 400) + phong("SemiBold", 600) + phong("Bold", "700 900") + """*{box-sizing:border-box}body{margin:0;width:1920px;height:1080px;overflow:hidden;background:#1A1F2B;color:#E8ECF4;font-family:'Be Vietnam Pro',Arial,sans-serif;padding:40px 60px;display:flex;flex-direction:column}
h2,p{margin:0}h2{font-size:44px;font-weight:800;line-height:1.2}.h{display:flex;gap:36px;margin-top:26px}.h>div{flex:1}.k{font-size:32px;font-weight:800;margin-top:16px}p{font-size:26px;line-height:1.38;margin-top:6px}.do{color:#FF8A7E}.xanh{color:#7AE681}.vang{color:#FFD54A}
.d{margin-top:auto;font-size:21px;color:#A9B3C6;line-height:1.45}.d i{display:inline-block;width:30px;height:7px;border-radius:3px;margin:0 8px 3px 22px}.d i.v{height:20px;width:20px;margin-bottom:-3px}"""
CG = '<i style="background:%s"></i>đường trái, phải<i style="background:%s"></i>đường dưới<i style="background:%s"></i>vệt chạy<i class="v" style="border:3px dashed %s"></i>khung va vật (to đúng 1 ô)<i class="v" style="background:#FF3B30"></i>phần đè lên ô chặn' % (M["doc"], M["ngang"], M["xanh"], M["vang"])

def khung(h, x, y, o=(), mau=None):
    """khung va vat 40 x 40 quanh vi tri hinh (x, y) + than 32 x 15 + to do phan de len cac o trong `o`"""
    for c, r in o:
        a, b, p, q = max(x - 20, c * 40), min(x + 20, c * 40 + 40), max(y - 20, r * 40), min(y + 20, r * 40 + 40)
        if b - a > .05 and q - p > .05: h.hcn(a, p, b - a, q - p, "#FF3B30", .85)
    h.hcn(x - 20, y - 20, 40, 40, mau or M["vang"], .10, mau or M["vang"], 4, "10 7"); h.than(x, y + 4, mau or M["vang"], .35, 2)

def nhan(h):
    for r in range(h.r0, h.r0 + h.m):
        for c in range(h.c0, h.c0 + h.n): h.chu("H%dC%d" % (r + 1, c + 1), c * 40 + 7, r * 40 + 4.4, 15, "#C4CCDB", 700)

def that(tran, g0, g1, goc, tai, chan):
    """vet that tu giay g0 toi g1; tai = [giay] ve khung va vat; chan = o chan"""
    if tran not in v._C: v._C[tran] = v.canh.Canh(glob.glob(R + "/do_dac/ban_ghi/202612*_%s_pro.jsonl.gz" % tran)[0])
    D = v.doan(tran, g0, g1); h = Hinh(*goc, 4, 4, 144); i = D.i(tai[-1] - D.lech); h.san(D, i, .75, bom_con=False, chay=False, day=3, dich=False); nhan(h)
    P = [(D.M[k][0], D.M[k][1] - 7.5) for k in range(len(D.t)) if g0 <= D.t[k] + D.lech <= g1]; h.vet(P, [True] * len(P), 7)
    for t in tai:
        k = D.i(t - D.lech); khung(h, D.M[k][0], D.M[k][1] - 11.5, chan)
    return h.svg()

def so_do(chan, vet, tai, bom=(), mo=(), mat=()):
    """so do 3 x 3 o (khong phai tran that): chan = o thung, vet = [(x, y) hinh], tai = [(x, y)] ve khung"""
    h = Hinh(0, 0, 3, 3, 138); f = {(c, r) for c in range(3) for r in range(3)} - set(chan)
    for r in range(3):
        for c in range(3):
            h.hcn(c * 40, r * 40, 40, 40, M["o"], 1, M["ke"], 1.5)
            if (c, r) in chan: h.hcn(c * 40 + 3, r * 40 + 3, 34, 34, M["thung"], 1, "#D39A58", 3, bo=4); h.net([(c * 40 + 4, r * 40 + 4), (c * 40 + 36, r * 40 + 36)], "#D39A58", 3); h.net([(c * 40 + 36, r * 40 + 4), (c * 40 + 4, r * 40 + 36)], "#D39A58", 3)
    for (a, b), (c, d), m in mo: h.net([(a, b), (c, d)], m, 5)
    for c, r in bom: h.cham(c * 40 + 20, r * 40 + 20, 40, M["bom"], "#DCE6FF", 3)
    if vet: h.vet([(x, y + 4) for x, y in vet], None, 7)
    for x, y in tai: khung(h, x, y, list(chan) + list(bom))
    for a, b in mat: h.net([a, b], "#FF3B30", 7, "14 9")
    return h.svg()

def in_(ten, html, tam):
    f = os.path.join(tam, ten + ".html"); open(f, "w").write("<!doctype html><meta charset=utf-8><style>" + CSS + "</style><body>" + html); ra = R + "/tai_lieu/di_ray/%s.png" % ten
    subprocess.run(["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "--headless=new", "--disable-gpu", "--user-data-dir=" + os.path.join(tam, "chrome"), "--hide-scrollbars", "--window-size=1920,1080", "--virtual-time-budget=4000", "--screenshot=" + ra, "file://" + f], check=True, capture_output=True, timeout=90); print(ra)

if __name__ == "__main__":
    tam = sys.argv[1]; os.makedirs(tam, exist_ok=True); o = lambda svg, k, mau, chu: '<div>%s<div class="k %s">%s</div><p>%s</p></div>' % (svg, mau, k, chu)
    in_("luat_va_vat_1", '<h2>Game tính va chạm bằng khung to đúng 1 ô, không phải bằng thân nhỏ</h2><div class="h">%s%s%s</div><div class="d">Vệt thật. Trái: trận 014948 giây 81,7. Giữa: trận 013159 giây 21,3. Phải: trận 152905 giây 98,1.<br>%s</div>' % (
        o(that("014948", 81.63, 82.12, (3, 7), [81.888], [(6, 10)]), "Bom nằm sẵn: BỊ KÉO", "do", "Chạy phải trên đường dưới của H10. Tới giữa ô C6 thì khung chạm bom H11C7, game kéo lên giữa hàng rồi mới cho đi tiếp."),
        o(that("013159", 21.16, 21.45, (3, 6), [21.392], [(5, 7)]), "Thùng nằm chéo: BỊ KÉO", "do", "Chạy lên trên đường phải của C5. Tới giữa ô H9 thì khung chạm thùng H8C6, game kéo sang giữa cột."),
        o(that("152905", 98.05, 98.25, (6, 7), [98.118], [(8, 10)]), "Bom vừa hiện dưới chân: CHO QUA", "xanh", "Lúc bom H11C9 hiện ra, khung đang đè lên nó. Game cho chạy tiếp trên đường, không kéo, tới khi rời hẳn quả bom."), CG), tam)
    X = M["doc"]; CG2 = CG.replace('<i style="background:%s"></i>đường dưới' % M["ngang"], "")
    in_("luat_va_vat_2", '<h2>Vật cản nằm đâu thì mất đường nào (tường, thùng, bom nằm sẵn đều như nhau)</h2><div class="h">%s%s%s%s</div><div class="d">Hình vẽ minh hoạ luật, đo từ 183 trận: tới chỗ như hình 2 thì hơn 14.600 lần bị kéo, 2 lần không. Đường dưới cũng theo đúng luật này, xoay ngang.<br>%s</div>' % (
        o(so_do([(2, 1)], None, [(60, 60)], mo=[((77, 0), (77, 24), X), ((77, 104), (77, 120), X)], mat=[((77, 24), (77, 104))]), "1. Vật ở ngay bên", "do", "Mất đường bên đó (vạch đỏ đứt), mất luôn nửa đường kề nó của ô trên và ô dưới."),
        o(so_do([(2, 0)], [(77, 104), (77, 60), (60, 60), (60, 14)], [(77, 56)], mo=[((77, 64), (77, 120), X)]), "2. Vật chéo phía trước", "do", "Đường còn tới GIỮA ô. Cứ giữ phím thì game tự kéo về giữa rồi đi tiếp, chậm khoảng 0,05 giây."),
        o(so_do([(2, 2)], [(60, 100), (60, 60), (77, 60), (77, 10)], [(77, 60)], mo=[((77, 0), (77, 64), X)]), "3. Vật chéo phía sau", "xanh", "Từ giữa ô trở đi là còn đường, lên đường được ngay."),
        o(so_do([], [(77, 104), (77, 14)], [(77, 56)], bom=[(2, 1)], mo=[((77, 0), (77, 120), X)]), "4. Bom hiện dưới khung", "xanh", "Vừa thả hoặc máy vừa thả: còn đủ đường, đi hướng nào cũng được. Rời hẳn ra rồi thì bom cứng như tường."), CG2), tam)
