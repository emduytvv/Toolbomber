"""1 NICK = 1 tiến trình = 1 kết nối đọc bộ nhớ: nhận lệnh JSON từng dòng ở stdin, trả JSON ở stdout (tim_boss.py điều phối 2 cái này).

    python nick.py PID TEN_TRONG_TRAN        # ví dụ 26282 MxD
Lệnh {"lenh": ...} -> trả {"ok": ..., ...}; đang chơi thì tự gửi thêm {"tin": ...}:
  mo {file}      mở bộ ghi mới (từ trước khi vào trận)          dong {xoa}    đóng bộ ghi (xoa: bỏ file bàn thường)
  tt             {man, phong, ban, gio}                          ve_sanh / tao_phong / mo_ma / vao_ma {ma} / san_sang / cho_du {ten} / f5 / nhan / thoat
  choi {giay}    chơi não săn boss (nao_boss/ hoặc thư mục trong biến NAO_BOSS: MxD đánh, nick kia chỉ né; không thấy boss thì y não né) tới khi RỜI MÀN TRẬN, ghi thô vùng boss; anh = thư mục ảnh (tạo cờ NHANH lúc boss gục / map thưởng); giay = chỉ chơi bấy nhiêu giây; "ngung" = dừng chơi sớm
Không sửa nao/, nao_boss/. Bộ nhớ chỉ đọc; phím vào PID, chuột qua dylib. Không bấm (717, 609) khi không ở trong trận, không bấm (764, 615).
"""
import gc, json, os, queue, signal, struct, sys, threading, time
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
from nhat_hut import ChiaTui, DiHut, PET_HUT, buoc_toi_hut
from nhat_vang import NhatVang
from bang_v import CanhBang
from nhat_thuong import GIA, NhatThuong, PHIM, la_thuong, so_luot, them_luot, da_het
choi.nap_phong()
import phong, chuot
from dieu_khien import tim

M = phong.M; DONG_DOI = ("MxD", "xyztt"); SO = dict(zip("1234567890", (18, 19, 20, 21, 23, 22, 26, 28, 25, 29))); F5, ENTER, ESC = 96, 36, 53
HOP = 0x7bc3f0                   # i32 hộp thoại đang mở: 0 không, 7 TẠO PHÒNG, 8 nhập số phòng, 11 menu CÀI ĐẶT, 24 hỏi thoát trận, 32 LỰA CHỌN (đo 19/12/2026)
MAU = {"o_so_phong": cv2.imread(os.path.join(D, "mau", "o_so_phong.png")), "het_luot": cv2.imread(os.path.join(D, "mau", "het_luot_bonus.png"))}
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
    ctrl = None; t_ctrl = -9.0
    def __init__(self, g):
        super().__init__(g); self.vb = VungBoss(g.doc); self.vung = self.phong = self.moi = self.luoi_to = None; self.t_v = 0.0; self.t_vung = -1; self.cu = {}; self.ptr = None; self.t_tran = 0.0; self.man_cu = None; self.goi_cu = None; self.ho = []; truoc = g.doc.doc       # ho = [(giây trận, giây hở)] khoảng hở > 0,25 s giữa 2 gói server lúc trong trận

        def doc():
            s = truoc()
            if s is None: return None
            b = g.doc.doc_nhieu([(g.doc.goc + HOP, 4), (g.doc.goc + 0x7bca58, 16)]); s["hop"] = struct.unpack("<i", b[0])[0]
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
            self.moi = s; return s
        g.doc.doc = doc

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


class NhatHut(NhatVang):
    """5 s sau khi boss gục với pet hút vàng: đi theo đường quét 3 ô của nhat_hut.py. Chìa khoá (99, mở map thưởng) chưa thấy pet hút: nick gần hơn tới tận ô.
    Ô đích vẫn phải nằm trong danh sách ô an toàn kq.sach của não (bóng còn trên sàn sau khi boss gục)"""
    def __init__(self, nao, cfg, sk): self.nao = nao; self.hut = None; super().__init__(cfg, sk)
    vong = None; GIA_TUI = 60            # túi đỏ lúc gục (Rương Hero, người dùng: 100.000 vàng): hơn mọi món lẻ quanh đó
    def xoa(self): super().xoa(); self.hut = self.vong = None; self.ct = ChiaTui()

    def tui_cua_minh(self, *a, **k): return None if self.t_chet is not None else super().tui_cua_minh(*a, **k)
    def ung_vien(self, ban, kq, nen, now, goc, co_viec, tui):
        if self.t_chet is None: return super().ung_vien(ban, kq, nen, now, goc, co_viec, tui)
        m = ban.minh; o = (int(m.x // 40), int(m.y // 40)); san = self.nao.san; con = self.cfg["giay_nhat"] - (now - self.t_chet); chinh = self.nao.danh; diem = co_viec + self.cfg["diem_tui"]
        dd = next((n for n in ban.may if n.song and not n.guc and not n.nhot and n.id in self.dong_doi), None); ob = dd and (int(dd.vt[0] // 40), int(dd.vt[1] // 40))
        chia = None
        for d in ban.mau.do:
            if d.ma == 99 and d.r * 15 + d.c in kq.sach:
                a = abs(d.c - o[0]) + abs(d.r - o[1]); b = abs(d.c - ob[0]) + abs(d.r - ob[1]) if ob else 99
                if (a, not chinh) < (b, chinh) and kq.sach[d.r * 15 + d.c] - now > max(0.4, a * 40 / san.v + 0.25) and con > 2.5: chia = (d.c, d.r); continue      # ô chìa còn lâu mới hết tia: quét vàng quanh đó đã, đừng đứng lắc chờ (122042: mất 1,4 s)
                if (a, not chinh) < (b, chinh): return [(nen.get(d.r * 15 + d.c, 0.0) + 2 * diem, "vang", d.r * 15 + d.c, "chìa khoá", None)]
        trong = {(i % 15, i // 15) for i in range(195) if ban.luoi[i] == "0" and i not in san.bong and (chia is None or abs(i % 15 - chia[0]) + abs(i // 15 - chia[1]) <= 3)} | {o}
        if self.hut is None: self.hut = DiHut({})
        self.hut.di = {(c, r): tuple(x for x in ((c + 1, r), (c - 1, r), (c, r + 1), (c, r - 1)) if x in trong) for c, r in trong}
        mon = {(x.c, x.r): GIA[x.ma] for x in ban.mau.do if x.ma in GIA}; tui = [p for p in mon if p[1] * 15 + p[0] in self.tui_guc]; vt = [(m.x, m.y), dd and tuple(dd.vt[:2])]
        cua = self.ct.chia(tui, vt if chinh else vt[::-1], now, self.hut.di, san.v / 40, con, [(i % 15, i // 15) for i in self.tui_guc]); cua = cua if chinh else cua[::-1]
        op, hen = (ob, cua[1] - cua[0]) if chinh else (o, cua[0] - cua[1]); hen = (op, min(hen, key=lambda p: (buoc_toi_hut(self.hut.di, op, p), p))) if hen and op in trong else None
        mon, mon_ban = ({p: self.GIA_TUI if p in c else g for p, g in mon.items() if p in c or p not in tui} for c in cua)
        d = self.hut.cho(o, mon, max(1, con * san.v / 40), now, ob if ob in trong else None, chinh, mon_ban, cua[0], hen)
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
        log("KHÔNG ĐƯỢC:", ten, "sau", n, "lần; màn, hộp:", self.ng.moi["man"], self.ng.moi["hop"]); return False

    def _bam(self, *xy): return lambda: self.t.bam(*xy)
    def _phim(self, ma): return lambda: self.dk.p.bam(ma, .035)

    def ve_sanh(self, **k):
        """nhanh: phòng -> ← ; trận -> thoat(); hộp đang mở -> Esc. Màn lạ mới dùng đường chậm nhìn ảnh"""
        for _ in range(4):
            s = self.ng.moi
            if s["man"] == 4: self.thoat(); continue
            if s["hop"] and not self.lam(self._phim(ESC), lambda s: not s["hop"], lambda s: s["hop"] and s["man"] != 4, ten="esc"): break
            if self.ng.moi["man"] == 2: return {"ok": True}
            if s["man"] == 3 and self.lam(self._bam(116, 615), lambda s: s["man"] == 2, lambda s: s["man"] == 3 and not s["hop"], 0.5, ten="roi_phong"): return {"ok": True}
        log("về sảnh đường chậm"); return {"ok": self.t.ve_sanh() and self.cho(lambda s: s["man"] == 2, 5)}

    def tao_phong(self, **k):
        """sảnh -> TẠO PHÒNG -> Enter (thẻ chọn sẵn là Đại chiến của lần trước); không ra chế độ FFA thì về đường chậm chọn đúng thẻ"""
        if not self.lam(self._bam(285, 113), lambda s: s["hop"] == 7, lambda s: s["man"] == 2 and not s["hop"], ten="nut_tao_phong"): return {"ok": False, "ly_do": "không mở được bảng TẠO PHÒNG"}
        self.ng.phong = None
        if not self.lam(self._phim(ENTER), lambda s: s["man"] == 3, lambda s: s["hop"] == 7, 0.4, ten="enter_tao"): return {"ok": False, "ly_do": "Enter không tạo phòng"}
        if not self.cho(lambda s: self.ma_phong()[1] == [self.ten], 2): return {"ok": False, "ly_do": "không đọc được phòng mới"}
        r = self.ng.phong["room"]
        if r["mode"] != "FFA" or r["mob"]:
            log("phòng không phải Đại chiến:", r["mode"], r["mob"]); ok = tim.tao_phong_dc(self.t) is not False and self.cho(lambda s: self.ma_phong()[1] == [self.ten], 3); r = self.ng.phong["room"]
            if not ok or r["mode"] != "FFA": return {"ok": False, "ly_do": f"chế độ {r['mode']}"}
        self.moc("co_phong"); return {"ok": True, "ma": r["code"]}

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
                if a is None: ly = "hộp 8 nhưng không thấy chữ Số phòng"; self.lam(self._phim(ESC), lambda s: not s["hop"], lambda s: s["hop"], ten="esc"); continue
                n = so_chu(a)
                if n > 1: [self.dk.p.bam(51, .02) for _ in range(n + 1)]
                chuot.go_chu(self.t.cmd, so); self.moc("go_ma", lan=lan)
                if not self._du_chu(len(so)): ly = "gõ số phòng không vào đủ"; self.lam(self._phim(ESC), lambda s: not s["hop"], lambda s: s["hop"], ten="esc"); continue
                self.dk.p.bam(ENTER, .035); self.moc("enter_ma")
                self.cho(lambda s: s["man"] == 3 or s["hop"] not in (0, 8), 1.5)
                if self.ng.moi["man"] == 2: ly = f"hộp {self.ng.moi['hop']} sau khi nhập mã"; self.lam(self._phim(ESC), lambda s: not s["hop"], lambda s: s["hop"], ten="esc"); continue
            if self.ng.moi["man"] == 3:
                if self.cho(lambda s: self.ma_phong()[0] == ma and self.ten in self.ma_phong()[1], 1.0): self.moc("trong_phong"); return {"ok": True, "lan": lan}
                ly = f"vào nhầm {self.ma_phong()[0]}, cần {ma}: ra"; log(ly); self.ve_sanh()
        return {"ok": False, "ly_do": ly}

    def _du_chu(self, n, han=0.4):
        het = time.perf_counter() + han
        while time.perf_counter() < het:
            if so_chu(self.t.chup()) in (n, n + 1): return True          # + 1: con trỏ nhập nhấp nháy
        return False

    def toi_san_sang(self): return next((bool(p["ready"]) for p in (self.ng.phong or {}).get("players") or () if p["name"] == self.ten), False)
    def san_sang(self, **k):
        """F5 ở nick khách = SẴN SÀNG (bật / tắt): chỉ bấm khi bộ nhớ ghi chưa sẵn sàng"""
        return {"ok": self.lam(self._phim(F5), lambda s: self.toi_san_sang(), lambda s: s["man"] == 3 and not s["hop"] and not self.toi_san_sang(), 0.5, 3, "san_sang")}

    def cho_du(self, ten, han=3, **k):
        """chủ: chờ thấy khách `ten` trong phòng và cả phòng đã sẵn sàng"""
        return {"ok": self.cho(lambda s: ten in self.ma_phong()[1] and self.ma_phong()[2] and self.ma_phong()[3] == "WAITING", han)}

    def f5(self, **k): return {"ok": self.lam(self._phim(F5), lambda s: s["man"] == 4, lambda s: s["man"] == 3 and not s["hop"], 0.9, 6, "f5")}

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

    def _mo_hop_thoat(self): return self.lam(self._bam(*M.EXIT_XY), lambda s: s["hop"] == 24 or s["man"] != 4, lambda s: s["man"] == 4 and not s["hop"], ten="thoat_ra")
    def dong_hop(self, **k):
        """ở lại (boss / chưa rõ): đóng hộp hỏi thoát đã mở sẵn"""
        self.cho(lambda s: s["hop"] == 24, 0.15); return {"ok": self.lam(self._phim(ESC), lambda s: not s["hop"], lambda s: s["hop"] and s["man"] == 4, ten="esc_hop_thoat")}

    def thoat(self, **k):
        """THOÁT RA (hộp 24) -> Enter / ĐỒNG Ý. Cú bấm (717, 609) chỉ khi bộ nhớ ghi đang trong trận và chưa có hộp nào"""
        t0 = time.perf_counter()
        self.cho(lambda s: s["hop"] == 24, 0.12)                         # hộp có thể đang được mở sẵn
        if not self._mo_hop_thoat(): return {"ok": False, "ly_do": "không mở được hộp thoát"}
        t1 = time.perf_counter(); self.moc("hop_thoat")
        self.lam(self._phim(ENTER), lambda s: s["man"] != 4, lambda s: s["man"] == 4 and s["hop"] == 24, 0.03, 4, "enter_thoat")
        return {"ok": self.cho(lambda s: s["man"] in (2, 3), 1), "mang": self.ng.mang(), "man": self.ng.moi["man"], "ms": [round(1000 * (t1 - t0)), round(1000 * (time.perf_counter() - t1))]}

    # ---- trong trận ----
    def _vong(self):
        v = VongSan(self.dk, None, "ĐANG CHƠI", self.g.su_kien, dong_doi=tuple(x for x in DONG_DOI if x != self.ten), danh=self.ten == DONG_DOI[0])
        v.nao.co_pet = v.nao.danh and (self.pet() or "").startswith(THUY_LONG)
        if hasattr(v, "pet_phong"): v.pet_phong = self.pet() or ""      # não mới tự xét pet theo chuỗi này mỗi nhịp
        if (self.pet() or "").startswith(PET_HUT): v.nao.nv = NhatHut(v.nao, v.nao.nv.cfg, v.nao.nv.sk)
        if hasattr(bang_v, "noi_vong") and hasattr(v, "bm"):                # bảng V đang mở thì không đặt bóng hụt, không mở bảng lúc dở đòn, boss chết thì thôi Radar, Sâm + Radar + Kính đầu trận bấm liền 1 lần khoá (mon/bang_v.py)
            don = lambda: bool(v.nao.don.buoc or getattr(v.nao, "tieu", None) or v.nao.cua.xa_minh); gom = ("ginseng",) + (("radar",) if v.ts.get("dung_radar") else ()) + (("scanner",) if v.ts.get("dung_kinh") else ())
            try: bang_v.noi_vong(v, don, ngung=lambda: v.nao.t_chet is not None, gom=gom)
            except TypeError: bang_v.noi_vong(v, don)                        # mon/ đóng băng bản cũ
        return v      # không phải Thủy Long: không tính lượt pet cứu, bị nhốt là Kim ngay

    def _co_anh(self, anh, bat):
        """cờ chụp dày 5 hình / giây (chup_anh.py)"""
        f = os.path.join(anh, "NHANH") if anh and os.path.isdir(anh) else None
        try: f and (open(f, "w").close() if bat else os.path.exists(f) and os.remove(f))
        except OSError: pass

    def _xem_het_luot(self):
        """chữ "Hết lượt Bonus hôm nay" hiện +0,2 tới +3,1 s sau khi map thưởng xong: thấy thì ghi sổ, các lần sau thoát luôn"""
        het = time.perf_counter() + 3.2
        while time.perf_counter() < het:
            a = self.t.chup()
            if a is not None and float(cv2.matchTemplate(a[540:600, 120:420], MAU["het_luot"], cv2.TM_CCOEFF_NORMED).max()) > 0.85: self.het_luot = True; them_luot(0, True); self.g.su_kien("het_luot_thuong"); gui(tin="het_luot_thuong"); return
            time.sleep(0.15)

    def choi(self, giay=None, anh=None, **k):
        g, ng, dk = self.g, self.ng, self.dk; v = self._vong(); day = False; nt = v0 = nhot0 = None; bo_thuong = False; mon_dau = mon_cuoi = 0; t = 0.0; cu = None; bo = im = lech = 0; roi = xong = False; t0 = time.perf_counter(); guc = None; ly = "hết trận"; canh = CanhPhim(); h_th = luong = None; cb = CanhBang(dk, self.t.chup, lambda ten, **kw: (g.su_kien(ten, **kw), gui(tin=ten, **kw))); nguoi_dung = self.het_luot = False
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
                        if nt is not None and self.ten == DONG_DOI[0]: luong = threading.Thread(target=self._xem_het_luot, daemon=True); luong.start()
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
                    if nt is None and da_het():      # game đã báo hết lượt hôm nay: đi nhặt cũng 0 vàng -> thoát luôn
                        g.su_kien("bo_map_thuong", luot=so_luot()); dk.nha_het(); kt = self.thoat(); gui(tin="bo_map_thuong", thoat=kt); bo_thuong = True; ly = "hết lượt map thưởng: thoát"; break
                    if ng.luoi_to and m and s["gio"] > 0.02:
                        if nt is None: nt = NhatThuong(ng.luoi_to, (self.pet() or "").startswith(PET_HUT)); self._co_anh(anh, True); g.su_kien("map_thuong", mon=mon_cuoi); gui(tin="map_thuong", mon=mon_cuoi)
                        h = nt.buoc(m, s["do"], s["t"], next((n for n in s["nguoi"] if n["ten"] in DONG_DOI and not n["minh"]), None), self.ten == DONG_DOI[0])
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
                try: v.xu_ly(s, g.kieu_bong, g.doc_o)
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
        v = v0; tre = sorted(v.tre); kq = {"ok": True, "ly_do": ly, "bo_do": bo_do, "nguoi_dung": nguoi_dung, "phim_lech": lech, "dinh": v.dinh, "guc": guc0, "gio": round(gio0, 1), "nhip": len(tre), "p99_ms": round(tre[int(len(tre) * .99)] * 1e3, 1) if tre else None, "so_nhot": nhot0, "thuong": {"mon_dau": mon_dau, "mon_con": mon_cuoi, "luot": them_luot() if self.ten == DONG_DOI[0] else None, "het_luot": self.het_luot} if nt else "bỏ, hết lượt" if bo_thuong else None, "mang": ng.mang(), "nuot": v.nuot, "boss_chet": v.dang_nhat, "boss_so_nhot": v.nao.db.so_nhot, "pet": {x["name"]: [y for y in x.get("deco") or () if "PET" in str(y)] for x in (self.ng.phong or {}).get("players") or ()}}
        g.su_kien("het_tran", **{k: kq[k] for k in ("dinh", "nuot")}); return kq

    def chay(self):
        gui(tin="san_sang", pid=self.pid, ten=self.ten)
        while True:
            d = self.q.get(); l = d.pop("lenh", None); so = d.pop("so", None)
            if l == "het": return
            if l == "ngung": continue
            f = getattr(self, l, None) if l in ("mo", "dong", "tt", "ve_sanh", "tao_phong", "vao_ma", "san_sang", "f5", "thoat", "choi", "mo_ma", "cho_du", "nhan", "dong_hop") else None
            if f is None: gui(so=so, ok=False, ly_do=f"lệnh lạ {l}"); continue
            if l not in ("mo", "dong") and self.g is None: gui(so=so, ok=False, ly_do="chưa mở bộ ghi"); continue
            try: gui(**{**f(**d), "so": so})
            except Exception as e: log("LỖI", l, type(e).__name__, e); gui(so=so, ok=False, ly_do=f"{type(e).__name__}: {e}")


if __name__ == "__main__":
    if len(sys.argv) != 3: print(__doc__); sys.exit(2)
    signal.signal(signal.SIGTERM, lambda *_: sys.exit(143)); signal.signal(signal.SIGINT, lambda *_: sys.exit(130)); sys.setswitchinterval(0.0005); choi.uu_tien()
    n = Nick(int(sys.argv[1]), sys.argv[2])
    try: n.chay()
    finally: n.dong()
