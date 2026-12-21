"""THƯỚC NỬA Ô của não chuyên nghiệp (bước 2 gói B, 21/12/2026). Không đọc game, không bấm. Số chỉnh được: thong_so_pro.json["nua_o"] (thiếu khoá nào thì lấy MAC_DINH).

  (a) bom_roi(x, y, vx, vy)      bấm Space lúc hình ở (x, y), thân đang đi vận tốc (vx, vy) px/s -> (ô bom sẽ rơi, CHẮC không)
  (b) chong / dinh / tia_trung   đứng ở (x, y) thì tia ở tập ô cho trước có trúng mình không (luật một phần ba: hộp thân 32 x 15 px, dính khi >= 316 px² nằm trên ô có tia), có biên theo tốc (pro_nen_tang A6)
  SanLech + loi_goc              LỐI GÓC DƯỚI cho quả nối thả lệch: từ góc dưới ô P lướt ngang sang phía ô bên rồi xuống ô chéo; chỉ bật khi cửa được não báo đang thả lệch ở ô P

SỐ ĐO thước (a). Bộ số DÙNG = tai_lieu/phan_tich/20261221_so_nua_o_tu_ban_ghi.md (86 bản ghi, 11.563 lần đặt bom, Claude chính gửi 21/12 lúc đang làm gói này, thay "số tạm" của đề bài):
  - ô bom = ô chứa điểm (x, y + 4) của HÌNH ở mẫu cuối trước lúc bấm: đúng 11.536 / 11.563 (chạy thẳng, mẫu sát phím, mạng tốt: 2.987 / 2.988). So tâm ô: ranh cột ±20 px, ranh hàng -24 (lên) và +16 (xuống).
    Đứng yên: 664 lần lệch dọc -13,4 .. +15,8 giữ hàng, 18 lần +16,2 .. +19,8 xuống hàng dưới, 24 lần lệch ngang 15 .. 19,5 vẫn cùng cột.
  - đang chạy ra phía ranh: lệch về trước 12-<15 px đổi cột 0 / 71, 15-<16 đổi 2 / 5, 16-<18 đổi 1 / 6; 6 quả rơi ô phía SAU đều bấm sát lúc đảo chiều. Góc dưới (|dx| >= 13, dy 12-<16) lúc đang chạy: 1 mẫu, sai ô.
  Đối chiếu riêng của gói này (phép tự viết, CHƯA THẨM ĐỊNH; 1.513 lần bấm của 6 trận lô 10 + 12 bản ghi `_luot` 21/12): game chốt ô theo vị trí thân 0-0,03 s SAU lúc gửi phím (không phải lúc bom hiện 0,05-0,11 s sau);
  thân qua ranh trong 0-0,01 s sau bấm: bom sang ô mới 4 / 4; 0,02-0,03 s: 2 / 12; 0,03-0,04 s: 1 / 55; muộn hơn: 0. 021722 giây 136,87: hình +15,0 px, đang giữ PHẢI, bấm + đổi sang trái -> thân qua ranh sau 8 ms, bom rơi ô bên
  (= "nhịp đảo chiều" của bộ số trên). Vì vậy thước tính quãng đi theo PHÍM CŨ thêm tre_mau + tre_phim rồi mới theo phím mới, tới hết quyet[1]; trong quãng đó chạm biên là "không chắc".
"""
from duong import San, o_cua, tam_px
from kieu import COT, HANG, O_PX
from nguy import dien_tich_chong

MAC_DINH = {
    "ket_giay": 0.5, "ket_px": 1.0, "nhip_max": 0.012,
    "tha_lech": True,                 # công tắc việc 3 (quả nối thả lệch); thước + gỡ kẹt sát ranh luôn bật
    "quyet": [0.0, 0.03],             # s sau lúc gửi phím: game chốt ô bom trong khoảng này (xem số đo ở đầu file; 0,03 s = 10 px ở tốc 10, bộ số 86 bản ghi đề nghị chừa >= 6 px)
    "quyet_tb": 0.012,                # s: mốc để ĐOÁN ô khi không chắc
    "bien": 2.0,                      # px cách mép ô bom để coi là chắc (nhả phím còn trôi ~2 px)
    "ranh_hang": 16.0,                # px lệch xuống so với tâm ô: từ đây bom rơi hàng dưới (ô bom = ô chứa điểm (x, y + 4))
    "dt_dinh": 316.0, "dt_an_toan": 256.0,      # px²: ngưỡng dính của game (cộng MỌI ô có tia, mỗi ô 1 lần); ngưỡng thước đòi ở điểm đứng (A6)
    "sai_so": [3.0, 4.0], "toc_sai_so": [200.0, 334.0],      # px chừa quanh điểm đứng ở tốc 6 .. tốc 10 (A6: ±2..3; bộ số 86 bản ghi: chừa ~4 px)
    "diem": [13.0, 12.5],             # điểm thả lệch trong ô P: lệch ngang về phía ô chéo, lệch xuống (px so với tâm ô)
    "vung_x": [8.0, 16.0], "vung_y": [10.5, 14.0],      # đứng trong vùng này thì thôi nhích, chờ giờ bấm
    "vao_y": [9.0, 15.5],             # lối góc chỉ tính khi thân đang lệch xuống trong khoảng này
    "tre_phim": 0.012,                # s từ lúc đổi phím tới lúc thân nhúc nhích
    "tre_mau": 0.006,                 # s từ lúc đọc mẫu tới lúc phím gửi đi (mẫu cũ chừng ấy)
    "hien_truoc": 0.21, "hien_min": 0.20,      # s: còn dư thì đợi tới khi quả sẽ HIỆN lúc gốc còn hien_truoc; dưới hien_min thì không bấm (đo lô 3: hiện < 0,15 s trước nổ thì 0 / 4 nổ cùng)
    "toc_min": 230.0,                 # px/s: chậm hơn thì không thả lệch
    "on_toc": 1.0,                    # s: tốc vừa đổi trong ngần này giây (Sâm hết, Keo, Superman) thì không thả lệch
    "may_xa": 70.0,                   # px: có máy gần ô dưới / ô chéo hơn mức này thì không thả lệch
    "go_bien": 3.0,                   # px: gỡ kẹt sát ranh nhích vào sâu hơn mép vùng chắc chừng này
}


def thong_so(tsp):
    """khối nua_o của thong_so_pro.json đè lên MAC_DINH"""
    return {**MAC_DINH, **{k: v for k, v in (tsp.get("nua_o") or {}).items() if not k.startswith("_")}}


# ---------------------------------------------------------------- (a) bom rơi ô nào
def _o_bom(x, y, c):
    return min(max(int((y + 20.0 - c["ranh_hang"]) // O_PX), 0), HANG - 1) * COT + min(max(int(x // O_PX), 0), COT - 1)


def bom_roi_diem(diem, c=MAC_DINH, doan=None):
    """diem = các vị trí (x, y) của thân trong quãng game chốt ô bom, điểm đầu = hình lúc bấm, các đoạn nối thẳng theo trục -> (ô đoán, chắc).
    Ô bom = ô chứa điểm (x, y + 20 - ranh_hang) = (x, y + 4). Chắc = MỌI điểm cho cùng một ô bom và cách mép ô bom đó >= biên (ngang: lệch tâm <= 20 - biên; dọc: lệch tâm từ biên - 24 tới ranh_hang - biên)."""
    b = c["bien"]; dy = 20.0 - c["ranh_hang"]; doan = _o_bom(*diem[0], c) if doan is None else doan
    for px, py in diem:
        if _o_bom(px, py, c) != doan or not b <= px % O_PX <= O_PX - b or not b <= (py + dy) % O_PX <= O_PX - b: return doan, False
    return doan, True


def bom_roi(x, y, vx=0.0, vy=0.0, c=MAC_DINH, gx=None, gy=None):
    """bấm Space lúc hình ở (x, y) px và từ nhịp này giữ vận tốc (vx, vy) px/s (đứng / bị chặn = 0); (gx, gy) = vận tốc của phím ĐANG giữ từ trước (mặc định = như (vx, vy)) -> (ô đoán, chắc).
    Thân còn đi theo phím cũ tre_mau + tre_phim giây (mẫu đọc cũ vài ms + phím mới chưa ăn), rồi theo phím mới tới hết quãng game chốt ô (quyet[1] sau lúc gửi phím).
    021722 giây 136,87: hình ở lệch ngang +15,0, đang giữ PHẢI, bấm Space + đổi sang trái -> 8 ms sau thân đã qua ranh, bom rơi ô bên. Não dùng CuaPro.bom_chac (có tính vật cản / trượt làn)"""
    gx, gy = (vx, vy) if gx is None else (gx, gy); ta = c["tre_mau"] + c["tre_phim"]; tb = max(c["quyet"][1] - c["tre_phim"], 0.0); x1, y1 = x + gx * ta, y + gy * ta
    tq = c["quyet_tb"]; return bom_roi_diem([(x, y), (x1, y1), (x1 + vx * tb, y1 + vy * tb)], c, _o_bom(x + gx * tq, y + gy * tq, c))


def giu_yen(ex, v, c=MAC_DINH):
    """đứng yên bấm Space ở lệch ngang ex (px về phía sắp lướt) rồi mới lướt: phải giữ yên thêm mấy giây để lúc game chốt ô thân chưa ra khỏi vùng chắc"""
    return max(0.0, c["quyet"][1] - c["tre_phim"] - max(0.0, 20.0 - c["bien"] - ex) / max(v, 60.0))


# ---------------------------------------------------------------- (b) tia nào trúng mình
def chong(x, y, cac_o):
    """tổng diện tích (px²) hộp thân chồng lên các ô có tia; cac_o = [(cột, hàng)] hoặc [chỉ số ô]"""
    return sum(dien_tich_chong(x, y, o if isinstance(o, tuple) else (o % COT, o // COT)) for o in set(cac_o))


def sai_so(v, c=MAC_DINH):
    (a, b), (va, vb) = c["sai_so"], c["toc_sai_so"]; return a + (b - a) * min(max((v - va) / (vb - va), 0.0), 1.0)


def tia_trung(x, y, cac_o, v=0.0, c=MAC_DINH):
    """đứng ở (x, y), tốc đang chạy v px/s (đứng yên = 0), tia ở cac_o -> (dính theo thước, px² xấu nhất, [ô có tia chồng lên thân]).
    Dính theo thước = ở chính điểm đó >= dt_an_toan, HOẶC xê dịch trong sai số của tốc (A6) mà >= dt_dinh"""
    cac_o = [o if isinstance(o, tuple) else (o % COT, o // COT) for o in set(cac_o)]; e = sai_so(v, c) if v > 0 else c["sai_so"][0]
    tai = chong(x, y, cac_o)
    xau = max(chong(x + a, y + b, cac_o) for a in (-e, 0, e) for b in (-e, 0, e))
    return tai >= c["dt_an_toan"] or xau >= c["dt_dinh"], xau, [o for o in cac_o if dien_tich_chong(x, y, o) > 0]


def dinh(x, y, cac_o, v=0.0, c=MAC_DINH): return tia_trung(x, y, cac_o, v, c)[0]


def vung_chac(i, c=MAC_DINH, sau=0.0):
    """hình chữ nhật (x0, y0, x1, y1) px trong ô i mà đứng yên bấm thì thước (a) nói CHẮC bom rơi ô i; sau = lùi vào trong thêm mấy px"""
    cx, cy = tam_px(i); m = 20.0 - c["bien"] - sau; return cx - m, cy - m, cx + m, cy + c["ranh_hang"] - c["bien"] - sau


# ---------------------------------------------------------------- lối góc dưới (thả lệch)
def o_goc(P, s):
    """ô bên, ô dưới, ô chéo của ô P về phía s (+1 phải, -1 trái) | None nếu ra ngoài bàn"""
    c, r = P % COT + s, P // COT + 1
    return (P + s, P + COT, P + COT + s) if 0 <= c < COT and r < HANG else None


def loi_goc(san, x, y, P, s, t_di, cam=(), c=MAC_DINH):
    """đang đứng ở góc dưới ô P (lệch xuống trong vao_y, lệch ngang về phía s): lướt NGANG sang phía ô bên tới làn ô chéo rồi xuống tâm ô chéo D. -> (D, giờ tới, dư giây) | None.
    Điều kiện: ô bên / ô dưới / ô chéo đi được, không bóng (làn mình và làn dưới cùng trống thì game giữ nguyên độ lệch khi lướt: SO_DO mục 3); D không có đợt tia nào đã biết; suốt đường không chạm tia
    (San.doan: cùng công thức diện tích + cùng biên với mọi đường khác của cửa). Dư = giờ nổ sớm nhất quanh đó - lúc thân tới điểm đầu tiên mà từ đó trở đi thước (b) báo không dính.
    t_di = giờ sớm nhất được rời chỗ (đã bấm: giờ bấm + giu_yen); None = chưa bấm, tính như bấm ngay bây giờ"""
    z = o_goc(P, s)
    if z is None: return None
    S, U, D = z
    for q in z:
        if not san.di[q] or q in san.bong or q in cam: return None
    if san.khoang[D]: return None
    cx, cy = tam_px(P); ex, ey = (x - cx) * s, y - cy
    if not (c["vao_y"][0] <= ey <= c["vao_y"][1] and 0.0 <= ex < 20.0): return None
    now = san.now; v = san.v; t0 = (now + giu_yen(ex, v, c) if t_di is None else max(now, t_di)) + c["tre_phim"]
    dx, dy = tam_px(D); gx = dx
    ok, t, _ = san.doan([(x, y), (gx, y), (gx, dy)], t0)
    if not ok: return None
    o_tia = [q for q in (P - s, P, S, P + COT - s, U) if 0 <= q < COT * HANG and abs(q % COT - P % COT) <= 1 and san.khoang[q]]      # ô quanh thân sẽ có tia (D đã chắc sạch)
    if not o_tia: return D, t, 9.0
    if dinh(gx, y, o_tia, v, c): return None
    het = min((a for q in o_tia for a, b in san.khoang[q] if b > now), default=None)
    if het is None: return D, t, 9.0
    q = abs(gx - x); n = int(q // 2) + 1; cuoi = 0                         # mẫu cuối cùng trên đoạn ngang mà thước còn báo dính
    for k in range(n + 1):
        px = x + (gx - x) * k / n
        if chong(px, y, o_tia) >= san.dien_tich or (san.o_trung(px, y) in o_tia): cuoi = k + 1
    if cuoi > n: return None
    du = het - (t0 + q * cuoi / n / v)
    return (D, t, du) if du > 0 else None


class SanLech(San):
    """San của nao/duong.py + LỐI GÓC DƯỚI khi não đang thả lệch quả nối ở ô P. lech = (P, s, t_di) do CuaPro._san gắn; None = y hệt San.
    Chỉ thêm ĐÍCH là ô chéo D (không lan tiếp từ D): đủ để mọi cửa đang hỏi "còn đường sống không, dư bao nhiêu" thấy lối này; tới D rồi thì đường thường tính tiếp."""
    lech = None; nl = MAC_DINH

    def tim(self, x, y, cho=None, cam=(), qua=False):
        kq = San.tim(self, x, y, cho, cam, qua); z = self.lech
        if z is None or kq.i0 != z[0]: return kq
        r = loi_goc(self, x, y, z[0], z[1], z[2], cam, self.nl)
        if r is None: return kq
        D, t, du = r; k = D * 16; cu = kq.nut.get(k)
        if cu is None or t < cu[0] - 1e-9: kq.nut[k] = (t, None, self.now, du, D)
        if D not in kq.sach or kq.khoa_sach[D] == k or t < kq.sach[D]: kq.sach[D] = kq.nut[k][0]; kq.khoa_sach[D] = k
        return kq


# ---------------------------------------------------------------- ĐỨNG LỆCH cho món (bước 2 gói C, 21/12/2026): Phi tiêu / Bóng điều khiển nổ mà mình đứng yên không dính
MON = {
    "nem_y": [10.5, 13.8],            # px lệch XUỐNG so với tâm ô khi ném NGANG: [mép gần tính theo chỗ sắp tới, mép xa theo chỗ thật] (thước đòi > ~9,2; ranh hàng của bom ở +16, trừ nem_bien còn 14)
    "nem_x": [19.0, 19.85],           # px lệch NGANG về phía cột sạch khi ném DỌC (thước đòi > ~18,9; ranh cột ở 20): vùng rất hẹp, hay không tới được -> về lối cũ
    "nem_bien": [2.0, 0.1],           # px tối thiểu còn cách ranh hàng (+16) / ranh cột (20) lúc bấm ném: sát hơn thì tiêu có thể bay hàng / cột bên (GIẢ THUYẾT ô tiêu = ô chứa (x, y + 4), chưa đo)
    "nem_han": 0.3,                   # s tối đa từ lúc quyết ném lệch tới lúc bấm (tới điểm + quay mặt + đứng yên); quá thì bỏ, về lối cũ
    "dung_them": 0.15,                # s cộng thêm sau lúc tia của quả bị kích tắt (so.tia_song + so.bien_tan) khi tính quãng phải đứng yên
    "dung_xa": 1.0,                   # s: đang đứng lệch mà không còn đợt tia nào chạm thân trong ngần này giây thì thôi đứng
    "dung_yen": 0.6,                  # px: thân nhúc nhích ít hơn mức này giữa 2 mẫu thì coi là đã đứng yên
    "kip_x": [29.0, 44.0], "kip_y": [12.0, 19.0],      # (mép gần theo chỗ sắp tới, mép xa theo chỗ thật; vùng rộng 15 x 7 px vì trận thật hai mẫu cách nhau tới ~25 ms = 8 px ở tốc 10; thước duyệt lại ở chỗ đứng thật) Bóng điều khiển đặt ở ô P: điểm đứng kích lệch = góc dưới ô BÊN, px so với tâm P (ngang tính về phía ô chéo, dọc xuống). Chữ thập của P + sai số 3 px:
                                      # tổng chồng xấu nhất = 32 x (19 - ey) + (39 - ex) x (ey - 4) < 316 -> ey 12 cần ex > 27,5; ey 14 cần ex > 23,4 (thuoc_b: (26 ; 13,5) không dính)
}


def so_mon(c, k):
    """số của phần món: khối nua_o của JSON (đã gộp vào c) nếu có, không thì MON"""
    v = c.get(k); return MON[k] if v is None else v


def khoi_nem(P, h):
    """ném Phi tiêu theo hướng h (0 phải, 1 trái, 2 xuống, 3 lên) từ ô P ở tư thế LỆCH -> [(lx, ly, (ô dựa, ô trước mặt, ô chéo))], (lx, ly) = phía thân dựa sang.
    Ném ngang: chỉ dựa XUỐNG (hộp thân nằm ở nửa dưới của hình: muốn hết dính tia hàng mình bằng cách lệch LÊN thì phải lên > 29 px, lúc đó đã sang hàng trên). Ném dọc: dựa trái hoặc phải.
    Cả khối 2 x 2 phải trống thì game mới giữ nguyên độ lệch khi nhích quay mặt (SO_DO mục 3)"""
    c, r = P % COT, P // COT; dc, dr = ((1, 0), (-1, 0), (0, 1), (0, -1))[h]; ra = []
    for lx, ly in (((0, 1),) if h < 2 else ((1, 0), (-1, 0))):
        o = ((c + lx, r + ly), (c + dc, r + dr), (c + lx + dc, r + ly + dr))
        if all(0 <= a < COT and 0 <= b < HANG for a, b in o): ra.append((lx, ly, tuple(b * COT + a for a, b in o)))
    return ra


def o_than(x, y, e=0.0):
    """các ô (chỉ số) mà hộp thân [x - 16, x + 16] x [y + 4, y + 19] chồng lên khi hình ở (x, y), nới thêm e px mỗi phía"""
    c0 = int((x - 16.0 - e) // O_PX); c1 = int((x + 16.0 + e - 1e-6) // O_PX); r0 = int((y + 4.0 - e) // O_PX); r1 = int((y + 19.0 + e - 1e-6) // O_PX)
    return [r * COT + q for r in range(max(r0, 0), min(r1, HANG - 1) + 1) for q in range(max(c0, 0), min(c1, COT - 1) + 1)]


def lan_tieu(x, y, h, c=MAC_DINH):
    """hàng (ném ngang) / cột (ném dọc) mà Phi tiêu bay theo khi ném lúc hình ở (x, y): GIẢ THUYẾT như bom, ô chứa điểm (x, y + 20 - ranh_hang) = (x, y + 4) (SO_DO mục L: chưa đo riêng cho tiêu)
    -> (chỉ số hàng | cột, px còn cách ranh gần nhất của hàng / cột đó)"""
    if h < 2: yy = y + 20.0 - c["ranh_hang"]; return int(yy // O_PX), min(yy % O_PX, O_PX - yy % O_PX)
    return int(x // O_PX), min(x % O_PX, O_PX - x % O_PX)


def dung_lech(x, y, tia, lan=None, c=MAC_DINH):
    """ĐỨNG YÊN ở (x, y) trong lúc các ô `tia` (chỉ số ô, gộp MỌI đợt tia tới trong quãng đang xét, mỗi ô 1 lần) có tia -> (được, lý do, px² xấu nhất).
    Được = thước (b) không báo dính (ở chính điểm đó < dt_an_toan, xê dịch trong sai số đứng yên < dt_dinh), VÀ nếu có lan = (trục, số): trục 0 = hàng số đó, trục 1 = cột số đó là LÀN của quả bị kích
    thì tia chỉ được nằm trên làn đó: ô nào thân (đã nới sai số) chạm mà ngoài làn = phía mình đang DỰA sang, có tia là bác (đề bài gói C: hàng / cột bên phía dựa không có tia nào khác)"""
    tia = set(tia)
    if not tia: return True, "", 0.0
    e = c["sai_so"][0]
    if lan is not None:
        truc, k = lan
        if any(q in tia and (q // COT if truc == 0 else q % COT) != k for q in o_than(x, y, e)): return False, "tia_ben", 999.0
    d, xau, _ = tia_trung(x, y, tia, 0.0, c)
    return (False, "thuoc", xau) if d else (True, "", xau)
