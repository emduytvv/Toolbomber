"""dung_phong.py: TỰ DỰNG phòng tập né (15/12/2026): ĐẤU TRƯỜNG + map (Thuyền chiến 15 / Xứ Kẹo 6) + 4 máy CỰC KHÓ (từ 17/12; trước Siêu khó; env LEVEL_MAY), chủ phòng = nick chạy.
Mọi toạ độ đo ở 800x632 (chung/hang_so.py); cửa sổ 1200x932 đi qua phong.Tab (chụp thu về 800, bấm nhân 1,5). Mỗi cú bấm quan trọng
kiểm lại rồi bấm lại. Chi tiết toạ độ / mẫu: ../../SANH.md (mục "Đấu trường ở 1200"), ../../BOTS.md.

    .venv/bin/python train/dieu_khien/dung_phong.py PID [tc15|xk6|xk3|gd10]   # dựng (hoặc sửa cho đủ) phòng tập cho nick PID (BẤM THẬT); map mặc định tc15 = Thuyền chiến 15, xk6 = Xứ Kẹo 6 (BLUEE từ 17/12, mục 42), xk3 = Xứ Kẹo 3, gd10 = Giải đấu 10 (mục 35 NGUOI_DUNG_CHOT)
    .venv/bin/python train/dieu_khien/dung_phong.py debug ANH.png  # chỉ nhìn ảnh (không bấm): map, máy, level, hàng trong bảng bản đồ
"""
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # gốc train/ (chạy riêng file này)
import cv2
import numpy as np
from chung import hang_so as hs   # thêm ../cap vào sys.path
from chung.hang_so import (DAU_TRUONG, XEM_TOAN_BO, CUON_XUONG, CUON_LEN, CUON_LEN2, SLOT_X, LV_LEN_Y, LV_XUONG_Y, NGUONG_SK)
from chung.khop_mau import doc_mau, diem_khop
import phong

THE_DT = doc_mau("the_dau_truong_chon")            # thẻ ĐẤU TRƯỜNG sáng tím (đã chọn)
SAO5 = doc_mau("sao5_dong_map")                    # 5 sao ở cột Mức độ của dòng map (chỉ Thuyền chiến 15 trong nhóm có 5 sao)
CHU15 = doc_mau("map_thuyen_chien_15")             # chữ "Thuyền Chiến 15" (màu) ở dòng chưa chọn
TEN_TC15 = doc_mau("ban_do_tc15_ten")              # tên map ở ô trái-trên bảng CHỌN BẢN ĐỒ khi đang chọn (1,00 / lúc khác 0,39)
TEN_PHONG = doc_mau("ten_map_tc15_phong")          # tên map ở khung BẢN ĐỒ của phòng chờ
# 16/12/2026: game đặt tên map của dòng "Thuyền Chiến 15" (5 sao) là "Leo hạng 9" ở ô xem trước + khung BẢN ĐỒ (cùng bàn cờ, HUD trận
# 15/12 vẫn ghi Thuyền Chiến 15): nhận cả 2 tên. Bấm dòng TC15 chọn được là mẫu "Leo hạng 9" khớp, không phải chưa chọn được.
TEN_TC15_L9 = doc_mau("ban_do_leo9_ten")           # ô xem trước ghi "Leo hạng 9" (kèm đầu lâu), 82x18
TEN_PHONG_L9 = doc_mau("ten_map_leo9_phong")       # khung BẢN ĐỒ phòng chờ ghi "Leo hạng 9", 72x18
NHOM_TC = cv2.cvtColor(doc_mau("nhom_thuyen_chien"), cv2.COLOR_BGR2GRAY)           # mặt nạ chữ nhóm "Thuyền Chiến (20)"
CONG, TRU = doc_mau("nhom_cong"), doc_mau("nhom_tru")  # dấu + / − trước tên nhóm
LV_SK = doc_mau("level_sieu_kho")                  # biểu tượng LEVEL Siêu khó (20x20) trên ô máy
# 17/12/2026 (NGUOI_DUNG_CHOT mục 43): máy phòng tập = CỰC KHÓ (mức cao nhất; trước 17/12 là Siêu khó). Đổi lại: env LEVEL_MAY=sieu_kho.
LV_CK = doc_mau("level_cuc_kho")                   # biểu tượng LEVEL Cực khó (mũ nâu hồng, 20x20, cắt cùng vùng với level_sieu_kho)
LEVEL_MAY = os.environ.get("LEVEL_MAY", "cuc_kho").strip() or "cuc_kho"   # "cuc_kho" | "sieu_kho"
NGUONG_CK = 0.93                                   # điểm mẫu level_cuc_kho để nhận Cực khó (số đo: SANH.md / BOTS.md, 17/12)
TEN_LEVEL = {"cuc_kho": "Cực khó", "sieu_kho": "Siêu khó"}
# Map thứ 2 (16/12/2026, mục 35): người dùng chọn XỨ KẸO 3 cho BLUEE (nhóm "Xứ Kẹo (6)", 8 người, độ khó 1 sao). "gd10" = Giải đấu 10 (đã làm, giữ lại,
# người dùng bỏ ý này 16/12 14:2x). Mẫu cắt từ ảnh thật (game 2.9.6, cửa sổ 1200 thu về 800), mỗi map 4 mẫu trong mau/:
#   ban_do_<m>_ten (ô xem trước ghi tên map, vùng 148-172 x 150-310), ten_map_<m>_phong (khung BẢN ĐỒ phòng chờ, vùng 372-402 x 640-780),
#   dong_<m> (dòng map CHƯA chọn trong danh sách, vùng 205-510 x 340-470), nhom_<m> (mặt nạ chữ nhóm, giống nhom_thuyen_chien)
# 17/12/2026 (mục 42): BLUEE đổi sang XỨ KẸO 6 (xk6; cùng nhóm "Xứ Kẹo (6)", dòng cuối nhóm, cột Mức độ ghi "??"); mẫu cắt game 2.9.9, cửa sổ 1200 thu về 800.
MAPS = ("tc15", "gd10", "xk3", "xk6")
TEN_MAP = {"tc15": "Thuyền Chiến 15", "gd10": "Giải đấu 10", "xk3": "Xứ Kẹo 3", "xk6": "Xứ Kẹo 6"}
_NHOM = {"gd10": "giai_dau", "xk3": "xu_keo", "xk6": "xu_keo"}
_MAU_MAP = {}
for _m in ("gd10", "xk3", "xk6"):
    _d = {k: doc_mau(f) for k, f in (("xem", f"ban_do_{_m}_ten"), ("phong", f"ten_map_{_m}_phong"), ("dong", f"dong_{_m}"), ("so", f"dong_{_m}_so"))}   # "so" (xk3 / xk6): chữ số cuối tên, vì dòng Xứ Kẹo 1..6 giống nhau 0,92-0,97
    # 17/12: tên "Xứ Kẹo N" ở ô xem trước / khung BẢN ĐỒ KHÔNG phân biệt số (mẫu xk3 trên xk6 0,96-0,98) -> thêm mẫu ẢNH THU NHỎ bàn (có file thì bắt buộc khớp):
    #   ban_do_<m>_anh (ô xem trước bảng CHỌN BẢN ĐỒ, cắt 164-296 x 184-296; đúng 1,00 / Xứ Kẹo khác <= 0,10), phong_<m>_anh (khung BẢN ĐỒ phòng chờ, cắt 496-630 x 386-500; 1,00 / <= 0,12)
    _d["xem_anh"], _d["phong_anh"] = doc_mau(f"ban_do_{_m}_anh"), doc_mau(f"phong_{_m}_anh")
    _n = doc_mau(f"nhom_{_NHOM[_m]}")
    _d["nhom"] = None if _n is None else cv2.cvtColor(_n, cv2.COLOR_BGR2GRAY)
    _MAU_MAP[_m] = _d


def log(*a): hs.log("[dựng phòng]", *a)


def mask(a): return (((a[..., 2] > 200) & (a[..., 1] > 170)) * 255).astype(np.uint8)


def diem(a, m, y0, y1, x0, x1, ten):
    s = diem_khop(a[y0:y1, x0:x1], m); phong.ghi(ten, s); return s


# ---- nhìn (ảnh 800x632, không bấm) ----
def the_dau_truong(a): return diem(a, THE_DT, 186, 242, 470, 630, "the_dau_truong") > 0.85
def ban_do_chon_tc15(a):
    return (diem(a, TEN_TC15, 148, 172, 150, 310, "ban_do_tc15_ten") > 0.9
            or diem(a, TEN_TC15_L9, 148, 172, 150, 310, "ban_do_leo9_ten") > 0.9)
def map_phong_tc15(a):
    return (diem(a, TEN_PHONG, 372, 402, 640, 780, "ten_map_phong_tc15") > 0.9
            or diem(a, TEN_PHONG_L9, 372, 402, 640, 780, "ten_map_phong_leo9") > 0.9)
def xem_truoc_map(a, m):
    d = _MAU_MAP[m]
    return (diem(a, d["xem"], 148, 172, 150, 310, f"ban_do_{m}_ten") > 0.9
            and (d["xem_anh"] is None or diem(a, d["xem_anh"], 176, 304, 156, 304, f"ban_do_{m}_anh") > 0.8))
def map_phong_map(a, m):
    d = _MAU_MAP[m]
    return (diem(a, d["phong"], 372, 402, 640, 780, f"ten_map_phong_{m}") > 0.9
            and (d["phong_anh"] is None or diem(a, d["phong_anh"], 378, 508, 488, 638, f"phong_{m}_anh") > 0.8))
def dong_map(a, m):
    """(x, y) giữa dòng map m (gd10 / xk3 / xk6; chưa chọn) đang thấy trong danh sách hoặc None"""
    r = cv2.matchTemplate(a[205:510, 340:470], _MAU_MAP[m]["dong"], cv2.TM_CCOEFF_NORMED)
    so = _MAU_MAP[m]["so"]
    if so is None:
        _, sc, _, p = cv2.minMaxLoc(r); phong.ghi(f"dong_{m}", sc)
        return (415, 205 + p[1] + 8) if sc > 0.95 else None
    best = (0.0, None)   # xk3 / xk6: dòng ứng viên (cả 6 dòng Xứ Kẹo >= 0,9) rồi so chữ số cuối (đúng dòng 1,00 / dòng khác <= 0,70; xk6: "5" 0,84; dòng đang chọn 0,81)
    for y in np.where(r.max(axis=1) > 0.9)[0]:
        top = 205 + int(y); reg = a[top - 2:top + 16, 408:428]
        if reg.shape[0] < 18: continue
        sc = float(cv2.matchTemplate(reg, so, cv2.TM_CCOEFF_NORMED).max())
        if sc > best[0]: best = (sc, top)
    phong.ghi(f"dong_{m}", best[0])
    return (415, best[1] + 8) if best[0] > 0.95 else None
def co_may(a, x): return float(a[285:360, x - 40:x + 40].std()) > 70      # ô trống ~62,7; có máy >= 76
def diem_level(a, x):
    d = x - 75   # icon ở cố định so với ô (ô 4 lệch ~2 px: cửa sổ tìm ±5)
    return diem(a, LV_SK, 322, 354, 88 + d, 118 + d, "level_sieu_kho")
def level_sk(a, x): return diem_level(a, x) >= NGUONG_SK
def diem_ck(a, x):
    d = x - 75
    return diem(a, LV_CK, 322, 354, 88 + d, 118 + d, "level_cuc_kho")
def level_ck(a, x): return diem_ck(a, x) >= NGUONG_CK
def level_dung(a, x):
    """máy ô x đúng level LEVEL_MAY chưa"""
    return level_ck(a, x) if LEVEL_MAY == "cuc_kho" else level_sk(a, x)


def dong_tc15(a):
    """(x, y) giữa dòng 'Thuyền Chiến 15' đang thấy trong danh sách bản đồ hoặc None: dòng có 5 sao VÀ chữ khớp
    (chữ 13 / 15 khác nhau chỉ ~3 %, 5 sao thì chỉ 15 có)"""
    r = cv2.matchTemplate(a[205:510, 500:560], SAO5, cv2.TM_CCOEFF_NORMED)
    _, s, _, p = cv2.minMaxLoc(r)
    if s < 0.9: return None
    top = 205 + p[1] - 2
    if top < 205 or top + 17 > 510: return None
    st = diem(a, CHU15, top - 3, top + 20, 365, 470, "chu_tc15")
    return (415, top + 8) if st > 0.9 else None


def nhom_tc(a, mau=None):
    """(ytop, mở?) của dòng nhóm 'Thuyền Chiến (20)' (hoặc nhóm khác theo mặt nạ `mau`, vd NHOM_GD) hoặc None"""
    r = cv2.matchTemplate(mask(a[205:510, 325:630]), NHOM_TC if mau is None else mau, cv2.TM_CCOEFF_NORMED)
    _, s, _, p = cv2.minMaxLoc(r)
    if s < 0.9: return None
    y = 205 + p[1]
    ic = a[max(205, y - 3):y + 16, 325:345]
    c = float(cv2.matchTemplate(ic, CONG, cv2.TM_CCOEFF_NORMED).max()); t = float(cv2.matchTemplate(ic, TRU, cv2.TM_CCOEFF_NORMED).max())
    return y, t > c


def danh_sach(a): return a[205:510, 325:630]


class Dung:
    def __init__(self, t, map="tc15"):
        """map: "tc15" = Thuyền Chiến 15 (game ghi "Leo hạng 9"), "xk6" = Xứ Kẹo 6, "xk3" = Xứ Kẹo 3, "gd10" = Giải đấu 10"""
        if map not in MAPS: raise ValueError(f"map lạ {map!r} (có: {MAPS})")
        self.t, self.map = t, map
        if map != "tc15":
            self.ten_map = TEN_MAP[map]; self.dong = lambda a: dong_map(a, map); self.xem_truoc = lambda a: xem_truoc_map(a, map)
            self.trong_phong_map = lambda a: map_phong_map(a, map); self.nhom = lambda a: nhom_tc(a, _MAU_MAP[map]["nhom"])
        else:
            self.ten_map = "Thuyền Chiến 15"; self.dong = dong_tc15; self.xem_truoc = ban_do_chon_tc15; self.trong_phong_map = map_phong_tc15; self.nhom = nhom_tc

    # ---- tạo phòng Đấu trường từ sảnh ----
    def tao_dau_truong(self):
        t = self.t
        if t.bam_den(phong.TAO_PHONG, phong.co_tao_phong, ten="TẠO PHÒNG") is None:
            log(f"không mở được bảng TẠO PHÒNG, ảnh {t.luu('tao_phong')}"); return False
        for _ in range(4):
            a = t.chup()
            if a is not None and the_dau_truong(a): break
            t.bam(*DAU_TRUONG); time.sleep(0.5)
        else:
            log(f"chưa chọn được ĐẤU TRƯỜNG, ảnh {t.luu('dau_truong')}"); t.bam(*phong.HUY_TAO); return False
        if t.bam_den(phong.XN_TAO, lambda a: not phong.co_tao_phong(a), ten="XÁC NHẬN") is None or t.cho(lambda a: t.trong_phong(), 6) is None:
            log(f"tạo phòng xong mà chưa thấy phòng chờ, ảnh {t.luu('cho_phong')}"); return False
        time.sleep(0.5); log("đã tạo phòng Đấu trường"); return True

    # ---- chọn map Thuyền chiến 15 ----
    def chon_map(self):
        t = self.t
        if t.bam_den(phong.CHON_BAN_DO, phong.co_ban_do, ten="CHỌN BẢN ĐỒ") is None:
            log(f"không mở được bảng CHỌN BẢN ĐỒ, ảnh {t.luu('ban_do')}"); return False
        t.bam(*XEM_TOAN_BO); time.sleep(0.8)
        huong = "xuong"
        for i in range(16):
            a = t.chup()
            if a is None: time.sleep(0.2); continue
            h = self.dong(a)
            if h or self.xem_truoc(a):   # ô xem trước đã ghi map (dòng đang tô chọn thì dong_tc15 không nhận ra được): khỏi bấm dòng
                if h:
                    for k in range(3):
                        t.bam(*h); time.sleep(0.7)
                        b = t.chup()
                        if b is not None and self.xem_truoc(b): break
                    else:
                        log(f"bấm dòng {self.ten_map} mà chưa chọn được, ảnh {t.luu('chon_' + self.map)}"); return self.huy_bang()
                if t.bam_den(phong.XN_BAN_DO, lambda x: not phong.co_ban_do(x), ten="XÁC NHẬN map") is None:
                    log(f"XÁC NHẬN map mà bảng chưa đóng, ảnh {t.luu('xn_map')}"); return self.huy_bang()
                if t.cho(self.trong_phong_map, 3) is None:
                    log(f"đã đóng bảng nhưng khung BẢN ĐỒ chưa ghi {self.ten_map}, ảnh {t.luu('map_sai')}"); return False
                log(f"đã chọn map {self.ten_map}"); return True
            g = self.nhom(a)
            if g and not g[1]:
                log(f"nhóm của {self.ten_map} đang thu: mở ra"); t.bam(333, g[0] + 8); time.sleep(0.8); continue
            b = self.cuon(a, huong)
            if b is None:   # trang không đổi (đã thử 2 lần): tới đầu / cuối rãnh
                if huong == "xuong": huong = "len"
                else:
                    t.bam(*CUON_LEN2); time.sleep(0.5); c = t.chup()
                    if c is not None and np.abs(danh_sach(a).astype(np.int16) - danh_sach(c)).mean() < 0.5: break
        log(f"không thấy dòng {self.ten_map} trong danh sách bản đồ, ảnh {t.luu('khong_thay_' + self.map)}"); return self.huy_bang()

    def cuon(self, a, huong):
        """bấm rãnh cuộn 1 trang; trả ảnh mới nếu danh sách đổi, None nếu không đổi. Cú bấm rãnh ĐẦU TIÊN ngay sau cú bấm khác (XEM TOÀN BỘ)
        hay bị game nuốt (đo 16/12/2026: click 0 diff 0, click 1-2 cuộn): không đổi thì bấm lại 1 lần rồi mới kết luận."""
        t = self.t
        for _ in range(2):
            t.bam(*(CUON_XUONG if huong == "xuong" else CUON_LEN)); time.sleep(0.6)
            b = t.chup()
            if b is not None and np.abs(danh_sach(a).astype(np.int16) - danh_sach(b)).mean() >= 0.5: return b
        return None

    def huy_bang(self):
        if phong.co_ban_do(self.t.chup()): self.t.bam(*phong.HUY_BAN_DO)
        return False

    # ---- thêm 4 máy (LEVEL_MAY: Cực khó từ 17/12; Siêu khó trước đó) ----
    def ck(self, x):
        """máy ô x lên Cực khó (mức cao nhất, bấm lên không quay vòng): chưa đúng thì bấm lên 6 lần rồi kiểm; 3 lượt"""
        t = self.t
        for lan in range(3):
            a = t.cho(lambda a: level_ck(a, x), 0.6 if lan else 0.3)
            if a is not None: return True
            for _ in range(6): t.bam(x + 32, LV_LEN_Y); time.sleep(0.35)
            time.sleep(0.4)
        a = t.chup()
        if a is not None and level_ck(a, x): return True
        log(f"ô máy {x}: level chưa lên Cực khó (điểm {diem_ck(a, x):.2f}), ảnh {t.luu('level')}"); return False

    def sk(self, x):
        """máy ô x về Siêu khó: bấm lên 2 lần (máy mới là Thường); chưa đúng thì lên 6 lần (Cực khó là mức cao nhất, không quay vòng) rồi xuống 1"""
        t = self.t
        for lan in range(3):
            a = t.cho(lambda a: level_sk(a, x), 0.6 if lan else 0.3)
            if a is not None: return True
            if lan == 0: lenx, xuong = 2, 0
            else: lenx, xuong = 6, 1
            for _ in range(lenx): t.bam(x + 32, LV_LEN_Y); time.sleep(0.4)
            for _ in range(xuong): t.bam(x + 32, LV_XUONG_Y); time.sleep(0.4)
            time.sleep(0.4)
        a = t.chup()
        if a is not None and level_sk(a, x): return True
        log(f"ô máy {x}: level chưa về Siêu khó (điểm {diem_level(a, x):.2f}), ảnh {t.luu('level')}"); return False

    def them_may(self):
        t = self.t; ok = True
        for x in SLOT_X:
            a = t.chup()
            if a is None or not co_may(a, x):
                if t.bam_den((x, 318), lambda a: co_may(a, x), lan=3, gioi_han=2.5, ten=f"ô máy {x}") is None:
                    log(f"thêm máy ô {x} hỏng, ảnh {t.luu('them_may')}"); ok = False; continue
                time.sleep(0.4)
            ok = (self.ck(x) if LEVEL_MAY == "cuc_kho" else self.sk(x)) and ok
        if ok: log(f"đủ 4 máy {TEN_LEVEL.get(LEVEL_MAY, LEVEL_MAY)}")
        return ok

    # ---- việc chính ----
    def dung(self):
        """nick t (chủ phòng; trước là HLM36, nay BLUEE cũng dùng): ở phòng chờ thì dùng luôn (sửa map / máy nếu thiếu); ở sảnh thì tạo phòng Đấu trường + map + máy"""
        t = self.t
        if t.trong_phong(): log("đang ở phòng chờ: dùng luôn, kiểm map + máy")
        else:
            if not t.ve_sanh(): return False
            if not self.tao_dau_truong(): return False
        a = t.cho(lambda a: a is not None, 2)
        if not self.trong_phong_map(a):
            for lan in range(2):
                if self.chon_map(): break
            else: return False
        return self.them_may()


def debug(f):
    a = cv2.imread(f); a = phong.ve_800(a) if a.shape[1] > 900 else a
    print("thẻ Đấu trường:", the_dau_truong(a), "| tên map ở bảng:", ban_do_chon_tc15(a), "| map phòng TC15:", map_phong_tc15(a),
          "| " + " | ".join(f"{m}: bảng {xem_truoc_map(a, m)} phòng {map_phong_map(a, m)} dòng {dong_map(a, m)}" for m in _MAU_MAP))
    print("dòng TC15:", dong_tc15(a), "| nhóm Thuyền Chiến:", nhom_tc(a))
    print("ô máy:", [co_may(a, x) for x in SLOT_X], "| level SK (điểm):", [round(diem_level(a, x), 2) for x in SLOT_X],
          "| level CK:", [round(diem_ck(a, x), 2) if LV_CK is not None else None for x in SLOT_X])


if __name__ == "__main__":
    if len(sys.argv) < 2: print(__doc__); sys.exit(2)
    if sys.argv[1] == "debug": debug(sys.argv[2]); sys.exit(0)
    t = phong.Tab(int(sys.argv[1]), "hlm36")
    try: ok = Dung(t, sys.argv[2] if len(sys.argv) > 2 else "tc15").dung()
    finally: print("điểm mẫu:", phong.bang_diem())
    sys.exit(0 if ok else 1)
