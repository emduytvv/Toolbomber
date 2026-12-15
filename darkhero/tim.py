"""tim.py: các vòng NGOÀI trận: tìm Dark Hero (1 nick / 2 nick chung phòng Đại chiến, chỉ mời), tập né với máy (phòng
Đấu trường dựng sẵn). Trong trận gọi tran.ne."""
import os, time, threading
import cv2
import hang_so as hs
from hang_so import *
import phong, cap
from nhin_ban import co_dark_hero, _mau
from tran import ne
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
    os.makedirs(os.path.join(D, "log"), exist_ok=True)
    hs.LOG = open(os.path.join(D, "log", time.strftime("chay_%Y%m%d.txt")), "a")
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


SAN_SANG = (595, 555)   # nút SẴN SÀNG của người không phải chủ phòng (phòng chờ)
TU_DONG = (732, 567)    # ô TỰ ĐỘNG (tự sẵn sàng) cạnh nút BẮT ĐẦU / SẴN SÀNG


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
DAI_CHIEN = (253, 275)   # ô ĐẠI CHIẾN trong bảng TẠO PHÒNG (15/12/2026); người dùng: Đại chiến cũng ra Dark Hero, không cần chọn map
THE_DC = _mau("the_dai_chien_chon")


def tao_phong_dc(t):
    """từ màn bất kỳ: về sảnh, TẠO PHÒNG -> ĐẠI CHIẾN -> XÁC NHẬN. Trả ảnh số phòng (có thể None) hoặc False nếu hỏng."""
    if not t.ve_sanh(): return False
    if t.bam_den(phong.TAO_PHONG, phong.co_tao_phong, ten="TẠO PHÒNG") is None:
        t.log(f"không mở được bảng TẠO PHÒNG, ảnh {t.luu('tao_phong')}"); return False
    for _ in range(3):
        a = t.chup()
        if THE_DC is None or float(cv2.matchTemplate(a[186:242, 185:325], THE_DC, cv2.TM_CCOEFF_NORMED).max()) > 0.85: break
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
    os.makedirs(os.path.join(D, "log"), exist_ok=True)
    hs.LOG = open(os.path.join(D, "log", time.strftime("chay_%Y%m%d.txt")), "a")
    cap.PHIM = cap.Phim(); cap.LOG = hs.LOG
    phu, chu = Nguoi(phu_pid, ten_phu), Nguoi(chu_pid, ten_chu)
    m = _mau("ten_ban_" + ten_chu)   # tên nick kia trong danh sách bạn (bảng TIN NHẮN) của chủ phòng: để mời
    if m is not None: phong.TEN_BAN = m
    else: log(f"chưa có mẫu tên bạn {ten_chu} (mau/ten_ban_{ten_chu}.png): mời sẽ hỏng, {ten_chu} tự tìm số phòng")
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
        log("tool tìm Dark Hero (2 nick) dừng")


def chay_tap(phu_pid, chu_pid, ten_phu="bluee", ten_chu="hlm36", so_tran=0):
    """TẬP NÉ với máy (người dùng 15/12/2026: tập với máy Siêu khó trước rồi mới vào Dark Hero). Phòng Đấu trường
    đã dựng sẵn (2 nick + 2 máy Siêu khó, map Đấu loại 4). Mỗi trận: chủ F5, cả 2 nick né (map lạ: vật cản tự nhận),
    hết trận game tự về phòng chờ -> F5 tiếp. Không ở phòng chờ thì dừng (chưa tự dựng lại phòng Đấu trường)."""
    os.makedirs(os.path.join(D, "log"), exist_ok=True)
    hs.LOG = open(os.path.join(D, "log", time.strftime("chay_%Y%m%d.txt")), "a")
    cap.PHIM = cap.Phim(); cap.LOG = hs.LOG
    phu, chu = Nguoi(phu_pid, ten_phu), Nguoi(chu_pid, ten_chu)
    phu.chup(); chu.chup(); M.grab(phu.wid)
    log(f"===== TẬP NÉ với máy: {ten_phu} PID {phu_pid} (chủ), {ten_chu} PID {chu_pid} =====")
    n = 0
    try:
        m = _mau("ten_ban_" + ten_chu)
        if m is not None: phong.TEN_BAN = m
        while not so_tran or n < so_tran:
            if phu.trong_phong() and not chu.trong_phong() and not M.in_match(chu.chup()):   # người kia ở ngoài: mời vào
                chu.ve_sanh()
                if not phong.moi(phu, chu): log(f"mời {ten_chu} hỏng -> dừng"); break
            if M.in_match(phu.chup()):   # bật lên / quay lại mà trận đang diễn ra: né luôn
                n += 1; log(f"--- tập trận {n} (đang diễn ra)")
                th = [threading.Thread(target=ne, args=(x, tn + "_tap", False), daemon=True) for x, tn in ((phu, ten_phu), (chu, ten_chu))]
                for x in th: x.start()
                for x in th: x.join()
                continue
            if phu.cho(lambda a: phu.trong_phong() or M.in_match(a), 20) is None or chu.cho(lambda a: chu.trong_phong(), 10) is None:
                log(f"không ở phòng chờ -> dừng tập, ảnh {phu.luu('tap_phong')}"); break
            if M.in_match(phu.chup()): continue
            bat_tu_dong(chu); time.sleep(0.3); vao = False
            for k in range(6):   # đầu trận Đấu trường màn tối (in_match trễ): rời phòng chờ = đã vào trận (BOT 2000)
                phu.bam_phim(F5, 0.1)
                if phu.cho(lambda a: not phu.trong_phong(), 1.5) is not None: vao = True; break
                if k == 2: bat_tu_dong(chu)
            if not vao: log(f"F5 không vào trận, ảnh {phu.luu('tap_f5')}"); break
            phu.cho(M.in_match, 8.0)
            n += 1; log(f"--- tập trận {n}")
            th = [threading.Thread(target=ne, args=(x, tn + "_tap", False), daemon=True) for x, tn in ((phu, ten_phu), (chu, ten_chu))]
            for x in th: x.start()
            for x in th: x.join()

        if so_tran and n >= so_tran:   # người dùng: hết trận -> nick khách ra sảnh (chủ ở lại không bị đẩy), sửa xong mới chơi tiếp
            phu.cho(lambda a: phu.trong_phong(), 15); chu.cho(lambda a: chu.trong_phong(), 10)
            chu.ve_sanh(); log(f"{ten_chu} ra sảnh, chờ cập nhật thuật toán")
    except SystemExit:
        log("dừng tập (SIGTERM)"); raise
    finally:
        try: cap.PHIM.nha_het()
        except Exception: pass
        log("tool tập né dừng")
