"""Cấu trúc dữ liệu dùng chung của não (phần CHỈ XEM). Không import game, không gửi phím / chuột.

Mau   = 1 lần đọc trạng thái trận (từ game hoặc từ bản ghi), thời gian `t` là giờ máy đơn điệu (giây).
Khoang = 1 khoảng nguy hiểm của 1 ô: tia có thể có mặt trong [som, muon] (giờ máy), do bóng `nguon` gây ra.
Ô = (cột, hàng); bàn 15 cột x 13 hàng, 40 px / ô (khớp bo_nho/BONG_BAN.md).
"""
import json, os
from typing import NamedTuple, Optional

COT, HANG, O_PX = 15, 13, 40
THU_MUC = os.path.dirname(os.path.abspath(__file__))
KE = ((1, 0), (-1, 0), (0, 1), (0, -1))                 # (dcột, dhàng)
HUONG_VEC = {0: (-1, 0), 1: (0, -1), 2: (1, 0), 3: (0, 1)}   # hướng tia: 0 trái, 1 lên, 2 phải, 3 xuống

# tên món tiếng Việt (có dấu, để hiện); mã theo bo_nho/DO_THEM.md. Mã ngoài bảng -> "món ?<mã>"
TEN_DO = {1: "Bóng", 2: "Nước", 3: "Giày", 4: "Ultra", 5: "Giày đá", 6: "Găng", 7: "Cú", 8: "Rùa", 9: "Đĩa bay", 10: "Ma",
          11: "Quỷ tím", 12: "Quỷ tím", 13: "Quỷ đỏ", 14: "Rùa", 15: "Đĩa hỏng", 16: "Siêu nhân", 17: "Quỷ xanh", 27: "Nhân sâm",
          33: "Túi xanh", 34: "Túi tím", 40: "Phi tiêu", 41: "Kim", 43: "Kính soi", 44: "Lò xo", 45: "Khiên", 46: "Ôxy",
          47: "Bẫy", 48: "Chuối", 49: "Khoan", 50: "Đinh", 51: "Bom radio", 52: "Bom ma", 54: "Radar"}


# món CẤM nhặt (CHOT.md mục 7): thú cưỡi, quỷ tím / xanh, Găng, Phi tiêu, Giày đá bóng, món lạ / chưa rõ; mã không có trong TEN_DO cũng coi là cấm
MA_CAM = frozenset({5, 6, 7, 8, 9, 10, 11, 12, 14, 15, 16, 17, 40})


def do_cam(ma): return ma in MA_CAM or ma not in TEN_DO


def ten_do(ma): return TEN_DO.get(ma, f"Món ?{ma}")


class Nguoi(NamedTuple):
    id: str; ten: str; minh: bool; x: float; y: float          # x, y điểm ảnh HÌNH VẼ (chân). MÌNH: dùng x, y. MÁY: hình chậm ~16 px, dùng x2, y2 (server)
    x2: float; y2: float
    song: int; guc: int; nhot: int; bat_tu: int; khien: int
    bong: int; suc: int; toc: int                               # bóng tối đa, sức nước, tốc (máy: bong = suc = 0, game không giữ)
    thu: str; radar: int

    @property
    def vt(self): return (self.x, self.y) if self.minh else (self.x2, self.y2)    # vị trí THẬT theo SO_DO.md mục 2 (px)
    @property
    def o(self): return int(self.vt[0] // O_PX), int(self.vt[1] // O_PX)
    @property
    def p(self): return self.vt[0] / O_PX, self.vt[1] / O_PX    # toạ độ theo ô (thực)


class Bong(NamedTuple):
    id: int; c: int; r: int; minh_dung: int; bay: int; pw: int; kieu: str
    x: Optional[float] = None; y: Optional[float] = None
    bst: Optional[int] = None                  # số đếm bóng riêng của người đặt (+0x88, 1, 2, 3 ...); None = bản ghi / nguồn không có


class Tia(NamedTuple):
    c: int; r: int; con: float; loai: int; huong: int           # loai: 0 tâm, 1 thân, 2 đầu


class Do(NamedTuple):
    c: int; r: int; ma: int; dem_bay: int


class Mau(NamedTuple):
    stt: int; t: float; gio: float; con: int; man: int; xong: int
    luoi: Optional[str]                                         # 195 ký tự '0' sàn / '1' cứng / '2' thùng, hoặc None (đọc lỗi)
    nguoi: tuple; bong: tuple; tia: tuple; do: tuple; soi: tuple
    kieu_bong: dict                                             # {id người: kiểu bóng} (gợi ý chủ bóng), có thể rỗng
    phim_giu: tuple = ()                                        # chỉ có khi phát lại bản ghi (mã phím đang giữ)


class Khoang(NamedTuple):
    som: float; muon: float; nguon: int; loai: str; chac: bool  # loai: "bong" | "day_chuyen" | "tia_that" ; chac: tầm biết chắc?


def o_luoi(luoi, c, r):
    """'0' sàn / '1' cứng / '2' thùng; ngoài bàn = '1'"""
    return luoi[r * COT + c] if luoi is not None and 0 <= c < COT and 0 <= r < HANG else "1"


# ---- hằng số (so_do.json) ----
class SoDo:
    """so_do.json: mỗi mục {gia_tri, an_toan, don_vi, nguon, ngay_do, ghi_chu}. gia_tri null / "CHO DO" -> dùng an_toan."""
    def __init__(self, file=None):
        with open(file or os.path.join(THU_MUC, "so_do.json"), encoding="utf-8") as f: self.raw = json.load(f)
        self.cho_do = []
        for k, e in self.raw.items():
            if k.startswith("_"): continue
            v = e.get("gia_tri")
            if v is None or v == "CHO DO": v = e["an_toan"]; self.cho_do.append(k)
            setattr(self, k, v)
