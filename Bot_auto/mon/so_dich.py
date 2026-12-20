"""SỔ ĐỊCH: mỗi người trong trận một cuốn sổ (pet, đồ cứu, đồ đánh / chạy, chỉ số, đồng hồ, phản xạ). CHỈ ĐỌC VÀ GHI: không đọc game, không bấm, không đổi cách đánh.

    sd = SoDich(che_do="may")                  # "may" | "rank"; pet={id: "Pet051"} nếu đọc được map pet 0x7bd040; toi_da_rieng={tên hoặc id: {"kim": 2, ...}}
    sk = sd.nhip(s)                            # MỖI NHỊP. s = dict của DocGame.doc() (lúc chơi thật: nguon.s) hoặc của phat_lai(file). Trả list sự kiện mới [(tên, id, {...})]
    x = sd.xem(id)                             # sổ 1 người: {"do_cuu": {"kim": {"da", "con", "con_toi_da", "chac"}, ...}, "het_kim", "het_han", "dong_ho": {...}, ...}
    print(sd.bang())                           # bảng chữ cho người đọc
    HoSo().cong_tran(sd, "20261220_060434")    # cộng mẫu phản xạ / thói quen của từng đối thủ vào nao_pro/ho_so/<che_do>_<loai>_<id>.json (gọi 1 lần lúc hết trận)
    for s, ev in phat_lai(file): ...           # phát lại bản ghi do_dac/ghi.py thành đúng dạng s ở trên (có "tho"); ev = dòng phím / sự kiện hoặc None

Độ chắc từng mục: doc_thang (có ô nhớ ghi thẳng) / dem_duoc (đếm bằng dấu để lại) / gia_dinh (không đọc được: coi như họ CÒN ĐỦ) / khong_doc_duoc.
Dấu dùng để đếm, cái nào đã kiểm, cái nào chưa: tai_lieu/ban_giao/so_dich.md. Thông số: thong_so_so_dich.json cạnh file này. Kiểm: kiem_so_dich.py.
Vị trí: người khác lấy x2, y2 (server), mình lấy x, y (SO_DO mục 2). Ô = hàng * 15 + cột. Giờ = s["t"] (giây máy); trễ phản xạ đo theo s["goi"] (ms, giờ gói server).
"""
import gzip, heapq, json, os, re, struct, time, unicodedata, zlib

D = os.path.dirname(os.path.abspath(__file__))
TS = json.load(open(os.path.join(D, "thong_so_so_dich.json"), encoding="utf-8"))
COT, HANG, INF = 15, 13, 1e9
DOC_THANG, DEM_DUOC, GIA_DINH, KHONG_DOC = "doc_thang", "dem_duoc", "gia_dinh", "khong_doc_duoc"
VEC = ((0, 0), (-1, 0), (0, -1), (1, 0), (0, 1))                       # hướng đi: 0 đứng, 1 trái, 2 lên, 3 phải, 4 xuống
MAT = {"Left": 1, "Up": 2, "Right": 3, "Down": 4}                      # trường "huong" (mặt đang quay)
LE_THOAT = (0, -5, 9, -5, -14)                                         # px tính từ mép ô tia thì thân hết dính (hộp 32 x 15 ở y + 4, ngưỡng 316 px²; TOAN_BO mục 8)
DO_CUU = ("kim", "khien", "khien_doi", "khien_tu_dong")
DO_DANH = ("lo_xo", "dinh", "phi_tieu", "bong_dk", "bay_chuot", "keo", "vo_chuoi", "tang_hinh", "khoan", "sam", "radar")
# mức chắc của con số ĐÃ DÙNG (dấu gì: xem so_dich.md)
CHAC_DA = {"kim": DEM_DUOC, "khien": DEM_DUOC, "khien_doi": DEM_DUOC, "khien_tu_dong": DEM_DUOC, "lo_xo": DEM_DUOC, "dinh": DOC_THANG, "phi_tieu": KHONG_DOC, "bong_dk": DEM_DUOC,
           "bay_chuot": DOC_THANG, "keo": DOC_THANG, "vo_chuoi": DOC_THANG, "tang_hinh": DEM_DUOC, "khoan": DEM_DUOC, "sam": DOC_THANG, "radar": DOC_THANG}
TEN_MON = {"kim": "Kim", "khien": "Khiên", "khien_doi": "Khiên đội", "khien_tu_dong": "Khiên tự động", "lo_xo": "Lò xo", "dinh": "Đinh", "phi_tieu": "Phi tiêu", "bong_dk": "Bóng điều khiển",
           "bay_chuot": "Bẫy chuột", "keo": "Keo", "vo_chuoi": "Vỏ chuối", "tang_hinh": "Bóng tàng hình", "khoan": "Khoan", "sam": "Sâm", "radar": "Radar"}
TRUONG = ("minh", "ten", "ma", "huong", "thu", "x", "y", "x2", "y2", "di", "nhot", "song", "guc", "bat_tu", "khien", "bong", "suc", "toc", "hu", "toi_da", "radar", "khien_ms", "nguyen", "id")   # khớp do_dac/ghi.py
_2F, _I = struct.Struct("<2f"), struct.Struct("<i")


def chuoi(b, o):
    """std::string ngắn libc++ (byte 23 = độ dài); chuỗi dài nằm ở heap -> None"""
    n = b[o + 23]
    return None if n & 0x80 else b[o:o + n].decode("utf-8", "replace")


def chong(x, y, tia):
    """px² hộp thân [x - 16, x + 16] x [y + 4, y + 19] chồng lên các ô đang có tia (mỗi ô tính 1 lần); game coi >= 316 là dính"""
    a = 0.0; x0 = x - 16; x1 = x + 16; y0 = y + 4; y1 = y + 19; roi = set()
    for z in tia:
        if z[2] <= 0: continue
        cx = z[0] * 40; w = (x1 if x1 < cx + 40 else cx + 40) - (x0 if x0 > cx else cx)
        if w <= 0: continue
        cy = z[1] * 40; h = (y1 if y1 < cy + 40 else cy + 40) - (y0 if y0 > cy else cy)
        if h <= 0 or (z[0], z[1]) in roi: continue
        roi.add((z[0], z[1])); a += w * h
    return a


def chu_thap(luoi, c, r, tam):
    """tập ô tia của 1 quả ở (c, r) tầm `tam`: tường / thùng chặn (tia không phủ ô thùng), bom và đồ không chặn. luoi None: coi như trống"""
    ra = [r * COT + c]
    for dc, dr in VEC[1:]:
        cc, rr = c, r
        for _ in range(tam):
            cc += dc; rr += dr
            if not (0 <= cc < COT and 0 <= rr < HANG) or (luoi is not None and luoi[rr * COT + cc] != "0"): break
            ra.append(rr * COT + cc)
    return frozenset(ra)


def ra_khoi(px, py, hd, v, vung, luoi, o_bom):
    """giây để thân ra hẳn khỏi vùng `vung` nếu cứ đi thẳng hướng hd với tốc v px/s. Đang ngoài vùng: 0. Đứng yên, hoặc bị chặn trước khi ra: INF"""
    c = int(px // 40); r = int(py // 40)
    if r * COT + c not in vung: return 0.0
    if not hd or v <= 0: return INF
    dc, dr = VEC[hd]; cc, rr = c, r
    while True:
        cc += dc; rr += dr
        if not (0 <= cc < COT and 0 <= rr < HANG): return INF
        o = rr * COT + cc
        if (luoi is not None and luoi[o] != "0") or o in o_bom: return INF
        if o not in vung: break
    q = (cc * 40 - px if dc > 0 else px - (cc + 1) * 40) if dc else (rr * 40 - py if dr > 0 else py - (rr + 1) * 40)
    return max(q + LE_THOAT[hd], 0.0) / v


def _byte(h):
    try: return bytes.fromhex(h)
    except (ValueError, TypeError): return b""


def _o_them_theo_gio(file):
    """Luồng ghi có thể đến sau nhiều nhịp. Lập chỉ mục nhỏ trước khi phát."""
    them = []
    try:
        with gzip.open(file, "rb") as f:
            for l in f:
                if b'"o_them"' not in l or b'"t_mau"' not in l: continue
                d = json.loads(l)
                if d.get("sk") == "o_them" and "t_mau" in d:
                    # t của file có thể tính từ khi bắt đầu ghi trong khi
                    # t_mau và t_gui là hai số perf_counter chưa trừ gốc.
                    if d["t_mau"] > d["t"] + TS["ghi"]["sai_so_gio"] and "t_gui" in d:
                        d["t_mau"] = d["t"] - (d["t_gui"] - d["t_mau"])
                        d["quy_gio"] = True
                    them.append(d)
    except (EOFError, OSError, ValueError, zlib.error) as e:
        raise ValueError(f"Bản ghi cụt hoặc hỏng {file}") from e
    return iter(sorted(them, key=lambda d: d["t_mau"]))


def phat_lai(file):
    """bản ghi do_dac/ghi.py -> (s, ev) từng dòng. s cùng dạng DocGame.doc(): nguoi = list dict, có s["tho"] = {"nguoi": [bytes], "bong": [bytes | None] xếp theo s["bong"], "bay": [bytes]}"""
    s = {k: None for k in ("nguoi", "bong", "tia", "do", "soi", "luoi", "con", "xong", "man", "soi_con", "tui", "huong_nhan", "gio_sv", "tre_mang", "so_nhot", "bong_cho", "mon_nhat", "het_dem", "sua_vt", "hieu_ung", "goi")}
    tn = []; tb = {}; bay = []; tbl = []; phat = []
    truong = ("pet", "thoat", "thoat_vt", "khien_doi", "phi_tieu")
    them = _o_them_theo_gio(file)
    doi_gio = next(them, None)
    with gzip.open(file, "rt") as f:
        while True:
            try: l = f.readline()
            except (EOFError, OSError, UnicodeError, zlib.error) as e:
                raise ValueError(f"Bản ghi cụt hoặc hỏng {file}") from e
            if not l: return
            try: d = json.loads(l)
            except ValueError as e: raise ValueError(f"Dòng JSON cụt trong {file}") from e
            if d.get("sk") == "o_them" and "t_mau" not in d:
                if "phi_tieu" in d: phat.append((d["t"], d["phi_tieu"]))
                s = {**s, **{k: d[k] for k in truong if k in d}}
            if "phim" in d or "sk" in d: yield s, d; continue
            while doi_gio is not None:
                sai_so = TS["ghi"]["sai_so_gui" if doi_gio.get("quy_gio") else "sai_so_gio"]
                if doi_gio["t_mau"] > d["t"] + sai_so: break
                if "phi_tieu" in doi_gio: phat.append((doi_gio["t_mau"], doi_gio["phi_tieu"]))
                s = {**s, **{k: doi_gio[k] for k in truong if k in doi_gio}}
                doi_gio = next(them, None)
            doi = False
            if "nguoi" in d:
                d["nguoi"] = [dict(zip(TRUONG, n)) for n in d["nguoi"]]
                if len(d["nguoi"]) != len(tn): tn = (tn + [None] * 16)[:len(d["nguoi"])]; doi = True
            v = d.pop("tho_nguoi", None)
            if v:
                tn = list(tn)
                for i, h in v.items():
                    i = int(i)
                    if 0 <= i < len(tn): tn[i] = _byte(h)
                doi = True
            v = d.pop("tho_bong", None)
            if v:
                for i, h in v.items(): tb[int(i)] = _byte(h)
            if v or "bong" in d:
                tbl = [tb.get(b[0]) for b in (d.get("bong") if "bong" in d else s["bong"]) or ()]; doi = True
                if len(tb) > 400: tb = {b[0]: tb[b[0]] for b in (d.get("bong") if "bong" in d else s["bong"]) or () if b[0] in tb}
            v = d.pop("tho_bay", None)
            if v is not None: bay = [_byte(h) for h in v]; doi = True
            s = {**s, **d}
            if doi or "tho" not in s: s["tho"] = {"nguoi": tn, "bong": tbl, "bay": bay}
            if phat:
                yield {**s, "phat_tieu": phat}, None
                phat = []
            else: yield s, None


class So:
    """sổ của 1 người. Phần 'c_' là trạng thái nhịp trước (để bắt sườn lên / xuống)"""
    __slots__ = ("id", "ten", "ma", "minh", "may", "doi", "td", "c_nhot", "c_khien", "c_kms", "c_bat_tu", "c_song", "c_toi_da", "c_thu", "c_nguyen", "c_radar", "c_mat", "tho",
                 "x2", "y2", "px", "py", "o", "hd", "goi_di", "goi_cu", "toc", "suc", "bong", "thu", "da", "nhat", "nghi", "lan_nhot", "nhot_game", "pet_da", "ban_cuu", "khac", "chet",
                 "t_nhot", "px_nhot", "t_thoat", "luot", "du_mau", "lan_cu", "t_bat_tu", "bt_dai", "het", "kh_loai", "dem_bst", "bom_song", "bom_max", "tam_moc", "nuoc", "ultra",
                 "nhay_tg", "khoan", "sam", "keo", "roi", "t_roi", "t_an", "kt", "mau", "kh_cho", "vt", "lan_nhay", "hu_la", "sot", "ma_pet", "t_het_kim", "t_khien", "kt_dau", "nghi_dung", "kieu_ds", "bst_hang", "v_ls", "t_lech", "truoc", "biet", "thieu", "du_hu", "bst_nghi", "lot", "gio_lech", "tu_thoat")

    def __init__(self, n, la_may, td):
        self.id, self.ten, self.ma, self.minh, self.may, self.td = n["id"], n["ten"] or "?", n["ma"], bool(n["minh"]), la_may, td
        self.doi = None; self.tho = None
        self.biet, self.thieu = set(), set()
        self.du_hu = True
        self.c_nhot, self.c_khien, self.c_kms, self.c_bat_tu, self.c_song, self.c_toi_da = n["nhot"], n["khien"], n["khien_ms"], n["bat_tu"], n["song"], n["toi_da"]
        self.c_thu, self.c_nguyen, self.c_radar, self.c_mat = n["thu"], n["nguyen"], n["radar"], n["huong"]
        self.x2, self.y2 = n["x2"], n["y2"]; self.px, self.py = (n["x"], n["y"]) if self.minh else (n["x2"], n["y2"])
        self.o = int(self.py // 40) * COT + int(self.px // 40); self.hd = 0; self.goi_di = self.goi_cu = 0
        self.toc, self.suc, self.bong, self.thu = n["toc"], n["suc"], n["bong"], n["thu"] or ""
        self.da = dict.fromkeys(DO_CUU + DO_DANH, 0); self.nhat = {}; self.nghi = {}; self.nghi_dung = {}      # da: đã dùng chắc; nhat: nhặt chắc; nghi: CÓ THỂ đã nhặt thêm; nghi_dung: CÓ THỂ đã dùng
        self.lan_nhot = 0; self.nhot_game = None; self.pet_da = self.ban_cuu = self.khac = 0; self.chet = None
        self.t_nhot = self.t_thoat = None; self.t_bat_tu = self.t_roi = self.t_an = self.t_khien = -INF; self.px_nhot = None; self.luot = []; self.du_mau = True; self.lan_cu = None; self.bt_dai = 0.0
        self.het = {}; self.kh_loai = None                                                # het: {tên đồng hồ: giờ máy hết}
        self.bst_nghi = set()
        self.dem_bst = None; self.bom_song = set(); self.bom_max = 0
        self.tam_moc = (None, -INF, GIA_DINH); self.nuoc = []; self.ultra = -INF          # mốc tầm (giá trị, giờ đặt quả cho ra số đó, nguồn) + giờ các lần nhặt Nước / Ultra
        self.nhay_tg = 0.0; self.khoan = None; self.sam = self.keo = self.roi = 0; self.lan_nhay = 0
        self.kt = []; self.kh_cho = None; self.vt = []; self.hu_la = set(); self.sot = 0; self.ma_pet = None; self.t_het_kim = None; self.kt_dau = -INF; self.kieu_ds = set(); self.bst_hang = False; self.v_ls = []; self.t_lech = -INF
        self.truoc = (self.x2, self.y2)
        self.lot = []
        self.gio_lech = None
        self.tu_thoat = 0
        self.mau = {"px": [], "kh": [], "kim": [], "nhay": [], "thu": []}                  # mẫu cho hồ sơ: phản xạ, khiên, thoát nhốt, Lò xo, rơi thú


class SoDich:
    def __init__(self, che_do=None, pet=None, toi_da_rieng=None, ts=None, ghi_kiem=False):
        self.ts = ts or TS; self.che_do = che_do or self.ts["che_do"]; self.pet = dict(pet or {}); self.rieng = dict(toi_da_rieng or {}); self.ghi_kiem = ghi_kiem
        t = self.ts; self.td = t["toi_da"][self.che_do]; self.ma_may = t["may"]["ma_dau"]
        k = t["khien"]; self.doi_ms, self.bam_lai, self.chong_min = k["doi_tu_ms"], k["bam_lai_ms"], k["chong_px2"]
        self.cho_thoat, self.ban_px = t["thoat"]["cho"], t["thoat"]["ban_px"]
        self.moc_lx = t["lo_xo"]["moc"]; n = t["nhat"]; self.nhat_chac, self.nhat_nghi = n["chac_px"], n["nghi_px"]
        self.ma_mon = {int(a): b for a, b in n["ma"].items()}; self.ma_bo = frozenset(n["ma_khong_tinh"]); self.ma_nuoc, self.ma_ultra = n["nuoc"], n["ultra"]
        self.t_no, self.chu_px, self.no_som, self.cum = t["bom"]["no"], t["bom"]["chu_px"], t["bom"]["no_som"], t["bom"]["cum"]
        self.loai_bay = {a: b for a, b in t["bay"].items() if a != "_"}; self.dh = t["dong_ho"]; self.px_ts = t["phan_xa"]; self.pt = t["phi_tieu"]
        self.hinh_cuu = tuple(t["pet"]["hinh_cuu"]); self.hinh_sm = tuple(t["pet"]["hinh_superman"])
        self._xoa()

    # ------------------------------------------------------------------ trận mới
    def _xoa(self):
        self.so = {}; self.thu_tu = []; self.minh = None; self.now = 0.0; self.gio = 0.0; self.t_dau = None; self.giua_tran = False
        self.bom = {}; self.id_bom = frozenset(); self.o_bom = set(); self.bong_cu = None
        self.tia_o = frozenset()
        self.goi = 0
        self.goi_s = self.px_ts["goi_s"]
        self.tich_tia = []
        self.phat_tieu = []
        self.tieu_cu = None
        self.mat_do = []; self.do = {}; self.do_cu = None; self.bay = {}; self.bay_cu = None; self.hu_cu = None; self.hu_roi = set()
        self.dau_khac = {}
        self.hinh_khac = tuple(self.ts["thoat"]["hinh_khac"])
        self.do_thieu = False
        self.tia_cu = self.tia = (); self.luoi = self.luoi_cu = None; self.luoi_t = -INF; self.mat_ls = []; self.cum_het = -INF; self.no_vung = []
        self.hen = []; self.stt = 0; self.cho_sot = False; self.cho_tia = []; self.no_ls = []; self.dinh_gan = {}; self.doi_gan = {}
        self.nk = []; self.nk_tam = []; self.dem_la = {"no_som_khong_ro": 0, "mat_do_khong_ro": 0, "bom_khong_chu": 0, "bom_chu_chua_chac": 0, "dut_mau": 0}; self.dut_lon = 0.0; self.t_cu = 0.0; self.nh_cu = None      # nk: nhật ký sự kiện (ghi_kiem); nk_tam: tầm ước lúc đặt từng quả

    def _so_moi(self, n):
        ma = n["ma"]; la_may = bool(ma) and ma.startswith(self.ma_may)
        rieng = self.rieng.get(n["id"]) or self.rieng.get(n["ten"]) or {}
        td = dict(self.td["may" if la_may else "nguoi"])
        td.update(rieng)
        if self.che_do == "may":
            td["khien"] += td.get("khien_plus", 0)
        if self.che_do == "rank":
            td["khien_tu_dong"] = 0
            td["khien_plus"] = 0
        so = self.so[n["id"]] = So(n, la_may, td); self.thu_tu.append(so)
        so.biet.update(rieng)
        if self.che_do == "may" and td.get("khien_plus") and "khien_plus" not in rieng:
            so.biet.discard("khien")
        so.ma_pet = self.pet.get(n["id"]) or self.pet.get(n["ten"])
        if not self.giua_tran: so.dem_bst = 0
        v = self.ts["tam"]["dau"]["may" if la_may else "nguoi"]
        if v is not None and not self.giua_tran: so.tam_moc = (v, -INF, DEM_DUOC)
        if n["minh"]: self.minh = so
        so.du_mau = not self.giua_tran
        self._khoi_tao_doi(so, n)
        self._ghi_vt(so, self.now)
        return so

    def _khoi_tao_doi(self, so, n):
        """Lấy mẫu đầu đời làm mốc, không dựng lại sườn bật hoặc giờ đã mất."""
        self._huy_nhat(so)
        for w in so.luot:
            if not w.get("e") and "ra" in w:
                w["du"] = False
                self._xep_thoat((so, w), self.now)
        so.luot.clear()
        so.vt.clear()
        if so in self.cho_tia: self.cho_tia = [x for x in self.cho_tia if x is not so]
        self.doi_gan = {k: x for k, x in self.doi_gan.items() if x[1] is not so}
        so.goi_cu = so.goi_di = 0
        so.x2, so.y2 = n["x2"], n["y2"]
        so.px, so.py = (n["x"], n["y"]) if so.minh else (so.x2, so.y2)
        so.o = int(so.py // 40) * COT + int(so.px // 40)
        so.chet = None if n["song"] and not n["guc"] else self.now
        so.kt.clear()
        so.kh_cho = so.kh_loai = so.tho = None
        so.het.clear()
        so.t_nhot = so.t_thoat = None
        so.t_bat_tu = so.t_roi = so.t_an = so.t_khien = so.kt_dau = -INF
        so.nhay_tg = so.sam = so.keo = so.roi = so.hd = 0
        so.v_ls.clear()
        so.c_nhot, so.c_song, so.c_bat_tu = n["nhot"], n["song"], n["bat_tu"]
        so.c_nguyen, so.c_toi_da, so.c_radar = n["nguyen"], n["toi_da"], n["radar"]
        so.c_khien, so.c_kms = n["khien"], n["khien_ms"]
        if n["radar"] > 0: so.het["radar"] = self.now + n["radar"] / 1000
        if so.c_nhot:
            self._nhot(so, n, self.now, False)
            so.du_mau = False


    def _sk(self, ten, so, **kw):
        e = (ten, so.id if so is not None else None, kw); self.sk.append(e)
        if self.ghi_kiem:
            self.nk.append((self.now, self.gio, ten, so.ten if so is not None else None, dict(kw, id=e[1])))

    def _hen(self, luc, viec, du): self.stt += 1; heapq.heappush(self.hen, (luc, self.stt, viec, du))

    # ------------------------------------------------------------------ mỗi nhịp
    def nhip(self, s):
        ng = s.get("nguoi")
        if s.get("man") != 4 or not ng:
            if s.get("man") == 4:
                for so in self.thu_tu:
                    so.du_mau = False
                    for w in so.luot:
                        if not w.get("e"): w["du"] = False
            return ()                             # ngoài trận, hoặc 1 mẫu đọc lỗi (vector người rỗng): bỏ qua, KHÔNG xoá sổ
        t = s["t"]; gio = s["gio"]
        if not self.so or gio < self.gio - 1.0 or (ng[0]["id"] not in self.so and not any(n["id"] in self.so for n in ng)):      # trận mới: giờ trận lùi về 0 hoặc đổi hết người
            self._xoa(); self.t_dau = t; self.giua_tran = gio > 2.0
        if gio > 0 and t - self.now > self.ts["thoat"]["dut_mau"] and self.so and t != self.t_dau: self.dem_la["dut_mau"] += 1; self.dut_lon = max(self.dut_lon, t - self.now)      # đứt mẫu: việc xảy ra trong khe này có thể sót
        self.t_cu = self.now if self.so else t; self.now = t; self.gio = gio; self.sk = sk = []
        goi = s.get("goi") or 0; tia = self.tia = s.get("tia") or ()
        if goi and goi > self.goi:
            if self.goi: self.goi_s = (goi - self.goi) / 1000
            self.goi = goi
        self.bom_hien = self.id_bom if s.get("bong") is self.bong_cu else frozenset(b[0] for b in s.get("bong") or ())
        luoi = s.get("luoi")
        if luoi is not None and luoi is not self.luoi and luoi != self.luoi: self.luoi_cu, self.luoi, self.luoi_t = (self.luoi if self.luoi is not None else luoi), luoi, t
        tho = s.get("tho") or {}; tn = tho.get("nguoi") or ()
        pet = s.get("pet")
        hu_ok = s.get("hieu_ung") is not None
        hu = s.get("hieu_ung") or ()
        hu_loi = self._loi_hieu_ung(hu, t)
        mat_do = s.get("do") is None
        so_d = self.so
        for i, n in enumerate(ng):
            so = so_d.get(n["id"])
            if so is None: so = self._so_moi(n)
            elif so.chet is not None and n["song"] and not n["guc"]:
                self._khoi_tao_doi(so, n)
                self._ghi_vt(so, t)
                self._sk("song_lai", so, gio=gio)
            if pet and pet.get(so.id):
                so.ma_pet = pet[so.id]
                if "pet_luot" not in so.biet and not so.td["pet_luot"]:
                    so.td["pet_luot"] = self.ts["pet"]["chua_ro"]["luot"]
            lien = so.lan_cu is None or (so.lan_cu == self.t_cu and t - so.lan_cu <= self.ts["thoat"]["dut_mau"])
            if mat_do and (gio > 0 or n["nhot"]):
                so.du_mau = False
                so.thieu.add("kim")
            loi = hu_loi.get(so.id, ()) + hu_loi.get("?", ())
            if loi: loi = tuple(k for k in loi if not self._khop_dau_khac(so, k, t))
            so.du_hu = hu_ok and not loi
            so.lan_cu = t
            if (not lien or not hu_ok) and (gio > 0 or n["nhot"] or so.c_nhot):
                # Khe mất mẫu có thể che một lần nhặt.
                so.du_mau = False
                so.thieu.add("kim")
                for w in so.luot:
                    if not w.get("e"): w["du"] = False
            # ---- vị trí + hướng đi theo gói server
            so.truoc = (so.x2, so.y2)
            x2 = n["x2"]; y2 = n["y2"]
            if x2 != so.x2 or y2 != so.y2:
                dx = x2 - so.x2; dy = y2 - so.y2; so.x2 = x2; so.y2 = y2; dt = goi - so.goi_di; so.goi_di = goi
                if -60 < dx < 60 and -60 < dy < 60: hd = (3 if dx > 0 else 1) if (dx if dx > 0 else -dx) >= (dy if dy > 0 else -dy) else (4 if dy > 0 else 2)
                else: hd = so.hd                                              # nhảy Lò xo / bị kéo về chỗ khác: không tính là đổi hướng
                if hd == so.hd and 25 <= dt <= 45 and (dx == 0 or dy == 0) and not so.c_nhot:      # tốc ĐO: quãng đi thật giữa 2 gói server liền nhau trên đoạn thẳng
                    v = so.v_ls; v.append((dx + dy if dx + dy > 0 else -dx - dy) * 1000.0 / dt)
                    if len(v) > 15: del v[0]
                if so.minh: px = n["x"]; py = n["y"]
                else: px = x2; py = y2
                so.px = px; so.py = py; o = int(py // 40) * COT + int(px // 40)
                if o != so.o: self._doi_o(so, o, t)
                if hd != so.hd: self._doi_hd(so, hd, t, goi)
            else:
                if so.minh and (n["x"] != so.px or n["y"] != so.py):
                    so.px = n["x"]; so.py = n["y"]; o = int(so.py // 40) * COT + int(so.px // 40)
                    if o != so.o: self._doi_o(so, o, t)
                if so.hd and goi != so.goi_cu and goi - so.goi_di >= 25: self._doi_hd(so, 0, t, goi)      # có gói mới mà không nhích: đã dừng
            if so.kt and goi != so.goi_cu:
                for k in so.kt:
                    if "tn" in k or k["b"] not in self.bom_hien or k["sv"]: continue
                    if self._trong(so.px, so.py, k["vung"]): k["rv"] = None
                    elif k["rv"] is None: k["rv"] = round(t - k["t"], 3)
            so.goi_cu = goi
            # ---- cờ
            v = n["nhot"]
            if v != so.c_nhot:
                so.c_nhot = v
                if v: self._nhot(so, n, t, hu_ok and lien)
                else: self._nha(so, n, t)
            if loi: self._nghi_pet(so, loi, t)
            v = n["khien"]; kms = n["khien_ms"]
            if v != so.c_khien:
                so.c_khien = v
                if v: self._khien(so, n, t, kms)
                else: so.het.pop("khien", None); so.kh_loai = None
            elif v and kms > so.c_kms + self.bam_lai: self._khien(so, n, t, kms, lai=True)
            elif v: so.het["khien"] = t + kms / 1000.0
            so.c_kms = kms
            v = n["bat_tu"]
            if v != so.c_bat_tu:
                so.c_bat_tu = v
                if v:
                    so.t_bat_tu = t; so.bt_dai = self.ts["bat_tu"]["roi_thu" if so.roi or t - so.t_roi < 0.2 else "thoat"]; so.het["bat_tu"] = t + so.bt_dai
                    if not so.c_nhot and so.luot:
                        w = so.luot[-1]
                        if w.get("ra") is not None and t - w["ra"] <= self.cho_thoat:
                            self._dau_tu_thoat(so, w)
                            if so.may and not w.get("e") and not self._pet(so)[1]: self._xep_thoat((so, w), t)
                else: so.het.pop("bat_tu", None)
            if n["song"] != so.c_song or (n["guc"] and so.chet is None):
                so.c_song = n["song"]
                if (not n["song"] or n["guc"]) and so.chet is None:
                    for k in so.kt[:]:
                        if "tn" in k: self._ket_qua((so, k), t)
                    so.chet = t
                    self._huy_nhat(so)
                    so.kt.clear()
                    so.het.clear()
                    self._sk("chet", so, gio=gio, lan=so.lan_nhot)
            v = n["toi_da"]
            if v != so.c_toi_da:
                so.c_toi_da = v
                if v: so.het["superman"] = t + self.dh["superman"]
                else: so.het.pop("superman", None)
            v = n["radar"]
            if v != so.c_radar:
                if v > so.c_radar + 200: so.da["radar"] += 1; self._sk("mon", so, mon="radar")      # ms Radar chỉ đếm lùi; nhảy lên = vừa bấm cái mới
                so.c_radar = v
                if v > 0: so.het["radar"] = t + v / 1000.0
                else: so.het.pop("radar", None)
            v = n["nguyen"]
            if v != so.c_nguyen:
                so.c_nguyen = v
                if v: so.het["nguyen"] = t + self.dh["nguyen"]
                else: so.het.pop("nguyen", None)
            v = n["thu"]
            if v != so.c_thu: so.c_thu = v; so.thu = v or ""; del so.v_ls[:]; self._sk("thu", so, thu=so.thu)
            v = n["huong"]
            if v != so.c_mat: so.c_mat = v; self._ghi_vt(so, t)
            v = n["toc"]
            if v != so.toc: so.toc = v; del so.v_ls[:]                         # ô nhớ tốc đổi: bỏ các mẫu tốc đo cũ
            so.suc = n["suc"]; so.bong = n["bong"]
            # ---- byte thô: Lò xo, Khoan, Sâm, Keo, rơi thú, đội
            if tho.get("bong") is None: so.thieu.update(("bong_dk", "tang_hinh"))
            b = tn[i] if i < len(tn) else None
            if not b or len(b) < 0x158:
                so.thieu.update(("lo_xo", "khoan", "sam", "keo", "nhay"))
                so.tho = so.doi = None
            elif b is not so.tho and b != so.tho:
                self._tho(so, b, t, so.tho is None)
                so.tho = b
        # ---- bóng
        bong = s.get("bong") or ()
        if bong is not self.bong_cu:
            self.bong_cu = bong; ids = self.bom_hien
            if ids != self.id_bom:
                tb = tho.get("bong"); moi = ids - self.id_bom; mat = self.id_bom - ids; self.id_bom = ids
                if mat: self._bom_mat(sorted(mat), t)
                if moi:
                    for k, b in enumerate(bong):
                        if b[0] in moi: self._bom_moi(b, tb[k] if tb is not None and k < len(tb) else None, t, goi)
            bom = self.bom
            for b in bong:
                z = bom.get(b[0])
                if z is None: continue
                if b[5] > 0 and not z["pw"]: self._pw_den(z, b[5])
                if b[1] != z["c"] or b[2] != z["r"]:                          # bóng bị đá lăn: đổi ô
                    self.o_bom.discard(z["o"]); z["c"], z["r"] = b[1], b[2]; z["o"] = b[2] * COT + b[1]; self.o_bom.add(z["o"]); z["vung"] = chu_thap(self.luoi, b[1], b[2], z["tam"])
        if tia is not self.tia_cu:
            if self.tich_tia: self._tich_tia(tia)
            o_tia = frozenset(r * COT + c for c, r, con, *_ in tia if con > 0)
            moi = o_tia - self.tia_o
            if moi and self.t_cu != t:
                self._tia_moi(moi, t, goi)
            self.tia_o = o_tia
        for tg, ds in s.get("phat_tieu", ()): self._tieu_bay(ds, tg)
        if s.get("phi_tieu") is not None: self._tieu_bay(s["phi_tieu"], t)
        # ---- đồ trên sàn, bẫy, hiệu ứng
        if not mat_do:
            do = s["do"]
            if do is not self.do_cu and do != self.do_cu: self._do(do, t)
            self.do_cu = do
        self.do_thieu = mat_do
        if self.mat_do: self._theo_do(t)
        bay = tho.get("bay")
        if bay is None or any(not b or len(b) < 0x50 for b in bay):
            for so in self.thu_tu: so.thieu.update(self.loai_bay.values())
            self.bay_cu = None
        else:
            if bay is not self.bay_cu and bay != self.bay_cu: self._bay(bay, t, self.bay_cu is None)
            self.bay_cu = bay
        if hu is not self.hu_cu and hu != self.hu_cu: self._hieu_ung(hu, t, self.hu_cu is None)
        self.hu_cu = hu
        nh = s.get("so_nhot")
        if nh and (nh is not self.nh_cu or self.cho_sot):
            self.nh_cu = nh; self.cho_sot = False
            for i, v in nh.items():
                so = so_d.get(i)
                if so is None: continue
                so.nhot_game = v
                if v - so.lan_nhot > so.sot and not self.giua_tran:
                    if so.t_lech < 0:
                        so.t_lech, so.gio_lech = t, gio
                        self.cho_sot = True
                    elif t - so.t_lech > self.ts["thoat"]["cho_sot"]:
                        self._lot_nhot(so, v)
                    else: self.cho_sot = True
                else: so.t_lech = -INF
        # ---- việc chờ: khiên chờ tia tới, việc hẹn giờ
        if self.cho_tia: self._xem_tia(t, tia)
        hen = self.hen
        while hen and hen[0][0] <= t:
            _, _, viec, du = heapq.heappop(hen); viec(du, t)
        # Chỉ xuất cờ sau khi đã xử lý cả hiệu ứng và đồ mất cùng nhịp.
        for j, (ten, i, data) in enumerate(sk):
            if ten in ("thoat", "sua_thoat"):
                data["het_kim"] = self.het_kim(so_d[i])
                if self.ghi_kiem: self.nk[j - len(sk)][4]["het_kim"] = data["het_kim"]
        self.tia_cu = tia
        return sk

    def toc_do(self, so):
        """tốc ĐO từ quãng đi thật (px/s) | None khi chưa đủ 9 gói. Ô nhớ tốc của MÁY chỉ nhảy theo nấc chẵn: máy nhặt 1 Giày chạy 230 px/s (tốc 7) mà ô nhớ vẫn 6 (đo 4 trận)"""
        v = so.v_ls
        return sorted(v)[len(v) // 2] if len(v) >= 9 else None

    def _v(self, so):
        v = self.toc_do(so)
        return v if v is not None and v > 30 else max(so.toc, 1) * 33.3

    # ------------------------------------------------------------------ byte thô của người
    def _tho(self, so, b, t, dau):
        con, tg = _2F.unpack_from(b, 0x88)
        if tg != so.nhay_tg:
            if tg > 0 and so.nhay_tg <= 0 and not dau:
                k = 1 if tg < self.moc_lx[0] else 2 if tg < self.moc_lx[1] else 3; so.da["lo_xo"] += k; so.lan_nhay += 1; so.het["nhay"] = t + con
                m = self.minh; so.mau["nhay"].append({"g": round(self.gio, 2), "tg": round(tg, 2), "k": k, "mp": round(abs(so.px - m.px) + abs(so.py - m.py)) if m is not None and m is not so else None,
                                                      "kt": round(t - so.kt_dau, 3) if so.kt and so.kt_dau > 0 else None})
                self._sk("mon", so, mon="lo_xo", so_cai=k, bay=round(tg, 2))
            elif tg <= 0: so.het.pop("nhay", None)
            so.nhay_tg = tg
        v = _I.unpack_from(b, 0xf0)[0]
        if v != so.khoan:
            if v and so.khoan is not None and not dau: so.da["khoan"] += 1; self._sk("mon", so, mon="khoan")
            so.khoan = v
        v = b[0xd5]
        if v != so.sam:
            so.sam = v
            if v and not dau: so.da["sam"] += 1; so.het["sam"] = t + self.dh["sam"]; self._sk("mon", so, mon="sam")
            elif not v: so.het.pop("sam", None)
        v = b[0xd4]
        if v != so.keo:
            so.keo = v; del so.v_ls[:]
            if v: so.het["keo"] = t + self.dh["keo"]
            else: so.het.pop("keo", None)
        v = b[0xfc]
        if v != so.roi:
            so.roi = v
            if v and not dau: so.t_roi = t; so.t_an = -INF; self._sk("roi_thu", so, gio=self.gio)
        if so.doi is None: so.doi = _I.unpack_from(b, 0xa8)[0]

    # ------------------------------------------------------------------ hướng đi, ô đứng, phản xạ
    def _ghi_vt(self, so, t):
        v = so.vt; v.append((t, so.o, MAT.get(so.c_mat, 0)))
        if len(v) > 40: del v[:16]

    def _doi_o(self, so, o, t):
        so.o = o; self._ghi_vt(so, t)

    def _trong(self, x, y, vung):
        """Cộng phần thân chồng lên các ô kề, kể cả khi tâm người ở ngoài."""
        c0, c1 = int((x - 16) // 40), int((x + 16) // 40)
        r0, r1 = int((y + 4) // 40), int((y + 19) // 40)
        if c0 == c1 and r0 == r1: return r0 * COT + c0 in vung
        tia = ((c, r, 1) for c in range(c0, c1 + 1) for r in range(r0, r1 + 1)
               if 0 <= c < COT and 0 <= r < HANG and r * COT + c in vung)
        return chong(x, y, tia) >= self.chong_min

    def _duong(self, so, hd, vung, chan):
        """Dự phóng đoạn đi thẳng tới khi ra khỏi vùng hoặc chạm vật cản.
        Trả giờ vào và giờ thoát theo thân. Không xét tự trượt góc."""
        x, y = so.px, so.py
        vao = 0 if self._trong(x, y, vung) else None
        if not hd: return (vao, INF if vao is not None else 0)
        dc, dr = VEC[hd]
        o = so.o
        c, r = o % COT, o // COT
        v = self._v(so)
        buoc = self.px_ts["buoc_px"]
        while True:
            c += dc
            r += dr
            q = r * COT + c
            if not (0 <= c < COT and 0 <= r < HANG) or q in chan or (self.luoi and self.luoi[q] != "0"): break
            if q not in vung and vao is None and abs(c - o % COT) + abs(r - o // COT) > 1: break
            if q not in vung and vao is not None:
                c += dc
                r += dr
                break
        d = max(0, (40 * (c - dc) + 20 - x) * dc + (40 * (r - dr) + 20 - y) * dr)
        for i in range(1, int(d / buoc) + 2):
            a = min(i * buoc, d)
            if self._trong(x + a * dc, y + a * dr, vung):
                if vao is None: vao = a / v
            elif vao is not None: return vao, a / v
        return vao, INF if vao is not None else 0

    def _nguy(self, so, hd, vung, chan, con):
        vao, ra = self._duong(so, hd, vung, chan)
        if vao is None: return False
        if con is None: return True
        return vao <= con + self.px_ts["cho_kq"] and ra > con - self.px_ts["bien_s"]

    def _doi_hd(self, so, hd, t, goi):
        cu = so.hd; so.hd = hd
        if so.t_roi > 0 and so.t_an < 0 and hd:                               # rơi thú xong đứng yên bao lâu mới nhúc nhích
            so.t_an = t; so.mau["thu"].append({"g": round(self.gio, 2), "dung": round(t - so.t_roi, 3)}); so.t_roi = -INF
        if not so.kt: return
        m = self.minh
        for k in so.kt:
            if k["tre"] is not None or "tn" in k: continue
            if k["l"] != "tia" and k["b"] not in self.bom_hien: continue
            if not goi or not k["g"] or goi <= k["g"] or goi == so.goi_cu: continue
            con = None if k["bt"] is None else k["t"] + k["bt"] - t
            if con is not None and con <= 0: continue
            if k["l"] == "tia": con = 0
            if not self._nguy(so, cu, k["vung"], self.o_bom, con): continue
            _, truoc = self._duong(so, cu, k["vung"], self.o_bom)
            _, sau = self._duong(so, hd, k["vung"], self.o_bom)
            if sau + self.px_ts["loi_s"] >= truoc: continue
            qs = (goi - k["g"]) / 1000
            k["tre"] = round(qs, 3)
            k["khoang"] = [round(max(0, qs - self.goi_s), 3), round(qs + k["sai_so"], 3)]
            tre = self.px_ts["tre_mang_s"]
            k["phan_xa"] = None if tre is None else round(max(0, qs - tre), 3)
            k["pu"] = "dung" if not hd else "chay" if not cu else ("giu", "phai", "nguoc", "trai")[(hd - cu) % 4]
            k["hm"] = hd
            k["ci"] = True
            if m is not None and m is not so and hd:
                dc, dr = VEC[hd]; k["xm"] = (so.px - m.px) * dc + (so.py - m.py) * dr > 0          # chạy ra XA mình?

            break

    def _tia_moi(self, moi, t, goi):
        # Không mở lại mốc đã đo lúc hiện bom. Tia bất ngờ có thể cắt
        # đường ngay trước mặt, thời hạn là lúc thân dự kiến chạm tia.
        for so in self.thu_tu:
            if so.minh or not so.hd or so.c_nhot or so.chet is not None: continue
            dc, dr = VEC[so.hd]
            if so.o + dc + dr * COT not in moi: continue
            if any(k["vung"] & moi for k in so.kt): continue
            vao, _ = self._duong(so, so.hd, moi, self.o_bom)
            if not vao or vao > self.px_ts["cho_kq"]: continue
            z = dict(id=None, chu=None, o=None, vung=moi, tn=t + vao)
            self._kich_thich(z, t, goi, "tia", rieng=so)

    def _het_tia(self, du, t):
        so, k = du
        if k not in so.kt: return
        k.update(tn=t, che=1 if so.c_khien else 2 if so.c_bat_tu else 0, trong=self._trong(so.px, so.py, k["vung"]))
        self._hen(t + self.px_ts["cho_kq"], self._ket_qua, du)

    def _kich_thich(self, z, t, goi, loai=None, vung=None, tn=None, rieng=None):
        """So đường cũ với nguy cơ mới, lấy mốc hộp hiện kể cả chưa có giờ kích."""
        vung = vung or z["vung"]
        chu = z["chu"]
        if tn is None: tn = z["tn"]
        bt = None if tn is None else max(0, tn - t)
        loai = loai or ("dk" if z["dk"] else "noi" if bt is not None and bt < self.px_ts["noi_duoi"] else "goc")
        m, luoi = self.minh, self.luoi
        chan = self.o_bom - {z["o"]} if loai not in ("tieu", "tia") else self.o_bom
        for so in self.thu_tu:
            if rieng and so is not rieng: continue
            if so is chu or so.id in z.get("ung_vien", ()) or so.minh or so.chet is not None or so.c_nhot or not so.c_song: continue
            if not so.hd and not self._trong(so.px, so.py, vung): continue
            if not self._nguy(so, so.hd, vung, self.o_bom, bt): continue
            truoc = [y for y in self.bom.values() if y is not z or loai == "tieu"]
            if any(self._nguy(so, so.hd, y["vung"], chan, None if y["tn"] is None else max(0, y["tn"] - t)) for y in truoc): continue
            if any("tn" not in k and self._nguy(so, so.hd, k["vung"], chan, None if k["bt"] is None else max(0, k["bt"] - (t - k["t"]))) for k in so.kt): continue
            if self.tia_o and self._nguy(so, so.hd, self.tia_o, chan, 0): continue
            sv = not self._trong(so.px, so.py, vung)
            ep = any(self._trong(so.px, so.py, y["vung"]) for y in truoc)
            lr = 0; c0 = so.o % COT; r0 = so.o // COT
            for dc, dr in VEC[1:]:
                c = c0 + dc; r = r0 + dr
                if 0 <= c < COT and 0 <= r < HANG and (luoi is None or luoi[r * COT + c] == "0") and r * COT + c not in self.o_bom: lr += 1
            if not so.kt: so.kt_dau = t
            so.kt.append({"t": t, "g": goi, "gio": round(self.gio, 3), "b": z["id"], "l": loai, "bt": None if bt is None else round(bt, 3), "hd": so.hd, "ep": ep, "vung": vung, "sv": sv,
                          "cn": True, "sai_so": self.goi_s, "khoang": None, "phan_xa": None, "lr": lr, "km": None if m is None or m is so else round((abs(so.px - m.px) + abs(so.py - m.py)) / 40, 1),
                          "cua_minh": chu is not None and chu.minh, "tre": None, "pu": None, "ci": None, "rv": None, "xm": None, "hm": None})

            if loai == "tia": self._hen(tn, self._het_tia, (so, so.kt[-1]))

    def _ket_qua(self, du, t):
        so, k = du
        try: so.kt.remove(k)
        except ValueError: return
        so.kt_dau = so.kt[0]["t"] if so.kt else -INF
        tn = k["tn"]; kq = "dinh" if so.t_nhot is not None and tn - self.px_ts["den_dinh"] <= so.t_nhot <= tn + self.px_ts["cho_kq"] else "khien" if k["che"] == 1 else "bat_tu" if k["che"] == 2 else "thoat"
        ds = so.mau["px"]
        if len(ds) < self.px_ts["toi_da_mau"]:
            ds.append({"g": k["gio"], "l": k["l"], "th": "ep" if k["ep"] else "chay" if k["hd"] else "dung", "bt": k["bt"], "tre": k["tre"], "quan_sat": k["tre"], "phan_xa": k["phan_xa"], "khoang": k["khoang"], "pu": k["pu"], "ci": k["ci"], "rv": k["rv"], "kq": kq, "cn": k["cn"],
                       "lr": k["lr"], "km": k["km"], "sv": k["sv"], "xm": k["xm"], "tr": k["trong"], "cm": k["cua_minh"], "hd": k["hd"], "hm": k["hm"]})

    # ------------------------------------------------------------------ nhốt, thoát
    def _lot_nhot(self, so, dem):
        """Map nhốt tăng nhưng không thấy sườn. Không tạo lượt quan sát giả."""
        thieu = dem - so.lan_nhot - so.sot
        gan = self.ts["thoat"]["cho_sot"]
        bt = (abs(so.t_bat_tu - so.t_lech) <= gan and abs(so.t_roi - so.t_bat_tu) > gan
              and (so.t_thoat is None or abs(so.t_thoat - so.t_bat_tu) > gan))
        for i in range(thieu):
            so.sot += 1
            e = dict(gio=so.gio_lech, t_dem=so.t_lech, lan_game=dem - thieu + i + 1,
                     bat_tu=bool(bt and i == thieu - 1), nho="chua_ro")
            so.lot.append(e)
            self._sk("sot_nhot", so, sot=so.sot, **e)
        so.nghi_dung["kim"] = so.nghi_dung.get("kim", 0) + thieu
        so.t_lech = -INF

    def _nhot(self, so, n, t, du):
        so.lan_nhot += 1
        so.t_nhot = t
        m = self.minh
        so.px_nhot = None if m is None or m is so else round(max(abs(so.px - m.px), abs(so.py - m.py)))
        so.luot.append(dict(lan=so.lan_nhot, vao=t, mp=so.px_nhot, du=du, pet=False, bt=False))
        self._sk("nhot", so, gio=self.gio, lan=so.lan_nhot)

    def _dau_tu_thoat(self, so, w):
        if w["bt"] or w["chet"]: return
        w["bt"] = True
        if w.get("e"): w["e"]["tu_thoat"] = True
        so.tu_thoat += 1
        self._sk("tu_thoat", so, lan=w["lan"], gio=w["gio"])

    def _nha(self, so, n, t):
        if not so.luot or "ra" in so.luot[-1]: return
        w = so.luot[-1]
        w.update(ra=t, gio=self.gio, chet=not n["song"] or bool(n["guc"]))
        if n["bat_tu"]: self._dau_tu_thoat(so, w)
        w["ban"] = min((max(abs(x.px - so.px), abs(x.py - so.py)) for x in self.thu_tu
                        if x is not so and x.doi is not None and x.doi == so.doi and x.chet is None and not x.c_nhot), default=INF)
        so.t_thoat = t
        if w["chet"] or w["pet"] or (so.may and w["bt"] and not self._pet(so)[1]):
            self._xep_thoat((so, w), t)
        else:
            # C1 chỉ nói về lượt đang nhốt. Sau khi nhả phải giữ Kim
            # đến hết cửa sửa nhãn nếu đối thủ có thể có pet.
            cho = max(self.cho_thoat, self.ts["thoat"]["sua_muon"]) if self._pet(so)[1] else self.cho_thoat
            self._hen(t + cho, self._xep_thoat, (so, w))

    def _xep_thoat(self, du, t):
        """Giữ riêng dấu và giờ nhả của từng lượt, kể cả khi đã nhốt lại."""
        so, w = du
        if not any(x is w for x in so.luot): return
        cu = w.get("e")
        # Hẹn giờ có thể đến hạn khi chỉ còn người khác trong vector.
        if not cu and so.lan_cu != t: w["du"] = False
        if w["chet"]: loai = "chet"
        elif w["pet"]: loai = "pet"
        elif w["bt"]: loai = "kim" if w["du"] and not w.get("mo") else "nghi_kim"
        elif w["ban"] <= self.ban_px: loai = "ban_cuu"
        else: loai = "khac"
        if cu and cu["nho"] == loai: return
        def cong(nhan, d):
            if nhan == "kim": so.da["kim"] += d
            elif nhan == "pet": so.pet_da += d
            elif nhan == "ban_cuu": so.ban_cuu += d
            elif nhan == "khac": so.khac += d
            elif nhan == "nghi_kim":
                so.nghi_dung["kim"] = so.nghi_dung.get("kim", 0) + d
                if not so.nghi_dung["kim"]: del so.nghi_dung["kim"]
        if cu: cong(cu["nho"], -1)
        else:
            e = w["e"] = dict(g=round(w["gio"], 3), t=w["ra"], s=round(w["ra"] - w["vao"], 3),
                              mp=w["mp"], lan=w["lan"], sau=None)
            so.mau["kim"].append(e)
            m = self.minh
            if m is not None and m is not so and not w["chet"]:
                self._hen(w["ra"] + 1.0, self._sau_thoat, (so, e, abs(so.px - m.px) + abs(so.py - m.py)))
        cong(loai, 1)
        w["e"]["nho"] = loai
        w["e"]["tu_thoat"] = w["bt"] and not w["chet"]
        if self._kim(so)[1]: so.t_het_kim = None
        elif loai == "kim" and so.t_het_kim is None: so.t_het_kim = t
        if not w["chet"]:
            self._sk("sua_thoat" if cu else "thoat", so, gio=w["gio"], nho=loai, nhot_s=w["e"]["s"],
                     lan=w["lan"], tu_thoat=w["e"]["tu_thoat"], het_kim=self.het_kim(so))

    def _pet_cuu(self, so, t, gio_hieu_ung):
        # Giờ hiệu ứng và goi cùng tính bằng ms. Nếu không phân biệt được
        # hai lượt sát nhau thì cả hai đều không được trừ Kim chắc.
        tre = self.ts["thoat"]["sua_muon"]
        ds = [w for w in so.luot if not w["pet"] and not w.get("chet") and t - w.get("ra", t) <= tre]
        moc = t - (so.goi_cu - gio_hieu_ung) / 1000 if so.goi_cu and gio_hieu_ung else None
        trung = [w for w in so.luot if not w["pet"] and not w.get("chet") and moc is not None
                 and round(w["vao"], 3) <= round(moc, 3) <= round(w.get("ra", t), 3)]
        if not ds and not trung: return
        if len(trung) == 1: w = trung[0]
        elif len(ds) == 1: w = ds[0]
        else:
            w = next((x for x in reversed(ds) if "ra" in x), ds[-1])
            for x in ds:
                x["du"] = False
                if x.get("e"): self._xep_thoat((so, x), t)
        w["pet"] = True
        if so.ma_pet is None: so.ma_pet = "?cuu"
        self._sk("pet_cuu", so, gio=self.gio, lan=w["lan"])
        if "ra" in w: self._xep_thoat((so, w), t)

    def _sau_thoat(self, du, t):
        so, e, d0 = du; m = self.minh
        if m is not None and so.chet is None and any(w.get("e") is e for w in so.luot): e["sau"] = round(abs(so.px - m.px) + abs(so.py - m.py) - d0)      # âm = 1 giây sau khi thoát họ lại gần mình hơn

    # ------------------------------------------------------------------ khiên
    def _khien(self, so, n, t, kms, lai=False):
        if t - self.t_dau < 0.05 and not lai and self.giua_tran: so.het["khien"] = t + kms / 1000.0; return       # vào giữa trận thấy khiên đang bật sẵn: không đếm
        a = None; chua_ro = False
        if kms > self.doi_ms: loai = "khien_doi"
        elif so.may and self.che_do != "rank": loai = "khien_tu_dong"                                   # máy: mọi lần bật gom vào đây (đề bài bước 1)
        elif so.td.get("khien_tu_dong", 0) > 0 and not n["bat_tu"]:
            a = chong(so.px, so.py, self.tia); loai = "khien_tu_dong" if a >= self.chong_min else "khien"
            chua_ro = loai == "khien" and (lai or kms < self.ts["khien"]["tay_ms"] - self.ts["khien"]["tre_ms"])      # thấy muộn (đứt mẫu / nối liền khiên trước): không còn biết lúc bật thân có chồng tia không
        else: loai = "khien"
        if (self.che_do == "rank" and so.may
                and so.da[loai] >= so.td[loai] + so.nhat.get(loai, 0)):
            # Có đồng hồ che chắn, chưa đủ dấu để quy món cho người này.
            loai = "khien_chua_ro"
        elif chua_ro:                                                           # không trừ chắc cái nào; ghi 'có thể đã dùng' cho cả Khiên lẫn Khiên tự động
            for k in ("khien", "khien_tu_dong"): so.nghi_dung[k] = so.nghi_dung.get(k, 0) + 1
            loai = "khien_chua_ro"
        else: so.da[loai] += 1
        so.kh_loai = loai; so.het["khien"] = t + kms / 1000.0; so.t_khien = t
        if loai == "khien_doi":                                               # Khiên đội che cả đội: nhiều người cùng đội bật cùng lúc thì không biết ai bấm
            g = self.doi_gan.get(so.doi)
            if g is not None and t - g[0] < self.ts["khien"]["ghep_doi"] and g[1] is not so:
                if not g[2]: g[1].da["khien_doi"] -= 1; g[1].nghi_dung["khien_doi"] = g[1].nghi_dung.get("khien_doi", 0) + 1; g[2] = True
                so.da["khien_doi"] -= 1; so.nghi_dung["khien_doi"] = so.nghi_dung.get("khien_doi", 0) + 1
            else: self.doi_gan[so.doi] = [t, so, False]
        e = {"g": round(self.gio, 2), "l": loai, "kt": round(t - so.kt_dau, 3) if so.kt and so.kt_dau > 0 else None, "st": round(t - so.t_thoat, 3) if so.t_thoat is not None and t - so.t_thoat < 1.5 else None, "tt": None, "ms": kms, "lai": lai}
        so.mau["kh"].append(e)
        if a is not None and a >= self.chong_min or (so.may and chong(so.px, so.py, self.tia) >= self.chong_min): e["tt"] = 0.0
        else: so.kh_cho = (e, t); self.cho_tia.append(so)
        self._sk("khien", so, gio=self.gio, loai=loai, ms=kms, lai=lai)

    def _xem_tia(self, t, tia):
        """khiên vừa bật: bao lâu sau thì tia mới tới thân (bật trước tia mấy giây); 0,8 s không có tia = bật thừa"""
        con = []
        for so in self.cho_tia:
            w = so.kh_cho
            if w is None: continue
            if tia and chong(so.px, so.py, tia) >= self.chong_min: w[0]["tt"] = round(t - w[1], 3); so.kh_cho = None
            elif t - w[1] > 0.8 or not so.c_khien: so.kh_cho = None
            else: con.append(so)
        self.cho_tia = con

    # ------------------------------------------------------------------ bóng
    def _tam_cua(self, so):
        """tầm của quả người này đặt BÂY GIỜ -> (tầm, độ chắc)"""
        if so.suc > 0: return so.suc, DOC_THANG
        v, t0, ng = so.tam_moc; tran = self.ts["tam"]["toi_da"]
        # Khi còn đợi tia, chỉ nâng ước lượng cho một ứng viên duy nhất.
        # Không thay bộ đếm hoặc mốc đã học từ những quả trước.
        cho = [w["ma"] for w in self.mat_do if w["t"] > t0 and w["ma"] in (self.ma_nuoc, self.ma_ultra)
               and not w["no"] and not w["dut"] and self._nguoi_sat(w) is so]
        if so.ultra > t0 or self.ma_ultra in cho: return tran, GIA_DINH
        if v is None: return self.ts["tam"]["gia_dinh"], GIA_DINH
        k = len(cho)
        for x in so.nuoc:
            if x > t0: k += 1
        return min(tran, v + k), (GIA_DINH if cho else DEM_DUOC if k else ng)

    def _bom_moi(self, b, tho, t, goi):
        i, c, r = b[0], b[1], b[2]; pw = b[5]; kieu = b[6]; bst = dk = None; hb = ""
        if tho is not None and len(tho) >= 0x90: bst = _I.unpack_from(tho, 0x88)[0]; dk = tho[0x5c]; hb = chuoi(tho, 0x60) or ""
        else:
            for so in self.thu_tu: so.thieu.update(("bong_dk", "tang_hinh"))
        cx = c * 40 + 20; cy = r * 40 + 20; chu = None; chac = False; uv = []
        diem_ts = self.ts["bom"]["diem"]
        if hb and hb in self.so: chu = self.so[hb]; chac = True
        else:
            # chấm điểm từng người đứng gần: số đếm bst khớp (+4), kiểu bóng đã thấy người đó dùng (+3 / chưa từng dùng -3), mình đang đè lên quả đó (+3), tầm Radar khớp tầm đang ước (+2 / lệch > 1 thì -2), gần hơn thì hơn (tới -1)
            for so in self.thu_tu:
                if so.chet is not None or so.c_nhot: continue                 # đang bị nhốt thì không đặt được bóng
                d = max(abs(so.x2 - cx), abs(so.y2 - cy))
                if so.minh: d = min(d, max(abs(so.px - cx), abs(so.py - cy)))
                if d > self.chu_px: continue
                diem = -d / self.chu_px
                if bst is not None:
                    truoc = bst if so.bst_hang else bst - 1
                    if so.dem_bst == truoc or truoc in so.bst_nghi: diem += diem_ts["bst"]
                if so.kieu_ds: diem += diem_ts["kieu"] if kieu in so.kieu_ds else -diem_ts["kieu"]
                if so.minh and b[3]: diem += diem_ts["de"]
                them = 0
                if pw > 0 and so.suc <= 0:                                    # Radar đang cho tầm thật của quả này: khớp tầm đang ước của ai thì nghiêng về người đó
                    e = self._tam_cua(so)[0] - pw; them = diem_ts["pw"] if e == 0 else -diem_ts["pw"] if abs(e) > 1 else 0
                uv.append((diem + them, so, diem))
            if uv:
                uv.sort(key=lambda z: (-z[0], z[1].id))
                diem, dau, goc = uv[0]
                chac = goc >= diem_ts["min"] if len(uv) == 1 else (
                    diem >= diem_ts["min"] and diem - uv[1][0] > diem_ts["chenh"]
                    and not any(x.o == dau.o and x.dem_bst == dau.dem_bst for _, x, _ in uv[1:]))
                if chac: chu = dau
        ung_vien = [chu] if chu else [x for _, x, _ in uv]
        if not ung_vien: self.dem_la["bom_khong_chu"] += 1
        elif chu is None:
            self.dem_la["bom_chu_chua_chac"] += 1
            # Giữ riêng các số bst khả dĩ để quả tiếp theo không bị
            # gán nhầm chỉ vì một trong hai người có bộ đếm cũ.
            if bst is not None:
                for x in ung_vien: x.bst_nghi.add(bst)
            if dk:
                for x in ung_vien: x.nghi_dung["bong_dk"] = x.nghi_dung.get("bong_dk", 0) + 1
                self._sk("bong_dk_nghi", None, ung_vien=sorted(x.id for x in ung_vien), bom=i)
        else:
            if bst is not None:
                if chu.dem_bst == bst and bst > 0: chu.bst_hang = True
                chu.dem_bst = bst
                chu.bst_nghi.clear()
            chu.kieu_ds.add(kieu)
            chu.bom_song.add(i)
            chu.bom_max = max(chu.bom_max, len(chu.bom_song))
        cach = "chac" if chac else "nghi" if uv else "khong"
        if chu: uoc = self._tam_cua(chu)
        else: uoc = (max((self._tam_cua(x)[0] for x in ung_vien), default=self.ts["tam"]["gia_dinh"]), GIA_DINH)
        tam, ng = (pw, DOC_THANG) if pw > 0 else uoc
        o = r * COT + c; vung = chu_thap(self.luoi, c, r, tam); tn = None if dk else t + self.t_no
        for y in self.bom.values():                                           # nằm trong chữ thập của quả nổ sớm hơn: bị kéo nổ theo
            if y["tn"] is not None and (tn is None or y["tn"] < tn) and o in y["vung"]: tn = y["tn"]
        z = self.bom[i] = {"id": i, "c": c, "r": r, "o": o, "t": t, "chu": chu, "ung_vien": sorted(x.id for x in ung_vien), "cach": cach, "chac": chac, "dk": bool(dk), "hb": hb, "pw": pw, "bst": bst, "tam": tam, "tam_ng": ng, "tam_uoc": uoc[0], "uoc_ng": uoc[1], "vung": vung, "tn": tn, "tia_cu": False, "t_som": self.t_cu}
        self.o_bom.add(o)
        if chu is not None:
            if pw > 0 and chu.suc <= 0 and chac: self._moc_tam(chu, pw, t, DOC_THANG)
            if dk: chu.da["bong_dk"] += 1; self._sk("mon", chu, mon="bong_dk", o=o)
            if hb and t > chu.het.get("tang_hinh", -INF): chu.da["tang_hinh"] += 1; chu.het["tang_hinh"] = t + self.dh["tang_hinh"]; self._sk("mon", chu, mon="tang_hinh")
        # Quả cầu làm gốc non nổ sớm. Chỉ mở mẫu từ khi cầu hiện.
        lay = [z]
        if tn is not None:
            for qua in lay:
                for y in self.bom.values():
                    if y not in lay and y["o"] in qua["vung"] and (y["tn"] is None or y["tn"] > tn):
                        lay.append(y)
        if len(lay) > 1 and not dk:
            self._kich_thich(z, t, goi, "cau", frozenset().union(*(y["vung"] for y in lay)))
            for y in lay[1:]: y["tn"] = tn
        elif any(r1 * COT + c1 == o and loai == "pin" for c1, r1, loai, _ in self.bay): self._kich_thich(z, t, goi, "dinh", tn=t)
        else: self._kich_thich(z, t, goi)

    def _moc_tam(self, so, v, t_dat, ng):
        if t_dat >= so.tam_moc[1]: so.tam_moc = (v, t_dat, ng)

    def _pw_den(self, z, pw):
        """Radar vừa bật: quả đang nằm hiện tầm thật"""
        z["pw"] = pw; chu = z["chu"]
        if pw != z["tam"]: z["tam"] = pw; z["vung"] = chu_thap(self.luoi, z["c"], z["r"], pw)
        z["tam_ng"] = DOC_THANG
        if chu is not None and chu.suc <= 0 and z["chac"]: self._moc_tam(chu, pw, z["t"], DOC_THANG)

    def _bom_mat(self, ids, t):
        tia_cu = self.tia_cu; ds = []; luoi_truoc = self.luoi_cu if t - self.luoi_t < 0.05 and self.luoi_cu is not None else self.luoi      # lưới TRƯỚC lúc nổ (thùng vỡ ngay khi nổ)
        truoc = frozenset((y[0], y[1]) for y in tia_cu if y[2] > 0)
        for i in ids:
            z = self.bom.pop(i, None)
            if z is None: continue
            self.o_bom.discard(z["o"]); chu = z["chu"]; c = z["c"]; r = z["r"]
            if chu is not None: chu.bom_song.discard(i)
            for y in tia_cu:
                if y[0] == c and y[1] == r and y[2] > 0: z["tia_cu"] = True; break
            # Không có pw thì chỉ tin tâm và các ô tia thực sự quan sát được.
            self.no_vung.append((t, chu_thap(luoi_truoc, c, r, z["pw"])))
            z["gio_no"] = self.gio
            z["tuoi"] = t - z["t"]; z["tuoi_max"] = t - z["t_som"]; z["t_mat"] = t; z["tia_truoc"] = truoc; ds.append(z); self.mat_ls.append(z); self.no_ls.append((t, z["c"], z["r"], i))      # tuoi_max: tính cả khe đứt mẫu trước lúc thấy nó
            for so in self.thu_tu:
                for k in so.kt:
                    if k["b"] == i and "tn" not in k:
                        k["tn"] = t; k["che"] = 1 if so.c_khien else 2 if so.c_bat_tu else 0; k["trong"] = self._trong(so.px, so.py, k["vung"]); self._hen(t + self.px_ts["cho_kq"], self._ket_qua, (so, k))
            z["tia_dau"] = {(x, y, l, d if l else 0) for x, y, con, l, d in tia_cu if con > 0}
            z["tia_luy"] = set()
            z["lay"] = chu_thap(luoi_truoc, c, r, z["pw"] or z["tam"])
            self.tich_tia.append(z)
            self._hen(t + self.ts["tam"]["do_sau"], self._do_tia, (z, luoi_truoc))
            if self.ghi_kiem: self.nk_tam.append(z)
        if len(self.no_ls) > 60: self.no_ls = [x for x in self.no_ls if t - x[0] < 1.5]
        if len(self.no_vung) > 30: self.no_vung = [x for x in self.no_vung if t - x[0] < 1.0]
        if ds and t > self.cum_het: self.cum_het = t + self.cum; self._hen(t + self.cum + 0.002, self._no_som, t)

    def _no_som(self, du, t):
        """cụm bom vừa mất: nếu không quả nào tới giờ tự nổ thì ai đó đã kích (Bóng điều khiển, Đinh, Phi tiêu)"""
        t0 = du; ds = [z for z in self.mat_ls if z["t_mat"] <= t0 + self.cum]; self.mat_ls = [z for z in self.mat_ls if z["t_mat"] > t0 + self.cum]
        if not ds: return
        ds = [z for z in ds if (z["c"], z["r"], 0, 0) in z["tia_luy"]]
        tam = {z["o"] for z in ds}
        for z in ds:
            # Tâm mới không có quả nằm từ trước có thể là bom đặt lên Đinh.
            # Nếu nó nối được với cụm thì không tự quy cú nổ cho Phi tiêu.
            z["tam_an"] = any(l == 0 and r * COT + c not in tam and r * COT + c in z["lay"]
                              for c, r, l, _ in z["tia_luy"])
        # Chỉ nối các quả có đường lây. Tách vụ độc lập cùng nhịp.
        while ds:
            cum = [ds.pop()]
            for z in cum:
                for y in ds[:]:
                    if y["o"] in z["lay"] or z["o"] in y["lay"]:
                        cum.append(y)
                        ds.remove(y)
            self._xet_cum(cum, min(z["t_mat"] for z in cum))

    def _xet_cum(self, ds, t0):
        if self.tieu_cu is not None:
            for phat in self.phat_tieu:
                if phat["trung"] is None and 0 <= t0 - phat["t"] <= self.pt["cho_no"] and phat["o"] in {z["o"] for z in ds}:
                    phat["trung"] = True
                    return
        if any(z["tuoi_max"] >= self.no_som for z in ds): return               # có quả (có thể đã) tới giờ: tự nổ + lây
        if any(z["tia_cu"] for z in ds): return                                # nằm trên tia đang cháy từ trước: bị tia cũ lây
        dk = [z for z in ds if z["dk"]]
        if dk:                                                                 # Bóng điều khiển chỉ nổ khi chủ bấm Space hoặc bị lây; cụm không có quả tới giờ thì coi là chủ kích
            for z in dk:
                if z["chu"] is not None: self._sk("kich_dk", z["chu"], o=z["o"], sau=round(z["tuoi"], 3))
            return
        # Đinh: bom thả lên Đinh nổ NGAY, thường chưa kịp hiện trong danh sách bóng; chỉ thấy các quả quanh nó bị lây
        luoi = self.luoi_cu if self.luoi_t > t0 - 0.05 and self.luoi_cu is not None else self.luoi; tran = self.ts["tam"]["toi_da"]; dinh = []
        for o, w in self.dinh_gan.items():
            if -0.05 < t0 - w[0] < 1.0:
                v = chu_thap(luoi, o % COT, o // COT, self._tam_cua(w[1])[0] if w[1] is not None else tran)       # chữ thập của quả thả lên Đinh
                if any(z["o"] in v for z in ds): dinh.append((o, w))
        if dinh: o, w = max(dinh, key=lambda x: x[1][0]); self._sk("dinh_no", w[1], o=o); del self.dinh_gan[o]; return
        if self.tieu_cu is None and not any(z["tam_an"] for z in ds): self._phi_tieu(ds, t0)

    def _tieu_bay(self, ds, t):
        """Mỗi đường bay mới là một phát, kể cả khi không có quả nào nổ."""
        if ds is self.tieu_cu: return
        cu = [tuple(x[:4]) for x in self.tieu_cu or ()]
        self.tieu_cu = ds
        for x in ds:
            duong = tuple(x[:4])
            if duong in cu:
                cu.remove(duong)
                continue
            c, r, c1, r1 = map(round, duong)
            o = r * COT + c
            uv = sorted(so.id for so in self.thu_tu if so.chet is None and not so.c_nhot and so.o == o)
            so = self.so[uv[0]] if len(uv) == 1 else None
            if so: so.nghi_dung["phi_tieu"] = so.nghi_dung.get("phi_tieu", 0) + 1
            phat = dict(t=t, o=r1 * COT + c1, duong=duong, ung_vien=uv, trung=None)
            self.phat_tieu.append(phat)
            for z in self.bom.values():
                if z["o"] == phat["o"] and not z["dk"]:
                    self._kich_thich(z, t, self.goi, "tieu", tn=t + self.pt["cho_no"])
            self._sk("phi_tieu_bay", so, **phat)
            self._hen(t + self.pt["cho_no"] + self.cum, self._ket_tieu, phat)

    def _ket_tieu(self, phat, t):
        if phat["trung"] is None: phat["trung"] = False
        self._sk("phi_tieu_kq", None, **phat)


    def _phi_tieu(self, ds, t0):
        """bom nổ sớm không rõ vì sao: tìm người đứng thẳng hàng, quay mặt về nó, đường trống, trong khoảng `truoc` giây trước lúc nổ"""
        a, b = self.pt["truoc"]; tam = self.pt["tam_o"]; luoi = self.luoi_cu if self.luoi_t > t0 - 0.05 and self.luoi_cu is not None else self.luoi; uv = {}      # lưới trước lúc nổ
        for z in ds:
            for so in self.thu_tu:
                if so.chet is not None or so.td.get("phi_tieu", 0) + so.nhat.get("phi_tieu", 0) + so.nghi.get("phi_tieu", 0) <= 0: continue      # người không thể có Phi tiêu
                v = so.vt
                for j in range(len(v) - 1, -1, -1):
                    tj, o, mat = v[j]; den = v[j + 1][0] if j + 1 < len(v) else INF
                    if tj > t0 - a: continue
                    if den < t0 - b: break
                    if not mat: continue
                    c = o % COT; r = o // COT; dc, dr = VEC[mat]; ok = False
                    for q in range(1, tam + 1):
                        c += dc; r += dr
                        if not (0 <= c < COT and 0 <= r < HANG): break
                        if r * COT + c == z["o"]: ok = True; break
                        if r * COT + c in self.o_bom or (luoi is not None and luoi[r * COT + c] != "0"): break
                    if ok: uv[so.id] = so; break
        # Món chỉ nghi nhặt không có cùng trọng lượng với món mang được.
        kha_di = sorted(uv)
        co_mon = {i: x for i, x in uv.items() if x.td["phi_tieu"] or x.nhat.get("phi_tieu")}
        if co_mon: uv = co_mon
        if len(uv) == 1:
            so = next(iter(uv.values())); so.nghi_dung["phi_tieu"] = so.nghi_dung.get("phi_tieu", 0) + 1; self._sk("phi_tieu_nghi", so, o=ds[0]["o"], so_qua=len(ds), ung_vien=kha_di, luc=t0)
        else: self.dem_la["no_som_khong_ro"] += 1; self._sk("no_som_khong_ro", None, o=ds[0]["o"], ung_vien=sorted(x.ten for x in uv.values()))

    def _tich_tia(self, tia):
        moi = {(c, r, l, d if l else 0) for c, r, con, l, d in tia if con > 0}
        for z in self.tich_tia:
            z["tia_luy"].update(y for y in moi if y not in z["tia_dau"] and (y[0] == z["c"] or y[1] == z["r"]))

    def _do_tia(self, du, t):
        """đo tầm thật của quả vừa nổ từ các cánh tia: cánh kết thúc bằng ô loại 2; sau nó là sàn thì đó là tầm thật, là tường / thùng thì chỉ là mức dưới"""
        z, luoi = du; chu = z["chu"]; c0, r0 = z["c"], z["r"]; cung = self.ts["tam"]["cung_hang"]; t_no = z["t"] + z["tuoi"]
        ngang = any(x[3] != z["id"] and abs(x[0] - t_no) < cung and x[2] == r0 for x in self.no_ls); doc = any(x[3] != z["id"] and abs(x[0] - t_no) < cung and x[1] == c0 for x in self.no_ls)
        o_tia = {}; tam_no = set(); truoc = z["tia_truoc"]
        self.tich_tia.remove(z)
        del z["tia_dau"]
        for c, r, l, d in z.pop("tia_luy"):
            if l: o_tia.setdefault((c, r), []).append((l, d))
            else: tam_no.add((c, r))
        if (c0, r0) not in tam_no:
            z["tam_that"] = z["tam_duoi"] = None
            return
        that = None; duoi = 0; co = False
        for d in range(4):                                                    # hướng tia: 0 trái, 1 lên, 2 phải, 3 xuống
            if (ngang if d in (0, 2) else doc): continue
            dc, dr = VEC[d + 1]; m = 0; c, r = c0, r0; het = False
            while True:
                c += dc; r += dr; e = o_tia.get((c, r))
                if not e or (c, r) in tam_no or any(x[1] != d for x in e): break
                l = [x[0] for x in e if x[1] == d]
                if not l: break
                m += 1
                if 2 in l: het = True; break
            if m: co = True
            if m > duoi: duoi = m
            dau = (c0 + dc * m, r0 + dr * m); c = c0 + dc * (m + 1); r = r0 + dr * (m + 1); ke = (c, r)
            # cánh tới đầu (loại 2) mà ô sau nó là sàn TRỐNG TIA thì m là tầm thật. Tia mới không vẽ đè lên ô đang có tia khác (đo 060434 giây 26,34: quả tầm 9 chỉ ra 2 ô vì ô thứ 2 còn tia cũ),
            # nên ô đầu cánh / ô kế mà có tia của vụ khác (cũ hoặc cùng lúc) thì chỉ coi là mức dưới
            if het and 0 <= c < COT and 0 <= r < HANG and luoi is not None and luoi[r * COT + c] == "0" and ke not in o_tia and ke not in tam_no and ke not in truoc and dau not in truoc and dau not in tam_no \
                    and all(x[1] == d for x in o_tia[dau]) and (that is None or m > that): that = m
        # Cánh ngắn bất thường không phủ định Nước đã thấy hoặc mốc
        # tầm trước đó. Ultra có thể cho 8 hoặc 9 tuỳ nhân vật.
        san = z["tam_uoc"] if z["uoc_ng"] != GIA_DINH else 0
        if chu and chu.may and -INF < chu.ultra <= z["t"]: san = max(san, self.ts["tam"]["ultra_duoi"])
        if that is not None and that < max(duoi, san): that = None
        z["tam_that"] = that; z["tam_duoi"] = duoi if co else None
        if chu is None or chu.suc > 0 or z["pw"] > 0 or not z["chac"]: return
        if that is not None: self._moc_tam(chu, that, z["t"], DEM_DUOC)
        elif co and duoi > self._tam_cua(chu)[0] and z["t"] >= chu.tam_moc[1]: chu.tam_moc = (duoi, z["t"], DEM_DUOC)

    # ------------------------------------------------------------------ đồ trên sàn, bẫy, hiệu ứng
    def _do(self, do, t):
        moi = {(d[0], d[1]): d[2] for d in do}; cu = self.do; self.do = moi
        for w in self.mat_do[:]:
            if moi.get(w["o"]) == w["ma"]:
                for so in list(w["gan"]): self._bo_du_phong(w, so)
                self.mat_do.remove(w)
        if not cu: return
        for o, ma in cu.items():
            if moi.get(o) == ma: continue
            mon = self.ma_mon.get(ma, None if ma in self.ma_bo else "kim")
            w = dict(o=o, ma=ma, mon=mon, t=t, gan={}, no=False, dut=self.do_thieu,
                     bo={so for so in self.thu_tu if so.chet is not None})
            self.mat_do.append(w)
            self._hen(t + self.ts["nhat"]["cho"], self._mat_do, w)

    def _bo_du_phong(self, w, so):
        del w["gan"][so]
        if w["mon"] == "kim":
            so.nghi["kim"] -= 1
            if not so.nghi["kim"]: del so.nghi["kim"]

    def _huy_nhat(self, so):
        for w in self.mat_do:
            w["bo"].add(so)
            if so in w["gan"]:
                self._bo_du_phong(w, so)
                w["dut"] = True

    def _theo_do(self, t):
        for w in self.mat_do:
            c, r = w["o"]
            cx, cy = c * 40 + 20, r * 40 + 20
            w["no"] |= any(y[0] == c and y[1] == r and y[2] > 0 for y in self.tia)
            w["dut"] |= self.do_thieu or t - self.t_cu > self.ts["thoat"]["dut_mau"]
            for so in self.thu_tu:
                if so.chet is not None or so in w["bo"]: continue
                d = max(abs(so.x2 - cx), abs(so.y2 - cy))
                if t == w["t"]: d = min(d, max(abs(so.truoc[0] - cx), abs(so.truoc[1] - cy)))
                if so.minh: d = min(d, max(abs(so.px - cx), abs(so.py - cy)))
                if d > self.nhat_nghi: continue
                if so not in w["gan"]:
                    # Không mở rộng danh sách vô hạn theo người chỉ đi ngang sau khi món mất.
                    if t != w["t"] and d > self.nhat_chac: continue
                    if w["mon"] == "kim":
                        so.nghi["kim"] = so.nghi.get("kim", 0) + 1
                        so.t_het_kim = None
                w["gan"][so] = min(w["gan"].get(so, INF), d)

    def _nguoi_sat(self, w):
        sat = [so for so, d in w["gan"].items() if d <= self.nhat_chac + self.ts["nhat"]["bien_px"]]
        return sat[0] if len(sat) == 1 and w["gan"][sat[0]] <= self.nhat_chac else None

    def _mat_do(self, w, t):
        if w not in self.mat_do: return
        self.mat_do.remove(w)
        c, r = w["o"]
        o = r * COT + c
        ts = self.ts["nhat"]
        no = w["no"] or any(abs(t0 - w["t"]) < ts["gan_no"] and o in v for t0, v in self.no_vung)
        gan = w["gan"]
        if not gan and not no: self.dem_la["mat_do_khong_ro"] += 1
        chu = self._nguoi_sat(w) if not no and not w["dut"] else None
        for so, d in list(gan.items()):
            self._bo_du_phong(w, so)
            if chu is so or (chu is None and (not no or d <= self.nhat_chac + ts["bien_px"] or w["dut"])):
                self._nhat(so, w["ma"], w["t"], chu is so)

    def _nhat(self, so, ma, t, chac):
        if not chac and ma in (self.ma_nuoc, self.ma_ultra):
            self._sk("nghi_nhat", so, ma=ma)
            return
        if ma in (3, 13): del so.v_ls[:]                                       # Giày / Quỷ đỏ: tốc sắp đổi, đo lại
        if ma == self.ma_nuoc: so.nuoc.append(t); return
        if ma == self.ma_ultra: so.ultra = t; return
        mon = self.ma_mon.get(ma)
        if mon is None:
            if ma in self.ma_bo: return
            mon = "kim"; chac = False                                          # món lạ: coi như CÓ THỂ là Kim
        if mon == "kim" and chac:
            cam = self.ts["nhat"]["kim_cam_toi_da"]["may" if so.may else "nguoi"]
            if cam is not None and so.td.get("kim", 0) + so.nhat.get("kim", 0) - so.da["kim"] >= cam: chac = False       # đang cầm đủ trần: nhặt thêm có thể không được cộng -> chỉ ghi vào 'nghi'
        z = so.nhat if chac else so.nghi; z[mon] = z.get(mon, 0) + 1
        if mon == "kim": so.t_het_kim = None
        self._sk("nhat", so, mon=mon, ma=ma, chac=chac)

    def _bay(self, ds, t, dau=False):
        moi = {}
        for b in ds:
            c, r = struct.unpack_from("<2i", b, 0); k = (c, r, chuoi(b, 8) or "?", chuoi(b, 0x20) or "")
            moi[k] = 1
            if k not in self.bay and not dau:
                mon = self.loai_bay.get(k[2]); so = self.so.get(k[3])
                if mon == "dinh": self.dinh_gan[r * COT + c] = (t, so)
                if mon is not None and so is not None: so.da[mon] += 1; self._sk("mon", so, mon=mon, o=r * COT + c)
        self.bay = moi

    def _loi_hieu_ung(self, hu, t):
        """Chỉ ghép dòng rỗng khi có dấu không cứu rõ ID ở mẫu lân cận.
        Giữ nghi nếu có tên hình cứu hoặc người có thể mang pet."""
        loi = {}
        if not hu: return loi
        for h in hu:
            i, hinh, gio, kieu = h
            if hinh and hinh.endswith(self.hinh_khac) and i and i != "?":
                self.dau_khac[gio, kieu] = t
            elif not hinh or hinh == "?" or (i in ("?", "", None) and any(k in hinh for k in self.hinh_cuu)):
                i = i or "?"
                # Dòng trống nhưng có ID không được xoá bằng giờ của người khác.
                k = (gio, kieu) if gio and i == "?" and not hinh else None
                loi[i] = loi.get(i, ()) + (k,)
        if hu is not self.hu_cu and hu != self.hu_cu and self.dau_khac:
            for so in self.thu_tu:
                for w in reversed(so.luot):
                    if t - w.get("ra", t) > self.ts["thoat"]["sua_muon"]: break
                    if not w.get("mo"): continue
                    for k, luc in list(w["mo"].items()):
                        if self._khop_dau_khac(so, k, luc): del w["mo"][k]
                    if not w["mo"] and w.get("e"): self._xep_thoat((so, w), t)
        return loi

    def _khop_dau_khac(self, so, k, t):
        return (k in self.dau_khac and so.may and not self._pet(so)[1]
                and abs(self.dau_khac[k] - t) <= self.ts["thoat"]["ghep_flash"])

    def _nghi_pet(self, so, loi, t):
        for w in reversed(so.luot):
            if t - w.get("ra", t) > self.ts["thoat"]["sua_muon"]: break
            if w["pet"] or w.get("chet"): continue
            for k in loi: w.setdefault("mo", {})[k] = t
            if w.get("mo") and w.get("e"): self._xep_thoat((so, w), t)

    def _hieu_ung(self, hu, t, dau=False):
        roi = set()
        for h in hu:
            k = (h[0], h[1], h[2]); roi.add(k)
            if dau or k in self.hu_roi or not h[1] or "ShieldFlash" in h[1]: continue
            self.hu_roi.add(k)
            so = self.so.get(h[0])
            if so is None: continue
            if any(x in h[1] for x in self.hinh_cuu):
                self._pet_cuu(so, t, h[2])
            elif any(x in h[1] for x in self.hinh_sm): so.het["superman"] = t + self.dh["superman"]
            elif "Ginseng" not in h[1]: so.hu_la.add(h[1])
        self.hu_roi.update(roi)

    # ------------------------------------------------------------------ xuất
    def _pet(self, so):
        """-> (tên pet, lượt tối đa, độ chắc)"""
        p = self.ts["pet"]; tran = so.td.get("pet_luot", 0)                    # trần lượt theo chế độ / túi riêng (máy: 0)
        if tran <= 0 and not so.ma_pet: return "không có / không cứu", 0, DEM_DUOC if "pet_luot" in so.biet else GIA_DINH
        if so.ma_pet == "?cuu": return "pet cứu (thấy hiệu ứng cứu)", max(tran, p["chua_ro"]["luot"]), DEM_DUOC
        if so.ma_pet:
            for ma, z in p["ma"].items():
                if ma in so.ma_pet: return z["ten"], min(z["luot"], tran), DOC_THANG
            return "pet lạ " + so.ma_pet, min(p["chua_ro"]["luot"], tran), GIA_DINH
        return p["chua_ro"]["ten"], min(p["chua_ro"]["luot"], tran), GIA_DINH

    def _kim(self, so):
        """-> (còn ít nhất, còn tối đa)"""
        co = so.td.get("kim", 0) + so.nhat.get("kim", 0) - so.da["kim"]
        if co < 0: co = 0
        # Trần mang và món nhặt suy đoán không tạo ra cận dưới.
        it = so.td["kim"] - so.da["kim"] - so.nghi_dung.get("kim", 0) if "kim" in so.biet and so.du_mau else 0
        if it and (so.c_nhot or so.sot or any("ra" in w and not w.get("e") for w in so.luot)): it = 0
        return (it if it > 0 else 0), co + so.nghi.get("kim", 0)

    def _du_mau(self, so, t):
        return (so.du_mau and so.du_hu and not self.do_thieu and so.lan_cu == self.now
                and not so.sot and so.t_lech < 0 and t - self.now <= self.ts["thoat"]["dut_mau"]
                and (not so.c_nhot or (so.luot[-1]["du"] and not so.luot[-1].get("mo"))))

    def het_kim(self, so):
        return self._du_mau(so, self.now) and self._kim(so)[1] == 0

    def _kip_cuu(self, so):
        """Ước lượng lại từ vị trí hiện tại. Thiếu đội hoặc vị trí thì chưa kết luận."""
        m = self.minh
        if so.doi is None or m is None or m.lan_cu != self.now or so.lan_cu != self.now: return None
        # Đi bốn hướng. Dùng quãng đường ngắn nhất trên sân trống cho đồng đội.
        def cach(x):
            return max(0, abs(x.px - so.px) - self.ban_px) + max(0, abs(x.py - so.py) - self.ban_px)
        toi = INF if m.chet is not None or m.c_nhot else cach(m) / self._v(m)
        ro = True
        for x in self.thu_tu:
            if x is so or x is m: continue
            if x.doi is not None and x.doi != so.doi: continue
            if x.doi is None or x.lan_cu != self.now:
                ro = False
                continue
            if x.chet is not None or not x.c_song or x.c_nhot: continue
            if cach(x) / self._v(x) <= toi + self.ts["thoat"]["bien_cuu"]: return True
        return False if ro else None

    def co_cuu(self, so, t=None):
        """Đọc nhanh cả hai cờ cùng nhịp, không cần dựng toàn bộ bảng món."""
        if t is None: t = self.now
        du = self._du_mau(so, t)
        kim = du and self._kim(so)[1] == 0
        truot = (so.c_nhot and t - so.t_nhot > self.ts["pet"]["pet_tre"]
                 and not so.luot[-1]["pet"])
        c1 = bool(kim and so.chet is None and so.c_song and (self._pet(so)[1] <= so.pet_da or truot))
        kip = self._kip_cuu(so)
        return dict(du_mau=du, het_kim=kim, het_han_c1=c1, dong_doi_kip_cuu=kip,
                    het_han=c1 and kip is False)

    def xem(self, id, now=None):
        so = self.so.get(id) if not isinstance(id, So) else id
        if so is None: return None
        t = self.now if now is None else now; td = so.td
        mon = {}
        for k in DO_CUU + DO_DANH:
            tran = td.get(k, 0) + so.nhat.get(k, 0); da = so.da[k]; them = so.nghi.get(k, 0); nd = so.nghi_dung.get(k, 0)
            biet = k in so.biet and so.du_mau and k not in so.thieu
            it = max(td[k] - da - nd, 0) if biet and k not in ("phi_tieu", "khoan", "tang_hinh", "bong_dk", "lo_xo") else 0
            chac = KHONG_DOC if k in so.thieu else GIA_DINH if not so.du_mau or nd else CHAC_DA[k]
            mon[k] = {"da": da, "nghi_dung": nd, "con": it, "con_toi_da": max(tran - da, 0) + them, "toi_da": tran, "nghi_nhat": them,      # con = còn ÍT NHẤT, con_toi_da = còn NHIỀU NHẤT (dùng số này khi tính an toàn)
                      "chac": chac, "biet_ton_dau": k in so.biet, "chac_con": DEM_DUOC if biet and not (nd or them or so.nhat.get(k)) else GIA_DINH}
        mon["phi_tieu"]["da"] = None                                          # không có dấu đọc thẳng; nghi_dung = số lần bom nổ sớm quy cho người này
        kim_it, kim_nhieu = self._kim(so); ten_pet, luot, chac_pet = self._pet(so); pet_con = max(luot - so.pet_da, 0)
        mon["kim"]["con"], mon["kim"]["con_toi_da"] = kim_it, kim_nhieu
        co = self.co_cuu(so, t)
        song = so.chet is None and bool(so.c_song)
        khien_con = sum(mon[k]["con_toi_da"] for k in ("khien", "khien_doi", "khien_tu_dong"))
        dh = {k: round(v - t, 3) for k, v in so.het.items() if v > t}
        dh_chac = {k: KHONG_DOC if k in so.thieu else DOC_THANG if k in ("khien", "radar") else GIA_DINH for k in dh}
        tam, tam_chac = self._tam_cua(so); vd = self.toc_do(so); nac = None if vd is None else round(vd / 33.3, 1)
        return {"id": so.id, "ten": so.ten, "loai": "minh" if so.minh else "may" if so.may else "nguoi", "doi": so.doi, "song": song, **co,
                "pet": {"ten": ten_pet, "ma": so.ma_pet, "da_cuu": so.pet_da, "con_toi_da": pet_con, "chac": chac_pet},
                "do_cuu": {k: mon[k] for k in DO_CUU}, "do_danh": {k: mon[k] for k in DO_DANH},
                "het_khien": khien_con == 0, "het_pet": pet_con == 0,
                "het_sach": co["het_han"] and pet_con == 0 and khien_con == 0,
                "lop_do": khien_con + kim_nhieu + pet_con + (1 if so.thu else 0),
                "nhot": {"lan": so.lan_nhot, "game_dem": so.nhot_game, "dang": bool(so.c_nhot), "da_s": round(t - so.t_nhot, 3) if so.c_nhot else None, "kim": so.da["kim"], "pet": so.pet_da, "ban_cuu": so.ban_cuu,
                         "khac": so.khac, "sot": so.sot, "lot_mau": [dict(w) for w in so.lot],
                         "tong": so.lan_nhot + so.sot, "tu_thoat": so.tu_thoat},
                "chi_so": {"toc": {"gia_tri": so.toc, "chac": DOC_THANG, "do_px_s": None if vd is None else round(vd, 1), "do_nac": nac, "lech": nac is not None and abs(nac - so.toc) >= 0.6},      # lech: ô nhớ khác tốc đo -> tin tốc đo
                           "tam": {"gia_tri": tam, "chac": tam_chac},
                           "bom": {"gia_tri": so.bong if so.bong > 0 else so.bom_max, "chac": DOC_THANG if so.bong > 0 else DEM_DUOC, "dang_nam": len(so.bom_song), "dinh_quan_sat": so.bom_max, "suc_chua": so.bong or None},
                           "thu": {"gia_tri": so.thu, "chac": DOC_THANG}},
                "dong_ho": dh, "chac_dong_ho": dh_chac, "thieu": sorted(so.thieu), "khien_loai": so.kh_loai, "nhat": dict(so.nhat), "nghi": dict(so.nghi), "nghi_dung": dict(so.nghi_dung), "hieu_ung_la": sorted(so.hu_la)}

    def tat_ca(self, now=None): return [self.xem(so, now) for so in self.thu_tu]

    def dong_ho(self, now=None):
        """một bảng cho mọi hiệu ứng có giờ của mọi người (pro_nen_tang C4): [(tên, id, cái gì, giây còn)] xếp theo giây còn. Cái gì: khien, bat_tu, sam, superman, radar, nhay, keo, nguyen, tang_hinh"""
        t = self.now if now is None else now
        return sorted(((so.ten, so.id, k, round(v - t, 3)) for so in self.thu_tu for k, v in so.het.items() if v > t), key=lambda z: z[3])

    def bang(self, now=None):
        """bảng chữ: mỗi người vài dòng"""
        ra = []
        for x in self.tat_ca(now):
            c = x["chi_so"]; n = x["nhot"]
            ra.append(f"{x['ten']} ({x['loai']}{'' if x['song'] else ', ĐÃ GỤC'}) · tốc {c['toc']['gia_tri']}" + (f" (ĐO {c['toc']['do_nac']})" if c["toc"]["lech"] else "") + f" · tầm {c['tam']['gia_tri']} [{c['tam']['chac']}] · bom {c['bom']['gia_tri']} [{c['bom']['chac']}]"
                      f"{' · cưỡi ' + c['thu']['gia_tri'] if c['thu']['gia_tri'] else ''} · pet {x['pet']['ten']}: cứu {x['pet']['da_cuu']}, còn ≤ {x['pet']['con_toi_da']} [{x['pet']['chac']}]")
            kim = "HẾT KIM" if x["het_kim"] else "có thể còn Kim" if x["du_mau"] else "thiếu mẫu Kim"
            kip = {True: "kịp", False: "không kịp", None: "chưa rõ"}[x["dong_doi_kip_cuu"]]
            ra.append("    đồ cứu: " + " · ".join(f"{TEN_MON[k]} dùng {v['da']}, còn {v['con']}" + (f"–{v['con_toi_da']}" if v["con_toi_da"] != v["con"] else "") + f" [{v['chac']}]" for k, v in x["do_cuu"].items())
                      + f" → {kim}, C1 {x['het_han_c1']}, đồng đội cứu {kip}, hết hẳn {x['het_han']}, hết sạch {x['het_sach']}")
            ra.append(f"    nhốt {n['lan']} lần (game đếm {n['game_dem']}): Kim {n['kim']}, pet {n['pet']}, bạn cứu {n['ban_cuu']}, khác {n['khac']}" + (f", SÓT {n['sot']}" if n["sot"] else ""))
            ra.append("    đồ đánh / chạy: " + " · ".join(f"{TEN_MON[k]} " + (f"nghi {v['nghi_dung']}" if v["da"] is None else f"{v['da']}") + f" (còn {v['con']}" + (f"–{v['con_toi_da']}" if v["con_toi_da"] != v["con"] else "") + ")"
                                                         for k, v in x["do_danh"].items() if v["da"] or v["nghi_dung"] or v["toi_da"]))
            if x["dong_ho"]: ra.append("    đồng hồ còn: " + ", ".join(f"{k} {v:.2f} s" for k, v in x["dong_ho"].items()))
            if x["nhat"] or x["nghi"]: ra.append(f"    nhặt chắc {x['nhat']} · chưa chắc {x['nghi']}")
        return "\n".join(ra)

    def mau_ho_so(self, loai=None):
        """{(chế độ, loại, id): {"loai", "mau": {...}, "dem": {...}}} cho HoSo.cong_tran (không gồm mình)"""
        ra = {}
        for so in self.thu_tu:
            if so.minh: continue
            x = self.xem(so)
            nguon = "may" if so.may else "bot" if so.id in self.px_ts["bot_id"] else "nguoi"
            nguon = (loai or {}).get(so.id, nguon)
            key = (self.che_do, nguon, so.id)
            ra[key] = {"loai": nguon, "ten": so.ten, "id": so.id, "mau": so.mau,
                          "dem": {"nhot": so.lan_nhot, "kim": so.da["kim"], "pet": so.pet_da, "ban_cuu": so.ban_cuu, "chet": so.chet is not None, "khien": so.da["khien"] + so.da["khien_tu_dong"], "khien_doi": so.da["khien_doi"],
                                  "lo_xo": so.da["lo_xo"], "bom_max": so.bom_max, "tam": x["chi_so"]["tam"]["gia_tri"], "toc": so.toc}}
        return ra


# ---------------------------------------------------------------------- hồ sơ đối thủ (cộng dồn nhiều trận)
def phan_vi(ds, q):
    ds = sorted(ds)
    if not ds: return None
    k = (len(ds) - 1) * q; a = int(k); b = min(a + 1, len(ds) - 1)
    return round(ds[a] + (ds[b] - ds[a]) * (k - a), 3)


def ten_file(ten):
    s = unicodedata.normalize("NFKD", (ten or "khong_ten").replace("đ", "d").replace("Đ", "D")); s = "".join(c for c in s if not unicodedata.combining(c))
    return re.sub(r"[^A-Za-z0-9]+", "_", s).strip("_") or "khong_ten"


def tom_tat(tran, ts=None):
    """tóm tắt các mẫu thô của nhiều trận -> số dùng được (phân vị nhanh, không lấy trung bình: pro_tan_cong C3, pro_nen_tang F2)"""
    p = (ts or TS)["phan_xa"]; px = [m for z in tran.values() for m in z["mau"]["px"]]; ra = {"so_tran": len(tran)}
    hop_le = [m for m in px if m["tre"] is not None and m["tre"] >= p["trung_hop"] and m["ci"] and m["cn"]]
    def nhom(ds): v = [m["tre"] for m in ds]; return {"n": len(v), "p20": phan_vi(v, 0.2), "p25": phan_vi(v, 0.25), "tv": phan_vi(v, 0.5), "p75": phan_vi(v, 0.75)}
    ra["phan_xa"] = {"_": "quan sát theo gói, chưa trừ trễ mạng, tới đổi hướng CÓ ÍCH (ra khỏi vùng nổ nhanh hơn); chỉ lấy mẫu cần né, bỏ trễ < %.2f s" % p["trung_hop"],
                     "tat_ca": nhom(hop_le), "so_mau_tho": len(px), "da_tru_tre": nhom([dict(m, tre=m["phan_xa"]) for m in hop_le if m.get("phan_xa") is not None]), "khong_kip": sum(1 for m in px if m["cn"] and (m["tre"] is None or not m["ci"]) and m["kq"] == "dinh")}
    for l in ("goc", "noi", "cau", "dk", "tieu", "dinh", "tia"):
        for th in ("dung", "chay", "ep"):
            v = [m for m in hop_le if m["l"] == l and m["th"] == th]
            if v: ra["phan_xa"][f"{l}/{th}"] = nhom(v)
    v = [m["rv"] for m in px if m["rv"] is not None and m["tr"] is not None and not m["sv"]]
    ra["roi_vung"] = {"_": "giây tới lúc thân ra khỏi vùng trước nổ", "n": len(v), "p25": phan_vi(v, 0.25), "tv": phan_vi(v, 0.5), "p75": phan_vi(v, 0.75), "p90": phan_vi(v, 0.9)}
    v = [m["rv"] for m in px if m["rv"] is not None and m["tr"] is not None and not m["sv"] and m["cm"]]
    ra["roi_vung_bom_minh"] = {"_": "như trên, chỉ bom của MÌNH (số đo tay cũ với máy Cực khó: trung vị 0,23 s, SO_DO mục I)", "n": len(v), "p25": phan_vi(v, 0.25), "tv": phan_vi(v, 0.5), "p75": phan_vi(v, 0.75)}
    re_ = {}
    for m in hop_le: re_[m["pu"]] = re_.get(m["pu"], 0) + 1
    ra["huong_ne"] = re_
    ep = [m for m in hop_le if m["lr"] <= 2 and m["xm"] is not None]
    ra["bi_ep"] = {"_": "lúc chỉ còn <= 2 lối: chạy ra xa mình hay về phía mình", "n": len(ep), "xa_minh": sum(1 for m in ep if m["xm"]), "ve_phia_minh": sum(1 for m in ep if not m["xm"])}
    kq = {}
    for m in px:
        if m["tr"]: kq[m["kq"]] = kq.get(m["kq"], 0) + 1
    ra["con_trong_vung_luc_no"] = kq
    kh = [m for z in tran.values() for m in z["mau"]["kh"]]; tt = [m["tt"] for m in kh if m["tt"] is not None]; sk = [m["kt"] for m in kh if m["kt"] is not None]
    ra["khien"] = {"n": len(kh), "bat_truoc_tia": {"n": len(tt), "p25": phan_vi(tt, 0.25), "tv": phan_vi(tt, 0.5), "p75": phan_vi(tt, 0.75)}, "bat_thua": sum(1 for m in kh if m["tt"] is None),
                   "sau_kich_thich": {"n": len(sk), "tv": phan_vi(sk, 0.5)}, "ngay_sau_thoat": sum(1 for m in kh if m["st"] is not None)}
    km = [m for z in tran.values() for m in z["mau"]["kim"]]; v = [m["s"] for m in km if m["nho"] == "kim"]; gan = [m["s"] for m in km if m["nho"] == "kim" and m["mp"] is not None and m["mp"] < 80]
    xa = [m["s"] for m in km if m["nho"] == "kim" and m["mp"] is not None and m["mp"] >= 80]; sau = [m["sau"] for m in km if m.get("sau") is not None]
    ra["thoat_nhot"] = {"n": len(km), "loai": {k: sum(1 for m in km if m["nho"] == k) for k in ("kim", "nghi_kim", "pet", "ban_cuu", "khac", "chet")}, "kim_sau_s": {"n": len(v), "p25": phan_vi(v, 0.25), "tv": phan_vi(v, 0.5), "p75": phan_vi(v, 0.75)},
                        "kim_khi_minh_sat_duoi_80px": {"n": len(gan), "tv": phan_vi(gan, 0.5)}, "kim_khi_minh_xa": {"n": len(xa), "tv": phan_vi(xa, 0.5)},
                        "sau_1s": {"_": "px lại gần (âm) / ra xa (dương) mình 1 giây sau khi thoát", "n": len(sau), "lai_gan": sum(1 for x in sau if x < -20), "ra_xa": sum(1 for x in sau if x > 20), "tv": phan_vi(sau, 0.5)}}
    nh = [m for z in tran.values() for m in z["mau"]["nhay"]]; ra["lo_xo"] = {"lan": len(nh), "so_cai": sum(m["k"] for m in nh), "luc_dang_bi_ep": sum(1 for m in nh if m["kt"] is not None)}
    th = [m["dung"] for z in tran.values() for m in z["mau"]["thu"]]; ra["roi_thu_dung_yen"] = {"n": len(th), "tv": phan_vi(th, 0.5), "it_nhat": min(th) if th else None}
    return ra


class HoSo:
    """nao_pro/ho_so/<che_do>_<loai>_<id>.json: mẫu thô từng trận + tóm tắt. Cộng lại cùng một trận thì THAY, không cộng đôi. Mẫu của máy / bot / người để riêng theo 'loai'"""
    def __init__(self, thu_muc=None): self.d = thu_muc or os.path.join(D, "..", "nao_pro", "ho_so")

    def duong(self, ten):
        """2 nick khác nhau mà bỏ dấu ra cùng tên file thì nick sau thêm mã băm"""
        f = os.path.join(self.d, ten_file(ten) + ".json")
        try:
            with open(f, encoding="utf-8") as g:
                if json.load(g).get("ten") != ten: f = os.path.join(self.d, "%s_%08x.json" % (ten_file(ten), zlib.crc32(ten.encode("utf-8"))))
        except (OSError, ValueError): pass
        return f

    def nap(self, ten):
        try:
            with open(self.duong(ten), encoding="utf-8") as f: h = json.load(f)
            return h if h.get("ten") == ten else None
        except (OSError, ValueError): return None

    def cong(self, ten, loai, tran, mau, dem, che_do="may", id_nguoi=None):
        if not id_nguoi: raise ValueError("Hồ sơ cần ID")
        ten_hien = ten
        ten = f"{che_do}_{loai}_{id_nguoi}"
        h = self.nap(ten) or {"ten": ten, "loai": loai, "tran": {}}
        h.update(ten_hien=ten_hien, id=id_nguoi, che_do=che_do)
        h["tran"][tran] = {"che_do": che_do, "dem": dem, "mau": mau}
        giu = TS["ho_so"]["giu_tran"]
        for k in sorted(h["tran"])[:-giu]: del h["tran"][k]
        h["cap_nhat"] = time.strftime("%Y-%m-%d %H:%M"); h["tom_tat"] = tom_tat(h["tran"])
        os.makedirs(self.d, exist_ok=True); f = self.duong(ten); tam = f + ".dang_ghi"
        with open(tam, "w", encoding="utf-8") as g: json.dump({k: h[k] for k in ("ten", "ten_hien", "id", "che_do", "loai", "cap_nhat", "tom_tat", "tran")}, g, ensure_ascii=False, separators=(",", ":"))
        os.replace(tam, f); return h

    def cong_tran(self, sd, tran, loai=None):
        """cộng mọi đối thủ của 1 trận. loai: ghi đè loại cho người (vd {id_tap: "bot"}); mẫu bot không bao giờ trộn vào hồ sơ người"""
        ra = {}
        for key, z in sd.mau_ho_so(loai).items():
            ra[key] = self.cong(z["ten"], z["loai"], tran, z["mau"], z["dem"], sd.che_do, z["id"])
        return ra
