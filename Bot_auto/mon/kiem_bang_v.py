"""BỘ KIỂM của bang_v.py (không đụng game).   python kiem_bang_v.py [ẢNH_BẢNG_MỞ ẢNH_BẢNG_ĐÓNG]"""
import os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from bam import cach_bam
from bang_v import BamMon, CanhBang, DieuKhienV, doi_lop
from giu_phim import DieuKhien
HONG = []
def xem(ten, dung, *them): print(("ĐÚNG " if dung else "HỎNG ") + ten, *(() if dung else them)); HONG.append(ten) if not dung else None


class P:
    """phím giả: nhớ mọi phím, bật / tắt bảng V như game"""
    def __init__(self, cham=0.0): self.nk = []; self.bang = False; self.cham = cham
    def bam(self, ma, giu=0): self.nk.append(ma); self.bang = not self.bang if ma == 9 else False if ma == 59 else self.bang; time.sleep(giu * self.cham)
    def huong(self, ma): self.nk.append(("huong", ma))
    def xuong(self, ma): self.nk.append(("xuong", ma))
    def len(self, ma): pass
    def nha_het(self): pass


def dk_gia(cham=0.0): dk = DieuKhien(); dk.p = P(cham); return doi_lop(dk)
def cho(dk, han=2.0):
    t = time.time()
    while dk() and time.time() - t < han: time.sleep(0.002)


OD = ["spring", "shieldplus", "shield", "needle", "dart", "remote", "pin", "", "", "", "", "drill", "", "glue", "", "trap"]
dk = dk_gia(); xem("đổi lớp tại chỗ, gọi 2 lần vẫn vậy", type(doi_lop(dk)) is DieuKhienV and not dk.khoa)
bm = BamMon(dk_gia()); bm.bam("pin", OD); xem("món ở ô số: bấm phím số, không mở bảng", not bm.dk.p.bang and 9 not in bm.dk.p.nk and len(bm.dk.p.nk) == 1, bm.dk.p.nk)
bm = BamMon(dk_gia()); xem("món đang ở ô Ctrl: bấm Ctrl", bm.bam("glue", OD, "glue") == "ctrl" and bm.dk.p.nk == [("xuong", 59)], bm.dk.p.nk)
xem("món không mang: không bấm gì", bm.bam("can", OD) is None)
sk = []; bm = BamMon(dk_gia(1.0), lambda t, **k: sk.append((t, k))); bm.dk.huong(0); r = bm.bam("drill", OD); khoa = bm.ban and bm.dk.khoa; n = len(bm.dk.p.nk); bm.dk.huong(1); bm.dk.space(); bm.dk.mon(1); bm.dk.ctrl(); nuot = not any(z in bm.dk.p.nk for z in (("xuong", 49), ("xuong", 59), ("xuong", 18), ("huong", 123))); r2 = bm.bam("trap", OD); cho(lambda: bm.ban)
xem("bảng V: V -> mũi tên -> Ctrl đúng đường, 1 sự kiện chung", r == "bang" and [z for z in bm.dk.p.nk if isinstance(z, int)] == [9, *cach_bam("drill", OD)[1], 59] and [z[0] for z in sk] == ["bang_v"] and sk[0][1]["xong"] and not sk[0][1]["huy"], bm.dk.p.nk, sk)
xem("bảng V: đang mở thì nuốt đi / Space / món / Ctrl, không mở chồng; xong thì mở khoá", khoa and nuot and r2 is None and not bm.dk.khoa and not bm.dk.p.bang, bm.dk.p.nk)
sk = []; bm = BamMon(dk_gia(1.0), lambda t, **k: sk.append((t, k))); bm.bam("trap", OD); time.sleep(0.06); bm.huy(); cho(lambda: bm.ban); xem("bảng V: nguy giữa chừng thì đóng, ghi là huỷ", not bm.dk.p.bang and sk[0][1]["huy"] and not sk[0][1]["xong"] and 59 not in bm.dk.p.nk, bm.dk.p.nk, sk)
bm = BamMon(doi_lop(DieuKhien())); xem("phát lại (không có đường gửi phím): chỉ ghi lại", bm.bam("drill", OD) == "bang" and bm.gia == ["drill"] and not bm.ban)

import cv2
mau = cv2.imread(os.path.join(os.path.dirname(os.path.abspath(__file__)), "mau", "bang_v_x.png")); rng = np.random.RandomState(1); trong = rng.randint(0, 255, (632, 800, 3), np.uint8); mo = trong.copy(); mo[300:300 + mau.shape[0], 430:430 + mau.shape[1]] = mau


def canh(nguoi_mo, hn=(0, 0), di=True, giu=True, bot=False, giay=1.6):
    dk = dk_gia(); dk.p.bang = nguoi_mo; sk = []; bm = BamMon(dk); bm.ban = bot; cb = CanhBang(dk, lambda: mo if dk.p.bang else trong, lambda t, **k: sk.append(t), bm); bao = 0
    if giu: dk.huong(0)
    dk.p.nk.clear(); t = 0.0
    while t < giay: bao += cb.nhip(t, (0, 0) if dk.p.bang else hn, di); t += 0.02; time.sleep(0.004)
    cho(lambda: cb.dang); return dk.p.nk.count(9), dk.p.bang, bao, sk
xem("người dùng mở bảng: đóng đúng 1 lần, báo não 1 nhịp", canh(True, (1, 0)) == (1, False, 1, ["bang_v_dong"]), canh(True, (1, 0)))
xem("game nuốt phím mà bảng KHÔNG mở: không bấm V", canh(False)[:3] == (0, False, 0))
xem("đi bình thường / bot không giữ phím / bị nhốt / BOT đang mở bảng: không đụng", [canh(False, (1, 0))[0], canh(True, giu=False)[0], canh(True, di=False)[0], canh(True, bot=True)[0]] == [0, 0, 0, 0])
if len(sys.argv) > 2: a, b = (CanhBang.diem(cv2.imread(f)) for f in sys.argv[1:3]); xem("ảnh thật: mở / đóng", a > 0.9 and b < 0.7, a, b)
print(f"{'HỎNG ' + str(len(HONG)) if HONG else 'TẤT CẢ ĐÚNG'}"); sys.exit(bool(HONG))
