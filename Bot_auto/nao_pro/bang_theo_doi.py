"""BẢNG THEO DÕI: cửa sổ cạnh game HLM36, hiện thông số địch (bước 1, mon/so_dich.py) + mình + bảng di chuyển. CHỈ ĐỌC FILE: không nối game, không gửi phím / chuột, không giành tiêu điểm.

    PY nao_pro/bang_theo_doi.py                          theo dõi trực tiếp (mở trước hay giữa trận đều được, tự sang trận mới)
    PY nao_pro/bang_theo_doi.py --xem FILE [--tu 60]     phát lại một bản ghi theo giờ thật, từ giây trận 60
    PY nao_pro/bang_theo_doi.py --xem FILE --tu 60 --png RA.png     vẽ đúng giây đó ra ảnh rồi thoát (để kiểm giao diện)

Trực tiếp lấy từ SONG (dieu_phong.BoGhiGac chép mỗi dòng bản ghi ra đó, không nén). Cửa sổ treo hay tắt cũng không ảnh hưởng bot.
Số đọc thẳng từ bộ nhớ hiện bình thường; số suy ra hiện "≤ n" (còn NHIỀU NHẤT n) vì game không cho thấy túi của địch.
"""
import argparse, gzip, os, sys, threading, time
D = os.path.dirname(os.path.abspath(__file__)); BA = os.path.dirname(D)
sys.path[:0] = [BA, os.path.join(BA, "do_dac"), os.path.join(BA, "nao")]
from mon import so_dich
import cua_so as cs

SONG = "/private/tmp/hlm36_truc_tiep.jsonl"
ICON = os.path.join(D, "mau", "icon")
W, H = 720, 760
VIEC = {"cho": "Rình / chờ gốc", "mua": "Múa thả bom", "noi": "Nối bom", "farm": "Phá thùng", "nhat": "Nhặt đồ", "don": "Ra đòn", "ra_kip": "Lách rồi kích", "cham": "Tới chạm địch", "dinh": "Đinh lướt",
        "khoan": "Khoan thùng", "day": "Đẩy thùng", "nem": "Ném Phi tiêu", "cuu_nguy": "Cứu nguy", "nhay": "Nhảy Lò xo"}
KQ = {"nhot": "NHỐT", "mat_khien": "mất khiên", "gap_khien": "gặp khiên", "thoat": "hụt"}
MON_KQ = {"kip": "Bóng điều khiển", "dinh": "Đinh", "nem": "Phi tiêu"}
TUI = (("needle", "kim"), ("shield", "khien"), ("tshield", "khien_doi"), ("autoshield", "khien_tu_dong"), ("cautoshield", "khien_tu_dong_doi"), ("spring", "lo_xo"),
       ("pin", "dinh"), ("dart", "phi_tieu"), ("remote", "bong_dk"), ("glue", "keo"), ("trap", "bay_chuot"), ("banana", "vo_chuoi"), ("radar", "radar"), ("scanner", "kinh_soi"))
O_DICH = ("kim", "khien", "khien_doi", "khien_tu_dong", "lo_xo", "dinh", "phi_tieu", "bong_dk", "keo", "bay_chuot", "vo_chuoi", "tang_hinh")
NGAN = {"kim": "Kim", "khien": "Khiên", "khien_doi": "K.đội", "khien_tu_dong": "K.auto", "khien_tu_dong_doi": "K.a.đôi", "lo_xo": "Lò xo", "dinh": "Đinh", "phi_tieu": "Tiêu", "bong_dk": "ĐK", "keo": "Keo",
        "bay_chuot": "Bẫy", "vo_chuoi": "Chuối", "tang_hinh": "T.hình", "radar": "Radar", "kinh_soi": "Kính", "pet": "Pet"}
DONG_HO = (("bat_tu", "Bất tử", 1.0, (1.0, 0.82, 0.25)), ("khien", "Khiên", 5.0, (0.30, 0.75, 1.0)), ("superman", "Siêu nhân", 5.0, (1.0, 0.45, 0.35)))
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
        self.sd = None; self.s = {}; self.phim = set(); self.qd = {}; self.t_qd = 0; self.kq = []; self.dinh = 0; self.cu_nhot = False; self.t_may = 0.0; self.px = {}; self.o_do = ()

    def nhan(self, s, ev):
        with self.khoa:
            if ev is not None:
                if "phim" in ev:
                    ma, xuong = ev["phim"]; (self.phim.add if xuong else self.phim.discard)(ma)
                elif ev["sk"] == "qd": self.qd, self.t_qd = ev, ev["t"]
                elif ev["sk"] == "vao_tran": self.o_do = ev.get("o_do") or ()
                elif ev["sk"] == "pro_mon_kq":
                    v = [k for k in (ev.get("kq") or {}).values() if k in KQ]; tot = next((k for k in ("nhot", "mat_khien", "gap_khien", "thoat") if k in v), None)
                    self.kq = (self.kq + [(ev["gio"], MON_KQ.get(ev["kieu"], ev["kieu"]), KQ[tot] if tot else "không trúng ai", tot in ("nhot", "mat_khien"))])[-4:]
                return
            if not s.get("nguoi") or s.get("man") != 4: self.s = s; return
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
            s = self.s; ds = self.sd.tat_ca(); vt = {n["id"]: n for n in s["nguoi"] or ()}
            for so in self.sd.thu_tu:
                v = [m for m in so.mau["px"] if m["tre"] is not None and m["tre"] >= self.sd.px_ts["trung_hop"] and m["ci"] and m["cn"]]
                if v and len(v) != self.px.get(so.id, {}).get("n"):
                    huong = {}
                    for m in v: huong[m["pu"]] = huong.get(m["pu"], 0) + 1
                    self.px[so.id] = {"n": len(v), "tv": so_dich.phan_vi([m["tre"] for m in v], .5), "huong": huong}
            return dict(ds=ds, vt=vt, s=s, phim=set(self.phim), qd=self.qd, t_qd=self.t_qd, kq=list(self.kq), dinh=self.dinh, che_do=self.sd.che_do, px=dict(self.px), tuoi=time.perf_counter() - self.t_may)


# ===================== vẽ =====================
_anh = {}


def icon(ten, x, y, c, mo=1.0):
    """icon món cắt từ game; chưa có ảnh thì ô chữ tắt"""
    NS = cs._ak()
    if ten not in _anh:
        f = os.path.join(ICON, ten + ".png"); _anh[ten] = NS.NSImage.alloc().initWithContentsOfFile_(f) if os.path.exists(f) else None
    a = _anh[ten]
    if a is None:
        cs._hcn(x, y, c, c, (0.25, 0.29, 0.38, mo), None, 5); cs._chu(x + c / 2, y + c / 2 - 6, NGAN.get(ten, ten)[:5], (*TRANG, mo), 9, True, True); return
    w, h = a.size(); k = c / max(w, h); w, h = w * k, h * k
    a.drawInRect_fromRect_operation_fraction_respectFlipped_hints_(NS.NSMakeRect(x + (c - w) / 2, y + (c - h) / 2, w, h), NS.NSZeroRect, NS.NSCompositingOperationSourceOver, mo, True, None)


def o_mon(ten, so, x, y, c=34, chac=True, het=False):
    """ô vuông: icon + số ở góc. het: mờ đi, gạch số 0"""
    cs._hcn(x, y, c, c, (0.16, 0.19, 0.26), (0.26, 0.31, 0.41), 6); icon(ten, x + 3, y + 3, c - 6, 0.25 if het else 1.0)
    chu = "0" if het else str(so) if chac else f"≤{so}"; r = 8 + 6 * len(chu)
    cs._hcn(x + c - r + 3, y + c - 12, r, 14, (0.45, 0.13, 0.15) if het else (0.07, 0.09, 0.13), None, 5); cs._chu(x + c - r / 2 + 3, y + c - 12, chu, TRANG + (1,) if not het else (1, 0.75, 0.75, 1), 10, True, True)


def thanh(x, y, w, ten, con, day, mau):
    cs._hcn(x, y, w, 15, (0.10, 0.12, 0.17), None, 5); cs._hcn(x, y, max(w * min(con / day, 1), 8), 15, (*mau, 0.85), None, 5); cs._chu(x + 6, y + 1, f"{ten} {so_(con, 1)}s", (0.05, 0.06, 0.1, 1) if con / day > .45 else (*TRANG, 1), 10, True)


def chi_so(x, y, nhan, so, co=TRANG):
    cs._chu(x, y, nhan, (*MO, 1), 9); cs._chu(x, y + 10, str(so), (*co, 1), 14, True)


def dong_ho(x, y, w, dh):
    """các hiệu ứng đang chạy của một người, tối đa 2 thanh"""
    ds = [(t, dh[k], d, m) for k, t, d, m in DONG_HO if dh.get(k, 0) > 0][:2]
    for i, (t, con, day, m) in enumerate(ds): b = (w - 6 * (len(ds) - 1)) / len(ds); thanh(x + i * (b + 6), y, b, t, con, day, m)
    if not ds: cs._hcn(x, y, w, 15, (0.10, 0.12, 0.17), None, 5); cs._chu(x + 6, y + 1, "không khiên", (*MO, 1), 10)


def the_dich(k, x, i, px, py, w, h):
    """thẻ một địch. Thẻ rộng (đấu 1 với 1) thì icon to, có tên món"""
    lon = w > 500
    co = MAY[i % len(MAY)]; song = x["song"]; c = x["chi_so"]; dang = x["nhot"]["dang"]
    cs._hcn(px, py, w, h, (0.115, 0.135, 0.19) if song else (0.09, 0.09, 0.11), (*(DO if dang else co), 0.9 if song else 0.25), 10, 2 if dang else 1.2)
    cs._tron(px + 17, py + 18, 7, (*co, 1 if song else .3)); cs._chu(px + 30, py + 8, cs._cat(x["ten"], 120, 14, True), (*(TRANG if song else MO), 1), 14, True)
    tt, mau = ("ĐÃ GỤC", MO) if not song else (f"ĐANG NHỐT {so_(x['nhot']['da_s'], 1)}s", DO) if dang else ("HẾT KIM", VANG) if x["het_kim"] else ("", MO)
    if tt: cs._hcn(px + w - 122, py + 8, 112, 18, (*mau, .22), (*mau, .9), 6); cs._chu(px + w - 66, py + 10, tt, (*mau, 1), 10.5, True, True)
    if not song: return
    chi_so(px + 12, py + 32, "TỐC", c["toc"]["gia_tri"]); chi_so(px + 58, py + 32, "TẦM BOM", str(c["tam"]["gia_tri"]) + ("" if c["tam"]["chac"] != "gia_dinh" else "?"))
    chi_so(px + 122, py + 32, "BOM", c["bom"]["gia_tri"]); chi_so(px + 160, py + 32, "BỊ NHỐT", f"{x['nhot']['tong']} lần"); p = k["px"].get(x["id"])
    chi_so(px + 222, py + 32, "PHẢN XẠ", so_(p["tv"]) + "s" if p else "chưa có", TRANG if p and p["n"] >= DU_MAU else MO)
    dong_ho(px + 12, py + 62, w - 24, x["dong_ho"])
    may = x["loai"] == "may"; mon = {**x["do_cuu"], **x["do_danh"]}; xx = px + 12
    ds = [("pet", x["pet"]["con_toi_da"])] * (not may) + [(m, mon[m]["con_toi_da"]) for m in O_DICH if mon[m]["toi_da"]]      # món không được mang (rank: khiên tự động) thì không hiện
    c, buoc, yy = (44, min(56, (w - 24) / len(ds)), py + 96) if lon else (34, min(38, (w - 24) / len(ds)), py + 84)
    for m, con in ds:
        o_mon(m, con, xx, yy, c, False, con <= 0)
        if lon: cs._chu(xx + c / 2, yy + c + 5, NGAN[m], (*MO, 1), 10, False, True)
        xx += buoc
    if may: cs._chu(xx + 6, py + 86, "máy: không pet,", (*MO, 1), 10); cs._chu(xx + 6, py + 99, "không món dame", (*MO, 1), 10)
    if p: ho = sorted(p["huong"].items(), key=lambda z: -z[1])[:2]; cs._chu(px + 12, py + (h - 20), cs._cat("Hay né: " + ", ".join(f"{TEN_NE.get(a, a)} {b}" for a, b in ho) + f"  ({p['n']} mẫu)", w - 24, 10.5), (*MO, 1), 10.5)
    else: cs._chu(px + 12, py + (h - 20), "Hay né: chưa có mẫu", (*MO, .7), 10.5)


TEN_NE = {"giu": "chạy thẳng", "trai": "rẽ trái", "phai": "rẽ phải", "nguoc": "quay đầu", "chay": "đang đứng thì chạy", "dung": "đứng lại"}      # so_dich.py: hướng mới so với hướng cũ của chính địch
DU_MAU = 5      # phản xạ dưới ngần này mẫu thì hiện mờ
def so_(v, n=2): return f"{v:.{n}f}".replace(".", ",")


def phim_(x, y, chu, bat, w=34, h=34, mau=XANH):
    cs._hcn(x, y, w, h, (*mau, .95) if bat else (0.16, 0.19, 0.26), (*mau, 1) if bat else (0.28, 0.33, 0.43), 7, 1.3); cs._chu(x + w / 2, y + h / 2 - 9, chu, (0.04, 0.07, 0.1, 1) if bat else (*MO, 1), 14, True, True)


def ban_nho(k, px, py, o):
    """bàn 15 x 13 thu nhỏ: thùng, tường, tia, bom, đường bot định đi, người"""
    s = k["s"]; luoi = s.get("luoi") or "0" * 195
    cs._hcn(px - 3, py - 3, 15 * o + 6, 13 * o + 6, (0.08, 0.10, 0.14), (0.26, 0.31, 0.41), 5)
    for i, ch in enumerate(luoi[:195]):
        x, y = px + i % 15 * o, py + i // 15 * o
        cs._hcn(x, y, o - 1, o - 1, (0.33, 0.37, 0.45) if ch == "1" else (0.55, 0.40, 0.22) if ch == "2" else (0.15, 0.18, 0.24), None, 2)
    for c, r, *_ in s.get("tia") or (): cs._hcn(px + c * o, py + r * o, o - 1, o - 1, (0.95, 0.25, 0.2, .85), None, 2)
    duong = k["qd"].get("duong") or []; m = next((n for n in k["vt"].values() if n["minh"]), None)
    if m and duong:
        NS = cs._ak(); p = NS.NSBezierPath.bezierPath(); p.moveToPoint_((px + m["x"] / 40 * o, py + m["y"] / 40 * o))
        for i in duong: p.lineToPoint_((px + (i % 15 + .5) * o, py + (i // 15 + .5) * o))
        cs._mau(*XANH, .95).setStroke(); p.setLineWidth_(2.5); p.setLineJoinStyle_(1); p.stroke(); i = duong[-1]; cs._hcn(px + i % 15 * o + 1, py + i // 15 * o + 1, o - 3, o - 3, (0, 0, 0, 0), (*XANH, 1), 3, 2)
    for b in s.get("bong") or (): cs._tron(px + (b[1] + .5) * o, py + (b[2] + .5) * o, o * .36, (0.25, 0.5, 1, 1) if b[6] else (0.62, 0.3, 0.9, 1), (1, 1, 1, .8), 1)
    j = 0
    for x in k["ds"]:
        n = k["vt"].get(x["id"])
        if x["loai"] != "minh": co = MAY[j % len(MAY)]; j += 1
        else: co = XANH
        if n and x["song"]: xx, yy = (n["x"], n["y"]) if n["minh"] else (n["x2"], n["y2"]); cs._tron(px + xx / 40 * o, py + yy / 40 * o, o * .42, (*co, 1), (1, 1, 1, 1), 1.4)


def ve(k):
    cs._hcn(0, 0, W, H, (0.07, 0.085, 0.12))
    if k is None:
        cs._chu(W / 2, H / 2 - 20, "Chưa có trận nào đang chạy", (*TRANG, 1), 18, True, True); cs._chu(W / 2, H / 2 + 8, "Bot vào trận là bảng tự hiện số", (*MO, 1), 12, False, True); return
    s = k["s"]; con = max(180 - (s.get("gio") or 0), 0); minh = next((x for x in k["ds"] if x["loai"] == "minh"), None); dich = [x for x in k["ds"] if x["loai"] != "minh"]
    # --- đầu bảng ---
    cs._chu(14, 10, f"{int(con // 60)}:{int(con % 60):02d}", (*(DO if con < 30 else TRANG), 1), 22, True); cs._chu(74, 11, "Đánh máy" if k["che_do"] == "may" else "Đánh rank", (*VANG, 1), 12, True)
    cs._chu(74, 26, "có khiên tự động" if k["che_do"] == "may" else "không khiên tự động, hết giờ là hoà", (*MO, 1), 10)
    cu = k["tuoi"] > 1.0
    cs._chu(W - 14 - 190, 11, f"Mình dính bom: {k['dinh']}", (*(DO if k["dinh"] else XANH), 1), 13, True); cs._chu(W - 14 - 190, 28, f"Địch còn sống: {sum(x['song'] for x in dich)}/{len(dich)}" + ("  ·  số cũ" if cu else ""), (*(DO if cu else MO), 1), 10.5)
    # --- mình ---
    y = 48; cs._hcn(10, y, W - 20, 112, (0.10, 0.155, 0.15), (*XANH, .75), 10, 1.4)
    if minh:
        c = minh["chi_so"]; cs._chu(24, y + 8, "MÌNH", (*XANH, 1), 11, True); cs._chu(24, y + 21, minh["ten"], (*TRANG, 1), 15, True)
        chi_so(110, y + 9, "TỐC", c["toc"]["gia_tri"]); chi_so(152, y + 9, "TẦM BOM", c["tam"]["gia_tri"]); chi_so(214, y + 9, "BOM", f"{c['bom']['gia_tri']}")
        chi_so(250, y + 9, "ĐANG NẰM", c["bom"]["dang_nam"]); chi_so(318, y + 9, "PET CỨU", f"≤ {minh['pet']['con_toi_da']}"); dong_ho(390, y + 16, W - 20 - 392, minh["dong_ho"])
        tui = s.get("tui") or {}; x = 24
        for ma, ten in TUI: o_mon(ten, tui.get(ma, 0), x, y + 50, 38, True, not tui.get(ma, 0)); cs._chu(x + 19, y + 92, NGAN[ten], (*MO, 1), 9, False, True); x += 48.5
    # --- địch ---
    y = 170; cot = 1 if len(dich) <= 1 else 2; rong = (W - 10 - 10 * cot) / cot; cao = 200 if cot == 1 else 144
    for i, x in enumerate(dich[:4]): the_dich(k, x, i, 10 + i % cot * (rong + 10), y + i // cot * (cao + 8), rong, cao)
    # --- di chuyển ---
    y = 474; cs._hcn(10, y, W - 20, H - y - 10, (0.10, 0.12, 0.17), (0.28, 0.33, 0.43), 10); cs._chu(24, y + 10, "DI CHUYỂN CỦA MÌNH", (*VANG, 1), 12, True)
    ban_nho(k, 26, y + 34, 17); xx = 306; p = k["phim"]
    phim_(xx + 38, y + 36, "↑", 126 in p); phim_(xx, y + 74, "←", 123 in p); phim_(xx + 38, y + 74, "↓", 125 in p); phim_(xx + 76, y + 74, "→", 124 in p)
    phim_(xx, y + 112, "Space", 49 in p, 110, 28, VANG)
    qd = k["qd"]; viec = VIEC.get(qd.get("viec"), qd.get("viec") or "…"); xr = xx + 134
    cs._chu(xr, y + 34, "ĐANG LÀM", (*MO, 1), 9.5); cs._chu(xr, y + 46, viec, (*TRANG, 1), 18, True)
    du = qd.get("du"); an = du is None or du >= 9
    cs._chu(xr, y + 76, "GIỜ DƯ ĐỂ THOÁT", (*MO, 1), 9.5); cs._chu(xr, y + 88, "an toàn" if an else so_(du) + " giây", (*(XANH if an or du >= .3 else VANG if du >= .1 else DO), 1), 15, True)
    cs._chu(xr, y + 114, "PHÍM MÓN", (*MO, 1), 9.5)
    for i, ma in enumerate((83, 84, 85, 86, 87, 88, 89, 91)): phim_(xr + i * 30, y + 127, str(i + 1), ma in p, 26, 22)
    cs._chu(xx, y + 164, "MÓN VỪA DÙNG", (*MO, 1), 9.5)
    for i, (g, mon, kq, tot) in enumerate(reversed(k["kq"])): cs._chu(xx, y + 178 + i * 17, f"giây {g:.0f}", (*MO, 1), 11); cs._chu(xx + 62, y + 178 + i * 17, mon, (*TRANG, 1), 12); cs._chu(xx + 190, y + 178 + i * 17, kq, (*(XANH if tot else VANG if kq == "gặp khiên" else DO), 1), 12, True)
    if not k["kq"]: cs._chu(xx, y + 178, "chưa dùng món nào", (*MO, .8), 11)
    cs._chu(W - 24 - 300, y + 257, "≤ 3 = còn nhiều nhất 3 (game không cho thấy túi địch)", (*MO, .85), 10)
    x = 26
    for co, chu in ((XANH, "mình + đường đi"), ((0.25, 0.5, 1), "bom mình"), ((0.62, 0.3, 0.9), "bom địch")): cs._tron(x + 4, y + 264, 4, (*co, 1)); cs._chu(x + 12, y + 257, chu, (*MO, 1), 10); x += 34 + 6.2 * len(chu)


def ra_png(k, file, phong=2.0):
    cu = cs.W, cs.H, cs.ve
    try: cs.W, cs.H, cs.ve = W, H, ve; cs.ve_ra_png(k, file, phong)
    finally: cs.W, cs.H, cs.ve = cu


# ===================== cửa sổ =====================
def cho_dat(NS):
    """đặt sát bên cửa sổ game HLM36 (chỗ nào còn đủ rộng), không thấy thì góc phải màn hình"""
    import Quartz
    man = NS.NSScreen.mainScreen().visibleFrame(); x, y = man.origin.x + man.size.width - W - 10, man.origin.y + man.size.height - H - 30
    try:
        import an_toan
        pid = an_toan.tim_pid(an_toan.HO_SO["hlm36"]["lenh"])[0]
        for w in Quartz.CGWindowListCopyWindowInfo(Quartz.kCGWindowListOptionOnScreenOnly, 0) or ():
            b = w["kCGWindowBounds"]
            if w["kCGWindowOwnerPID"] != pid or b["Width"] < 400: continue
            if b["X"] + b["Width"] + W <= man.origin.x + man.size.width: x = b["X"] + b["Width"] + 6
            elif b["X"] - W >= man.origin.x: x = b["X"] - W - 6
            y = max(NS.NSScreen.screens()[0].frame().size.height - b["Y"] - H - 28, man.origin.y); break
    except Exception as e: print("không dò được cửa sổ game:", e, flush=True)
    return x, y


def mo_cua_so(td):
    NS = cs._ak(); import objc
    from Foundation import NSObject, NSTimer

    class VungTD(NS.NSView):
        def isFlipped(self): return True
        def drawRect_(self, r):
            try: ve(self.k)
            except Exception as e: cs._hcn(0, 0, W, 22, (0.4, 0, 0)); cs._chu(8, 4, f"lỗi vẽ: {type(e).__name__} {e}"[:110], (1, 1, 1, 1), 11)
    VungTD.k = None

    class NhipTD(NSObject):
        def tick_(self, _): self.vung.k = td.khung(); self.vung.setNeedsDisplay_(True)
        def applicationShouldTerminateAfterLastWindowClosed_(self, a): return True

    app = NS.NSApplication.sharedApplication(); app.setActivationPolicy_(NS.NSApplicationActivationPolicyAccessory)
    ds = NhipTD.alloc().init(); app.setDelegate_(ds); x, y = cho_dat(NS)
    kieu = NS.NSWindowStyleMaskTitled | NS.NSWindowStyleMaskClosable | NS.NSWindowStyleMaskMiniaturizable | NS.NSWindowStyleMaskNonactivatingPanel
    w = NS.NSPanel.alloc().initWithContentRect_styleMask_backing_defer_(NS.NSMakeRect(x, y, W, H), kieu, NS.NSBackingStoreBuffered, False)
    w.setTitle_("Theo dõi HLM36"); w.setBecomesKeyOnlyIfNeeded_(True); w.setHidesOnDeactivate_(False); w.setReleasedWhenClosed_(False)
    ds.vung = VungTD.alloc().initWithFrame_(NS.NSMakeRect(0, 0, W, H)); w.setContentView_(ds.vung); w.orderFrontRegardless()      # hiện lên mà không giành bàn phím
    ds.timer = NSTimer.scheduledTimerWithTimeInterval_target_selector_userInfo_repeats_(1 / 15, ds, b"tick:", None, True); app.run()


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
    threading.Thread(target=(lambda: td.chay(a.xem, a.tu)) if a.xem else td.truc_tiep, daemon=True).start(); mo_cua_so(td)


if __name__ == "__main__":
    main()
