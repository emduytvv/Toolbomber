"""1 NICK = 1 tiến trình = 1 kết nối đọc bộ nhớ: nhận lệnh JSON từng dòng ở stdin, trả JSON ở stdout (tim_boss.py điều phối 2 cái này).

    python nick.py PID TEN_TRONG_TRAN [TEN_CHINH TEN_PHU ...]        # ví dụ 26282 MxD; nhóm mặc định MxD xyztt, nick đầu là nick ĐÁNH
Lệnh {"lenh": ...} -> trả {"ok": ..., ...}; đang chơi thì tự gửi thêm {"tin": ...}:
  mo {file}      mở bộ ghi mới (từ trước khi vào trận)          dong {xoa}    đóng bộ ghi (xoa: bỏ file bàn thường)
  nhom {ds}      đổi nhóm nick đang chơi chung (bớt / thêm nick phụ giữa chừng)
  tt             {man, phong, ban, gio}                          ve_sanh / tao_phong / mo_ma / vao_ma {ma} / san_sang / cho_du {ten} / f5 / nhan / thoat
  choi {giay}    chơi não săn boss (nao_boss/ hoặc thư mục trong biến NAO_BOSS: MxD đánh, nick kia chỉ né; không thấy boss thì y não né) tới khi RỜI MÀN TRẬN, ghi thô vùng boss; anh = thư mục ảnh (tạo cờ NHANH lúc boss gục / map thưởng); giay = chỉ chơi bấy nhiêu giây; "ngung" = dừng chơi sớm
Không sửa nao/, nao_boss/. Bộ nhớ chỉ đọc; phím vào PID, chuột qua dylib. Không bấm (717, 609) khi không ở trong trận, không bấm (764, 615).
"""
import gc, json, math, os, queue, signal, struct, sys, threading, time
import cv2
D = os.path.dirname(os.path.abspath(__file__)); BOT = os.path.dirname(D); GOC = os.path.dirname(BOT)
NAO_BOSS = os.environ.get("NAO_BOSS") or "nao_boss"            # thư mục não boss: tim_boss.py --nao đặt biến này
RA = sys.stdout; sys.stdout = sys.stderr                       # stdout chỉ dành cho JSON; mọi log của module khác ra stderr
sys.path[:0] = [os.path.join(BOT, "nao"), os.path.join(BOT, "do_dac"), D, os.path.join(BOT, NAO_BOSS)]; MON = os.path.normpath(os.path.join(BOT, NAO_BOSS, "..", "mon")); MON = MON if os.path.isdir(MON) else os.path.join(BOT, "mon"); sys.path.insert(0, MON); import bang_v; sys.path.remove(MON); sys.path.append(MON)      # bản chung 2 não: nạp bang_v của mon/ TRƯỚC (não còn bản chép cũng dùng bản này), còn lại mon/ đứng CUỐI
import choi                                                    # nạp não TRƯỚC, rồi mới nạp công cụ sảnh (trùng tên cua_so)
from choi import DieuKhien, DungLai
from vong_boss import VongBoss, NguonMauBoss
from ghi import BoGhi
from vung_boss import VungBoss, doc_phong, nhan_ban
from nhat_hut import ChiaNhieu, ChiaTui, DiHut, PET_HUT, buoc_toi_hut, duong_hut, duong_qua, quet
from nhat_vang import NhatVang
from bang_v import CanhBang
from nhat_thuong import GIA, NhatThuong, PHIM, la_thuong, so_luot, them_luot, da_het
choi.nap_phong()
import phong, chuot
from dieu_khien import tim

M = phong.M; DONG_DOI = ("MxD", "xyztt")                  # nhóm nick của mình trong phòng, [0] = nick đánh; tim_boss.py đưa qua tham số / lệnh "nhom"
SO = dict(zip("1234567890", (18, 19, 20, 21, 23, 22, 26, 28, 25, 29))); F5, ENTER, ESC = 96, 36, 53
HOP = 0x7bc3f0                   # i32 hộp thoại đang mở: 0 không, 7 TẠO PHÒNG, 8 nhập số phòng, 11 menu CÀI ĐẶT, 24 hỏi thoát trận, 32 LỰA CHỌN (đo 19/12/2026)
MAU = {"o_so_phong": cv2.imread(os.path.join(D, "mau", "o_so_phong.png")), "het_luot": cv2.imread(os.path.join(D, "mau", "het_luot_bonus.png")), "lat_the": cv2.imread(os.path.join(D, "mau", "nhan_ky_nang.png"))}
THUY_LONG = "PET:Pet051"          # pet Thủy Long (mã ghi trong phòng chờ của MxD tới 19/12/2026 10:02): bị nhốt có 60 % được cứu, đáng chờ 0,12 s trước khi bấm Kim. Pet khác: Kim ngay
VEC_MA = {ma: v for v, ma in PHIM.items()}            # mã phím -> (dx, dy)


def thay(a, ten): return a is not None and float(cv2.matchTemplate(a[285:335, 290:420], MAU[ten], cv2.TM_CCOEFF_NORMED).max()) > 0.9


def so_chu(a):
    """số chữ đã gõ trong ô Số phòng (các cụm cột tối ở đầu ô)"""
    if a is None: return -1
    c = (a[300:318, 403:448].max(2) < 140).any(0); return int(c[0]) + int((c[1:] & ~c[:-1]).sum())


def gui(**d): RA.write(json.dumps(d, ensure_ascii=False, default=str) + "\n"); RA.flush()
def log(*a): print(time.strftime("%H:%M:%S"), *a, file=sys.stderr, flush=True)


class NguonSan(NguonMauBoss):
    """NguonMauBoss (mẫu + boss_tho + pet) + (cùng kết nối, trong luồng đọc) vùng boss mỗi 30 ms lúc trong trận, phòng đang ở mỗi 0,2 s lúc ngoài trận. Ghi thô phần đổi"""
    ctrl = None; t_ctrl = -9.0; t_guc = None; t_chu = 0.0; chu_cu = None
    def __init__(self, g):
        super().__init__(g); self.vb = VungBoss(g.doc); self.vung = self.phong = self.moi = self.luoi_to = None; self.t_v = 0.0; self.t_vung = -1; self.cu = {}; self.ptr = None; self.t_tran = 0.0; self.man_cu = None; self.goi_cu = None; self.ho = []; truoc = g.doc.doc       # ho = [(giây trận, giây hở)] khoảng hở > 0,25 s giữa 2 gói server lúc trong trận

        def doc():
            s = truoc()
            if s is None: return None
            b = g.doc.doc_nhieu([(g.doc.goc + HOP, 4), (g.doc.goc + 0x7bca60, 16)]); s["hop"] = struct.unpack("<i", b[0])[0]
            if s["man"] != 4 or s["xong"]: self.goi_cu = None
            elif self.goi_cu is None or s["goi"] != self.goi_cu[0]:
                if self.goi_cu and s["t"] - self.goi_cu[1] > 0.25: self.ho.append((round(s["gio"], 1), round(s["t"] - self.goi_cu[1], 2)))
                self.goi_cu = (s["goi"], s["t"])
            if s["man"] == 4 and self.man_cu != 4: self.vung = None; self.t_vung = -1; self.t_tran = s["t"]
            self.man_cu = s["man"]
            if s["man"] == 4 and s["t"] - self.t_ctrl > 0.008:            # ô Ctrl đổi theo món vừa dùng / vừa nhặt; não cần số mới trước khi bấm
                self.t_ctrl = s["t"]
                try: c = g.doc.o_ctrl()
                except (struct.error, TypeError): c = None
                if c != self.ctrl: g.su_kien("o_ctrl", mon=c)
                self.ctrl = c
            try:
                if s["man"] == 4:
                    if s["nguoi"] and s["t"] - self.t_v > (0.004 if s["t"] - self.t_tran < 3 else 0.03): 
                        self.vung = self.vb.doc(); self.t_v = self.t_vung = s["t"]; self._ghi(self.vung); th = la_thuong(self.vung["chu"])
                        if not th: self.luoi_to = None
                        elif self.luoi_to is None: self.luoi_to = self._luoi_to()
                elif b[1] != self.ptr or s["t"] - self.t_v > 0.15: self.t_v = s["t"]; p = doc_phong(g.doc); self.phong = p or self.phong; self.ptr = b[1] if p or not self.phong else None
            except (TypeError, ValueError, IndexError, struct.error): pass
            try: self._chu_noi(s)
            except (TypeError, ValueError, IndexError, struct.error): pass
            self.moi = s; return s
        g.doc.doc = doc

    def _chu_noi(self, s):
        """20 s từ lúc boss gục, mỗi 50 ms: dòng chữ nổi (0x7bd328) + danh sách quà nhận được (0x7bd4d8), tìm dấu "nhận Rương Hero" trong bộ nhớ. Chỉ đọc, chỉ ghi lại phần đổi"""
        if s["man"] == 4 and (self.t_guc is None or s["t"] - self.t_guc > 25) and any(n["ma"] in ("N07", "N18") and n["guc"] for n in s["nguoi"]): self.t_guc = s["t"]
        if self.t_guc is None or s["t"] - self.t_guc > 20 or s["t"] - self.t_chu < 0.05: return
        self.t_chu = s["t"]; d = self.g.doc; a, b = d.doc_nhieu([(d.goc + 0x7bd328, 24), (d.goc + 0x7bd4d8, 24)]); dau, n = d._vec_them(a, 0, 0x20, 64); z = d.doc_nhieu([(dau, 0x20 * n)])[0] if n else b""
        chu = [d._chu(z, 0x20 * i) for i in range(len(z or b"") // 0x20)]; x, y = struct.unpack_from("<2Q", b); qua = d.doc_nhieu([(x, min(y - x, 512))])[0] if y > x > 0x10000 else b""; moi = (chu, (qua or b"").hex())
        if moi != self.chu_cu: self.chu_cu = moi; self.g.su_kien("chu_noi", chu=chu, qua=moi[1], dai_qua=y - x)

    def mang(self):
        """{"ho": số khoảng hở > 0,25 s, "ho_max": s, "tre": độ trễ khứ hồi s}"""
        return {"ho": len(self.ho), "ho_max": max((x[1] for x in self.ho), default=0), "tre": self.moi and self.moi["tre_mang"] and round(self.moi["tre_mang"], 3)}

    def _luoi_to(self):
        """lưới cỡ bất kỳ (map thưởng 19 x 19): [chuỗi từng hàng] hoặc None"""
        d = self.g.doc; dau, n = d._vec_them(d.doc_nhieu([(d.goc + 0x7bb3f0, 16)])[0], 0, 24, 40)
        if not n: return None
        b = d.doc_nhieu([(dau, 24 * n)])[0]; h = [struct.unpack_from("<2Q", b, 24 * i) for i in range(n)]
        if len({y - x for x, y in h}) != 1 or not 0 < h[0][1] - h[0][0] <= 160: return None
        L = ["".join(str(v) if v in (0, 1, 2) else "1" for v in struct.unpack(f"<{len(b) // 4}i", b)) for b in d.doc_nhieu([(x, y - x) for x, y in h]) if b]
        if len(L) == n: self.g.su_kien("luoi_thuong", luoi=L); return L

    def _ghi(self, d):
        doi = {k: b.hex() for k, b in d["tinh"].items() if self.cu.get(k) != b}; vec = {k: [b.hex() for b in v] for k, v in d["vec"].items() if self.cu.get("v" + k, []) != v}
        chu = d["chu"] if self.cu.get("chu") != d["chu"] else None
        self.cu.update(d["tinh"]); self.cu.update({"v" + k: v for k, v in d["vec"].items()}); self.cu["chu"] = d["chu"]
        if doi or vec or chu: self.g.su_kien("tho_boss", **({"tinh": doi} if doi else {}), **({"vec": vec} if vec else {}), **({"chu": chu} if chu else {}))


class CanhPhim:
    """hướng GAME đang nhận khác hướng bot giữ > 1 s. (0, 0) = game nuốt phím -> "nuot" (bấm lại, chơi tiếp). Hướng khác hẳn -> "thu": nhả hết phím 0,4 s; game vẫn
    nhận hướng = người dùng đang bấm -> "nguoi_dung"; hết nhận = phím kẹt, chơi tiếp. Người dùng chỉ mở cửa sổ lên XEM thì không có gì xảy ra."""
    def __init__(self): self.t = self.thu = None
    def xet(self, s, m, mong, now):
        hn = s.get("huong_nhan")
        if hn is None or s["gio"] < 0.5 or m is None or m["nhot"] or m["guc"]: self.t = self.thu = None; return None
        if self.thu is not None:
            if now - self.thu < 0.4: return "cho"
            self.t = self.thu = None; return "nguoi_dung" if tuple(hn) != (0, 0) else "ket"
        if tuple(hn) == mong: self.t = None; return None
        self.t = self.t or now
        if now - self.t <= 1.0: return None
        if tuple(hn) == (0, 0): self.t = None; return "nuot"
        self.thu = now; return "thu"


class VongSan(VongBoss):
    """VongBoss + đếm đúng số lần DÍNH: nao/choi.py coi mọi lần khiên bật là khiên tự động (= dính). Khiên tay / Khiên đội (mình bấm trong 0,6 s, hoặc của
    đồng đội: còn > 3,2 s), hoặc trận không mang khiên tự động nào (phòng Đại chiến luôn vậy) thì không tính, chỉ ghi "khien_tay"."""
    KHIEN = ("shield", "shieldplus", "tshield"); t_khien = -9.0; co_auto = False

    def __init__(self, dk, cs, ten, su_kien, **k):
        def sk(loai, **kw):
            if loai == "dung_mon" and kw.get("mon") in self.KHIEN and self.ban.mau is not None: self.t_khien = self.ban.mau.t
            su_kien(loai, **kw)
        super().__init__(dk, cs, ten, sk, **k)

    def _phim_la(self, s, now): pass                             # CanhPhim trong Nick.choi lo

    def _ghi(self, mau, q, sks, now):
        m = self.ban.minh; ms = next((n["khien_ms"] for n in (self.nao.tt.s or {}).get("nguoi") or () if n["minh"]), 0) if m.khien and not self.tt_cu[1] else 0
        tui = (self.nao.tt.s or {}).get("tui") or {}; het_auto = bool(tui) and not tui.get("autoshield") and not tui.get("cautoshield") and not self.co_auto
        self.co_auto = self.co_auto or bool(tui.get("autoshield") or tui.get("cautoshield"))      # số khiên tự động cập nhật trễ: từng có thì không kết luận theo số 0
        if m.khien and not self.tt_cu[1] and (het_auto or now - self.t_khien < 0.6 or ms > 3200): self.tt_cu = (self.tt_cu[0], m.khien); self.sk("khien_tay", doi=ms > 3200)
        super()._ghi(mau, q, sks, now)


class NhomTui:
    """phần chung của 2 lớp nhặt khi nhóm có 3 nick trở lên (nhat_hut.ChiaNhieu). nhom = tên theo thứ tự (nick đánh đầu), tam = px ăn được món của từng nick"""
    uu_tien = ()                                                # hàng (trong nhom) của các nick được ưu tiên vàng lẻ; trống = chia như cũ (nick đánh trước)
    nhom = (); tam = (); cn = None; hang = 0; la_chinh = None            # la_chinh: nick đánh thật sự (nao.danh của nick phụ bật tạm lúc sắp hết giờ, Nick._vao_danh)
    def giao(self, ban, san, now, con):
        """-> ([túi | None] của từng nick, [(x, y) | None] của từng nick)"""
        if self.cn is None: self.cn = ChiaNhieu(self.tam)
        ng = {n["ten"]: n for n in (self.nao.tt.s or {}).get("nguoi") or ()}; vt = [None if (n := ng.get(t)) is None or n["guc"] or n["nhot"] else (n["x"], n["y"]) for t in self.nhom]
        le = {(d.c, d.r): GIA[d.ma] for d in ban.mau.do if d.ma in GIA and d.r * 15 + d.c not in self.tui_guc}; cu, self.le_cu = getattr(self, "le_cu", {}) if self.cn.biet or self.cn.kh else {}, le; self.da = getattr(self, "da", None) if cu else None; self.da = self.da or [0.0] * len(self.nhom)
        for p in cu.keys() - le.keys():                          # món vừa mất: tính cho nick gần nhất (đếm chừng, để biết ai đang được ít)
            g = min(((math.hypot(p[0] * 40 + 20 - v[0], p[1] * 40 + 20 - v[1]), k) for k, v in enumerate(vt) if v), default=(999, 0))
            if g[0] < 150: self.da[g[1]] += cu[p]
        trong = {(i % 15, i // 15) for i in range(195) if ban.luoi[i] == "0" and i not in san.bong}; o = lambda i: (i % 15, i // 15)
        return self.cn.chia([(d.c, d.r) for d in ban.mau.do if d.ma == 35 and d.r * 15 + d.c in self.tui_guc], vt, now, trong, [7.5 if t >= 8 else 5.8 if t == 7 else 5.0 for t in ((ng.get(x) or {}).get("toc") or 6 for x in self.nhom)], con, [o(i) for i in self.tui_guc]), vt      # tốc nick khác chỉ đọc được tới 8 (mình 10 thì nick kia thấy 8): gộp từ 8 trở lên là 1 mức để các tiến trình ra cùng phép chia


class NhatTui(NhomTui, NhatVang):
    """nick KHÔNG mang pet hút trong nhóm 3 nick trở lên: chạy tới tận ô túi được giao, xong mới nhặt món lẻ như cũ"""
    def __init__(self, nao, cfg, sk): self.nao = nao; super().__init__(cfg, sk)
    def xoa(self): super().xoa(); self.cn = None
    def tui_cua_minh(self, ban, san, chinh=True, now=None, toi=None, v=None):
        if self.t_chet is None: return super().tui_cua_minh(ban, san, chinh, now, toi, v)
        m = self.giao(ban, san, now, self.cfg["giay_nhat"] - (now - self.t_chet))[0][self.hang]; return m and m[1] * 15 + m[0]


class NhatHut(NhomTui, NhatVang):
    """5 s sau khi boss gục với pet hút vàng: đi theo đường quét 3 ô của nhat_hut.py. Chìa khoá (99, mở map thưởng) chưa thấy pet hút: nick gần hơn tới tận ô.
    Ô đích vẫn phải nằm trong danh sách ô an toàn kq.sach của não (bóng còn trên sàn sau khi boss gục)"""
    def __init__(self, nao, cfg, sk): self.nao = nao; self.hut = None; super().__init__(cfg, sk)
    vong = None; GIA_TUI = 60            # túi đỏ lúc gục (Rương Hero, người dùng: 100.000 vàng): hơn mọi món lẻ quanh đó
    def xoa(self): super().xoa(); self.hut = self.vong = None; self.ct = ChiaTui(); self.cn = None

    def tui_cua_minh(self, *a, **k): return None if self.t_chet is not None else super().tui_cua_minh(*a, **k)
    def ung_vien(self, ban, kq, nen, now, goc, co_viec, tui):
        if self.t_chet is None: return super().ung_vien(ban, kq, nen, now, goc, co_viec, tui)
        m = ban.minh; o = (int(m.x // 40), int(m.y // 40)); san = self.nao.san; con = self.cfg["giay_nhat"] - (now - self.t_chet); chinh = self.nao.danh if self.la_chinh is None else self.la_chinh; diem = co_viec + self.cfg["diem_tui"]
        dd = next((n for n in ban.may if n.song and not n.guc and not n.nhot and n.id in self.dong_doi), None); ob = dd and (int(dd.vt[0] // 40), int(dd.vt[1] // 40))
        nhieu = len(self.nhom) > 2; chia = None
        if nhieu: giao, vt = self.giao(ban, san, now, con); dau = self._lo_chia(ban, giao, vt); ob = next((v for k, v in enumerate(vt) if v and k != self.hang), None); ob = ob and (int(ob[0] // 40), int(ob[1] // 40))      # ob: nick đánh, hoặc nick phụ đầu nếu mình là nick đánh
        for d in () if nhieu and dau != self.hang else ban.mau.do:      # 3 nick trở lên: 1 nick lo chìa khoá (_lo_chia)
            if d.ma == 99 and d.r * 15 + d.c in kq.sach:
                a = abs(d.c - o[0]) + abs(d.r - o[1]); b = abs(d.c - ob[0]) + abs(d.r - ob[1]) if ob and not nhieu else 99
                if nhieu and giao[self.hang] and kq.sach[d.r * 15 + d.c] - now > a * 40 / san.v + 0.15: continue      # còn túi phải lấy thì không đứng chờ tia ở ô chìa
                if (a, not chinh) < (b, chinh) and kq.sach[d.r * 15 + d.c] - now > max(0.4, a * 40 / san.v + 0.25) and con > 2.5: chia = (d.c, d.r); continue      # ô chìa còn lâu mới hết tia: quét vàng quanh đó đã, đừng đứng lắc chờ (122042: mất 1,4 s)
                if (a, not chinh) < (b, chinh): return [(nen.get(d.r * 15 + d.c, 0.0) + 2 * diem, "vang", d.r * 15 + d.c, "chìa khoá", None)]
        trong = {(i % 15, i // 15) for i in range(195) if ban.luoi[i] == "0" and i not in san.bong and (chia is None or abs(i % 15 - chia[0]) + abs(i // 15 - chia[1]) <= 3)} | {o}
        if self.hut is None: self.hut = DiHut({})
        self.hut.di = {(c, r): tuple(x for x in ((c + 1, r), (c - 1, r), (c, r + 1), (c, r - 1)) if x in trong) for c, r in trong}
        if nhieu: d, mon = self._duong_nhieu(ban, san, now, o, con, trong, giao, vt, ob)
        else: d, mon = self._duong_hai(ban, san, now, o, con, trong, dd, ob, m, chinh)
        return self._di(d, mon, o, kq, nen, now, diem, san)

    @staticmethod
    def _lo_chia(ban, giao, vt):
        """nick nào đi lấy chìa khoá: nick gần nhất trong số KHÔNG còn túi phải lấy; ai cũng còn túi thì chỉ nick đứng cách <= 2 ô tiện chân lấy. -1 = chưa ai.
        Rương quý hơn chìa: 032003 MxD đứng chờ ô chìa 3,1 s rồi mới đi lấy túi, trúng túi thường, không kịp tới túi thứ hai"""
        c = next(((d.c, d.r) for d in ban.mau.do if d.ma == 99), None)
        if c is None: return -1
        ds = sorted((abs(int(v[0] // 40) - c[0]) + abs(int(v[1] // 40) - c[1]), k) for k, v in enumerate(vt) if v)
        return next((k for a, k in ds if giao[k] is None), ds[0][1] if ds and ds[0][0] <= 2 else -1)

    def _duong_nhieu(self, ban, san, now, o, con, trong, giao, vt, ob):
        """3 nick trở lên. Nick phụ: lấy xong túi được giao rồi mới nhặt món lẻ. Nick đánh: túi được giao + món lẻ, trừ phần nằm quanh đường các nick phụ sắp chạy"""
        le = {(x.c, x.r): GIA[x.ma] for x in ban.mau.do if x.ma in GIA and x.r * 15 + x.c not in self.tui_guc}; toi = giao[self.hang]; buoc = max(1, con * san.v / 40)
        if self.uu_tien: return self._duong_uu_tien(now, o, con, giao, vt, le, toi, buoc)
        if self.hang and toi: mon = {toi: self.GIA_TUI}; return self.hut.cho(o, mon, buoc, now, None, True, None, frozenset({toi})), mon
        mon = {**le, toi: self.GIA_TUI} if toi else le; a = giao[0]; ob = ob if ob in trong else None
        if self.hang: return self.hut.cho(o, mon, buoc, now, ob, False, {**le, a: self.GIA_TUI} if a else le), mon
        hen = [(p, g) for v, g in zip(vt[1:], giao[1:]) if v and g and (p := (int(v[0] // 40), int(v[1] // 40))) in trong]; return self.hut.cho(o, mon, buoc, now, ob, True, None, frozenset({toi} if toi else ()), hen), mon

    def _duong_uu_tien(self, now, o, con, giao, vt, le, toi, buoc):
        """vàng lẻ dồn cho các nick ưu tiên (hệ số vàng của họ cao gấp 3-4 lần nick đánh, đo 12 trận 20/12), giữa họ thì nick đang được ít chọn trước; nick còn lại chỉ lo túi được giao và món mà họ không quét kịp. 2 s cuối thì ai gần cứ nhặt: sạch sân quan trọng hơn"""
        ut = [k for k in self.uu_tien if vt[k]]; giay = int(now)
        if getattr(self, "tt_giay", None) != giay: self.tt_giay = giay; self.tt = sorted(ut, key=lambda k: (round(self.da[k] / 8), k))
        tt = [k for k in self.tt if k in ut]; truoc = tt[:tt.index(self.hang)] if self.hang in tt else tt; di = self.hut.di

        def tru():
            bo = frozenset()
            for k in truoc:
                p = (int(vt[k][0] // 40), int(vt[k][1] // 40)); b = max(1, int(con * self.V_SAM))
                if p in di: bo |= quet((duong_qua(di, p, giao[k], le, b, 12, bo) if giao[k] else []) or duong_hut(di, p, le, b, 12, bo))
            return bo
        if self.hang in ut and toi: mon = {toi: self.GIA_TUI}; return self.hut.cho(o, mon, buoc, now, None, True, None, frozenset({toi})), mon
        mon = {**le, toi: self.GIA_TUI} if toi else le
        return self.hut.cho(o, mon, buoc, now, None, True, None, frozenset({toi} if toi else ()), None, tru if truoc else None, tuple(truoc), self.hang in ut or con < 2.0), mon
    V_SAM = 7.0                                                  # ô / giây dự tính cho nick ưu tiên (có Sâm lúc boss gục)

    def _duong_hai(self, ban, san, now, o, con, trong, dd, ob, m, chinh):
        mon = {(x.c, x.r): GIA[x.ma] for x in ban.mau.do if x.ma in GIA}; tui = [p for p in mon if p[1] * 15 + p[0] in self.tui_guc]; vt = [(m.x, m.y), dd and tuple(dd.vt[:2])]
        cua = self.ct.chia(tui, vt if chinh else vt[::-1], now, self.hut.di, san.v / 40, con, [(i % 15, i // 15) for i in self.tui_guc]); cua = cua if chinh else cua[::-1]
        op, hen = (ob, cua[1] - cua[0]) if chinh else (o, cua[0] - cua[1]); hen = (op, min(hen, key=lambda p: (buoc_toi_hut(self.hut.di, op, p), p))) if hen and op in trong else None
        mon, mon_ban = ({p: self.GIA_TUI if p in c else g for p, g in mon.items() if p in c or p not in tui} for c in cua)
        d = self.hut.cho(o, mon, max(1, con * san.v / 40), now, ob if ob in trong else None, chinh, mon_ban, cua[0], hen); return d, mon

    def _di(self, d, mon, o, kq, nen, now, diem, san):
        i = d.index(o) if o in d else 0
        ds = [(k, p) for k, p in enumerate(d[i + 1:i + 6], 1) if p[1] * 15 + p[0] in kq.sach]; ra = lambda p, chu: [(nen.get(p[1] * 15 + p[0], 0.0) + diem, "vang", p[1] * 15 + p[0], chu, None)]
        gi = lambda p: self.hut.gia_duong([p], mon) - self.hut.gia_duong([o], mon) * 0.5
        if self.vong and self.vong != o and (q := self.vong[1] * 15 + self.vong[0]) in kq.sach and kq.sach[q] - now <= 1.2 and gi(self.vong) > 1: return ra(self.vong, "vòng qua chỗ khác hút vàng")      # đã chọn đi vòng thì đi cho tới, đổi đích mỗi nhịp là giật tại chỗ
        self.vong = None
        for k, p in ds:                                          # ô gần nhất trên đường mà tới được NGAY. Ô sắp có tia thì kq.sach = giờ tia tan: đưa làm đích là đứng đợi 2-3 s (125256, 130313), trong khi chạy ngang chỉ mất 0,2 s
            if kq.sach[p[1] * 15 + p[0]] - now <= k * 40 / san.v + 0.3: return ra(p, "quét vàng bằng pet hút")
        tot = (0.0, None)
        for q, t in kq.sach.items():                             # đường định đi bị chặn: chỗ khác tới được ngay mà hút được nhiều
            p = (q % 15, q // 15)
            if p != o and t - now <= 1.2: g = gi(p) / (t - now + 0.3); tot = max(tot, (g, p), key=lambda z: z[0])
        self.vong = tot[1]; return ra(tot[1], "vòng qua chỗ khác hút vàng") if tot[1] else ra(ds[0][1], "đợi tia tan") if ds else []


class Nick:
    def __init__(self, pid, ten):
        self.pid, self.ten = pid, ten; self.t = phong.Tab(pid, ten); self.g = self.ng = self.dk = None; self.file = None; self.q = queue.Queue()
        threading.Thread(target=self._doc_lenh, daemon=True).start()

    def _doc_lenh(self):
        for l in sys.stdin:
            try: self.q.put(json.loads(l))
            except ValueError: pass
        self.q.put({"lenh": "het"})

    # ---- bộ ghi ----
    def mo(self, file=None, **k):
        if file and not file.endswith(".gz"): file = f"{file}_{self.ten}.jsonl.gz"
        self.dong(); self.file = file; self.g = BoGhi(self.pid, file); self.ng = NguonSan(self.g); self.dk = DieuKhien(self.pid, ghi=self.g.phim)
        s = self.ng.moi if self.cho(lambda s: self.g.s is not None, 5) else None; self.g.su_kien("gio_may", wall=time.time(), nick=self.ten); return {"ok": s is not None, "man": s and s["man"]}

    def dong(self, xoa=False, **k):
        if self.dk: self.dk.dong()
        if self.g: self.g.dong()
        if xoa and self.file and os.path.exists(self.file): os.remove(self.file)
        self.g = self.ng = self.dk = None; return {"ok": True}

    def nhom(self, ds, **k):
        global DONG_DOI
        DONG_DOI = tuple(ds); return {"ok": self.ten in DONG_DOI}

    def man(self): return self.ng.moi["man"] if self.ng and self.ng.moi else None
    def ban(self):
        s, v = self.g.s, self.ng.vung
        return nhan_ban(s, v, DONG_DOI) if s and v and s["man"] == 4 and s["nguoi"] else ("chua_ro", "chưa có dữ liệu trận")

    def tt(self, **k):
        s = self.g.s; p = self.ng.phong; loai, ly = self.ban() if s["man"] == 4 else (None, None)
        return {"ok": True, "man": s["man"], "xong": s["xong"], "pet": {t: self.pet(t) for t in DONG_DOI}, "gio": round(s["gio"], 2), "ban": loai, "ly_do": ly, "chu": (self.ng.vung or {}).get("chu"), "nguoi": [(n["ten"], n["bong"], n["suc"], n["toc"]) for n in s["nguoi"]] if s["man"] == 4 else None,
                "phong": p and p.get("room") and {"ma": p["room"]["code"], "state": p["room"]["state"], "map": p["room"]["map"], "mode": p["room"]["mode"], "boss": p["room"]["boss"], "nguoi": [(x["name"], x["ready"], x["team"], x["cid"]) for x in p["players"]]}}

    # ---- ngoài trận: chờ theo SỰ KIỆN bộ nhớ, không ngủ cố định ----
    def moc(self, ten, **k): self.g.su_kien("moc", viec=ten, **k)
    def cho(self, dk, han):
        """thăm dò ~1 ms tới khi dk(mẫu mới nhất) đúng"""
        het = time.perf_counter() + han
        while True:
            s = self.ng.moi
            if s is not None and dk(s): return True
            if time.perf_counter() > het: return False
            time.sleep(0.001)

    def lam(self, viec, duoc, con, lai=0.25, han=3.0, ten=""):
        """làm `viec()` rồi chờ duoc(s); sau `lai` giây chưa được mà con(s) vẫn đúng (trạng thái CHƯA đổi, đọc ngay trước khi bấm) thì làm lại"""
        het = time.perf_counter() + han; n = 0
        while time.perf_counter() < het:
            if duoc(self.ng.moi): return True
            if con(self.ng.moi): viec(); n += 1; self.moc(ten, lan=n)
            if self.cho(duoc, lai): return True
        log("KHÔNG ĐƯỢC:", ten, "sau", n, "lần; màn, hộp:", self.ng.moi["man"], self.ng.moi["hop"]); self._anh_ket(ten); return False

    def _anh_ket(self, ten):
        """chụp lại màn lúc kẹt: ban_ghi/ket/<nick>_<giờ>_<việc>_<màn>_<hộp>.jpg"""
        s = self.ng.moi; a = self.t.chup(); d = os.path.join(D, "ban_ghi", "ket"); os.makedirs(d, exist_ok=True)
        if a is not None: cv2.imwrite(os.path.join(d, f"{self.ten}_{time.strftime('%H%M%S')}_{ten}_{s['man']}_{s['hop']}.jpg"), a)

    def _bam(self, *xy): return lambda: self.t.bam(*xy)
    def _phim(self, ma): return lambda: self.dk.p.bam(ma, .035)

    def ve_sanh(self, **k):
        """nhanh: phòng -> ← ; trận -> thoat(); hộp đang mở -> Esc. Màn lạ mới dùng đường chậm nhìn ảnh"""
        for _ in range(4):
            s = self.ng.moi
            if s["man"] == 4: self.thoat(); continue
            if s["hop"] and not self.lam(self._phim(ESC), lambda s: not s["hop"], lambda s: s["hop"] and s["man"] != 4, ten="esc"): break
            if self.ng.moi["man"] == 2: return {"ok": True}
            if s["man"] == 3 and self.cho(lambda s: s["man"] != 3, 0.4): continue      # vừa rời trận: phòng có thể tự tan. Bấm ← đúng lúc đó là bấm ← của SẢNH, văng ra màn chọn kênh (20/12 02:11, 02:12 xyztt)
            if s["man"] == 3 and self.lam(self._bam(116, 615), lambda s: s["man"] == 2, lambda s: s["man"] == 3 and not s["hop"], 0.5, ten="roi_phong"): return {"ok": True}
        log("về sảnh đường chậm"); return {"ok": self.t.ve_sanh() and self.cho(lambda s: s["man"] == 2, 5)}

    def tao_phong(self, giu=0, **k):
        """sảnh -> TẠO PHÒNG -> Enter (thẻ chọn sẵn là Đại chiến của lần trước); không ra chế độ FFA thì về đường chậm chọn đúng thẻ"""
        self.da_f5 = False
        if not self.lam(self._bam(285, 113), lambda s: s["hop"] == 7, lambda s: s["man"] == 2 and not s["hop"], ten="nut_tao_phong"): return {"ok": False, "ly_do": "không mở được bảng TẠO PHÒNG"}
        self.ng.phong = None
        if not self.lam(self._phim(ENTER), lambda s: s["man"] == 3, lambda s: s["hop"] == 7, 0.4, ten="enter_tao"): return {"ok": False, "ly_do": "Enter không tạo phòng"}
        if not self.cho(lambda s: self.ma_phong()[1] == [self.ten], 2): return {"ok": False, "ly_do": "không đọc được phòng mới"}
        r = self.ng.phong["room"]
        if r["mode"] != "FFA" or r["mob"]:
            log("phòng không phải Đại chiến:", r["mode"], r["mob"]); ok = tim.tao_phong_dc(self.t) is not False and self.cho(lambda s: self.ma_phong()[1] == [self.ten], 3); r = self.ng.phong["room"]
            if not ok or r["mode"] != "FFA": return {"ok": False, "ly_do": f"chế độ {r['mode']}"}
        self.moc("co_phong")
        if giu: threading.Thread(target=self._canh_phong, args=(r["code"], int(giu)), daemon=True).start()
        return {"ok": True, "ma": r["code"]}

    LAU_PHONG = 3.0; khoa_bam = threading.Lock(); da_f5 = False
    def _canh_phong(self, ma, giu):
        """chủ phòng: ở phòng chờ quá LAU_PHONG giây mà chưa F5 thì khoá mọi ô trống, chừa `giu` ô đầu cho nick mình (người dùng 20/12). Phòng Đại chiến: bấm TRÁI ô trống = khoá ô (chuột phải = thêm máy); json phòng: room.closed"""
        t0 = time.perf_counter(); o_day = lambda: self.ng and self.ng.moi["man"] == 3 and not self.da_f5 and self.ma_phong()[0] == ma
        while time.perf_counter() - t0 < self.LAU_PHONG:
            if not o_day(): return
            time.sleep(0.05)
        dau = self.ng.phong["room"].get("closed"); khoa = 0
        for i in range(7, giu - 1, -1):
            with self.khoa_bam:
                if not o_day() or self.ng.moi["hop"] or len(self.ma_phong()[1]) > i: break
                cu = self.ng.phong["room"].get("closed"); self.t.bam(75 + 106 * (i % 4), 175 if i < 4 else 318); khoa += self.cho(lambda s: self.ng.phong["room"].get("closed") != cu, 0.5)
        gui(tin="khoa_o", so_o=khoa, closed=[dau, self.ng and self.ng.phong["room"].get("closed")])

    def pet(self, ten=None):
        """mã pet đang mang, đọc trong phòng chờ, vd "PET:Pet051@3"; None = chưa đọc được"""
        p = next((x for x in (self.ng.phong or {}).get("players") or () if x["name"] == (ten or self.ten)), None)
        return next((str(y) for y in (p or {}).get("deco") or () if "PET" in str(y)), None)

    def ma_phong(self):
        p = self.ng.phong
        try: return p["room"]["code"], [x["name"] for x in p["players"]], all(x["ready"] for x in p["players"]), p["room"]["state"]
        except (TypeError, KeyError): return None, [], False, None

    def mo_ma(self, **k):
        """mở sẵn hộp nhập số phòng (làm song song lúc nick kia tạo phòng): CÀI ĐẶT (hộp 11) -> Cài đặt (32) -> Vào bằng mã (8)"""
        for hop, xy, truoc in ((11, (53, 615), 0), (32, (80, 504), 11), (8, (437, 328), 32)):
            if self.ng.moi["hop"] == 8: break
            if not self.lam(self._bam(*xy), lambda s: s["hop"] == hop, lambda s: s["man"] == 2 and s["hop"] == truoc, ten=f"hop_{hop}"):
                self.lam(self._phim(ESC), lambda s: not s["hop"], lambda s: s["man"] == 2 and s["hop"], ten="esc"); return {"ok": False, "ly_do": f"không mở được hộp {hop}"}
        return {"ok": self.ng.moi["hop"] == 8}

    def vao_ma(self, ma, **k):
        """gõ số phòng + Enter. CHỈ gõ khi hộp đang mở là hộp số phòng (id 8) và ảnh ghi "Số phòng"; phòng đòi mật khẩu / hộp khác: Esc, không gõ gì.
        Vào nhầm phòng người khác: ra ngay (19/12/2026: cú bấm mù từng mở ô mật khẩu phòng người lạ)"""
        so = "".join(c for c in ma if c.isdigit()); ly = ""
        for lan in range(3):
            if self.ng.moi["man"] == 2:
                if self.ng.moi["hop"] != 8 and not self.mo_ma()["ok"]: ly = "không mở được hộp số phòng"; continue
                a = self.t.cho(lambda a: thay(a, "o_so_phong"), 0.8)          # hộp mở trong bộ nhớ trước, vẽ ra màn trễ 0,03-0,1 s
                if a is None: ly = "hộp 8 nhưng không thấy chữ Số phòng"; self._anh_ket("so_phong"); self._lat_the(); self.lam(self._phim(ESC), lambda s: not s["hop"], lambda s: s["hop"], ten="esc"); continue
                n = so_chu(a)
                if n > 1: [self.dk.p.bam(51, .02) for _ in range(n + 1)]
                go = so if ma.startswith("R") or lan == 1 else ma      # phòng "S41" phải gõ cả chữ, gõ "41" thì không vào được (20/12: 5 / 5 lần vào được khi gõ đủ); phòng "R413" gõ số là đủ
                chuot.go_chu(self.t.cmd, go); self.moc("go_ma", lan=lan, go=go)
                if not self._du_chu(len(go)): ly = "gõ số phòng không vào đủ"; self.lam(self._phim(ESC), lambda s: not s["hop"], lambda s: s["hop"], ten="esc"); continue
                self.dk.p.bam(ENTER, .035); self.moc("enter_ma")
                self.cho(lambda s: s["man"] == 3 or s["hop"] not in (0, 8), 1.5)
                if self.ng.moi["man"] == 2: ly = f"hộp {self.ng.moi['hop']} sau khi nhập mã"; self.lam(self._phim(ESC), lambda s: not s["hop"], lambda s: s["hop"], ten="esc"); continue
            if self.ng.moi["man"] == 3:
                if self.cho(lambda s: self.ma_phong()[0] == ma and self.ten in self.ma_phong()[1], 1.0): self.moc("trong_phong"); return {"ok": True, "lan": lan, "ma": ma}
                ly = f"vào nhầm {self.ma_phong()[0]}, cần {ma}: ra"; log(ly); self.ve_sanh()
        return {"ok": False, "ly_do": ly}

    def _lat_the(self):
        """bảng quà "NHẬN KỸ NĂNG: hãy lật 1 thẻ" (miễn phí, hiện ở sảnh sau vài trận, 20/12 .Marcelina) che mọi hộp khác: lật thẻ giữa rồi bấm nút dưới cho nó đóng"""
        a = self.t.chup()
        if a is None or float(cv2.matchTemplate(a[270:320, 280:510], MAU["lat_the"], cv2.TM_CCOEFF_NORMED).max()) < 0.8: return False
        self.t.bam(399, 413); time.sleep(1.2); self._anh_ket("lat_the_1"); self.t.bam(397, 483); time.sleep(0.6); self._anh_ket("lat_the_2"); return True

    def _du_chu(self, n, han=0.4):
        het = time.perf_counter() + han
        while time.perf_counter() < het:
            if so_chu(self.t.chup()) in (n, n + 1): return True          # + 1: con trỏ nhập nhấp nháy
        return False

    GIA_DOI = {0: 1, 1: 2, 5: 0}                                  # ô màu -> "team" trong json phòng (20/12: đỏ 1, vàng 2, lam 0); màu khác học từ lần bấm đầu
    def mau_doi(self, o, **k):
        """chọn ô màu đội thứ o (0 đỏ, 1 vàng, 2 cam, 3 lá, 4 ngọc, 5 lam, 6 tím, 7 hồng; SANH.md) ở phòng chờ, TRƯỚC khi sẵn sàng. Đang đúng màu thì không bấm. Không được thì báo, không làm hỏng vòng"""
        toi = lambda: next((p["team"] for p in (self.ng.phong or {}).get("players") or () if p["name"] == self.ten), None)
        bam = 0; dung = lambda: toi() is not None and toi() == self.GIA_DOI.get(o)
        if not self.cho(lambda s: toi() is not None, 0.5): return {"ok": True, "doi": None, "dung": False, "bam": 0}
        while not dung() and bam < 2 and self.ng.moi["man"] == 3 and not self.ng.moi["hop"] and not self.toi_san_sang():      # đã sẵn sàng (ô TỰ ĐỘNG đang bật) thì game không cho đổi màu: bỏ qua, khỏi phí ~0,9 s / vòng (20/12 10:55)
            cu = toi()
            with self.khoa_bam: self.t.bam(505 + 36 * o, 331); bam += 1; self.cho(lambda s: toi() != cu, 0.5)
            if o not in self.GIA_DOI and (toi() != cu or bam == 2): self.GIA_DOI[o] = toi()
        return {"ok": True, "doi": toi(), "dung": dung(), "bam": bam}

    def toi_san_sang(self): return next((bool(p["ready"]) for p in (self.ng.phong or {}).get("players") or () if p["name"] == self.ten), False)
    def san_sang(self, **k):
        """F5 ở nick khách = SẴN SÀNG (bật / tắt): chỉ bấm khi bộ nhớ ghi chưa sẵn sàng"""
        return {"ok": self.lam(self._phim(F5), lambda s: self.toi_san_sang(), lambda s: s["man"] == 3 and not s["hop"] and not self.toi_san_sang(), 0.5, 3, "san_sang")}

    def cho_du(self, ten, han=3, **k):
        """chủ: chờ thấy khách `ten` (1 tên hoặc danh sách) trong phòng và cả phòng đã sẵn sàng"""
        ten = {ten} if isinstance(ten, str) else set(ten); la = lambda: sorted(set(self.ma_phong()[1]) - ten - {self.ten, ""})      # tên rỗng = đọc trúng lúc gói phòng đang đổi, chưa phải người lạ
        for lan in range(3):
            ok = self.cho(lambda s: la() or ten <= set(self.ma_phong()[1]) and "" not in self.ma_phong()[1] and self.ma_phong()[2] and self.ma_phong()[3] == "WAITING", han)
            x = la()
            if not x: break
            if not self.cho(lambda s: la() != x, 0.4): return {"ok": False, "ly_do": f"NGƯỜI LẠ trong phòng {x}: không F5, bỏ phòng"}      # tên rác đọc trúng lúc gói phòng đang đổi ("Slot/Slot06_0040", 03:33) thì tự mất
        return {"ok": ok}

    def f5(self, **k):
        self.da_f5 = True
        with self.khoa_bam: pass                                  # cú khoá ô đang bấm dở thì đợi xong
        return {"ok": self.lam(self._phim(F5), lambda s: s["man"] == 4, lambda s: s["man"] == 3 and not s["hop"], 0.9, 6, "f5")}

    def nhan(self, han=6.0, goi=2, mo_san=False, **k):
        """mo_san: vừa vào trận là mở sẵn HỘP HỎI thoát (chưa xác nhận gì; gặp boss thì Esc đóng), song song lúc nhận bàn.
        nhận bàn NGAY khi gói dựng trận tới: cần danh sách người + vùng boss đọc SAU gói đó, và chữ ký không đổi qua `goi` gói trạng thái tiếp theo"""
        if mo_san and self.cho(lambda s: s["man"] == 4, han): threading.Thread(target=self._mo_hop_thoat, daemon=True).start()
        if not self.cho(lambda s: s["man"] == 4 and s["nguoi"], han): return {"ok": False, "ly_do": f"không vào trận, màn {self.ng.moi['man']}"}
        self.moc("co_nguoi"); dem = 0; cu = (None, None); t0 = time.perf_counter()
        while time.perf_counter() - t0 < han:
            s, v = self.ng.moi, self.ng.vung
            if s["man"] != 4: return {"ok": False, "ly_do": "rớt khỏi trận"}
            if v is None or self.ng.t_vung < 0 or s["goi"] == cu[0]: time.sleep(0.001); continue
            loai, ly = nhan_ban(s, v, DONG_DOI); dem = dem + 1 if loai == cu[1] else 0; cu = (s["goi"], loai)
            if loai == "boss" or (loai == "thuong" and dem >= goi): break
        self.moc("nhan_xong", loai=loai); return {"ok": True, "mang": self.ng.mang(), "ban": loai, "ly_do": ly, "chu": v["chu"] if v else None, "nguoi": [(n["ten"], n["ma"], n["bong"], n["suc"], n["toc"]) for n in s["nguoi"]], "gio": round(s["gio"], 2)}

    def o_lai(self, giay, **k):
        """bàn thường: đứng yên tới `giay` giây kể từ lúc vào trận (người dùng 20/12), không bấm phím nào. Thôi sớm khi thấy boss, có bóng trên sàn (bàn này nick mình không đặt: là của người lạ, ra luôn cho khỏi dính) hoặc rớt khỏi trận"""
        ly = "đủ giờ"; loai = "thuong"
        while time.perf_counter() - self.ng.t_tran < giay - 0.3:
            s, v = self.ng.moi, self.ng.vung
            if s["man"] != 4: ly = "rớt khỏi trận"; break
            loai, _ = nhan_ban(s, v, DONG_DOI) if v and s["nguoi"] else (loai, "")
            if loai == "boss": ly = "hiện boss"; break
            if s["bong"] or s["tia"] or any(n["minh"] and n["nhot"] for n in s["nguoi"]): ly = "có bóng trên sàn"; break
            time.sleep(0.02)
        if loai != "boss" and self.ng.moi["man"] == 4: self._mo_hop_thoat()      # mở sẵn hộp hỏi: lệnh thoat kế tiếp mọi nick chỉ còn Enter cùng lúc. Lệch nhau ~0,2 s là nick ra cuối được xử THẮNG (hộp 10), kẹt thêm ~5-9 s
        return {"ok": True, "ban": loai, "ly_do": ly, "o": round(time.perf_counter() - self.ng.t_tran, 2)}

    def _mo_hop_thoat(self): return self.lam(self._bam(*M.EXIT_XY), lambda s: s["hop"] == 24 or s["man"] != 4, lambda s: s["man"] == 4 and not s["hop"], ten="thoat_ra")
    def dong_hop(self, **k):
        """ở lại (boss / chưa rõ): đóng hộp hỏi thoát đã mở sẵn"""
        self.cho(lambda s: s["hop"] == 24, 0.15); return {"ok": self.lam(self._phim(ESC), lambda s: not s["hop"], lambda s: s["hop"] and s["man"] == 4, ten="esc_hop_thoat")}

    def _doi_thang(self):
        """nick khác ra trước hết thì mình được xử THẮNG: game hiện hộp 10 rồi tự đưa về phòng, lúc đó mọi cú bấm đều lạc chỗ (20/12 02:07-02:15: lạc sang màn chọn kênh). Không bấm gì, chờ"""
        s = self.ng.moi
        if s["man"] != 4 or not (s["xong"] or s["hop"] == 10): return False
        self.moc("doi_thang", hop=s["hop"]); t0 = time.perf_counter()
        for _ in range(3):                                # thử THOÁT RA thẳng từ màn THẮNG; chỉ trong 4 s đầu, sau đó game sắp tự đưa về phòng (bấm là lạc chỗ)
            if self.cho(lambda s: s["man"] != 4, 0.6) or time.perf_counter() - t0 > 4: break
            self.t.bam(*M.EXIT_XY); self.moc("thang_bam_thoat", hop=self.ng.moi["hop"])
            if self.cho(lambda s: s["man"] != 4 or s["hop"] == 24, 0.5) and self.ng.moi["hop"] == 24: self.dk.p.bam(ENTER, .035)
        ok = self.cho(lambda s: s["man"] != 4, 16); self.moc("het_thang", sau=round(time.perf_counter() - t0, 2)); return ok

    def thoat(self, **k):
        """THOÁT RA (hộp 24) -> Enter / ĐỒNG Ý. Cú bấm (717, 609) chỉ khi bộ nhớ ghi đang trong trận và chưa có hộp nào"""
        t0 = time.perf_counter()
        self.cho(lambda s: s["hop"] == 24, 0.12)                         # hộp có thể đang được mở sẵn
        if self._doi_thang(): return {"ok": True, "mang": self.ng.mang(), "man": self.ng.moi["man"], "thang": True, "ms": [0, round(1000 * (time.perf_counter() - t0))]}
        if not self._mo_hop_thoat(): return {"ok": False, "ly_do": "không mở được hộp thoát"}
        t1 = time.perf_counter(); self.moc("hop_thoat")
        for lan in range(4):                             # bình thường rời trận ~0,6 s sau Enter. 20/12 02:07: sau Enter hiện hộp 10, đứng kẹt tới hết giờ -> Esc rồi làm lại
            if self.lam(self._phim(ENTER), lambda s: s["man"] != 4, lambda s: s["man"] == 4 and s["hop"] == 24 and not s["xong"], 0.03, 1.8, "enter_thoat"): break
            if self._doi_thang(): break
            h = self.ng.moi["hop"]; self.moc("thoat_ket", hop=h, xong=self.ng.moi["xong"])
            if h not in (0, 24): self.lam(self._phim(ESC), lambda s: not s["hop"] or s["man"] != 4, lambda s: s["hop"] not in (0, 24) and s["man"] == 4, ten="esc_thoat_ket")
            if self.ng.moi["man"] == 4 and not self._mo_hop_thoat(): break
        return {"ok": self.cho(lambda s: s["man"] in (2, 3), 1), "mang": self.ng.mang(), "man": self.ng.moi["man"], "ms": [round(1000 * (t1 - t0)), round(1000 * (time.perf_counter() - t1))]}

    # ---- trong trận ----
    def _vong(self):
        v = VongSan(self.dk, None, "ĐANG CHƠI", self.g.su_kien, dong_doi=tuple(x for x in DONG_DOI if x != self.ten), danh=self.ten == DONG_DOI[0])
        v.nao.co_pet = v.nao.danh and (self.pet() or "").startswith(THUY_LONG)
        if hasattr(v, "pet_phong"): v.pet_phong = self.pet() or ""      # não mới tự xét pet theo chuỗi này mỗi nhịp
        if (self.pet() or "").startswith(PET_HUT): v.nao.nv = NhatHut(v.nao, v.nao.nv.cfg, v.nao.nv.sk)
        elif len(DONG_DOI) > 2: v.nao.nv = NhatTui(v.nao, v.nao.nv.cfg, v.nao.nv.sk)
        v.nao.nv.la_chinh = self.ten == DONG_DOI[0]
        if len(DONG_DOI) > 2: v.nao.nv.uu_tien = tuple(k for k, t in enumerate(DONG_DOI) if t in (self.vang or ()) or self.vang is None and k)
        if len(DONG_DOI) > 2: v.nao.nv.nhom = DONG_DOI; v.nao.nv.hang = DONG_DOI.index(self.ten); v.nao.nv.tam = tuple(ChiaNhieu.CHAC_HUT if (self.pet(t) or "").startswith(PET_HUT) else ChiaNhieu.CHAC_CHAM for t in DONG_DOI)
        if hasattr(bang_v, "noi_vong") and hasattr(v, "bm"):                # bảng V đang mở thì không đặt bóng hụt, không mở bảng lúc dở đòn, boss chết thì thôi Radar, Sâm + Radar + Kính đầu trận bấm liền 1 lần khoá (mon/bang_v.py)
            don = lambda: bool(v.nao.don.buoc or getattr(v.nao, "tieu", None) or v.nao.cua.xa_minh); gom = ("ginseng",) + (("radar",) if v.ts.get("dung_radar") else ()) + (("scanner",) if v.ts.get("dung_kinh") else ())
            try: bang_v.noi_vong(v, don, ngung=lambda: v.nao.t_chet is not None, gom=gom)
            except TypeError: bang_v.noi_vong(v, don)                        # mon/ đóng băng bản cũ
        return v      # không phải Thủy Long: không tính lượt pet cứu, bị nhốt là Kim ngay

    def _vao_danh(self, v):
        """nick phụ: trận còn <= self.vao giây mà boss chưa gục thì bật não ĐÁNH (chính não boss đang chạy: Sâm ngay, rồi Đinh / Bóng điều khiển / Phi tiêu / Keo / nối theo ô đồ thật của nick). Boss gục thì về lại nick phụ để nhặt túi"""
        n = v.nao
        if not self.vao or not hasattr(n, "d_boss") or not hasattr(n, "_gio_con"): return
        if self.da_vao:
            if n.danh and n.t_chet is not None: n.danh = False; n.d_boss = v.ts["diem"]
            return
        if n.danh or n.boss is None or n.t_chet is not None or v.ban.mau is None: return
        con = n._gio_con(v.ban)
        if con > self.vao: return
        n.danh = True; n.d_boss = {**v.ts["diem"], **v.tsb["diem"]}; self.da_vao = round(con, 1); goc = n._dat

        if self.giu_sam:                                        # đánh mà KHÔNG bấm Sâm (mỗi trận chỉ 1 cái): để dành cho _sam_guc lúc boss gục, chạy nhặt túi (người dùng 20/12 ~09:20)
            d = n.don; vt = d.vao_tran
            def vao_tran(now, *a):
                if d.goc is not None and d.sam is None: d.sam = now      # coi như lượt Sâm đã xong; don.xoa() đặt lại None thì vẫn giữ tiếp
                return vt(now, *a)
            d.vao_tran = vao_tran

        if self.sam_tre and not self.giu_sam:                   # bật Sâm muộn: nối tiếp Sâm của nick đánh chính cho lúc nào cũng có 1 nick đủ dame (người dùng 20/12 ~09:45)
            d2 = n.don; vt2 = d2.vao_tran; moc = []
            def vao_tran_tre(now, gio, minh, ds):
                if d2.goc is None or gio < 0.1: return vt2(now, gio, minh, ds)
                if not moc:
                    if gio < self.sam_tre or minh.get("nhot"): return True      # chưa tới giờ / đang bị nhốt: coi như xong lượt Sâm, Radar và đòn vẫn chạy
                    moc.append(gio); d2.goc = tuple(max(a, minh.get(k, 0)) for a, k in zip(d2.goc, ("bong", "suc", "toc")))      # chỉ số đã tăng nhờ nhặt đồ: lấy mốc mới, kẻo tưởng Sâm đã ăn
                return vt2(now, gio, minh, ds)
            d2.vao_tran = vao_tran_tre

        def dat(x, y, h, i0, *a):
            q = goc(x, y, h, i0, *a)
            return (q[0], False, "bit_dong_doi") if q[1] and self._bit_ban(n, i0) else q
        if not self.danh_chinh: n._dat = dat                    # nick đánh chính: y hệt MxD, không có lớp chặn này (người dùng 20/12 ~09:40)
        self.g.su_kien("vao_danh", con=self.da_vao, so_nhot=n.so_nhot, tui=dict(n.don.tui)); gui(tin="vao_danh", con=self.da_vao, boss_nhot=n.so_nhot)

    @staticmethod
    def _bit_ban(n, i0):
        """thả bóng ở ô i0 thì có nick mình nào đang còn lối thành hết lối không (không còn ô nào ngoài mọi tia mà đi bộ tới được trong 7 ô)"""
        bong = {z[1] for z in n.td.bong}; tia = set().union(*(z[2] for z in n.td.bong)) if n.td.bong else set(); moi = set(n.phu(i0)[0])
        def con(o, chan, nguy):
            kc = {o: 0}; q = [o]
            for i in q:
                if i not in nguy: return True
                if kc[i] < 7:
                    for j in (i - 15, i + 15, *((i - 1,) if i % 15 else ()), *((i + 1,) if i % 15 < 14 else ())):
                        if 0 <= j < 195 and j not in kc and n.ban.luoi[j] == "0" and j not in chan: kc[j] = kc[i] + 1; q.append(j)
            return False
        for p in n.ban.may:
            if not p.song or p.guc or p.nhot or p.id not in n.nv.dong_doi: continue
            o = int(p.vt[1] // 40) * 15 + int(p.vt[0] // 40)
            if con(o, bong, tia) and not con(o, bong | {i0}, tia | moi): return True
        return False

    def _sam_guc(self, v, s, m):
        """boss vừa gục mà còn Nhân sâm: bấm ngay để chạy nhanh tới túi (tốc 6 -> 10, 15 s; người dùng 20/12: game cho dùng sau khi boss gục). Tối đa 3 lần bấm, cách nhau 0,35 s; ghi lại ăn sau bao lâu"""
        if not v.dang_nhat or self.sam_xong or m["nhot"] or not hasattr(v, "_gui"): return
        now = s["t"]; n = (s.get("tui") or {}).get("ginseng", 0)
        if self.sam_bam is None: self.sam_bam = (now, m["toc"], n, 0, -9.0) if n > 0 else None; self.sam_xong = n <= 0
        if self.sam_xong: return
        t0, toc, n0, lan, cuoi = self.sam_bam
        if n < n0 or m["toc"] > toc: self.sam_xong = True; self.g.su_kien("sam_guc", an=True, sau=round(now - t0, 3), lan=lan, toc=[toc, m["toc"]]); gui(tin="sam_guc", an=True, sau=round(now - t0, 3), lan=lan, toc=[toc, m["toc"]]); return
        if now - cuoi < 0.35: return
        if lan >= 3: self.sam_xong = True; self.g.su_kien("sam_guc", an=False, lan=lan); gui(tin="sam_guc", an=False, lan=lan); return
        cu = getattr(v.bm, "ngung", None); v.bm.ngung = None                # mon/bang_v.py thôi bấm món thụ động khi boss đã chết: riêng Sâm này thì vẫn bấm
        try: v._gui("ginseng")
        finally: v.bm.ngung = cu
        self.sam_bam = (t0, toc, n0, lan + 1, now)

    def _co_anh(self, anh, bat):
        """cờ chụp dày 5 hình / giây (chup_anh.py)"""
        f = os.path.join(anh, "NHANH") if anh and os.path.isdir(anh) else None
        try: f and (open(f, "w").close() if bat else os.path.exists(f) and os.remove(f))
        except OSError: pass

    def _xem_het_luot(self):
        """chữ "Hết lượt Bonus hôm nay" hiện +0,2 tới +3,1 s sau khi map thưởng xong: thấy thì ghi sổ, các lần sau thoát luôn"""
        self._anh_ket("thuong_dau"); het = time.perf_counter() + 3.2; giua = time.perf_counter() + 1.6
        while time.perf_counter() < het:
            a = self.t.chup()
            if a is not None and float(cv2.matchTemplate(a[540:600, 120:420], MAU["het_luot"], cv2.TM_CCOEFF_NORMED).max()) > 0.85: self.het_luot = True; them_luot(self.ten, 0, True); self.g.su_kien("het_luot_thuong"); gui(tin="het_luot_thuong"); return
            if giua and time.perf_counter() > giua: giua = None; self._anh_ket("thuong")      # ảnh dòng "Bonus: +N vàng · còn K lượt hôm nay"
            time.sleep(0.15)

    sam_tre = 0.0; danh_chinh = False; giu_sam = False; vao = None; da_vao = None; vang = None                       # vang: tên các nick được ưu tiên vàng lẻ; None = mọi nick phụ, [] = không ưu tiên ai
    def choi(self, giay=None, anh=None, vao=None, vang=None, giu_sam=False, danh_chinh=False, sam_tre=0.0, **k):
        self.sam_tre = sam_tre
        self.vao, self.da_vao, self.vang, self.giu_sam, self.danh_chinh = 999.0 if danh_chinh else vao, None, vang, giu_sam, danh_chinh
        g, ng, dk = self.g, self.ng, self.dk; v = self._vong(); day = False; nt = v0 = nhot0 = None; bo_thuong = False; mon_dau = mon_cuoi = 0; t = 0.0; cu = None; bo = im = lech = 0; roi = xong = False; t0 = time.perf_counter(); guc = None; ly = "hết trận"; canh = CanhPhim(); h_th = luong = None; self.sam_bam = None; self.sam_xong = False; cb = CanhBang(dk, self.t.chup, lambda ten, **kw: (g.su_kien(ten, **kw), gui(tin=ten, **kw))); nguoi_dung = self.het_luot = False
        s = g.cho(lambda s: s["man"] == 4 and s["nguoi"] and s["luoi"] and g.doc_o, 12)
        if s is None: return {"ok": False, "ly_do": "không thấy dữ liệu trận"}
        m = next((n for n in s["nguoi"] if n["minh"]), None)
        if m is None or m["ten"] != self.ten: return {"ok": False, "ly_do": f"sai nick {m and m['ten']}"}
        g.su_kien("vao_tran", pet=self.pet(), cho_pet=v.nao.co_pet, o_do=g.doc_o, kieu_bong=g.kieu_bong, tui=s["tui"]); gui(tin="vao", nao=os.path.relpath(sys.modules["nao_boss"].__file__, BOT), mon=os.path.relpath(MON, BOT), pet=self.pet(), cho_pet=v.nao.co_pet, o_do=g.doc_o[:8], chi_so=(m["bong"], m["suc"], m["toc"])); gc.collect(); gc.freeze(); gc.disable()
        try:
            while True:
                if not self.q.empty() and self.q.queue[0].get("lenh") in ("ngung", "het"): ly = "lệnh ngừng"; break
                if giay and time.perf_counter() - t0 > giay: ly = "đủ giây"; break
                s = ng.cho(t)
                if s is None:
                    dk.nha_het(); im += 1
                    if im >= 15: ly = "15 s không đọc được game"; break
                    continue
                t = s["t"]; im = 0; s = {**s, "ctrl": getattr(ng, "ctrl", None)}
                if s["man"] != 4: break
                if s["xong"]:                                   # hết trận: chờ về phòng, hoặc sang map thưởng (trận mới ngay)
                    if not xong:
                        xong = True
                        if v0 is None: v0, nhot0, gio0, guc0 = v, s["so_nhot"], s["gio"], guc       # kết quả trận chính, giữ lại khi sang map thưởng (sang đó nhân vật sống lại, guc bị xoá)
                        g.su_kien("xong", gio=s["gio"], dang_nhat=v.dang_nhat); gui(tin="xong", gio=round(s["gio"], 1), thuong=nt is not None and mon_cuoi); dk.nha_het()
                        if nt is not None: luong = threading.Thread(target=self._xem_het_luot, daemon=True); luong.start()
                    continue                                    # đo 19/12 06:46: có cờ xong là game KHÔNG nhận phím hướng nữa (8 s liền hướng nhận = 0), nhặt thêm không được
                elif xong: xong = False; v = self._vong(); gui(tin="tran_noi", chu=(ng.vung or {}).get("chu"))
                if bo < 3 and ng.trung(cu, s): bo += 1; dk.nhip(); continue
                m = next((n for n in s["nguoi"] if n["minh"]), None); thuong = la_thuong((ng.vung or {}).get("chu"))
                p = canh.xet(s, m, VEC_MA.get(h_th if thuong else None if dk.phim is None else choi.MA_PHIM[dk.phim], (0, 0)), s["t"]) if dk.p else None
                cb.bm = getattr(v, "bm", None)
                if cb.nhip(s["t"], s.get("huong_nhan"), s["gio"] > 0.5 and m is not None and not m["nhot"] and not m["guc"], h_th is not None if thuong else None): dk.nha_het(); h_th = None; canh.t = None      # vừa đóng bảng V người dùng lỡ mở: giữ lại phím hướng từ đầu
                if p:
                    if p != "cho": dk.nha_het(); h_th = None; lech += 1; g.su_kien("phim_lech", kieu=p, nhan=s["huong_nhan"]); gui(tin="phim_lech", lan=lech, kieu=p, nhan=s["huong_nhan"])
                    if p == "nguoi_dung": nguoi_dung = True; ly = "người dùng bấm phím: nhả phím, dừng"; gui(tin="nguoi_dung"); break
                    if p in ("cho", "thu"): continue
                if thuong:                                      # map thưởng: chỉ đi nhặt
                    cu = s; bo = 0; mon_cuoi = len(s["do"]); mon_dau = max(mon_dau, mon_cuoi)
                    if nt is None and da_het(self.ten):      # game đã báo hết lượt hôm nay: đi nhặt cũng 0 vàng -> thoát luôn
                        g.su_kien("bo_map_thuong", luot=so_luot(self.ten)); dk.nha_het(); kt = self.thoat(); gui(tin="bo_map_thuong", thoat=kt); bo_thuong = True; ly = "hết lượt map thưởng: thoát"; break
                    if ng.luoi_to and m and s["gio"] > 0.02:
                        if nt is None: nt = NhatThuong(ng.luoi_to, (self.pet() or "").startswith(PET_HUT)); self._co_anh(anh, True); g.su_kien("map_thuong", mon=mon_cuoi); gui(tin="map_thuong", mon=mon_cuoi)
                        con = sorted((n for n in s["nguoi"] if n["ten"] in DONG_DOI), key=lambda n: DONG_DOI.index(n["ten"])); dau = con[0]["minh"]      # nick đứng đầu trong số còn ở map đi tự do, nick sau chừa phần của nó (nick đánh hết lượt thì đã ra)
                        h = nt.buoc(m, s["do"], s["t"], con[1] if dau and len(con) > 1 else None if dau else con[0], dau)
                        if h is not None: dk.p.huong(h); h_th = h
                    continue
                cu = s; bo = 0
                if m is None: dk.nha_het(); continue
                if m["guc"]:
                    if guc is None: guc = round(s["gio"], 1); dk.nha_het(); g.su_kien("minh_guc", gio=guc); gui(tin="guc", gio=guc)
                    continue
                if guc is not None: guc = None; gui(tin="song_lai", gio=round(s["gio"], 1))
                if not roi and sum(d[2] >= 31 and d[2] <= 35 for d in s["do"]) >= 5: roi = True; g.su_kien("do_roi", do=[d[:3] for d in s["do"]]); gui(tin="do_roi", gio=round(s["gio"], 2), ma={str(x): sum(d[2] == x for d in s["do"]) for x in range(31, 36)}, tui_do=[d[:2] for d in s["do"] if d[2] == 35])
                b = v.nao.boss; bat = v.dang_nhat
                if bat != day: day = bat; self._co_anh(anh, bat)
                try: self._vao_danh(v); v.xu_ly(s, g.kieu_bong, g.doc_o); self._sam_guc(v, s, m)
                except DungLai as e: dk.nha_het(); v.t_lech = None; g.su_kien("phim_lech", ly_do=str(e))      # chỉ còn ở não né dự phòng
                except (KeyError, IndexError, ValueError, TypeError, AttributeError, ZeroDivisionError) as e:      # não đánh lỗi: ghi lại, chơi tiếp bằng não né gốc
                    import traceback
                    log("NÃO LỖI", traceback.format_exc()); g.su_kien("nao_loi", loi=f"{type(e).__name__}: {e}"); gui(tin="nao_loi", loi=f"{type(e).__name__}: {e}"); dk.nha_het(); cu_v = v
                    if not isinstance(v, VongBoss): raise
                    v = choi.VongChoi(dk, None, "NÃO NÉ (dự phòng)", g.su_kien); v.dang_nhat = False; v.nao.boss = None; v.nao.db = cu_v.nao.db; v.dinh = cu_v.dinh; v.tre = cu_v.tre
        finally: dk.nha_het(); gc.enable(); gc.unfreeze()
        if luong: luong.join(3.5)
        bo_do = v0 is None and ly == "hết trận"                 # rời trận mà game chưa báo xong, bot không bấm: có người bấm THOÁT RA tay (19/12 10:01) hoặc rớt mạng
        if v0 is None: v0, nhot0, gio0, guc0 = v, g.s["so_nhot"], g.s["gio"], guc
        v = v0; tre = sorted(v.tre); kq = {"ok": True, "ly_do": ly, "bo_do": bo_do, "nguoi_dung": nguoi_dung, "phim_lech": lech, "dinh": v.dinh, "guc": guc0, "gio": round(gio0, 1), "nhip": len(tre), "p99_ms": round(tre[int(len(tre) * .99)] * 1e3, 1) if tre else None, "so_nhot": nhot0, "thuong": {"mon_dau": mon_dau, "mon_con": mon_cuoi, "luot": them_luot(self.ten), "het_luot": self.het_luot} if nt else "bỏ, hết lượt" if bo_thuong else None, "mang": ng.mang(), "nuot": v.nuot, "boss_chet": v.dang_nhat, "boss_so_nhot": v.nao.db.so_nhot, "tui_guc": self._ke_tui(v), "vao_danh": self.da_vao, "pet": {x["name"]: [y for y in x.get("deco") or () if "PET" in str(y)] for x in (self.ng.phong or {}).get("players") or ()}}
        g.su_kien("het_tran", **{k: kq[k] for k in ("dinh", "nuot")}); return kq

    def _ke_tui(self, v):
        """túi đỏ lúc gục theo phép chia của chính nick này: {"roi", "an": {nick: số túi}, "tu_choi": {nick: ô}, "con"}"""
        nv = getattr(v.nao, "nv", None); c = nv and (nv.cn if len(DONG_DOI) > 2 else getattr(nv, "ct", None))
        return {"roi": len(c.biet), "an": dict(zip(DONG_DOI, c.co)), "tu_choi": {t: sorted(h) for t, h in zip(DONG_DOI, c.hong) if h}, "con": len(c.cu)} if c and c.biet else None

    def chay(self):
        gui(tin="san_sang", pid=self.pid, ten=self.ten)
        while True:
            d = self.q.get(); l = d.pop("lenh", None); so = d.pop("so", None)
            if l == "het": return
            if l == "ngung": continue
            f = getattr(self, l, None) if l in ("mo", "dong", "tt", "ve_sanh", "tao_phong", "vao_ma", "san_sang", "f5", "thoat", "choi", "mo_ma", "cho_du", "nhan", "dong_hop", "nhom", "o_lai", "mau_doi") else None
            if f is None: gui(so=so, ok=False, ly_do=f"lệnh lạ {l}"); continue
            if l not in ("mo", "dong", "nhom") and self.g is None: gui(so=so, ok=False, ly_do="chưa mở bộ ghi"); continue
            try: gui(**{**f(**d), "so": so})
            except Exception as e: log("LỖI", l, type(e).__name__, e); gui(so=so, ok=False, ly_do=f"{type(e).__name__}: {e}")


if __name__ == "__main__":
    if len(sys.argv) < 3 or len(sys.argv) > 3 and sys.argv[2] not in sys.argv[3:]: print(__doc__); sys.exit(2)
    if len(sys.argv) > 3: DONG_DOI = tuple(sys.argv[3:])
    signal.signal(signal.SIGTERM, lambda *_: sys.exit(143)); signal.signal(signal.SIGINT, lambda *_: sys.exit(130)); sys.setswitchinterval(0.0005); choi.uu_tien()
    n = Nick(int(sys.argv[1]), sys.argv[2])
    try: n.chay()
    finally: n.dong()
