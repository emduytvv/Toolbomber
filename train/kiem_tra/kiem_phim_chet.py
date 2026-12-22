"""kiem_phim_chet.py: KIỂM bộ dò "phím mũi tên chết" (nao/phim_chet.py) KHÔNG DÙNG GAME: chạy lại lenh.jsonl đã ghi (vị trí p, phím giữ, đẩy thùng)
cùng bản đồ sàn / nhốt từng khung do PHÁT LẠI NÃO trên ảnh đã ghi (cache ở du_lieu/cache_phim_chet/<trận>.json; không gửi phím, không chụp).
    ~/SacNuocAutoClick/.venv/bin/python ~/BomberTool/train/kiem_tra/kiem_phim_chet.py [--lam_lai]     # --lam_lai: dựng cache bằng phát lại (~35 s / trận, chạy nice)
Kiểm: (1) ca tổng hợp (hỏng / nhốt / đi bình thường / đứng 1 chỗ); (2) 6 trận HLM36 hỏng 16/12 phải BẮT (014719 chỉ có 2,5 s dữ liệu: chỉ được 'nghi');
(3) các trận bình thường (BLUEE cùng giờ, 014210, 014525 trước 01:47:07, lô 023440..024728 + 030210 / 030524) KHÔNG được báo; 023048 chỉ in ra."""
import os, sys, json, bisect, glob, time
GOC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, GOC)
from chung import hang_so as hs
from chung.hang_so import COT, HANG, LEN, XUONG, TRAI, PHAI
from nao import phim_chet as pc

GHI = os.path.join(GOC, "du_lieu", "ghi"); CACHE = os.path.join(GOC, "du_lieu", "cache_phim_chet")
LOI = []
def kt(ok, mo_ta):
    print(("  ĐẠT  " if ok else "  HỎNG ") + mo_ta, flush=True)
    if not ok: LOI.append(mo_ta)

HONG = [f"20261216_{g}_hlm36_tap_boss" for g in ("014719", "015324", "015552", "015811", "015951", "020306")]
BINH_THUONG = ([f"20261216_{g}_bluee_tap_boss" for g in ("014210", "014525", "014719", "015324", "015552", "015811", "015951", "020306")]
               + ["20261216_014210_hlm36_tap_boss", "20261216_014525_hlm36_tap_boss"]
               + [f"20261216_{g}_{n}_tap_boss" for g in ("023440", "023744", "024058", "024413", "024728", "030210", "030524",
                                                           "043335", "043640", "043930", "114458") for n in ("bluee", "hlm36")])   # 043640 / 043930 (lô tu6) từng bị báo nhầm; 114458 hlm36 (lô tu10) nhốt hốc 2 ô 65 s bị báo nhầm kiểu B
THEM = ["20261216_023048_hlm36_tap_boss", "20261216_023048_bluee_tap_boss"]   # chưa rõ (trước lúc mở lại game 02:33): chỉ in
CAT = {"20261216_014525_hlm36_tap_boss": 101.0, "20261216_014525_bluee_tap_boss": 101.0}   # chỉ xét tới giây này (01:47:07 trận 014525 = giây ~102)


def nap_lenh(thu):
    return [f for f in (json.loads(l) for l in open(os.path.join(GHI, thu, "lenh.jsonl"))) if f.get("loai") == "khung"]


def lam_cache(thu):
    """phát lại não trên ảnh đã ghi: mỗi khung ghi tập ô SÀN TRỐNG (chuỗi 195 ký tự, hàng trước) + nhốt. Chậm (~35 s / trận)."""
    import cv2
    from nao.nao import NaoNe
    anh = sorted(glob.glob(os.path.join(GHI, thu, "*.jpg")) + glob.glob(os.path.join(GHI, thu, "*.png")), key=lambda x: os.path.basename(x)[:-4])
    nao = NaoNe(thu, not thu.endswith("_boss")); T, S, N = [], [], []
    for p in anh:
        try: now = float(os.path.basename(p)[:-4])
        except ValueError: continue
        a = cv2.imread(p)
        if a is None: continue
        nao.buoc(a, now); tr = pc.o_trong_cua(nao)
        T.append(now); S.append("".join("1" if tr(c, r) else "0" for r in range(HANG) for c in range(COT))); N.append(1 if nao.da_nhot else 0)
    os.makedirs(CACHE, exist_ok=True)
    json.dump({"ban": hs.PHIEN_BAN, "t": T, "san": S, "nhot": N}, open(os.path.join(CACHE, thu + ".json"), "w"))


def nap_cache(thu):
    f = os.path.join(CACHE, thu + ".json")
    return json.load(open(f)) if os.path.exists(f) else None


def khungs(thu, cache):
    T = cache["t"]; cat = CAT.get(thu, 1e9)
    for f in nap_lenh(thu):
        t = f["t"]
        if t is None or t > cat: continue
        i = max(0, bisect.bisect_right(T, t) - 1); s = cache["san"][i]
        trong = (lambda s: (lambda c, r: 0 <= c < COT and 0 <= r < HANG and s[r * COT + c] == "1"))(s)
        yield (t, f.get("p"), f.get("giu", []), trong, bool(cache["nhot"][i]), bool(f.get("doan")), bool((f.get("day") or {}).get("pha") == "giu"))


def chay_tran(thu, nghi_cu=0):
    c = nap_cache(thu)
    if c is None: return None, None
    return pc.chay_lai(khungs(thu, c), thu, nghi_cu)


def tong_hop():
    print("== ca tổng hợp ==")
    san = lambda c, r: True
    def dem(giu_s_moi, p_cuoi=None, nhot=False, trong=san, n=60, dt=0.1, giu=(PHAI,), bien=None):
        return [(i * dt, (5.5 + (0 if p_cuoi is None else p_cuoi * i / n), 7.5), giu, trong, nhot, False, False) for i in range(n)]
    # hỏng: 3 lần giữ 1,3 s không tiến, ô kề là sàn, cách nhau 2 s
    kh = []
    for j in range(3):
        for i in range(13): kh.append((j * 3.0 + i * 0.1, (5.5, 7.5), (PHAI,), san, False, False, False))
        kh.append((j * 3.0 + 1.5, (5.5, 7.5), (), san, False, False, False))
    d, kq = pc.chay_lai(kh); kt(kq is not None and kq["loai"] == "lap_vo_ich", "3 lần giữ 1,3 s trên sàn không tiến: bắt")
    d, kq = pc.chay_lai(kh[:28]); kt(kq is None, "chỉ 2 lần: chưa kết luận")
    d, kq = pc.chay_lai(kh[:28], nghi_cu=1); kt(kq is not None, "2 lần + trận trước đã nghi: bắt")
    kh2 = [(t, p, g, san, True, d_, y) for t, p, g, _, _, d_, y in kh]; d, kq = pc.chay_lai(kh2); kt(kq is None, "nhốt trong bóng nước: không báo")
    kh3 = [(t, p, g, lambda c, r: False, n, d_, y) for t, p, g, _, n, d_, y in kh]; d, kq = pc.chay_lai(kh3); kt(kq is None, "ô kề là thùng / tường (húc): không báo")
    kh4 = [(t, p, g, lambda c, r: False, n, d_, True) for t, p, g, _, n, d_, y in kh]; d, kq = pc.chay_lai(kh4); kt(kq is not None, "đẩy thùng (sau thùng là sàn) không dịch 3 lần: bắt")
    # siết 16/12 (báo nhầm lô tu6): 3 lần giữ vô ích nhưng đã đi > 2 ô trong 30 s / phần lớn lần giữ vẫn tiến: không báo
    kh9 = []
    for j in range(3):
        for i in range(13): kh9.append((j * 3.0 + i * 0.1, (5.5 + 2 * j, 7.5), (PHAI,), san, False, False, False))   # mỗi lần ở 1 ô khác nhau (3 ô)
    d, kq = pc.chay_lai(kh9); kt(kq is None, "3 lần giữ vô ích nhưng đi qua 3 ô trong 30 s: không báo")
    kh10 = []   # 5 lần giữ 0,9 s tiến thật 0,5 ô (cùng ô 5), rồi 3 lần giữ vô ích 1,3 s: 3 / 8 = 38 % < 60 %
    for j in range(5): kh10 += [(j * 1.5 + i * 0.1, (5.1 + 0.5 * i / 8.0, 7.5), (PHAI,), san, False, False, False) for i in range(9)]
    for j in range(3): kh10 += [(8.0 + j * 2.0 + i * 0.1, (5.5, 7.5), (PHAI,), san, False, False, False) for i in range(13)]
    d, kq = pc.chay_lai(kh10); kt(kq is None, "3 lần giữ vô ích xen 5 lần giữ có ích (38 % vô ích): không báo")
    d, kq = pc.chay_lai(kh[:28], nghi_cu=0); kt(kq is None and d.nghi() == 2, "nghi() = 2 khi chỉ đứng 1 ô (đủ làm trận sau nghi)")
    d2 = pc.DoPhimChet(); d2.su_kien = [(1.0, "x")]; d2.o_da_dung = set((i, 0) for i in range(30)); kt(d2.nghi() == 0, "nghi() = 0 khi trận đi 30 ô (không hạ ngưỡng trận sau)")
    kh5 = [(i * 0.1, (5.5 + i * 0.1 * 5, 7.5), (PHAI,), san, False, False, False) for i in range(100)]; d, kq = pc.chay_lai(kh5); kt(kq is None and d.nghi() == 0, "đi bình thường 5 ô/s: không báo, không nghi")
    kh6 = [(i * 0.1, (5.5, 7.5), (PHAI,) if i < 15 else (), san, False, False, False) for i in range(400)]; d, kq = pc.chay_lai(kh6)
    kt(kq is not None and kq["loai"] == "dung_mot_cho", "thấy mình 40 s, đứng 1 ô, có giữ phím 1,5 s: bắt (đứng một chỗ)")
    # siết 16/12 (lô tu10): nhốt hốc 2 ô, lắc qua lại bằng phím (mỗi lần tiến 1 ô) 40 s: phím còn ăn, không báo; thân không hề dịch thì vẫn bắt (kh6 trên)
    kh11 = []
    for i in range(400):
        ph = (i // 5) % 2; kh11.append((i * 0.1, (5.5 + (0.5 + 0.5 * (-1) ** ph) * 0 + ((i % 5) * 0.2 if ph == 0 else 1.0 - (i % 5) * 0.2), 7.5), (PHAI if ph == 0 else TRAI,), san, False, False, False))
    d, kq = pc.chay_lai(kh11); kt(kq is None and d.song >= 2, f"nhốt hốc 2 ô lắc qua lại 40 s (phím còn ăn, song={d.song}): không báo")
    kh7 = [(i * 0.1, (5.5, 7.5), (), san, False, False, False) for i in range(400)]; d, kq = pc.chay_lai(kh7); kt(kq is None, "đứng 40 s KHÔNG có lệnh đi: không báo")
    kh8 = [(i * 0.1, None, (PHAI,), san, False, False, False) for i in range(400)]; d, kq = pc.chay_lai(kh8); kt(kq is None, "mất dấu cả trận (đã gục): không báo")


class NickGia:
    """nick giả cho ne(): ảnh lấy lần lượt từ 1 trận đã ghi, phím chỉ ghi nhớ (KHÔNG gửi gì vào game / dylib)"""
    def __init__(self, ten, anh=None, loi=False):
        self.ten, self.pid, self.anh, self.i, self.loi, self.keys = ten, 1, anh or [], 0, loi, []
    def chup(self):
        if self.loi: raise RuntimeError("lỗi giả để thử bắt Exception")
        if self.i >= len(self.anh): return self.trong()
        a = self.anh[self.i]; self.i += 1; time.sleep(0.01); return a
    def trong(self):
        import numpy as np; return np.zeros((632, 800, 3), np.uint8)
    def giu(self, k): self.keys.append((k, 1))
    def nha(self, k): self.keys.append((k, 0))
    doi_phim = None
    def log(self, *a): pass


def dieu_khien_gia():
    """móc nối trong tran.ne / tim.xu_ly_phim_chet, hoàn toàn giả (không game)"""
    import tempfile, io, contextlib
    import cap
    from dieu_khien import tran, tim, mo_lai
    NickGia.doi_phim = cap.Nick.doi_phim
    print("== móc nối ne() / tim.xu_ly_phim_chet (nick giả) ==")
    tmp = tempfile.mkdtemp(prefix="kiem_phim_chet_"); tran.GHI = tmp
    # (a) Exception trong thread né: ghi traceback, không chết im lặng, dừng sau LOI_TOI_DA khung
    t = NickGia("hlm36", loi=True); log = []; cu = hs.log; hs.log = lambda *a: log.append(" ".join(str(x) for x in a))
    t0 = time.time()
    try: tran.ne(t, "hlm36_tap", False)
    finally: hs.log = cu
    kt(sum("LỖI trong thread né" in l for l in log) == tran.LOI_TOI_DA and any("Traceback" in l and "RuntimeError" in l for l in log) and time.time() - t0 < 5,
       f"Exception ở mỗi khung: {tran.LOI_TOI_DA} dòng log có traceback rồi dừng ({time.time() - t0:.1f} s)")
    kt(any(k == 126 and d == 0 for k, d in t.keys[:4]) and len(t.keys[:4]) == 4, f"đầu trận nhả cả 4 mũi tên trước mọi thứ: {t.keys[:4]}")
    # (b) tim.xu_ly_phim_chet
    class Tab:
        def __init__(s, ten, pid): s.ten, s.pid = ten, pid
    phu, chu = Tab("hlm36", 11), Tab("bluee", 22)
    goi = []; cu_ml, cu_ph, cu_kho, cu_cong = mo_lai.mo_lai, tim.phuc_hoi, mo_lai.kho, hs.TU_MO_LAI_GAME
    try:
        tim.phuc_hoi = lambda p, c, gioi_han=150, **kw: goi.append("phuc_hoi") or "ok"
        mo_lai.kho = lambda: False; hs.TU_MO_LAI_GAME = True
        ket = {"dung": 0}
        def mo(t, dry=None):
            goi.append(f"mo:{t.ten}")
            return ket["pid"] if ket.get("pid") else None
        mo_lai.mo_lai = mo
        tt = {"lan": {}}
        tran.PHIM_CHET.clear(); kt(tim.xu_ly_phim_chet(phu, chu, tt) is True and goi == [], "không ai bị báo: không làm gì")
        tran.PHIM_CHET["hlm36"] = {"loai": "x"}; ket["pid"] = 99; goi.clear()
        kt(tim.xu_ly_phim_chet(phu, chu, tt) is True and goi == ["mo:hlm36", "phuc_hoi"] and tt["lan"] == {"hlm36": 1} and "hlm36" not in tran.PHIM_CHET, f"báo HLM36: mở lại 1 lần rồi phục hồi {goi}")
        tran.PHIM_CHET["hlm36"] = {"loai": "x"}; goi.clear()
        kt(tim.xu_ly_phim_chet(phu, chu, tt) is True and tt["lan"]["hlm36"] == 2, "lần 2 vẫn mở")
        tran.PHIM_CHET["hlm36"] = {"loai": "x"}; goi.clear()
        kt(tim.xu_ly_phim_chet(phu, chu, tt) is False and goi == [], "đã mở lại 2 lần mà vẫn chết: DỪNG lô, không mở lần 3")
        tran.PHIM_CHET["bluee"] = {"loai": "x"}; ket["pid"] = None; goi.clear()
        kt(tim.xu_ly_phim_chet(phu, chu, {"lan": {}}) is False and goi == ["mo:bluee", "mo:bluee"], f"mở lại hỏng 2 lần liền: DỪNG lô {goi}")
        hs.TU_MO_LAI_GAME = False; tran.PHIM_CHET["hlm36"] = {"loai": "x"}; goi.clear()
        kt(tim.xu_ly_phim_chet(phu, chu, {"lan": {}}) is True and goi == [], "TU_MO_LAI_GAME=0: chỉ cảnh báo, không mở, lô đánh tiếp")
        hs.TU_MO_LAI_GAME = True; mo_lai.kho = lambda: True; mo_lai.mo_lai = cu_ml; tran.PHIM_CHET["hlm36"] = {"loai": "x"}
        with contextlib.redirect_stdout(io.StringIO()) as o: r = tim.xu_ly_phim_chet(Tab("hlm36", 88799), chu, {"lan": {}})
        kt(r is True and "THỬ KHÔ" in o.getvalue() and "kill -9 88799" in o.getvalue(), "MO_LAI_KHO=1: in lệnh (kill -9 PID, mo_game.sh, dang_nhap.py), không chạy, lô đánh tiếp")
    finally:
        mo_lai.mo_lai, tim.phuc_hoi, mo_lai.kho, hs.TU_MO_LAI_GAME = cu_ml, cu_ph, cu_kho, cu_cong; tran.PHIM_CHET.clear()
    kt(mo_lai.so_ban("/Users/x/command.txt") == 1 and mo_lai.so_ban("/Users/x/command2.txt") == 2 and mo_lai.so_ban("/x/lenh.txt") is None, "so_ban: command.txt = 1, command2.txt = 2, lạ = None")
    import shutil; shutil.rmtree(tmp, ignore_errors=True)


def main():
    if "--lam_lai" in sys.argv:
        try: os.nice(15)
        except OSError: pass
        ds = HONG + BINH_THUONG + THEM
        for i, thu in enumerate(ds):
            if os.path.exists(os.path.join(CACHE, thu + ".json")) and "--ghi_de" not in sys.argv: continue
            t0 = time.time(); lam_cache(thu); print(f"cache {i + 1}/{len(ds)} {thu} {time.time() - t0:.0f} s", flush=True)
        return
    tong_hop()
    dieu_khien_gia()
    ds = HONG + BINH_THUONG + THEM
    thieu = [t for t in ds if nap_cache(t) is None]
    if thieu:
        print(f"\nthiếu cache {len(thieu)} trận (chạy với --lam_lai trước): bỏ qua phần dữ liệu thật"); kt(False, "thiếu cache dữ liệu thật"); return
    print("\n== 6 trận HLM36 hỏng (phải bắt; 014719 chỉ có 2,5 s dữ liệu: 'nghi' là đủ) ==")
    nghi = {}
    for thu in sorted(set(HONG + THEM + BINH_THUONG), key=lambda x: x[9:15] + x[16:]):
        nick = "hlm36" if "hlm36" in thu else "bluee"
        d, kq = chay_tran(thu, nghi.get(nick, 0)); nghi[nick] = d.nghi() if d is not None and kq is None else 0
        t_dau = f"{kq['t']:.1f}s {kq['loai']}" if kq else "-"
        tag = "HONG" if thu in HONG else ("BT" if thu in BINH_THUONG else "?")
        print(f"   {tag:4s} {thu[9:]:30s} bắt: {t_dau:22s} giữ vô ích {len(d.su_kien)} lần, thấy {d.t_thay:.0f} s, {len(d.o_da_dung)} ô, giữ tổng {d.hold:.1f} s")
        if tag == "HONG":
            if thu.startswith("20261216_014719"): kt(kq is not None or d.nghi() >= 1, f"{thu[9:]}: bắt / nghi")
            else: kt(kq is not None, f"{thu[9:]}: BẮT ({t_dau})")
        elif tag == "BT": kt(kq is None, f"{thu[9:]}: không báo nhầm")
    print("\nKẾT QUẢ:", "ĐẠT" if not LOI else f"{len(LOI)} HỎNG: " + "; ".join(LOI))
    sys.exit(1 if LOI else 0)


if __name__ == "__main__":
    main()
