"""TRÌNH ĐIỀU KHIỂN PHÒNG dùng chung cho mọi bản não (vòng 2a sau soi Codex 20/12/2026, tai_lieu/phan_tich/20261220_soi_ha_tang.md mục 1).
Hạ tầng, KHÔNG phải não. Mọi cú bấm chuột / phím ngoài trận của tool lô đi qua CỔNG (Cong.kiem) ngay trước khi gửi:
  - cờ dừng (SIGTERM) -> không bấm gì thêm (trừ lúc DỌN); cờ nhường quyền (người dùng cầm game) -> không bấm gì nữa;
  - đọc bộ nhớ: đúng nick + đúng kênh của hồ sơ cố định (an_toan.HO_SO), đúng màn; không đọc được -> không bấm gì nữa.
  Sai một lần là CỔNG KHOÁ HẲN: mọi lần gửi sau đều bị chặn (CanNguoi, mã 7 "cần người can thiệp").
Trong lúc bộ ghi trận mở (giữ socket đọc duy nhất), cổng đọc qua chính bộ ghi (BoGhiGac, đọc trong luồng của nó, chỉ khi chưa vào trận).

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

    def _khoa(self, ly):
        if not self.hong: self.hong = ly; self.log(f"CỔNG KHOÁ: {ly} -> không gửi gì nữa, CẦN NGƯỜI CAN THIỆP")
        raise CanNguoi(self.hong)

    def doc(self):
        g = self.ghi
        if g is not None and g.chay:
            t0 = time.perf_counter()
            while time.perf_counter() - t0 < 1.0:
                x = g.trang
                if x is not None and x["t"] >= t0: return x
                time.sleep(0.01)
            return None
        return an_toan.doc_sanh(self.pid)

    def kiem(self, viec, man=(2, 3)):
        """gọi NGAY TRƯỚC mỗi lần gửi. -> trạng thái bộ nhớ. Ném CanNguoi / SystemExit(143)"""
        if self.hong: raise CanNguoi(self.hong)
        if self.dung and not self.don: raise SystemExit(143)
        c = an_toan.co_nhuong(self.pid)
        if c: self._khoa(f"người dùng đã cầm game ({c})")
        x = self.doc(); self.so_lan += 1
        if x is None: self._khoa(f"không đọc được bộ nhớ lúc định {viec}")
        if x["ten"] != self.hs["ten"]: self._khoa(f"ĐỔI NICK: '{x['ten']}' (cần '{self.hs['ten']}') lúc định {viec}")
        if x["kenh"] != self.hs["kenh"]: self._khoa(f"ĐỔI KÊNH: '{x['ten_kenh']}' ({x['kenh']}) lúc định {viec}")
        if man is not None and x["man"] not in man: self._khoa(f"đang ở {an_toan.TEN_MAN.get(x['man'], x['man'])} lúc định {viec} (chỉ được ở {[an_toan.TEN_MAN.get(m, m) for m in man]})")
        return x


class _PhimGac:
    """bọc đối tượng phím: kiểm cổng trước mỗi lần bấm. F5 lúc game đã vào trận thì bỏ qua (không gửi)"""
    def __init__(self, p, cong, man=(3,)): self._p = p; self._cong = cong; self._man = man
    def bam(self, ma, *a, **k):
        x = self._cong.kiem(f"phím {ma}", self._man + (4,))
        if x["man"] == 4: return None
        return self._p.bam(ma, *a, **k)
    def __getattr__(self, k): return getattr(self._p, k)


def gan(ph, cong):
    """gắn cổng vào PhongDo: mọi Tab.bam (kể cả bấm lại trong bam_den, ve_sanh, chọn nhân vật) và phím F5 của vao_tran; bộ ghi trận đọc hộ cổng.
    Kiểm thêm: tệp lệnh chuột của Tab là của RIÊNG PID này (không game nào dùng chung)."""
    t = ph.t; goc = t.bam
    pid, ly = an_toan.tim_pid(cong.hs["lenh"], cong.pid)
    if pid is None or not str(getattr(t, "cmd", "")).endswith("/" + cong.hs["lenh"]): cong._khoa(f"tệp lệnh chuột không an toàn: {ly}; Tab dùng {getattr(t, 'cmd', '?')}")

    def bam(x, y, *a, **k):
        cong.kiem(f"bấm ({x}, {y})"); return goc(x, y, *a, **k)
    t.bam = bam
    vao = ph.vao_tran
    ph.vao_tran = lambda phim, *a, **k: vao(_PhimGac(phim, cong), *a, **k)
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
                if now - s._t > 0.1: s._t = now; x = an_toan.doc_sanh_g(s.doc); s.trang = x if x is not None else None

            def dong(s):
                c = BoGhiGac.CONG
                if c is not None and c.ghi is s: c.ghi = None
                super().dong()
        ghi.BoGhi = BoGhiGac
    ghi.BoGhi.CONG = cong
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
    mình là chủ (khoá host / owner nếu bộ nhớ có; không có thì mình đứng đầu danh sách: CHƯA ĐO, ghi log), Cực khó, Thuyền Chiến 15; ma_phong (nếu có) phải trùng."""
    p, x = doc_phong(cong)
    if x is None: return False, "không đọc được bộ nhớ", None
    if x["ten"] != cong.hs["ten"] or x["kenh"] != cong.hs["kenh"]: return False, f"sai nick / kênh ({x['ten']}, {x['kenh']})", None
    if x["man"] != 3: return False, f"không ở phòng chờ ({an_toan.TEN_MAN.get(x['man'], x['man'])})", None
    if not isinstance(p, dict) or not isinstance(p.get("room"), dict) or not isinstance(p.get("players"), list) or not p["players"]: return False, "json phòng thiếu room / players", None
    r = p["room"]; ng = [n for n in p["players"] if isinstance(n, dict)]; ma = r.get("code")
    if ma_phong is not None and ma != ma_phong: return False, f"đang ở phòng {ma}, không phải phòng {ma_phong} của lô", ma
    if r.get("locked") is not True: return False, f"phòng {ma} KHÔNG khoá (locked = {r.get('locked')})", ma
    minh = [n for n in ng if n.get("name") == cong.hs["ten"]]; la = [n.get("name") for n in ng if n.get("name") != cong.hs["ten"] and not n.get("bot")]
    may = [n for n in ng if n.get("bot")]
    if len(minh) != 1: return False, "không thấy mình trong phòng", ma
    if la: return False, f"có người lạ {la}", ma
    if len(may) != cong.so_may: return False, f"{len(may)} máy, cần {cong.so_may}", ma
    chu = next((r.get(k) for k in ("host", "owner", "master", "leader", "hostId") if r.get(k) not in (None, "")), None)
    if chu is not None:
        if chu not in (cong.hs["ten"], minh[0].get("pid"), minh[0].get("id")): return False, f"chủ phòng là {chu}, không phải mình", ma
    elif ng[0].get("name") != cong.hs["ten"]: return False, "mình không đứng đầu danh sách (chủ phòng?)", ma
    else: cong.log(f"xác minh: bộ nhớ không có khoá chủ phòng (khoá room: {sorted(r)}); coi người đầu danh sách là chủ (CHƯA ĐO)")
    from dieu_khien import dung_phong as dp
    t = ph.t
    a = t.chup()
    if a is None: return False, "không chụp được cửa sổ", ma
    xs = dp.SLOT_X[:cong.so_may]
    if not all(dp.co_may(a, x) for x in xs): return False, f"ảnh: ô máy {[dp.co_may(a, x) for x in xs]}", ma
    if cong.level == "cuc_kho":
        # Cùng mẫu và vùng ảnh với Dung800.ck, chỉ đọc điểm vì ck có thể bấm chuột.
        d = [dp.diem_ck(a, x) for x in xs]
        if t.lon:
            dat, can = all(v >= dp.NGUONG_CK for v in d), f">= {dp.NGUONG_CK}"
        else:
            dat, can = all(v > ph.d.CK for v in d), f"> {ph.d.CK}"
        if not dat: return False, f"ảnh: level Cực khó chưa chắc (điểm {d}, cần {can}); thông tin máy trong bộ nhớ: {[{k: n.get(k) for k in ('name', 'lv', 'level', 'diff')} for n in may]}", ma
    dung_map = ph.d.trong_phong_map if t.lon else ph.d.phong_dung
    if not dung_map(a):
        anh = t.luu("xac_minh_map")
        return False, f"ảnh: khung BẢN ĐỒ không khớp {ph.d.ten_map}, ảnh {anh}", ma
    return True, f"phòng {ma} khoá, mình + {len(may)} máy, Cực khó, {ph.d.ten_map}", ma


def dung_phong(ph, cong, log, so_may=4, level="cuc_kho"):
    """dựng phòng khoá mới (phong_khoa.khoa đã vá vào ph) rồi xác minh -> mã phòng. Hỏng -> Hong (nơi gọi dọn). Chỉ dựng khi đang ở SẢNH"""
    x = cong.kiem("dựng phòng", (2,))
    if x["hop"] != 0: raise Hong(f"đang mở {an_toan.TEN_HOP.get(x['hop'], x['hop'])}")
    if not ph.dung(so_may, level, moi=False): raise Hong("dựng phòng hỏng (xem log phòng)")
    if cong.dung: raise SystemExit(143)
    ok, ly, ma = xac_minh(ph, cong)
    if not ok: raise Hong(f"phòng vừa dựng không đạt: {ly}")
    log(f"PHÒNG CỦA LÔ: {ly}"); return ma


def cho_het_tran(cong, log, gioi_han=200.0):
    """đang trong trận: KHÔNG bấm, chờ game tự về phòng chờ / sảnh -> trạng thái | None"""
    t0 = time.time(); bao = False
    while time.time() - t0 < gioi_han:
        x = an_toan.doc_sanh(cong.pid)
        if x is None: return None
        if x["man"] != 4: return x
        if not bao: log("đang trong trận: chờ hết trận rồi mới dọn (không bấm)"); bao = True
        time.sleep(1.0)
    return None


def don(ph, cong, log, ma_phong=None, mo_bang=False):
    """rời ĐÚNG phòng của lô / đóng bảng TẠO PHÒNG do lô mở, rồi XÁC NHẬN bằng bộ nhớ: sảnh + không hộp thoại. -> True | False. Không bao giờ ném."""
    cong.don = True; ma_phong = ma_phong or cong.phong_lo
    try:
        if cong.hong: log(f"không dọn: cổng đã khoá ({cong.hong})"); return False
        import phong as cp
        for lan in range(6):
            x = an_toan.doc_sanh(cong.pid)
            if x is None: log("dọn: không đọc được bộ nhớ"); return False
            if x["man"] == 4:
                x = cho_het_tran(cong, log)
                if x is None or x["man"] == 4: log("dọn: quá lâu vẫn trong trận / không đọc được"); return False
                time.sleep(1.5); continue
            if x["man"] == 2 and x["hop"] == 0: log("ĐÃ VỀ SẢNH (bộ nhớ: sảnh, không hộp thoại)"); return True
            if x["man"] == 2 and x["hop"] == 7 and mo_bang: cong.kiem("đóng bảng TẠO PHÒNG", (2,)); ph.t.bam(*cp.HUY_TAO); time.sleep(0.8); continue
            if x["man"] == 3:
                p, _ = doc_phong(cong); ma = ((p or {}).get("room") or {}).get("code") if isinstance(p, dict) else None
                if ma_phong is None or ma != ma_phong: log(f"dọn: đang ở phòng {ma}, KHÔNG phải phòng {ma_phong} của lô: không bấm (cần người)"); cong.hong = "phòng lạ lúc dọn"; return False
                cong.kiem("rời phòng", (3,)); ph.t.bam(*cp.VE); time.sleep(1.5); continue
            log(f"dọn: màn {an_toan.TEN_MAN.get(x['man'], x['man'])}, hộp {an_toan.TEN_HOP.get(x['hop'], x['hop'])}: không phải thứ lô mở, không bấm (cần người)"); return False
        log("dọn: 6 lần vẫn chưa về sảnh"); return False
    except CanNguoi as e: log(f"dọn dừng: {e}"); return False
    except Exception as e: log(f"dọn lỗi {e!r}"); return False


class CanhNguoi:
    """người dùng đưa cửa sổ game lên trước (bấm vào game) lúc tool đang dựng / dọn ngoài trận -> ghi cờ nhường quyền. Không chạy trong trận (xem bằng chuột là chủ ý)"""
    def __init__(self, pid):
        self.pid = pid; self.song = True; self.cu = self._truoc(); threading.Thread(target=self._vong, daemon=True).start()

    def _truoc(self):
        try:
            import Quartz
            for w in Quartz.CGWindowListCopyWindowInfo(Quartz.kCGWindowListOptionOnScreenOnly | Quartz.kCGWindowListExcludeDesktopElements, 0) or ():
                if w.get("kCGWindowLayer") == 0 and w.get("kCGWindowOwnerPID") != os.getpid(): return w.get("kCGWindowOwnerPID")
        except Exception: return None

    def _vong(self):
        while self.song:
            time.sleep(0.5); x = self._truoc()
            if self.song and x == self.pid and self.cu is not None and self.cu != self.pid: an_toan.nhuong(self.pid, "người dùng đưa cửa sổ game lên trước lúc tool dựng / dọn phòng")
            self.cu = x

    def dung(self): self.song = False
