"""BỘ KIỂM điều phối của tim_boss.py bằng nick giả (không đụng game, không mở nick.py, ghi vào thư mục tạm).   python kiem_tim.py"""
import argparse, os, queue, sys, tempfile, threading, time, types
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
import tim_boss as T
HONG = []; TM = tempfile.mkdtemp(); T.NHAT_KY, T.DUNG, T.BO_NICK, T.GHI, T.BO_DH, T.CHUP = (os.path.join(TM, x) for x in ("nhat_ky", "DUNG", "BO_NICK", "ghi", "BO_DH", "CHUP")); LOG = []; T.log = lambda *a: LOG.append(" ".join(map(str, a)))
T.ruong_anh = lambda *a: None; T.subprocess = types.SimpleNamespace(Popen=lambda *a, **k: types.SimpleNamespace(terminate=lambda: None, wait=lambda: None)); NGU = time.sleep; T.time = types.SimpleNamespace(**{**{k: getattr(time, k) for k in ("time", "strftime", "perf_counter")}, "sleep": lambda s: NGU(min(s, .002))})
def xem(ten, dung, *them): print(("ĐÚNG " if dung else "HỎNG ") + ten, *(() if dung else them)); HONG.append(ten) if not dung else None


class May:
    ds = []; kich = None                                     # kich(nick, lệnh, lần thứ mấy) -> dict đè lên câu trả lời | "chet" | None
    def __init__(self, pid, ten, log=print, nhom=()):
        self.pid, self.ten, self.nhom, self.tin, self.lenh, self.q, self.chet, self.dem = pid, ten, list(nhom), [], [], queue.Queue(), False, {}; self.p = types.SimpleNamespace(poll=lambda: 1 if self.chet else None, stdin=types.SimpleNamespace(write=lambda x: None, flush=lambda: None)); May.ds.append(self)
    def gui(self, lenh, **k):
        self.lenh.append((lenh, k)); self.dem[lenh] = self.dem.get(lenh, 0) + 1; x = May.kich and May.kich(self, lenh, self.dem[lenh]); NGU(.0005)
        if x == "chet" or self.chet: self.chet = True; self.q.put({"ok": False, "ly_do": "tiến trình nick đã chết"}); return
        if lenh == "nhom": self.nhom = list(k["ds"])
        r = {"ok": True, "man": 2, "ms": [1, 1], "mang": {"ho": 0, "ho_max": 0, "tre": .05}}; boss = self.dem.get("nhan", 0) % 2 == 0
        if lenh == "tao_phong": r["ma"] = "Đ1"
        if lenh == "nhan": r.update(ban="boss" if boss else "thuong", ly_do="", chu={"ma_map": "DarkKnight01"}, nguoi=[])
        if lenh == "mau_doi": r.update(doi=k["o"], dung=True, bam=0)
        if lenh == "o_lai": r.update(ban="thuong", ly_do="đủ giờ", o=k["giay"]); GIAY.append(k["giay"])
        if lenh == "choi": r.update(ly_do="hết trận", bo_do=False, guc=None, boss_chet=True, tui_guc={"roi": 3, "an": {t: 1 for t in self.nhom}, "tu_choi": {}, "con": 0})
        self.q.put({**r, **(x or {})})
    def nhan(self, han=60):
        try: return self.q.get(timeout=min(han, 2))
        except queue.Empty: return {"ok": False, "ly_do": f"quá {han} s không trả lời"}
    def goi(self, lenh, han=60, **k): self.gui(lenh, **k); return self.nhan(han)
    def dong(self): self.lenh.append(("DONG", {}))


T.May = May; GIAY = []
def lo(phu, kich=None, boss=2, so=30, o_lai=None, mau=()):
    May.ds = []; May.kich = kich; LOG.clear(); ar = argparse.Namespace(chu=1, ten_chu="MxD", khach=[(k + 2, t) for k, t in enumerate(phu)], so=so, boss=boss, dh=0, tran=0, dung_guc=0, dung_truot=4, nao="nao_boss", ab="", giu=False, o_lai=o_lai, vao_danh=[30, 20], vang_cho="phu", giu_sam=["xHyo"], danh_chinh=["xyztt"], sam_tre={"xyztt": 15.0}, mau_doi=list(mau), dung_khi_mo_cua_so=False); T.main(ar); return next(x for x in LOG if "DỪNG" in x)


ten = lambda m: [x for x, _ in m.lenh]
VONG = ["mo", "ve_sanh"]; CHU = VONG + ["tao_phong", "cho_du", "f5", "nhan"]; KH = VONG + ["mo_ma", "vao_ma", "san_sang", "nhan"]
for phu in (["xyztt"], ["xyztt", "xHyo"], ["xyztt", "xHyo", "bb"]):
    d = lo(phu, boss=1); a, *B = May.ds; duoi = (["thoat", "dong"], ["dong_hop", "choi", "tt", "dong", "DONG"])
    xem(f"{len(phu)} nick phụ: 1 bàn thường + 1 boss, đúng thứ tự lệnh", "đủ 1 trận" in d and ten(a) == CHU + duoi[0] + CHU + duoi[1] and all(ten(b) == KH + duoi[0] + KH + duoi[1] for b in B) and len(B) == len(phu), d, ten(a), [ten(b) for b in B])
    xem("  báo rương đủ mọi nick", any("túi theo vị trí" in x and all(f"{t} 1" in x for t in phu) for x in LOG), LOG)
d = lo(["xyztt", "xHyo"], boss=1, o_lai=T.khoang('5-10')); xem("--o-lai 5-10: bàn thường đứng lại 5-10 s rồi thoát, boss thì chơi ngay", all(ten(m).count("o_lai") == 1 and ten(m).index("o_lai") < ten(m).index("thoat") for m in May.ds) and len(set(GIAY)) == 1 and 5 <= GIAY[0] <= 10, GIAY, ten(May.ds[0]))
d = lo(["xyztt"], lambda m, l, n: {"ban": "boss"} if l == "o_lai" and m.ten == "MxD" and n == 1 else None, boss=1, o_lai=T.khoang('5-10')); xem("  boss hiện trễ trong lúc đứng: ở lại đánh", "đủ 1 trận" in d and "thoat" not in ten(May.ds[0]), d)
d = lo(["xyztt", "xHyo"], boss=1, mau=(0, 5, 1)); L = [[k["o"] for x, k in m.lenh if x == "mau_doi"] for m in May.ds]; xem("màu đội: 3 nick 3 màu, chọn trước khi sẵn sàng", L == [[0, 0], [5, 5], [1, 1]] and all(ten(m).index("mau_doi") < ten(m).index("san_sang") for m in May.ds[1:]), L)
L = [[k.get("vao") for x, k in m.lenh if x == "choi"] for m in May.ds]; xem("còn 30 / 20 s: nick phụ 1 rồi nick phụ 2 vào đánh, nick đánh không đổi", L == [[None], [30], [20]], L)
open(T.BO_DH, "w").close(); d = lo(["xyztt", "xHyo"], so=6); xem("BO_DARK_HERO: gặp Dark Hero thì mọi nick thoát ngay, không đánh, lô chạy tiếp", "đủ số lần vào" in d and all("choi" not in ten(m) and ten(m).count("thoat") == 6 for m in May.ds) and sum("BỎ DARK HERO" in x for x in LOG) == 3, d, [ten(m) for m in May.ds])
d = lo(["xyztt", "xHyo"], lambda m, l, n: {"chu": {"ma_map": "FighterOfLegend04"}} if l == "nhan" else None, boss=1); xem("  Super Fighter thì vẫn đánh", "đủ 1 trận" in d and all(ten(m).count("choi") == 1 for m in May.ds), d)
os.remove(T.BO_DH); d = lo(["xyztt", "xHyo"], boss=1); xem("  xoá file: đánh Dark Hero lại", "đủ 1 trận" in d and all(ten(m).count("choi") == 1 for m in May.ds), d)
d = lo(["xyztt", "xHyo"], boss=1); L = [[k.get("giu_sam") for x, k in m.lenh if x == "choi"] for m in May.ds]; xem("--giu-sam: chỉ đúng nick phụ được ghi tên giữ Sâm", L == [[None], [False], [True]], L)
L = [[k.get("danh_chinh") for x, k in m.lenh if x == "choi"] for m in May.ds]; xem("--danh-chinh: chỉ đúng nick được ghi tên đánh chính", L == [[None], [True], [False]], L)
L = [[k.get("sam_tre") for x, k in m.lenh if x == "choi"] for m in May.ds]; xem("--sam-tre: đúng nick, đúng giây", L == [[None], [15.0], [0.0]], L)
POP = []; cu_pop = T.subprocess.Popen; T.subprocess.Popen = lambda *a, **k: POP.append(str(a)) or cu_pop()
d = lo(["xyztt"], boss=1); L1 = [k.get("anh") for x, k in May.ds[0].lenh if x == "choi"]; n1 = sum("chup_anh" in x for x in POP); open(T.CHUP, "w").close(); d = lo(["xyztt"], boss=1); L2 = [k.get("anh") for x, k in May.ds[0].lenh if x == "choi"]; n2 = sum("chup_anh" in x for x in POP) - n1; os.remove(T.CHUP); T.subprocess.Popen = cu_pop
xem("CHUP_ANH: mặc định không chụp, có file thì chụp", (L1, n1, n2) == ([None], 0, 1) and str(L2[0]).endswith("_anh"), L1, n1, L2, n2)
xem("khoảng giây đứng lại", (T.khoang("5-10"), T.khoang("10"), T.khoang("0")) == ((5, 10), (10, 10), None))
h = lambda m, l, n: {"ok": False, "ly_do": "hỏng thử"} if m.ten == "xHyo" and l == "vao_ma" else None
d = lo(["xyztt", "xHyo"], h); xem("xHyo hỏng 3 vòng liền: bỏ ra, lô chạy tiếp 2 nick", "đủ 2 trận" in d and any("BỎ RA nick phụ xHyo" in x for x in LOG) and May.ds[0].nhom == ["MxD", "xyztt"] and May.ds[1].nhom == ["MxD", "xyztt"] and ten(May.ds[2])[-1] == "DONG", d, LOG[-5:])
d = lo(["xyztt"], lambda m, l, n: {"ok": False} if m.ten == "xyztt" and l == "vao_ma" else None); xem("chỉ 1 nick phụ mà hỏng: 5 lần liền thì dừng (như cũ)", "hỏng 5 lần liền" in d, d)
d = lo(["xyztt", "xHyo"], lambda m, l, n: "chet" if m.ten == "xHyo" and l == "ve_sanh" and n == 2 else None); xem("tiến trình xHyo chết: bỏ ra ngay, chạy tiếp", "đủ 2 trận" in d and sum("HỎNG" in x for x in LOG) == 1, d, LOG[-6:])
d = lo(["xyztt", "xHyo"], lambda m, l, n: "chet" if m.ten == "MxD" and l == "ve_sanh" and n == 2 else None); xem("tiến trình nick đánh chết: dừng lô", "tiến trình nick chết" in d, d)
d = lo(["xyztt", "xHyo"], lambda m, l, n: {"bo_do": True} if m.ten == "xHyo" and l == "choi" else None); xem("xHyo rời trận giữa chừng: để riêng, lô chạy tiếp", "đủ 2 trận" in d and sum("BỎ RA" in x for x in LOG) == 1, d, LOG[-6:])
d = lo(["xyztt", "xHyo"], lambda m, l, n: {"bo_do": True} if m.ten == "MxD" and l == "choi" else None); xem("nick đánh rời trận giữa chừng: dừng (như cũ)", "rời trận giữa chừng" in d, d)
d = lo(["xyztt"], lambda m, l, n: {"bo_do": True} if m.ten == "xyztt" and l == "choi" else None); xem("2 nick, nick phụ rời trận: dừng (như cũ)", "rời trận giữa chừng" in d, d)
def bo(m, l, n):
    if m.ten == "MxD" and l == "mo" and n == 2: open(T.BO_NICK, "w").write("xHyo\n")
    if m.ten == "MxD" and l == "mo" and n == 5: os.remove(T.BO_NICK)
d = lo(["xyztt", "xHyo"], bo, boss=4); xem("BO_NICK giữa lô: bỏ xHyo ra rồi thêm lại", "đủ 4 trận" in d and len([m for m in May.ds if m.ten == "xHyo"]) == 2 and May.ds[0].nhom == ["MxD", "xyztt", "xHyo"], d, [x for x in LOG if "nick phụ" in x or "nhóm" in x])
from vung_boss import nhan_ban
def ban(*ng, ma="", nhan=""): return nhan_ban({"nguoi": [{"ten": t, "ma": m} for t, m in ng]}, {"tinh": {k: b"\0" * 16 for k in ("boss", "ncap", "seal", "vng", "phan")}, "vec": {"mobs": [], "quai": []}, "chu": {"mode": "FFA", "nhan_map": nhan, "ma_map": ma}}, ("MxD", "xyztt", "xHyo"))[0]
TA = (("MxD", "C28"), ("xyztt", "C26"), ("xHyo", "C30")); k = [ban(*TA), ban(*TA, ("la", "C01")), ban(*TA, (None, "N18")), ban(*TA, ("Dark Hero", "N07")), ban(*TA, ("la", "C01"), ma="DarkKnight01", nhan="Dark Hero"), ban(*TA[:2])]
xem("nhận bàn: thường / người lạ lọt vào thì ra / boss thì ở / thiếu nick mình thì chưa rõ", k == ["thuong", "thuong", "boss", "boss", "boss", "chua_ro"], k)
open(T.BO_NICK, "w").write("xyztt\nxHyo\n"); d = lo(["xyztt", "xHyo"]); xem("BO_NICK ghi hết: vẫn giữ 1 nick phụ", "đủ 2 trận" in d and len(May.ds) == 2, d); os.remove(T.BO_NICK)
print(f"{'HỎNG ' + str(len(HONG)) if HONG else 'TẤT CẢ ĐÚNG'}"); sys.exit(bool(HONG))
