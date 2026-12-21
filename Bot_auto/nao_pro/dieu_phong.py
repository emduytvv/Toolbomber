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
import json, os, sys, threading, time
from pathlib import Path
D = os.path.dirname(os.path.abspath(__file__))
if D not in sys.path: sys.path.append(D)
import an_toan

MAU_DUYET = Path(D) / "mau"
NGUONG_CAP = Path(D) / "nguong_cap_may.json"
MAU_CHUP = Path(D).parent / "do_dac" / "ban_ghi" / "mau_cap"
CAC_CAP = ("thuong", "de", "rat_de")

MA_CAN_NGUOI, MA_MAT_PHONG, MA_DON_HONG, MA_BAN, MA_PHONG_MO = 7, 8, 9, 10, 11


class CanNguoi(BaseException):
    """phải dừng mọi gửi: đổi nick / kênh, không đọc được bộ nhớ, người dùng cầm game, màn lạ. BaseException để không bị `except Exception` nuốt"""


class Hong(Exception):
    """dựng / xác minh phòng hỏng (chưa nguy hiểm: nơi gọi dọn rồi dừng)"""


class Cong:
    def __init__(self, pid, ho_so="hlm36", log=print, so_may=4, level="cuc_kho"):
        self.pid = int(pid); self.hs = an_toan.HO_SO[ho_so]; self.log = log; self.dung = False; self.don = False; self.hong = None; self.ghi = None
        self.so_may = so_may; self.level = level; self.so_lan = 0; self.phong_lo = None      # phong_lo: mã phòng do CHÍNH lô này tạo (phong_khoa ghi)

        self.phong_mo = None  # mã cảnh báo, không cấp quyền rời
        self.lay_mau_cap = False
        self.bang_tao = self.cho_tao = self.cho_xn = False
        self.bang_map = self.cho_dong_map = False
        self.hop_map = None
        self.tab = self.ph = None
        self.dang_choi = False
        self.v_mo = False
        self.canh = None
        self.dau_ban = None
        self.dau_nao = None
        self.may_tran = (frozenset(), frozenset())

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
        # Game đang ghi lại danh sách máy thì một lần đọc có thể ra None (21/12 18:23, lô 18). Chỉ đọc lại khi KHÔNG đọc được;
        # đọc ra sai nick / kênh / màn thì vẫn khoá ngay bên dưới.
        for _ in range(4):
            if x is not None: break
            time.sleep(.06)
            self.co()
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

    def bao_phong_mo(self):
        self.log(f"PHÒNG CÓ THỂ ĐANG MỞ KHÔNG KHOÁ, mã {self.phong_mo}, cần người xử lý")

    def nhan_phong(self, x):
        if not self.cho_xn or self.phong_lo: self._khoa("không chờ tạo phòng")
        p = x.get("phong")
        r = p.get("room") if isinstance(p, dict) else None
        if isinstance(r, dict) and r.get("locked") is False:
            self.phong_mo = r.get("code") or "chưa rõ"
        ly, ma, _ = kiem_phong(p, self, None, False, True)
        if ly or x.get("hop") != 0:
            if self.phong_mo: self.bao_phong_mo()
            self._khoa(ly or "hộp lạ khi nhận phòng")
        self.phong_lo = ma
        self.bang_tao = self.cho_xn = False
        self.log(f"nhận phòng vừa tạo {ma}")

    def _nhan_tao(self, x):
        if x["man"] == 3 and self.cho_xn:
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

    def theo_may(self, ds):
        """Chỉ ghi nhận máy bị loại khi đã thấy đúng ID và cả hai cờ gục, hết sống."""
        if not ds: return
        tat_ca, da_loai = self.may_tran
        if not tat_ca:
            if len(ds) != self.so_may + 1: return
            tat_ca = frozenset(n.get("id") for n in ds if not n.get("minh")
                               and (n.get("ma") or "").startswith("N") and n.get("id"))
            if len(tat_ca) != self.so_may: return
        loai = set(da_loai)
        for n in ds:
            i = n.get("id")
            if i not in tat_ca: continue
            if n.get("guc") == 1 and n.get("song") == 0: loai.add(i)
            else: loai.discard(i)
        self.may_tran = tat_ca, frozenset(loai)

    def kiem_space(self, ds):
        tat_ca, da_loai = self.may_tran
        co = {n.get("id") for n in ds if not n["minh"]}
        if not tat_ca and len(ds) == self.so_may + 1 and len(co) == self.so_may and None not in co:
            return
        if (not tat_ca or len(co) != len(ds)-1 or not co <= tat_ca
                or not tat_ca - co <= da_loai):
            self._khoa("mẫu thiếu máy chưa xác nhận bị loại trước Space")

    def con_bang(self):
        self._khoa(f"còn ở trong phòng {self.phong_lo}, bảng đang mở")

    def anh_map(self):
        import phong
        a = self.tab.chup()
        if a is None: self._khoa(f"không kiểm được ảnh bảng trong phòng {self.phong_lo}")
        return phong.co_ban_do(a)

    def doi_dong_map(self):
        """Sau một lệnh đóng, chỉ quan sát cho đến khi cả ảnh và hộp đều sạch."""
        for _ in range(26):
            thay = self.anh_map()
            x = self.kiem("chờ đóng bản đồ", (3,), None)
            self.phong(x)
            if not thay and x["hop"] == 0:
                self.bang_map = self.cho_dong_map = False
                self.hop_map = None
                return
            time.sleep(.1)
        self.con_bang()

    def don_map(self, x):
        import phong
        if self.bang_map and self.cho_dong_map:
            self.doi_dong_map()
            return
        if not self.bang_map:
            if x["hop"] != 0: self.con_bang()
            return
        # Lệnh mở có thể vừa gửi khi TERM tới. Không đoán mã hộp khác 0.
        for _ in range(26):
            if x["hop"] != (self.hop_map if self.hop_map is not None else 0):
                self.con_bang()
            if self.anh_map():
                self.tab.bam(*phong.HUY_BAN_DO)
                return
            time.sleep(.1)
            x = self.kiem("chờ bảng bản đồ", (3,), None)
            self.phong(x)
        self.con_bang()

    def chuot(self, xy):
        """Trả False nếu đã về sảnh, để bước dọn chỉ xác nhận và bỏ lệnh VỀ."""
        import phong
        if xy in ((764, 615), (717, 609)): self._khoa("nút cấm")
        if xy == phong.VE and not self.phong_lo: self._khoa("chưa nhận phòng để rời")
        if xy == phong.TAO_PHONG:
            if self.phong_lo or self.bang_tao or self.cho_tao or self.cho_xn: self._khoa("mở bảng sai lúc")
            self.sanh_sach()
            self.cho_tao = True
            return True
        elif not self.phong_lo:
            self.bang()
            if self.cho_xn: self._khoa("đã gửi xác nhận, phải chờ phòng")
            if xy == phong.XN_TAO:
                self.cho_xn = True
                return True
        else:
            if xy == phong.VE:
                if not self.don: self._khoa("rời ngoài bước dọn")
                if self.bang_map or self.cho_dong_map: self.con_bang()
                for cuoi in (False, True):
                    if self.anh_map(): self.con_bang()
                    # Đọc lại sau từng ảnh. Lần cuối kiểm cả PID và quyền gửi.
                    x = self.kiem("rời phòng", (2, 3), None, gui=cuoi)
                    if x["hop"] != 0: self.con_bang()
                    if x["man"] == 2: return False
                    self.phong(x, roi=True)
                return True
            elif self.bang_map and xy != phong.CHON_BAN_DO:
                if not self.anh_map(): self.con_bang()
                x = self.kiem("chọn bản đồ", (3,), None, gui=True)
                if self.hop_map is not None and x["hop"] != self.hop_map: self.con_bang()
                if self.don and (xy != phong.HUY_BAN_DO or self.cho_dong_map
                                 or x["hop"] != (self.hop_map or 0)): self.con_bang()
                if x["hop"] in an_toan.TEN_HOP and x["hop"] != 0: self._khoa("hộp lạ trên bản đồ")
                self.hop_map = x["hop"]
            else:
                if xy in (phong.HUY_BAN_DO, phong.XN_BAN_DO): self._khoa("bảng bản đồ lạ")
                if xy == phong.CHON_BAN_DO and self.anh_map(): self.con_bang()
                x = self.kiem("thao tác phòng", (3,), gui=True)
            self.phong(x, du=self.dang_choi)
        self.co()
        return True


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
    dinh_danh = tuple(v for v in (minh["name"], minh.get("pid"), minh.get("id"))
                      if type(v) in (str, int))
    if not chu or any(type(c) not in (str, int) or c not in dinh_danh for c in chu):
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
                    if cong.lay_mau_cap: raise Hong("chỉ lấy mẫu cấp máy, cấm F5")
                    # F5 có thể bị nuốt. Đọc lại ảnh sau chọn nhân vật và mỗi lần thử.
                    if _hlm800(cong.ph):
                        a = cong.ph.t.chup()
                        ok, ly = _kiem_may(cong.ph, cong, a)
                    else:
                        a = None
                        ok, ly = kiem_anh(cong.ph, cong)
                    x = cong.kiem("F5", (3, 4), gui=True)
                    if x["man"] == 4: return None
                    if not ok: cong._khoa(ly)
                    cong.phong(x, du=True)
                    if len(x["phong"]["players"]) != cong.so_may + 1:
                        cong._khoa("không đủ người trước F5")
                    if a is not None:
                        ok, ly = _map_800(cong, a, x["phong"]["room"])
                        if not ok: cong._khoa(ly)
                elif not cong.dang_choi:
                    cong.bang()
                else:
                    g = cong.ghi
                    s = g.s if g and g.chay else None
                    if s and s["man"] == 4 and s["xong"]: return None
                    if not s or s["man"] != 4 or time.perf_counter()-s["t"] > 1:
                        cong._khoa("mất mẫu trong trận lúc gửi phím")
                    if (not s.get("nguoi")
                            or sum(n["minh"] and n["ten"] == cong.hs["ten"] for n in s["nguoi"]) != 1
                            or any(not n["minh"] and not (n.get("ma") or "").startswith("N") for n in s["nguoi"])):
                        cong._khoa("mất nick hoặc có người lạ trong trận")
                    if ma == 49: cong.kiem_space(s["nguoi"])
                cong.co()
            t = gui(ma, xuong)
            # Chỉ theo dõi lệnh đã gửi. V bật/tắt, Ctrl chọn món và đóng.
            if xuong and ma == 9: cong.v_mo = not cong.v_mo
            if xuong and ma == 59: cong.v_mo = False
            return t
    def nha():
        with p.khoa:
            for ma in tuple(p.giu): gui_gac(ma, False)
    def cam_mo(): cong._khoa("luồng phím đã đóng")
    p.gui, p.nha_het, p._mo = gui_gac, nha, cam_mo
    return p


SONG = "/private/tmp/hlm36_truc_tiep.jsonl"


def _mo_song():
    """File trực tiếp của trận này. Tạo file MỚI rồi đổi tên đè lên để cửa sổ đang mở nhận ra trận mới."""
    try:
        f = open(SONG + ".moi", "w", encoding="utf-8", buffering=1)
        os.replace(SONG + ".moi", SONG)
        return f
    except OSError: return None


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
        if not cong.chuot(xy): return
        # Không để Tab gửi thêm lệnh di sau khi đổi màn.
        try:
            goc(x, y, dep=False)
        except Exception as e:
            cong._khoa(f"không xác nhận được lệnh chuột: {e}")
        if xy == phong.CHON_BAN_DO:
            # Chỉ có quyền sau khi lệnh mở thực sự đã qua Tab.bam.
            cong.bang_map, cong.cho_dong_map, cong.hop_map = True, False, None
        if xy in (phong.HUY_BAN_DO, phong.XN_BAN_DO):
            cong.cho_dong_map = True
            if xy == phong.HUY_BAN_DO: cong.doi_dong_map()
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
                cong.doi_dong_map()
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
                s.trang = None; s._t = 0.0; s._moi0 = moi; s._song = _mo_song() if file else None
                if BoGhiGac.CONG is not None:
                    BoGhiGac.CONG.may_tran = (frozenset(), frozenset())
                super().__init__(pid, file, nghi, moi=s._kiem)
                if BoGhiGac.CONG is not None: BoGhiGac.CONG.ghi = s

            def _kiem(s, st):
                if s._moi0: s._moi0(st)
                now = time.perf_counter()
                c = BoGhiGac.CONG
                if st["man"] == 4:
                    if c: c.theo_may(st.get("nguoi"))
                    s.trang = {**(s.trang or {"ten": None, "kenh": None, "ten_kenh": None, "hop": 0}), "man": 4, "t": now}
                    return
                if st["man"] in (0, 1) and c:
                    c.hong = c.hong or "mất phiên trong lúc ghi"
                if now - s._t > .1:
                    s._t = now
                    x = an_toan.doc_sanh_g(s.doc, phong=True)
                    if x is None and c:
                        c.hong = c.hong or "lỗi hoặc quá hạn đọc phòng qua bộ ghi"
                    s.trang = x or {"t": now}

            def _viet(s, d):
                """Chép thêm một bản không nén cho cửa sổ theo dõi (bang_theo_doi.py). Hỏng thì bỏ, không được làm phiền bộ ghi."""
                if s._song is None: return super()._viet(d)
                dong = json.dumps(d, ensure_ascii=False, separators=(",", ":")) + "\n"      # cùng dạng ghi.BoGhi._viet, mã hoá một lần cho cả hai file
                with s.khoa:
                    if s.f: s.f.write(dong)
                    try: s._song.write(dong)
                    except (OSError, ValueError): s._song = None

            def su_kien(s, ten, **kw):
                c = BoGhiGac.CONG
                if ten == "vao_tran" and c and c.dau_ban:
                    kw.update(ban=c.dau_ban, dau_nao=c.dau_nao)
                super().su_kien(ten, **kw)

            def dong(s):
                c = BoGhiGac.CONG
                if c is not None and c.ghi is s: c.ghi = None
                super().dong()
                f, s._song = s._song, None
                if f is not None: f.close()
        ghi.BoGhi = BoGhiGac
    ghi.BoGhi.CONG = cong
    cong.ph = ph
    if _hlm800(ph):
        # PhongDo.dung và Dung800.chon đều gọi phong_dung trên cùng đối tượng.
        # Không đổi phép xem trước tên trong bảng chọn.
        def phong_dung(a):
            x = cong.kiem("soát bản đồ", (3,))
            cong.phong(x)
            ok, ph.d.ly_map = _map_800(cong, a, x["phong"]["room"])
            return ok
        ph.d.phong_dung = phong_dung
        ph.log_dung = cong.log
    if cong.level == "rat_de": _theo_cap_may(ph, cong)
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


def _bieu_tuong(a, x):
    """Vùng 20×20 của LEVEL như SANH.md, ảnh Tab đã quy về 800."""
    if getattr(a, "shape", ()) != (632, 800, 3): return None
    m = a[328:348, x+18:x+38]
    return m.copy() if m.std(axis=(0, 1)).max() > 10 else None


def _giong(m, n):
    import cv2
    return float(cv2.matchTemplate(m, n, cv2.TM_CCOEFF_NORMED)[0, 0])


def _khop_cap(m, n):
    """So phần ảnh trùng nhau ở độ lệch tối đa 1 px. Giữ nguyên 20×20 khi không lệch."""
    def cat(a, x, y):
        return a[max(0, y):min(20, 20+y), max(0, x):min(20, 20+x)]
    return max(_giong(cat(m, x, y), cat(n, -x, -y))
               for y in (-1, 0, 1) for x in (-1, 0, 1))


def _nguong_cap():
    try:
        ts = json.loads(NGUONG_CAP.read_text(encoding="utf-8"))
        for k in ("nguong_rat_de", "bien", "khac_cap", "chenh_xam_toi_da", "sang_toi_thieu", "chenh_do_lam_toi_thieu"):
            gioi_han = 1 if k in ("nguong_rat_de", "bien", "khac_cap") else 255
            if type(ts[k]) not in (float, int) or not 0 < ts[k] <= gioi_han:
                raise ValueError(f"{k} phải thuộc (0, {gioi_han}]")
        if ts["khac_cap"] > .97 or ts["chenh_xam_toi_da"] >= ts["chenh_do_lam_toi_thieu"]:
            raise ValueError("ngưỡng khác cấp hoặc nhóm màu chồng nhau")
        return ts
    except (OSError, ValueError, KeyError, TypeError) as e:
        raise Hong(f"không đọc được {NGUONG_CAP}: {e}") from e


def _mau_nap(m, ts):
    """BGR 20×20. Hàng 5–7 vẫn trong nắp khi ảnh xê dịch một pixel."""
    nap = m[5:8, 4:15].astype(float)
    sang = nap.max(axis=2)
    chenh = (sang - nap.min(axis=2)).mean()
    do_lam = (nap[:, :, 2] - nap[:, :, 0]).mean()
    nhom = "không rõ"
    if sang.mean() >= ts["sang_toi_thieu"]:
        if chenh <= ts["chenh_xam_toi_da"]: nhom = "xám"
        elif do_lam >= ts["chenh_do_lam_toi_thieu"]: nhom = "cam"
        elif do_lam <= -ts["chenh_do_lam_toi_thieu"]: nhom = "xanh dương"
    return nhom, f"nắp {nhom}, chênh {chenh:.2f}, đỏ−lam {do_lam:.2f}, sáng {sang.mean():.2f}"


def _doc_mau_cap():
    """Đọc lại cả ba mẫu đã duyệt kể cả khi thử lại F5. Hong vẫn cho dọn có kiểm."""
    import cv2
    mau = []
    for cap in CAC_CAP:
        f = MAU_DUYET / f"level_{cap}.png"
        m = cv2.imread(str(f), cv2.IMREAD_COLOR) if f.is_file() else None
        if m is None or m.shape != (20, 20, 3) or m.std(axis=(0, 1)).max() <= 10:
            raise Hong(f"thiếu hoặc sai mẫu {f}. Chạy do_dac/do_dinh_luot.py <PID> --lay-mau-cap rồi duyệt và chép đủ 3 mẫu")
        mau.append(m)
    return mau


def _luu_cap(thu_muc, x, moc, loai, a):
    import cv2
    f = thu_muc / f"o_{x:03d}_{moc}_level_{CAC_CAP[moc]}_{loai}.png"
    try:
        if a is None or not cv2.imwrite(str(f), a): raise Hong(f"không lưu được {f}")
    except cv2.error as e:
        raise Hong(f"không lưu được {f}: {e}") from e


def _bang_cap(cong):
    ds = [(f"{x}_{CAC_CAP[i]}", m) for x, (_, anh) in cong.cap_may.items() for i, m in enumerate(anh)]
    cong.log("Điểm giống nhau giữa các biểu tượng, tên cấp theo thứ tự bấm, cần duyệt chữ vàng")
    cong.log(" "*13 + "".join(f"{ten:>13}" for ten, _ in ds))
    for ten, m in ds:
        cong.log(f"{ten:>13}" + "".join(f"{_giong(m, n):13.4f}" for _, n in ds))


def _theo_cap_may(ph, cong):
    """BOTS.md: máy mới ở Thường, mỗi lần hạ một cấp. Chỉ theo hai lệnh có sẵn
    của PhongDo, lưu ba biểu tượng trong RAM của chính phòng này."""
    from dieu_khien import dung_phong as dp, nhan_vat
    t = ph.t
    if not hasattr(t, "bam_den"): return
    bam_den, bam = t.bam_den, t.bam
    cap = cong.cap_may = {}
    xs = dp.SLOT_X[:cong.so_may]
    ts = _nguong_cap()
    if cong.lay_mau_cap:
        thu_muc = MAU_CHUP / time.strftime("%Y%m%d_%H%M%S")
        try: thu_muc.mkdir(parents=True, exist_ok=False)
        except OSError as e: raise Hong(f"không tạo được thư mục lấy mẫu: {e}") from e
        cong.log(f"Ảnh cấp máy lưu tại {thu_muc}")

    def chup_sau_bam(x, y, o, moc):
        # Tab 1200 tự dời sau 0,1 s. Để doc() dời qua cổng sau ảnh toàn cửa sổ.
        bam(x, y, dep=False)
        time.sleep(.1)
        a = t.chup()
        cong.co()
        if getattr(a, "shape", ()) != (632, 800, 3): raise Hong(f"ô {o}: thiếu ảnh toàn cửa sổ")
        _luu_cap(thu_muc, o, moc, "cua_so", a)

    def doc(x):
        if not t.co_di: raise Hong("không thể dời con trỏ game khỏi biểu tượng cấp máy")
        nhan_vat._doi_ra(t)  # qua cổng di của gan, kể cả cửa sổ 800
        time.sleep(.35)
        a = t.chup()
        time.sleep(.12)
        b = t.chup()
        m, n = _bieu_tuong(a, x), _bieu_tuong(b, x)
        if (m is None or n is None or not dp.co_may(a, x) or not dp.co_may(b, x)
                or not _giong(m, n) >= .97):
            raise Hong(f"ô {x}: không đọc được biểu tượng cấp máy ổn định")
        cong.co()
        if cong.lay_mau_cap:
            moc = len(cap[x][1]) if x in cap else 0
            _luu_cap(thu_muc, x, moc, "bieu_tuong", n)
            cong.log(f"ô {x} mốc {moc} ({CAC_CAP[moc]} dự kiến): {_mau_nap(n, ts)[1]}")
        return n

    def them(xy, *args, **kw):
        x, y = xy
        if y != 318 or x not in xs or not cong.phong_lo or cong.bang_map or cong.dang_choi:
            return bam_den(xy, *args, **kw)
        truoc = t.chup()
        if truoc is None or dp.co_may(truoc, x) or x in cap:
            raise Hong(f"ô {x}: không chứng minh được là máy mới")
        a = bam_den(xy, *args, **kw)
        if a is not None:
            cap[x] = (cong.phong_lo, [doc(x)])
        return a

    def ha(x, y, *args, **kw):
        if (cong.lay_mau_cap and y == 318 and x in xs and cong.phong_lo
                and not cong.bang_map and not cong.dang_choi and not cong.don):
            return chup_sau_bam(x, y, x, 0)
        o = x - 32
        if (y != dp.LV_XUONG_Y or o not in xs or not cong.phong_lo or cong.bang_map
                or cong.dang_choi or cong.don):
            return bam(x, y, *args, **kw)
        ma, anh = cap.get(o, (None, []))
        if ma != cong.phong_lo or len(anh) not in (1, 2): raise Hong(f"ô {o}: thiếu mốc cấp máy")
        if cong.lay_mau_cap: chup_sau_bam(x, y, o, len(anh))
        else: bam(x, y, *args, **kw)
        moi = doc(o)
        if not all(_giong(cu, moi) < ts["khac_cap"] for cu in anh):
            raise Hong(f"ô {o}: chưa xác minh được lần hạ cấp thứ {len(anh)}")
        anh.append(moi)

    t.bam_den, t.bam = them, ha


CAP_MAY = {"rat_de": "Rất dễ", "cuc_kho": "Cực khó", "thuong": "Thường (chưa kiểm bằng ảnh)"}


def _hlm800(ph):
    return (not ph.t.lon and getattr(ph, "nick", None) == "hlm36"
            and getattr(ph.d, "map", None) == "tc15")


def _map_800(cong, a, room):
    """Chỉ dùng ảnh thay tên khi đã xác minh phòng và thiếu cả hai mã riêng."""
    import cv2, phong
    from dieu_khien import dung_phong as dp
    if cong.bang_map or cong.cho_dong_map: return False, "chưa đóng bảng bản đồ"
    if getattr(a, "shape", ()) != (632, 800, 3): return False, "thiếu ảnh phòng 800×632"
    if phong.co_ban_do(a): return False, "bảng chọn bản đồ còn mở"
    label, ma, nhom = (room.get(k) for k in ("olabel", "omap", "map"))
    # Mã map là chuẩn. Tên và nhóm đổi theo admin (đo 21/12/2026: "Leo hạng 9", nhóm army, mã vẫn Patrit14) nên chỉ xét tên khi thiếu mã.
    if ma == "Patrit14": return True, f"bộ nhớ Patrit14 ({label})"
    sai = ma not in (None, "") or label not in (None, "", "Thuyền Chiến 15", "Leo hạng 9")
    if not sai and label: return True, f"bộ nhớ {label}"
    # Bộ nhớ sai thì điểm chỉ để chẩn đoán.
    vung = a[372:402, 640:780]
    def diem(mau):
        if mau is None: return -1.
        return cv2.minMaxLoc(cv2.matchTemplate(vung, mau, cv2.TM_CCOEFF_NORMED))[1]
    tc, l9 = diem(dp.TEN_PHONG), diem(dp.TEN_PHONG_L9)
    moi = diem(cv2.imread(str(MAU_DUYET / "ten_map_leo9_phong_800.png")))
    cu, nguong = cong.ph.d.TEN, .95
    ly = f"tên bản đồ TC15 {tc:.4f}, Leo9 {l9:.4f} (cần > {cu}), Leo9_800 {moi:.4f} (cần ≥ {nguong})"
    if sai:
        return False, f"bộ nhớ sai olabel={label!r}, omap={ma!r}, map={nhom!r}. {ly}"
    return max(tc, l9) > cu or moi >= nguong, ly


def xac_minh(ph, cong, ma_phong=None):
    """(đúng?, lời, mã phòng). Chỉ ĐỌC: bộ nhớ (khoá, người, chủ, map) + ảnh (máy, level, map dự phòng). Phòng phải: khoá, có mình, đúng so_may máy, không người lạ,
    mình là chủ (cần trường chủ trong bộ nhớ), đúng cấp máy, Thuyền Chiến 15; ma_phong (nếu có) phải trùng."""
    p, x = doc_phong(cong)
    if x is None: return False, "không đọc được bộ nhớ", None
    if x["ten"] != cong.hs["ten"] or x["kenh"] != cong.hs["kenh"]: return False, f"sai nick / kênh ({x['ten']}, {x['kenh']})", None
    if x["man"] != 3: return False, f"không ở phòng chờ ({an_toan.TEN_MAN.get(x['man'], x['man'])})", None
    if x.get("hop", 0) != 0: return False, "đang có hộp thoại", None
    ly, ma, may = kiem_phong(p, cong, ma_phong)
    if ly: return False, ly, ma
    ok, ly = kiem_anh(ph, cong, p["room"])
    if not ok: return False, ly, ma
    cap = CAP_MAY[cong.level]
    if cong.lay_mau_cap: cap = "đã hạ hai lần, chờ duyệt mẫu"
    return True, f"phòng {ma} khoá, mình + {len(may)} máy, {cap}, {ph.d.ten_map}", ma


def kiem_anh(ph, cong, room=None):
    """Đối chiếu ảnh máy và bản đồ của chính phòng đã kiểm."""
    a = ph.t.chup()
    ok, ly = _kiem_may(ph, cong, a)
    if not ok: return False, ly
    if _hlm800(ph):
        if room is None:
            x = cong.kiem("soát bản đồ", (3,))
            cong.phong(x, du=True)
            room = x["phong"]["room"]
        return _map_800(cong, a, room)
    dung_map = ph.d.trong_phong_map if ph.t.lon else ph.d.phong_dung
    if not dung_map(a):
        anh = ph.t.luu("xac_minh_map")
        return False, f"ảnh: khung BẢN ĐỒ không khớp {ph.d.ten_map}, ảnh {anh}"
    return True, ""


def _kiem_may(ph, cong, a):
    if not isinstance(cong.level, str) or cong.level not in CAP_MAY:
        return False, f"cấp máy lạ: {cong.level!r}"
    from dieu_khien import dung_phong as dp
    t = ph.t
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
    elif cong.level == "rat_de":
        if not cong.phong_lo or len(xs) != cong.so_may or not xs:
            return False, "thiếu phòng hoặc ô máy để xác minh Rất dễ"
        cap_may = getattr(cong, "cap_may", {})
        if not cap_may: return False, "thiếu bằng chứng hạ cấp máy"
        if not cong.lay_mau_cap:
            ts, mau = _nguong_cap(), _doc_mau_cap()
            nguong, bien = ts["nguong_rat_de"], ts["bien"]
        for x in xs:
            ma, anh = cap_may.get(x, (None, []))
            if ma != cong.phong_lo or len(anh) != 3:
                return False, f"ô {x}: thiếu bằng chứng hạ từ Thường xuống Rất dễ"
            m = _bieu_tuong(a, x)
            if (m is None or not _khop_cap(anh[-1], m) >= .97
                    or not dp.diem_ck(a, x) < (dp.NGUONG_CK if t.lon else ph.d.CK)
                    or not dp.diem_level(a, x) < dp.NGUONG_SK):
                return False, f"ô {x}: ảnh không xác minh được cấp Rất dễ"
            if not cong.lay_mau_cap:
                thuong, de, rat_de = (_khop_cap(m, n) for n in mau)
                nhom, so = _mau_nap(m, ts)
                if not (nhom == "xám" and rat_de >= nguong and rat_de - max(thuong, de) >= bien):
                    return False, (f"ô {x}: Thường {thuong:.4f}, Dễ {de:.4f}, Rất dễ {rat_de:.4f}, "
                                   f"{so}. Cần nắp xám, Rất dễ ≥ {nguong} và hơn cả hai cấp ≥ {bien}")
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
    if cong.lay_mau_cap: _bang_cap(cong)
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
        da_roi = False
        for lan in range(7):
            x = cong.kiem("dọn", (2, 3, 4), None)
            if x["man"] == 4:
                if not ma_phong or not cho_het_tran(cong, log): return False
                time.sleep(1.5)
                continue
            if x["man"] == 2 and x["hop"] == 0:
                cong.anh_sanh()
                cong.kiem("xác nhận sảnh sạch", (2,))
                cong.phong_mo = None
                log("ĐÃ VỀ SẢNH (bộ nhớ: sảnh, không hộp thoại)")
                return True
            if lan == 6: return False
            if x["man"] == 2 and x["hop"] == 7 and cong.bang_tao:
                ph.t.bam(*cp.HUY_TAO)
                cong.bang_tao = False
                time.sleep(.8)
            elif x["man"] == 3:
                cong.phong(x, roi=True)
                cong.don_map(x)
                if not da_roi:
                    ph.t.bam(*cp.VE)
                    da_roi = True
                elif cong.anh_map():
                    cong.con_bang()
                time.sleep(1.5)
            else:
                cong._khoa("bảng lạ lúc dọn")
        return False
    except CanNguoi as e: log(f"dọn dừng: {e}"); return False
    except Exception as e: log(f"dọn lỗi {e!r}"); return False


# 21/12/2026, người dùng báo “cứ mỗi lần tôi click vào game bom là nó tự dừng lại”.
# Mặc định cho phép đưa game lên xem. Bật True để khoá cả khi không đọc được tiêu điểm.
KHOA_KHI_GAME_TRUOC = False


class CanhNguoi:
    """Theo dõi tiêu điểm suốt lô. VongPro._phim_la kiểm hướng người chơi riêng."""
    def __init__(self, pid, cong=None):
        self.pid, self.cong = pid, cong
        self.nghi = threading.Event()
        self._khoa_doc = threading.Lock()
        self._dang_truoc = False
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
        # Cong.kiem và luồng canh có thể cùng đọc ngay trước một lệnh.
        with self._khoa_doc:
            if self.nghi.is_set(): return
            x = self._truoc()
            if KHOA_KHI_GAME_TRUOC and (x == self.pid or x is None):
                ly = "game ở trước" if x == self.pid else "không xác định được cửa sổ ở trước"
                if self.cong: self.cong.hong = self.cong.hong or ly
                an_toan.nhuong(self.pid, ly)
                self.nghi.set()
                return
            if x is None: return  # giữ trạng thái đã biết, không suy ra game vừa lùi
            truoc = x == self.pid
            if truoc == self._dang_truoc: return
            self._dang_truoc = truoc
            # Con thừa kế khoá. Chỉ cha ghi để không lặp cùng một lần đổi.
            if not os.environ.get("SACNUOC_KHOA_FD"):
                log = self.cong.log if self.cong else print
                log("game lên trước" if truoc else "game hết ở trước")

    def _vong(self):
        while not self.nghi.wait(.2):
            self.kiem()

    def dung(self):
        self.nghi.set()
        self.luong.join(1)
