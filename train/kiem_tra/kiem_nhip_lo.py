"""kiem_nhip_lo.py: KIỂM nhịp lô 5 trận + ghi lệnh thật (lenh.jsonl) KHÔNG DÙNG GAME (việc 1E, đợt 1).
Nguồn ảnh giả = ảnh đã ghi (du_lieu/ghi/...), phím giả = đối tượng chỉ ghi nhớ (không postToPid / dylib / key stream),
subprocess.Popen bị chặn (nếu code lỡ gọi thì lỗi). Ghi ra thư mục tạm, không đụng du_lieu/ghi và log thật.
    ~/SacNuocAutoClick/.venv/bin/python ~/BomberTool/train/kiem_tra/kiem_nhip_lo.py
Kiểm: (1) cú pháp --mot / --so N / SO_TRAN / mặc định 5; (2) `chay.py tap` truyền đúng so_tran cho tim.chay_tap;
(3) chay_tap chạy ĐÚNG 5 trận (10 lần ne: 2 nick) rồi dừng, trận 6 không bắt đầu; (4) lenh.jsonl đủ trường kể cả khung mất dấu,
không chụp được, ngoài trận; chuỗi phím trong file khớp từng phím fake nhận; giu / nha trả lại như cũ; GHI_LENH=0 không ghi file."""
import os, sys, glob, json, runpy, shutil, subprocess, tempfile, time
GOC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, GOC)
import cv2
import numpy as np
from chung import hang_so as hs
import phong, cap
from dieu_khien import tim, tran

LOI = []
def kt(ok, mo_ta):
    print(("  ĐẠT  " if ok else "  HỎNG ") + mo_ta, flush=True)
    if not ok: LOI.append(mo_ta)

NGUON = os.path.join(GOC, "du_lieu", "ghi", "20261215_214805_bluee_tap_boss")
TRONG = np.zeros((632, 800, 3), np.uint8)


def nap_khung():
    fs = sorted(glob.glob(NGUON + "/*.jpg") + glob.glob(NGUON + "/*.png"))
    if len(fs) < 60: raise SystemExit(f"thiếu ảnh nguồn {NGUON}")
    chon = fs[:22] + fs[-14:]   # đầu trận (đang sống) + vài khung cuối (đã gục: mất dấu)
    ds = [cv2.imread(f) for f in chon]
    ds.insert(8, None)          # 1 lần không chụp được
    return ds


class Game:
    """trạng thái chung của 2 nick giả: F5 của chủ = vào trận cả 2"""
    def __init__(self, khung): self.khung = khung; self.nick = []
    def f5(self):
        for n in self.nick: n.idx = 0; n.o_tran = True


class NickGia:
    """thay cap.Nick: KHÔNG chụp thật, KHÔNG gửi phím thật. su_kien = mọi phím đã 'gửi' (giờ, mã, 1 xuống / 0 lên)"""
    doi_phim = cap.Nick.doi_phim   # dùng đúng logic thật (bấm mới trước, nhả cũ sau, qua self.giu / self.nha)

    def __init__(self, game, pid, ten):
        self.game, self.pid, self.ten = game, pid, ten
        self.wid, self.cmd = 1, "/dev/null"; self.lon = False
        self.idx = 0; self.o_tran = False; self.su_kien = []; self.so_chup = 0
        game.nick.append(self)
    def log(self, *a): hs.log(f"[{self.ten}]", *a)
    def chup(self):
        self.so_chup += 1
        if not self.o_tran: return TRONG
        if self.idx >= len(self.game.khung): self.o_tran = False; return TRONG   # hết ảnh ghi = rời màn trận
        a = self.game.khung[self.idx]; self.idx += 1; time.sleep(0.01)
        return a
    def trong_phong(self): return not self.o_tran
    def cho(self, dk, gioi_han=4.0):
        end = time.perf_counter() + gioi_han
        while time.perf_counter() < end:
            a = self.chup()
            if a is not None and dk(a): return a
            time.sleep(0.01)
        return None
    def bam_den(self, xy, dk, lan=3, gioi_han=2.5, ten=""): return TRONG
    def bam(self, x, y, dep=True): self.su_kien.append(("chuot", x, y))   # không bấm thật
    def ve_sanh(self, gioi_han=40): return True
    def luu(self, ten): return "/dev/null"
    def giu(self, code): self.su_kien.append((time.perf_counter(), code, 1))
    def nha(self, code): self.su_kien.append((time.perf_counter(), code, 0))
    def bam_phim(self, code, giu=0.06):
        if code == hs.F5 and self.ten == "hlm36": self.game.f5()
        # như cap.Nick.bam_phim thật: đi qua PHIM.bam, KHÔNG qua self.giu / self.nha
        self.su_kien.append((time.perf_counter(), code, 1)); time.sleep(giu); self.su_kien.append((time.perf_counter(), code, 0))


def cam_that():
    def cam(*a, **k): raise AssertionError("gọi hàm thật (Popen / dylib) trong bài kiểm")
    subprocess.Popen = cam   # nếu code lỡ mở key stream / dylib thì lỗi to


class PhimGia:
    def nha_het(self): pass


def doc_lenh(thu):
    return [json.loads(l) for l in open(os.path.join(thu, "lenh.jsonl"), encoding="utf-8")]


def kiem_cu_phap():
    print("[1] cú pháp số trận (chay.so_tran_tap)")
    cay = runpy.run_path(os.path.join(GOC, "chay.py"), run_name="khong_chay")
    f = cay["so_tran_tap"]
    kt(f([], {}) == 5, "không cờ, không env -> 5")
    kt(f(["--mot"], {}) == 1, "--mot -> 1")
    kt(f(["--so", "3"], {}) == 3, "--so 3 -> 3")
    kt(f(["--so=0"], {}) == 0, "--so=0 -> 0 (liên tục)")
    kt(f([], {"SO_TRAN": "7"}) == 7, "SO_TRAN=7 -> 7")
    kt(f(["--so", "2"], {"SO_TRAN": "7"}) == 2, "--so thắng SO_TRAN")
    kt(f(["--mot", "--so", "3"], {"SO_TRAN": "7"}) == 1, "--mot thắng tất cả")
    for xau in (["--so"], ["--so", "x"], ["--so", "-1"]):
        try: f(xau, {}); kt(False, f"{xau} phải lỗi")
        except ValueError: kt(True, f"{xau} -> ValueError")


def kiem_chay_py():
    print("[2] chay.py tap -> tim.chay_tap(so_tran=...) (chay_tap giả)")
    goi = []
    cu = tim.chay_tap
    tim.chay_tap = lambda *a, **k: goi.append(k.get("so_tran"))
    try:
        for argv, mong in ((["tap", "111", "222"], 5), (["tap", "111", "222", "--mot"], 1), (["tap", "111", "222", "--so", "8"], 8), (["tap", "111", "222", "--so", "0"], 0)):
            os.environ.pop("SO_TRAN", None); sys.argv = ["chay.py"] + argv
            try: runpy.run_path(os.path.join(GOC, "chay.py"), run_name="__main__")
            except SystemExit: pass
            kt(goi and goi[-1] == mong, f"{' '.join(argv[3:]) or '(không cờ)'} -> so_tran={goi[-1] if goi else None} (mong {mong})")
        os.environ["SO_TRAN"] = "4"; sys.argv = ["chay.py", "tap", "1", "2"]
        try: runpy.run_path(os.path.join(GOC, "chay.py"), run_name="__main__")
        except SystemExit: pass
        kt(goi[-1] == 4, f"SO_TRAN=4 -> so_tran={goi[-1]}")
    finally:
        tim.chay_tap = cu; os.environ.pop("SO_TRAN", None)
    kt(tran.THONG_TIN_LO.get("so_tran") == 4, "chay.py ghi THONG_TIN_LO cho lenh.jsonl")


def kiem_lo(khung, tmp):
    print("[3] chay_tap thật (nick / phím giả, ảnh ghi): lô 5 trận")
    tran.GHI = os.path.join(tmp, "ghi"); tim.LOG_DIR = os.path.join(tmp, "log")
    tran.THONG_TIN_LO = {"lenh": "tap", "so_tran": 5}
    game = Game(khung)
    n_ne = []
    ne_that = tran.ne
    def ne_dem(x, ten, la_dh=True): n_ne.append(ten); return ne_that(x, ten, la_dh)
    tim.ne = ne_dem
    tim.Nguoi = lambda pid, ten: NickGia(game, pid, ten)
    tim.cap.Phim = PhimGia
    tim.Dung = lambda t: type("D", (), {"dung": lambda self: True})()
    tim.bat_tu_dong = lambda t: True
    phong.M.grab = lambda *a, **k: None
    tim.chay_tap(111, 222, "hlm36", "bluee", so_tran=5)   # phu = chủ (bấm F5) -> tên "hlm36" cho NickGia
    ten_n = sorted(set(n_ne))
    kt(len(n_ne) == 10, f"ne chạy {len(n_ne)} lần (2 nick x 5 trận = 10), không có trận 6")
    kt(ten_n == ["bluee_tap", "hlm36_tap"], f"tên nick {ten_n}")
    thus = sorted(glob.glob(os.path.join(tran.GHI, "*")))
    kt(len(thus) == 10, f"{len(thus)} thư mục trận")
    kt(all(os.path.exists(os.path.join(t, "lenh.jsonl")) for t in thus), "mỗi trận có lenh.jsonl")
    stt = {}
    for thu in thus:
        d = doc_lenh(thu); dau = d[0]; ten = dau["ten"]
        stt.setdefault(ten, []).append(dau["tran_stt"])
        kt(dau["loai"] == "dau" and dau["v"] == hs.PHIEN_BAN and dau["lo"].get("so_tran") == 5 and "wall0" in dau, f"{os.path.basename(thu)}: dòng đầu có bản {dau['v']}, lô, giờ đồng hồ")
    kt(all(v == [1, 2, 3, 4, 5] for v in stt.values()), f"stt trận mỗi nick 1..5: {stt}")
    kt(len(thus) == 10 and all(doc_lenh(t)[-1]["loai"] == "het" for t in thus), "mỗi file kết bằng dòng 'het'")
    return thus, game


def kiem_truong(thus, game):
    print("[4] lenh.jsonl: đủ trường, kể cả mất dấu / không chụp / ngoài trận; phím khớp phím fake nhận")
    thieu = set(); loai = {}; mat = 0; ly = {}; ky_h = ky_b = 0; sai_gio = 0
    for thu in thus:
        d = doc_lenh(thu)
        for r in d:
            loai[r["loai"]] = loai.get(r["loai"], 0) + 1
            if r["loai"] == "khung":
                for k in ("n", "t", "tc0", "tc1", "tb", "tg0", "tg1", "huong", "bam", "ky", "giu", "ly_do", "mat_dau", "viec", "muc", "v"):
                    if k not in r: thieu.add(k)
                if not (r["tc0"] <= r["tc1"] <= r["tb"] <= r["tg0"] <= r["tg1"]): sai_gio += 1
                if r["mat_dau"]: mat += 1
                if r["huong"] is None: ly[r["ly_do"]] = ly.get(r["ly_do"], 0) + 1
                elif r["ly_do"] is not None: sai_gio += 1000   # đang giữ hướng thì ly_do phải None
                ky_h += sum(1 for e in r["ky"] if e[3] == "h"); ky_b += sum(1 for e in r["ky"] if e[3] == "b")
            elif r["loai"] in ("anh_none", "ngoai_tran"):
                for k in ("n", "t", "tc0", "tc1", "ky", "giu"):
                    if k not in r: thieu.add(k + "@" + r["loai"])
    kt(not thieu, f"mọi trường có mặt (thiếu: {sorted(thieu) or 'không'})")
    kt(sai_gio == 0, f"thứ tự giờ tc0 <= tc1 <= tb <= tg0 <= tg1 ở mọi khung (sai {sai_gio})")
    kt(loai.get("anh_none", 0) >= 10 and loai.get("ngoai_tran", 0) >= 10 and loai.get("khung", 0) > 100, f"đủ loại vòng lặp: {loai}")
    kt(mat > 0, f"có khung mất dấu được ghi ({mat} khung, ly_do khi không giữ hướng: {ly})")
    kt(ky_h > 0, f"có sự kiện phím giữ hướng ({ky_h}) và bấm 1 lần ({ky_b})")
    # chuỗi (mã, 1/0) trong file == chuỗi fake nhận (cả 10 trận gộp theo nick)
    for ten in ("hlm36", "bluee"):
        gui = [(e[1], e[2]) for e in next(n for n in game.nick if n.ten == ten).su_kien if e[0] != "chuot" and e[1] != hs.F5]
        trong_file = []
        for thu in sorted(thus):
            d = doc_lenh(thu)
            if d[0]["ten"].startswith(ten):
                for r in d: trong_file += [(e[1], e[2]) for e in r.get("ky", [])]
        kt(gui == trong_file, f"{ten}: {len(gui)} phím fake nhận == {len(trong_file)} phím trong lenh.jsonl (đúng thứ tự)")
    # cuối trận mọi phím hướng đã nhả
    kt(all(doc_lenh(t)[-1]["giu"] == [] for t in thus), "cuối mỗi trận không còn phím giữ")
    kt(all("giu" not in vars(n) and "nha" not in vars(n) for n in game.nick), "giu / nha của nick được trả lại như cũ sau trận")
    # vài dòng mẫu
    t = thus[0]; d = doc_lenh(t)
    ca = [r for r in d if r["loai"] == "khung" and r["ky"]][:2]
    print("   mẫu dòng đầu:", json.dumps(d[0], ensure_ascii=False)[:230])
    for r in ca: print("   mẫu khung:", json.dumps(r, ensure_ascii=False)[:400])
    mat_r = [r for r in d if r["loai"] == "khung" and r["mat_dau"]][:1]
    for r in mat_r: print("   mẫu mất dấu:", json.dumps(r, ensure_ascii=False)[:400])


def kiem_tat(khung, tmp):
    print("[5] GHI_LENH=0 -> không ghi lenh.jsonl, nick vẫn chạy")
    os.environ["GHI_LENH"] = "0"
    try:
        g = Game(khung); n = NickGia(g, 1, "bluee"); n.idx = 0; n.o_tran = True
        tran.GHI = os.path.join(tmp, "ghi_tat")
        tran.ne(n, "bluee_tat", False)
    finally: os.environ.pop("GHI_LENH", None)
    thu = glob.glob(os.path.join(tmp, "ghi_tat", "*"))
    kt(len(thu) == 1 and not os.path.exists(os.path.join(thu[0], "lenh.jsonl")) and os.path.exists(os.path.join(thu[0], "quyet_dinh.txt")), "có quyet_dinh.txt, không có lenh.jsonl")
    kt(len(n.su_kien) > 0, f"não vẫn gửi phím fake ({len(n.su_kien)} sự kiện)")


def kiem_bam_mot_lan():
    print("[6] bấm 1 lần (bam_phim) + giữ hướng: giờ xuống / lên trong ky")
    with tempfile.TemporaryDirectory() as thu:
        n = NickGia(Game([]), 1, "bluee"); t_goc = time.perf_counter()
        gl = tran.GhiLenh(thu, n, "bluee_thu", False, t_goc)
        n.doi_phim(123); gl.bam_phim(7, 0.05); n.doi_phim(124); n.doi_phim(None)
        v = type("V", (), {"huong": None, "bam": [], "dong": [], "log": [], "png": False})()
        gl.khung("khung", 0.1, t_goc, t_goc, v, type("N", (), {})(), t_goc, t_goc); gl.dong()
        d = doc_lenh(thu); ky = d[1]["ky"]
        print("   ky:", ky)
        kt([(e[1], e[2], e[3]) for e in ky] == [(123, 1, "h"), (7, 1, "b"), (7, 0, "b"), (124, 1, "h"), (123, 0, "h"), (124, 0, "h")], "thứ tự: giữ 123, bấm 7 xuống / lên, đổi sang 124 (bấm mới trước, nhả cũ sau), nhả 124")
        kt(abs((ky[2][0] - ky[1][0]) - 0.05) < 0.03, f"bấm 1 lần giữ ~0,05 s (đo {ky[2][0] - ky[1][0]:.3f})")
        kt(d[1]["giu"] == [] and d[1]["ly_do"] == "mat_dau", "giu rỗng, ly_do mat_dau (v không có dòng JSON)")


if __name__ == "__main__":
    cam_that()
    tmp = tempfile.mkdtemp(prefix="kiem_nhip_lo_")
    try:
        kiem_cu_phap(); kiem_chay_py()
        khung = nap_khung()
        thus, game = kiem_lo(khung, tmp)
        kiem_truong(thus, game)
        kiem_tat(khung, tmp); kiem_bam_mot_lan()
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    print("\nKẾT QUẢ:", "TẤT CẢ ĐẠT" if not LOI else f"{len(LOI)} HỎNG: {LOI}")
    sys.exit(1 if LOI else 0)
