"""tim.py: các vòng NGOÀI trận: tìm Dark Hero (1 nick / 2 nick chung phòng Đại chiến, chỉ mời), tập né với máy (tự dựng
phòng Đấu trường + Thuyền chiến 15 + 4 máy Siêu khó: dung_phong.py). Trong trận gọi tran.ne."""
import os, time, threading
import cv2
import numpy as np   # tu_dong_bat dùng np (trước thiếu import: NameError)
from chung import hang_so as hs   # thêm ../cap vào sys.path (phong, cap)
from chung.hang_so import F5, LOG_DIR, TU_DONG, DAI_CHIEN, log
from chung.khop_mau import doc_mau, diem_khop
import phong, cap
from nhan_dien.nhin_ban import co_dark_hero
from dieu_khien.tran import ne
from dieu_khien import tran as tran_mod, mo_lai
from dieu_khien.dung_phong import Dung
from dieu_khien import nhan_vat   # 17/12: kiểm + chọn nhân vật trước mỗi trận (chay_tap1)
M = phong.M


class Nguoi(cap.Nick):
    pass


def vao_phong(t):
    if t.trong_phong(): return True
    phong.phu_tao_phong(t)   # trả ảnh số phòng hoặc None (None cả khi không đọc được số): kiểm bằng trong_phong
    if not t.trong_phong(): return False
    phong.chon_lucy(t)
    return True


def chay(pid, ten, mot=False):
    os.makedirs(LOG_DIR, exist_ok=True)
    hs.LOG = open(os.path.join(LOG_DIR, time.strftime("chay_%Y%m%d.txt")), "a")
    cap.PHIM = cap.Phim(); cap.LOG = hs.LOG
    t = Nguoi(pid, ten)
    log(f"===== bật tìm Dark Hero: {ten} PID {pid} =====")
    n = gap = 0; t_bat = time.time()
    try:
        while True:
            if not vao_phong(t): log(f"[{ten}] dựng phòng hỏng, thử lại sau 3 s"); time.sleep(3); continue
            n += 1; t.bam_phim(F5, 0.1)
            if t.cho(M.in_match, 5.0) is None:
                t.bam_phim(F5, 0.1)
                if t.cho(M.in_match, 5.0) is None: log(f"[{ten}] F5 không vào trận"); continue
            loai = None; tt = time.perf_counter()
            while time.perf_counter() - tt < 8:
                a = t.chup()
                if a is not None and co_dark_hero(a): loai = "dark_hero"; break
                if a is not None and cap.la_golem(a): loai = "golem"; break
                time.sleep(0.1)
            loai = loai or "khac"
            if loai == "dark_hero":
                gap += 1
                log(f"[{ten}] lần F5 {n}: GẶP DARK HERO (lần {gap}, sau {(time.time() - t_bat) / 60:.1f} phút)")
                ne(t, ten)
                if mot: break
            else:
                if n % 10 == 0: log(f"[{ten}] đã F5 {n} lần, gặp Dark Hero {gap} lần")
                cap.thoat_nhanh(t)
    except SystemExit:
        log(f"[{ten}] dừng (SIGTERM)"); raise
    finally:
        try: cap.PHIM.nha_het()
        except Exception: pass
        log(f"[{ten}] tool tìm Dark Hero dừng")


def tu_dong_bat(a):
    """ô TỰ ĐỘNG đã tick chưa: dấu ✓ xanh đậm giữa ô (ô trống chỉ có nền xanh sáng). Mẫu mau/tu_dong_co|khong.png"""
    v = a[562:575, 727:742].astype(np.int16)
    return float((v.sum(-1) < 300).mean()) > 0.08


def bat_tu_dong(t):
    """người dùng: nick chưa bật auto sẵn sàng thì bật (tick TỰ ĐỘNG 1 lần, kiểm lại) – không bấm SẴN SÀNG mò (nút bật / tắt)"""
    for _ in range(3):
        a = t.chup()
        if a is None or not t.trong_phong(): return False
        if tu_dong_bat(a): return True
        t.bam(*TU_DONG); time.sleep(0.5)
    t.log(f"chưa tick được TỰ ĐỘNG, ảnh {t.luu('tu_dong')}"); return False
THE_DC = doc_mau("the_dai_chien_chon")


def tao_phong_dc(t):
    """từ màn bất kỳ: về sảnh, TẠO PHÒNG -> ĐẠI CHIẾN -> XÁC NHẬN. Trả ảnh số phòng (có thể None) hoặc False nếu hỏng."""
    if not t.ve_sanh(): return False
    if t.bam_den(phong.TAO_PHONG, phong.co_tao_phong, ten="TẠO PHÒNG") is None:
        t.log(f"không mở được bảng TẠO PHÒNG, ảnh {t.luu('tao_phong')}"); return False
    for _ in range(3):
        a = t.chup()
        if THE_DC is None: break
        sc = diem_khop(a[186:242, 185:325], THE_DC); phong.ghi("the_dai_chien", sc)
        if sc > 0.85: break
        t.bam(*DAI_CHIEN); time.sleep(0.4)
    else:
        t.log(f"chưa chọn được ĐẠI CHIẾN, ảnh {t.luu('dai_chien')}"); t.bam(*phong.HUY_TAO); return False
    if t.bam_den(phong.XN_TAO, lambda a: not phong.co_tao_phong(a), ten="XÁC NHẬN") is None or t.cho(lambda a: t.trong_phong(), 6) is None:
        t.log(f"tạo phòng xong mà chưa thấy phòng chờ, ảnh {t.luu('cho_phong')}"); return False
    time.sleep(0.5)
    t.log("đã tạo phòng Đại chiến"); return phong.so_phong(t.chup())


def dung_dc(phu, chu):
    """như phong.dung nhưng phòng Đại chiến: phụ tạo phòng, mời chính (chính ở sảnh); mời hỏng thì chính tìm số phòng"""
    th = threading.Thread(target=chu.ve_sanh, daemon=True); th.start()
    s = tao_phong_dc(phu); th.join()
    if s is False: return False
    phong.chon_lucy(phu)
    if not phong.moi(phu, chu): return False   # chỉ mời (người dùng: bỏ kiểu tìm số phòng)
    return True   # HLM36 không có Siêu Lucy: giữ Lucy thường. SẴN SÀNG: vòng F5 tự bấm khi F5 chưa vào trận


def chay_cap(phu_pid, chu_pid, ten_phu="bluee", ten_chu="hlm36", mot=False):
    """2 nick chung 1 phòng (người dùng: 2 người chung phòng ra Dark Hero nhiều hơn). Phụ = chủ phòng, bấm F5.
    Gặp Golem / map khác: cả 2 THOÁT RA, dựng lại phòng (phong.dung: phụ tạo phòng, mời / chính tìm số phòng)."""
    os.makedirs(LOG_DIR, exist_ok=True)
    hs.LOG = open(os.path.join(LOG_DIR, time.strftime("chay_%Y%m%d.txt")), "a")
    cap.PHIM = cap.Phim(); cap.LOG = hs.LOG
    phu, chu = Nguoi(phu_pid, ten_phu), Nguoi(chu_pid, ten_chu)
    m = doc_mau("ten_ban_" + ten_chu)   # tên nick kia trong danh sách bạn (bảng TIN NHẮN) của chủ phòng: để mời
    if m is not None: phong.TEN_BAN = m
    phong.TEN_BAN_1200 = doc_mau("ten_ban_" + ten_chu + "__1200")
    if m is None: log(f"chưa có mẫu tên bạn {ten_chu} (mau/ten_ban_{ten_chu}.png): mời sẽ hỏng, {ten_chu} tự tìm số phòng")
    phu.chup(); chu.chup(); M.grab(phu.wid)
    log(f"===== bật tìm Dark Hero 2 nick chung phòng: chủ {ten_phu} PID {phu_pid}, {ten_chu} PID {chu_pid} =====")
    n = gap = 0; t_bat = time.time()
    def song_song(f, *ds):
        th = [threading.Thread(target=f, args=d, daemon=True) for d in ds]
        for x in th: x.start()
        for x in th: x.join()
    try:
        while True:
            t1 = time.perf_counter()
            if not (phu.trong_phong() and chu.trong_phong()):
                if not dung_dc(phu, chu): log("dựng phòng hỏng, thử lại sau 3 s"); time.sleep(3); continue
            t2 = time.perf_counter(); n += 1; vao = False
            bat_tu_dong(chu)
            for k in range(5):   # chưa vào trận sau 1,5 s: kiểm lại TỰ ĐỘNG của người kia rồi F5 lại
                phu.bam_phim(F5, 0.1)
                if phu.cho(M.in_match, 1.5) is not None: vao = True; break
                if not (phu.trong_phong() and chu.trong_phong()): break
                bat_tu_dong(chu)
            if not vao: log(f"F5 không vào trận, ảnh {phu.luu('f5')}"); continue
            t3 = time.perf_counter(); loai = "khac"; thay = 0
            while time.perf_counter() - t3 < 1.2:   # bảng người chơi bên phải có ngay khung đầu: nhìn ~0,4 s là đủ
                a = phu.chup()
                if a is not None and co_dark_hero(a): loai = "dark_hero"; break
                if a is not None and M.in_match(a): thay += 1
                if thay >= 4: break
                time.sleep(0.08)
            t4 = time.perf_counter()
            if loai == "dark_hero":
                gap += 1
                log(f"lần F5 {n}: GẶP DARK HERO (lần {gap}, sau {(time.time() - t_bat) / 60:.1f} phút)")
                song_song(ne, (phu, ten_phu), (chu, ten_chu))
                if mot: break
            else:
                song_song(cap.thoat_nhanh, (phu,), (chu,))
                log(f"lần F5 {n}: {loai} -> thoát (gặp Dark Hero {gap} lần) | dựng phòng {t2 - t1:.1f}s, F5 {k + 1} lần {t3 - t2:.1f}s, "
                    f"nhận map {t4 - t3:.1f}s, thoát {time.perf_counter() - t4:.1f}s")
    except SystemExit:
        log("dừng (SIGTERM)"); raise
    finally:
        try: cap.PHIM.nha_het()
        except Exception: pass
        log("tool tìm Dark Hero (2 nick) dừng"); log("điểm mẫu (nhỏ nhất..lớn nhất):", phong.bang_diem())


def _man_cua(t):
    """Phân loại màn của nick t, KHÔNG bấm gì: "tran" (nút THOÁT RA xanh = đang trong trận) / "phong" (phòng chờ) /
    "sanh" / "dang_nhap" (game văng ra màn đăng nhập / chọn kênh, 16/12/2026) / "khac" (màn kết quả, đang chuyển màn, bảng lạ,
    không chụp được). Tới trận / phòng / sảnh thì đếm lại số lần tự đăng nhập (t.so_dn)."""
    a = t.chup()
    if a is None: return "khac"
    if M.in_match(a): t.so_dn = 0; return "tran"
    if t.trong_phong(): t.so_dn = 0; return "phong"
    if phong.co_sanh(a) and not phong.co_tao_phong(a): t.so_dn = 0; return "sanh"
    if phong.man_hinh.nhan(a, lon=t.lon) in ("dang_nhap", "chon_kenh"): return "dang_nhap"
    return "khac"


def phuc_hoi(phu, chu, gioi_han=150, map="tc15"):
    """TỰ ĐƯA 2 nick về đúng chỗ (người dùng dặn 16/12/2026: không nhờ người dùng), từ mọi màn hay gặp. Mỗi vòng nhìn màn của cả
    2 nick (_man_cua) rồi làm 1 việc, tối đa gioi_han s:
      - nick ở màn ĐĂNG NHẬP / chọn kênh: tự đăng nhập (Tab.dang_nhap = treo/dang_nhap.py, tối đa 3 lần, KHÔNG bấm ←), xong thì
        nick ở sảnh và đi tiếp theo các việc dưới (chủ dựng phòng, khách được mời); hỏng thì ghi lý do, trả False;
      - 1 nick đang trong trận (đồng hồ chạy): trả "tran" (người gọi vào vòng né, hoặc tool chờ trận hết rồi mới tính tiếp);
      - cả 2 ở phòng chờ: "ok";
      - màn kết quả / chuyển màn ("khac"): CHỜ tối đa 40 s (game tự về phòng chờ), quá thì ve_sanh (bấm ← sau 3 s màn lạ,
        KHÔNG bấm nút tắt game, KHÔNG bấm THOÁT RA ở phòng chờ);
      - chủ ở sảnh: Dung(phu).dung() (dựng phòng Đấu trường + Thuyền chiến 15 + 4 máy; hỏng 3 lần thì thôi);
      - chủ ở phòng chờ mà khách không: khách về sảnh (nếu chưa) rồi phong.moi (mời qua TIN NHẮN, nick khách ĐỒNG Ý).
    Trả "ok" / "tran" / False (hỏng hẳn; lý do đã ghi log)."""
    end = time.perf_counter() + gioi_han; t_khac = {}; loi_dung = loi_moi = 0
    while time.perf_counter() < end:
        mp = _man_cua(phu); mc = _man_cua(chu) if chu is not None else "phong"   # chu None = chế độ tap1 (1 nick, phòng riêng): coi "người kia" luôn ở phòng chờ
        if "tran" in (mp, mc): return "tran"
        if "dang_nhap" in (mp, mc):   # bị văng ra màn đăng nhập: tự đăng nhập (người dùng 16/12/2026: không nhờ người dùng)
            for t, m in ((phu, mp), (chu, mc)):
                if t is not None and m == "dang_nhap":
                    log(f"[hồi phục] {t.ten} ở màn đăng nhập -> tự đăng nhập")
                    if not t.dang_nhap(): log(f"[hồi phục] {t.ten} đăng nhập không được -> bỏ (lý do ở dòng [phòng] ngay trên)"); return False
            end = max(end, time.perf_counter() + 30); continue
        if mp == "phong" and mc == "phong": return "ok"
        if mp == "khac" or (mp == "phong" and mc == "khac"):
            for t, m in ((phu, mp), (chu, mc)):   # màn lạ: chờ 40 s (kết quả tự về phòng chờ), quá thì bấm ← qua ve_sanh
                if t is None: continue
                if m != "khac": t_khac.pop(t.ten, None); continue
                t0 = t_khac.setdefault(t.ten, time.perf_counter())
                if time.perf_counter() - t0 > 40:
                    log(f"[hồi phục] {t.ten} ở màn lạ > 40 s -> về sảnh (ảnh {t.luu('man_la_phuc_hoi')})")
                    t.ve_sanh(); t_khac.pop(t.ten, None)
            time.sleep(1.0); continue
        t_khac.clear()
        if mp == "sanh":
            log(f"[hồi phục] {phu.ten} ở sảnh -> dựng phòng tập")
            if not Dung(phu, map).dung():
                loi_dung += 1
                if loi_dung >= 3: log(f"[hồi phục] dựng phòng tập hỏng {loi_dung} lần -> bỏ (lý do ở dòng [dựng phòng])"); return False
            continue
        if mp == "phong":   # khách (mc = sanh) chưa vào phòng: về sảnh nếu cần rồi mời
            log(f"[hồi phục] {chu.ten} ({mc}) chưa ở phòng chờ -> mời qua TIN NHẮN")
            if mc != "sanh": chu.ve_sanh()
            if phong.moi(phu, chu): continue
            loi_moi += 1
            if loi_moi >= 3: log(f"[hồi phục] mời {chu.ten} hỏng {loi_moi} lần -> bỏ"); return False
            continue
        time.sleep(1.0)
    log(f"[hồi phục] quá {gioi_han} s chưa về đúng chỗ (phu {_man_cua(phu)}, chu {_man_cua(chu) if chu is not None else '-'}) -> bỏ"); return False


def xu_ly_phim_chet(phu, chu, tt, map="tc15"):
    """SAU MỖI TRẬN (16/12/2026): nick nào bộ dò (nao/phim_chet.py, tran.ne) báo "phím mũi tên chết" thì TỰ MỞ LẠI GAME nick đó
    (mo_lai.mo_lai: kill -9 + mo_game.sh + đăng nhập), rồi phuc_hoi (mở lại làm máy chủ văng cả 2 nick về màn đăng nhập, dựng lại phòng).
    tt = {"lan": {nick: số lần đã mở lại}} giữ suốt lô. Trả True = tiếp tục lô, False = DỪNG lô (lý do đã ghi log):
    mở lại hỏng 2 lần liền / đã mở lại 2 lần mà vẫn chết / hồi phục sau khi mở lại hỏng. TU_MO_LAI_GAME=0: chỉ cảnh báo, lô đánh tiếp.
    MO_LAI_KHO=1: thử khô (in lệnh, không chạy, lô đánh tiếp)."""
    chet = [(t, tran_mod.PHIM_CHET.pop(t.ten)) for t in (phu, chu) if t is not None and t.ten in tran_mod.PHIM_CHET]   # chu None = chế độ tap1
    if not chet: return True
    for t, _ in chet: log(f"[{t.ten}] game bị nuốt phím mũi tên: " + ("tự mở lại game" if hs.TU_MO_LAI_GAME else "TU_MO_LAI_GAME=0 -> KHÔNG mở lại, lô đánh tiếp (kết quả nick này vô nghĩa)"))
    if not hs.TU_MO_LAI_GAME: return True
    if mo_lai.kho():
        for t, _ in chet: mo_lai.mo_lai(t, dry=True)
        log("thử khô (MO_LAI_KHO=1): không mở lại, lô đánh tiếp"); return True
    for t, _ in chet:
        if tt["lan"].get(t.ten, 0) >= 2:
            log(f"[{t.ten}] đã mở lại game {tt['lan'][t.ten]} lần trong lô mà vẫn bị nuốt phím mũi tên -> DỪNG lô (lỗi không phải do game cũ: xem LOI_HAY_GAP.md)"); return False
        moi = None
        for lan in (1, 2):
            moi = mo_lai.mo_lai(t)
            if moi is not None: break
            log(f"[{t.ten}] mở lại game hỏng (lần {lan}/2)")
            if getattr(t, "cap_nhat", False): break   # hộp CẬP NHẬT: không thử lại, không kill tiếp
        if moi is None and getattr(t, "cap_nhat", False): log(f"[{t.ten}] game đòi CẬP NHẬT bản mới -> DỪNG lô (không thử lại / không kill tiếp)"); return False
        if moi is None: log(f"[{t.ten}] mở lại game hỏng 2 lần -> DỪNG lô (lý do ở các dòng [mở lại game {t.ten}] ngay trên)"); return False
        tt["lan"][t.ten] = tt["lan"].get(t.ten, 0) + 1
    r = phuc_hoi(phu, chu, gioi_han=300, map=map)
    if r is False: log("hồi phục sau khi mở lại game hỏng -> DỪNG lô (lý do ở các dòng [hồi phục] ngay trên)"); return False
    return True


def chay_tap(phu_pid, chu_pid, ten_phu="bluee", ten_chu="hlm36", so_tran=0):
    """TẬP NÉ với máy (người dùng 15/12/2026: tập với máy Siêu khó trước rồi mới vào Dark Hero). TỰ DỰNG PHÒNG
    (`dung_phong.Dung`): chủ (phu = HLM36) ở sảnh thì tạo phòng ĐẤU TRƯỜNG + map Thuyền chiến 15 + 4 máy Siêu khó; đã ở
    phòng chờ thì dùng luôn (thiếu map / máy thì sửa). Khách (chu = BLUEE) được mời qua TIN NHẮN, tick TỰ ĐỘNG.
    Mỗi trận: chủ F5, cả 2 nick né; hết trận game tự về phòng chờ, CẢ 2 Ở LẠI PHÒNG (người dùng: "chờ hết game, không out ra")
    -> F5 tiếp trận sau cùng phòng. so_tran = 1 (--mot): đánh 1 trận rồi tool dừng, 2 nick vẫn ở phòng chờ."""
    os.makedirs(LOG_DIR, exist_ok=True)
    hs.LOG = open(os.path.join(LOG_DIR, time.strftime("chay_%Y%m%d.txt")), "a")
    cap.PHIM = cap.Phim(); cap.LOG = hs.LOG
    phu, chu = Nguoi(phu_pid, ten_phu), Nguoi(chu_pid, ten_chu)
    phu.chup(); chu.chup(); M.grab(phu.wid)
    log(f"===== TẬP NÉ với máy: {ten_phu} PID {phu_pid} (chủ), {ten_chu} PID {chu_pid} =====")
    n = 0; thu_lai = 0   # thu_lai: số lần hồi phục liên tiếp không có trận nào (quá 3 thì dừng, ghi lý do)
    mo_lai_tt = {"lan": {}}; dung_lo = [False]   # PHIM_CHET: số lần đã mở lại game từng nick / cờ dừng lô (xu_ly_phim_chet)
    def danh_tran(ghi):
        th = [threading.Thread(target=ne, args=(x, tn + "_tap", False), daemon=True) for x, tn in ((phu, ten_phu), (chu, ten_chu))]
        for x in th: x.start()
        for x in th: x.join()
        try:
            if not xu_ly_phim_chet(phu, chu, mo_lai_tt): dung_lo[0] = True   # phím mũi tên chết: mở lại game nick đó (hỏng thì dừng lô)
        except Exception:
            import traceback
            log("xử lý phím mũi tên chết LỖI -> dừng lô:\n" + traceback.format_exc()); dung_lo[0] = True
    try:
        m = doc_mau("ten_ban_" + ten_chu)
        if m is not None: phong.TEN_BAN = m
        phong.TEN_BAN_1200 = doc_mau("ten_ban_" + ten_chu + "__1200")   # mẫu cắt ở cửa sổ 1200 (None nếu chưa có)
        while (not so_tran or n < so_tran) and not dung_lo[0]:
            a = phu.chup()
            if a is not None and not M.in_match(a) and (n == 0 or (phong.co_sanh(a) and not phong.co_tao_phong(a))) and not phu.trong_phong():
                # chủ ở sảnh (lần đầu, hoặc bị đẩy ra giữa chừng): tự dựng phòng Đấu trường + Thuyền chiến 15 + 4 máy Siêu khó
                if not Dung(phu).dung():
                    thu_lai += 1
                    if thu_lai > 3: log(f"dựng phòng tập hỏng {thu_lai} lần -> dừng (lý do ở dòng [dựng phòng] ngay trên)"); break
                    log(f"dựng phòng tập hỏng (lần {thu_lai}) -> hồi phục rồi thử lại"); time.sleep(3); continue
                if chu.trong_phong() and not M.in_match(chu.chup()):   # 15/12 19:01: người kia còn ở PHÒNG CŨ (tưởng đã vào) -> không được mời
                    log(f"{ten_chu} còn ở phòng chờ cũ -> về sảnh rồi mời vào phòng mới"); chu.ve_sanh()
            elif n == 0 and phu.trong_phong() and not M.in_match(a):   # đã ở phòng chờ: dùng luôn, chỉ bù map / máy nếu thiếu
                if not Dung(phu).dung():
                    thu_lai += 1
                    if thu_lai > 3: log("phòng chờ thiếu map / máy mà sửa không được 3 lần -> dừng"); break
                    time.sleep(3); continue
            if phu.trong_phong() and not chu.trong_phong() and not M.in_match(chu.chup()):   # người kia ở ngoài: mời vào
                chu.ve_sanh()
                if not phong.moi(phu, chu):
                    thu_lai += 1
                    if thu_lai > 3: log(f"mời {ten_chu} hỏng {thu_lai} lần -> dừng"); break
                    log(f"mời {ten_chu} hỏng (lần {thu_lai}) -> hồi phục rồi thử lại"); time.sleep(3); continue
            if M.in_match(phu.chup()):   # bật lên / quay lại mà trận đang diễn ra: né luôn
                n += 1; thu_lai = 0; log(f"--- tập trận {n} (đang diễn ra)")
                danh_tran(None)
                continue
            if phu.cho(lambda a: phu.trong_phong() or M.in_match(a), 20) is None or chu.cho(lambda a: chu.trong_phong(), 10) is None:
                # 16/12/2026: KHÔNG dừng; tự hồi phục từ trận đang chạy / màn kết quả / sảnh / khách ngoài phòng (phuc_hoi), thử có giới hạn
                thu_lai += 1
                log(f"không ở phòng chờ (lần {thu_lai}), ảnh {phu.luu('tap_phong')} -> tự hồi phục")
                if thu_lai > 3: log("hồi phục 3 lần vẫn không về phòng chờ -> dừng tập"); break
                r = phuc_hoi(phu, chu)
                if r == "tran":
                    n += 1; log(f"--- tập trận {n} (đang diễn ra, sau hồi phục)"); danh_tran(None); continue
                if r == "ok": continue
                log("hồi phục hỏng -> dừng tập (lý do ở các dòng [hồi phục] / [dựng phòng] ngay trên)"); break
            if M.in_match(phu.chup()): continue
            bat_tu_dong(chu); time.sleep(0.3); vao = False
            for k in range(6):   # đầu trận Đấu trường màn tối (in_match trễ): rời phòng chờ = đã vào trận (BOT 2000)
                phu.bam_phim(F5, 0.1)
                if phu.cho(lambda a: not phu.trong_phong(), 1.5) is not None: vao = True; break
                if k == 2: bat_tu_dong(chu)
            if not vao:
                thu_lai += 1
                log(f"F5 không vào trận (lần {thu_lai}), ảnh {phu.luu('tap_f5')}")
                if thu_lai > 3: log("F5 không vào trận 3 lần -> dừng tập"); break
                time.sleep(2); continue
            phu.cho(M.in_match, 8.0)
            n += 1; thu_lai = 0; log(f"--- tập trận {n}")
            danh_tran(None)

        if dung_lo[0]: log("lô dừng vì phím mũi tên chết / mở lại game hỏng (xem các dòng PHÍM MŨI TÊN CHẾT / [mở lại game] ngay trên)")
        elif so_tran and n >= so_tran:   # người dùng (15/12/2026): hết trận KHÔNG out, cả 2 ở lại phòng; --mot chỉ dừng tool
            phu.cho(lambda a: phu.trong_phong(), 15); chu.cho(lambda a: chu.trong_phong(), 10)
            log(f"hết {n} trận: {ten_phu} và {ten_chu} ở lại phòng chờ, tool dừng")
    except SystemExit:
        log("dừng tập (SIGTERM)"); raise
    finally:
        try: cap.PHIM.nha_het()
        except Exception: pass
        log("tool tập né dừng"); log("điểm mẫu (nhỏ nhất..lớn nhất):", phong.bang_diem())


def chay_tap1(pid, ten, so_tran=0, giu_phong=False, map="tc15"):
    """TẬP NÉ MỘT NICK, PHÒNG RIÊNG (người dùng chốt 16/12/2026 mục 34: 2 nick train riêng phòng, không bổ sung nhau). Nick `ten` TỰ LÀ CHỦ:
    ở sảnh thì tạo phòng ĐẤU TRƯỜNG + map Thuyền chiến 15 + 4 máy Siêu khó (`dung_phong.Dung`, dùng cho cả BLUEE lẫn HLM36), F5 bắt đầu;
    hết trận game tự về phòng chờ, nick Ở LẠI phòng, F5 tiếp. KHÔNG mời ai, KHÔNG tick TỰ ĐỘNG, não chỉ dùng màn của nick này.
    Đầu lô: nếu nick đang ở phòng chờ (có thể là phòng của nick khác) thì ← về sảnh rồi dựng phòng mới (giu_phong=True: dùng luôn phòng
    đang ở, chỉ bù map / máy nếu thiếu; chỉ dùng khi chắc đó là phòng riêng của nick). Tự hồi phục (phuc_hoi với chu=None, mở lại game khi phím chết)
    giống chay_tap. 2 nick = 2 tiến trình độc lập (mỗi cái 1 log: du_lieu/log/chay_<ngày>_<nick>.txt).
    map (mục 35, 42): "tc15" Thuyền Chiến 15 | "xk6" Xứ Kẹo 6 | "xk3" Xứ Kẹo 3 | "gd10" Giải đấu 10 (dung_phong.MAPS). Thư mục trận: <giờ>_<nick>_<map>_tap_boss."""
    os.makedirs(LOG_DIR, exist_ok=True)
    hs.LOG = open(os.path.join(LOG_DIR, time.strftime("chay_%Y%m%d_") + ten + ".txt"), "a")
    hs.PHONG_RIENG = True   # chân dung mình ở hàng 0 (chủ phòng) cho mọi nick (nhan_dien/chan_dung.py)
    cap.PHIM = cap.Phim(); cap.LOG = hs.LOG
    t = Nguoi(pid, ten)
    t.chup(); M.grab(t.wid)
    log(f"===== TẬP NÉ phòng riêng (tap1): {ten} PID {pid} (chủ, 1 nick), map {map} =====")
    n = 0; thu_lai = 0; da_dung = False
    mo_lai_tt = {"lan": {}}; dung_lo = [False]
    def danh_tran():
        ne(t, f"{ten}_{map}_tap", False)   # thư mục <giờ>_<nick>_<map>_tap_boss (tên nick vẫn đứng đầu: cham_diem / bo_lo nhận theo chuỗi con)
        try:
            if not xu_ly_phim_chet(t, None, mo_lai_tt, map): dung_lo[0] = True
        except Exception:
            import traceback
            log("xử lý phím mũi tên chết LỖI -> dừng lô:\n" + traceback.format_exc()); dung_lo[0] = True
    try:
        while (not so_tran or n < so_tran) and not dung_lo[0]:
            a = t.chup()
            if a is not None and M.in_match(a):   # bật lên / quay lại mà trận đang diễn ra: né luôn
                n += 1; thu_lai = 0; da_dung = True; log(f"--- tập trận {n} (đang diễn ra)"); danh_tran(); continue
            ra_ngoai = a is not None and phong.co_sanh(a) and not phong.co_tao_phong(a) and not t.trong_phong()   # bị đẩy ra sảnh giữa chừng
            if not da_dung or ra_ngoai:
                if not da_dung and not giu_phong and t.trong_phong():
                    log("đang ở phòng chờ (có thể phòng của nick khác) -> về sảnh rồi dựng phòng riêng"); t.ve_sanh()
                if not Dung(t, map).dung():
                    thu_lai += 1
                    if thu_lai > 3: log(f"dựng phòng tập hỏng {thu_lai} lần -> dừng (lý do ở dòng [dựng phòng] ngay trên)"); break
                    log(f"dựng phòng tập hỏng (lần {thu_lai}) -> thử lại"); time.sleep(3); continue
                da_dung = True
            if t.cho(lambda x: t.trong_phong() or M.in_match(x), 20) is None:
                thu_lai += 1
                log(f"không ở phòng chờ (lần {thu_lai}), ảnh {t.luu('tap_phong')} -> tự hồi phục")
                if thu_lai > 3: log("hồi phục 3 lần vẫn không về phòng chờ -> dừng tập"); break
                r = phuc_hoi(t, None, map=map)
                if r == "tran": n += 1; log(f"--- tập trận {n} (đang diễn ra, sau hồi phục)"); danh_tran(); continue
                if r == "ok": continue
                log("hồi phục hỏng -> dừng tập (lý do ở các dòng [hồi phục] / [dựng phòng] ngay trên)"); break
            if M.in_match(t.chup()): continue
            if not nhan_vat.chon(t, ten):   # 17/12: kiểm nhân vật (Siêu Lucy hoặc Siêu Thiên Sứ, mục 44) trước MỖI trận, sai thì chọn lại; hỏng thì KHÔNG F5
                thu_lai += 1
                if thu_lai > 3: log("chọn nhân vật hỏng 3 lần -> dừng tập (lý do ở dòng [nhân vật] ngay trên)"); break
                time.sleep(2); continue
            time.sleep(0.3); vao = False
            for k in range(6):   # đầu trận Đấu trường màn tối (in_match trễ): rời phòng chờ = đã vào trận
                t.bam_phim(F5, 0.1)
                if t.cho(lambda x: not t.trong_phong(), 1.5) is not None: vao = True; break
            if not vao:
                thu_lai += 1
                log(f"F5 không vào trận (lần {thu_lai}), ảnh {t.luu('tap_f5')}")
                if thu_lai > 3: log("F5 không vào trận 3 lần -> dừng tập"); break
                time.sleep(2); continue
            t.cho(M.in_match, 8.0)
            n += 1; thu_lai = 0; log(f"--- tập trận {n}")
            danh_tran()
        if dung_lo[0]: log("lô dừng vì phím mũi tên chết / mở lại game hỏng (xem các dòng PHÍM MŨI TÊN CHẾT / [mở lại game] ngay trên)")
        elif so_tran and n >= so_tran:
            t.cho(lambda x: t.trong_phong(), 15)
            log(f"hết {n} trận: {ten} ở lại phòng chờ riêng, tool dừng")
    except SystemExit:
        log("dừng tập (SIGTERM)"); raise
    finally:
        try: cap.PHIM.nha_het()
        except Exception: pass
        log("tool tập né (phòng riêng) dừng"); log("điểm mẫu (nhỏ nhất..lớn nhất):", phong.bang_diem())
