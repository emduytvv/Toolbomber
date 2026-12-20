"""TRÌNH ĐIỀU KHIỂN PHÒNG dùng chung cho mọi bản não (vòng 3 sau soi Codex 20/12/2026, tai_lieu/phan_tich/20261220_soi_ha_tang.md mục 1).
Hạ tầng, KHÔNG phải não. Mọi cú bấm chuột / phím ngoài trận của tool lô đi qua CỔNG (Cong.kiem) ngay trước khi gửi:
  - cờ dừng (SIGTERM) -> không bấm gì thêm (trừ lúc DỌN); cờ nhường quyền (người dùng cầm game) -> không bấm gì nữa;
  - đọc bộ nhớ: đúng nick + đúng kênh của hồ sơ cố định (an_toan.HO_SO), đúng màn; không đọc được -> không bấm gì nữa.
  Sai một lần là CỔNG KHOÁ HẲN: mọi lần gửi sau đều bị chặn (CanNguoi, mã 7 "cần người can thiệp").
Trong lúc bộ ghi trận mở (giữ socket đọc duy nhất), cổng đọc qua chính bộ ghi (BoGhiGac, đọc trong luồng của nó, đọc phòng trước F5).

    cong = Cong(pid, "hlm36", log); gan(ph, cong)            gắn cổng vào PhongDo (Tab.bam, F5 / phím của vao_tran, bộ ghi)
    dung_phong(ph, cong, log) -> mã phòng                      dựng phòng KHOÁ + xác minh (ném Hong nếu hỏng; nơi gọi phải dọn)
    xac_minh(ph, cong) -> (đúng?, lời, mã phòng)              mình là chủ, đủ máy, Cực khó, Thuyền Chiến 15, phòng KHOÁ, không người lạ
    don(ph, cong, log, ma_phong) -> True nếu đã XÁC NHẬN bằng bộ nhớ: ở sảnh + không hộp thoại. Chỉ rời đúng phòng ma_phong. Đang trận thì chờ hết trận.
"""
import os, sys, threading, time
D = os.path.dirname(os.path.abspath(__file__))
if D not in sys.path: sys.path.append(D)
import an_toan

MA_CAN_NGUOI, MA_MAT_PHONG, MA_DON_HONG, MA_BAN = 7, 8, 9, 10      # mã thoát riêng (README cham)


class CanNguoi(BaseException):
    """phải dừng mọi gửi: đổi nick / kênh, không đọc được bộ nhớ, người dùng cầm game, màn lạ. BaseException để không bị `except Exception` nuốt"""


class Hong(Exception):
    """dựng / xác minh phòng hỏng (chưa nguy hiểm: nơi gọi dọn rồi dừng)"""


class Cong:
    def __init__(self, pid, ho_so="hlm36", log=print, so_may=4, level="cuc_kho"):
        self.pid = int(pid); self.hs = an_toan.HO_SO[ho_so]; self.log = log; self.dung = False; self.don = False; self.hong = None; self.ghi = None
        self.so_may = so_may; self.level = level; self.so_lan = 0; self.phong_lo = None      # phong_lo: mã phòng do CHÍNH lô này tạo (phong_khoa ghi)

        self.bang_tao = self.cho_tao = self.cho_xn = False
        self.bang_map = False
        self.hop_map = None
        self.tab = self.ph = None
        self.dang_choi = False
        self.canh = None
        self.dau_ban = None
        self.dau_nao = None

    def _khoa(self, ly):
        if not self.hong: self.hong = ly; self.log(f"CỔNG KHOÁ: {ly} -> không gửi gì nữa, CẦN NGƯỜI CAN THIỆP")
        raise CanNguoi(self.hong)

    def doc(self):
        g = self.ghi
        if g is not None:
            if not g.chay: return None
            t0 = time.perf_counter()
            while time.perf_counter() - t0 < 1.0:
                x = g.trang
                if x is not None and x["t"] >= t0: return x if g.chay else None
                time.sleep(0.01)
            return None
        return an_toan.doc_sanh(self.pid, phong=True)

    def co(self):
        if self.hong: raise CanNguoi(self.hong)
        c = an_toan.co_nhuong(self.pid)
        if c: self._khoa(f"người dùng đã cầm game ({c})")
        if self.hong: raise CanNguoi(self.hong)
        if self.dung and not self.don: raise SystemExit(143)

    def kiem_gan(self, ph):
        if ph is not self.ph or ph.t is not self.tab:
            self._khoa("phòng chưa gắn đúng cổng")

    def kiem(self, viec, man=(2, 3), hop=0, gui=False, nhan=None):
        """Mỗi lệnh ngoài trận phải đi qua đây sau khi kiểm ảnh."""
        self.co()
        if gui and self.tab is not None:
            if self.canh: self.canh.kiem()
            pid, ly = an_toan.tim_pid(self.hs["lenh"], self.pid, self.tab.cmd)
            if pid != self.pid or self.tab.pid != self.pid: self._khoa(ly)
        x = self.doc()
        self.so_lan += 1
        if not x or x.get("ten") != self.hs["ten"] or x.get("kenh") != self.hs["kenh"]:
            self._khoa(f"mất phiên, sai nick/kênh hoặc không đọc được lúc {viec}")
        if x.get("man") not in man or (hop is not None and x.get("hop") != hop):
            self._khoa(f"sai màn {x.get('man')} hoặc hộp {x.get('hop')} lúc {viec}")
        # Chỉ ghi nhận, chưa bấm. TERM trong lúc đọc không được làm mất mã vừa thấy.
        if nhan is not None: nhan(x)
        self.co()
        return x

    def phong(self, x, du=False, roi=False):
        ly, ma, _ = kiem_phong(x.get("phong"), self, self.phong_lo, du, roi)
        if ly or not self.phong_lo: self._khoa(ly or "chưa có mã phòng")
        self.co()
        return ma

    def anh_sanh(self):
        import phong
        a = self.tab.chup()
        if (a is None or not phong.co_sanh(a) or phong.co_tao_phong(a)
                or phong.co_ban_do(a) or phong.co_moi_chu(a) or phong.co_moi_phu(a)):
            self._khoa("ảnh không phải sảnh sạch")

    def sanh_sach(self):
        self.anh_sanh()
        self.kiem("mở bảng tạo", (2,), gui=True)
        return True

    def bang(self):
        import phong
        a = self.tab.chup()
        if not self.bang_tao or a is None or not phong.co_tao_phong(a):
            self._khoa("không thấy đúng bảng tạo của lô")
        self.kiem("thao tác bảng tạo", (2,), 7, gui=True)

    def nhan_phong(self, x):
        if not self.cho_xn or self.phong_lo: self._khoa("không chờ tạo phòng")
        p = x.get("phong")
        ly, ma, _ = kiem_phong(p, self, None, False, True)
        if ly: self._khoa(ly)
        self.phong_lo = ma
        self.bang_tao = self.cho_xn = False
        self.log(f"nhận phòng vừa tạo {ma}")

    def _nhan_tao(self, x):
        if x["man"] == 3 and x["hop"] == 0 and self.cho_xn:
            self.nhan_phong(x)
        elif x["man"] != 2 or x["hop"] not in (0, 7):
            self._khoa("màn lạ khi chờ tạo phòng")
        elif self.cho_tao and x["hop"] == 7:
            self.bang_tao, self.cho_tao = True, False

    def doi_tao(self, giay=8):
        """Không coi sảnh thoáng qua sau XÁC NHẬN là đã dọn."""
        het = time.monotonic() + giay
        while time.monotonic() < het:
            x = self.kiem("đợi tạo phòng", (2, 3), None, nhan=self._nhan_tao)
            if self.phong_lo: return x["phong"]["room"]["locked"]
            if self.bang_tao and not self.cho_xn: return True
            time.sleep(.1)
        self._khoa("chưa xác nhận được kết quả tạo phòng")

    def chuot(self, xy):
        import phong
        if xy in ((764, 615), (717, 609)): self._khoa("nút cấm")
        if xy == phong.TAO_PHONG:
            if self.phong_lo or self.bang_tao or self.cho_tao or self.cho_xn: self._khoa("mở bảng sai lúc")
            self.sanh_sach()
            self.cho_tao = True
            return
        elif not self.phong_lo:
            self.bang()
            if self.cho_xn: self._khoa("đã gửi xác nhận, phải chờ phòng")
            if xy == phong.XN_TAO:
                self.cho_xn = True
                return
        else:
            roi = xy == phong.VE
            if roi and not self.don: self._khoa("rời ngoài bước dọn")
            if self.bang_map and not roi and xy != phong.CHON_BAN_DO:
                a = self.tab.chup()
                if a is None or not phong.co_ban_do(a): self._khoa("sai bảng bản đồ")
                x = self.kiem("chọn bản đồ", (3,), self.hop_map, gui=True)
                if x["hop"] in an_toan.TEN_HOP and x["hop"] != 0: self._khoa("hộp lạ trên bản đồ")
                self.hop_map = x["hop"]
            else:
                if xy in (phong.HUY_BAN_DO, phong.XN_BAN_DO): self._khoa("bảng bản đồ lạ")
                x = self.kiem("thao tác phòng", (3,), gui=True)
            self.phong(x, du=self.dang_choi and not roi, roi=roi)
            if xy == phong.CHON_BAN_DO: self.bang_map, self.hop_map = True, None
        self.co()


def kiem_phong(p, cong, ma_phong, du=True, roi=False):
    """Dựng cho phép chưa đủ máy. Chỉ rời phòng mở khi đọc rõ locked=False và đúng chủ."""
    if not isinstance(p, dict) or not isinstance(p.get("room"), dict) or not isinstance(p.get("players"), list):
        return "không đọc được room / players", None, []
    r, ng = p["room"], p["players"]
    ma = r.get("code")
    if not ma or (ma_phong is not None and ma != ma_phong):
        return f"sai mã phòng {ma}, cần {ma_phong}", ma, []
    if r.get("locked") is not True and not (roi and r.get("locked") is False):
        return f"phòng {ma} không xác minh được khoá", ma, []
    if not ng or any(not isinstance(n, dict) or not n.get("name") for n in ng):
        return "thiếu người trong phòng", ma, []
    may = [n for n in ng if n.get("bot") is True or n.get("bot") == 1]
    nguoi = [n for n in ng if n not in may]
    if len(nguoi) != 1 or nguoi[0]["name"] != cong.hs["ten"] or nguoi[0].get("bot") or any(n["name"] == cong.hs["ten"] for n in may):
        return "người lạ hoặc thiếu mình", ma, may
    minh = nguoi[0]
    chu = [r[k] for k in ("host","owner","master","leader","hostId") if r.get(k) not in (None, "")]
    if not chu or any(c not in (minh["name"], minh.get("pid"), minh.get("id")) for c in chu):
        return "không đúng chủ phòng", ma, may
    if len(may) > cong.so_may or (du and len(may) != cong.so_may):
        return f"{len(may)} máy, cần {cong.so_may}", ma, may
    return None, ma, may


def gac_phim(p, cong):
    """Một cổng cho mọi đường gui, cả luồng V. Sau dừng chỉ nhả đúng phím còn giữ."""
    gui = p.gui
    def gui_gac(ma, xuong):
        with p.khoa:
            if not xuong:
                if ma not in p.giu: return None
            else:
                cong.co()
                if ma == 96:  # F5
                    # F5 có thể bị nuốt. Đọc lại ảnh sau chọn nhân vật và mỗi lần thử.
                    ok, ly = kiem_anh(cong.ph, cong)
                    x = cong.kiem("F5", (3, 4), gui=True)
                    if x["man"] == 4: return None
                    if not ok: cong._khoa(ly)
                    cong.phong(x, du=True)
                elif not cong.dang_choi:
                    cong.bang()
                else:
                    g = cong.ghi
                    s = g.s if g and g.chay else None
                    if s and s["man"] == 4 and s["xong"]: return None
                    if not s or s["man"] != 4 or time.perf_counter()-s["t"] > 1:
                        cong._khoa("mất mẫu trong trận lúc gửi phím")
                    if (sum(n["minh"] and n["ten"] == cong.hs["ten"] for n in s["nguoi"]) != 1
                            or any(not n["minh"] and not (n.get("ma") or "").startswith("N") for n in s["nguoi"])):
                        cong._khoa("mất nick hoặc có người lạ trong trận")
                cong.co()
            return gui(ma, xuong)
    def nha():
        with p.khoa:
            for ma in tuple(p.giu): gui_gac(ma, False)
    def cam_mo(): cong._khoa("luồng phím đã đóng")
    p.gui, p.nha_het, p._mo = gui_gac, nha, cam_mo
    return p


def gan(ph, cong):
    """gắn cổng vào PhongDo: mọi Tab.bam (kể cả bấm lại trong bam_den, ve_sanh, chọn nhân vật) và phím F5 của vao_tran; bộ ghi trận đọc hộ cổng.
    Kiểm thêm: tệp lệnh chuột của Tab là của RIÊNG PID này (không game nào dùng chung)."""
    import phong
    from dieu_khien import nhan_vat
    t = cong.tab = ph.t
    goc = t.bam
    pid, ly = an_toan.tim_pid(cong.hs["lenh"], cong.pid, t.cmd)
    if pid != cong.pid or t.pid != cong.pid: cong._khoa(ly)

    def bam(x, y, dep=True):
        xy = (x, y)
        cong.chuot(xy)
        # Không để Tab gửi thêm lệnh di sau khi đổi màn.
        try:
            goc(x, y, dep=False)
        except Exception as e:
            cong._khoa(f"không xác nhận được lệnh chuột: {e}")
        if xy == phong.HUY_BAN_DO:
            cong.bang_map = False
        if t.lon and t.co_di and t.dep and dep and xy not in (
                phong.TAO_PHONG, phong.XN_TAO, phong.HUY_TAO, phong.VE,
                phong.CHON_BAN_DO, phong.XN_BAN_DO, phong.HUY_BAN_DO):
            time.sleep(.1)
            cong.chuot(xy)
            phong.chuot.di(t.cmd, *phong.cua_so.CHO_CHUOT)

    def di(tab, x, y, lon=False):
        if tab is not t: cong._khoa("sai cửa sổ")
        cong.phong(cong.kiem("rê trong phòng", (3,), gui=True), du=cong.dang_choi)
        return phong.chuot.di(t.cmd, x, y, lon=lon)

    if hasattr(t, "bam_den"):
        bam_den = t.bam_den
        def thu_lai(xy, *args, **kw):
            a = bam_den(xy, *args, **kw)
            if xy == phong.XN_BAN_DO and a is not None:
                cong.bang_map = False
            return a
        t.bam_den = thu_lai
    t.bam = bam
    t.ve_sanh = cong.sanh_sach
    t.dang_nhap = lambda *a, **k: cong._khoa("mất phiên")
    # Hai hàm này gọi chuot.di trực tiếp, không qua Tab.bam.
    nhan_vat._di = lambda tab, x, y: di(tab, x, y, tab.lon)
    nhan_vat._doi_ra = lambda tab: di(tab, *(phong.cua_so.CHO_CHUOT if tab.lon else nhan_vat.CHO_800))
    import ghi
    if not getattr(ghi.BoGhi, "_gac", False):
        goc_ghi = ghi.BoGhi

        class BoGhiGac(goc_ghi):
            _gac = True; CONG = None
            def __init__(s, pid, file=None, nghi=0.0015, moi=None):
                s.trang = None; s._t = 0.0; s._moi0 = moi
                super().__init__(pid, file, nghi, moi=s._kiem)
                if BoGhiGac.CONG is not None: BoGhiGac.CONG.ghi = s

            def _kiem(s, st):
                if s._moi0: s._moi0(st)
                now = time.perf_counter()
                if st["man"] == 4: s.trang = {**(s.trang or {"ten": None, "kenh": None, "ten_kenh": None, "hop": 0}), "man": 4, "t": now}; return      # trong trận: không đọc thêm (giữ nhịp bộ ghi)
                c = BoGhiGac.CONG
                if st["man"] in (0, 1) and c:
                    c.hong = c.hong or "mất phiên trong lúc ghi"
                if now - s._t > .1:
                    s._t = now
                    x = an_toan.doc_sanh_g(s.doc, phong=True)
                    s.trang = x or {"t": now}  # báo lỗi ngay cho cổng, không đợi mẫu sau che lỗi

            def su_kien(s, ten, **kw):
                c = BoGhiGac.CONG
                if ten == "vao_tran" and c and c.dau_ban:
                    kw.update(ban=c.dau_ban, dau_nao=c.dau_nao)
                super().su_kien(ten, **kw)

            def dong(s):
                c = BoGhiGac.CONG
                if c is not None and c.ghi is s: c.ghi = None
                super().dong()
        ghi.BoGhi = BoGhiGac
    ghi.BoGhi.CONG = cong
    cong.ph = ph
    return ph


def tao_ph(cong):
    """PhongDo đã gắn cổng + vá tạo phòng khoá, KHÔNG nạp não (dùng cho cha danh_lo / phong_lo)"""
    nao = os.path.join(D, "..", "nao")
    if nao not in sys.path: sys.path.insert(0, nao)
    import choi
    PhongDo = choi.nap_phong(); ph = PhongDo(cong.pid, cong.hs["nick_tab"]); gan(ph, cong)
    import phong_khoa
    phong_khoa.khoa(ph, cong.log, cong); return ph


# ---------------- phòng ----------------
def doc_phong(cong):
    """-> (json phòng | None, trạng thái sảnh) qua cổng (không bấm)"""
    x = an_toan.doc_sanh(cong.pid, phong=True) if cong.ghi is None else None
    return (x or {}).get("phong"), x


def xac_minh(ph, cong, ma_phong=None):
    """(đúng?, lời, mã phòng). Chỉ ĐỌC: bộ nhớ (khoá, người, chủ) + ảnh (máy, level, map). Phòng phải: khoá, có mình, đúng so_may máy, không người lạ,
    mình là chủ (cần trường chủ trong bộ nhớ), Cực khó, Thuyền Chiến 15; ma_phong (nếu có) phải trùng."""
    p, x = doc_phong(cong)
    if x is None: return False, "không đọc được bộ nhớ", None
    if x["ten"] != cong.hs["ten"] or x["kenh"] != cong.hs["kenh"]: return False, f"sai nick / kênh ({x['ten']}, {x['kenh']})", None
    if x["man"] != 3: return False, f"không ở phòng chờ ({an_toan.TEN_MAN.get(x['man'], x['man'])})", None
    if x.get("hop", 0) != 0: return False, "đang có hộp thoại", None
    ly, ma, may = kiem_phong(p, cong, ma_phong)
    if ly: return False, ly, ma
    ok, ly = kiem_anh(ph, cong)
    if not ok: return False, ly, ma
    return True, f"phòng {ma} khoá, mình + {len(may)} máy, Cực khó, {ph.d.ten_map}", ma


def kiem_anh(ph, cong):
    """Đối chiếu đủ máy, cấp và bản đồ bằng ảnh. Không bấm."""
    from dieu_khien import dung_phong as dp
    t = ph.t
    a = t.chup()
    if a is None: return False, "không chụp được cửa sổ"
    xs = dp.SLOT_X[:cong.so_may]
    if not all(dp.co_may(a, x) for x in xs): return False, f"ảnh: ô máy {[dp.co_may(a, x) for x in xs]}"
    if cong.level == "cuc_kho":
        # Cùng mẫu và vùng ảnh với Dung800.ck, chỉ đọc điểm vì ck có thể bấm chuột.
        d = [dp.diem_ck(a, x) for x in xs]
        if t.lon:
            dat, can = all(v >= dp.NGUONG_CK for v in d), f">= {dp.NGUONG_CK}"
        else:
            dat, can = all(v > ph.d.CK for v in d), f"> {ph.d.CK}"
        if not dat: return False, f"ảnh: level Cực khó chưa chắc (điểm {d}, cần {can})"
    dung_map = ph.d.trong_phong_map if t.lon else ph.d.phong_dung
    if not dung_map(a):
        anh = t.luu("xac_minh_map")
        return False, f"ảnh: khung BẢN ĐỒ không khớp {ph.d.ten_map}, ảnh {anh}"
    return True, ""


def dung_phong(ph, cong, log, so_may=4, level="cuc_kho"):
    """dựng phòng khoá mới (phong_khoa.khoa đã vá vào ph) rồi xác minh -> mã phòng. Hỏng -> Hong (nơi gọi dọn). Chỉ dựng khi đang ở SẢNH"""
    cong.kiem_gan(ph)
    cong.kiem("dựng phòng", (2,))
    # moi=True buộc đi qua ve_sanh chỉ đọc đã gắn, không tái sử dụng phòng có sẵn.
    if not ph.dung(so_may, level, moi=True): raise Hong("dựng phòng hỏng (xem log phòng)")
    if cong.dung: raise SystemExit(143)
    if not cong.phong_lo: cong._khoa("chưa nhận mã phòng")
    ok, ly, ma = xac_minh(ph, cong, cong.phong_lo)
    if not ok: cong._khoa(f"phòng vừa dựng không đạt: {ly}")
    cong.co()
    log(f"PHÒNG CỦA LÔ: {ly}"); return ma


def cho_het_tran(cong, log, gioi_han=200.0):
    """đang trong trận: KHÔNG bấm, chờ game tự về phòng chờ / sảnh -> trạng thái | None"""
    t0 = time.monotonic(); bao = False
    while time.monotonic() - t0 < gioi_han:
        x = cong.kiem("chờ hết trận", (2, 3, 4), None)
        if x["man"] != 4: return x
        if not bao: log("đang trong trận: chờ hết trận rồi mới dọn (không bấm)"); bao = True
        time.sleep(1.0)
    return None


def don(ph, cong, log, ma_phong=None, mo_bang=False):
    """rời ĐÚNG phòng của lô / đóng bảng TẠO PHÒNG do lô mở, rồi XÁC NHẬN bằng bộ nhớ: sảnh + không hộp thoại. -> True | False. Không bao giờ ném."""
    cong.don = True; ma_phong = ma_phong or cong.phong_lo
    try:
        if cong.hong: log(f"không dọn: cổng đã khoá ({cong.hong})"); return False
        cong.kiem_gan(ph)
        import phong as cp
        # mo_bang cũ không cấp quyền. Chỉ lệnh do cổng vừa phát mới có quyền.
        if cong.cho_xn or cong.cho_tao:
            cong.doi_tao()
        ma_phong = ma_phong or cong.phong_lo
        if ma_phong != cong.phong_lo: cong._khoa("mã phòng dọn không khớp")
        for lan in range(7):
            x = cong.kiem("dọn", (2, 3, 4), None)
            if x["man"] == 4:
                if not ma_phong or not cho_het_tran(cong, log): return False
                time.sleep(1.5)
                continue
            if x["man"] == 2 and x["hop"] == 0:
                cong.anh_sanh()
                cong.kiem("xác nhận sảnh sạch", (2,))
                log("ĐÃ VỀ SẢNH (bộ nhớ: sảnh, không hộp thoại)")
                return True
            if lan == 6: return False
            if x["man"] == 2 and x["hop"] == 7 and cong.bang_tao:
                ph.t.bam(*cp.HUY_TAO)
                cong.bang_tao = False
                time.sleep(.8)
            elif x["man"] == 3 and x["hop"] == 0:
                cong.phong(x, roi=True)
                ph.t.bam(*cp.VE)
                time.sleep(1.5)
            else:
                cong._khoa("bảng lạ lúc dọn")
        return False
    except CanNguoi as e: log(f"dọn dừng: {e}"); return False
    except Exception as e: log(f"dọn lỗi {e!r}"); return False


class CanhNguoi:
    """Suốt lô, kể cả khi game đã ở trước ngay từ đầu."""
    def __init__(self, pid, cong=None):
        self.pid, self.cong = pid, cong
        self.nghi = threading.Event()
        if cong: cong.canh = self
        self.kiem()
        self.luong = threading.Thread(target=self._vong, daemon=True)
        self.luong.start()

    def _truoc(self):
        try:
            import Quartz
            for w in Quartz.CGWindowListCopyWindowInfo(Quartz.kCGWindowListOptionOnScreenOnly | Quartz.kCGWindowListExcludeDesktopElements, 0) or ():
                if w.get("kCGWindowLayer") == 0 and w.get("kCGWindowOwnerPID") != os.getpid(): return w.get("kCGWindowOwnerPID")
        except Exception: return None

    def kiem(self):
        x = self._truoc()
        if x == self.pid or x is None:
            ly = "game ở trước" if x else "không xác định được cửa sổ ở trước"
            if self.cong: self.cong.hong = self.cong.hong or ly
            an_toan.nhuong(self.pid, ly)
            self.nghi.set()

    def _vong(self):
        while not self.nghi.wait(.2):
            self.kiem()

    def dung(self):
        self.nghi.set()
        self.luong.join(1)
