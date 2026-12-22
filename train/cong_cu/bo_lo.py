"""bo_lo.py (16/12/2026): CƠ HỘI BỎ LỠ CẢ TRẬN. Sau lô chỉ biết số gộp + 10 s cuối trước trúng đầu; lỗi KHÔNG dẫn tới trúng (kẹt hốc
không đặt bóng, bỏ đồ cần, né muộn, đứng vô lý) thì không ai thấy. File này quét TOÀN BỘ mỗi lượt và liệt kê từng sự kiện có giây + ô
+ lý do não ghi lúc đó. `cham_diem.py --tom_tat` gọi `muc_tom_tat(ds)` -> mục "Cơ hội bỏ lỡ (cả trận)" (+ file đầy đủ `<tóm tắt>_bo_lo.md`).

5 loại (mỗi loại 1 mã; ngưỡng ở hằng số đầu file):
  hoc    1. KẸT HỐC KÍN: vùng đi được quanh mình <= HOC_MAX ô (không đường ra) liền >= HOC_S s, trong khi CÓ ô đặt phá được thùng / khối
         + còn >= 1 ô an toàn tới kịp (tầm mình + bình Nước; nổ ~NO_SAU s) + còn suất bóng mà KHÔNG đặt (luật 33: 1 ô an toàn là đủ)
  mon    2. ĐỒ CẦN (Bóng / Nước / Giày chưa MAX, bán kính MON_R ô theo khoảng cách thẳng, luật 27) hiện >= MON_S s, đường tới an toàn
         (không đi qua vùng bóng đang nằm), mà không đi nhặt (viec != nhat, không đang né). Kết cục: mình ăn / mất (máy ăn hoặc tia phá) / còn tới hết trận
  suat   3. CÒN SUẤT BÓNG + thùng trong tia của ô <= SUAT_BUOC bước + có đường rút an toàn mà KHÔNG đặt >= SUAT_S s (luật 28; không tính khung hốc kín: đã ở loại 1)
  muon   4. NÉ MUỘN: bóng MỚI hiện (không phải bóng mình đặt) mà thân đang trong tia; từ lúc hiện tới lúc BẮT ĐẦU chạy (thân dịch >= DICH_CHAY ô)
         > MUON_S s ("muon"); hoặc đích né là NGÕ CỤT (<= 1 lối) rồi bị kẹt trong NGO_CUT_S s ("ngo_cut")
  dung   5. ĐỨNG / LẮC >= DUNG_S s không lý do chính đáng (phân loại của lien_mach.py: không thuộc nhốt, bảng V, kẹt không đường né, đặt bóng...)

Nguồn dữ liệu: quyet_dinh.txt (khung + dòng sự kiện + log `#`), lenh.jsonl (qua lien_mach), và BÀN do phát lại ảnh qua NaoNe (nao/nao.py,
CHỈ lấy nhận diện: khối / thùng phá được `dia.thung()`, ô chặn `ban.hop`, bóng `ban.thay`, đồ rơi `do_roi`; KHÔNG dùng quyết định phát lại),
lưu cache `<thư mục trận>/bo_lo_ban.json` (phát lại ~1 phút / lượt; xoá file hoặc `--lam_lai` để làm lại). Không bấm, không chụp, không đụng game.

Chạy riêng:  python cong_cu/bo_lo.py [--lam_lai] [--ra FILE] <thư mục trận> ...   (hoặc 1 thư mục tóm tắt: không có; liệt kê tay)
In: bảng gộp + danh sách đầy đủ từng sự kiện (mã, giây vào–ra, ô, lý do). Mở ảnh: du_lieu/ghi/<trận>/<giây 4 số>.<hai số>.jpg|png gần giây ghi."""
import sys, os, json, re, bisect, collections
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from chung.hang_so import COT, HANG, TUONG_CHAN as TUONG_TC15, HUONG, NO_SAU, BUOC_NICK, BUOC, GHI

# ---------------- ngưỡng (đổi ở đây) ----------------
HOC_MAX = 6          # ô: vùng đi được <= chừng này (không tính bóng) = hốc kín
HOC_S = 5.0          # s: kẹt hốc mà không đặt (có cơ hội) liền >= chừng này
MON_R = 7.0          # ô: bán kính ưu tiên ăn đồ (luật 27)
MON_AN_S = 4.0       # s: đồ rồi cũng được mình ăn thì chỉ báo khi chậm >= chừng này
MON_S = 2.0          # s: đồ cần hiện + tới được mà không đi nhặt
SUAT_BUOC = 2        # bước: thùng + ô đặt trong chừng này bước từ chân
SUAT_S = 3.0         # s: còn suất + có chỗ + có đường rút mà không đặt
MUON_S = 0.5         # s: từ lúc bóng hiện tới lúc bắt đầu chạy (khi thân trong tia)
DICH_CHAY = 0.25     # ô: thân dịch >= chừng này kể từ lúc bóng hiện = đã bắt đầu chạy
NGO_CUT_S = 3.0      # s: né vào ngõ cụt rồi kẹt (viec ket) trong chừng này
DUNG_S = 2.0         # s: đứng / lắc không lý do
BUOC_MAC_DINH = 0.2  # s / ô nếu không biết nick
LAY_MAU_S = 0.2      # s: khoảng cách giữa 2 lần đánh giá (khung ghi ~11 / s)
GOP_KHE_S = 0.7      # s: khe hở được nối khi gộp các khung liên tiếp thành 1 sự kiện
BOM_SONG_S = NO_SAU + 0.5   # s: bóng mình còn chiếm suất sau khi đặt
TIA_CUOI_S = 1.0     # s: tia còn nguy hiểm sau giờ nổ
DO_LAY_MAU_S = 0.5   # s: phát lại: nhìn đồ rơi mỗi chừng này
VER = 3   # cache cũ (không có khoá "tuong") = Thuyền chiến 15
TUONG = set(TUONG_TC15)   # ô tường chặn tia / chặn đi của map ĐANG quét (quet() gán từ cache; không giả định map)
LOAI = ["hoc", "mon", "suat", "muon", "dung"]
TEN = {"hoc": "1 kẹt hốc kín không đặt bóng", "mon": "2 đồ cần không đi nhặt", "suat": "3 còn suất + thùng + đường rút mà không đặt",
       "muon": "4 né muộn / né vào ngõ cụt", "dung": "5 đứng / lắc không lý do"}
DO_TOT = ("giay", "bom", "nuoc")
TEN_DO = {"giay": "Giày", "bom": "Bóng", "nuoc": "Nước"}
CHI_SO_MAX = {"bom": 7, "nuoc": 6, "giay": 4}   # số món nhặt tối đa (như nao.CHI_SO_MAX)
KHONG_DOC = ("nền làn giả", "bấm Radar", "lẽ ra khiên", "xuyên", "nhận ra mũ", "điều khiển được", "vòng", "lực")


def nick_cua(thu):
    b = os.path.basename(thu.rstrip("/")).lower()
    return "hlm36" if "hlm36" in b else "bluee" if "bluee" in b else "?"


def tag_map(thu):
    """nhãn map trong tên thư mục (`..._hlm36_tc15_tap_boss`, `..._bluee_xk3_tap_boss`); None = thư mục cũ (Thuyền chiến 15)"""
    m = re.search(r"_(?:hlm36|bluee)_([a-z]+\d+)_tap_boss", os.path.basename(thu.rstrip("/")))
    return m.group(1) if m else None


def ten_nick(thu): return {"hlm36": "HLM36", "bluee": "BLUEE"}.get(nick_cua(thu), "?")


# ======================================================================
# 1. BÀN do phát lại ảnh (cache)
# ======================================================================
def ghi_ban(thu):
    """phát lại NaoNe trên ảnh, ghi cache bàn. Trả dict. Chạy trong tiến trình con (pool) hoặc trực tiếp."""
    import glob, cv2
    from chung import hang_so   # noqa: thêm ../cap vào sys.path
    from nao.nao import NaoNe
    from nhan_dien.nhin_hud import do_roi
    anh = sorted(glob.glob(os.path.join(thu, "*.jpg")) + glob.glob(os.path.join(thu, "*.png")), key=lambda x: os.path.basename(x)[:-4])   # ảnh có thể là .jpg hoặc .png (đổi đuôi cùng tên)
    nao = NaoNe(os.path.basename(thu.rstrip("/")), False)
    tag = tag_map(thu); map_tc = tag in (None, "tc15")
    ban, bom, do = [], [], []
    ban_cu = bom_cu = do_cu = None; t_do = -9.0
    for p in anh:
        try: now = float(os.path.basename(p)[:-4])
        except ValueError: continue
        a = cv2.imread(p)
        if a is None: continue
        try: nao.buoc(a, now)
        except Exception: continue
        b = nao.ban
        thung = sorted(nao.dia.thung()) if (nao.dia is not None and map_tc) else sorted(b.hop)   # map lạ (Xứ Kẹo...): không có bố cục gốc, coi mọi khối nhận bằng màu là phá được
        hop = sorted(b.hop)
        k = (thung, hop)
        if k != ban_cu: ban.append([round(now, 2), [list(o) for o in thung], [list(o) for o in hop]]); ban_cu = k
        bo = sorted([o[0], o[1], round(t0, 2), b.tam_rieng.get(o, b.tam)] for o, t0 in b.thay.items() if o not in b.tam_rieng)   # bóng phát lại tự đặt (tam_rieng) là GIẢ: bóng mình thật lấy từ dòng dat_bong
        if bo != bom_cu: bom.append([round(now, 2), bo]); bom_cu = bo
        if now - t_do >= DO_LAY_MAU_S:
            t_do = now
            try: d = sorted([o[0], o[1], k2[0]] for o, k2 in do_roi(a).items() if k2[0] in DO_TOT)
            except Exception: d = do_cu or []
            if d != do_cu: do.append([round(now, 2), d]); do_cu = d
            elif not do: do.append([round(now, 2), d])
    return {"ver": VER, "map": "tc15" if map_tc else tag or "la", "tuong": sorted(list(o) for o in nao.ban.tuong_chan), "ban": ban, "bom": bom, "do": do, "ket": round(now, 2) if anh else 0}


def _cache_path(thu): return os.path.join(thu, "bo_lo_ban.json")


def _lam_ban(thu):
    kq = ghi_ban(thu)
    json.dump(kq, open(_cache_path(thu), "w"), separators=(",", ":"))
    return thu


def nap_ban(thu, lam_lai=False):
    f = _cache_path(thu)
    if not lam_lai and os.path.exists(f):
        try:
            d = json.load(open(f))
            if d.get("ver") == VER: return d
        except Exception: pass
    _lam_ban(thu)
    return json.load(open(f))


def chuan_bi(dirs, lam_lai=False, procs=3):
    """làm cache bàn cho các thư mục chưa có (song song, nice 10 để không giành CPU của tool đang chạy trận)"""
    can = [d for d in dirs if lam_lai or not os.path.exists(_cache_path(d))]
    if not can: return
    if len(can) == 1 or procs <= 1:
        for d in can: _lam_ban(d)
        return
    import multiprocessing as mp
    with mp.get_context("spawn").Pool(min(procs, len(can)), initializer=_khoi) as pool:
        for _ in pool.imap_unordered(_lam_ban, can): pass


def _khoi():
    try: os.nice(10)
    except OSError: pass


class Dong:
    """dãy (giây, giá trị) đã sắp: giá trị có hiệu lực tại giây t = bản ghi cuối có giây <= t"""
    def __init__(self, ds):
        self.t = [x[0] for x in ds]; self.ds = ds

    def tai(self, t, mac_dinh=None):
        i = bisect.bisect_right(self.t, t + 1e-6) - 1
        return self.ds[i] if i >= 0 else mac_dinh


# ======================================================================
# 2. ĐỌC trận (quyet_dinh.txt)
# ======================================================================
def doc_tran(thu):
    kh, sk, lg, t_chet = [], [], [], None
    f = os.path.join(thu, "quyet_dinh.txt")
    if not os.path.exists(f): return None
    for s in open(f, errors="replace"):
        s = s.strip()
        if s.startswith("{"):
            try: d = json.loads(s)
            except ValueError: continue
            if d.get("toi") and "viec" in d and "bong" in d: kh.append(d)
            elif d.get("chet") and t_chet is None: t_chet = d.get("t")
        elif s.startswith("#"):
            p = s[1:].split(None, 1)
            try: lg.append((float(p[0]), p[1] if len(p) > 1 else ""))
            except (ValueError, IndexError): pass
        elif s:
            p = s.split(None, 2)
            try: sk.append((float(p[0]), p[1] if len(p) > 1 else "?", p[2] if len(p) > 2 else ""))
            except (ValueError, IndexError): pass
    kh.sort(key=lambda d: d["t"])
    if t_chet is None:
        tc = [t for t, l, _ in sk if l == "chet"]; t_chet = tc[0] if tc else None
    return {"kh": kh, "sk": sk, "lg": lg, "t_chet": t_chet}


def _o_cua(p): return (int(p[0]), int(p[1]))


# ======================================================================
# 3. hình học bàn
# ======================================================================
def vung(b, tam, hop):
    """ô tia của bóng ở b (như Ban.vung): dừng ở tường, gồm khối đầu tiên rồi dừng"""
    o = [b]
    for dc, dr in HUONG:
        for k in range(1, tam + 1):
            c, r = b[0] + dc * k, b[1] + dr * k
            if not (0 <= c < COT and 0 <= r < HANG) or (c, r) in TUONG: break
            o.append((c, r))
            if (c, r) in hop: break
    return o


def lang_gieng(o):
    for dc, dr in HUONG:
        c, r = o[0] + dc, o[1] + dr
        if 0 <= c < COT and 0 <= r < HANG: yield (c, r)


def vung_di(p, chan, cap=99, cam=()):
    """ô đi được từ p (BFS 4 hướng qua ô không chặn); dừng sớm khi > cap ô. Trả (tập ô, dict khoảng cách)"""
    kc = {p: 0}; hang = [p]
    for o in hang:
        for q in lang_gieng(o):
            if q in kc or q in chan or q in TUONG or q in cam: continue
            kc[q] = kc[o] + 1; hang.append(q)
            if len(kc) > cap: return set(kc), kc
    return set(kc), kc


class Ctx:
    """bàn tại 1 giây: hop (chặn), thung (phá được), bóng {ô: (t0, tầm)}"""
    def __init__(self, t, ban, bom, own, tam_minh, buoc):
        b = ban.tai(t)
        self.thung = {tuple(o) for o in b[1]} if b else set()
        self.hop = {tuple(o) for o in b[2]} if b else set()
        self.chan = self.hop | self.thung
        self.bom = {}
        bb = bom.tai(t)
        if bb:
            for c, r, t0, tam in bb[1]: self.bom[(c, r)] = (t0, tam)
        for o, td in own:   # bóng mình vừa đặt (có thể chưa hiện / đã nổ nhưng tia còn)
            if td <= t < td + NO_SAU + TIA_CUOI_S + 0.3 and o not in self.bom: self.bom[o] = (td + 0.4, tam_minh)
        self.t = t; self.tam_minh = tam_minh; self.buoc = buoc
        self._nguy = None

    def nguy(self):
        """ô dính tia của bóng sắp nổ / vừa nổ (nổ trong [t - 1, t + 6])"""
        if self._nguy is None:
            n = set()
            for b, (t0, tam) in self.bom.items():
                if t0 + NO_SAU >= self.t - TIA_CUOI_S and t0 + NO_SAU <= self.t + 6.0: n.update(vung(b, tam, self.hop))
            self._nguy = n
        return self._nguy

    def cho_dat(self, o):
        """đặt bóng mình ở o có ích + thoát kịp? Trả (số thùng chạm, bước tới ô an toàn, ô an toàn) hoặc None. Đường rút đi qua ô không chặn,
        không phải ô bóng khác, không trong vùng nguy hiểm bóng khác; ô an toàn ngoài tia bóng mới + ngoài vùng nguy hiểm."""
        if o in self.bom or o in self.hop or o in self.thung: return None
        v = vung(o, self.tam_minh, self.hop)
        hit = [c for c in v if c != o and c in self.thung]
        if not hit: return None
        vs = set(v); ng = self.nguy(); kmax = int((NO_SAU - 0.5) / self.buoc)
        kc = {o: 0}; hang = [o]
        for q in hang:
            if kc[q] >= kmax: continue
            for w in lang_gieng(q):
                if w in kc or w in self.chan or w in TUONG or w in self.bom or w in ng: continue
                kc[w] = kc[q] + 1; hang.append(w)
                if w not in vs: return (len(hit), kc[w], w)
        return None

    def toi_duoc(self, p, o, kmax=30):
        """số bước từ p tới o qua ô không chặn, không phải ô bóng, không trong vùng nguy hiểm; None nếu không"""
        if p == o: return 0
        ng = self.nguy(); kc = {p: 0}; hang = [p]
        for q in hang:
            if kc[q] >= kmax: continue
            for w in lang_gieng(q):
                if w in kc or w in self.chan or w in TUONG or w in self.bom: continue
                if w in ng and w != o: continue
                kc[w] = kc[q] + 1
                if w == o: return kc[w]
                hang.append(w)
        return None


# ======================================================================
# 4. quét 1 lượt
# ======================================================================
def _gop(mocs, khe=GOP_KHE_S):
    """mocs: [(t, dữ liệu)] đã sắp -> [(t0, t1, [dữ liệu])] nối khung cách nhau <= khe"""
    out = []
    for t, d in mocs:
        if out and t - out[-1][1] <= khe: out[-1][1] = t; out[-1][2].append(d)
        else: out.append([t, t, [d]])
    return out


def _ly(tr, t0, t1, tru=()):
    """lý do não ghi: <= 2 dòng log `#` đáng đọc (bỏ nhiễu) trong [t0 - 4, t1]; dòng lặp chỉ giữ cái cuối; kèm việc nhiều nhất"""
    ds = []
    for t, s in tr["lg"]:
        if t0 - 4.0 <= t <= t1 + 0.3 and not any(k in s for k in KHONG_DOC) and not any(k in s for k in tru):
            s = re.sub(r"\s*\(\d+(\.\d+)?s\)\s*$", "", s)
            ds.append((t, s))
    gon = []
    for t, s in ds:
        khoa = re.sub(r"\(\d+, \d+\)", "(o)", s)
        gon = [(tt, ss) for tt, ss in gon if re.sub(r"\(\d+, \d+\)", "(o)", ss) != khoa]
        gon.append((t, s))
    return "; ".join(f"{t:.1f}s {s[:90]}" for t, s in gon[-2:])


def _viec_chinh(kh, t0, t1):
    c = collections.Counter(d["viec"] for d in kh if t0 <= d["t"] <= t1)
    return "/".join(k for k, _ in c.most_common(2)) or "?"


def quet(thu, lam_lai=False):
    """liệt kê sự kiện 1 lượt: [{loai, kieu, t0, t1, dai, o, ly, ...}]. None nếu thiếu dữ liệu"""
    tr = doc_tran(thu)
    if not tr or len(tr["kh"]) < 20: return None
    kh = tr["kh"]; t_het = (tr["t_chet"] - 0.3) if tr["t_chet"] else kh[-1]["t"]
    kh = [d for d in kh if d["t"] <= t_het]
    if len(kh) < 20: return None
    bd = nap_ban(thu, lam_lai)
    global TUONG
    TUONG = {tuple(o) for o in bd["tuong"]} if bd.get("tuong") else set(TUONG_TC15)
    ban = Dong(bd["ban"]); bom = Dong(bd["bom"]); do = Dong(bd["do"])
    nick = nick_cua(thu); buoc = BUOC_NICK.get(nick, BUOC_MAC_DINH)
    own = []; nhat = []   # bóng mình đặt (ô, giây); món nhặt (giây, ô, loại)
    for t, l, r in tr["sk"]:
        if l == "dat_bong":
            m = re.match(r"\[(\d+), (\d+)\]", r)
            if m: own.append(((int(m.group(1)), int(m.group(2))), t))
        elif l == "nhat":
            m = re.match(r"\[(\d+), (\d+)\] (\w+)", r)
            if m: nhat.append((t, (int(m.group(1)), int(m.group(2))), m.group(3)))
    ev = []
    t_dat = [t for _, t in own]
    def dem_nhat(t, loai): return sum(1 for tt, _, l in nhat if tt <= t and l == loai)
    def tam_minh(t): return 2 + dem_nhat(t, "nuoc")
    def suat_trong(t): return 2 + dem_nhat(t, "bom") - sum(1 for td in t_dat if td <= t < td + BOM_SONG_S)
    def trong_o(d):   # ô thân
        return [tuple(o) for o in d.get("than") or []] or [_o_cua(d["toi"])]

    # ---- mẫu thưa: đánh giá mỗi LAY_MAU_S ----
    mau = []; tl = -9
    for d in kh:
        if d["t"] - tl >= LAY_MAU_S - 1e-6: mau.append(d); tl = d["t"]
    # ---- 1 hốc + 3 suất ----
    hoc_m, suat_m, hoc_trong = [], [], set()
    for d in mau:
        t = d["t"]; p = _o_cua(d["toi"])
        if t < 1.0: continue
        cx = Ctx(t, ban, bom, own, tam_minh(t), buoc)
        if p in cx.hop: continue
        reg, kc = vung_di(p, cx.hop | cx.thung, HOC_MAX)   # vùng đi được (không tính bóng, thùng là chặn)
        la_hoc = len(reg) <= HOC_MAX
        if la_hoc: hoc_trong.add(round(t, 2))
        if d["viec"] in ("ne", "nhot", "kinh_soi", "day", "dat"): continue
        te = d.get("te")
        if te is not None and te < 4.0: continue
        if suat_trong(t) < 1: continue
        if p in cx.nguy() or any(o in cx.nguy() for o in trong_o(d)): continue
        if la_hoc:
            ung = [(cx.cho_dat(o), o) for o in reg]
            ung = [(r, o) for r, o in ung if r]
            if ung:
                r, o = max(ung, key=lambda x: (x[0][0], -x[0][1]))
                hoc_m.append((t, {"o": o, "vung": len(reg), "an_toan": r[2], "buoc": r[1], "thung": r[0], "viec": d["viec"]}))
        else:
            if d["viec"] == "nhat": continue
            reg2, kc2 = vung_di(p, cx.hop | cx.thung, 99)
            ung = [(cx.cho_dat(o), o) for o in reg2 if kc2[o] <= SUAT_BUOC]
            ung = [(r, o) for r, o in ung if r]
            if ung:
                r, o = min(ung, key=lambda x: (kc2[x[1]], -x[0][0]))
                suat_m.append((t, {"o": o, "cach": kc2[o], "an_toan": r[2], "buoc": r[1], "thung": r[0], "viec": d["viec"]}))
    # "không đặt" = không có lệnh đặt trong sự kiện: tách ở mỗi lần đặt giữa chừng
    for mocs, nguong, loai in ((hoc_m, HOC_S, "hoc"), (suat_m, SUAT_S, "suat")):
        for t0, t1, ds in _gop(mocs):
            # tách theo lần đặt giữa chừng
            cat = [t0] + [td for td in t_dat if t0 < td < t1] + [t1 + 1e-9]
            for a, b in zip(cat, cat[1:]):
                sub = [x for tt, x in mocs if a <= tt < b + 1e-6 and tt >= a]
                tt_ = [tt for tt, x in mocs if a <= tt < b + 1e-6]
                if not tt_: continue
                s0, s1 = tt_[0], tt_[-1] + LAY_MAU_S
                if s1 - s0 >= nguong:
                    e = sub[len(sub) // 2]
                    ev.append({"loai": loai, "t0": s0, "t1": s1, "o": list(e["o"]), "ly": _ly(tr, s0, s1),
                               "them": f"vùng {e['vung']} ô; " if loai == "hoc" else "",
                               "co": f"đặt {tuple(e['o'])} chạm {e['thung']} thùng, rút tới {tuple(e['an_toan'])} sau {e['buoc']} bước",
                               "viec": _viec_chinh(kh, s0, s1)})

    # ---- 2 đồ cần ----
    mon = {}   # (ô, loại) -> [(t, trạng thái)]
    for i in range(len(do.ds)):
        t, ds = do.ds[i]; t_sau = do.ds[i + 1][0] if i + 1 < len(do.ds) else bd["ket"]
        for c, r, l in ds: mon.setdefault(((c, r), l), []).append((t, t_sau))
    vi_tri = Dong([[d["t"], d["toi"], d["viec"], d.get("te")] for d in kh])
    for (o, l), kd in mon.items():
        # nối các đoạn liên tiếp (khe <= 1 s: người đè / tia che làm mất 1–2 lần nhìn)
        doan = []
        for a, b in kd:
            if doan and a - doan[-1][1] <= 1.0: doan[-1][1] = b
            else: doan.append([a, b])
        for a, b in doan:
            b_ = min(b, t_het)
            if b_ - a < MON_S: continue
            gio = [d for d in mau if a <= d["t"] <= b_]
            ok = []
            for d in gio:
                t = d["t"]; p = _o_cua(d["toi"])
                if (o[0] - d["toi"][0]) ** 2 + (o[1] - d["toi"][1]) ** 2 > MON_R ** 2: continue
                if dem_nhat(t, l) >= CHI_SO_MAX[l] or d["viec"] in ("nhot", "kinh_soi", "day"): continue
                bb = bom.tai(t)
                if bb and any((c, r) == o for c, r, *_ in bb[1]): continue   # bóng đặt (không phải đồ)
                cx = Ctx(t, ban, bom, own, tam_minh(t), buoc)
                if o in cx.hop or o in cx.thung or o in cx.nguy(): continue
                k = cx.toi_duoc(p, o)
                if k is None: continue
                te = d.get("te")
                if d["viec"] in ("ne", "ket") or (te is not None and te < 3.0 and p in cx.nguy()): continue
                if d["viec"] == "nhat": continue
                ok.append((t, {"k": k, "viec": d["viec"]}))
            for t0, t1, ds in _gop(ok, 0.8):
                if t1 - t0 + LAY_MAU_S < MON_S: continue
                # kết cục
                mat = b < bd["ket"] - 1.0 and b_ == b
                if not mat: kq = "còn tới hết trận" if b_ == b else "còn khi gục"
                else:
                    gan = any(abs(tt - b) <= 2.0 and oo == o for tt, oo, _ in nhat) or any(
                        d["t"] >= b - 1.2 and d["t"] <= b + 0.5 and abs(d["toi"][0] - o[0] - 0.5) < 1.2 and abs(d["toi"][1] - o[1] - 0.5) < 1.2 for d in kh)
                    kq = "mình ăn sau đó" if gan else "MẤT (máy ăn hoặc tia phá)"
                if kq == "mình ăn sau đó" and t1 - t0 + LAY_MAU_S < MON_AN_S: continue   # chậm chút nhưng rồi ăn: chỉ báo khi chậm >= MON_AN_S
                ev.append({"loai": "mon", "t0": t0, "t1": t1 + LAY_MAU_S, "o": list(o), "ly": _ly(tr, t0, t1, ("giày", "bước")),
                           "them": f"{TEN_DO[l]} ở {tuple(o)} hiện {a:.1f}–{b:.1f}s; ", "co": f"cách {ds[0]['k']} bước, kết cục: {kq}",
                           "viec": _viec_chinh(kh, t0, t1), "kq": kq, "mon": l})

    # ---- 4 né muộn ----
    cuoi_thay = {}
    for i, d in enumerate(kh):
        cur = {tuple(o) for o in d["bong"]}
        t = d["t"]
        moi = {b for b in cur if t - cuoi_thay.get(b, -99) > 1.5}   # bóng chập chờn (mất rồi hiện lại < 1,5 s) không phải bóng mới
        for b in cur: cuoi_thay[b] = t
        for b in moi:
            if any(abs(o[0] - b[0]) + abs(o[1] - b[1]) <= 1 and td - 0.7 <= t <= td + 0.5 for o, td in own): continue   # bóng mình vừa đặt (ô ước lượng lệch <= 1 khi thân vắt 2 ô)
            cx = Ctx(t, ban, bom, own, tam_minh(t), buoc)
            tam = d.get("tam") or 2
            V = set(vung(b, tam, cx.hop))
            thanh = trong_o(d)
            if not any(o in V for o in thanh): continue
            if d["viec"] == "ket" or d.get("bb", 0) > 0.30: continue   # kẹt không đường / bị nhốt: không phải phản ứng muộn
            # lúc bắt đầu chạy: thân dịch >= DICH_CHAY ô so với lúc bóng hiện, hoặc ra khỏi tia
            p0 = d["toi"]; tre = None; dich = None
            for e in kh[i:i + 60]:
                if e["t"] - t > 3.0: break
                if abs(e["toi"][0] - p0[0]) + abs(e["toi"][1] - p0[1]) >= DICH_CHAY or not any(o in V for o in trong_o(e)):
                    tre = e["t"] - t; break
            if tre is None: continue   # không nhúc nhích 3 s (húc / nhốt / kẹt): không phải phản ứng muộn, đã tính ở loại 5
            # đã chạy sẵn ngay trước lúc hiện (đang đi): không tính muộn
            truoc = [e for e in kh[max(0, i - 6):i] if t - e["t"] <= 0.25]
            if truoc and abs(truoc[0]["toi"][0] - p0[0]) + abs(truoc[0]["toi"][1] - p0[1]) >= DICH_CHAY * 0.8: continue
            if tre > MUON_S:
                con = (t + NO_SAU) - (t + tre)
                ev.append({"loai": "muon", "kieu": "muon" if d["viec"] != "ne" else "cho_ne", "t0": t, "t1": t + tre, "o": list(b), "ly": _ly(tr, t - 1.0, t + tre),
                           "them": f"bóng {tuple(b)} (tầm {tam}) hiện, thân {[o for o in thanh if o in V][0]} trong tia; ", "co": f"chạy sau {tre:.2f} s (còn ~{con:.1f} s tới nổ), việc {d['viec']}" + (" [đã ở chế độ né: đường né có bước CHỜ hoặc đang bị chặn, không hẳn phát hiện muộn]" if d["viec"] == "ne" else ""),
                           "viec": _viec_chinh(kh, t, t + tre), "tre": tre})
            # đích né
            dg = None
            for e in kh[i:i + 40]:
                if e["t"] - t > 1.5: break
                if e["viec"] == "ne" and e.get("duong"): dg = tuple(e["duong"][-1]); t_dg = e["t"]; break
            if dg is not None:
                loi = [q for q in lang_gieng(dg) if q not in cx.chan and q not in TUONG and q not in cx.bom]
                if len(loi) <= 1:
                    ket = [e["t"] for e in kh if t_dg <= e["t"] <= t_dg + NGO_CUT_S and e["viec"] == "ket"]
                    if ket:
                        ev.append({"loai": "muon", "kieu": "ngo_cut", "t0": t_dg, "t1": ket[0], "o": list(dg), "ly": _ly(tr, t_dg - 1.0, ket[0]),
                                   "them": f"né tới {dg} chỉ {len(loi)} lối; ", "co": f"rồi kẹt không đường né lúc {ket[0]:.1f}s", "viec": "ne>ket", "tre": 0.0})

    # ---- 5 đứng / lắc ----
    try:
        from cong_cu import lien_mach as LM
        d5 = LM.do(thu)
    except Exception:
        d5 = None
    if d5:
        for t0, dai, lb in d5["lang"]:
            if dai >= DUNG_S and lb not in LM.HOP_LE and t0 < t_het:
                p = vi_tri.tai(t0 + dai / 2); o = list(_o_cua(p[1])) if p else None
                ev.append({"loai": "dung", "t0": t0, "t1": t0 + dai, "o": o, "ly": _ly(tr, t0, t0 + dai), "them": "", "co": f"đứng vì: {LM.TEN.get(lb, lb)}",
                           "viec": _viec_chinh(kh, t0, t0 + dai), "nhan": lb, "kieu": lb})
    for e in ev: e["dai"] = round(e["t1"] - e["t0"], 1)
    ev.sort(key=lambda e: (e["t0"], e["loai"]))
    return {"tran": os.path.basename(thu.rstrip("/")), "nick": ten_nick(thu), "T": round(t_het, 1), "ev": ev}


# ======================================================================
# 5. gộp + văn bản
# ======================================================================
def _giay(e): return e["dai"] if e["loai"] != "muon" else (e.get("tre") or 0.0)


def _la_cho_ne(e):
    """né muộn kiểu 'cho_ne' (đã ở chế độ né, đường né có bước CHỜ / bị chặn): chỉ liệt kê trong danh sách đầy đủ, không tính vào bảng loại 4"""
    return e.get("kieu") == "cho_ne"


def tong_hop(kq):
    """kq: [quet(...)]. Trả {loai: {n, s, luot, ds}} + số lượt"""
    kq = [k for k in kq if k]
    tong = {l: {"n": 0, "s": 0.0, "luot": 0, "ds": []} for l in LOAI}
    for k in kq:
        c = collections.Counter(e["loai"] for e in k["ev"] if not _la_cho_ne(e))
        for l in LOAI:
            if c[l]: tong[l]["luot"] += 1
        for e in k["ev"]:
            if _la_cho_ne(e): continue
            t = tong[e["loai"]]; t["n"] += 1; t["s"] += _giay(e); t["ds"].append((k, e))
    return tong, len(kq)


def _mo_ta(k, e, ro=True):
    tran = k["tran"][9:15] if k["tran"][8] == "_" else k["tran"][:15]
    o = tuple(e["o"]) if e.get("o") else "-"
    s = f"`{tran} {k['nick']}` {e['t0']:.1f}–{e['t1']:.1f} s ({e['dai']} s) ô {o}: {e.get('them', '')}{e.get('co', '')}"
    if e.get("viec"): s += f"; việc {e['viec']}"
    if ro and e.get("ly"): s += f". Não ghi: {e['ly']}"
    return s


def muc_tom_tat(ds, ra=None, lam_lai=False, procs=3):
    """ds: [(tên thư mục trận, kq cham_diem)] hoặc [tên thư mục]. Trả list dòng Markdown cho tom_tat; nếu ra: ghi thêm `<ra>_bo_lo.md` đầy đủ."""
    dirs = [os.path.join(GHI, x[0] if isinstance(x, (tuple, list)) else x) for x in ds]
    dirs = [d for d in dirs if os.path.isdir(d)]
    chuan_bi(dirs, lam_lai, procs)
    kq = [quet(d) for d in dirs]
    return viet_md(kq, ra)


def viet_md(kq, ra=None):
    tong, nl = tong_hop(kq)
    L = ["", "## Cơ hội bỏ lỡ (cả trận; `cong_cu/bo_lo.py`, quét toàn bộ quyet_dinh + bàn phát lại; lỗi KHÔNG dẫn tới trúng)", "",
         f"{nl} lượt. Ngưỡng: hốc kín <= {HOC_MAX} ô kẹt >= {HOC_S:g} s; đồ cần trong {MON_R:g} ô hiện >= {MON_S:g} s; còn suất + thùng trong {SUAT_BUOC} bước + rút được mà không đặt >= {SUAT_S:g} s; "
         f"bóng mới trong tia mà chạy sau > {MUON_S:g} s; đứng / lắc >= {DUNG_S:g} s không lý do. Mở ảnh: `du_lieu/ghi/<trận>_<nick>_tap_boss/<giây>.jpg|png` (giây = số vào sự kiện). Báo nhầm có thể có: mỗi dòng ghi cả lý do não để duyệt.", "",
         "| loại | số lần | / lượt | tổng giây mất | s / lượt | số lượt có |", "|---|---|---|---|---|---|"]
    for l in LOAI:
        t = tong[l]
        L.append(f"| {TEN[l]} | {t['n']} | {t['n'] / max(nl, 1):.2f} | {t['s']:.0f} | {t['s'] / max(nl, 1):.1f} | {t['luot']}/{nl} |")
    # theo nick
    L += ["", "| nick | " + " | ".join(f"{l}" for l in LOAI) + " (số lần / giây) |", "|---|" + "---|" * len(LOAI)]
    for n in ("BLUEE", "HLM36"):
        ks = [k for k in kq if k and k["nick"] == n]
        if not ks: continue
        cel = []
        for l in LOAI:
            es = [e for k in ks for e in k["ev"] if e["loai"] == l and not _la_cho_ne(e)]
            cel.append(f"{len(es) / len(ks):.1f} / {sum(_giay(e) for e in es) / len(ks):.0f}")
        L.append(f"| {n} ({len(ks)} lượt) | " + " | ".join(cel) + " |")
    # mon: kết cục
    ms = [e for k in kq if k for e in k["ev"] if e["loai"] == "mon"]
    if ms:
        c = collections.Counter(e["kq"] for e in ms)
        L.append(""); L.append("- Đồ cần bỏ qua, kết cục: " + ", ".join(f"{a} {b}" for a, b in c.most_common()) + " (loại: " + ", ".join(f"{TEN_DO[a]} {b}" for a, b in collections.Counter(e["mon"] for e in ms).most_common()) + ")")
    du = [e for k in kq if k for e in k["ev"] if e["loai"] == "dung"]
    if du:
        try:
            from cong_cu import lien_mach as LM
            ten = lambda x: LM.TEN.get(x, x)
        except Exception: ten = lambda x: x
        L.append("- Đứng vì (số lần / giây): " + ", ".join(f"{ten(a)} {b} / {sum(e['dai'] for e in du if e['nhan'] == a):.0f}" for a, b in collections.Counter(e["nhan"] for e in du).most_common()) + ". Lưu ý: \"lắc trong ô\" là cách luật 30 (chỉ còn 1 ô trú), có thể ĐÚNG; xem dòng \"Não ghi\".")
    mu = [e for k in kq if k for e in k["ev"] if e["loai"] == "muon" and not _la_cho_ne(e)]
    n_cn = sum(1 for k in kq if k for e in k["ev"] if _la_cho_ne(e))
    if mu:
        c = collections.Counter(e["kieu"] for e in mu)
        L.append("- Né: " + ", ".join(f"{a} {b}" for a, b in c.most_common()) + f"; (ngoài bảng: {n_cn} lần cho_ne = đã ở chế độ né mà vẫn chạy chậm, chỉ có trong danh sách đầy đủ); trong đó chạy khi chỉ còn < 1 s tới nổ: {sum(1 for e in mu if e.get('kieu') == 'muon' and NO_SAU - e['tre'] < 1.0)}")
    # bảng theo lượt
    L += ["", "| lượt | nick | " + " | ".join(LOAI) + " (số lần / giây) |", "|---|---|" + "---|" * len(LOAI)]
    for k in kq:
        if not k: continue
        cel = []
        for l in LOAI:
            es = [e for e in k["ev"] if e["loai"] == l and not _la_cho_ne(e)]
            cel.append(f"{len(es)} / {sum(_giay(e) for e in es):.0f}" if es else "-")
        L.append(f"| {k['tran'][:15]} | {k['nick']} | " + " | ".join(cel) + " |")
    # ví dụ
    L += ["", "**Ví dụ (3 sự kiện dài nhất mỗi loại):**", ""]
    for l in LOAI:
        ds = sorted(tong[l]["ds"], key=lambda x: -_giay(x[1]))[:3]
        if not ds: L.append(f"- {TEN[l]}: không có"); continue
        L.append(f"- **{TEN[l]}**")
        for k, e in ds: L.append("  - " + _mo_ta(k, e))
    if ra:
        full = ["# Cơ hội bỏ lỡ: danh sách đầy đủ (từng sự kiện, theo lượt)", ""]
        for k in kq:
            if not k or not k["ev"]: continue
            full.append(f"## {k['tran']} ({k['nick']}, sống {k['T']} s): {len(k['ev'])} sự kiện")
            for e in k["ev"]: full.append(f"- [{e['loai']}{'/' + e['kieu'] if e.get('kieu') else ''}] " + _mo_ta(k, e).replace("`" + (k['tran'][9:15]) + " " + k['nick'] + "` ", ""))
            full.append("")
        f = os.path.splitext(ra)[0] + "_bo_lo.md"
        open(f, "w").write("\n".join(full))
        L += ["", f"Danh sách đầy đủ từng sự kiện: `tai_lieu/tom_tat/{os.path.basename(f)}`"]
    return L


if __name__ == "__main__":
    a = sys.argv[1:]; lam_lai = "--lam_lai" in a; ra = None
    if "--ra" in a: k = a.index("--ra"); ra = a[k + 1]; a = a[:k] + a[k + 2:]
    dirs = [os.path.abspath(x.rstrip("/")) for x in a if not x.startswith("--")]
    if not dirs: print(__doc__); sys.exit(2)
    chuan_bi(dirs, lam_lai, 4)
    kq = [quet(d) for d in dirs]
    md = viet_md(kq, ra)
    print("\n".join(md))
    print("\n## Đầy đủ")
    for k in kq:
        if not k: continue
        print(f"\n### {k['tran']} ({k['nick']}, sống {k['T']} s)")
        for e in k["ev"]: print(f"- [{e['loai']}{'/' + e['kieu'] if e.get('kieu') else ''}] " + _mo_ta(k, e))
