"""VÒNG CHƠI + ĐIỂM VÀO của não chuyên nghiệp (HLM36, tên trong trận xHyo).

    python nao_pro/vong_pro.py --choi PID --so N        chơi thật N trận: Thuyền Chiến 15, 4 máy Cực khó, qua dieu_phong (cổng an toàn, mã thoát như danh_lo; cham/README.md)
    python nao_pro/vong_pro.py --xem FILE                                                tính lại trên bản ghi, không gửi phím
Bản ghi: do_dac/ban_ghi/<giờ>_pro.jsonl.gz. Hết trận tự chạy mo_tran.py (đòn, nguồn dính) + nao/mo_xe.py (mình dính vì sao).
"""
import argparse, hashlib, json, os, shutil, signal, struct, subprocess, sys, threading, time
D = os.path.dirname(os.path.abspath(__file__)); NAO = os.path.join(D, "..", "nao")
for p in (NAO, D):
    if p not in sys.path: sys.path.insert(0, p)
import choi
from choi import VongChoi, DungLai, in_log
from duong import VEC, o_cua
from giu_phim import MA_PHIM
from nao_pro import NaoPro
from chon_nao import ap_env, tao_nao
import phong_khoa, an_toan
sys.path.append(os.path.join(D, "..", "cham")); import sach_mang      # thước "mạng sạch" do Claude chính giữ (cham/quy_tac.json), không phải thông số não
from nap_mon import nap_mon
_bv = nap_mon("bang_v")[0]; BamMon, DieuKhienV, CanhBang = _bv.BamMon, _bv.DieuKhienV, _bv.CanhBang      # bấm món + bảng V: 1 bản chung ../mon/bang_v.py
from vat_pham import VatPham

TEN = "xHyo"
BAN = hashlib.md5(b"".join(open(os.path.join(x, f), "rb").read() for x in (D, NAO, os.path.join(D, "..", "mon")) for f in sorted(os.listdir(x)) if f.endswith((".py", ".json")))).hexdigest()[:8]      # dấu bản code: để biết cả lô cùng 1 bản


def doc_tsp():
    with open(os.path.join(D, "thong_so_pro.json"), encoding="utf-8") as f: return ap_env(json.load(f))      # biến môi trường RAY_* (chon_nao.py); không đặt thì đúng như JSON


class GhiOThem:
    """Tách việc đọc và ghi khỏi đường giao mẫu. Không dùng socket của não.

    Cần doc_nhieu_rieng(ds, han=...) trên kênh độc lập, hạn tuyệt đối
    perf_counter, đóng kênh nếu nhận dở. Thiếu giao diện này thì dừng.
    """
    def __init__(self, sk, ts):
        import queue, weakref
        self.sk, self.ts = sk, ts
        self.dau = None
        self.hong = False
        self.hang = queue.SimpleQueue()
        self.han_s = ts["han_ms"] / 1000
        self.trong = False
        self.ids = set()
        weakref.finalize(self, self.hang.put, None)
        threading.Thread(target=GhiOThem._chay, args=(weakref.ref(self), self.hang),
                         daemon=True, name="ghi-o-them").start()

    @staticmethod
    def _chay(ref, hang):
        while True:
            viec = hang.get()
            self = ref()
            if self is None or viec is None: return
            try:
                if isinstance(viec, Exception): raise viec
                if self.hong: continue
                self._ghi(*viec)
            except Exception as e:
                self.hong = True
                try: self.sk("o_them_loi", loi=type(e).__name__, ly_do=str(e))
                except Exception: pass
                return
            finally:
                del self, viec

    def _doc(self, doc, ds):
        if any(a <= 0x10000 or n <= 0 for a, n in ds): raise ValueError("địa chỉ")
        if time.perf_counter() >= self.han: raise TimeoutError("hết hạn trước khi đọc")
        ra = doc.doc_nhieu_rieng(ds, han=self.han)
        if time.perf_counter() >= self.han: raise TimeoutError("hết hạn khi đọc")
        if len(ra) != len(ds) or any(not b or len(b) != n for b, (_, n) in zip(ra, ds)):
            raise ValueError("thiếu byte")
        return ra

    def _chu(self, doc, b, o):
        n = b[o + 23]
        if n & 0x80:
            a, n = struct.unpack_from("<QQ", b, o)
            if not 0 < n <= self.ts["chuoi_max"]: raise ValueError("chuỗi dài")
            d, = self._doc(doc, [(a, n)])
        elif n <= 22: d = b[o:o + n]
        else: raise ValueError("chuỗi ngắn")
        return d.decode("utf-8")

    def _map(self, doc, dau, vec):
        # libc++ map<string, ...>. Gộp các cây theo tầng, không giữ con trỏ qua mẫu.
        cho, da, ra, dem = [], set(), {}, {}
        for k, b in dau.items():
            _, a, n = struct.unpack("<3Q", b)
            if n > self.ts["toi_da"]: raise ValueError("map quá dài")
            ra[k], dem[k] = {}, n
            if n: cho.append((k, a))
        while cho or vec:
            ds = [(a, 0x50 if k == "pet" else 0x40) for k, a in cho]
            for k, a in cho:
                if a & 7 or a in da or dem[k] <= 0: raise ValueError("nút map")
                da.add(a)
                dem[k] -= 1
            buf = self._doc(doc, ds + ([vec] if vec else []))
            if vec:
                ra["thoat_vt"] = list(struct.iter_unpack("<ffII", buf.pop()))
                vec = None
            sau = []
            for (k, _), b in zip(cho, buf):
                i = self._chu(doc, b, 0x20)
                if not i or i in ra[k]: raise ValueError("id map")
                ra[k][i] = self._chu(doc, b, 0x38) if k == "pet" else struct.unpack_from("<I", b, 0x38)[0]
                sau.extend((k, a) for a in struct.unpack_from("<2Q", b) if a)
            cho = sau
        if any(dem.values()): raise ValueError("map đổi giữa mẫu")
        ra.setdefault("thoat_vt", [])
        return ra

    def _thua(self, doc, t):
        da_co = self.cu.get("pet", {})
        pet = (not self.ids or any(not da_co.get(i) for i in self.ids)) and t >= self.pet_tiep
        ds = [(doc.goc + 0x7bd1f0, 72)]
        if pet: ds.append((doc.goc + 0x7bd040, 24))
        b, *p = self._doc(doc, ds)
        dau = {"khien_doi": b[:24], "thoat": b[48:]}
        if p:
            dau["pet"] = p[0]
            if t - self.dau >= self.ts["thu_pet"]: self.pet_tiep = t + self.ts["thu_pet"]
        a, z = struct.unpack_from("<QQ", b, 24)
        n, du = divmod(z - a, 0x10)
        if du or not 0 <= n <= self.ts["toi_da"]: raise ValueError("vector thoát")
        return self._map(doc, dau, (a, z - a) if n else None)

    def nhip(self, doc, s, phi):
        if self.hong: return
        try:
            # Không đợi luồng phụ, không giữ đối tượng mẫu có thể bị dùng lại.
            trong = s["man"] == 4
            if not trong and not self.trong: return
            self.trong = trong
            if self.hang.qsize() >= self.ts["hang_max"]: raise BufferError("hàng ghi đầy")
            ids = tuple(n["id"] for n in s.get("nguoi") or ())
            self.hang.put((doc, s["t"], trong, ids, phi, time.perf_counter() + self.han_s))
        except Exception as e:
            self.hong = True
            self.hang.put(e)

    def _ghi(self, doc, t, trong, ids, phi, han):
        if not trong:
            self.dau = None
            return
        if self.dau is None:
            if not callable(getattr(doc, "doc_nhieu_rieng", None)):
                raise RuntimeError("thiếu kênh đọc riêng có hạn")
            self.dau = self.tiep = self.pet_tiep = t
            self.cu = {}
            self.ids.clear()
        self.ids.update(ids)
        self.han = han
        if time.perf_counter() >= han: return
        moi = {} if phi is None else {"phi_tieu": phi}
        if t >= self.tiep:
            self.tiep = t + self.ts["chu_ky"]
            moi.update(self._thua(doc, t))
        doi = {k: v for k, v in moi.items() if self.cu.get(k) != v}
        gui = time.perf_counter()
        if doi and not self.hong and gui < han:
            # Giữ cả hai mốc để quy về giờ file nếu bộ ghi trừ gốc ở trường t.
            self.sk("o_them", t_mau=t, t_gui=gui, **doi)
            self.cu.update(doi)


class NguonMauPro(choi.NguonMau):
    """luồng đọc giao mẫu xong thì ĐỢI não tính + gửi phím rồi mới nén / ghi file: hai luồng không tranh GIL (p99 mẫu -> phím). Não rảnh hoặc quá 12 ms thì không đợi"""
    def __init__(self, g):
        super().__init__(g); truoc = g.doc.doc; self.xong = threading.Event(); self.xong.set()

        them = None
        try:
            opt = doc_tsp().get("o_them")
            if opt and opt.get("bat"): them = GhiOThem(g.su_kien, opt)
        except Exception as e:
            try: g.su_kien("o_them_loi", loi=type(e).__name__)
            except Exception: pass

        def doc():
            s = truoc(); NguonMauPro.xong_that = bool(s and s.get("xong")) or NguonMauPro.xong_that and bool(s and s.get("man") == 4)
            phi = None
            if s is not None and s["man"] == 4 and self.s is not None:
                phi = self._phi_tieu(g.doc)
                self.s = {**self.s, "phi_tieu": phi, "ctrl": self._ctrl(g.doc)}
            if s is not None and self.cho_mau: self.cho_mau = False; self.xong.clear(); self.xong.wait(0.012)
            if them is not None and s is not None: them.nhip(g.doc, s, phi)
            return s
        g.doc.doc = doc

    xong_that = False                                                      # mẫu cuối của trận có cờ xong (nao/choi.py bỏ qua mẫu đó nên não không thấy)
    cho_mau = False; pt_tho = None; ten_mon = None
    def _ctrl(self, doc):
        """tên món đang ở ô Ctrl (0x7b5804: số thứ hai; -1 thì số thứ nhất). CHỈ ĐỌC"""
        if self.ten_mon is None:
            q = doc.doc_nhieu([(doc.goc + 0x7b5b18, 39 * 8)])[0]; self.ten_mon = []
            for a in struct.unpack("<39Q", q) if q else (): b = doc.doc_nhieu([(a, 24)])[0] if a > 0x10000 else None; self.ten_mon.append(b.split(b"\0")[0].decode("ascii", "replace") if b else "?")
        b = doc.doc_nhieu([(doc.goc + 0x7b5804, 8)])[0]
        if not b: return None
        x, y = struct.unpack("<2i", b); k = y if y >= 0 else x; return self.ten_mon[k] if 0 <= k < len(self.ten_mon) else None

    def _phi_tieu(self, doc):
        """PHI TIÊU đang bay (0x7bd448, TOAN_BO.md): [(cột, hàng đầu, cột, hàng cuối, ms)]. CHỈ ĐỌC, cùng kết nối"""
        b = doc.doc_nhieu([(doc.goc + 0x7bd448, 16)])[0]; a, z = struct.unpack("<2Q", b) if b else (0, 0); n, du = divmod(z - a, 0x1c) if z > a > 0x10000 else (0, 0)
        if du or not 0 < n <= 16: return ()
        e = doc.doc_nhieu([(a, n * 0x1c)])[0]; ra = []
        if not e: return ()
        for k in range(n):
            v = struct.unpack_from("<4i", e, k * 0x1c); v = v if all(-1 <= q <= 700 for q in v) else struct.unpack_from("<4f", e, k * 0x1c); ms = struct.unpack_from("<i", e, k * 0x1c + 0x14)[0]
            if max(map(abs, v)) > 16: v = tuple(q / 40.0 - 0.5 for q in v)
            if all(-2 <= q <= 16 for q in v): ra.append((*v, ms))
        self.pt_tho = e[:0x1c].hex(); return tuple(ra)

    def cho(self, t, gioi_han=1.0):
        self.cho_mau = True; self.xong.set(); s = super().cho(t, gioi_han); self.cho_mau = False; return s


class VatPhamPro(VatPham):
    """Sâm -> Khoan (não lo) -> Radar nối suốt trận; bị nhốt thì chờ pet ~0,12 s mới Kim. Món nằm ô nào cũng được: trả TÊN món, BamMon lo phím số / Ctrl / bảng V"""
    nao = None
    def _muon(self, mon, o_do, tui, now, nghi):
        if tui.get(mon, 0) <= 0 or mon not in o_do or now - self.t_bam.get(mon, -9) < nghi: return None
        self.t_bam[mon] = now; self.lan[mon] = self.lan.get(mon, 0) + 1; return mon

    bam_ten = None
    def nhip(self, qd, ban, o_do, tui, now, soi=()):
        """tự bấm rồi trả None: nao/choi.py chỉ hiểu số ô 1-8"""
        mon = self._chon(qd, ban, o_do, tui, now)
        if mon: self.bam_ten(mon)
        return None

    def _chon(self, qd, ban, o_do, tui, now):
        nao = self.nao; gio = ban.mau.gio; m = ban.minh
        if gio < 0.1 or qd.viec == "ngoai" or m is None: return None      # đang đếm ngược: game từ chối món, bảng V không mở
        if qd.viec == "nhot":
            o = self._muon("needle", o_do, tui, now, 0.3) if nao.kim.bam_ngay() else None      # ô số -> phím; ô Ctrl đang là Kim -> Ctrl; không thì bảng V (BamMon). Quá 0,35 s chưa thoát: thử lại, xem _kim
            if o: nao.kim.da_bam(now)
            return o
        if gio < 4 and nao.tt.sam_tu is None and self.lan.get("ginseng", 0) < 4 and "ginseng" in o_do[:8]:
            o = self._muon("ginseng", o_do, tui, now, 0.35)
            if o: nao.tt.sam_bam = now; return o
            if tui.get("ginseng", 0) > 0: return None
        if now - self.t_bam.get("ginseng", -9) < 0.1 or nao.dang_khoan(gio): return None
        nhanh = "radar" in o_do[:8] or nao.ctrl == "radar"
        if (m.radar or 0) < (self.ts["radar_con_ms"] if nhanh else nao.tsp["radar_som_ms"]) and (nhanh or nao.yen_bang()): return self._muon("radar", o_do, tui, now, 0.6)
        if (m.radar or 0) > 2500 and nao.yen_bang() and not nao.kh_gap(now):      # Radar còn lâu, đang yên, không sắp tới lượt nối: đặt bẫy / bật tàng hình
            i0 = o_cua(m.x, m.y); mon = nao.mon.dat_bay(i0, now)
            if mon and self._muon(mon, o_do, tui, now, 1.5): nao.mon.da_dat_bay(mon, i0, now); return mon
        return None


class VongPro(VongChoi):
    def __init__(self, dk, cs=None, ten_nguon="", su_kien=None, xem=False, tsp=None):
        super().__init__(dk, cs, ten_nguon, su_kien, xem); self.bm = BamMon(dk, self._sk); self.cb = CanhBang(dk, self.chup, self._sk, self.bm) if self.chup else None; self.o_do = (); self.tsp = tsp or doc_tsp(); self.nao = tao_nao(self.so, self.ts, self.tsp, self._sk, xem)
        self.so_nhot = 0; self.nhot_cu = False; self.t_mau = 0.0; self.dut = []; self.tai = os.getloadavg()[0]; self.rtt = []; self.n_cu = 0
        if self.tsp["danh"]: self.vp = VatPhamPro(self.ts); self.vp.nao = self.nao; self.vp.bam_ten = lambda mon: self._bam(mon, self.o_do)
        _bv.noi_vong(self, lambda: bool(self.nao.mon.buoc or self.nao.mon.dl.dang or self.nao.mon.kip or self.nao.cua.xa))      # bảng V mở thì hoãn Space, không nuốt (4 trận cuối mất 6 / 723 lệnh đặt); đang dở đòn thì khoan mở bảng

    def _sap_no(self, now, gan=1.1):
        """ô mình đứng có tia trong `gan` giây tới (bảng V mất <= 0,27 s). Bom vừa hiện còn 2,8 s thì cứ bấm nốt: lô 10:49 đóng bảng vì vậy, Keo hụt 5 / 8 lần"""
        m = self.ban.minh; san = self.nao.san
        return m is None or san is None or any(a - now < gan and b > now for a, b in san.khoang[o_cua(m.x, m.y)])

    chup = None                                                            # hàm chụp cửa sổ (choi_that gắn vào): để nhận ra bảng V do NGƯỜI DÙNG mở giữa trận rồi đóng lại
    kim_lan = 0; dang_nhot = False; ctrl_cu = None; auto_cu = None; mat_auto = 0
    def _nhot(self, s, now):
        """đang bị nhốt: ghi ô Ctrl đổi sang món gì, sau bao lâu (người dùng: bị nhốt thì Ctrl tự hiện Kim; bộ nhớ có đổi theo không thì CHƯA đo). Đếm Khiên tự động mất = số lần dính thật"""
        m = self.ban.minh; nh = bool(m and m.nhot); c = self.nao.ctrl; a = (s.get("tui") or {}).get("autoshield")
        if nh and (not self.dang_nhot or c != self.ctrl_cu): self.sk("pro_ctrl_nhot", ctrl=c, sau=round(now - (self.nao.t_minh_nhot or now), 3), gio=round(s["gio"], 2))
        if not nh: self.kim_lan = 0
        self.dang_nhot = nh; self.ctrl_cu = c
        if a is not None and 0 < s["gio"] < 179:
            if self.auto_cu is not None and a == self.auto_cu - 1: self.mat_auto += 1; self.sk("pro_mat_auto", con=a, gio=round(s["gio"], 2))
            self.auto_cu = a

    def _bam(self, mon, o_do):
        if mon == "needle":
            self.kim_lan += 1
            if self.kim_lan % 2 == 0 and mon not in list(o_do)[:8] and self.nao.ctrl != mon and not self.bm.ban: self.dk.ctrl(); self.sk("pro_bam", mon=mon, cach="ctrl_mu", gio=round(self.ban.mau.gio, 2)); return      # bảng V vừa thử không thoát: bấm Ctrl theo lời người dùng dù bộ nhớ chưa báo
        c = self.bm.bam(mon, o_do, self.nao.ctrl)
        if c: self.sk("pro_bam", mon=mon, cach=c, gio=round(self.ban.mau.gio, 2))

    def _ghi(self, mau, q, sks, now):
        m = self.ban.minh
        if m.khien and not self.tt_cu[1] and self.tsp["danh"] and now - self.nao.mon.khien_tay < 0.6: self.tt_cu = (self.tt_cu[0], 1)      # khiên do MÌNH bấm: không phải dính
        super()._ghi(mau, q, sks, now)

    t_bam_lai = -9.0; t_mat = None; t_thu = None
    def _phim_la(self, s, now):
        """CanhNguoi lo cửa sổ ở trước. Thử riêng khi game liên tục nhận hướng lạ.
        Game nhận (0, 0) trong khi bot giữ phím = cửa sổ vừa đổi tiêu điểm, game xoá phím: nhấn lại ngay. Hướng KHÁC quá 1 s: nhả hết 0,4 s, game vẫn nhận hướng = người dùng bấm -> dừng; hết = phím kẹt -> chơi tiếp"""
        hn = s.get("huong_nhan"); ph = self.dk.phim; m = self.ban.minh; dk = self.dk
        do_luot = getattr(dk, "do_luot", False)
        if do_luot:
            ma = self.do.giu
            ph = MA_PHIM.index(ma) if ma in MA_PHIM else None
        if self.t_thu is not None:
            if now - self.t_thu < 0.4: return
            dk.thu_nguoi = False; dk.thu = do_luot; self.t_thu = self.t_lech = None
            if hn is not None and tuple(hn) != (0, 0): raise DungLai("người dùng đang giữ phím hướng")
            self.sk("pro_phim_ket"); return
        dung = VEC[ph] if ph is not None else (0, 0)
        if hn is None or (ph is None and not do_luot) or dk.p is None or s["gio"] < .5 or m is None or m.nhot or tuple(hn) == dung:
            self.t_lech = self.t_mat = None
            return
        if tuple(hn) == (0, 0):
            self.t_lech = None; self.t_mat = self.t_mat or now
            if do_luot: return  # chỉ công cụ đo được gửi lại phím của lượt
            if now - self.t_mat > 0.06 and now - self.t_bam_lai > 0.12: self.t_bam_lai = now; dk.p.len(MA_PHIM[ph]); dk.p.xuong(MA_PHIM[ph]); self.sk("pro_phim_lai", huong=ph)
            return
        self.t_mat = None; self.t_lech = self.t_lech or now
        if now - self.t_lech > 1.0:
            self.t_thu = now
            dk.thu_nguoi = dk.thu = True
            dk.nha_het()  # VongDo trả phím đo, vẫn giữ chặn não của phép thử người
            self.sk("pro_phim_thu", nhan=list(hn), giu=ph)

    def bo_tran(self):
        """trận đứt giữa chừng khi mình còn sống và còn địch: người dùng tự thoát (hoặc mất mạng)"""
        m = self.ban.minh; return bool(not NguonMauPro.xong_that and m and not m.guc and m.song and self.ban.mau.gio < 178 and any(n.song and not n.guc for n in self.ban.may))

    def _sk(self, ten, **kw):
        self.sk(ten, **kw)
        if ten == "pro_mon": self.nhat_ky.append(f"[{kw['gio']:5.1f}] MÓN {kw['kieu']} p {kw['p']} phủ {kw['v']} kéo {len(kw['cum'])} quả")
        if ten == "pro_don" and kw["kieu"] not in ("farm",): self.nhat_ky.append(f"[{kw['gio']:5.1f}] THẢ {kw['kieu']} p {kw['p']} báo trước {kw['truoc']} s")

    kieu_minh = set()                                                      # mọi kiểu bóng đã biết là của MÌNH (dùng chung các trận trong 1 lần chạy)
    def _mot_kieu(self, s, kieu_bong, mau):
        """SKIN BÓNG CÓ 2 KIỂU XEN KẼ (xHyo từ 19/12 15:54: Bomb654 / Bomb685): nao/ban.py (bản khoá) nhận bóng mình theo đúng 1 kiểu nên nửa số bóng của mình bị coi là của máy -> đếm sai suất, Bóng điều khiển
        không kích (224704: 2 / 3 quả), bỏ lỡ gốc của mình. Quy mọi kiểu của mình về 1 kiểu trước khi đưa vào não. Máy luôn có kiểu rỗng; có người thật thì chỉ quy những kiểu đã học được"""
        kb = kieu_bong if kieu_bong else (mau.kieu_bong if mau is not None else None); toi = next((n["id"] for n in s["nguoi"] if n["minh"]), None) if s.get("nguoi") else None; km = (kb or {}).get(toi)
        if not km: return s, mau
        VongPro.kieu_minh.add(km); khac = {v for i, v in kb.items() if i != toi and v}
        if not khac: VongPro.kieu_minh |= {b[6] for b in s["bong"] if b[6]}
        doi = VongPro.kieu_minh - {km} - khac
        if doi and any(b[6] in doi for b in s["bong"]):
            s = {**s, "bong": [(*b[:6], km, *b[7:]) if b[6] in doi else b for b in s["bong"]]}
            if mau is not None: mau = mau._replace(bong=tuple(b._replace(kieu=km) if b.kieu in doi else b for b in mau.bong))
        return s, mau

    def xu_ly(self, s, kieu_bong=None, o_do=(), mau=None):
        s, mau = self._mot_kieu(s, kieu_bong, mau); self.nao.dat_do(o_do, s.get("tui") or {}); self.nao.ctrl = s.get("ctrl"); self.nao.mo_bang = self.bm.ban; self.o_do = list(o_do); tiep = super().xu_ly(s, kieu_bong, o_do, mau); n = bool(self.ban.minh and self.ban.minh.nhot); self.so_nhot += n and not self.nhot_cu; self.nhot_cu = n
        self._nhot(s, s["t"]); m = self.ban.minh
        if 0.5 < s["gio"] < 179 and s.get("tre_mang") is not None: self.rtt.append(s["tre_mang"]); self.n_cu += bool(self.tsp["danh"] and self.nao.tt.cu)      # mạng của trận: để biết trận có "sạch" không (review lô 6)
        if 0.5 < s["gio"] < 179 and s["t"] - self.t_mau > 0.06 and self.t_mau > 0: self.dut.append(round((s["t"] - self.t_mau) * 1e3))      # đứt mẫu: game hoặc máy nghẽn
        self.t_mau = s["t"]
        if self.cb and not self.xem and self.cb.nhip(s["t"], s.get("huong_nhan"), bool(m and not m.nhot and not m.guc and s["gio"] > 0.5)):
            h = self.dk.giu; self.dk.nha_het(); self.dk.huong(h)                 # bảng vừa đóng: nhả rồi giữ lại từ đầu
        if not self.xem:
            if self.bm.ban and self.q and not self.bm._huy and self.q.viec != "nhot" and (self.q.muc or self._sap_no(s["t"])): self.bm.huy(); self.nao.mon.bang_huy = self.nao.mon.cho_bay is not None      # nguy GẦN trong lúc mở bảng: đóng ngay
            for mon in self.nao.bam: self._bam(mon, self.o_do)
        return tiep


def cat_ban():
    """đóng băng bản code sắp đánh (nao_pro + nao + mon) vào do_dac/ban_ghi/nao_dong_bang/pro_<mã>: lùi lại / so lại được"""
    k = os.path.join(D, "..", "do_dac", "ban_ghi", "nao_dong_bang", "pro_" + BAN)
    if os.path.isdir(k): return
    for x in ("nao_pro", "nao", "mon"): shutil.copytree(os.path.join(D, "..", x), os.path.join(k, x), ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))


def choi_that(a, lop=None, so_may=4, level="cuc_kho", duoi="_pro", mo_xe=True):
    """lop / so_may / level / duoi: công cụ đo (do_dac/do_dinh_luot.py) mượn đường dựng phòng KHOÁ + vòng trận này với lớp vòng chơi riêng, máy Rất dễ, bản ghi tên khác"""
    # ---- AN TOÀN (vòng 2a sau soi Codex 20/12): dùng CHUNG trình điều khiển phòng nao_pro/dieu_phong.py + nao_pro/choi_lo.mot với danh_lo:
    # hồ sơ cố định (xHyo, command3.txt, free6), đúng 1 PID cho tệp lệnh, khoá flock, cổng kiểm nick / kênh / màn / cờ nhường NGAY TRƯỚC mỗi lần gửi,
    # dựng phòng 1 lần rồi chỉ chơi trong ĐÚNG phòng đó (xác minh trước mỗi trận), dọn có xác nhận bằng bộ nhớ.
    import dieu_phong, choi_lo
    hs = an_toan.HO_SO["hlm36"]; pid, ly = an_toan.tim_pid(hs["lenh"], a.choi)
    if pid is None: in_log(f"KHÔNG ĐÁNH (chưa bấm gì): {ly}"); return dieu_phong.MA_CAN_NGUOI
    ok, ly = an_toan.kiem_nick_kenh(pid, hs["ten"], hs["kenh"], (2,))
    if not ok: in_log(f"KHÔNG ĐÁNH (chưa bấm gì): {ly}"); return 5
    if an_toan.co_nhuong(pid): in_log(f"KHÔNG ĐÁNH: cờ nhường quyền còn ({an_toan.co_nhuong(pid)}); người dùng trả quyền: python nao_pro/an_toan.py --tra-quyen {pid}"); return dieu_phong.MA_CAN_NGUOI
    fd = an_toan.giu_khoa_lo()
    if fd is None: in_log("BẬN: lô khác / việc nặng đang giữ khoá 'đang đánh': không đánh"); return dieu_phong.MA_BAN
    cong = dieu_phong.Cong(pid, "hlm36", in_log, so_may, level); canh = None; ph = None; ma_phong = None; ma = 3; guc = 0; mo = []
    cong.lay_mau_cap = getattr(a, "lay_mau_cap", False)
    def dung(*_):
        cong.dung = True  # không cắt ngang gui() giữa ghi lệnh và cập nhật p.giu
    cu = signal.signal(signal.SIGTERM, dung)

    class VongDung(lop or VongPro):
        def xu_ly(self, *args, **kw):
            if cong.dung or cong.hong: cong.co()
            return super().xu_ly(*args, **kw)

    try:
        if cong.lay_mau_cap and (so_may != 2 or level != "rat_de"):
            raise dieu_phong.Hong("lấy mẫu chỉ dùng phòng hai máy, hạ hai lần")
        if lop is None: cat_ban()
        import choi as _c
        canh = dieu_phong.CanhNguoi(pid, cong)
        cong.co()
        ph, lop_gac = choi_lo.chuan_bi(sys.modules[__name__], _c, pid, cong, VongDung)
        phong_khoa.khoa(ph, in_log, cong)
        ma_phong = dieu_phong.dung_phong(ph, cong, in_log, so_may, level)
        for i in range(0 if cong.lay_mau_cap else a.so):
            m, kq = choi_lo.mot(sys.modules[__name__], _c, ph, cong, lop_gac, ma_phong, in_log, duoi)
            if kq.get("file"): mo.append(os.path.join(D, "..", "do_dac", "ban_ghi", kq["file"]))
            cong.co()
            if m: ma = m; break
            kq.get("nguoi_that") and in_log(f"CÓ NGƯỜI THẬT trong trận: {kq['nguoi_that']} -> KHÔNG TÍNH trận này")
            in_log(f"Khiên tự động mất {kq.get('mat_auto')} (= dính thật), bị nhốt {kq.get('so_nhot')}")
            guc = guc + 1 if kq.get("guc") else 0
            if lop is None:
                sm = sach_mang.mot(mo[-1]); in_log(f"MẠNG (cham/sach_mang.py): {sach_mang.chu(sm)}")
                if i == 0 and not sm["sach"]: in_log("TRẬN ĐẦU MẠNG KHÔNG SẠCH: dừng (trận này không tính)"); ma = 6; break
            if (kq.get("so_nhot") or 0) >= 2: in_log(f"DỪNG CẢ ĐỢT: mình bị nhốt {kq['so_nhot']} lần trong 1 trận"); ma = 3; break
            if guc >= 2: in_log("DỪNG CẢ ĐỢT: gục 2 trận liền"); ma = 3; break
        else: ma = 0
    except SystemExit as e:
        if not cong.dung or e.code != 143: raise
        ma = 143
        in_log("Đã nhận TERM, dừng chơi và kiểm tra phòng")
    except dieu_phong.CanNguoi as e:
        in_log(f"CẦN NGƯỜI CAN THIỆP: {e}")
        ma = dieu_phong.MA_CAN_NGUOI
    except dieu_phong.Hong as e:
        in_log(f"PHÒNG HỎNG: {e}")
        ma = 1
    finally:
        try:
            try:
                if ph is not None and not cong.hong and ma != dieu_phong.MA_CAN_NGUOI:
                    if not dieu_phong.don(ph, cong, in_log, ma_phong, mo_bang=True):
                        in_log("DỌN KHÔNG XÁC NHẬN ĐƯỢC: cần người xem game")
                        ma = dieu_phong.MA_DON_HONG
            finally:
                if canh: canh.dung()
                signal.signal(signal.SIGTERM, cu)
            if cong.hong:
                in_log(f"CẦN NGƯỜI CAN THIỆP: {cong.hong}")
                ma = dieu_phong.MA_CAN_NGUOI
            elif cong.dung and ma != dieu_phong.MA_DON_HONG: ma = 143
            if cong.phong_mo:
                cong.bao_phong_mo()
                ma = dieu_phong.MA_PHONG_MO
            if mo_xe and not getattr(a, "khong_mo", False):
                for f in mo:
                    for x in (os.path.join(D, "mo_tran.py"), os.path.join(NAO, "mo_xe.py")):
                        subprocess.call(["nice", "-n", "10", sys.executable, x, f])
        finally:
            os.close(fd)
    return ma


def xem(f, tsp=None, im=False):
    from doc import NguonPhatLai
    from giu_phim import DieuKhien
    ng = NguonPhatLai(f, 0); v = VongPro(DieuKhien(), None, "xem", lambda ten, **k: None if im else print(ten, k), xem=True, tsp=tsp)
    while True:
        m = ng.lay()
        if m is None:
            if ng.het: break
            continue
        v.xu_ly(ng.s, mau=m)
    ds = sorted(v.tinh); print(f"{os.path.basename(f)}: tính p50 {ds[len(ds) // 2] * 1e3:.2f} p99 {ds[int(len(ds) * .99)] * 1e3:.2f} ms") if ds else None; return v


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); ap.add_argument("--choi", type=int); ap.add_argument("--xem"); ap.add_argument("--so", type=int, default=2); ap.add_argument("--giu-phong", action="store_true"); ap.add_argument("--cua-so", action="store_true"); ap.add_argument("--cho-xem", action="store_true", help="(cũ, giờ là mặc định)"); ap.add_argument("--dung-khi-bam", action="store_true", help="bấm chuột vào cửa sổ game là dừng (luật cũ)"); ap.add_argument("--nhan-vat", default="sieu_lucy,sieu_thien_su")
    ap.add_argument("--khong-mo", action="store_true", help="không chạy mo_tran / mo_xe sau trận"); a = ap.parse_args()      # nick / kênh / tệp lệnh: hồ sơ cố định an_toan.HO_SO, không có tham số đổi
    signal.signal(signal.SIGTERM, lambda *_: sys.exit(143))
    try: sys.exit(choi_that(a) if a.choi else xem(a.xem) and 0)
    except KeyboardInterrupt: sys.exit(130)
