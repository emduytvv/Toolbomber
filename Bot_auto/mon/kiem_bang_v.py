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


# ---- noi_vong: lệnh đặt lúc bảng mở, dở đòn, Radar hụt, Kính ----
import bang_v
from vat_pham import VatPham
class Nao:
    def __init__(self): self.dat = []; self.yen = True
    def _dat(self, *a): self.dat.append(a); return 1, True, ""            # não thật cập nhật giờ gốc ở trong này
    def yen_de_mo_bang(self): return self.yen
class Vong:
    """vòng chơi rút gọn, đúng thứ tự nao/choi.py: quyết + đặt -> Space -> vật phẩm"""
    def __init__(self, cham=1.0): self.sk = []; self.dk = dk_gia(cham); self.nao = Nao(); self.vp = VatPham(dict(nghi_radar=0.35, nghi_mon=0.35, dung_kim_khi_nhot=True, dung_radar=False, dung_kinh=True, kinh_toi_gio=20)); self.bm = BamMon(self.dk, lambda t, **k: self.sk.append((t, k))); self.ghi = 0
    def xu_ly(self, s, *a): n, sp, vi = self.nao._dat(); self.ghi += sp; self.dk.space() if sp else None; self.vi = vi; return True
def vong(**k): v = bang_v.noi_vong(Vong()); [setattr(v.bm, a, b) for a, b in k.items()]; return v
S0 = lambda **t: {"t": time.perf_counter(), "tui": t}
v = vong(); v.bm.bam("drill", OD); v.xu_ly(S0()); giua = (v.ghi, len(v.nao.dat), v.vi, v.dk.nuot_space); cho(lambda: v.bm.ban); v.xu_ly(S0()); xem("V đang mở: lệnh đặt báo 'bang_v_mo', não không ghi sổ, không nuốt Space; đóng xong đặt được ngay", giua == (0, 0, "bang_v_mo", 0) and v.ghi == 1 and len(v.nao.dat) == 1 and v.dk.p.nk.count(("xuong", 49)) == 1, giua, v.ghi)
v = vong(); xem("vừa bấm Space: khoan mở V 0,12 s, xong thì mở", (v.dk.space(), v.bm.bam("drill", OD), time.sleep(0.13), v.bm.bam("drill", OD))[1::2] == (None, "bang")); cho(lambda: v.bm.ban)
v = vong(); v.bm.bam("remote", OD); r = v.bm.bam("drill", OD), v.nao.yen_de_mo_bang(); time.sleep(0.46); xem("vừa thả Bóng điều khiển: khoan mở V tới khi nó hiện + chạy ra (131718)", r == (None, False) and v.bm.bam("drill", OD) == "bang", r); cho(lambda: v.bm.ban)
v = vong(dang_don=lambda: True); xem("não báo đang dở đòn: không mở V cho Khoan, nhưng Kim thì luôn mở, ô số vẫn bấm", v.bm.bam("drill", OD) is None and v.bm.bam("pin", OD) == "so" and v.bm.bam("needle", [""] * 10 + ["needle"]) == "bang"); cho(lambda: v.bm.ban)
dem = []; that = time.perf_counter; gio = [1000.0]; bang_v.time = type("T", (), dict(perf_counter=staticmethod(lambda: gio[0]), sleep=staticmethod(lambda s: None)))      # đồng hồ giả cho ca dài
v = vong(); OR = [""] * 20 + ["radar"]
while gio[0] < 1004.3:
    v.bm.theo({"radar": 4})
    if not dem or gio[0] - dem[-1] >= 0.35: dem += [gio[0]] if v.bm.bam("radar", OR, "radar") else []
    gio[0] += 0.02
xem("Radar Ctrl không ăn 4,3 s (131100): 13 lần -> 4, giãn dần", len(dem) == 4 and dem[1] - dem[0] < 0.4, [round(x - 1000, 2) for x in dem])
v.bm.theo({"radar": 3}); gio[0] += 0.4; xem("túi vơi = đã ăn: lần sau bấm được ngay", "radar" not in v.bm.hut and v.bm.bam("radar", OR, "radar") == "ctrl"); bang_v.time = time
class B: minh = type("M", (), dict(radar=9999)); mau = type("G", (), dict(gio=5.0)); luoi = "0" * 30 + "2" + "0" * 164
QD = type("Q", (), dict(viec="farm", sach=True)); CU, MOI = [(1, 1, 5)], [(0, 2, 33)]; OK = [""] * 18 + ["scanner"]
v = vong(); goc = v.vp._bam; v.vp._bam = lambda mon, o_do, tui, now: (v.bm.bam(mon, o_do) and (v.vp.lan.__setitem__(mon, v.vp.lan.get(mon, 0) + 1)), None)[1]      # như VatPhamBoss._bam: bấm qua bảng thì trả None
v.xu_ly(S0(scanner=1)); time.sleep(0.13); t = time.perf_counter(); o = v.vp.nhip(QD, B, OK, {"scanner": 1}, t, CU); cho(lambda: v.bm.ban); xem("Kính qua bảng V: nhận đúng kết quả mới, không nhận nhầm dữ liệu trận trước", o is None and v.vp.mon_thung(CU, B.luoi, {}, t + 0.2) == {} and v.vp.mon_thung(MOI, B.luoi, {}, t + 0.5) == {30: 33}, o, v.vp.t_soi)
v = vong(); v.vp._bam = lambda mon, o_do, tui, now: (v.bm.bam(mon, o_do) and (v.vp.lan.__setitem__(mon, v.vp.lan.get(mon, 0) + 1)), None)[1]; v.xu_ly(S0(scanner=1)); time.sleep(0.13); v.vp.nhip(QD, B, OK, {"scanner": 1}, time.perf_counter(), CU); co = v.vp.t_soi is not None; v.bm.huy(); cho(lambda: v.bm.ban); v.xu_ly(S0(scanner=1)); xem("mở bảng bấm Kính bị huỷ giữa chừng: cho bấm lại", co and v.vp.t_soi is None and "scanner" not in v.bm.hut, v.vp.t_soi)
v = vong(); d = v.nao._dat; bang_v.noi_vong(v); xem("gọi noi_vong 2 lần chỉ bọc 1 lần", v.nao._dat is d)

# ---- ngung (trận đã ngã ngũ) + gom (Sâm, Radar, Kính trong 1 lần khoá phím) ----
v = vong(ngung=lambda: True); xem("boss chết rồi (131100: 13 lần Radar vô ích): thôi Radar / Kính / Sâm cả Ctrl lẫn bảng V; Kim, món đánh vẫn bấm", [v.bm.bam("radar", OR, "radar"), v.bm.bam("radar", OR), v.bm.bam("scanner", OK), v.bm.bam("pin", OD), v.bm.bam("needle", [""] * 10 + ["needle"])] == [None, None, None, "so", "bang"]); cho(lambda: v.bm.ban)
OG = ["spring", "tshield", "shield", "glue", "remote", "pin", "dart", "needle", "ginseng", "", "", "", "scanner", "", "", "", "", "", "", "", "radar"]; GOM = ("ginseng", "radar", "scanner"); TG = dict(ginseng=1, radar=5, scanner=2)
duong = lambda *ms: sum(([9, *cach_bam(m, OG)[1], 59] for m in ms), [])
def gom(tui=TG, od=OG, ctrl=None):
    v = bang_v.noi_vong(Vong(), gom=GOM); v.vp._bam = lambda *a: None; v.xu_ly(S0(**tui)); time.sleep(0.13); return v, v.bm.bam("ginseng", od, ctrl)
v, r = gom(); t = time.perf_counter(); giua = v.bm.bam("radar", OG); v.xu_ly(S0(**TG)); cho(lambda: v.bm.ban); dai = time.perf_counter() - t; nk = [z for z in v.dk.p.nk if isinstance(z, int)]; bv = [(k["mon"], k["xong"]) for n, k in v.sk if n == "bang_v"]
xem("gom đầu trận: bấm Sâm thì Radar + Kính đi liền trong 1 lần khoá, đúng đường, mỗi món 1 sự kiện", r == "bang" and giua is None and nk == duong(*GOM) and bv == [(m, True) for m in GOM] and not v.dk.khoa and not v.dk.p.bang and dai < 0.85, nk, bv, round(dai, 2))
xem("gom: sổ của vp ghi như não tự bấm (không bấm lại), Kính mở cửa nhận kết quả, lệnh đặt lúc đó vẫn hoãn", v.vp.lan == dict(radar=1, scanner=1) and "radar" in v.vp.t_bam and v.vp.t_soi is not None and v.vi == "bang_v_mo" and v.dk.nuot_space == 0 and v.vp.mon_thung(MOI, B.luoi, {}, v.vp.t_soi + 0.9) == {30: 33}, v.vp.lan, v.vp.t_soi, v.vi)
v, r = gom(); time.sleep(0.24); v.bm.huy(); cho(lambda: v.bm.ban); v.xu_ly(S0(**TG)); bv = [(k["mon"], k["xong"]) for n, k in v.sk if n == "bang_v"]
xem("gom bị huỷ giữa chừng (nguy): món chưa bấm báo huỷ để não bấm lại, bảng đóng, không tính hụt", bv[0] == ("ginseng", True) and [x[1] for x in bv[1:]] == [False, False] and not v.dk.p.bang and v.vp.t_soi is None and not {"radar", "scanner"} & set(v.bm.t_mon) and not v.bm.hut.keys() & {"radar", "scanner"}, bv, v.bm.t_mon.keys())
v, r = gom(dict(ginseng=1, radar=0, scanner=2), OG, "scanner"); cho(lambda: v.bm.ban); xem("gom: món hết trong túi hoặc đang ở ô Ctrl thì không kéo theo", [k["mon"] for n, k in v.sk if n == "bang_v"] == ["ginseng"] and v.vp.lan == {}, v.sk)
v, r = gom(); cho(lambda: v.bm.ban); v.xu_ly(S0(**TG)); time.sleep(0.13); v.bm.bam("ginseng", OG); cho(lambda: v.bm.ban); xem("gom: Sâm hụt phải bấm lại thì không kéo Radar / Kính lần hai", [k["mon"] for n, k in v.sk if n == "bang_v"] == [*GOM, "ginseng"], [k["mon"] for n, k in v.sk if n == "bang_v"])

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
