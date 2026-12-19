"""Bộ ghi trạng thái trận: luồng đọc bộ nhớ dày (mặc định ~500 lần/s) + ghi jsonl.gz chỉ những phần ĐỔI, kèm mọi phím đã gửi.

    g = BoGhi(pid, "ban_ghi/ten.jsonl.gz"); g.s = trạng thái mới nhất (dict của doc_game.DocGame.doc)
    g.cho(lambda s: ..., 1.0)      # chờ điều kiện trên trạng thái mới; trả s hoặc None khi hết giờ
    g.su_kien("ten", a=1)          # ghi chú vào bản ghi;  g.phim(t, ma, xuong) truyền vào Phim(ghi=...)
    g.dong()
    for s, ev in doc_ban_ghi(f): ...   # phát lại: s = trạng thái đầy đủ sau dòng đó (nguoi = list dict), ev = dòng phím / ghi chú hoặc None

Mỗi dòng: {"t": giờ máy, "gio": giây trận, + khoá nào đổi trong nguoi / bong / tia / do / soi / luoi / con}
Byte thô (từ 18/12/2026 22:1x, khoá riêng, hex, chỉ phần tử MỚI / ĐỔI; trường đồng hồ trong BO_QUA không tính là đổi):
  "tho_nguoi" {chỉ số: hex}, "tho_bong" {id: hex}, "tho_tia" / "tho_do" {"c,r,...": hex}, "tho_bay" [hex] (bẫy), "tho_khoi" {chỉ số: hex} (0x7bb650),
  "ten_khoi" [tên] (0x7bb620), "goi" giờ game lúc nhận gói server gần nhất. Giải: struct.unpack_from("<i", bytes.fromhex(h), off).
Ô nhớ thêm (18/12/2026 22:2x, KHOA_MOI, nghĩa xem đầu doc_game.py, kiểm bằng kiem_o_moi.py): "huong_nhan", "gio_sv", "tre_mang", "so_nhot", "bong_cho", "mon_nhat",
  "het_dem", "sua_vt", "hieu_ung": ghi cả giá trị mỗi khi đổi. Bản ghi cũ không có các khoá này (doc_ban_ghi trả None).
hoặc {"t", "phim": [ma, 1|0]} hoặc {"t", "sk": tên, ...}. nguoi ghi mảng theo TRUONG.
"""
import gzip, json, struct, threading, time
from doc_game import DocGame

TRUONG = ("minh", "ten", "ma", "huong", "thu", "x", "y", "x2", "y2", "di", "nhot", "song", "guc", "bat_tu", "khien", "bong", "suc", "toc", "hu", "toi_da", "radar", "khien_ms", "nguyen", "id")
KHOA = ("nguoi", "bong", "tia", "do", "soi", "luoi", "con", "xong", "man", "soi_con", "tui")
KHOA_MOI = ("huong_nhan", "gio_sv", "tre_mang", "so_nhot", "bong_cho", "mon_nhat", "het_dem", "sua_vt", "hieu_ung")      # không gộp vào KHOA: khoá cũ giữ nguyên thứ tự

# byte không tính là "đổi" (đồng hồ, toạ độ đã ghi ở khoá cũ): [(từ, tới))
BO_QUA = {"nguoi": [(0x78, 0x88), (0x90, 0x9c), (0xd8, 0xe0)], "bong": [(0x0c, 0x14), (0x2c, 0x30)], "tia": [(0x08, 0x0c)], "do": [(0x0c, 0x18)]}
KHOA_THO = {"bong": lambda e: str(struct.unpack_from("<i", e, 0x48)[0]), "tia": lambda e: "%d,%d,%d,%d" % (struct.unpack_from("<2i", e, 0) + struct.unpack_from("<2i", e, 12)),
            "do": lambda e: "%d,%d,%d" % struct.unpack_from("<3i", e, 0)}


class LocTho:
    """chọn phần tử thô cần ghi. Chữ (4 byte) nào đổi > 12 lần / 2 s ở một loại thì coi là đồng hồ, tự bỏ (trả tên để ghi chú)."""
    def __init__(self): self.cu = {}; self.dem = {}; self.t = 0; self.bo = {k: set(w for a, b in v for w in range(a, b, 4)) for k, v in BO_QUA.items()}; self.moi_bo = []

    def loc(self, k, ds, t):
        ra = {}; cu = self.cu.get(k, {}); moi = {}; bo = self.bo.setdefault(k, set()); kh = KHOA_THO.get(k)
        if t - self.t > 2: self.t = t; self.dem.clear()
        for i, e in enumerate(ds):
            key = kh(e) if kh else str(i); c = cu.get(key); moi[key] = e
            if c == e: continue
            if c is not None:
                doi = [w for w in range(0, len(e), 4) if w not in bo and c[w:w + 4] != e[w:w + 4]]
                if not doi: continue
                for w in doi:
                    n = self.dem[k, w] = self.dem.get((k, w), 0) + 1
                    if n > 12 * max(1, len(ds) if not kh else 1): bo.add(w); self.moi_bo.append(f"{k}+{w:#x}")
            ra[key] = e.hex()
        self.cu[k] = moi; return ra


def _gon(k, v):
    if k == "nguoi": return [[round(n[f], 2) if isinstance(n[f], float) else n[f] for f in TRUONG] for n in v]
    if k == "tia": return [(c, r, round(g, 3), l, h) for c, r, g, l, h in v]
    if k == "bong": return [b[:7] + (round(b[7], 1), round(b[8], 1)) if b[4] else b[:7] for b in v]
    if k == "soi_con": return v > 0
    return v


class BoGhi:
    def __init__(self, pid, file=None, nghi=0.0015, moi=None):
        self.doc, self.nghi, self.moi = DocGame(pid), nghi, moi        # moi(s): gọi trong luồng đọc mỗi trạng thái mới (nhớ giờ bóng)
        self.f = gzip.open(file, "wt", compresslevel=5) if file else None
        self.s = None; self.doc_o, self.kieu_bong = [], {}; self.chay = True; self.so = self.hong = 0; self.loi = None
        self.cv = threading.Condition(); self.khoa = threading.Lock()
        self.th = threading.Thread(target=self._vong, daemon=True); self.th.start()

    def _viet(self, d):
        if self.f:
            with self.khoa: self.f.write(json.dumps(d, ensure_ascii=False, separators=(",", ":")) + "\n")

    def _vong(self):
        cu = {}; tui, t_tui = {}, 0; loc = LocTho(); t_khoi = 0; n_ten = None; self.ten_khoi = []; self.khoi = []
        try:
            while self.chay:
                s = self.doc.doc()
                if s is None: self.hong += 1; continue
                self.so += 1
                if s["t"] - t_tui > 0.3:      # món còn lại: đọc thưa; đọc trúng lúc game đang sửa map thì giữ số cũ
                    try: tui = self.doc.tui()
                    except (struct.error, TypeError, UnicodeDecodeError): pass
                    if s["man"] == 4 and not self.doc_o:      # 1 lần mỗi trận: món từng ô + kiểu bóng từng người
                        try: self.doc_o, self.kieu_bong = self.doc.o_do(), self.doc.kieu_bong()
                        except (struct.error, TypeError, UnicodeDecodeError): pass
                    t_tui = s["t"]
                s["tui"] = tui
                if s["luoi"] is None: s["luoi"] = cu.get("_luoi")
                else: cu["_luoi"] = s["luoi"]
                d = {"t": round(s["t"], 5), "gio": round(s["gio"], 3)}
                for k in KHOA:
                    v = _gon(k, s[k])
                    if k not in cu or cu[k] != v: d[k] = v; cu[k] = v
                if self.f:
                    for k in ("nguoi", "bong", "tia", "do"):
                        v = loc.loc(k, s["tho"][k], s["t"])
                        if v: d["tho_" + k] = v
                    v = [e.hex() for e in s["tho"]["bay"]]
                    if cu.get("_bay", []) != v: d["tho_bay"] = cu["_bay"] = v
                    if cu.get("_goi") != s["goi"]: d["goi"] = cu["_goi"] = s["goi"]
                    for k in KHOA_MOI:
                        v = s[k] if k not in ("gio_sv", "tre_mang") or s[k] is None else round(s[k], 5)
                        if k not in cu or cu[k] != v: d[k] = v; cu[k] = v
                    if s["man"] == 4 and s["t"] - t_khoi > 0.1:
                        t_khoi = s["t"]
                        try:
                            n, self.khoi = self.doc.khoi_tho(); v = loc.loc("khoi", self.khoi, s["t"])
                            if v: d["tho_khoi"] = v
                            if n != n_ten or s["gio"] < cu.get("_gio", 0): self.ten_khoi = d["ten_khoi"] = self.doc.ten_khoi(); n_ten = n
                        except (struct.error, TypeError, UnicodeDecodeError): pass
                        cu["_gio"] = s["gio"]
                    if loc.moi_bo: self._viet({"t": d["t"], "sk": "bo_dong_ho", "o": loc.moi_bo}); loc.moi_bo = []
                if len(d) > 2: self._viet(d)
                if self.moi: self.moi(s)
                with self.cv: self.s = s; self.cv.notify_all()
                time.sleep(self.nghi)
        except Exception as e: self.loi = e; self.chay = False
        finally:
            with self.cv: self.cv.notify_all()

    def cho(self, dk, gioi_han):
        het = time.perf_counter() + gioi_han
        with self.cv:
            while self.chay:
                if self.s is not None and dk(self.s): return self.s
                con = het - time.perf_counter()
                if con <= 0: return None
                self.cv.wait(con)
        raise RuntimeError(f"bộ ghi dừng: {self.loi}")

    def phim(self, t, ma, xuong): self._viet({"t": round(t, 5), "phim": [ma, xuong]})
    def su_kien(self, ten, **kw): self._viet({"t": round(time.perf_counter(), 5), "sk": ten, **kw})

    def dong(self):
        self.chay = False; self.th.join(3); self.doc.dong()
        if self.f: self.f.close()


def doc_ban_ghi(file):
    s = {k: None for k in KHOA + KHOA_MOI}
    with gzip.open(file, "rt") as f:
        while True:
            try: l = f.readline()
            except EOFError: return        # file bị cắt giữa chừng (tiến trình chết)
            if not l: return
            d = json.loads(l)
            if "phim" in d or "sk" in d: yield s, d; continue
            if "nguoi" in d: d["nguoi"] = [dict(zip(TRUONG, n)) for n in d["nguoi"]]
            s = {**s, **d}; yield s, None
