"""phong.py: dựng lại phòng cho cặp 2 tab (Kiểu nhiệm vụ, map Golem truy đuổi 01). Xem cap/GHI_CHU.md.

    .venv/bin/python cap/phong.py dung PHU CHU     # cả 2 về sảnh; nick phụ tạo phòng + chọn map; nick chính tìm số phòng, vào
    .venv/bin/python cap/phong.py phu PHU          # chỉ bước nick phụ tạo phòng
    .venv/bin/python cap/phong.py debug ANH.png    # chỉ nhìn ảnh (800x632): bảng nào đang mở, số phòng, thẻ phòng ở sảnh

Mặc định: nick phụ mời nick chính (TIN NHẮN góc phải dưới → bấm tên → Mời; nick chính ĐỒNG Ý), nhanh hơn tìm phòng.
Nick phụ: TẠO PHÒNG → thẻ KIỂU NHIỆM VỤ → XÁC NHẬN → CHỌN BẢN ĐỒ → dòng "Golem truy đuổi 01" (nhóm đang thu thì bấm
"+" trước) → XÁC NHẬN. Nick chính: lọc phòng "Đấu quái" (nút ▼ cạnh ĐI TẮT) → ← ra màn chọn kênh rồi Kênh 6 (bắt buộc: không làm
mới thì phòng mới không hiện) → bấm
thẻ phòng có số trùng số phòng nick phụ (so ảnh chữ số, không so tên: tên mặc định trùng phòng người khác).
"""
import sys, os, time, threading
import cv2, numpy as np
sys.path.insert(0, os.path.expanduser("~/SacNuocAutoClick"))
import macro as M
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "treo"))
import man_hinh

D = os.path.dirname(os.path.abspath(__file__))
mau = lambda k: cv2.imread(f"{D}/mau/{k}.png")
TD_TAO, THE_NV, TD_BAN_DO = mau("tieu_de_tao_phong"), mau("the_nhiem_vu_chon"), mau("tieu_de_chon_ban_do")
DONG_G01, NHOM_G, TEN_MAP, LOC_DQ = mau("dong_golem01"), mau("nhom_golem"), mau("ten_map_phong"), mau("loc_dau_quai")
NUT_TP = mau("nut_tao_phong")
O_LUCY, CHU_LUCY = mau("o_lucy"), mau("chu_lucy")  # ô Siêu Lucy trong bảng nhân vật; chữ "Siêu Lucy" trên băng rôn phòng chờ
MOI_CHU, MOI_PHU, TEN_BAN, MENU_MOI = mau("bang_moi_chu"), mau("bang_moi_phu"), mau("ten_ban"), mau("menu_moi")  # nút TẠO PHÒNG ở sảnh (mẫu sảnh "b0" cũ không khớp sảnh lúc lọc Đấu quái)

TAO_PHONG, THE_NHIEM_VU, XN_TAO, HUY_TAO = (285, 113), (400, 290), (340, 510), (457, 510)
CHON_BAN_DO, XN_BAN_DO, HUY_BAN_DO, CONG_X, DONG_X = (706, 484), (340, 548), (457, 547), (333, 0), (419, 0)
LOC, LOC_DAU_QUAI, VE, KENH6 = (542, 113), (548, 256), (116, 615), (676, 442)
TIN_NHAN, DONG_Y_MOI, DONG_LAI_MOI, THU_TIN_NHAN, HUY_MOI = (717, 609), (340, 427), (400, 410), (780, 80), (457, 427)  # "–" thu bảng TIN NHẮN  # nút TIN NHẮN chỉ ở phòng chờ (trong trận là THOÁT RA)
LUOI_XUONG = (778, 276)  # mũi tên xuống của bảng chọn nhân vật (Siêu Lucy ở hàng cuối)
THE = [(295, 175), (572, 175), (295, 259), (572, 259), (295, 343), (572, 343)]  # góc ô số của 6 thẻ phòng ở sảnh


def log(*a): print(time.strftime("%H:%M:%S"), "[phòng]", *a, flush=True)


def khop(a, m, x0, y0, x1, y1):
    """điểm khớp lớn nhất và toạ độ tâm (cửa sổ) của mẫu m trong vùng"""
    r = cv2.matchTemplate(a[y0:y1, x0:x1], m, cv2.TM_CCOEFF_NORMED)
    _, s, _, p = cv2.minMaxLoc(r)
    return float(s), (x0 + p[0] + m.shape[1] // 2, y0 + p[1] + m.shape[0] // 2)


def chu_mask(x, nguong=170):  # chữ sáng (trắng / vàng) -> mặt nạ mờ, để so chữ bất kể nền dòng được chọn hay không
    return cv2.GaussianBlur((((x[..., 2] > nguong) & (x[..., 1] > nguong)) * 255).astype(np.uint8), (3, 3), 0)


def co_tao_phong(a): return khop(a, TD_TAO, 30, 120, 320, 190)[0] > 0.8
def nhiem_vu_chon(a): return khop(a, THE_NV, 300, 180, 500, 245)[0] > 0.8
def co_ban_do(a): return khop(a, TD_BAN_DO, 120, 90, 380, 150)[0] > 0.8
def map_golem(a): return khop(a, TEN_MAP, 620, 370, 790, 410)[0] > 0.8
def loc_dau_quai(a): return khop(a, LOC_DQ, 480, 90, 526, 136)[0] > 0.8
def co_moi_chu(a): return khop(a, MOI_CHU, 240, 240, 560, 350)[0] > 0.85  # chữ "mời bạn vào phòng" (mẫu không dính số phòng)
def co_moi_phu(a): return khop(a, MOI_PHU, 220, 180, 420, 260)[0] > 0.8   # bảng "Mời: Đã gửi lời mời …"
def ten_ban(a):  # (x, y) tên nick chính trong bảng TIN NHẮN hoặc None
    s, xy = khop(a, TEN_BAN, 620, 120, 790, 310); return xy if s > 0.8 else None
def menu_moi(a, x, y):  # dòng "Mời" của menu hiện ra sau khi bấm tên (x, y): toạ độ dòng hoặc None
    s, xy = khop(a, MENU_MOI, x - 40, y + 20, x + 120, y + 110); return xy if s > 0.8 else None
def co_sanh(a): return khop(a, NUT_TP, 210, 80, 360, 146)[0] > 0.6


def dang_cho(a, i):  # thẻ phòng i ghi "ĐANG CHỜ" (chữ vàng xanh); phòng "ĐANG CHƠI" chữ trắng, không vào được
    x, y = THE[i]; v = a[y + 30:y + 52, x + 5:x + 85].astype(int)
    return float(((v[..., 1] > 170) & (v[..., 2] > 140) & (v[..., 0] < 120)).mean()) > 0.05


def dong_cay(a, m):
    """y của dòng chữ m trong cây CHỌN BẢN ĐỒ (so mặt nạ chữ) hoặc None"""
    v, t = chu_mask(a[200:515, 325:645]), chu_mask(m)
    r = cv2.matchTemplate(v, t, cv2.TM_CCOEFF_NORMED)
    _, s, _, p = cv2.minMaxLoc(r)
    return (200 + p[1] + m.shape[0] // 2) if s > 0.75 else None


def so_mask(a, x0, y0, x1, y1, cat=False):
    v = a[y0:y1, x0:x1]
    m = chu_mask(v, 150)
    if cat:  # cắt sát chữ số (ảnh số phòng ở đầu phòng chờ)
        ys, xs = np.nonzero(m > 128)
        if len(ys) == 0: return None
        m = m[max(ys.min() - 2, 0):ys.max() + 3, max(xs.min() - 2, 0):xs.max() + 3]
    return m


def so_phong(a): return so_mask(a, 20, 92, 80, 114, cat=True)  # số phòng ở góc trên-trái phòng chờ


def tim_the(a, mau_so):
    """[(điểm, chỉ số thẻ)] so số phòng với 6 thẻ ở sảnh"""
    out = []
    for i, (x, y) in enumerate(THE):
        v = so_mask(a, x - 6, y - 4, x + 66, y + 26)
        if not dang_cho(a, i) or v.max() == 0 or mau_so.shape[0] > v.shape[0] or mau_so.shape[1] > v.shape[1]:
            out.append((0.0, i)); continue
        out.append((float(cv2.matchTemplate(v, mau_so, cv2.TM_CCOEFF_NORMED).max()), i))
    return out


class Tab:
    def __init__(self, pid, ten):
        self.pid, self.ten = int(pid), ten
        self.wid, self.cmd = M.find_wid(self.pid), M.cmd_file(self.pid)
        if not self.wid or not self.cmd: raise RuntimeError(f"PID {pid}: không thấy cửa sổ / game mở ngoài tool")
        if os.path.exists(f"/tmp/sacnuoc_autoclick_{pid}"): M.ONCE.add(self.cmd)

    def log(self, *a): log(f"[{self.ten}]", *a)
    def bam(self, x, y): M.click(self.cmd, x, y)
    def chup(self): return M.grab_raw(self.wid)
    def trong_phong(self):
        b = M.grab(self.wid); return b is not None and M.in_room(b)

    def cho(self, dk, gioi_han=4.0):
        end = time.perf_counter() + gioi_han
        while time.perf_counter() < end:
            a = self.chup()
            if a is not None and dk(a): return a
            time.sleep(0.04)
        return None

    def bam_den(self, xy, dk, lan=3, gioi_han=2.5, ten=""):
        """bấm xy tới khi dk(ảnh) đúng; bấm lại nếu chưa thấy (cú bấm có thể bị nuốt)"""
        for i in range(lan):
            self.bam(*xy)
            a = self.cho(dk, gioi_han)
            if a is not None: return a
            self.log(f"bấm {ten or xy} chưa thấy đổi, bấm lại ({i + 1}/{lan})")
        return None

    def luu(self, ten):
        a = self.chup(); f = f"/tmp/sacnuoc_cap_{ten}_{self.pid}_{time.strftime('%H%M%S')}.png"
        if a is not None: cv2.imwrite(f, a)
        return f

    def ve_sanh(self, gioi_han=40):
        """về sảnh từ màn bất kỳ (trận, bảng hỏi, phòng chờ, bảng tạo phòng / chọn map, chọn kênh). True nếu tới sảnh."""
        end, cu, t_la = time.perf_counter() + gioi_han, None, None
        while time.perf_counter() < end:
            a = self.chup()
            if a is not None and co_sanh(a) and not co_tao_phong(a): return True
            if a is not None and co_moi_chu(a): self.bam(*HUY_MOI); time.sleep(0.5); continue  # lời mời cũ che nút: HỦY BỎ
            m = "phong" if self.trong_phong() else man_hinh.nhan(a)
            if m != cu: self.log(f"về sảnh: màn {m}"); cu = m
            if m == "phong": self.bam(*VE); time.sleep(1.5)                    # ← ở phòng chờ: rời phòng
            elif m == "hoi_thoat_tran": self.bam(*M.CONFIRM_XY); time.sleep(1.2)
            elif m == "trong_tran": self.bam(*M.EXIT_XY); time.sleep(1.0)
            elif m == "bang_qua": self.bam(*M.GIFT_CARD); time.sleep(0.6); self.bam(*M.GIFT_OK); time.sleep(1.5)
            elif a is not None and co_tao_phong(a): self.bam(*HUY_TAO); time.sleep(0.8)
            elif a is not None and co_ban_do(a): self.bam(*HUY_BAN_DO); time.sleep(0.8)
            elif m == "chon_kenh": self.bam(*KENH6); time.sleep(2.0)
            else:  # màn lạ / đang chuyển màn: chờ 3 s rồi mới bấm ←
                t_la = t_la or time.perf_counter()
                if time.perf_counter() - t_la > 3: self.log(f"màn lạ 3 s, ảnh {self.luu('man_la')} -> ←"); self.bam(*VE); t_la = None; time.sleep(1.5)
                else: time.sleep(0.3)
                continue
            t_la = None
        self.log(f"{gioi_han} s chưa về sảnh, ảnh {self.luu('khong_ve_sanh')}"); return False


def phu_tao_phong(t):
    """Nick phụ: từ sảnh tạo phòng Kiểu nhiệm vụ + Golem truy đuổi 01. Trả ảnh số phòng hoặc None."""
    if not t.ve_sanh(): return None
    if t.bam_den(TAO_PHONG, co_tao_phong, ten="TẠO PHÒNG") is None:
        t.log(f"không mở được bảng TẠO PHÒNG, ảnh {t.luu('tao_phong')}"); return None
    if not nhiem_vu_chon(t.chup()) and t.bam_den(THE_NHIEM_VU, nhiem_vu_chon, ten="KIỂU NHIỆM VỤ") is None:
        t.log(f"không chọn được KIỂU NHIỆM VỤ, ảnh {t.luu('nhiem_vu')}"); return None
    if t.bam_den(XN_TAO, lambda a: not co_tao_phong(a), ten="XÁC NHẬN") is None or t.cho(lambda a: t.trong_phong(), 6) is None:
        t.log(f"tạo phòng xong mà chưa thấy phòng chờ, ảnh {t.luu('cho_phong')}"); return None
    for lan in range(3):
        a = t.chup()
        if map_golem(a): break
        a = t.bam_den(CHON_BAN_DO, co_ban_do, ten="CHỌN BẢN ĐỒ")
        if a is None: continue
        y = dong_cay(a, DONG_G01)
        if y is None:  # nhóm Golem đang thu (bảng chỉ mở sẵn nhóm của map chọn lần trước): bấm "+" của nhóm
            yn = dong_cay(a, NHOM_G)
            if yn is None: t.log(f"không thấy nhóm Golem truy đuổi trong cây, ảnh {t.luu('cay')}"); t.bam(*HUY_BAN_DO); time.sleep(0.8); continue
            t.bam(CONG_X[0], yn); a = t.cho(lambda a: dong_cay(a, DONG_G01) is not None, 2.0)
            if a is None: t.log("bấm + nhóm Golem chưa mở"); continue
            y = dong_cay(a, DONG_G01)
        t.bam(DONG_X[0], y); time.sleep(0.3)
        t.bam_den(XN_BAN_DO, lambda a: not co_ban_do(a), ten="XÁC NHẬN bản đồ")
        if t.cho(map_golem, 2.0) is not None: break
        t.log(f"chọn map xong mà phòng chưa ghi Golem truy đuổi (lần {lan + 1}), ảnh {t.luu('map')}")
    a = t.chup()
    if not map_golem(a): t.log("không chọn được map Golem truy đuổi"); return None
    s = so_phong(a)
    t.log("đã tạo phòng Golem truy đuổi 01" + ("" if s is not None else " (không đọc được số phòng)"))
    return s


def chu_vao_phong(t, mau_so, gioi_han=60):
    """Nick chính: tìm thẻ phòng có số trùng mau_so rồi vào. True nếu đã ở đúng phòng."""
    if t.trong_phong():
        s = so_phong(t.chup())
        if s is not None and s.shape == mau_so.shape and float(cv2.matchTemplate(s, mau_so, cv2.TM_CCOEFF_NORMED).max()) > 0.8:
            t.log("đã ở đúng phòng"); return True
    if not t.ve_sanh(): return False
    if not loc_dau_quai(t.chup()):
        t.bam(*LOC); time.sleep(0.5)
        if t.bam_den(LOC_DAU_QUAI, loc_dau_quai, ten="lọc Đấu quái") is None: t.log(f"không lọc được Đấu quái, ảnh {t.luu('loc')}")
    end = time.perf_counter() + gioi_han
    while time.perf_counter() < end:
        # làm mới danh sách trước (người dùng dặn: phòng mới chỉ hiện sau khi ra màn chọn kênh rồi vào lại Kênh 6)
        t.bam_den(VE, lambda a: man_hinh.nhan(a) == "chon_kenh", ten="← (làm mới)")
        t.bam_den(KENH6, lambda a: man_hinh.nhan(a) == "sanh", ten="Kênh 6", gioi_han=4.0)
        time.sleep(0.3)
        a = t.chup(); kq = tim_the(a, mau_so); s, i = max(kq)
        if s > 0.85:
            x, y = THE[i]
            t.log(f"thấy phòng ở thẻ {i + 1} (khớp {s:.2f}) -> vào")
            if t.bam_den((x + 90, y + 42), lambda a: t.trong_phong(), ten=f"thẻ {i + 1}", gioi_han=3.0) is not None:
                time.sleep(0.5); b = so_phong(t.chup())
                k = float(cv2.matchTemplate(b, mau_so, cv2.TM_CCOEFF_NORMED).max()) if b is not None and b.shape[0] >= mau_so.shape[0] - 2 else 0.0
                if b is not None and b.shape == mau_so.shape and k > 0.9: t.log(f"đã vào đúng phòng (số khớp {k:.2f})"); return True
                t.log(f"vào nhầm phòng? (số khớp {k:.2f}), ảnh {t.luu('nham_phong')} -> ra tìm lại")
            else: t.log(f"bấm thẻ mà chưa vào phòng, ảnh {t.luu('vao_phong')}")
            t.ve_sanh()
        else: t.log(f"chưa thấy phòng (khớp cao nhất {s:.2f}) -> làm mới lại")
    t.log(f"{gioi_han} s chưa thấy phòng, ảnh {t.luu('khong_thay_phong')}")
    return False


def dung_phong(t, mau_so):
    """t đang ở đúng phòng có số mau_so (so ảnh số phòng)"""
    b = so_phong(t.chup())
    if b is None or mau_so is None or abs(b.shape[0] - mau_so.shape[0]) > 2 or abs(b.shape[1] - mau_so.shape[1]) > 4: return False
    h, w = min(b.shape[0], mau_so.shape[0]), min(b.shape[1], mau_so.shape[1])
    return float(cv2.matchTemplate(b[:h, :w], mau_so[:h, :w], cv2.TM_CCOEFF_NORMED).max()) > 0.85


def la_lucy(a): return khop(a, CHU_LUCY, 640, 75, 780, 120)[0] > 0.85


def chon_lucy(t, lan=4):
    """Ở phòng chờ: chọn nhân vật Siêu Lucy (người dùng dặn: mặc định Siêu Lucy cho nhanh). True nếu đã là Lucy."""
    if ten_ban(t.chup()) is not None: t.bam(*THU_TIN_NHAN); time.sleep(0.4)  # bảng TIN NHẮN che chữ "Siêu Lucy"
    for i in range(lan):
        a = t.chup()
        if la_lucy(a): return True
        s, xy = khop(a, O_LUCY, 485, 140, 775, 290)
        if s > 0.75: t.bam(*xy); t.cho(la_lucy, 1.5)
        else: t.bam(*LUOI_XUONG); time.sleep(0.4)  # ô Lucy chưa hiện: cuộn bảng nhân vật xuống
    ok = la_lucy(t.chup())
    if not ok: t.log(f"chưa chọn được Siêu Lucy, ảnh {t.luu('lucy')}")
    return ok


def moi(phu, chu, lan=3):
    """Nick phụ (đang ở phòng chờ) mời nick chính (đang ở sảnh cùng kênh); nick chính ĐỒNG Ý. True nếu chính đã vào phòng."""
    for i in range(lan):
        a = phu.chup()
        xy = ten_ban(a)
        if xy is None:  # mở bảng TIN NHẮN (danh sách bạn) bằng nút góc phải dưới; chỉ bấm khi chắc đang ở phòng chờ
            if not phu.trong_phong(): phu.log("không ở phòng chờ, không mời được"); return False
            a = phu.bam_den(TIN_NHAN, lambda a: ten_ban(a) is not None, ten="TIN NHẮN")
            if a is None: phu.log(f"không thấy tên nick chính trong TIN NHẮN, ảnh {phu.luu('tin_nhan')}"); continue
            xy = ten_ban(a)
        phu.bam(*xy)  # bấm tên -> menu Nhắn / Xem thông tin / Mời / Xoá bạn
        a = phu.cho(lambda a: menu_moi(a, *xy) is not None, 1.5)
        if a is None: phu.log(f"bấm tên chưa hiện menu (lần {i + 1})"); continue
        m = menu_moi(a, *xy)
        phu.bam(*m)  # đúng chữ "Mời" (không bấm mò: dòng dưới là "Xoá bạn")
        b = phu.cho(co_moi_phu, 2.0)
        if b is not None: phu.bam(*DONG_LAI_MOI)
        c = chu.cho(co_moi_chu, 4.0)
        if c is None: chu.log(f"chưa nhận được lời mời (lần {i + 1}), ảnh {chu.luu('moi')}"); continue
        if chu.bam_den(DONG_Y_MOI, lambda a: chu.trong_phong(), ten="ĐỒNG Ý lời mời", gioi_han=3.0) is not None:
            chu.log("đã vào phòng nhờ lời mời")
            if ten_ban(phu.chup()) is not None: phu.bam(*THU_TIN_NHAN)
            return True
    return False


def mo_san_moi(phu):
    """(nick phụ ở phòng chờ) mở TIN NHẮN, bấm tên nick chính cho hiện sẵn menu. Trả (toạ độ tên, toạ độ chữ "Mời")"""
    a = phu.chup(); xy = ten_ban(a)
    if xy is None:
        if not phu.trong_phong(): return None
        a = phu.bam_den(TIN_NHAN, lambda a: ten_ban(a) is not None, ten="TIN NHẮN")
        if a is None: return None
        xy = ten_ban(a)
    phu.bam(*xy)
    a = phu.cho(lambda a: menu_moi(a, *xy) is not None, 1.5)
    if a is None: return None
    phu.log("đã mở sẵn menu Mời, chờ nick chính ra sảnh")
    return xy, menu_moi(a, *xy)


def bam_moi(phu, san):
    """bấm chữ "Mời" trong menu đã mở sẵn (mở lại nếu menu đóng mất). True nếu đã bấm"""
    if san is None or menu_moi(phu.chup(), *san[0]) is None:
        san = mo_san_moi(phu)
        if san is None: return False
    phu.bam(*san[1]); return True


def moi_nhanh(phu, chu, san, da_bam=False):
    """nick phụ bấm "Mời" (menu mở sẵn; da_bam=True: đã bấm trước rồi), nick chính thấy bảng mời là ĐỒNG Ý ngay"""
    if not da_bam and not bam_moi(phu, san): return moi(phu, chu)
    def dong():  # song song: nick phụ đóng bảng "Mời: Đã gửi lời mời…"
        if phu.cho(co_moi_phu, 2.0) is not None: phu.bam(*DONG_LAI_MOI)
    th = threading.Thread(target=dong, daemon=True); th.start()
    c = chu.cho(co_moi_chu, 3.0)
    if c is None:
        th.join(); chu.log("chưa nhận được lời mời nhanh -> mời lại cách thường"); return moi(phu, chu)
    chu.bam(*DONG_Y_MOI)
    ok = chu.cho(lambda a: chu.trong_phong(), 3.0) is not None
    th.join()
    if not ok: return moi(phu, chu)
    chu.log("đã vào phòng nhờ lời mời")
    if ten_ban(phu.chup()) is not None: phu.bam(*THU_TIN_NHAN)
    return True


def dung(phu, chu):
    """Cả 2 về sảnh (song song), nick phụ tạo phòng rồi mời nick chính. True nếu xong."""
    phu.chup(); chu.chup(); M.grab(phu.wid)  # nạp hàm Quartz ở luồng chính trước (2 luồng cùng nạp lần đầu thì pyobjc lỗi KeyError)
    th = threading.Thread(target=chu.ve_sanh, daemon=True); th.start()
    s = phu_tao_phong(phu); th.join()
    if s is None: return False
    chon_lucy(phu)
    if not (moi(phu, chu) or chu_vao_phong(chu, s)): return False  # mời hỏng thì nick chính tự tìm số phòng
    chon_lucy(chu)
    return True


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a: print(__doc__); sys.exit(2)
    if a[0] == "debug":
        for f in a[1:]:
            x = cv2.imread(f)
            print(os.path.basename(f), "| màn", man_hinh.nhan(x), "| TẠO PHÒNG", co_tao_phong(x), "nhiệm vụ", nhiem_vu_chon(x),
                  "| CHỌN BẢN ĐỒ", co_ban_do(x), "dòng G01", dong_cay(x, DONG_G01), "nhóm G", dong_cay(x, NHOM_G),
                  "| map Golem", map_golem(x), "| lọc Đấu quái", loc_dau_quai(x))
    elif a[0] == "phu": print(phu_tao_phong(Tab(a[1], "phụ")) is not None)
    elif a[0] == "dung": print("XONG" if dung(Tab(a[1], "phụ"), Tab(a[2], "chính")) else "HỎNG")
