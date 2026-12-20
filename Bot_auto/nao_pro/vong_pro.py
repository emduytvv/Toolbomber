"""VÒNG CHƠI + ĐIỂM VÀO của não chuyên nghiệp (HLM36, tên trong trận xHyo).

    python nao_pro/vong_pro.py --choi PID --so N [--giu-phong] [--cua-so] [--cho-xem]   chơi thật N trận: Thuyền Chiến 15, 4 máy Cực khó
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
import phong_khoa
from nap_mon import nap_mon
_bv = nap_mon("bang_v")[0]; BamMon, DieuKhienV, CanhBang = _bv.BamMon, _bv.DieuKhienV, _bv.CanhBang      # bấm món + bảng V: 1 bản chung ../mon/bang_v.py
from vat_pham import VatPham

TEN = "xHyo"
BAN = hashlib.md5(b"".join(open(os.path.join(x, f), "rb").read() for x in (D, NAO, os.path.join(D, "..", "mon")) for f in sorted(os.listdir(x)) if f.endswith((".py", ".json")))).hexdigest()[:8]      # dấu bản code: để biết cả lô cùng 1 bản


def doc_tsp():
    with open(os.path.join(D, "thong_so_pro.json"), encoding="utf-8") as f: return json.load(f)


class NguonMauPro(choi.NguonMau):
    """luồng đọc giao mẫu xong thì ĐỢI não tính + gửi phím rồi mới nén / ghi file: hai luồng không tranh GIL (p99 mẫu -> phím). Não rảnh hoặc quá 12 ms thì không đợi"""
    def __init__(self, g):
        super().__init__(g); truoc = g.doc.doc; self.xong = threading.Event(); self.xong.set()

        def doc():
            s = truoc(); NguonMauPro.xong_that = bool(s and s.get("xong")) or NguonMauPro.xong_that and bool(s and s.get("man") == 4)
            if s is not None and s["man"] == 4 and self.s is not None: self.s = {**self.s, "phi_tieu": self._phi_tieu(g.doc), "ctrl": self._ctrl(g.doc)}
            if s is not None and self.cho_mau: self.cho_mau = False; self.xong.clear(); self.xong.wait(0.012)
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
        super().__init__(dk, cs, ten_nguon, su_kien, xem); self.bm = BamMon(dk, self._sk); self.cb = CanhBang(dk, self.chup, self._sk, self.bm) if self.chup else None; self.o_do = (); self.tsp = tsp or doc_tsp(); self.nao = NaoPro(self.so, self.ts, self.tsp, self._sk, xem)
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
        """Người dùng BẤM CHUỘT vào cửa sổ để xem thì chơi tiếp (main 19/12 11:40); chỉ dừng khi họ GIỮ PHÍM HƯỚNG > 1 s (cách của san_boss/nick.py CanhPhim).
        Game nhận (0, 0) trong khi bot giữ phím = cửa sổ vừa đổi tiêu điểm, game xoá phím: nhấn lại ngay. Hướng KHÁC quá 1 s: nhả hết 0,4 s, game vẫn nhận hướng = người dùng bấm -> dừng; hết = phím kẹt -> chơi tiếp"""
        hn = s.get("huong_nhan"); ph = self.dk.phim; m = self.ban.minh; dk = self.dk
        if self.t_thu is not None:
            if now - self.t_thu < 0.4: return
            dk.thu = False; self.t_thu = self.t_lech = None
            if hn is not None and tuple(hn) != (0, 0): raise DungLai("người dùng đang giữ phím hướng")
            self.sk("pro_phim_ket"); return
        if hn is None or ph is None or dk.p is None or s["gio"] < 0.5 or m is None or m.nhot or tuple(hn) == VEC[ph]: self.t_lech = self.t_mat = None; return
        if tuple(hn) == (0, 0):
            self.t_lech = None; self.t_mat = self.t_mat or now
            if now - self.t_mat > 0.06 and now - self.t_bam_lai > 0.12: self.t_bam_lai = now; dk.p.len(MA_PHIM[ph]); dk.p.xuong(MA_PHIM[ph]); self.sk("pro_phim_lai", huong=ph)
            return
        self.t_mat = None; self.t_lech = self.t_lech or now
        if now - self.t_lech > 1.0: self.t_thu = now; dk.nha_het(); dk.thu = True; self.sk("pro_phim_thu", nhan=list(hn), giu=ph)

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
    if lop is None: cat_ban()
    choi.TEN_NHAN_VAT = TEN; choi.VongChoi = lop or VongPro; choi.NguonMau = NguonMauPro; choi.DieuKhien = DieuKhienV; PhongDo = choi.nap_phong(); os.environ["NHAN_VAT"] = a.nhan_vat
    sys.setswitchinterval(0.0005); choi.uu_tien(); ph = phong_khoa.khoa(PhongDo(a.choi, "hlm36"), in_log); VongPro.chup = staticmethod(ph.t.chup); cs = choi.CuaSoNhanh() if a.cua_so else None; nd = choi.NguoiDung(a.choi) if a.dung_khi_bam else None; guc = 0; mo = []
    try:
        for i in range(a.so):
            if not ph.dung(so_may, level, moi=i == 0 and ph.trong_phong() and not a.giu_phong): in_log("dựng phòng hỏng, dừng"); return 1
            x = phong_khoa.doc_phong(a.choi); la = [n for n, may in x["nguoi"] if not may and n != TEN] if x else None
            if not x or not x["khoa"] or la: in_log(f"KHÔNG vào trận: phòng khoá {x and x['khoa']}, người lạ {la}"); return 4
            in_log(f"phòng khoá, {sum(m for _, m in x['nguoi'])} máy, không có người lạ")
            f = os.path.join(D, "..", "do_dac", "ban_ghi", time.strftime("%Y%m%d_%H%M%S") + duoi + ".jsonl.gz"); in_log(f"trận {i + 1}/{a.so}, bản code {BAN}")
            v = choi.mot_tran(a.choi, ph, cs, f, nd)
            if v is None: return 1
            la = [n.ten for n in v.ban.may if not v.nao.la_may(n)]; la and in_log(f"CÓ NGƯỜI THẬT trong trận: {la} -> KHÔNG TÍNH trận này")
            in_log(f"tải máy đầu {v.tai:.0f} cuối {os.getloadavg()[0]:.0f}; đứt mẫu > 60 ms: {len(v.dut)} lần, lâu nhất {max(v.dut, default=0)} ms"); rt = sorted(getattr(v, "rtt", ())) or [0.0]; pc = 100.0 * getattr(v, "n_cu", 0) / max(len(rt), 1); c_ = v.tsp["dat"]["sach"]
            in_log(f"MẠNG {'SẠCH' if rt[int(len(rt) * .95)] < c_['tre_p95'] and pc < c_['cu_pt'] else 'KHÔNG SẠCH (đừng lấy trận này xếp hạng bản code)'}: trễ khứ hồi p50 / p95 {rt[len(rt) // 2] * 1e3:.0f} / {rt[int(len(rt) * .95)] * 1e3:.0f} ms, não coi là dữ liệu cũ {pc:.1f} % số nhịp (chi tiết + lệch vị trí: nao_pro/dat_lo.py)"); in_log(f"Khiên tự động mất {v.mat_auto} (= dính thật), bị nhốt {v.so_nhot}"); mo.append(f); sys.stdout.flush()
            if v.bo_tran(): raise DungLai("trận đứt giữa chừng lúc còn đang đánh: người dùng tự rời trận?")
            if v.so_nhot >= 2: raise DungLai(f"mình bị nhốt {v.so_nhot} lần trong 1 trận")
            in_log(f"về phòng: {ph.cho_phong(30)}"); guc = guc + 1 if v.guc else 0
            if guc >= 2: raise DungLai("gục 2 trận liền")
        return 0
    except DungLai as e: in_log(f"DỪNG CẢ ĐỢT: {e}"); return 3
    finally:
        for f in mo if mo_xe else (): [subprocess.call(["nice", "-n", "10", sys.executable, x, f]) for x in (os.path.join(D, "mo_tran.py"), os.path.join(NAO, "mo_xe.py"))]      # mổ SAU cả lô: không tranh CPU lúc đang đánh
        if nd: nd.song = False
        if cs: cs.dong()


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
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); ap.add_argument("--choi", type=int); ap.add_argument("--xem"); ap.add_argument("--so", type=int, default=2); ap.add_argument("--giu-phong", action="store_true"); ap.add_argument("--cua-so", action="store_true"); ap.add_argument("--cho-xem", action="store_true", help="(cũ, giờ là mặc định)"); ap.add_argument("--dung-khi-bam", action="store_true", help="bấm chuột vào cửa sổ game là dừng (luật cũ)"); ap.add_argument("--nhan-vat", default="sieu_lucy,sieu_thien_su"); a = ap.parse_args()
    signal.signal(signal.SIGTERM, lambda *_: sys.exit(143))
    try: sys.exit(choi_that(a) if a.choi else xem(a.xem) and 0)
    except KeyboardInterrupt: sys.exit(130)
