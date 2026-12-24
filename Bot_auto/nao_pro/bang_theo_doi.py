"""BẢNG THEO DÕI: hai cửa sổ cạnh game HLM36, một tiến trình: ĐỊCH (thông số bước 1, mon/so_dich.py) và MÌNH (chỉ số, túi, bảng di chuyển). CHỈ ĐỌC FILE: không nối game, không gửi phím / chuột, không giành tiêu điểm.

    PY nao_pro/bang_theo_doi.py                          theo dõi trực tiếp (mở trước hay giữa trận đều được, tự sang trận mới)
    PY nao_pro/bang_theo_doi.py --xem FILE [--tu 60]     phát lại một bản ghi theo giờ thật, từ giây trận 60
    PY nao_pro/bang_theo_doi.py --xem FILE --tu 60 --png RA.png     vẽ đúng giây đó ra RA_dich.png + RA_minh.png rồi thoát (để kiểm giao diện)

Trực tiếp lấy từ SONG (dieu_phong.BoGhiGac chép mỗi dòng bản ghi ra đó, không nén). Cửa sổ treo hay tắt cũng không ảnh hưởng bot.
Kéo cửa sổ đi đâu thì lần mở sau nằm ở đó. Đóng một cửa sổ thì cửa sổ kia vẫn chạy, đóng cả hai mới thoát.
Số đọc thẳng từ bộ nhớ hiện bình thường; số suy ra hiện "≤ n" (còn NHIỀU NHẤT n) vì game không cho thấy túi của địch.
"""
import argparse, gzip, os, sys, threading, time
D = os.path.dirname(os.path.abspath(__file__)); BA = os.path.dirname(D)
sys.path[:0] = [BA, os.path.join(BA, "do_dac"), os.path.join(BA, "nao")]
from mon import so_dich
import cua_so as cs

SONG = "/private/tmp/hlm36_truc_tiep.jsonl"
ICON = os.path.join(D, "mau", "icon")
DO_TRE = os.environ.get("BANG_DO")      # tên file: ghi trễ (giây) từ lúc bot đọc mẫu tới lúc vẽ xong, mỗi lần vẽ một dòng. Chỉ để đo
W, H, YD = 540, 880, 252      # hai cửa sổ cùng cỡ để đứng cạnh nhau. YD: cửa sổ MÌNH, phần trên (chỉ số, túi) vẽ thưa, phần dưới (di chuyển) vẽ dày
O_BAN = 30      # cạnh một ô trên bàn thu nhỏ
NHIP_DUOI, NHIP_TREN = 12, 4      # số lần vẽ mỗi giây; không có mẫu mới thì không vẽ
VIEC = {"cho": "Rình / chờ gốc", "mua": "Múa thả bom", "noi": "Nối bom", "farm": "Phá thùng", "nhat": "Nhặt đồ", "don": "Ra đòn", "ra_kip": "Lách rồi kích", "cham": "Tới chạm địch", "dinh": "Đinh lướt",
        "khoan": "Khoan thùng", "day": "Đẩy thùng", "nem": "Ném Phi tiêu", "cuu_nguy": "Cứu nguy", "nhay": "Nhảy Lò xo"}
KQ = {"nhot": "NHỐT", "mat_khien": "mất khiên", "gap_khien": "gặp khiên", "thoat": "hụt"}
MON_KQ = {"kip": "Bóng điều khiển", "dinh": "Đinh", "nem": "Phi tiêu"}
TUI = (("needle", "kim"), ("shield", "khien"), ("tshield", "khien_doi"), ("autoshield", "khien_tu_dong"), ("cautoshield", "khien_tu_dong_doi"), ("spring", "lo_xo"),
       ("pin", "dinh"), ("dart", "phi_tieu"), ("remote", "bong_dk"), ("glue", "keo"), ("trap", "bay_chuot"), ("banana", "vo_chuoi"), ("drill", "khoan"), ("ginseng", "sam"), ("radar", "radar"), ("scanner", "kinh_soi"))
TEN_O = dict(TUI)      # mã món trong ô 1-8 (sự kiện vao_tran) -> tên icon
CAM_RANK = ("khien_tu_dong", "khien_tu_dong_doi")
O_DICH = ("kim", "khien", "khien_doi", "khien_tu_dong", "lo_xo", "dinh", "phi_tieu", "bong_dk", "keo", "bay_chuot", "vo_chuoi", "tang_hinh")
NGAN = {"kim": "Kim", "khien": "Khiên", "khien_doi": "K.đội", "khien_tu_dong": "K.auto", "khien_tu_dong_doi": "K.a.đôi", "lo_xo": "Lò xo", "dinh": "Đinh", "phi_tieu": "Tiêu", "bong_dk": "ĐK", "keo": "Keo",
        "bay_chuot": "Bẫy", "vo_chuoi": "Chuối", "tang_hinh": "T.hình", "radar": "Radar", "kinh_soi": "Kính", "pet": "Pet", "khoan": "Khoan", "sam": "Sâm"}
TEN_DAI = {**NGAN, "khien_doi": "Khiên đội", "khien_tu_dong": "Khiên tự động", "phi_tieu": "Phi tiêu", "bong_dk": "Bóng ĐK", "keo": "Keo dính", "bay_chuot": "Bẫy chuột", "vo_chuoi": "Vỏ chuối", "tang_hinh": "Tàng hình"}
DONG_HO = (("bat_tu", "Bất tử", 1.0, (1.0, 0.82, 0.25)), ("khien", "Khiên", 5.0, (0.30, 0.75, 1.0)), ("superman", "Siêu nhân", 12.0, (1.0, 0.45, 0.35)))
MAY = ((1.0, 0.52, 0.20), (0.93, 0.36, 0.72), (0.25, 0.78, 0.90), (0.95, 0.83, 0.25), (0.65, 0.55, 1.0), (0.6, 0.85, 0.4), (0.9, 0.5, 0.5))
TRANG, MO, XANH, DO, VANG = (0.95, 0.97, 1), (0.58, 0.64, 0.74), (0.35, 0.9, 0.5), (1, 0.38, 0.36), (1, 0.82, 0.3)


# ===================== nguồn =====================
class _Duoi:
    """file đang được ghi, đọc như file thường: hết dữ liệu thì chờ, file bị làm mới (trận mới) thì báo hết"""
    def __init__(self, ten): self.f = open(ten, encoding="utf-8"); self.ma = os.fstat(self.f.fileno()).st_ino; self.ten = ten; self.dem = ""
    def readline(self):
        while True:
            self.dem += self.f.readline()
            if self.dem.endswith("\n"): d, self.dem = self.dem, ""; return d
            try: st = os.stat(self.ten); moi = st.st_ino != self.ma or st.st_size < self.f.tell()
            except OSError: moi = True
            if moi: return ""
            time.sleep(0.01)
    def __enter__(self): return self
    def __exit__(self, *a): self.f.close()


class _GzipSong:
    """phat_lai mở file bằng gzip.open hai lần: lượt "rb" tìm dữ liệu ghi muộn (trực tiếp thì không có), lượt "rt" đọc từng dòng"""
    @staticmethod
    def open(ten, kieu="rb", **k):
        if ten != SONG: return gzip.open(ten, kieu, **k)
        import io
        return io.BytesIO() if "b" in kieu else _Duoi(ten)


so_dich.gzip = _GzipSong


class TheoDoi:
    """đọc nguồn ở luồng riêng, giữ sổ địch + phím + quyết định mới nhất"""
    def __init__(self): self.khoa = threading.Lock(); self.moi_tran(); self.loi = ""

    def moi_tran(self):
        self.sd = None; self.s = {}; self.phim = set(); self.qd = {}; self.t_qd = 0; self.kq = []; self.dinh = 0; self.xong = False; self.cu_nhot = False; self.t_may = 0.0; self.px = {}; self.o_do = (); self.dem = getattr(self, "dem", 0) + 1

    def nhan(self, s, ev):
        with self.khoa:
            self.dem += 1      # có tin mới thì cửa sổ mới vẽ lại
            if ev is not None:
                if "phim" in ev and "sk" not in ev:
                    ma, xuong = ev["phim"]; (self.phim.add if xuong else self.phim.discard)(ma)
                elif ev["sk"] == "qd": self.qd, self.t_qd = ev, ev["t"]
                elif ev["sk"] == "vao_tran": self.o_do = ev.get("o_do") or ()
                elif ev["sk"] == "pro_mon_kq":
                    v = [k for k in (ev.get("kq") or {}).values() if k in KQ]; tot = next((k for k in ("nhot", "mat_khien", "gap_khien", "thoat") if k in v), None)
                    self.kq = (self.kq + [(ev["gio"], MON_KQ.get(ev["kieu"], ev["kieu"]), KQ[tot] if tot else "không trúng ai", tot in ("nhot", "mat_khien"))])[-4:]
                return
            if not s.get("nguoi") or s.get("man") != 4: self.xong = self.sd is not None; return      # giữ nguyên hình cuối trận
            self.xong = bool(s.get("xong"))
            if self.sd is None or s["gio"] + 5 < self.s.get("gio", 0):
                nguoi = [n for n in s["nguoi"] if not n["minh"]]
                self.sd = so_dich.SoDich("may" if nguoi and all((n["ma"] or "").startswith("N") for n in nguoi) else "rank"); self.dinh = 0; self.kq = []; self.px = {}
            self.sd.nhip(s); self.s = s; self.t_may = time.perf_counter()
            m = next((n for n in s["nguoi"] if n["minh"]), None)
            if m: self.dinh += bool(m["nhot"]) and not self.cu_nhot; self.cu_nhot = bool(m["nhot"])

    def chay(self, file, tu=0.0, that=True, dung_o=False):
        """phát một nguồn tới hết. that = chờ đúng giờ (bản ghi); dung_o = dừng ngay khi tới giây `tu`"""
        goc = None
        for s, ev in so_dich.phat_lai(file):
            if ev is not None: s = s or {}
            elif s.get("man") == 4 and s.get("gio", 0) >= tu and not s.get("xong"):
                if dung_o: self.nhan(s, ev); return
                if that:
                    now = time.perf_counter(); goc = now - s["t"] if goc is None else goc
                    if s["t"] + goc > now: time.sleep(s["t"] + goc - now)
            self.nhan(s, ev)

    def truc_tiep(self):
        while True:
            try:
                if os.path.exists(SONG): self.chay(SONG, that=False)
            except (ValueError, OSError, KeyError, TypeError) as e: self.loi = f"{type(e).__name__}: {e}"
            with self.khoa: self.moi_tran()
            time.sleep(0.3)

    def khung(self):
        with self.khoa:
            if self.sd is None or not self.sd.thu_tu: return None
            s = self.s; ds = self.sd.tat_ca(); doi_minh = next((x["doi"] for x in ds if x["loai"] == "minh"), None)
            for x in ds:
                if x["loai"] != "minh" and x["doi"] is not None and x["doi"] == doi_minh: x["loai"] = "ban"      # đồng đội: không phải địch
            vt = {n["id"]: n for n in s["nguoi"] or ()}
            for so in self.sd.thu_tu:
                v = [m for m in so.mau["px"] if m["tre"] is not None and m["tre"] >= self.sd.px_ts["trung_hop"] and m["ci"] and m["cn"]]
                if v and len(v) != self.px.get(so.id, {}).get("n"):
                    huong = {}
                    for m in v: huong[m["pu"]] = huong.get(m["pu"], 0) + 1
                    self.px[so.id] = {"n": len(v), "tv": so_dich.phan_vi([m["tre"] for m in v], .5), "huong": huong}
            return dict(ds=ds, dich=[x for x in ds if x["loai"] not in ("minh", "ban")], vt=vt, s=s, phim=set(self.phim), qd=self.qd, t_qd=self.t_qd, kq=list(self.kq), dinh=self.dinh, che_do=self.sd.che_do, px=dict(self.px), o_do=self.o_do, xong=self.xong, tuoi=time.perf_counter() - self.t_may)


# ===================== vẽ =====================
_anh = {}


def icon_co(ten):
    if ten not in _anh: f = os.path.join(ICON, ten + ".png"); _anh[ten] = cs._ak().NSImage.alloc().initWithContentsOfFile_(f) if os.path.exists(f) else None
    return _anh[ten] is not None


def icon(ten, x, y, c, mo=1.0):
    """icon món cắt từ game; chưa có ảnh thì ô chữ tắt"""
    NS = cs._ak()
    if not icon_co(ten):
        cs._hcn(x, y, c, c, (0.25, 0.29, 0.38, mo), None, 5); cs._chu(x + c / 2, y + c / 2 - max(9, c * .22) * .65, NGAN.get(ten, ten), (*TRANG, mo), max(9, c * .22), True, True); return
    a = _anh[ten]; w, h = a.size(); k = c / max(w, h); w, h = w * k, h * k
    a.drawInRect_fromRect_operation_fraction_respectFlipped_hints_(NS.NSMakeRect(x + (c - w) / 2, y + (c - h) / 2, w, h), NS.NSZeroRect, NS.NSCompositingOperationSourceOver, mo, True, None)


def o_mon(ten, so, x, y, c=34, chac=True, het=False, cam=False):
    """ô vuông: icon + số ở góc. het: mờ đi, số 0 nền đỏ. cam: món luật cấm (rank)"""
    cs._hcn(x, y, c, c, (0.16, 0.19, 0.26), (0.26, 0.31, 0.41), 6); icon(ten, x + 2, y + 2, c - 4, 0.25 if het or cam else 1.0)
    chu = "cấm" if cam else "0" if het else str(so) if chac else f"≤{so}"; co = max(9, min(c * .3, 20)); r = 8 + co * .62 * len(chu); do = het or cam
    cs._hcn(x + c - r + 3, y + c - co - 1, r, co + 4, (0.45, 0.13, 0.15) if do else (0.07, 0.09, 0.13), None, 5); cs._chu(x + c - r / 2 + 3, y + c - co - 1, chu, (1, 0.75, 0.75, 1) if do else (*TRANG, 1), co, True, True)


def thanh(x, y, w, h, ten, con, day, mau):
    """đồng hồ đang chạy: phần còn lại tô màu, chữ luôn đọc được (chữ tối trên màu, chữ sáng trên nền)"""
    phan = max(min(con / day, 1), 0); cs._hcn(x, y, w, h, tuple(v * .28 for v in mau), None, 5); cs._hcn(x, y, max(w * phan, 8), h, (*mau, 1), None, 5)
    chu = f"{ten} {so_(con, 1)}s"; c = min(h * .62, 19); cs._chu(x + 9, y + h / 2 - c * .62, chu, (0.04, 0.05, 0.09, 1) if w * phan > 16 + .6 * c * len(chu) else (*TRANG, 1), c, True)


def chi_so(x, y, nhan, so, co=TRANG, to=14, be=9):
    cs._chu(x, y, nhan, (*MO, 1), be); cs._chu(x, y + be + 1, str(so), (*co, 1), to, True)


def dong_ho(x, y, w, dh, loai=None, h=16):
    """các hiệu ứng đang chạy của một người, tối đa 2 thanh"""
    ds = [("Khiên đội" if k == "khien" and loai == "khien_doi" else t, dh[k], (5.0 if loai == "khien_doi" or dh[k] > 3 else 3.0) if k == "khien" else d, m) for k, t, d, m in DONG_HO if dh.get(k, 0) > 0][:2]
    for i, (t, con, day, m) in enumerate(ds): b = (w - 6 * (len(ds) - 1)) / len(ds); thanh(x + i * (b + 6), y, b, h, t, con, day, m)
    if not ds: cs._hcn(x, y, w, h, (0.10, 0.12, 0.17), None, 5); c = min(h * .56, 16); cs._chu(x + 9, y + h / 2 - c * .62, "không khiên", (*MO, .8), c)


def mat(n, cx, cy, r, co, mo=1.0, vien=None):
    """mặt máy / nhân vật cắt từ game trong vòng tròn màu của người đó (cùng màu ở thẻ và trên bàn); chưa có ảnh thì chỉ vòng màu"""
    ten = "mat_minh" if n.get("minh") else "mat_" + str(n.get("ma") or ""); co_anh = icon_co(ten)
    cs._tron(cx, cy, r, (*(tuple(v * .35 for v in co) if co_anh else co), mo), (*(vien or co), mo), max(r * .16, 2))
    if co_anh: icon(ten, cx - r * .84, cy - r * .84, r * 1.68, mo)
    elif n.get("ten"): cs._chu(cx, cy - r * .75, str(n["ten"]).strip()[:1].upper(), (0.05, 0.06, 0.1, mo), r * 1.2, True, True)


def gia_tri(v, du="≈"):
    """số của địch: đọc thẳng / đếm được thì để trần, còn phải đoán thì có dấu đứng trước"""
    return f"{'' if v['chac'] != 'gia_dinh' else du}{v['gia_tri']}"


def pet_chu(x):
    p = x["pet"]; ten = "chưa rõ" if p["chac"] == "gia_dinh" else p["ten"]
    return f"Pet {ten}: cứu ≤{p['con_toi_da']} lần nữa" + (f" (đã {p['da_cuu']})" if p["da_cuu"] else "")


KIEU_THE = {1: dict(mat=30, ten=25, to=30, nhan=12, bar=34, o=84, cot=4, chu=15, thoi=6, bn=1, bh=30, y=(12, 86, 150, 200)), 2: dict(mat=19, ten=18, to=22, nhan=10, bar=24, o=54, cot=6, chu=12.5, thoi=4, bn=2, bh=22, y=(8, 50, 96, 132)),
            3: dict(mat=16, ten=16, to=19, nhan=9.5, bar=22, o=38, cot=12, chu=12, thoi=2, bn=2, bh=22, y=(8, 46, 88, 122)), 4: dict(mat=15, ten=16, to=18, nhan=9, bar=20, o=38, cot=12, chu=11.5, thoi=0, bn=2, bh=20, y=(7, 40, 77, 103))}


def the_dich(k, x, i, px, py, w, h, n):
    """thẻ một địch, cỡ theo số thẻ phải xếp (KIEU_THE): một địch thì một thẻ lấp đầy cửa sổ"""
    z = KIEU_THE[n]; hep = w < 400; co = MAY[i % len(MAY)]; song = x["song"]; c = x["chi_so"]; dang = x["nhot"]["dang"]; may = x["loai"] == "may"; p = k["px"].get(x["id"]); lx = px + 14; lw = w - 28; y0, y1, y2, y3 = (py + v for v in z["y"])
    cs._hcn(px, py, w, h, (0.20, 0.09, 0.11) if dang and song else (0.115, 0.135, 0.19) if song else (0.09, 0.09, 0.11), (*(DO if dang else co), 0.9 if song else 0.25), 10, 2.5 if dang else 1.4)
    r = z["mat"]; mat(k["vt"].get(x["id"]) or {}, lx + r, y0 + r, r, co, 1 if song else .35); tx = lx + 2 * r + 12
    tt, mau = ("ĐÃ GỤC", MO) if not song else (f"ĐANG NHỐT {so_(x['nhot']['da_s'], 1)}s", DO) if dang else ("HẾT KIM", VANG) if x["het_kim"] else ("", MO)
    bw = z["ten"] * 5.4 + 40 if tt else 0; cs._chu(tx, y0 + r - z["ten"] * .62, cs._cat(x["ten"], w - (tx - px) - bw - 20, z["ten"], True), (*(TRANG if song else MO), 1), z["ten"], True)
    if tt: bh = z["ten"] + 8; cs._hcn(px + w - bw - 10, y0 + r - bh / 2, bw, bh, (*mau, .22), (*mau, .9), 7); cs._chu(px + w - bw / 2 - 10, y0 + r - z["ten"] * .75 * .62, tt, (*mau, 1), z["ten"] * .75, True, True)
    if not song: cs._chu(tx, y1 + 4, f"bị nhốt {x['nhot']['tong']} lần, đã dùng {x['nhot']['kim']} Kim", (*MO, .9), z["chu"]); return
    bom = gia_tri(c["bom"]) if c["bom"]["suc_chua"] else f"≥{c['bom']['gia_tri']}" if c["bom"]["gia_tri"] else "–"
    for f, nhan, so, mm in ((0, "TỐC", gia_tri(c["toc"]), TRANG), (.17, "TẦM BOM", gia_tri(c["tam"]), TRANG), (.39, "SỐ BOM", bom, TRANG), (.59, "BỊ NHỐT", f"{x['nhot']['tong']} lần", TRANG), (.81, "PHẢN XẠ", so_(p["tv"]) + "s" if p else "–", TRANG if p and p["n"] >= DU_MAU else MO)): chi_so(lx + f * lw, y1, nhan if not hep else nhan[:7], so, mm, z["to"] if not hep else 14, z["nhan"] if not hep else 8)
    dong_ho(lx, y2, lw, x["dong_ho"], x["khien_loai"], z["bar"])
    mon = {**x["do_cuu"], **x["do_danh"]}; ds = [("pet", x["pet"]["con_toi_da"])] * (not may) + [(m, mon[m]["con_toi_da"]) for m in O_DICH if mon[m]["toi_da"]]      # món không được mang (rank: khiên tự động) thì không hiện
    cot = min(z["cot"], 6) if hep else z["cot"]; buoc = min(lw / cot, z["o"] + 24) if len(ds) < cot else (lw + 4) / cot; o = min(z["o"], buoc - 5) if not (may and n >= 3 and not hep) else 54; buoc = max(buoc, o + 8); nho = 11.5 if o > 60 else 10 if o > 44 else 9; cach = o + nho + 11
    for j, (m, con) in enumerate(ds): xx = lx + j % cot * buoc + (0 if cot > 6 or len(ds) < cot else (buoc - o) / 2); yy = y3 + j // cot * cach; o_mon(m, con, xx, yy, o, False, con <= 0); cs._chu(xx + o / 2, yy + o + 4, (TEN_DAI if o > 60 else NGAN)[m], (*MO, 1), nho, False, True)
    yy = y3 + -(-len(ds) // cot) * cach + 2; huong = sorted(p["huong"].items(), key=lambda q: -q[1]) if p else []
    ne = "Hay né: " + (", ".join(f"{TEN_NE.get(a, a)} {b}" for a, b in huong[:2]) if p else "chưa có mẫu")
    if may and n >= 3: xx = lx + len(ds) * buoc + 4; cs._chu(xx, y3 + 8, "Máy: không pet, không món gây dame", (*MO, 1), z["chu"]); cs._chu(xx, y3 + 28, cs._cat(ne, px + w - xx - 10, z["chu"], True), (*(TRANG if p else MO), 1), z["chu"], True)
    else: cs._chu(lx, yy, cs._cat("Máy: không pet, không món gây dame" if may else pet_chu(x) + ("" if z["thoi"] else " · " + ne), lw, z["chu"], True), (*TRANG, 1), z["chu"], True); yy += z["chu"] * 1.75
    if not z["thoi"] or may and n == 3 or yy + 40 > py + h: return
    cs._chu(lx, yy, f"THÓI QUEN NÉ BOM ({p['n']} mẫu)" if p else "THÓI QUEN NÉ BOM: chưa có mẫu", (*MO, 1), z["nhan"]); yy += z["nhan"] + 7; bw = (lw - 10 * (z["bn"] - 1)) / z["bn"]; bh = z["bh"]
    for j, (a, so) in enumerate(huong[:z["thoi"]]):
        xx = lx + j % z["bn"] * (bw + 10); y = yy + j // z["bn"] * (bh + 6)
        if y + bh > py + h - 5: break
        cs._hcn(xx, y, bw, bh, (0.10, 0.12, 0.17), None, 5); cs._hcn(xx, y, max(bw * so / p["n"], 8), bh, (*co, .4), None, 5); cs._chu(xx + 9, y + bh / 2 - z["chu"] * .62, f"{TEN_NE.get(a, a)}", (*TRANG, 1), z["chu"], True); chu = f"{round(100 * so / p['n'])}%"; cs._chu(xx + bw - 10 - .62 * z["chu"] * len(chu), y + bh / 2 - z["chu"] * .62, chu, (*TRANG, 1), z["chu"], True)


TEN_NE = {"giu": "chạy thẳng", "trai": "rẽ trái", "phai": "rẽ phải", "nguoc": "quay đầu", "chay": "đang đứng thì chạy", "dung": "đứng lại"}      # so_dich.py: hướng mới so với hướng cũ của chính địch
DU_MAU = 5      # phản xạ dưới ngần này mẫu thì hiện mờ
def so_(v, n=2): return f"{v:.{n}f}".replace(".", ",")


def phim_(x, y, chu, bat, w=34, h=34, mau=XANH):
    cs._hcn(x, y, w, h, (*mau, .95) if bat else (0.16, 0.19, 0.26), (*mau, 1) if bat else (0.28, 0.33, 0.43), 7, 1.3); cs._chu(x + w / 2, y + h / 2 - 9, chu, (0.04, 0.07, 0.1, 1) if bat else (*MO, 1), 14, True, True)


def _o_gop(o, ds, mau):
    """nhiều ô cùng màu gộp một nét vẽ (195 ô vẽ rời tốn 3,5 ms mỗi hình)"""
    if not ds: return
    NS = cs._ak(); p = NS.NSBezierPath.bezierPath()
    for x, y in ds: p.appendBezierPathWithRect_(NS.NSMakeRect(x, y, o - 1, o - 1))
    cs._mau(*mau).setFill(); p.fill()


def ban_nho(k, px, py, o):
    """bàn 15 x 13 thu nhỏ: thùng, tường, tia, bom, đường bot định đi, người"""
    s = k["s"]; luoi = (s.get("luoi") or "0" * 195)[:195]; cs._hcn(px - 3, py - 3, 15 * o + 6, 13 * o + 6, (0.08, 0.10, 0.14), (0.26, 0.31, 0.41), 5)
    for ky, mau in (("0", (0.15, 0.18, 0.24)), ("1", (0.33, 0.37, 0.45)), ("2", (0.55, 0.40, 0.22))): _o_gop(o, [(px + i % 15 * o, py + i // 15 * o) for i, ch in enumerate(luoi) if ch == ky or ky == "0" and ch not in "12"], mau)
    _o_gop(o, [(px + c * o, py + r * o) for c, r, *_ in s.get("tia") or ()], (0.95, 0.25, 0.2))
    duong = k["qd"].get("duong") or []; m = next((n for n in k["vt"].values() if n["minh"]), None)
    if m and duong:
        g = min(range(len(duong)), key=lambda q: abs(duong[q] % 15 + .5 - m["x"] / 40) + abs(duong[q] // 15 + .5 - m["y"] / 40)); duong = duong[g + 1:] or duong[-1:]      # bỏ đoạn đã đi qua
        NS = cs._ak(); p = NS.NSBezierPath.bezierPath(); p.moveToPoint_((px + m["x"] / 40 * o, py + m["y"] / 40 * o))
        for i in duong: p.lineToPoint_((px + (i % 15 + .5) * o, py + (i // 15 + .5) * o))
        cs._mau(*XANH, .95).setStroke(); p.setLineWidth_(2.5); p.setLineJoinStyle_(1); p.stroke(); i = duong[-1]; cs._hcn(px + i % 15 * o + 1, py + i // 15 * o + 1, o - 3, o - 3, (0, 0, 0, 0), (*XANH, 1), 3, 2)
    for b in s.get("bong") or (): cs._tron(px + (b[1] + .5) * o, py + (b[2] + .5) * o, o * .36, (0.25, 0.5, 1, 1) if b[6] else (0.62, 0.3, 0.9, 1), (1, 1, 1, .8), 1)
    for i, x in enumerate(k["dich"] + [x for x in k["ds"] if x["loai"] == "ban"] + [x for x in k["ds"] if x["loai"] == "minh"]):      # mình vẽ sau cùng để không bị che
        n = k["vt"].get(x["id"])
        if not n or not x["song"]: continue
        co = XANH if n["minh"] else (0.75, 0.95, 0.8) if x["loai"] == "ban" else MAY[i % len(MAY)]; xx, yy = (n["x"], n["y"]) if n["minh"] else (n["x2"], n["y2"]); xx, yy = px + xx / 40 * o, py + yy / 40 * o
        if x["dong_ho"].get("khien", 0) > 0: cs._tron(xx, yy, o * .62, (0.30, 0.75, 1.0, .35), (0.45, 0.85, 1.0, 1), 1.5)
        mat(n, xx, yy, o * .47, co, 1, DO if x["nhot"]["dang"] else None)


def dau_bang(k, ten, phai, mau):
    """dòng đầu của cả hai cửa sổ: giờ trận, chế độ, trạng thái"""
    con = max(180 - (k["s"].get("gio") or 0), 0); may = k["che_do"] == "may"; het, cu = k["xong"], k["tuoi"] > 1.0
    cs._chu(14, 9, f"{int(con // 60)}:{int(con % 60):02d}", (*(DO if con < 30 else TRANG), 1), 29, True); cs._chu(92, 10, ten + (" · đánh máy" if may else " · đánh rank"), (*VANG, 1), 14, True)
    cs._chu(92, 29, "có khiên tự động" if may else "không khiên tự động · hết giờ là hoà", (*MO, 1), 11.5)
    if het or cu: chu, co = ("TRẬN ĐÃ XONG", VANG) if het else ("MẤT TÍN HIỆU", DO); cs._hcn(W - 134, 29, 122, 17, (*co, .2), (*co, .9), 6); cs._chu(W - 73, 30.5, chu, (*co, 1), 10.5, True, True)
    cs._chu(W - 14 - cs._ak().NSString.stringWithString_(phai).sizeWithAttributes_({cs._ak().NSFontAttributeName: cs._ak().NSFont.boldSystemFontOfSize_(15)}).width, 9, phai, (*mau, 1), 15, True)


def trong(y): cs._chu(W / 2, y, "Chưa có trận nào đang chạy", (*TRANG, 1), 19, True, True); cs._chu(W / 2, y + 30, "Bot vào trận là bảng tự hiện số", (*MO, 1), 13, False, True)


def ve_dich(k):
    """cửa sổ ĐỊCH"""
    cs._hcn(0, 0, W, H, (0.07, 0.085, 0.12))
    if k is None: trong(H / 2 - 30); return
    dich = k["dich"]; n = len(dich); song = sum(x["song"] for x in dich); dau_bang(k, "ĐỊCH", f"Còn sống {song}/{n}", TRANG if song else XANH)
    cot = 1 if n <= 4 else 2; hang = max(-(-n // cot), 1); cao = (H - 54 - 28 - 8 * (hang - 1)) / hang; rong = (W - 20 - 8 * (cot - 1)) / cot
    for i, x in enumerate(dich[:8]): the_dich(k, x, i, 10 + i % cot * (rong + 8), 54 + i // cot * (cao + 8), rong, cao, min(hang, 4))
    cs._chu(14, H - 22, "Game không cho thấy túi địch:   ≤3 còn nhiều nhất 3   ·   ≥2 ít nhất 2   ·   ≈ ước lượng", (*MO, .95), 11)


def ve_minh_tren(k):
    """cửa sổ MÌNH, phần trên: chỉ số, giờ khiên, túi đồ"""
    cs._hcn(0, 0, W, YD, (0.07, 0.085, 0.12))
    if k is None: trong(H / 2 - 30); return
    minh = next((x for x in k["ds"] if x["loai"] == "minh"), None); may = k["che_do"] == "may"; dau_bang(k, "MÌNH", f"Dính bom: {k['dinh']}", DO if k["dinh"] else XANH)
    if not minh: return
    y = 54; dang = minh["nhot"]["dang"]; c = minh["chi_so"]; p = minh["pet"]; cs._hcn(10, y, W - 20, YD - y - 6, (0.22, 0.09, 0.10) if dang else (0.10, 0.155, 0.15), (*(DO if dang else XANH), .75), 10, 2.5 if dang else 1.4)
    mat({"minh": True}, 41, y + 27, 19, XANH); cs._chu(68, y + 16, cs._cat(minh["ten"], 82, 17, True), (*TRANG, 1), 17, True)
    for x, nhan, so in ((158, "TỐC", c["toc"]["gia_tri"]), (204, "TẦM BOM", c["tam"]["gia_tri"]), (274, "SỐ BOM", c["bom"]["gia_tri"]), (336, "ĐANG NẰM", c["bom"]["dang_nam"])): chi_so(x, y + 8, nhan, so, TRANG, 20, 9.5)
    icon("pet", 414, y + 8, 38); chi_so(456, y + 8, "PET CỨU", f"≤{p['con_toi_da']}", TRANG, 20, 9.5); dong_ho(22, y + 52, W - 44, minh["dong_ho"], minh["khien_loai"], 20)
    tui = k["s"].get("tui") or {}; b = (W - 40) / 8
    for j, (ma, ten) in enumerate(TUI): so = tui.get(ma, 0); x = 20 + (j % 8 + .5) * b; yy = y + 79 + j // 8 * 56; o_mon(ten, so, x - 20, yy, 40, True, not so, bool(so) and not may and ten in CAM_RANK); cs._chu(x, yy + 41.5, NGAN[ten], (*MO, 1), 9.5, False, True)


def ve_minh_duoi(k):
    """cửa sổ MÌNH, phần chính: việc đang làm, giờ dư, bàn to, phím, món vừa dùng"""
    y = YD; cs._hcn(0, y, W, H - y, (0.07, 0.085, 0.12))
    if k is None: return
    cs._hcn(10, y, W - 20, H - y - 8, (0.10, 0.12, 0.17), (0.28, 0.33, 0.43), 10); p = k["phim"]; qd = k["qd"]; viec = VIEC.get(qd.get("viec"), qd.get("viec") or "…"); du = qd.get("du"); an = du is None or du >= 9
    cs._chu(24, y + 7, "ĐANG LÀM", (*MO, 1), 10); cs._chu(24, y + 18, cs._cat(viec, 270, 24, True), (*TRANG, 1), 24, True); cs._chu(330, y + 7, "GIỜ DƯ ĐỂ THOÁT", (*MO, 1), 10); cs._chu(330, y + 18, "an toàn" if an else so_(du) + " giây", (*(XANH if an or du >= .3 else VANG if du >= .1 else DO), 1), 24, True)
    bx, by = (W - 15 * O_BAN) / 2, y + 56; ban_nho(k, bx, by, O_BAN); yy = by + 13 * O_BAN + 7; x = bx
    for co, chu in ((XANH, "mình + đường đi"), ((0.25, 0.5, 1), "bom mình"), ((0.62, 0.3, 0.9), "bom địch"), ((0.95, 0.25, 0.2), "tia nước"), ((0.55, 0.40, 0.22), "thùng")): cs._tron(x + 5, yy + 7, 5, (*co, 1)); cs._chu(x + 14, yy, chu, (*MO, 1), 11); x += 32 + 6.1 * len(chu)
    yy += 22; c = 42
    phim_(20 + c + 4, yy, "↑", 126 in p, c, c); phim_(20, yy + c + 4, "←", 123 in p, c, c); phim_(20 + c + 4, yy + c + 4, "↓", 125 in p, c, c); phim_(20 + 2 * (c + 4), yy + c + 4, "→", 124 in p, c, c); phim_(20, yy + 2 * c + 8, "Đặt bom", 49 in p, 3 * c + 8, 32, VANG)
    xr = 174
    for i, ma in enumerate((83, 84, 85, 86, 87, 88, 89, 91)):
        x, bat, ten = xr + i * 43.5, ma in p, TEN_O.get(k["o_do"][i]) if i < len(k["o_do"]) else None
        cs._hcn(x, yy, 40, 40, (*XANH, .95) if bat else (0.16, 0.19, 0.26), (*XANH, 1) if bat else (0.28, 0.33, 0.43), 7, 1.3)
        if ten: icon(ten, x + 4, yy + 4, 32); cs._hcn(x - 2, yy - 3, 15, 16, (0.07, 0.09, 0.13), None, 5)
        cs._chu(x + (5.5 if ten else 20), yy + (-2 if ten else 11), str(i + 1), (*(TRANG if ten else MO), 1), 11 if ten else 14, True, True)
    cs._chu(xr, yy + 47, "MÓN VỪA DÙNG", (*MO, 1), 10)
    for i, (g, mon, kq, tot) in enumerate(reversed(k["kq"])): z = yy + 60 + i * 17.5; cs._chu(xr, z, f"giây {g:.0f}", (*MO, 1), 12); cs._chu(xr + 68, z, mon, (*TRANG, 1), 13); cs._chu(xr + 200, z, kq, (*(XANH if tot else VANG if kq == "gặp khiên" else DO), 1), 13, True)
    if not k["kq"]: cs._chu(xr, yy + 62, "chưa dùng món nào", (*MO, .8), 12)


def ve_minh(k): ve_minh_duoi(k); ve_minh_tren(k)


CUA_SO = (("dich", "Theo dõi ĐỊCH", ((0, H, ve_dich, NHIP_TREN),)), ("minh", "Theo dõi MÌNH", ((0, YD, ve_minh_tren, NHIP_TREN), (YD, H, ve_minh_duoi, NHIP_DUOI))))      # khoá, tên, các vùng vẽ: từ y, tới y, hàm, số lần vẽ mỗi giây


def ra_png(k, file, phong=2.0):
    """RA.png -> RA_dich.png + RA_minh.png"""
    cu = cs.W, cs.H, cs.ve; goc, duoi = os.path.splitext(file)
    try:
        for ten, ham in (("dich", ve_dich), ("minh", ve_minh)): cs.W, cs.H, cs.ve = W, H, ham; cs.ve_ra_png(k, f"{goc}_{ten}{duoi or '.png'}", phong)
    finally: cs.W, cs.H, cs.ve = cu


# ===================== cửa sổ =====================
TIEU_DE = 32      # chiều cao thanh tiêu đề
KHO = "bombertool.bang_theo_doi"      # NSUserDefaults: chỗ người dùng kéo cửa sổ tới, {khoá: [x, y]}


def cho_dat(NS):
    """chỗ mở hai cửa sổ: {khoá: (x, y góc dưới trái)}. Đã kéo đi đâu thì mở lại đúng đó; chưa thì chỗ che game (và che nhau) ít nhất, gần game nhất"""
    import Quartz
    cao0 = NS.NSScreen.screens()[0].frame().size.height; man = []; game = None; nho = NS.NSUserDefaults.alloc().initWithSuiteName_(KHO); HH = H + TIEU_DE
    for m in NS.NSScreen.screens(): v = m.visibleFrame(); man.append((v.origin.x, cao0 - v.origin.y - v.size.height, v.size.width, v.size.height))      # đổi sang toạ độ gốc trên trái như danh sách cửa sổ
    try:
        import an_toan
        pid = an_toan.tim_pid(an_toan.HO_SO["hlm36"]["lenh"])[0]
        game = next((tuple(w["kCGWindowBounds"][q] for q in ("X", "Y", "Width", "Height")) for w in Quartz.CGWindowListCopyWindowInfo(Quartz.kCGWindowListOptionOnScreenOnly, 0) or () if w["kCGWindowOwnerPID"] == pid and w["kCGWindowBounds"]["Width"] >= 400), None)
    except Exception as e: print("không dò được cửa sổ game:", e, flush=True)
    de = lambda a, b: max(0, min(a[0] + a[2], b[0] + b[2]) - max(a[0], b[0])) * max(0, min(a[1] + a[3], b[1] + b[3]) - max(a[1], b[1])); chan = [game] if game else []; ra = {}
    for ten, *_ in CUA_SO:
        cu = nho.arrayForKey_(ten); o = (float(cu[0]), float(cu[1]), W, HH) if cu and len(cu) == 2 else None
        if o is None or not any(de(o, m) > .3 * W * HH for m in man):      # chưa kéo bao giờ, hoặc màn hình cũ đã tháo
            uv = []
            for m in man:
                xs = {m[0], m[0] + m[2] - W} | {b[0] + b[2] + 6 for b in chan} | {b[0] - W - 6 for b in chan}; ys = {m[1], m[1] + m[3] - HH} | {b[1] for b in chan} | {b[1] + b[3] + 6 for b in chan} | {b[1] - HH - 6 for b in chan}
                for x in xs:
                    for y in ys: a = (min(max(x, m[0]), max(m[0], m[0] + m[2] - W)), min(max(y, m[1]), max(m[1], m[1] + m[3] - HH)), W, HH); uv.append((sum(de(a, b) for b in chan), abs(a[0] + W / 2 - game[0] - game[2] / 2) + abs(a[1] + HH / 2 - game[1] - game[3] / 2) if game else -a[0], a))
            o = min(uv)[2]
        chan.append(o); ra[ten] = (o[0], cao0 - o[1] - HH)
    return ra


def mo_cua_so(td):
    NS = cs._ak()
    from Foundation import NSObject, NSTimer

    class VungTD(NS.NSView):
        """một vùng của một cửa sổ; toạ độ vẽ là toạ độ cả cửa sổ"""
        def isFlipped(self): return True
        def isOpaque(self): return True
        def drawRect_(self, r):
            try: self.ham(self.k)
            except Exception as e: cs._hcn(0, self.y0, W, 22, (0.4, 0, 0)); cs._chu(8, self.y0 + 4, f"lỗi vẽ: {type(e).__name__} {e}"[:90], (1, 1, 1, 1), 11)
            if DO_TRE and self.k: open(DO_TRE, "a").write(f"{self.ham.__name__} {time.perf_counter() - self.k['s']['t']:.4f}\n")
    VungTD.k = None

    class NhipTD(NSObject):
        def tick_(self, _):
            """vùng nào tới lượt và có tin mới thì vẽ lại. Hết tin thì 1 giây xem lại một lần (báo mất tín hiệu / trận xong). Mỗi nhịp lấy số một lần cho cả hai cửa sổ"""
            now = time.perf_counter(); k = None; da_lay = False
            for v in self.vung:
                if not v.window().isVisible() or now - v.t_ve < (0.9 / v.nhip if td.dem != v.dem else 1.0): continue
                if not da_lay: dem = td.dem; k = td.khung(); da_lay = True
                if k is None and v.k is None and v.dem >= 0: v.t_ve = now; v.dem = dem; continue
                v.k = k; v.dem = dem; v.t_ve = now; v.setNeedsDisplay_(True)
        def windowDidMove_(self, tb):
            if self.nho is None: return
            w = tb.object(); f = w.frame(); self.nho.setObject_forKey_([f.origin.x, NS.NSScreen.screens()[0].frame().size.height - f.origin.y - f.size.height], self.ten[w.windowNumber()])
        def windowWillClose_(self, tb):
            """đóng một cửa sổ thì cửa sổ kia vẫn chạy, đóng cả hai mới thoát"""
            self.mo.discard(tb.object().windowNumber())
            if not self.mo: NS.NSApplication.sharedApplication().terminate_(None)

    app = NS.NSApplication.sharedApplication(); app.setActivationPolicy_(NS.NSApplicationActivationPolicyAccessory)
    ds = NhipTD.alloc().init(); app.setDelegate_(ds); cho = cho_dat(NS); ds.nho = None; ds.vung = []; ds.ten = {}; ds.mo = set(); ds.giu = []
    kieu = NS.NSWindowStyleMaskTitled | NS.NSWindowStyleMaskClosable | NS.NSWindowStyleMaskMiniaturizable | NS.NSWindowStyleMaskNonactivatingPanel
    for ten, tieu_de, vung in CUA_SO:
        w = NS.NSPanel.alloc().initWithContentRect_styleMask_backing_defer_(NS.NSMakeRect(*cho[ten], W, H), kieu, NS.NSBackingStoreBuffered, False)
        w.setTitle_(tieu_de); w.setBecomesKeyOnlyIfNeeded_(True); w.setHidesOnDeactivate_(False); w.setReleasedWhenClosed_(False)
        goc = NS.NSView.alloc().initWithFrame_(NS.NSMakeRect(0, 0, W, H)); w.setContentView_(goc)
        for y0, y1, ham, nhip in vung:
            v = VungTD.alloc().initWithFrame_(NS.NSMakeRect(0, H - y1, W, y1 - y0)); v.setBoundsOrigin_((0, y0)); v.y0 = y0; v.ham = ham; v.nhip = nhip; v.dem = -1; v.t_ve = 0.0; goc.addSubview_(v); ds.vung.append(v)
        w.setDelegate_(ds); w.orderFrontRegardless(); ds.ten[w.windowNumber()] = ten; ds.mo.add(w.windowNumber()); ds.giu.append(w)      # hiện lên mà không giành bàn phím
    ds.nho = NS.NSUserDefaults.alloc().initWithSuiteName_(KHO)      # từ đây người dùng kéo mới ghi nhớ
    ds.timer = NSTimer.scheduledTimerWithTimeInterval_target_selector_userInfo_repeats_(1 / NHIP_DUOI, ds, b"tick:", None, True); app.run()


def mot_ban():
    """mỗi lúc một cửa sổ trực tiếp. Trả file khoá đang giữ, None = đã có cửa sổ khác mở"""
    import fcntl
    f = open("/private/tmp/hlm36_bang_theo_doi.khoa", "w")
    try: fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB); return f
    except OSError: return None


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); ap.add_argument("--xem"); ap.add_argument("--tu", type=float, default=0.0); ap.add_argument("--png"); a = ap.parse_args(); td = TheoDoi()
    if a.png:
        if not a.xem: ap.error("--png cần --xem")
        td.chay(a.xem, a.tu, False, True); td.t_may = time.perf_counter(); ra_png(td.khung(), a.png); return
    khoa = None if a.xem else mot_ban()
    if not a.xem and khoa is None: print("bảng theo dõi đang mở sẵn"); return
    os.nice(10)      # nhường CPU cho bot
    threading.Thread(target=(lambda: td.chay(a.xem, a.tu)) if a.xem else td.truc_tiep, daemon=True).start(); mo_cua_so(td)


if __name__ == "__main__":
    main()
