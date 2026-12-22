"""Dựng phòng Đấu trường để đo (bấm chuột ngầm qua dylib) + vào / thoát trận. Dùng lại công cụ train/dieu_khien.

    p = PhongDo(pid); p.dung(so_may=1, level="rat_de"); p.vao_tran(phim); ...; p.thoat()
level: rat_de (xuống 2) | thuong (giữ nguyên) | cuc_kho (lên 6 lần, có kiểm biểu tượng). Muốn đổi số máy / level thì dung(moi=True).
"""
import os, sys, time
import cv2

GOC = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
for d in ("train", "cap"): sys.path.insert(0, os.path.join(GOC, d))
os.environ["NHAN_VAT"] = "sieu_lucy"      # người dùng chốt 18/12/2026: BLUEE, đúng Siêu Lucy; không có thì không vào trận
from chung import hang_so as hs
from dieu_khien import dung_phong, nhan_vat
import phong
from phim import F5

M = phong.M


def _khop(a, mau):
    _, s, _, p = cv2.minMaxLoc(cv2.matchTemplate(a, mau, cv2.TM_CCOEFF_NORMED)); return s, p


class Dung800(dung_phong.Dung):
    """chọn Thuyền Chiến 15 khi cửa sổ là 800x632: mẫu của train/ cắt ở 1200 nên điểm thấp hơn (nhóm 0,71, 5 sao 0,89, khác <= 0,54) -> ngưỡng riêng"""
    NHOM, SAO, TEN, CK = 0.62, 0.8, 0.65, 0.85
    XEM, MAU_XEM = 0.8, cv2.imread(os.path.join(GOC, "Bot_auto", "nao_pro", "mau", "xem_tc15_800.png"))   # hình thu nhỏ bàn thuyền ở ô xem trước

    def xem_dung(self, a):
        """Ô xem trước đang là bàn Thuyền Chiến 15? So HÌNH, không so tên: admin đổi tên (Leo hạng 9), và nhóm Leo hạng có nhiều dòng 5 sao"""
        d = _khop(a[176:304, 156:304], self.MAU_XEM)[0]; phong.ghi("xem_tc15_800", d)
        self.ly_map = f"hình xem trước {d:.4f}, cần > {self.XEM}"; return d > self.XEM

    def ten_dung(self, a, vung):
        y0, y1, x0, x1 = vung; mau = (dung_phong.TEN_TC15, dung_phong.TEN_TC15_L9) if x0 < 400 else (dung_phong.TEN_PHONG, dung_phong.TEN_PHONG_L9)
        d = max(_khop(a[y0:y1, x0:x1], m)[0] for m in mau)
        self.ly_map = f"{'tên xem trước' if x0 < 400 else 'tên trong phòng'} {d:.4f}, cần > {self.TEN}"
        phong.ghi("ten_map_800", d); return d > self.TEN

    def ck(self, x):
        """lên Cực khó; phải dời con trỏ game đi rồi mới nhìn (cửa sổ 800: Tab.bam không dời, con trỏ che biểu tượng LEVEL, điểm còn 0,66)"""
        for _ in range(3):
            nhan_vat._doi_ra(self.t); time.sleep(0.4); a = self.t.chup()
            d = x - 75; s = _khop(a[322:354, 88 + d:118 + d], dung_phong.LV_CK)[0]; phong.ghi("level_ck_800", s)
            if s > self.CK: return True
            for _ in range(6): self.t.bam(x + 32, dung_phong.LV_LEN_Y); time.sleep(0.35)
        self.ly_cap = f"điểm {s:.4f}, cần > {self.CK}"
        hs.log(f"ô máy {x}: level chưa lên Cực khó ({s:.2f}), ảnh {self.t.luu('level')}"); return False

    def ck_nhanh(self, x):
        """Máy VỪA thêm đang ở Thường: 3 lần lên là Cực khó (mức cao nhất, dư không quay vòng). Thấy biểu tượng là xong; cú bấm bị nuốt thì về ck() chậm mà chắc."""
        for _ in range(3): self.t.bam(x + 32, dung_phong.LV_LEN_Y); time.sleep(0.1)
        nhan_vat._doi_ra(self.t); d = x - 75
        if self.t.cho(lambda a: _khop(a[322:354, 88 + d:118 + d], dung_phong.LV_CK)[0] > self.CK, 0.7) is not None: return True
        return self.ck(x)

    def phong_dung(self, a): return self.ten_dung(a, (372, 402, 640, 780))

    def chon(self):
        t = self.t
        self.ly_map = "không ở phòng"
        if not t.trong_phong(): return False
        self.ly_map = "không mở được bảng chọn"
        if t.bam_den(phong.CHON_BAN_DO, phong.co_ban_do, ten="CHỌN BẢN ĐỒ") is None: return False
        t.bam(*dung_phong.XEM_TOAN_BO); time.sleep(0.35)
        for i in range(8):
            a = t.chup()
            if a is None or not phong.co_ban_do(a):
                self.ly_map = "mất ảnh bảng chọn"
                return False
            # Đang chọn sẵn thì dòng tô sáng không khớp mẫu 5 sao: xác nhận luôn, không đi tìm dòng khác.
            dung = self.xem_dung(a); s, p = _khop(a[205:510, 500:560], dung_phong.SAO5)
            if not dung and s > self.SAO:
                t.bam(415, 205 + p[1] + 8); dung = t.cho(self.xem_dung, 1.0) is not None
            if dung:
                t.bam_den(phong.XN_BAN_DO, lambda x: not phong.co_ban_do(x), ten="XÁC NHẬN map")
                return t.cho(self.phong_dung, 1.5) is not None
            sao = s
            s, p = _khop(dung_phong.mask(a[205:510, 325:630]), dung_phong.NHOM_TC)
            self.ly_map = f"tìm dòng 5 sao {sao:.4f}, cần > {self.SAO}, nhóm {s:.4f}, cần > {self.NHOM}"
            y = 205 + p[1]; ic = a[max(205, y - 3):y + 16, 325:345]
            if s > self.NHOM and _khop(ic, dung_phong.CONG)[0] > _khop(ic, dung_phong.TRU)[0]: t.bam(333, y + 8); time.sleep(0.8); continue
            t.bam(*(dung_phong.CUON_XUONG if i < 5 else dung_phong.CUON_LEN)); time.sleep(0.35)
        return self.huy_bang()


class Dung1200(dung_phong.Dung):
    """Cửa sổ 1200x932: như Dung của train/, thêm đường nhanh lên Cực khó (22/12/2026: máy mới chạy 1200 mất ~25 s cho 4 máy vì đường nhanh trước chỉ có ở Dung800)"""
    def ck_nhanh(self, x):
        """Máy VỪA thêm đang ở Thường: 3 lần lên là Cực khó, dư không quay vòng. Chưa thấy biểu tượng thì về ck() chậm"""
        for _ in range(3): self.t.bam(x + 32, dung_phong.LV_LEN_Y); time.sleep(0.1)
        if self.t.cho(lambda a: dung_phong.level_ck(a, x), 0.7) is not None: return True
        hs.log(f"ô máy {x}: đường nhanh hụt, về đường chậm"); return self.ck(x)


class PhongDo:
    def __init__(self, pid, nick="bluee", map="tc15"):
        self.t = phong.Tab(int(pid), nick); self.nick = nick
        self.d = Dung1200(self.t, map) if self.t.lon else Dung800(self.t, map)

    def dung(self, so_may=4, level="cuc_kho", moi=False):
        def hong(buoc):
            # Cổng HLM36 chuyển chẩn đoán thẳng vào log của lô.
            if hasattr(self, "log_dung"): self.log_dung(f"Dựng phòng hỏng ở bước {buoc}")
            return False

        t = self.t
        if moi or not t.trong_phong():
            if not t.ve_sanh(): return hong("về sảnh")
            if not self.d.tao_dau_truong(): return hong("tạo phòng Đấu trường")
        a = t.cho(lambda a: a is not None, 2)
        dung, chon = (self.d.trong_phong_map, self.d.chon_map) if t.lon else (self.d.phong_dung, self.d.chon)
        if a is None or not dung(a):
            if not any(chon() for _ in range(2)):
                return hong("chọn bản đồ sau 2 lần, " + getattr(self.d, "ly_map", "không có điểm"))
        for x in dung_phong.SLOT_X[:so_may]:
            a = t.chup(); them = False
            if not dung_phong.co_may(a, x):
                them = True
                if t.bam_den((x, 318), lambda a: dung_phong.co_may(a, x), ten=f"ô máy {x}") is None: return hong(f"thêm máy ô {x}")
                time.sleep(0.15 if level == "cuc_kho" else 0.5)
                if level == "rat_de":
                    for _ in range(2): t.bam(x + 32, dung_phong.LV_XUONG_Y); time.sleep(0.45)
            if level == "cuc_kho" and not (self.d.ck_nhanh if them and hasattr(self.d, "ck_nhanh") else self.d.ck)(x):
                return hong(f"Cực khó ô {x}, " + getattr(self.d, "ly_cap", "không có điểm"))
        hs.log(f"phòng đo: {so_may} máy {level}"); return True

    def vao_tran(self, phim, lan=6):
        """kiểm nhân vật rồi F5; True khi đã rời phòng chờ"""
        if not nhan_vat.chon(self.t, self.nick): return False
        for _ in range(lan):
            phim.bam(F5, 0.1)
            if self.t.cho(lambda a: not self.t.trong_phong(), 1.5) is not None: return True
        return False

    def trong_phong(self): return self.t.trong_phong()

    def cho_phong(self, gioi_han=25):
        """sau khi hết trận: chờ game tự về phòng chờ"""
        return self.t.cho(lambda a: self.t.trong_phong(), gioi_han) is not None

    def thoat(self):
        """bỏ trận đang chơi / rời phòng: về sảnh"""
        return self.t.ve_sanh()
