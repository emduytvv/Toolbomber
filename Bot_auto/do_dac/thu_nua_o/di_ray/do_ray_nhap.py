"""CHƯA THẨM ĐỊNH · BẢN NHÁP thước "đi theo đường nâng cao" (gói 0, 23/12/2026). Claude chính duyệt rồi mới đưa vào cham/.
Chỉ ĐỌC bản ghi trận: không gọi não, không phát lại não.

    PY do_ray_nhap.py                      bảng lô 26 + lô 27, đối chiếu bản nháp cũ, 5 ca "không lý do" của lô 27
    PY do_ray_nhap.py --tu-kiem            chỉ tự kiểm bằng vệt giả (không đọc trận)
    PY do_ray_nhap.py --lo 27 --ca 5 --nguong   (--nguong: bảng độ nhạy theo ngưỡng)
    PY do_ray_nhap.py --tran 095952 100307      trận bất kỳ

LUẬT ĐẾM (bằng lời). Mẫu tính: còn <= 14 thùng, mình sống, không bị nhốt / gục, trong giờ trận.
Vị trí = (x, y) hình; ô của mình = (x // 40, (y + 4) // 40); lệch ngang / lệch xuống = so với tâm ô đó.
Mỗi BƯỚC = hai mẫu liền nhau mà vị trí đổi >= 0,5 px; bước chéo tính cho trục đổi nhiều hơn. Đứt vệt khi: hở > 0,1 s, chết / nhốt, nhảy xa hơn tốc chạy.
1. ĐỔI HƯỚNG: bước có hướng (trái / phải / lên / xuống) khác bước trước đó, kể cả quay đầu. Dừng rồi chạy tiếp cùng hướng KHÔNG tính.
2. ĐOẠN CHẠY THẲNG: chuỗi bước cùng một hướng, dừng không quá 0,06 s. Dài = tổng px. Mức giữa = trung vị số đoạn.
3. % QUÃNG ĐƯỜNG TRÊN ĐƯỜNG: chạy dọc chỉ xét đường trái / phải, chạy ngang chỉ xét đường dưới; ô phía đó phải đi được (không tường, thùng, bom).
   (a) dải thước cũ: |lệch ngang| >= 15; 6,2 <= lệch xuống < 16.   (b) sát đường cố định: |lệch ngang| 17 +- 2,5; lệch xuống 8,5 +- 2,3.
   Mẫu số = quãng chạy ở ô CÓ đường cho trục đó. Đây là % QUÃNG ĐƯỜNG; 51,4 % của thước cũ là % THỜI GIAN (tính cả đứng yên): cùng dải, khác mẫu.
4. LẦN RỜI ĐƯỜNG. Đang trên đường = đã chạy DỌC THEO đường liền >= 6 px. Bước nhích ngang mà hai đầu còn trong dải của đường (gồm nhích qua đường kẻ
   sang đường ô bên) là trung tính. Mọi bước khác là "ngoài đường". Ngoài >= 6 px mà chưa chạy lại được >= 6 px dọc theo một đường = MỘT lần rời; lần đó
   kết thúc ở chỗ chạy lại trên đường (hoặc đứt vệt). Chỗ xa nhất chưa ra khỏi mép dải của đường gần nhất 3 px (một bước mẫu) thì coi là đi lệch
   sát mép hoặc rẽ non: không phải rời, đếm riêng một dòng để theo dõi. Rẽ từ đường này sang đường kia ngay trong dải giao điểm: không có bước ngoài nên không tính.
   Mỗi lần vào đúng một nhóm, xét theo thứ tự: iii, ii, i, iv, v, vi.
   iii chạm / Đinh: việc của não lúc rời (tới sau 0,1 s) là "cham" / "dinh"; hoặc đang trong một lượt Đinh lướt; hoặc chạm / bấm Đinh xảy ra từ lúc rời tới
       0,3 s sau khi về đường, không muộn hơn 1,5 s kể từ lúc rời.
   ii  nhặt món: món có sẵn lúc rời, ở ô lúc rời hoặc 8 ô kề, mất đi lúc mình đứng đúng ô đó và ô không có tia, trước khi về đường 0,15 s.
   i   hai bên chặn: chạy >= 6 px trong ô mà hai ô kẹp hai bên trục chạy đều bị chặn, phần ngoài đường còn lại <= 78 px (nửa ô trước + nửa ô sau + hai lần
       nhích 15 px vào / ra + 8 px bước mẫu); hoặc cả HAI ô ngay sau giao điểm (hai bên của chính đường đang chạy) đều bị chặn, tức đường cụt, và ngoài
       không quá một ô.
   iv  giao điểm nằm giữa chỗ ra và chỗ vào có ĐÚNG MỘT trong hai ô phía trước bị chặn, ngoài đường không quá một ô.
   v   như iv hoặc như đường cụt, nhưng ngoài đường QUÁ một ô.
   vi  còn lại: KHÔNG CÓ LÝ DO, in kèm ba kiểu: vào lại đúng đoạn cũ; cắt góc (rẽ sớm / muộn ở giao điểm đủ ô, ngoài đường không quá một ô); còn lại
       là bỏ đường đi hẳn giữa ô.
   Bom hiện ra lúc thân đang đè lên ô của nó (bom mình vừa thả) KHÔNG làm mất đường cho tới khi thân rời ô đó: người đang đứng trên vẫn đi ra được.
   "Không quá một ô" = quãng NGOÀI DẢI <= 47 px (a), 52 px (b): đường cắt hợp lệ dài nhất (đường dọc -> giữa ô -> đường ngang phía TRÊN) đã có
   39 px (a) / 44 px (b) ngoài dải, cộng 8 px cho bước mẫu ở hai đầu.
   CHÚ Ý: lần / phút thấp có thể chỉ vì bot ÍT lên đường (không lên thì không rời). Luôn đọc kèm số 3 và dòng "chạy được mấy ô thì rời vô lý một lần"
   (= quãng trên đường / 40 / số lần nhóm vi; càng cao càng tốt).
5. ĐỨNG MỘT Ô > 0,3 s: mỗi lượt ở liền trong một ô quá 0,3 s thì cộng CẢ lượt (không chỉ phần quá 0,3 s). Lắc qua lại giữa hai ô thì KHÔNG bị bắt.
"""
import argparse, bisect, collections, gzip, hashlib, json, random, statistics as tk, sys, tempfile
from pathlib import Path
sys.dont_write_bytecode = True
sys.path = [p for p in sys.path if "scratchpad" not in p]
R = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(R / "cham"))
import bang_diem as bd
import do_buoc2 as d2

LO = {"26": "040054 040409 040723 041037".split(), "27": "095952 100307 100621".split()}
COT, HANG, CON_THUNG = 15, 13, 14
HO, DUNG, NHUC = .10, .06, .5          # s hở là đứt vệt; s dừng là hết đoạn thẳng; px nhỏ hơn coi như đứng
SAU = 3.                               # px: lệch ra khỏi mép dải chưa tới mức này là đi lệch sát mép / rẽ non, không phải rời
LEN, NGOAI, VE = 6., 6., 6.            # px: đã "đang trên đường"; đã "ra ngoài"; đã "về đường"
KIN = 78.                              # px ngoài đường được phép thêm khi băng qua ô kẹp hai bên (nhóm i)
KIEU = {"a": dict(cot=(15., 20.01), hang=(6.2, 16.), mot_o=47.), "b": dict(cot=(14.5, 19.5), hang=(6.2, 10.8), mot_o=52.)}
NHOM = {"i": "hai bên bị chặn", "ii": "nhặt món", "iii": "chạm máy nhốt / Đinh", "iv": "cắt giao điểm thiếu ô, <= 1 ô", "v": "giao điểm thiếu ô, QUÁ 1 ô", "vi": "KHÔNG CÓ LÝ DO"}
VIEC3 = ("cham", "dinh")
Mau = collections.namedtuple("Mau", "t gio x y thung luoi bom tia mien")
Buoc = collections.namedtuple("Buoc", "a b truc dau px lien")        # lien = nối liền với bước trước (không đứt vệt)


# ---------- đọc bản ghi
def o_de(x, y):
    """các ô thân (hộp 32 x 15, từ y + 4 tới y + 19) đang đè"""
    return {r * COT + c for c in {int((x - 15.9) // 40), int((x + 15.9) // 40)} for r in {int((y + 4.1) // 40), int((y + 18.9) // 40)}}


def doc(f):
    """-> (các mảng mẫu liền nhau, sự kiện não, món nhặt [(t, ô, có từ lúc)])"""
    mang, cu, sk, nt, da_vao, da_thung, do, nhat = [], [], [], {}, False, False, {}, []
    tia_, tho, mien, bom_cu = frozenset(), None, set(), None
    def dut():
        nonlocal cu
        if len(cu) > 1: mang.append(cu)
        cu = []
    for s, d in bd.mau(f, hashlib.sha256()):
        if "sk" in d: sk.append(d); continue
        if "phim" in d: continue
        for k, raw in d.get("tho_tia", {}).items(): nt[tuple(map(int, k.split(",")))] = bytes.fromhex(raw)[0x31]
        if s.get("man") != 4 or s.get("xong") or not s.get("nguoi") or not s.get("luoi"): dut(); continue
        if not da_vao:
            if s["gio"] > 5: continue
            da_vao = True
        thung = s["luoi"].count("2"); da_thung |= thung > CON_THUNG        # lưới rỗng còn sót trước khi nạp xong map: bỏ
        m = next((n for n in s["nguoi"] if n["minh"]), None)
        tia_ = frozenset(i for i, _, _ in bd.tia_song(s.get("tia") or (), nt))
        if "do" in d or tho is None:
            tho = True; moi = {r * COT + c: k for c, r, k, *_ in s.get("do") or ()}
            if m:
                c, r, _, _ = d2.vi_tri(m["x"], m["y"]); o = r * COT + c
                if o in do and o not in moi and o not in tia_: nhat.append((s["t"], o, do[o]))
            do = {o: do.get(o, s["t"]) for o in moi}
        bom_ = frozenset(b[2] * COT + b[1] for b in s.get("bong") or ())
        de = o_de(m["x"], m["y"]) if m else set()
        mien = (mien & bom_ & de) | (set() if bom_cu is None else (bom_ - bom_cu) & de); bom_cu = bom_
        if m is None or not m["song"] or m["guc"] or m["nhot"] or not da_thung or thung > CON_THUNG: dut(); continue
        if cu and s["t"] <= cu[-1].t: continue
        if cu and s["t"] - cu[-1].t > HO: dut()
        cu.append(Mau(s["t"], s["gio"], m["x"], m["y"], thung, s["luoi"], bom_ - mien, tia_, frozenset(mien)))
    dut()
    return mang, sk, nhat


# ---------- hình học
def di(p, c, r): return 0 <= c < COT and 0 <= r < HANG and p.luoi[r * COT + c] == "0" and r * COT + c not in p.bom


def co_duong(p, truc, c, r): return di(p, c - 1, r) or di(p, c + 1, r) if truc == "y" else di(p, c, r + 1)


def buoc(mang):
    """các bước di chuyển của một mảng liền; mốc giữ ở vị trí cuối đã nhận nên trôi chậm vẫn cộng đủ"""
    ra, a, lien = [], mang[0], False
    truoc = mang[0]
    for b in mang[1:]:
        dx, dy = b.x - a.x, b.y - a.y; dt = b.t - truoc.t; truoc_ = truoc; truoc = b
        if max(abs(dx), abs(dy)) < NHUC: continue
        if max(abs(dx), abs(dy)) > max(12., 480 * dt + 6): a = b; lien = False; continue          # nhảy / bị đẩy
        truc = "x" if abs(dx) >= abs(dy) else "y"; v = dx if truc == "x" else dy
        ra.append(Buoc(a._replace(t=truoc_.t, gio=truoc_.gio), b, truc, 1 if v > 0 else -1, abs(v), lien)); a = b; lien = True
    return ra


def duong_cua(z, k):
    """bước z có đang chạy dọc theo một đường của trục nó không -> mã đoạn đường ('d', b, r) giữa cột b | b+1 ở hàng r, ('n', c, r) giữa hàng r | r+1 ở cột c; hoặc None"""
    K = KIEU[k]
    if z.truc == "y":
        c, r, lx, _ = d2.vi_tri(z.b.x, (z.a.y + z.b.y) / 2); s = 1 if lx > 0 else -1
        return ("d", c if s > 0 else c - 1, r) if K["cot"][0] <= abs(lx) <= K["cot"][1] and di(z.b, c + s, r) else None
    c, r, _, ly = d2.vi_tri((z.a.x + z.b.x) / 2, z.b.y)
    return ("n", c, r) if K["hang"][0] <= ly <= K["hang"][1] and ly < 16 and di(z.b, c, r + 1) else None


def trung_tinh(z, k):
    """nhích ngang thân đường: hai đầu bước còn trong dải của CÙNG một đường (gồm nhích qua đường kẻ cột sang đường của ô bên)"""
    K = KIEU[k]; ca, ra, ax, ay = d2.vi_tri(z.a.x, z.a.y); cb, rb, bx, by = d2.vi_tri(z.b.x, z.b.y)
    if z.truc == "x": return min(abs(ax), abs(bx)) >= K["cot"][0] and round(z.a.x / 40) == round(z.b.x / 40) and di(z.b, cb + (1 if bx > 0 else -1), rb)
    return ra == rb and K["hang"][0] <= min(ay, by) and max(ay, by) <= K["hang"][1] and di(z.b, cb, rb + 1)


def do_sau(p, k):
    """px từ vị trí tới mép dải của đường CÓ THẬT gần nhất quanh ô (trái, phải, dưới, và đường dưới của ô trên); 0 = trong dải"""
    K = KIEU[k]; c, r, lx, ly = d2.vi_tri(p.x, p.y); (h0, h1), v = K["hang"], K["cot"][0]; ra = [99.]
    if di(p, c - 1, r): ra.append(max(v + lx, 0.))
    if di(p, c + 1, r): ra.append(max(v - lx, 0.))
    if di(p, c, r + 1): ra.append(max(h0 - ly, ly - h1, 0.))
    if di(p, c, r - 1): ra.append(ly + 40 - h1)
    return min(ra)


# ---------- lần rời đường
def roi_duong(mang, k, nguong=None, nong=None):
    """-> [dict: t0 gio0 t1 gio1 px, dau (đoạn đường lúc ra), cuoi (đoạn đường lúc vào | None), huong, ve (hướng lúc vào), buoc (các bước ngoài), p (mẫu lúc ra)]"""
    LEN_, NGOAI_, VE_, SAU_ = nguong or (LEN, NGOAI, VE, SAU)
    ra, tren, dem, lan, cho, moc = [], False, 0., None, None, None
    def dong(cuoi=None, ve=None, den=None):
        nonlocal lan
        if lan and lan["px"] >= NGOAI_ and tren:
            z = lan["buoc"][-1]; den = den or z.b
            (ra if lan["sau"] >= SAU_ else nong if nong is not None else []).append(dict(lan, cuoi=cuoi, ve=ve, t1=den.t, gio1=den.gio, den=den))
        lan = None
    truoc = None
    for z in buoc(mang):
        if not z.lien and truoc is not None: dong(); tren, dem, cho = False, 0., None
        truoc = z; e = duong_cua(z, k)
        if e:
            if cho is None: cho = (e, z.dau, z.a)
            dem += z.px
            if tren and lan and dem >= VE_: dong(*cho)
            if not tren and dem >= LEN_: tren, lan = True, None
            if tren and not lan: moc = (e, z.truc, z.dau)
        elif trung_tinh(z, k): pass
        else:
            dem, cho = 0., None
            if tren:
                if lan is None: lan = dict(t0=z.a.t, gio0=z.a.gio, dau=moc[0], truc=moc[1], huong=moc[2], px=0., sau=0., buoc=[], p=z.a, p1=z.b)
                lan["px"] += z.px; lan["buoc"].append(z); lan["sau"] = max(lan["sau"], do_sau(z.b, k))
    dong(); return ra


def phia_truoc(L):
    """giao điểm giữa chỗ ra và chỗ vào -> (hai ô phía sau giao điểm theo chiều đi, hai ô phía trước), None nếu vào lại đúng đoạn cũ"""
    k, a, r = L["dau"]; e = L["cuoi"]
    if e == L["dau"]: return None
    if k == "d":                                     # đang trên đường dọc giữa cột a | a+1, hàng r
        if e is None: s = L["huong"]
        elif e[0] == "n": s = 1 if e[2] >= r else -1                     # đường ngang r | r+1 ở dưới, r-1 | r ở trên
        else: s = (e[2] > r) - (e[2] < r) or L["ve"]
        return [(a, r), (a + 1, r)], [(a, r + s), (a + 1, r + s)]
    if e is None: s = L["huong"]                     # đang trên đường ngang giữa hàng r | r+1, cột a
    elif e[0] == "d": s = 1 if e[1] >= a else -1
    else: s = (e[1] > a) - (e[1] < a) or L["ve"]
    return [(a, r), (a, r + 1)], [(a + s, r), (a + s, r + 1)]


def moc_viec(sk):
    """sự kiện não -> (dòng việc [(t, việc)], [t chạm / bấm Đinh], [(t mở, t xong) lượt Đinh lướt])"""
    viec = [(e["t"], e.get("viec")) for e in sk if e["sk"] == "qd"]
    diem = sorted(e["t"] for e in sk if e["sk"] in ("pro_cham", "pro_dinh_dat") or e["sk"] == "pro_mon" and e.get("kieu") == "dinh")
    luot, mo = [], None
    for e in sk:
        if e["sk"] == "pro_luot_mo": mo = e["t"]
        elif e["sk"] == "pro_luot_xong" and mo is not None: luot.append((mo, e["t"])); mo = None
    return viec, diem, luot


def viec_luc(viec, t):
    i = bisect.bisect_right([v[0] for v in viec], t) - 1
    return viec[i][1] if i >= 0 else None


def xep(L, M, nhat, k):
    """-> (nhóm, ghi chú)"""
    viec, diem, luot = M; t0, t1 = L["t0"], L["t1"]
    # iii
    v = {viec_luc(viec, t0)} | {b for a, b in viec if t0 < a <= t0 + .1}
    if v & set(VIEC3): return "iii", "việc " + "/".join(sorted(v & set(VIEC3)))
    if any(a <= t0 <= b for a, b in luot): return "iii", "đang Đinh lướt"
    if any(t0 <= a <= min(t1 + .3, t0 + 1.5) for a in diem): return "iii", "chạm / bấm Đinh"
    # ii
    c0, r0, _, _ = d2.vi_tri(L["p"].x, L["p"].y)
    for t, o, tu in nhat:
        if tu <= t0 <= t <= t1 + .15 and max(abs(o % COT - c0), abs(o // COT - r0)) <= 1: return "ii", f"món ô {o % COT},{o // COT}"
    # i: hai ô kẹp hai bên trục chạy đều chặn
    kin = 0.
    for z in L["buoc"]:
        c, r, _, _ = d2.vi_tri((z.a.x + z.b.x) / 2, (z.a.y + z.b.y) / 2)
        if not any(di(z.b, *q) for q in (((c - 1, r), (c + 1, r)) if z.truc == "y" else ((c, r - 1), (c, r + 1)))): kin += z.px
    mot_o = KIEU[k]["mot_o"]
    if kin >= 6 and L["px"] - kin <= KIN: return "i", "hai ô kẹp hai bên chặn"
    q = phia_truoc(L)
    if q is None: return "vi", "vào lại đúng đoạn cũ"
    sau, truoc = q; p = L["p1"]; thieu = sum(not di(p, *o) for o in truoc)
    if thieu == 2: return ("i", "đường cụt") if L["px"] <= mot_o else ("v", "đường cụt")
    if thieu == 1: return ("iv", "") if L["px"] <= mot_o else ("v", "")
    chu = "bỏ đường đi giữa ô" if L["cuoi"] is None or L["cuoi"][0] == L["dau"][0] or L["px"] > mot_o else "cắt góc"
    return "vi", chu + (" (ô phía sau giao điểm bị chặn)" if any(not di(p, *o) for o in sau) else "")


# ---------- một trận
def tinh(mang, sk, nhat, nguong=None):
    z = dict(T=0., px=0., doi=0, doan=[], tren={k: dict(x=0., y=0.) for k in KIEU}, co=dict(x=0., y=0.), tong=dict(x=0., y=0.), roi={}, dung=0., luot_dung=0, nong={k: [] for k in KIEU})
    M = moc_viec(sk)
    for m in mang:
        z["T"] += m[-1].t - m[0].t
        cu = None; ngung = None
        for b in buoc(m):
            z["px"] += b.px; h = (b.truc, b.dau); c, r, _, _ = d2.vi_tri((b.a.x + b.b.x) / 2, (b.a.y + b.b.y) / 2)
            if not b.lien: cu = None
            if cu is not None and h != cu: z["doi"] += 1
            if cu == h and b.a.t - ngung <= DUNG: z["doan"][-1] += b.px
            else: z["doan"].append(b.px)
            cu, ngung = h, b.b.t; z["tong"][b.truc] += b.px
            if co_duong(b.b, b.truc, c, r):
                z["co"][b.truc] += b.px
                for k in KIEU: z["tren"][k][b.truc] += b.px * bool(duong_cua(b, k))
        o0, t0 = None, 0.                               # lượt ở liền một ô
        for p in m + [None]:
            o = p and d2.vi_tri(p.x, p.y)[:2]
            if o != o0:
                den = p.t if p else m[-1].t
                if o0 is not None and den - t0 > .3: z["dung"] += den - t0; z["luot_dung"] += 1
                o0, t0 = o, den
    for k in KIEU:
        z["roi"][k] = []
        for m in mang:
            for L in roi_duong(m, k, nguong, z["nong"][k]):
                L["nhom"], L["chu"] = xep(L, M, nhat, k); L["viec"] = viec_luc(M[0], L["t0"]); z["roi"][k].append(L)
    return z


def gop(ds):
    def cong(f): return sum(f(z) for z in ds)
    T = cong(lambda z: z["T"]); px = cong(lambda z: z["px"]); D = sorted(x for z in ds for x in z["doan"])
    def pt(a, b): return f"{100 * a / b:.1f} %" if b else "không mẫu"
    ra = [("Giây pha đánh (sống, không nhốt)", f"{T:.0f}"), ("1. Đổi hướng mỗi giây", f"{cong(lambda z: z['doi']) / T:.1f}"),
          ("2. Đoạn chạy thẳng: mức giữa", f"{tk.median(D):.1f} px"), ("   % đoạn >= 1 ô (40 px)", pt(sum(x >= 40 for x in D), len(D))), ("   % quãng đường trong đoạn >= 2 ô", pt(sum(x for x in D if x >= 80), px))]
    for k, ten in (("a", "3a. % quãng đường trên đường, dải thước cũ"), ("b", "3b. % quãng đường SÁT đường cố định")):
        ra.append((ten, pt(cong(lambda z: sum(z["tren"][k].values())), cong(lambda z: sum(z["co"].values())))))
        for truc, t2 in (("y", "chạy dọc"), ("x", "chạy ngang")): ra.append(("    " + t2, pt(cong(lambda z: z["tren"][k][truc]), cong(lambda z: z["co"][truc]))))
    for k in KIEU:
        L = [l for z in ds for l in z["roi"][k]]; C = collections.Counter(l["nhom"] for l in L)
        ra.append((f"4{k}. Lần rời đường, mọi nhóm (lần · /phút)", f"{len(L)} · {60 * len(L) / T:.1f}"))
        for n in NHOM: ra.append((f"    {n} {NHOM[n]}", f"{C[n]} · {60 * C[n] / T:.1f}"))
        V = [l for l in L if l["nhom"] == "vi"]
        for n, w in (("vào lại đúng đoạn cũ", "vào lại"), ("cắt góc giao điểm đủ ô", "cắt góc"), ("bỏ đường đi giữa ô", "bỏ đường")): ra.append((f"       trong vi: {n}", str(sum(l["chu"].startswith(w) for l in V))))
        ra.append(("    chạy trên đường được mấy ô thì rời vô lý một lần", f"{cong(lambda z: sum(z['tren'][k].values())) / 40 / len(V):.1f} ô" if V else "không rời"))
        ra.append(("    (không tính là rời) lệch sát mép / rẽ non < 3 px", str(cong(lambda z: len(z["nong"][k])))))
        ra.append(("    giây ngoài đường của nhóm vi (% giờ)", pt(sum(l["t1"] - l["t0"] for l in L if l["nhom"] == "vi"), T)))
    S = cong(lambda z: z["dung"]); ra.append(("5. Giây ở liền một ô > 0,3 s (tổng · % giờ · lượt)", f"{S:.1f} · {pt(S, T)} · {cong(lambda z: z['luot_dung'])}"))
    return ra


def in_bang(cot):
    B = [gop(ds) for _, ds in cot]; print("| Dòng | " + " | ".join(t for t, _ in cot) + " |"); print("|---|" + "---|" * len(cot))
    for i, (n, _) in enumerate(B[0]): print(f"| {n} | " + " | ".join(b[i][1] for b in B) + " |")


# ---------- đối chiếu bản nháp cũ (chép luật của ly_do_ngoai_khe/doan.py)
def doi_chieu(ten, z):
    vet = d2.doc(bd.file_(ten))[0]; D, cu, T = [], None, 0.; co = tr = 0.
    for i, (a, b) in enumerate(zip(vet, vet[1:])):
        dt = b[0] - a[0]
        if a[5] <= CON_THUNG:
            tr2, ph2, du2 = a[8]
            if (tr2 or ph2) if a[6] == "doc" else du2 if a[6] == "ngang" else (tr2 or ph2 or du2): co += min(dt, .1); tr += min(dt, .1) * bool(d2.loai(a))
        if a[5] > 14 or dt > .1: cu = None; continue
        T += dt; dx, dy = b[2] - a[2], b[3] - a[3]
        if abs(dx) < .5 and abs(dy) < .5:
            if cu and b[0] - cu[1] > .06: cu = None
            continue
        if abs(dx) > 12 or abs(dy) > 12: cu = None; continue
        truc = "x" if abs(dx) >= abs(dy) else "y"; v = dx if truc == "x" else dy; dau = 1 if v > 0 else -1
        if cu and cu[2] == truc and cu[3] == dau: cu[1] = b[0]; cu[4] += abs(v); cu[6] = (b[2], b[3])
        else: cu = [a[0], b[0], truc, dau, abs(v), (a[2], a[3]), (b[2], b[3]), cu is not None]; D.append(cu)
    def tren(p, truc): _, _, dx, dy = d2.vi_tri(*p); return abs(dx) >= 15. if truc == "y" else 6.2 <= dy < 16.
    bac = [b for a, b, c in zip(D, D[1:], D[2:]) if b[7] and c[7] and a[2] == c[2] and a[3] == c[3] and b[2] != a[2] and b[4] < 24 and a[4] >= 6 and c[4] >= 6 and tren(a[6], a[2]) and not tren(b[6], a[2])]
    L = z["roi"]["a"]; trung = collections.Counter()
    for b in bac: trung[next((l["nhom"] for l in L if l["t0"] - .02 <= b[1] and b[0] <= l["t1"] + .02), "không thấy")] += 1
    trong = sum(any(l["t0"] - .02 <= b[1] and b[0] <= l["t1"] + .02 for b in bac) for l in L if l["nhom"] == "vi")
    return dict(T=T, doan=len(D), dai=[d[4] for d in D], bac=len(bac), trung=trung, trong=trong, co=co, tr=tr)


# ---------- in một ca
def in_ca(ten, L, sk):
    p, q = L["p"], L["den"]; c, r, lx, ly = d2.vi_tri(p.x, p.y); c1, r1, mx, my = d2.vi_tri(q.x, q.y)
    print(f"- trận {ten} giây {L['gio0']:.2f} -> {L['gio1']:.2f} ({L['t1'] - L['t0']:.2f} s, {L['px']:.0f} px ngoài đường, xa mép dải nhất {L['sau']:.1f} px) · {L['chu']} · việc não: {L['viec']}")
    ten_d = lambda e: "(đứt vệt)" if e is None else f"đường dọc cột {e[1]}|{e[1] + 1} hàng {e[2]}" if e[0] == "d" else f"đường ngang hàng {e[2]}|{e[2] + 1} cột {e[1]}"
    print(f"  ra ở ({p.x:.1f}, {p.y:.1f}) ô {c},{r} lệch {lx:+.1f} / {ly:+.1f}, {ten_d(L['dau'])}; vào ở ({q.x:.1f}, {q.y:.1f}) ô {c1},{r1} lệch {mx:+.1f} / {my:+.1f}, {ten_d(L['cuoi'])}")
    d, h = [], None
    for z in L["buoc"]:
        if h != (z.truc, z.dau): d.append([{"x1": "phải", "x-1": "trái", "y1": "xuống", "y-1": "lên"}[z.truc + str(z.dau)], 0.]); h = (z.truc, z.dau)
        d[-1][1] += z.px
    print("  vệt ngoài đường: " + ", ".join(f"{a} {b:.0f}" for a, b in d[:14]) + (" ..." if len(d) > 14 else ""))
    qua = {d2.vi_tri(z.b.x, z.b.y)[:2] for z in L["buoc"]}
    for y in range(max(min(r, r1) - 2, 0), min(max(r, r1) + 3, HANG)):
        print(f"    hàng {y:2d}  " + " ".join(("R" if (x, y) == (c, r) else "V" if (x, y) == (c1, r1) else "o" if (x, y) in qua else "#" if p.luoi[y * COT + x] != "0" else "." )
              + ("b" if y * COT + x in p.bom | p.mien else "*" if y * COT + x in p.tia else " ") for x in range(max(min(c, c1) - 3, 0), min(max(c, c1) + 4, COT))))
    print(f"    (cột {max(min(c, c1) - 3, 0)}..; R ô lúc ra, V ô lúc vào, o ô đi qua, # tường / thùng, b bom, * tia lúc ra)")


# ---------- tự kiểm: vệt giả
def vet_gia(moc, chan=(), bom=(), dung=0., toc=330., buoc_t=.008, t0=10.):
    """moc = [(x, y), ...] chạy thẳng giữa các mốc -> một mảng Mau"""
    luoi = "".join("1" if (i % COT, i // COT) in chan else "0" for i in range(COT * HANG)); b = frozenset(r * COT + c for c, r in bom)
    P, t, (x, y) = [Mau(t0, t0, *map(float, moc[0]), 0, luoi, b, frozenset(), frozenset())], t0, moc[0]
    for X, Y in moc[1:]:
        con = abs(X - x) + abs(Y - y)
        while con > 1e-6:
            v = min(toc * buoc_t, con)                                   # mỗi chặng chỉ đổi một trục
            if X != x and Y == y: x += v if X > x else -v
            else: y += v if Y > y else -v
            con -= v; t += buoc_t; P.append(Mau(t, t, x, y, 0, luoi, b, frozenset(), frozenset()))
        x, y = X, Y
    for _ in range(int(dung / buoc_t)): t += buoc_t; P.append(P[-1]._replace(t=t, gio=t))
    return P


def tu_kiem():
    """hàng 5, cột 5: tâm ô (220, 220). Đường phải x = 237, đường trái x = 203, đường dưới y = 228,5; đường ngang phía trên y = 188,5"""
    qd = lambda v: [dict(t=9., sk="qd", viec=v)]
    CA = [("1. chạy thẳng xuống trên đường phải 4 ô", dict(moc=[(237, 220), (237, 380)]), {}, []),
          ("2. bậc thang: rời đường vào giữa ô, chạy tiếp, lại lên đường (giao điểm đủ ô)", dict(moc=[(237, 200), (237, 225), (222, 225), (222, 290), (237, 290), (237, 380)]), {}, ["vi"]),
          ("3. hai bên cột 5 ở hàng 7 đều chặn: vào giữa ô, qua, lên lại đường", dict(moc=[(237, 220), (237, 258), (220, 258), (220, 340), (237, 340), (237, 420)], chan=[(4, 7), (6, 7)]), {}, ["i"]),
          ("4. cắt một ô ở giao điểm thiếu ô (6,6): đường phải -> đường trái, chạy tiếp xuống", dict(moc=[(237, 180), (237, 218), (203, 218), (203, 340)], chan=[(6, 6)]), {}, ["iv"]),
          ("4b. như 4 nhưng rẽ LÊN đường ngang phía trên (đường cắt dài nhất)", dict(moc=[(237, 290), (237, 220), (220, 220), (220, 188.5), (120, 188.5)], chan=[(6, 4)]), {}, ["iv"]),
          ("5. giao điểm thiếu ô (6,6) nhưng chạy giữa ô quá một ô", dict(moc=[(237, 180), (237, 218), (220, 218), (220, 330), (203, 330), (203, 400)], chan=[(6, 6)]), {}, ["v"]),
          ("6. nhích 6 px sang đường của ô bên kia đường kẻ cột", dict(moc=[(237, 200), (237, 260), (243, 260), (243, 340), (237, 340), (237, 400)]), {}, []),
          ("7. rẽ đúng ở giao điểm: đường phải -> đường ngang -> đường dọc khác", dict(moc=[(237, 180), (237, 228.5), (317, 228.5), (317, 330)]), {}, []),
          ("7b. rẽ non: từ đường ngang lên đường trái khi còn thiếu 2 px", dict(moc=[(290, 228.5), (207, 228.5), (207, 221), (203, 221), (203, 130)]), {}, []),
          ("7c. cắt góc sâu ở giao điểm đủ ô", dict(moc=[(290, 228.5), (220, 228.5), (220, 215), (203, 215), (203, 130)]), {}, ["vi"]),
          ("7d. chạy ngang lệch 1 px ngoài mép dải rồi về", dict(moc=[(320, 228.5), (290, 228.5), (290, 224), (270, 224), (270, 228.5), (200, 228.5)]), {}, []),
          ("8. quay đầu ngay trên đường", dict(moc=[(237, 200), (237, 300), (237, 210), (237, 260)]), {}, []),
          ("9. vào giữa ô nhặt món ô 5,6", dict(moc=[(237, 200), (237, 250), (220, 250), (220, 262), (237, 262), (237, 340)]), dict(nhat=[(10.21, 6 * 15 + 5, 5.)]), ["ii"]),
          ("10. rời đường vì Đinh", dict(moc=[(237, 200), (237, 250), (220, 250), (220, 290)]), dict(sk=qd("dinh")), ["iii"]),
          ("11. ra rồi vào lại đúng đoạn cũ, dù giao điểm trước mặt thiếu ô", dict(moc=[(237, 196), (237, 210), (222, 210), (237, 210), (237, 218)], chan=[(6, 6)]), {}, ["vi"]),
          ("12. đường cụt: hai ô trước mặt (5,6) (6,6) chặn, qua giữa ô sang đường trái rồi đi NGƯỢC lên (quay đầu tại chỗ là đủ)", dict(moc=[(237, 180), (237, 218), (203, 218), (203, 120)], chan=[(5, 6), (6, 6)]), {}, ["vi"]),
          ("12b. đường cụt như 12, qua giữa ô sang đường ngang bên trái", dict(moc=[(237, 180), (237, 220), (195, 220), (195, 228.5), (100, 228.5)], chan=[(5, 6), (6, 6)]), {}, ["i"]),
          ("13. chạy giữa ô suốt, chưa từng lên đường", dict(moc=[(220, 180), (220, 400)]), {}, []),
          ("14. đường phải có thùng bên cạnh (6,5)-(6,8): không có đường nên không tính là rời", dict(moc=[(237, 220), (237, 330), (220, 330), (220, 380)], chan=[(6, r) for r in range(4, 10)]), {}, [])]
    hong = 0; print("TỰ KIỂM bằng vệt giả (dải a / đường cố định b)")
    for ten, g, them, mong in CA:
        m = vet_gia(**g); z = tinh([m], them.get("sk", []), them.get("nhat", [])); ra = {k: [L["nhom"] for L in z["roi"][k]] for k in KIEU}
        ok = ra["a"] == mong and ra["b"] == mong; hong += not ok; print(f"  {'ĐÚNG' if ok else 'SAI '} {ten}: mong {mong or 'không rời'}, ra a {ra['a'] or 'không rời'} b {ra['b'] or 'không rời'}")
    # các số 1, 2, 3, 5 trên vệt biết trước: xuống 160 trên đường, trái 34 giữa ô, xuống 80 giữa ô, đứng 0,5 s
    z = tinh([vet_gia([(237, 220), (237, 380), (220, 380), (220, 460)], dung=.5)], [], [])
    KQ = [("đổi hướng", z["doi"], 2), ("số đoạn", len(z["doan"]), 3), ("quãng px", round(z["px"]), 257), ("dọc trên đường a", round(z["tren"]["a"]["y"]), 160), ("dọc trên đường b", round(z["tren"]["b"]["y"]), 160), ("ngang trên đường", round(z["tren"]["a"]["x"]), 0), ("lượt đứng > 0,3 s", z["luot_dung"], 1)]
    for n, a, b in KQ: hong += a != b; print(f"  {'ĐÚNG' if a == b else 'SAI '} số đo {n}: {a} (mong {b})")
    hong += kiem_doc(); print("TỰ KIỂM:", "ĐÚNG HẾT" if not hong else f"{hong} SAI"); return hong


def kiem_doc():
    """đường đọc tệp: viết một bản ghi giả đúng khuôn (có farm, nhốt giữa chừng, món bị nhặt), đọc lại"""
    from ghi import TRUONG
    def ng(x, y, nhot=0): return [[{"minh": True, "ten": "gia", "x": x, "y": y, "x2": x, "y2": y, "song": 1, "nhot": nhot, "guc": 0}.get(k, 0) for k in TRUONG]]
    P = vet_gia([(237, 200), (237, 250), (220, 250), (220, 262), (237, 262), (237, 340)], t0=2.); L = []
    L.append(dict(t=1., gio=.1, man=4, xong=0, nguoi=ng(20, 20), luoi="2" * 20 + "0" * 175, bong=[], tia=[], do=[[5, 6, 2, -1]]))
    for i, p in enumerate(P):
        d = dict(t=round(p.t, 5), gio=round(p.t - .9, 3), nguoi=ng(p.x, p.y))
        if i == 0: d["luoi"] = "0" * 195
        if p.x <= 220.5 and p.y >= 257 and not any("do" in q for q in L[1:]): d["do"] = []          # món ở ô 5,6 mất lúc đứng đó
        L.append(d)
    t = P[-1].t; L += [dict(t=t + .01, gio=t, nguoi=ng(237, 340, 1)), dict(t=t + .02, gio=t, nguoi=ng(237, 340, 1)), dict(t=t + .03, gio=t, nguoi=ng(237, 340))]
    with tempfile.TemporaryDirectory() as h:
        f = Path(h) / "gia.jsonl.gz"
        with gzip.open(f, "wt") as g: g.writelines(json.dumps(d) + "\n" for d in L)
        m, sk, nhat = doc(f)
    mm = kiem_bom(ng); z = tinh(m, sk, nhat); r = [l["nhom"] for l in z["roi"]["a"]]; ok = r == ["ii"] and len(m) == 1 and len(m[0]) == len(P)
    print(f"  {'ĐÚNG' if ok else 'SAI '} đọc tệp giả: {len(m)} mảng, {len(m[0]) if m else 0} / {len(P)} mẫu (bỏ farm + nhốt), rời {r} (mong ['ii'])"); return (not ok) + mm


def kiem_bom(ng):
    """bom mình thả ở ô 5,5 rồi nhích sang đường của ô 6 chạy tiếp: đường không mất dưới chân; người khác đặt sẵn bom ở đó thì mất đường"""
    P = vet_gia([(237, 200), (237, 212), (243, 212), (243, 340)], t0=2.); sai = 0
    for ten, luc, mong in (("bom mình vừa thả lúc thân đang đè", 3, 0), ("bom có sẵn từ trước", 0, None)):
        L = [dict(t=1., gio=.1, man=4, xong=0, nguoi=ng(20, 20), luoi="2" * 20 + "0" * 175, bong=[], tia=[], do=[])]
        for i, p in enumerate(P):
            d = dict(t=round(p.t, 5), gio=round(p.t - .9, 3), nguoi=ng(p.x, p.y))
            if i == 0: d["luoi"] = "0" * 195; L[0]["bong"] = [] if luc else [[1, 5, 5, 0, 0, 7, 1]]
            if luc and i == luc: d["bong"] = [[1, 5, 5, 0, 0, 7, 1]]
            L.append(d)
        with tempfile.TemporaryDirectory() as h:
            f = Path(h) / "gia.jsonl.gz"
            with gzip.open(f, "wt") as g: g.writelines(json.dumps(d) + "\n" for d in L)
            z = tinh(*doc(f))
        n = z["co"]["y"] - z["tren"]["a"]["y"]; ok = (n < 1 and not z["roi"]["a"]) if mong == 0 else n > 10; sai += not ok
        print(f"  {'ĐÚNG' if ok else 'SAI '} {ten}: {n:.0f} px chạy dọc bị coi là mất đường, rời {[l['nhom'] for l in z['roi']['a']]}")
    return sai


def main():
    p = argparse.ArgumentParser(); p.add_argument("--lo", nargs="*", default=["26", "27"]); p.add_argument("--tran", nargs="*"); p.add_argument("--tu-kiem", action="store_true")
    p.add_argument("--ca", type=int, default=5); p.add_argument("--nguong", action="store_true"); p.add_argument("--khong-doi-chieu", action="store_true"); a = p.parse_args()
    if tu_kiem(): sys.exit(1)
    if a.tu_kiem: return
    lo = {"trận chọn": a.tran} if a.tran else {"lô " + l: LO[l] for l in a.lo}
    du = {n: {t: doc(bd.file_(t)) for t in ds} for n, ds in lo.items()}; kq = {n: {t: tinh(*v) for t, v in ds.items()} for n, ds in du.items()}
    print("\nBẢNG GỘP LÔ"); in_bang([(n, list(ds.values())) for n, ds in kq.items()])
    print("\nTỪNG TRẬN"); in_bang([(t, [z]) for ds in kq.values() for t, z in ds.items()])
    print("\nNHÓM VI, dải a: ghi chú và việc não lúc rời")
    for n, ds in kq.items():
        L = [l for z in ds.values() for l in z["roi"]["a"]]; V = [l for l in L if l["nhom"] == "vi"]
        print(f"  {n}: {dict(collections.Counter(l['chu'] for l in V).most_common())} · việc {dict(collections.Counter(l['viec'] for l in V).most_common(6))} · ngoài đường mức giữa {tk.median([l['px'] for l in V] or [0]):.0f} px, {tk.median([l['t1'] - l['t0'] for l in V] or [0]):.2f} s · kết thúc vì đứt vệt {sum(l['cuoi'] is None for l in V)}")
        print(f"     nhóm khác, ghi chú: {dict(collections.Counter(l['nhom'] + ' ' + l['chu'] for l in L if l['nhom'] != 'vi').most_common())}")
    if not a.khong_doi_chieu:
        print("\nĐỐI CHIẾU cách đếm cũ (luật doan.py / dòng 0 do_buoc2, tính lại trên cùng trận)")
        for n, ds in kq.items():
            Z = [doi_chieu(t, z) for t, z in ds.items()]; T = sum(z["T"] for z in Z); trung = sum((z["trung"] for z in Z), collections.Counter())
            print(f"  {n}: {T:.0f} s · đoạn / s {sum(z['doan'] for z in Z) / T:.1f} · mức giữa {tk.median(x for z in Z for x in z['dai']):.1f} px · dòng 0 cũ {100 * sum(z['tr'] for z in Z) / sum(z['co'] for z in Z):.1f} % · bậc thang trên -> ngoài {sum(z['bac'] for z in Z)}, chúng rơi vào nhóm {dict(trung)} · lần rời nhóm vi có chứa bậc thang cũ: {sum(z['trong'] for z in Z)}")
    if a.nguong:
        print("\nĐỘ NHẠY, dải a: ngưỡng (đang trên đường, ra ngoài, về đường, xa mép dải) px -> tổng lần · vi · v · iv")
        for g in ((6, 6, 6, 3), (6, 6, 6, 0), (6, 6, 6, 5), (6, 12, 6, 3), (12, 6, 6, 3), (12, 6, 12, 3), (20, 6, 20, 3), (20, 12, 20, 5)):
            print(f"  {g}: " + " | ".join(f"{n} {sum(C.values())} · {C['vi']} · {C['v']} · {C['iv']}" for n, ds in du.items() for C in [collections.Counter(l["nhom"] for v in ds.values() for l in tinh(*v, nguong=g)["roi"]["a"])]))
    n = "lô 27" if "lô 27" in kq else list(kq)[-1]; V = [(t, l) for t, z in kq[n].items() for l in z["roi"]["a"] if l["nhom"] == "vi"]
    if a.ca and V:
        print(f"\n{a.ca} CA 'KHÔNG CÓ LÝ DO' bất kỳ của {n} (bốc ngẫu nhiên, hạt giống 27, dải a)")
        for t, l in sorted(random.Random(27).sample(V, min(a.ca, len(V))), key=lambda v: (v[0], v[1]["t0"])): in_ca(t, l, du[n][t][1])


if __name__ == "__main__":
    main()
