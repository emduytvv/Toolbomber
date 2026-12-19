"""cap.py: tool cặp 2 tab, map Golem truy đuổi (thay macro cặp cũ phát phím theo giờ). Xem cap/GHI_CHU.md.

    .venv/bin/python cap/cap.py PHU CHU [--1tran]   # PHU = PID tab nick phụ (chủ phòng, giữ Xu giải cứu ô 1),
                                                   # CHU = PID tab nick chính (ăn vàng). --1tran: chạy 1 trận rồi dừng
    .venv/bin/python cap/cap.py vitri PID           # chỉ nhìn: in ô (cột, hàng tính từ đáy bản đồ) của nick tab đó

Mỗi trận: F5 → chờ hết giới thiệu (thấy mũi tên đỏ) → không phải map Golem (map đặc biệt) thì ra dựng phòng lại →
nick chính đinh + bóng tự sát (pet cứu thì tự sát lại), cùng lúc nick phụ ăn sâm rồi đi đường có sẵn (kiểm ô từng
đoạn bằng mũi tên + vị trí camera so với bản đồ ghép) → nick chính gục hẳn thì nick phụ bấm Xu → nick chính hồi sinh
cạnh nick phụ, lò xo vào kho → sàn hết xu thì THOÁT RA cả 2, dựng lại phòng (phong.py) → F5.
"""
import sys, os, time, signal, threading, subprocess
import cv2, numpy as np
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, D)
import phong, nhin
M = phong.M

LEN, XUONG, TRAI, PHAI = 126, 125, 123, 124
SPACE, XU, LO_XO, DINH, SAM, F5 = 49, 83, 84, 85, 87, 96  # ô 1 = Xu (nick phụ), 2 = Lò xo, 3 = Đinh, 5 = Sâm (số phụ)
HUONG = {"len": LEN, "xuong": XUONG, "trai": TRAI, "phai": PHAI}

BD = cv2.imread(f"{D}/mau/ban_do_golem.png")  # bản đồ ghép (đáy = hàng xuất hiện), rộng 15 ô = đúng bề ngang màn
BD_H = BD.shape[0]
BD_G = cv2.cvtColor(BD, cv2.COLOR_BGR2GRAY)
BD_S = cv2.resize(BD_G, None, fx=0.25, fy=0.25)
KHO_SACH = cv2.imread(f"{D}/mau/kho_sach.png")  # sàn kho (hàng 38–43, cột 1–9) lúc đã hết xu
TEN_MAP = cv2.imread(f"{D}/mau/ten_map_tran.png")
QUAI = cv2.imread(f"{D}/mau/quai.png")  # xe Golem đỏ chạy qua lại trên đường đất (hàng 2): chạm là chết  # chữ "Golem truy đuổi" góc phải trên lúc trong trận

# đường nick phụ: (việc, tham số). Ô = (cột 0–14, hàng tính từ đáy, hàng 0 = hàng xuất hiện). Dò từ trận trúng 3400 vàng.
DUONG_PHU = [("hang", 2), ("cot", 8), ("len_chan", 4), ("lo_xo", 6), ("hang", 9), ("cot", 7), ("hang", 11), ("cot", 4),
             ("len_chan", 13), ("lo_xo", 15), ("len_chan", 21), ("lo_xo", 23), ("hang", 28), ("cot", 6), ("hang", 31)]
# nick chính sau khi hồi sinh cạnh nick phụ (~ cột 6, hàng 31): lò xo qua bia mộ, qua tường kho, đi giữa kho
DUONG_CHINH = [("len_chan", 31), ("lo_xo", 33), ("len_chan", 36), ("lo_xo", 38), ("cot", 8), ("hang", 41), ("cot", 2), ("hang", 40)]  # ô cuối: xuống 1 ô (sót 3 xu nếu thiếu)

LOG = None


def log(*a):
    s = time.strftime("%H:%M:%S ") + " ".join(str(x) for x in a)
    print(s, flush=True)
    if LOG: LOG.write(s + "\n"); LOG.flush()


class Phim:
    """1 tiến trình key stream gửi phím thẳng vào PID game (không chiếm bàn phím máy)."""
    def __init__(self):
        self.p = subprocess.Popen([os.path.expanduser("~/SacNuocAutoClick/key"), "stream"], stdin=subprocess.PIPE, text=True, bufsize=1)
        self.giu_ = set(); self.k = threading.Lock()

    def gui(self, pid, code, down):
        with self.k:
            for _ in range(2):
                try:
                    self.p.stdin.write(f"{pid} {code} {int(down)}\n"); self.p.stdin.flush(); break
                except (BrokenPipeError, ValueError):  # tiến trình key chết: mở lại
                    self.p = subprocess.Popen([os.path.expanduser("~/SacNuocAutoClick/key"), "stream"], stdin=subprocess.PIPE, text=True, bufsize=1)
            (self.giu_.add if down else self.giu_.discard)((pid, code))

    def bam(self, pid, code, giu=0.06):
        self.gui(pid, code, True); time.sleep(giu); self.gui(pid, code, False)

    def nha_het(self):
        for pid, code in list(self.giu_): self.gui(pid, code, False)


PHIM = None


class Nick(phong.Tab):
    def bam_phim(self, code, giu=0.06): PHIM.bam(self.pid, code, giu)
    def giu(self, code): PHIM.gui(self.pid, code, True)
    def nha(self, code): PHIM.gui(self.pid, code, False)

    def cam(self, a):
        """y (px, từ đỉnh bản đồ ghép) của mép trên vùng bàn đang thấy; None nếu không khớp (map khác).
        Có vị trí lần trước thì chỉ dò quanh đó (nhanh, ~5 ms); không thì dò cả bản đồ (~30 ms)."""
        v = cv2.cvtColor(a[70:590, 20:620], cv2.COLOR_BGR2GRAY)
        vs = cv2.resize(v, None, fx=0.25, fy=0.25)[10:120, 10:140]
        cu = getattr(self, "_cam", None)
        if cu is not None:
            y0 = max(0, (cu - 120) // 4); y1 = min(BD_S.shape[0], (cu + 520 + 120) // 4)
            r = cv2.matchTemplate(BD_S[y0:y1], vs, cv2.TM_CCOEFF_NORMED)
            _, s, _, p = cv2.minMaxLoc(r)
            if s >= 0.5: y = (y0 + p[1] - 10) * 4
            else: cu = None
        if cu is None:
            r = cv2.matchTemplate(BD_S, vs, cv2.TM_CCOEFF_NORMED)
            _, s, _, p = cv2.minMaxLoc(r)
            if s < 0.4: return None
            y = (p[1] - 10) * 4
        # tinh chỉnh từng px trên dải giữa (ảnh nhỏ 1/2 cho nhanh)
        vh = v[::2, 140:460:2].astype(np.int16)
        cands = range(max(0, y - 6), min(BD_H - 520, y + 6) + 1)
        self._cam = min(cands, key=lambda yy: float(np.abs(BD_G[yy:yy + 520:2, 140:460:2].astype(np.int16) - vh).mean()))
        return self._cam

    def vitri(self, a=None, ngang=False):
        """(cột, hàng) dạng số thực của nick mình (tâm ô = k + 0,5) hoặc None (không thấy mũi tên: đã gục / chưa vào).
        ngang=True: chỉ cần cột (bản đồ không cuộn ngang), hàng lấy theo camera lần trước."""
        a = self.chup() if a is None else a
        if a is None: return None
        m = nhin.mui_ten(a)
        if m is None: return None
        x, y, _ = m
        c = getattr(self, "_cam", None) if ngang else None
        if c is None: c = self.cam(a)
        if c is None: return None
        return (x - 20) / 40, (BD_H - (c + y - 70)) / 40

    def vitri_chac(self, lan=8, ngang=False):
        """như vitri nhưng nhìn lại vài lần (mũi tên có lúc bị hiệu ứng che trong 1–2 khung)"""
        for _ in range(lan):
            p = self.vitri(ngang=ngang)
            if p is not None: return p
            time.sleep(0.03)
        return None

    def doi_phim(self, moi):
        """bấm hướng mới TRƯỚC rồi mới nhả hướng cũ: rẽ liền mạch như người chơi, không khựng"""
        cu = getattr(self, "_giu", None)
        if cu == moi: return
        if moi is not None: self.giu(moi)
        if cu is not None: self.nha(cu)
        self._giu = moi

    def di_duong(self, duong):
        """đi cả đường, giữ phím liên tục qua các đoạn (rẽ sớm ~0,3 ô, game tự trượt vào ô). True nếu tới nơi."""
        self._giu = None
        try:
            for i, (viec, dich) in enumerate(duong):
                cuoi = i == len(duong) - 1
                if not self.di(viec, dich, cuoi):
                    self.doi_phim(None)
                    self.log(f"hỏng ở đoạn {viec} {dich}, ảnh {self.luu('duong')}"); return False
            return True
        finally:
            self.doi_phim(None)

    def di(self, viec, dich, cuoi=False, toi_da=6.0):
        """1 đoạn: 'hang'/'cot' tới hàng/cột dich; 'len_chan' đi lên tới khi bị chặn; 'lo_xo' (đang giữ phím lên) nhảy."""
        p = self.vitri_chac()
        if p is None: self.log(f"{viec} {dich}: không thấy vị trí"); return False
        if viec == "lo_xo":  # lò xo chỉ ăn khi đang GIỮ phím hướng
            dau_hang = p[1]
            for lan in range(3):
                self.doi_phim(LEN); time.sleep(0.03); self.bam_phim(LO_XO)
                end = time.perf_counter() + 1.0
                while time.perf_counter() < end:
                    q = self.vitri()
                    if q and q[1] >= dau_hang + 1.5: self.log(f"lò xo: hàng {dau_hang:.1f} -> {q[1]:.1f}"); return True
                    time.sleep(0.01)
                self.log(f"lò xo chưa qua (lần {lan + 1}), vị trí {self.vitri()}")
            return False
        doc = viec in ("hang", "len_chan")
        hien = p[1] if doc else p[0]
        dich_tam = dich + 0.5
        if viec == "len_chan": huong = LEN
        elif doc: huong = LEN if dich_tam > hien else XUONG
        else: huong = PHAI if dich_tam > hien else TRAI
        dau = 1 if huong in (LEN, PHAI) else -1
        if viec != "len_chan" and abs(dich_tam - hien) < 0.25: return True
        self.doi_phim(huong)
        som = 0.25 if cuoi else 0.32  # đoạn giữa: rẽ sớm hơn một chút cho liền mạch
        t0 = time.perf_counter(); xa, t_dung = hien, time.perf_counter()
        while time.perf_counter() - t0 < toi_da:
            q = self.vitri(ngang=not doc)
            if q is None: time.sleep(0.01); continue
            v = q[1] if doc else q[0]
            if viec != "len_chan" and dau * (dich_tam - v) < som: break
            if viec == "len_chan" and v >= dich + 0.3: return True  # đã vào ô sát vật cản: lò xo ngay, giữ nguyên phím lên
            if dau * (v - xa) > 0.15: xa, t_dung = v, time.perf_counter()  # mũi tên nhấp nhô ±0,1 ô
            elif time.perf_counter() - t_dung > 0.25:  # 0,25 s không tiến: bị chặn
                if viec == "len_chan": return True  # giữ nguyên phím lên cho lò xo ngay sau
                self.log(f"{viec} {dich}: bị chặn ở {q[0]:.1f},{q[1]:.1f}")
                return self.sua_lech(viec, dich)
        if viec == "len_chan": return True
        if cuoi:  # đoạn cuối: dừng hẳn, kiểm và nhích nếu lệch
            self.doi_phim(None); time.sleep(0.06)
            q = self.vitri_chac(); v = q[1] if doc else q[0]
            if abs(v - dich_tam) > 0.35:
                self.bam_phim(huong if dau * (dich_tam - v) > 0 else {LEN: XUONG, XUONG: LEN, TRAI: PHAI, PHAI: TRAI}[huong], 0.06)
        return True

    def sua_lech(self, viec, dich):
        """bị chặn giữa đoạn (thường do rẽ lệch ô): nhả phím, căn lại cho đúng tâm ô theo trục kia, đi lại 1 lần"""
        self.doi_phim(None); time.sleep(0.05)
        q = self.vitri_chac()
        if q is None: return False
        doc = viec == "hang"
        k = q[0] if doc else q[1]  # trục vuông góc
        lech = (int(k) + 0.5) - k
        if abs(lech) > 0.12:
            h = (PHAI if lech > 0 else TRAI) if doc else (LEN if lech > 0 else XUONG)
            self.bam_phim(h, min(0.12, 0.05 + abs(lech) * 0.15)); time.sleep(0.05)
        if getattr(self, "_dang_sua", False): return False  # đã sửa 1 lần trong đoạn này rồi
        self._dang_sua = True
        try: return self.di(viec, dich, cuoi=False, toi_da=3.0)
        finally: self._dang_sua = False


def la_golem(a):
    s = float(cv2.matchTemplate(a[60:92, 640:795], TEN_MAP, cv2.TM_CCOEFF_NORMED).max()); phong.ghi("la_golem", s)
    return s > phong.ng(0.8)


def con_xu(nick, a):
    """tỉ lệ sàn kho còn khác ảnh kho sạch (còn xu ~0,12–0,15; hết xu ~0,01–0,03); None nếu kho chưa nằm trọn trong màn"""
    c = nick.cam(a)
    if c is None: return None
    y0 = BD_H - 40 * 44 - c + 70
    if y0 < 70 or y0 + KHO_SACH.shape[0] > 590: return None
    x = a[y0:y0 + KHO_SACH.shape[0], 60:60 + KHO_SACH.shape[1]]
    d = np.abs(x.astype(np.int16) - KHO_SACH).max(2) > 60
    m = nhin.mui_ten(a)
    if m is not None:  # bỏ vùng nhân vật + pet đứng trong kho
        cx, cy = m[0] - 60, m[1] - y0
        d[max(0, cy - 60):max(0, cy + 18), max(0, cx - 24):max(0, cx + 24)] = False  # chỉ thân nhân vật, kẻo che xu cạnh bên
    return float(d.mean())


def tu_sat(nick):
    nick.bam_phim(DINH); time.sleep(0.12); nick.bam_phim(SPACE)


def bong_bong(a):
    """tỉ lệ điểm xanh bong bóng quanh nick mình: bị nhốt ~0,30–0,35; tự do < 0,05. None nếu không thấy mũi tên"""
    m = nhin.mui_ten(a)
    if m is None: return None
    x, y, _ = m
    v = a[max(0, y - 55):y + 22, max(0, x - 32):x + 32].astype(np.int16)
    return float(((v[..., 0] > 170) & (v[..., 0] - v[..., 2] > 50) & (v[..., 1] > 120)).mean())


def quai_tren_duong(a, y_duong):
    """x (cửa sổ) các con quái trên đường đất ở toạ độ màn y_duong"""
    y0 = max(70, y_duong - 45); y1 = min(590, y_duong + 30)
    r = cv2.matchTemplate(a[y0:y1, 20:620], QUAI, cv2.TM_CCOEFF_NORMED)
    xs = []
    for _ in range(6):
        _, s, _, p = cv2.minMaxLoc(r)
        if s < 0.6: break
        xs.append(20 + p[0] + QUAI.shape[1] // 2)
        r[:, max(0, p[0] - 20):p[0] + 20] = -1
    return xs


def lao_vao_quai(chu, gioi_han=6.0):
    """đầu trận: lên đường đất (hàng 2) -> sang cột 4 -> đi thẳng lên, chạm con quái bụi đá rêu là chết (người dùng chỉ:
    "cột 4 đi thẳng lên là chạm con quái"). Xe đỏ trên đường đất thì đụng vào chỉ biến mất, không chết. True nếu gục."""
    t = time.perf_counter()
    try:
        chu._giu = None
        for viec, dich in (("hang", 2), ("cot", 3)):  # cột 3 tính từ 0 = "cột 4" người dùng đếm từ 1
            if not chu.di(viec, dich): break
        chu.doi_phim(LEN); mat = 0; xa, t_dung, nhay = -1.0, time.perf_counter(), 0
        while time.perf_counter() - t < gioi_han:
            a = chu.chup()
            if a is None or nhin.mui_ten(a) is None:
                mat += 1
                if mat >= 3: log(f"nick chính đã gục ({time.perf_counter() - t:.1f}s, chạm quái)"); return True
                time.sleep(0.03); continue
            mat = 0
            p = chu.vitri(a)
            if p is not None:
                if p[1] - xa > 0.15: xa, t_dung = p[1], time.perf_counter()
                elif time.perf_counter() - t_dung > 0.25 and nhay < 1:  # bị chặn trước quái: lò xo qua (người dùng chỉ)
                    chu.bam_phim(LO_XO); nhay += 1; t_dung = time.perf_counter(); log(f"lò xo qua vật chắn tới quái (hàng {p[1]:.1f})")
            time.sleep(0.03)
        return False
    finally:
        chu.doi_phim(None)


def cho_chet(chu, gioi_han=25, quai=False):
    """nick chính tự sát (đinh + bóng) rồi chờ gục hẳn (mất mũi tên). Pet cứu (bong bóng vỡ mà còn sống) hoặc
    3 s chưa bị nhốt -> tự sát lại NGAY (người dùng dặn). Hiệu ứng nổ làm số đo bong bóng nhảy: bị nhốt = > 0,2 liền
    3 lần nhìn; được cứu = < 0,1 liền 6 lần nhìn (~0,3 s). True nếu gục."""
    t = time.perf_counter(); t_sat = t; nhot = False; mat = co = khong = 0
    if quai:  # đầu trận: lao vào quái trên đường đất, chạm là chết luôn (người dùng chỉ); 6 s chưa chạm mới dùng đinh
        if lao_vao_quai(chu): return True
        log("6 s chưa chạm được quái -> đinh + bóng"); quai = False; t = time.perf_counter()
    tu_sat(chu); t_sat = time.perf_counter()
    while time.perf_counter() - t < gioi_han:
        a = chu.chup()
        b = bong_bong(a) if a is not None else None
        if b is None:
            mat += 1
            if mat >= 3: log(f"nick chính đã gục ({time.perf_counter() - t:.1f}s)"); return True  # mất mũi tên ~3 khung liền
            continue
        mat = 0
        if time.perf_counter() - t_sat < 0.8: time.sleep(0.04); continue  # tia nước lúc bóng nổ cũng xanh: bỏ qua 0,8 s đầu
        co = co + 1 if b > 0.2 else 0
        khong = khong + 1 if b < 0.1 else 0
        if co >= 3: nhot = True
        if (nhot and khong >= 6) or (not nhot and time.perf_counter() - t_sat > 3.0):
            log("nick chính được cứu / chưa bị nhốt -> tự sát lại"); tu_sat(chu)
            t_sat = time.perf_counter(); nhot = False; co = khong = 0
        time.sleep(0.04)
    return False


def thoat_nhanh(chu, khi_dong_y=None):
    """trong trận: THOÁT RA -> ĐỒNG Ý, nhìn liên tục tới khi thấy sảnh (không chờ cố định như ve_sanh).
    khi_dong_y: hàm gọi ngay sau khi bấm ĐỒNG Ý (vd nick phụ bấm Mời luôn, không chờ nick chính về sảnh)"""
    hoi = lambda a: phong.man_hinh.khop(a, "dy", M.CONFIRM_PTS, chu.lon)   # cửa sổ 1200: nới bằng tương quan (cua_so.khop_diem)
    for _ in range(3):
        if not M.in_match(chu.chup()): break
        chu.bam(*M.EXIT_XY)
        if chu.cho(hoi, 1.0) is not None:
            chu.bam(*M.CONFIRM_XY)
            if khi_dong_y: khi_dong_y(); khi_dong_y = None
            break
    a = chu.cho(lambda a: phong.co_sanh(a) and not phong.co_tao_phong(a), 4.0)
    return True if a is not None else chu.ve_sanh()


DOC_VANG_MOI = 10  # đọc vàng thật của nick chính mỗi 10 trận (lúc ở sảnh chờ mời, ~2 s)
DA_DOC = [False]   # đã đọc được vàng lần nào chưa (chưa thì lần đầu tới sảnh đọc luôn)


def doc_vang(chu):
    """mở Siêu thị, đọc số vàng thật của nick chính, quay lại. In "[vàng cặp] vàng: N" cho app (dòng 💰)."""
    mua_do = phong.man_hinh.mua_do
    chu.bam(176, 615); v = None  # SIÊU THỊ (thanh dưới, có ở sảnh và phòng chờ)
    end = time.perf_counter() + 4
    while time.perf_counter() < end and not v:
        time.sleep(0.1); a = chu.chup(); v = mua_do.doc_vang(a) if a is not None else None
    chu.bam(116, 615)  # ← ra khỏi Siêu thị
    chu.cho(lambda a: phong.co_sanh(a) or chu.trong_phong(), 3.0)
    if v: log(f"[vàng cặp] vàng: {v:,}")
    else: log("[vàng cặp] không đọc được vàng")
    return v


def tran(phu, chu, doc=False):
    """1 trận từ lúc vừa F5. Trả 'xong' / 'dac_biet' / 'hong'."""
    t0 = time.perf_counter()
    # chờ hết giới thiệu: cả 2 tab thấy mũi tên đỏ
    while time.perf_counter() - t0 < 15:
        a, b = phu.chup(), chu.chup()
        if a is not None and M.in_match(a) and not la_golem(a) and time.perf_counter() - t0 > 3: return "dac_biet"
        if a is not None and b is not None and nhin.mui_ten(a) and nhin.mui_ten(b) and phu.vitri(a): break
        time.sleep(0.05)
    else:
        log("15 s chưa thấy 2 nick ở chỗ xuất hiện"); return "dac_biet" if not la_golem(phu.chup()) else "hong"
    log(f"điều khiển được sau {time.perf_counter() - t0:.1f}s; phụ ở {tuple(round(v, 1) for v in phu.vitri())}")

    ket_qua = {}

    def chinh_tu_sat():
        if cho_chet(chu, quai=True): ket_qua["chinh_gục"] = time.perf_counter()

    th = threading.Thread(target=chinh_tu_sat, daemon=True); th.start()
    phu.bam_phim(SAM); time.sleep(0.05)
    ok = phu.di_duong(DUONG_PHU)
    log(f"nick phụ {'đã tới' if ok else 'KHÔNG tới'} chỗ hồi sinh ({time.perf_counter() - t0:.1f}s)")
    th.join()
    if not ok: return "hong"
    # Xu giải cứu: hồi sinh nick chính cạnh nick phụ (kênh ~3 s)
    for lan in range(3):
        phu.bam_phim(XU)
        if chu.cho(lambda a: nhin.mui_ten(a) is not None, 6.0) is not None: break
        log(f"bấm Xu chưa thấy nick chính hồi sinh (lần {lan + 1})")
    else: return "hong"
    log(f"nick chính hồi sinh ({time.perf_counter() - t0:.1f}s) ở {chu.vitri()}")
    # người dùng dặn: hồi sinh xong nick phụ thoát luôn, tạo phòng trước; nick chính ra sảnh là mời ngay
    truoc = {}

    def phu_ra():
        PHIM.nha_het()
        s = phong.phu_tao_phong(phu)
        truoc["so"] = s
        if s is not None:
            phong.chon_lucy(phu)
            truoc["moi"] = phong.mo_san_moi(phu)  # mở sẵn menu Mời: nick chính ra sảnh là bấm luôn
    thp = threading.Thread(target=phu_ra, daemon=True); thp.start()
    time.sleep(0.3)
    chu.bam_phim(SAM)
    ok = chu.di_duong(DUONG_CHINH)
    log(f"nick chính {'đã đi hết' if ok else 'hỏng'} đường trong kho ({time.perf_counter() - t0:.1f}s)")
    # chờ sàn hết xu (tối đa 12 s)
    t = time.perf_counter(); ds = []; het = False
    while time.perf_counter() - t < 12:
        r = con_xu(chu, chu.chup())
        if r is not None:
            ds.append((time.perf_counter(), r)); ds = [x for x in ds if x[0] > time.perf_counter() - 1.0]
            gan = [v for _, v in ds]
            # hết xu: sàn gần như sạch, hoặc 1 s qua không giảm nữa (còn lại là hiệu ứng / chồng xu lớn không hút được)
            if r < 0.03 or (len(gan) >= 5 and ds[-1][0] - ds[0][0] > 0.8 and max(gan) - min(gan) < 0.01 and r < 0.1):
                het = True; break
        time.sleep(0.08)
    log(f"sàn kho {'hết xu' if het else 'vẫn còn xu sau 12 s'} (đo {r if r is None else round(r, 3)}, {time.perf_counter() - t0:.1f}s)")
    # vàng chỉ được cộng khi nick chính GỤC (thoát lúc còn sống: mất vàng, thử 15/12/2026) -> tự sát, gục hẳn mới thoát
    if not cho_chet(chu): log("nick chính không gục được sau 20 s")
    # bấm THOÁT RA (kể cả đã gục) cũng mất vàng: phải chờ trận tự hết (đếm ngược hồi sinh, SẶC NƯỚC, bảng kết quả)
    t = time.perf_counter()
    cho_sau = float(os.environ.get("CAP_CHO_SAU_GUC", "0"))  # gục rồi chờ N s mới THOÁT RA (-1 = chờ trận tự hết); 0 s vẫn có vàng (cộng trễ), người dùng: vàng ngẫu nhiên, có là được
    while time.perf_counter() - t < 30:
        if cho_sau >= 0 and time.perf_counter() - t >= cho_sau: log(f"gục {cho_sau:.0f} s rồi THOÁT RA"); break
        a = chu.chup()
        if a is not None and not M.in_match(a) and (chu.trong_phong() or phong.co_sanh(a)): break
        time.sleep(0.2)
    log(f"trận của nick chính đã kết thúc ({time.perf_counter() - t:.1f}s sau khi gục, {time.perf_counter() - t0:.1f}s)")
    # lúc mời (thử, người dùng muốn bấm thoát là có lời mời luôn): "sanh" = nick chính tới sảnh mới mời;
    # "dongy" = bấm Mời ngay lúc nick chính bấm ĐỒNG Ý thoát; "truoc" = mời khi nick chính còn trong trận
    kieu = os.environ.get("CAP_MOI", "sanh")
    thp.join(timeout=8)
    da = {"bam": False}
    def moi_ngay(): da["bam"] = truoc.get("so") is not None and phong.bam_moi(phu, truoc.get("moi"))
    if kieu == "truoc": moi_ngay()
    t_ra = time.perf_counter()
    thoat_nhanh(chu, moi_ngay if kieu == "dongy" else None)
    if doc and doc_vang(chu): DA_DOC[0] = True  # đang ở sảnh: đọc vàng thật (vàng cộng trễ ~10–30 s nên số này hơi chậm 1 trận)
    if truoc.get("so") is None: return "xong"
    ok = phong.moi_nhanh(phu, chu, truoc.get("moi"), da_bam=da["bam"])
    def dung():  # vừa vào phòng thì ô số phòng chưa vẽ kịp: nhìn lại trong 1,5 s
        end = time.perf_counter() + 1.5
        while time.perf_counter() < end:
            if phong.dung_phong(chu, phong.so_phong(phu.chup())): return True  # so với số phòng nick phụ đang thấy
            time.sleep(0.1)
        return False
    if ok and not dung():  # vào nhầm phòng (lời mời cũ): ra, mời lại
        log("nick chính vào nhầm phòng (lời mời cũ?) -> ra, mời lại"); chu.ve_sanh(); ok = phong.moi(phu, chu)
    log(f"mời kiểu {kieu}: từ lúc bấm thoát tới lúc vào phòng mới {time.perf_counter() - t_ra:.1f}s")
    if ok or phong.chu_vao_phong(chu, truoc["so"]):
        log(f"đã có phòng mới, nick chính đã vào ({time.perf_counter() - t0:.1f}s)"); return "xong_co_phong"
    return "xong"


def chay(phu_pid, chu_pid, mot_tran=False):
    global PHIM, LOG
    os.makedirs(f"{D}/log", exist_ok=True)
    LOG = open(f"{D}/log/chay_{time.strftime('%Y%m%d')}.txt", "a")
    PHIM = Phim()
    phu, chu = Nick(phu_pid, "phụ"), Nick(chu_pid, "chính")
    phu.chup(); chu.chup(); M.grab(phu.wid)
    log(f"===== bật tool cặp: phụ PID {phu_pid}, chính PID {chu_pid} =====")
    n = 0
    try:
        a = chu.chup()  # vàng lúc bật tool: chỉ khi đang ở sảnh / phòng chờ (bật giữa trận thì bấm Siêu thị trúng ô đồ)
        if a is not None and (phong.co_sanh(a) or chu.trong_phong()) and doc_vang(chu): DA_DOC[0] = True
        while True:
            if not (phu.trong_phong() and chu.trong_phong()):
                if not phong.dung(phu, chu): log("dựng phòng hỏng, thử lại sau 3 s"); time.sleep(3); continue
            phong.chon_lucy(phu); phong.chon_lucy(chu)
            n += 1; log(f"--- trận {n}: F5")
            phu.bam_phim(F5, 0.1)
            if phu.cho(M.in_match, 4.0) is None:
                phu.bam_phim(F5, 0.1)
                if phu.cho(M.in_match, 4.0) is None: log("F5 không vào trận"); continue
            kq = tran(phu, chu, doc=(not DA_DOC[0] or n % DOC_VANG_MOI == 0))
            log(f"trận {n}: {kq}")
            PHIM.nha_het()
            if kq != "xong_co_phong": phong.dung(phu, chu)  # THOÁT RA cả 2 (không tự sát, người dùng chốt), dựng lại phòng
            if mot_tran: break
    except SystemExit:
        log("tool cặp dừng (tắt từ app / SIGTERM)"); raise
    finally:
        try: PHIM.nha_het()
        except Exception: pass
        log("tool cặp dừng")


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a: print(__doc__); sys.exit(2)
    signal.signal(signal.SIGTERM, lambda *_: sys.exit(0))
    import traceback
    def _loi(t, v, tb):  # lỗi không bắt được: ghi cả vào file log (app chỉ giữ stdout trong bảng nhật ký)
        log("LỖI, tool dừng:\n" + "".join(traceback.format_exception(t, v, tb)))
    sys.excepthook = _loi
    threading.excepthook = lambda x: _loi(x.exc_type, x.exc_value, x.exc_traceback)
    if a[0] == "vitri":
        n = Nick(a[1], "tab"); x = n.chup(); print("vị trí", n.vitri(x), "| map Golem", la_golem(x), "| cam", n.cam(x))
    else:
        chay(int(a[0]), int(a[1]), "--1tran" in a)
