"""CHƯA THẨM ĐỊNH · BẢN NHÁP thước "đi theo đường nâng cao" (gói 0, 23/12/2026). Claude chính duyệt rồi mới đưa vào cham/.
Chỉ ĐỌC bản ghi trận: không gọi não, không phát lại não.

    PY do_ray_nhap.py                      bảng lô 26 + lô 27, đối chiếu bản nháp cũ, 5 ca "không lý do" của lô 27
    PY do_ray_nhap.py --tu-kiem            chỉ tự kiểm bằng vệt giả (không đọc trận)
    PY do_ray_nhap.py --lo 27 --ca 5 --nguong   (--nguong: bảng độ nhạy theo ngưỡng)
    PY do_ray_nhap.py --tran 095952 100307      trận bất kỳ

LUẬT ĐẾM
Chỉ tính pha đánh còn tối đa 14 thùng, mình sống, không nhốt hoặc gục. P = (x, y + 4).
Tách mảng ở cặp mẫu cách hơn 0,1 s hoặc nhảy quá 12 px trên một trục. Bỏ cả giờ và px của cặp.
Bước từ 0,5 px tính theo trục đổi nhiều hơn. Chỉ đọc bản ghi, không suy lệnh từ vị trí.

1. Đổi hướng mỗi giây theo B10 là số đoạn bắt đầu chia số giây. In thêm số lần đổi sang hướng khác mỗi giây.
2. Đoạn thẳng gồm các bước cùng chiều, cùng trục, ngừng tối đa 0,06 s. Báo trung vị độ dài.
3. Đường phải có cả ô mình và ô kề đi được. Chỉ miễn bom mới của mình đúng ID, đúng ô, tới khi thân rời.
   Chạy dọc xét độ lệch ngang tuyệt đối. Chạy ngang xét độ lệch xuống của hình so với tâm ô chứa P.
   Dải a dùng ≥15 và từ 6,2 đến dưới 16 px. Vạch b dùng 17 ± 2,5 và 8,5 ± 2,3 px.
   Báo % px trên số px có đường theo trục đang chạy và trên mọi px. Dòng 0 cũ tính theo giờ.
4. Cần 6 px liên tiếp dọc đường để xác nhận đã lên hoặc về. Nhích đổi bên giữa hai vạch dọc là trung tính.
   Từ bước ra ngoài đến lúc bắt đầu chạy lại trên đường là một khúc. Rẽ ở G đủ bốn ô hở ≤12 px đếm riêng.
   Mỗi khúc còn lại chỉ mang một nhãn.
   - Lệch nhỏ nếu ngoài <6 px hoặc độ sâu <3 px. Hết mảng khi chưa lên lại và thiếu lý do thì ghi mất vệt.
   - Đi thẳng qua giữa ô cần tiến ≥20 px theo trục vào, dư dọc trục ≤8 px, lệch trục ≤42 px.
     Cho tối đa 8 px có đường nối liền. Có ô bị kẹp hai bên thì ghi i. Chỉ thiếu nối tiếp thì ghi đường cụt.
   - Nhặt khi món mất không do tia, P hoặc thân đè món và không máy nào cùng đè. Cho trễ tới 0,3 s sau khúc.
   - Nhặt, chạm và Đinh chỉ tính trong 40 px vệt trước và sau mỗi mốc, đủ một ô tới và một ô về.
     Bóng điều khiển từ bấm tới xong thuộc việc cần giữa ô, cùng khoan, đẩy thùng, Lò xo, ra_kip.
     Hợp các khoảng thực hiện, ưu tiên nhặt rồi chạm / Đinh rồi việc giữa ô. Có dư thì xét tiếp phần dư.
   - Cắt phải đổi trục đúng chiều, chung Q, chỉ ô chéo chặn. Kiểm hai đầu và điểm gãy B1 với ±2,5 x và ±2,3 y.
     Xét mọi P kể cả trên vạch khác. Ca 2 và 4 cho lên trên Q 9,5 px. Quá 40 px, ra ngoài hoặc cắt tiếp
     khi chưa qua G đủ bốn ô thì ghi cắt quá. Còn lại không khớp lý do nào thì ghi vi đúng một lần.
   Số chính là (px vạch b / 40) / số lần vi. Chưa xác nhận lên đường thì thiếu mẫu. Không có vi ghi 0 lỗi vô cớ.
   % giờ vô cớ lấy giây còn dư của vi chia giây pha đánh. Không cộng giờ từ lúc bắt đầu mảng đến lần lên đầu.
5. Ở liền một ô >0,3 s tính cả lượt. Lắc A → B → A qua biên chung trong 0,5 s tính một lần và giây ở B.
"""
import argparse, bisect, collections, gzip, hashlib, json, random, statistics as tk, sys, tempfile
from pathlib import Path
sys.dont_write_bytecode = True
sys.path = [p for p in sys.path if "scratchpad" not in p]
R = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(R / "cham"))
import bang_diem as bd
import do_buoc2 as d2

PHIEN_BAN = "ray-nhap-20261223-sua1"
LO = {"26": "040054 040409 040723 041037".split(), "27": "095952 100307 100621".split()}
COT, HANG, CON_THUNG = 15, 13, 14
HO, DUNG, NHUC = .10, .06, .5          # s hở là đứt vệt; s dừng là hết đoạn thẳng; px nhỏ hơn coi như đứng
SAU = 3.                               # px ngoài mép dải, dưới mức này ghi lệch nhỏ
LEN, NGOAI, VE = 6., 6., 6.            # px: đã "đang trên đường"; đã "ra ngoài"; đã "về đường"
MOT_O = 40.                            # px ngoài đường tối đa của một lần cắt đúng một ô (B10)
HO_G = 12.                             # px hở được phép khi rẽ ở giao điểm đủ 4 ô (B10)
KIEU = {"a": dict(cot=(15., 20.01), hang=(6.2, 16.)), "b": dict(cot=(14.5, 19.5), hang=(6.2, 10.8))}
NHOM = {"i": "hai bên bị chặn", "cut": "đường cụt", "ii": "nhặt món", "iii": "chạm máy nhốt / Đinh (có sự kiện)",
        "gi": "việc cần giữa ô", "iv": "cắt ĐÚNG một ô", "v": "cắt QUÁ một ô (lỗi)",
        "nho": "lệch nhỏ", "mat": "mất vệt", "vi": "KHÔNG CÓ LÝ DO"}
VIEC3, VIEC_G = ("cham", "dinh"), ("khoan", "day", "nhay", "ra_kip")
Mau = collections.namedtuple("Mau", "t gio x y thung luoi bom tia mien")
Buoc = collections.namedtuple("Buoc", "a b truc dau px lien")        # lien = nối liền với bước trước (không đứt vệt)
QuangViec = collections.namedtuple("QuangViec", "mon moc gio px")


# ---------- đọc bản ghi
def o_de(x, y):
    """các ô thân (hộp 32 x 15, từ y + 4 tới y + 19) đang đè"""
    return {r * COT + c for c in {int((x - 15.9) // 40), int((x + 15.9) // 40)} for r in {int((y + 4.1) // 40), int((y + 18.9) // 40)}}


def minh_nhat(s, m, o):
    """Chỉ nhận khi mình chạm món và không có máy cùng chạm. Máy dùng vị trí máy chủ."""
    def cham(n):
        if not n["song"] or n["guc"] or n["nhot"]: return False
        x, y = (n["x"], n["y"]) if n["minh"] else (n["x2"], n["y2"])
        # Hộp thân chứa P, tính giao có diện tích dương với ô món.
        trai, tren = (o % COT) * 40, (o // COT) * 40
        return x + 16 > trai and x - 16 < trai + 40 and y + 19 > tren and y + 4 < tren + 40
    return m and cham(m) and not any(not n["minh"] and cham(n) for n in s["nguoi"])


def dut_cap(a, b):
    return b.t - a.t > HO or max(abs(b.x - a.x), abs(b.y - a.y)) > 12


def dut_mang(m):
    """Cùng đơn vị với buoc và doan.py. Loại hẳn cặp nhảy khỏi cả giây, lượt đứng và quãng."""
    i = 0
    for j, (a, b) in enumerate(zip(m, m[1:]), 1):
        if dut_cap(a, b):
            if j - i > 1: yield m[i:j]
            i = j
    if len(m) - i > 1: yield m[i:]


def doc(f):
    """-> (các mảng mẫu liền nhau, sự kiện não, món nhặt [(t, ô, có từ lúc)])"""
    mang, cu, sk, nt, da_vao, da_thung, do, nhat = [], [], [], {}, False, False, {}, []
    tia_, tho, mien, bom_cu = frozenset(), None, {}, None
    def dut():
        nonlocal cu
        mang.extend(dut_mang(cu))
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
            for o in do.keys() - moi.keys() - tia_:
                if minh_nhat(s, m, o): nhat.append((s["t"], o, do[o]))
            do = {o: do.get(o, s["t"]) for o in moi}
        bong = {b[0]: b for b in s.get("bong") or ()}
        de = o_de(m["x"], m["y"]) if m else set()
        # Khoá theo ID lẫn ô. Quả bay vào hoặc đổi chủ ngay tại ô cũ không kế thừa miễn.
        vi_tri = {i: b[2] * COT + b[1] for i, b in bong.items()}
        mien = {i: o for i, o in vi_tri.items() if o in de and bong[i][6] and not bong[i][4]
                and (mien.get(i) == o or (bom_cu is not None and i not in bom_cu))}
        bom_cu = bong
        bom_ = frozenset(o for i, o in vi_tri.items() if i not in mien)
        if m is None or not m["song"] or m["guc"] or m["nhot"] or not da_thung or thung > CON_THUNG: dut(); continue
        if cu and s["t"] <= cu[-1].t: continue
        cu.append(Mau(s["t"], s["gio"], m["x"], m["y"], thung, s["luoi"], bom_, tia_, frozenset(mien.values())))
    dut()
    return mang, sk, nhat


# ---------- hình học
def di(p, c, r): return 0 <= c < COT and 0 <= r < HANG and p.luoi[r * COT + c] == "0" and r * COT + c not in p.bom


def co_duong(p, truc, c, r):
    return di(p, c, r) and ((di(p, c - 1, r) or di(p, c + 1, r)) if truc == "y" else di(p, c, r + 1))


def buoc(mang):
    """các bước di chuyển của một mảng liền; mốc giữ ở vị trí cuối đã nhận nên trôi chậm vẫn cộng đủ"""
    ra, a, lien = [], mang[0], False
    truoc = mang[0]
    for b in mang[1:]:
        dx, dy = b.x - a.x, b.y - a.y; truoc_ = truoc; truoc = b
        if dut_cap(truoc_, b):
            a = b; lien = False; continue
        if max(abs(dx), abs(dy)) < NHUC: continue
        truc = "x" if abs(dx) >= abs(dy) else "y"; v = dx if truc == "x" else dy
        ra.append(Buoc(a._replace(t=truoc_.t, gio=truoc_.gio), b, truc, 1 if v > 0 else -1, abs(v), lien)); a = b; lien = True
    return ra


def duong_cua(z, k):
    """bước z có đang chạy dọc theo một đường của trục nó không -> mã đoạn đường ('d', b, r) giữa cột b | b+1 ở hàng r, ('n', c, r) giữa hàng r | r+1 ở cột c; hoặc None"""
    K = KIEU[k]
    if z.truc == "y":
        c, r, lx, _ = d2.vi_tri(z.b.x, (z.a.y + z.b.y) / 2); s = 1 if lx > 0 else -1
        return ("d", c if s > 0 else c - 1, r) if K["cot"][0] <= abs(lx) <= K["cot"][1] and di(z.b, c, r) and di(z.b, c + s, r) else None
    c, r, _, ly = d2.vi_tri((z.a.x + z.b.x) / 2, z.b.y)
    return ("n", c, r) if K["hang"][0] <= ly <= K["hang"][1] and ly < 16 and di(z.b, c, r) and di(z.b, c, r + 1) else None


def trung_tinh(z, k):
    """nhích ngang thân đường: hai đầu bước còn trong dải của CÙNG một đường (gồm nhích qua đường kẻ cột sang đường của ô bên)"""
    K = KIEU[k]; ca, ra, ax, ay = d2.vi_tri(z.a.x, z.a.y); cb, rb, bx, by = d2.vi_tri(z.b.x, z.b.y)
    if not di(z.a, ca, ra) or not di(z.b, cb, rb): return False
    if z.truc == "x": return min(abs(ax), abs(bx)) >= K["cot"][0] and round(z.a.x / 40) == round(z.b.x / 40) and di(z.b, cb + (1 if bx > 0 else -1), rb)
    return ra == rb and K["hang"][0] <= min(ay, by) and max(ay, by) <= K["hang"][1] and di(z.b, cb, rb + 1)


def do_sau(p, k):
    """px từ vị trí tới mép dải của đường CÓ THẬT gần nhất quanh ô (trái, phải, dưới, và đường dưới của ô trên); 0 = trong dải"""
    K = KIEU[k]; c, r, lx, ly = d2.vi_tri(p.x, p.y); (h0, h1), v = K["hang"], K["cot"][0]; ra = [99.]
    if not di(p, c, r): return 99.
    if di(p, c - 1, r): ra.append(max(v + lx, 0.))
    if di(p, c + 1, r): ra.append(max(v - lx, 0.))
    if di(p, c, r + 1): ra.append(max(h0 - ly, ly - h1, 0.))
    if di(p, c, r - 1): ra.append(ly + 40 - h1)
    return min(ra)


# ---------- lần rời đường
def roi_duong(mang, k, nguong=None, nong=None, buoc_di=None, da_len=None):
    """Giữ cả mẫu đứng, nhích và chạm vạch khác trong vet. Chỉ tính px ngoài vào px."""
    LEN_, NGOAI_, VE_, SAU_ = nguong or (LEN, NGOAI, VE, SAU)
    ra, tren, dem, lan, cho, moc = [], False, 0., None, None, None
    gio = [p.t for p in mang]

    def dong(cuoi=None, ve=None, den=None):
        nonlocal lan
        if not lan: return
        # Lấy lưới đúng lúc rời, kể cả khi đứng trước đó và bom đã đổi.
        p = mang[bisect.bisect_left(gio, lan["t0"])]
        a = bisect.bisect_left(gio, lan["ra_n"].t)
        b = bisect.bisect_left(gio, den.t) if den else len(mang) - 1
        den = mang[b]
        L = dict(lan, cuoi=cuoi, ve=ve, t1=den.t, gio1=den.gio, den=den, p=p, vet=mang[a:b+1])
        L["nho"] = "ngắn" if L["px"] < NGOAI_ else "sát mép" if L["sau"] < SAU_ else ""
        if L["px"] <= HO_G and re_du_o(L):
            if nong is not None: nong.append(dict(L, bo="rẽ hở <= 12"))
        else:
            ra.append(L)
        lan = None

    truoc = None
    for z in buoc(mang) if buoc_di is None else buoc_di:
        if not z.lien and truoc is not None:
            dong(den=truoc.b)
            tren, dem, cho = False, 0., None
        truoc = z
        e = duong_cua(z, k)
        if e:
            if cho is None: cho = (e, z.dau, z.a)
            dem += z.px
            if tren and lan and dem >= VE_: dong(*cho)
            if not tren and dem >= LEN_:
                tren = True
                if da_len is not None: da_len[k] = True
            if tren and not lan: moc = (e, z.truc, z.dau, z.b)
        elif not trung_tinh(z, k):
            dem, cho = 0., None
            if tren:
                if lan is None:
                    lan = dict(t0=z.a.t, gio0=z.a.gio, dau=moc[0], truc=moc[1], huong=moc[2],
                               px=0., sau=0., buoc=[], ra_n=moc[3] if moc[0][0] == "n" else z.a)
                lan["px"] += z.px
                lan["buoc"].append(z)
                lan["sau"] = max(lan["sau"], do_sau(z.b, k))
    dong()
    return ra


def moc_viec(sk):
    """Mốc thật của chạm / Đinh. Tách Bóng điều khiển khỏi các lý do được miễn."""
    viec, ba, kip = [], [], []
    mo = None
    for e in sk:
        t, n = e["t"], e["sk"]
        if n == "qd": viec.append((t, e.get("viec")))
        elif n in ("pro_cham", "pro_dinh_dat", "pro_luot_mo", "pro_luot_xong") or (n == "pro_mon" and e.get("kieu") == "dinh"):
            ba.append(t)
        elif n == "pro_kip_bam": mo = t
        elif n == "pro_kip_xong" and mo is not None:
            kip.append((mo, t))
            mo = None
    return viec, ba, kip


def viec_luc(viec, t):
    i = bisect.bisect_right([v[0] for v in viec], t) - 1
    return viec[i][1] if i >= 0 else None


def noi_lien(p, truc, c, r, s):
    """phía s của ô (c, r) có đường nối liền hết ô theo trục đang chạy không: cả hai giao điểm ở phía đó đủ 4 ô"""
    return all(di(p, *((c + i, r + j) if truc == "y" else (c + j, r + i))) for i in (0, s) for j in (-1, 0, 1))


def di_thang(L):
    """Tiến theo trục vào, tính cả trường hợp ngang N → O → N."""
    truc, cuoi = L["truc"], L["cuoi"]
    if not cuoi or cuoi == L["dau"] or cuoi[0] != L["dau"][0]: return None
    tien = abs(getattr(L["den"], truc) - getattr(L["p"], truc))
    doc_truc, thong, kep = 0., 0., False
    for z in L["buoc"]:
        if z.truc != truc: continue
        c, r, _, _ = d2.vi_tri((z.a.x + z.b.x) / 2, (z.a.y + z.b.y) / 2)
        doc_truc += z.px
        if any(noi_lien(z.b, truc, c, r, s) for s in (-1, 1)): thong += z.px
        ben = ((c - 1, r), (c + 1, r)) if truc == "y" else ((c, r - 1), (c, r + 1))
        kep |= not any(di(z.b, *q) for q in ben)
    if tien < 20 or doc_truc - tien > 8 or L["px"] - doc_truc > 42 or thong > 8: return None
    return ("i", "kẹp") if kep else ("cut", "ĐƯỜNG CỤT")


def ke(e): return {(e[1], e[2]), (e[1] + 1, e[2]) if e[0] == "d" else (e[1], e[2] + 1)}


def goc_chung(L):
    """D chứa cặp cột, N chứa cặp hàng. Giao hai cặp ô phải là chính Q."""
    a, b = L["dau"], L["cuoi"]
    if b is None or a[0] == b[0]: return None
    d, n = (a, b) if a[0] == "d" else (b, a)
    q = ke(d) & ke(n)
    if not q: return None
    (c, r), = q
    return (c, r), (2 * d[1] + 1 - c, 2 * n[2] + 1 - r)


def trong_q(L, q, tren):
    """Kiểm mọi P kể cả khi chạm vạch khác. Chỉ ca 2, 4 nối lên hàng trên."""
    x, y = q[0] * 40, q[1] * 40
    return all(x <= p.x < x + 40 and y - (9.5 if tren else 0) <= p.y + 4 < y + 40 for p in L["vet"])


def re_du_o(L):
    g = goc_chung(L)
    return bool(g and all(di(L["p"], c, r) for c, _ in g for _, r in g))


def qua_g(m, tu, den):
    """Kiểm vệt thật giữa hai lần cắt, kể cả G nằm giữa hai mẫu hoặc rẽ rồi quay lại."""
    for i in range(tu, den):
        a, b = m[i], m[i + 1]
        if (a.x, a.y) == (b.x, b.y): continue
        # G trên một trong hai vạch dọc x = 40c ± 3, y hình = 40r − 11,5.
        c = round((a.x + b.x) / 80)
        r = round(((a.y + b.y) / 2 + 11.5) / 40)
        y = 40 * r - 11.5
        for x in (40 * c - 3, 40 * c + 3):
            if abs(b.x - a.x) >= abs(b.y - a.y):
                u = (x - a.x) / (b.x - a.x)
                gan = abs(a.y + u * (b.y - a.y) - y) <= 2.3
            else:
                u = (y - a.y) / (b.y - a.y)
                gan = abs(a.x + u * (b.x - a.x) - x) <= 2.5
            if 0 <= u <= 1 and gan:
                p = b if u == 1 else a
                if all(di(p, j, h) for j in (c - 1, c) for h in (r - 1, r)): return True
    return False


def cat_o(L, viec):
    """Bảng B1 theo toạ độ hình. Trả None nếu thiếu chứng cứ về góc cắt."""
    g = goc_chung(L)
    if not g: return None
    q, cheo = g
    (c, r), (j, h) = g
    p = L["p"]
    if di(p, *cheo) or not all(di(p, *o) for o in (q, (j, r), (c, h))): return None
    s, doc = j - c, L["truc"] == "y"
    huong = (h - r, -s) if doc else (s, r - h)
    if (L["huong"], L["ve"]) != huong: return None
    # Khác số px ngoài, độ dài cắt gồm cả đoạn lướt trên vạch khác chưa đủ 6 px để xác nhận về.
    L["dai_cat"] = noi_suy(L["t1"], viec.gio, viec.px) - noi_suy(L["ra_n"].t, viec.gio, viec.px)
    if L["dai_cat"] > MOT_O: return "v", "quá 40 px"
    if not trong_q(L, q, h < r): return "v", "sang ô thứ hai"
    cx, cy = 40 * c + 20, 40 * r + 20
    y = cy if h > r else cy - 20
    d, n = (cx + 17 * s, y), (cx, cy + (8.5 if h > r else -31.5))
    dau, cuoi = (d, n) if doc else (n, d)
    def gan(p, xy):
        return abs(p.x - xy[0]) <= 2.5 and abs(p.y - xy[1]) <= 2.3
    # Dải a rộng. Đi từ N có thể nhích vài px dọc mà bước vẫn trung tính.
    if not gan(L["ra_n"], dau) or not gan(L["den"], cuoi) or not any(gan(v, (cx, y)) for v in L["vet"]):
        return None
    return "iv", "khác trục"


def noi_suy(x, xs, ys):
    """Hai dãy không giảm. Trả giá trị ở mép khi x ngoài dãy."""
    i = bisect.bisect_left(xs, x)
    if i == 0: return ys[0]
    if i == len(xs): return ys[-1]
    return ys[i-1] + (ys[i] - ys[i-1]) * (x - xs[i-1]) / (xs[i] - xs[i-1])


def quang_viec(m, buoc_di, M, nhat):
    """Đổi cửa sổ ±40 px thành khoảng giờ trên đúng mảng. Tính cả quãng đi rồi quay lại."""
    viec, ba, kip = M
    t, s = [m[0].t], [0.]
    for z in buoc_di:
        if z.a.t > t[-1]:
            t.append(z.a.t)
            s.append(s[-1])
        t.append(z.b.t)
        s.append(s[-1] + z.px)
    if m[-1].t > t[-1]:
        t.append(m[-1].t)
        s.append(s[-1])

    def gan(luc):
        x = noi_suy(luc, t, s)
        return noi_suy(x - MOT_O, s, t), noi_suy(x + MOT_O, s, t)

    # Mỗi khoảng gồm đầu, cuối, nhóm và ghi chú. Nhặt cần thêm giờ mất và ô.
    mon = [(gan(luc), luc, o, tu) for luc, o, tu in nhat if t[0] <= luc <= t[-1]]
    moc = [(*gan(luc), "iii", "") for luc in ba if t[0] <= luc <= t[-1]]
    moc.extend((a, b, "gi", "Bóng điều khiển") for a, b in kip)
    for i, (a, v) in enumerate(viec):
        if v in VIEC_G:
            b = viec[i+1][0] if i+1 < len(viec) else t[-1]
            moc.append((a, b, "gi", "việc " + v))
    return QuangViec(mon, moc, t, s)


def chia_quang(L, viec):
    """Trừ hợp các khoảng có bằng chứng. Giữ một lần rời kể cả khi còn dư ở cả hai đầu."""
    mon, moc, t, s = viec
    a, b = L["t0"], L["t1"]
    # Xét ô và thân tại giờ mất món trong doc. Chỉ lấy phần từ khi món đã có trên sàn.
    ds = [(max(x, tu), y, "ii", f"món ô {o % COT},{o // COT}") for (x, y), luc, o, tu in mon
          if a <= luc <= b + .3]
    ds.extend(moc)
    ds = [(max(x, a), min(y, b), n, chu) for x, y, n, chu in ds if x < b and a < y and x < y]
    bien = sorted({a, b} | {v for d in ds for v in d[:2]})
    con = 0.
    for u, v in zip(bien, bien[1:]):
        ly_do = next(((n, chu) for x, y, n, chu in ds if x <= u and v <= y), None)
        if ly_do:
            L["phan"].append((*ly_do, u, v, noi_suy(v, t, s) - noi_suy(u, t, s)))
        else:
            con += v - u
    L["giay_con"] = con
    if not con and ds:
        # Nếu phải dùng cả quãng giữa ô mới đủ thì không ghi trọn khúc là nhặt hoặc chạm.
        return next((p[:2] for p in L["phan"] if p[0] == "gi"), ds[0][2:])


def xep(L, viec):
    """Đúng một nhóm cho mỗi lần. Phần dư không được hưởng lý do ở phần khác."""
    L["phan"], L["giay_con"] = [], L["t1"] - L["t0"]
    if L["nho"]: return "nho", L["nho"]
    thang = di_thang(L)
    if thang: return thang
    ly_do = chia_quang(L, viec)
    if ly_do: return ly_do
    if L["cuoi"] is None: return "mat", "chưa lên lại khi hết vệt"
    cat = cat_o(L, viec)
    if cat: return cat
    if L["cuoi"] == L["dau"]: return "vi", "vào lại đúng đoạn cũ"
    return "vi", "cắt góc giao điểm đủ ô" if re_du_o(L) and L["px"] <= MOT_O else "bỏ đường đi giữa ô"


def dem_o(m, z):
    """A → B → A trong 0,5 s từ lúc vào B. Mỗi lần quay lại tính đúng thời gian ở B."""
    truoc, o, tu = None, None, m[0].t
    for p in m:
        moi = d2.vi_tri(p.x, p.y)[:2]
        if moi == o: continue
        dt = p.t - tu
        if dt > .3:
            z["dung"] += dt
            z["luot_dung"] += 1
        if moi == truoc and dt <= .5 and abs(o[0] - moi[0]) + abs(o[1] - moi[1]) == 1:
            z["quay"] += dt
            z["luot_quay"] += 1
        truoc, o, tu = o, moi, p.t
    if m[-1].t - tu > .3:
        z["dung"] += m[-1].t - tu
        z["luot_dung"] += 1


# ---------- một trận
def tinh(mang, sk, nhat, nguong=None):
    z = dict(T=0., px=0., doi=0, doan=[], tren={k: dict(x=0., y=0.) for k in KIEU}, co=dict(x=0., y=0.),
             tong=dict(x=0., y=0.), roi={k: [] for k in KIEU}, dung=0., luot_dung=0, quay=0., luot_quay=0,
             da_len=dict.fromkeys(KIEU, False), nong={k: [] for k in KIEU})
    M = moc_viec(sk)
    for m in (phan for day in mang for phan in dut_mang(day)):
        z["T"] += m[-1].t - m[0].t
        cu = None; ngung = None
        cac_buoc = buoc(m)
        for b in cac_buoc:
            z["px"] += b.px; h = (b.truc, b.dau); c, r, _, _ = d2.vi_tri((b.a.x + b.b.x) / 2, (b.a.y + b.b.y) / 2)
            if not b.lien: cu = None
            if cu is not None and h != cu: z["doi"] += 1
            if cu == h and b.a.t - ngung <= DUNG: z["doan"][-1] += b.px
            else: z["doan"].append(b.px)
            cu, ngung = h, b.b.t; z["tong"][b.truc] += b.px
            if co_duong(b.b, b.truc, c, r):
                z["co"][b.truc] += b.px
                for k in KIEU: z["tren"][k][b.truc] += b.px * bool(duong_cua(b, k))
        dem_o(m, z)
        viec = quang_viec(m, cac_buoc, M, nhat)
        gio = [p.t for p in m]
        for k in KIEU:
            sau_cat = None
            for L in roi_duong(m, k, nguong, z["nong"][k], cac_buoc, z["da_len"]):
                L["viec"] = viec_luc(M[0], L["t0"])
                L["nhom"], L["chu"] = xep(L, viec)
                if L["nhom"] in ("iv", "v"):
                    if sau_cat is not None and not qua_g(m, sau_cat, bisect.bisect_left(gio, L["t0"])):
                        L["nhom"], L["chu"] = "v", "hai lần cắt liền"
                    sau_cat = bisect.bisect_left(gio, L["t1"])
                z["roi"][k].append(L)
    return z


def gop(ds):
    def cong(f): return sum(f(z) for z in ds)
    T = cong(lambda z: z["T"]); px = cong(lambda z: z["px"]); D = sorted(x for z in ds for x in z["doan"])
    def pt(a, b): return f"{100 * a / b:.1f} %" if b else "THIẾU MẪU"
    def toc(n): return f"{n / T:.1f}" if T else "THIẾU MẪU"
    def lan(n): return f"{n} · {toc(60 * n)}"
    ra = [("Giây pha đánh (sống, không nhốt)", f"{T:.0f}"), ("1. Đổi hướng mỗi giây (đoạn thẳng bắt đầu / giây)", toc(len(D))),
          ("   chỉ tính lúc hướng khác trước", toc(cong(lambda z: z["doi"]))),
          ("2. Đoạn chạy thẳng: mức giữa", f"{tk.median(D):.1f} px" if D else "THIẾU MẪU"),
          ("   % đoạn >= 1 ô (40 px)", pt(sum(x >= 40 for x in D), len(D))), ("   % quãng đường trong đoạn >= 2 ô", pt(sum(x for x in D if x >= 80), px))]
    for k, ten in (("a", "3a. % quãng đường trên đường, dải thước cũ"), ("b", "3b. % quãng đường SÁT đường cố định")):
        ra.append((ten, pt(cong(lambda z: sum(z["tren"][k].values())), cong(lambda z: sum(z["co"].values())))))
        for truc, t2 in (("y", "chạy dọc"), ("x", "chạy ngang")): ra.append(("    " + t2, pt(cong(lambda z: z["tren"][k][truc]), cong(lambda z: z["co"][truc]))))
        ra.append(("    chia cho MỌI quãng (B10), cả chỗ không có đường", pt(cong(lambda z: sum(z["tren"][k].values())), px)))
    for k in ("b", "a"):
        L = [l for z in ds for l in z["roi"][k]]
        C = collections.Counter(l["nhom"] for l in L)
        V = [l for l in L if l["nhom"] == "vi"]
        tren = cong(lambda z: sum(z["tren"][k].values()))
        du = tren >= LEN and any(z["da_len"][k] for z in ds)
        diem = "THIẾU MẪU" if not du else f"{tren / 40 / len(V):.3f} ô" if V else "0 lỗi vô cớ"
        ra.append((f"4{k}. Lần rời đường, mọi nhóm (lần · /phút)", lan(len(L))))
        ra.append(("    Ô trên đường / lần rời không lý do " + ("[SỐ CHÍNH]" if k == "b" else "[kèm]"), diem))
        ra.append(("    Px trên đường", f"{tren:.1f}"))
        giay = sum(l["giay_con"] for l in V)
        ra.append(("    Ngoài đường không lý do (giây · % giờ pha đánh)", f"{giay:.3f} · {pt(giay, T)}" if du else "THIẾU MẪU"))
        def con(n, w): return str(sum(l["nhom"] == n and l["chu"].startswith(w) for l in L))
        for n in NHOM:
            ra.append((f"    {n} {NHOM[n]}", lan(C[n])))
            if n == "gi":
                ra.append(("       trong gi: Bóng điều khiển", con("gi", "Bóng điều khiển")))
                ra.append(("       có quãng Bóng điều khiển, kể cả khúc còn dư", str(sum(any(p[1] == "Bóng điều khiển" for p in l["phan"]) for l in L))))
            if n == "iv": ra += [("       trong iv: cùng trục", con("iv", "cùng trục")), ("       giây ngoài đường của iv", f"{sum(l['t1'] - l['t0'] for l in L if l['nhom'] == 'iv'):.1f}")]
            if n == "v": ra += [("       trong v: hai lần cắt liền", con("v", "hai lần")), ("       trong v: hai ô trước mặt đều chặn", con("v", "đường cụt"))]
            if n == "nho": ra += [("       ngắn < 6 px", con("nho", "ngắn")), ("       sát mép < 3 px, dài từ 6 px", con("nho", "sát mép"))]
        for n, w in (("vào lại đúng đoạn cũ", "vào lại"), ("cắt góc giao điểm đủ ô", "cắt góc"), ("bỏ đường đi giữa ô", "bỏ đường")): ra.append((f"       trong vi: {n}", str(sum(l["chu"].startswith(w) for l in V))))
        ra.append(("       trong vi: não đang định chạm / Đinh, không có sự kiện", str(sum(l["viec"] in VIEC3 and not any(p[0] == "iii" for p in l["phan"]) for l in V))))
        ra.append(("    (không tính là rời) rẽ ở giao điểm đủ ô, hở <= 12 px", str(cong(lambda z: len(z["nong"][k])))))
    S = cong(lambda z: z["dung"]); ra.append(("5. Giây ở liền một ô > 0,3 s (tổng · % giờ · lượt)", f"{S:.1f} · {pt(S, T)} · {cong(lambda z: z['luot_dung'])}"))
    ra.append(("   Quay lại vùng hai ô trong 0,5 s (lần · giây)", f"{cong(lambda z: z['luot_quay'])} · {cong(lambda z: z['quay']):.3f}"))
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
    L = z["roi"]["b"]; N = z["nong"]["b"]; trung = collections.Counter()
    def gan(l, b): return l["t0"] - .02 <= b[1] and b[0] <= l["t1"] + .02
    for b in bac: trung[next((l["nhom"] for l in L if gan(l, b)), next(("không tính: " + l["bo"] for l in N if gan(l, b)), "không thấy"))] += 1
    trong = sum(any(gan(l, b) for b in bac) for l in L if l["nhom"] == "vi")
    return dict(T=T, doan=len(D), dai=[d[4] for d in D], bac=len(bac), trung=trung, trong=trong, co=co, tr=tr)


# ---------- in một ca
def in_ca(ten, L, sk=None):
    p, q = L["p"], L["den"]; c, r, lx, ly = d2.vi_tri(p.x, p.y); c1, r1, mx, my = d2.vi_tri(q.x, q.y)
    print(f"- trận {ten} giây {L['gio0']:.2f} -> {L['gio1']:.2f} ({L['t1'] - L['t0']:.2f} s, {L['px']:.0f} px ngoài đường, xa mép dải nhất {L['sau']:.1f} px) · {L['chu']} · việc não: {L['viec']}")
    if L["phan"]:
        print("  Quãng có việc " + ", ".join(f"{chu or NHOM[n]} {px:.1f} px" for n, chu, _, _, px in L["phan"])
              + f". Còn {L['giay_con']:.3f} s.")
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
          *[(f"4.{n}{'' if s > 0 else ' (lật trái phải)'} ca {n} bảng B1", dict(moc=[(220 + s * (x - 220), y) for x, y in g], chan=[(5 + s, h)]), {}, ["iv"]) for s in (1, -1) for n, h, g in (
              (1, 6, [(237, 150), (237, 220), (220, 220), (220, 228.5), (120, 228.5)]), (2, 4, [(237, 290), (237, 200), (220, 200), (220, 188.5), (120, 188.5)]),
              (3, 6, [(120, 228.5), (220, 228.5), (220, 220), (237, 220), (237, 120)]), (4, 4, [(120, 188.5), (220, 188.5), (220, 200), (237, 200), (237, 300)]))],
          ("4.5 cùng trục: đường phải -> đường trái của cùng ô vì (6,6) chặn", dict(moc=[(237, 180), (237, 218), (203, 218), (203, 340)], chan=[(6, 6)]), {}, ["iv"]),
          ("4.6 hai lần cắt liền, giữa không qua giao điểm nào", dict(moc=[(237, 150), (237, 220), (225, 220), (225, 228.5), (212, 228.5), (212, 220), (203, 220), (203, 120)], chan=[(6, 6), (4, 6)]), {}, ["iv", "v"]),
          ("3b. ĐƯỜNG CỤT: ô bên trống nhưng thiếu ô chéo, đi thẳng qua giữa ô", dict(moc=[(237, 220), (237, 258), (220, 258), (220, 340), (237, 340), (237, 420)], chan=[(6, 7), (4, 8), (4, 5)]), {}, ["i"]),
          ("3d. chỗ như 3b nhưng lắc lên xuống giữa ô rồi về đường bên kia", dict(moc=[(237, 220), (237, 258), (220, 258), (220, 240), (220, 262), (220, 240), (203, 240), (203, 300)], chan=[(6, 7), (4, 8), (4, 5)]), {}, ["v"]),
          ("3c. như 3b nhưng bên trái còn đường nối liền", dict(moc=[(237, 220), (237, 258), (220, 258), (220, 340), (237, 340), (237, 420)], chan=[(6, 7)]), {}, ["v"]),
          ("5. giao điểm thiếu ô (6,6) nhưng chạy giữa ô quá một ô", dict(moc=[(237, 180), (237, 218), (220, 218), (220, 330), (203, 330), (203, 400)], chan=[(6, 6)]), {}, ["v"]),
          ("6. nhích 6 px sang đường của ô bên kia đường kẻ cột", dict(moc=[(237, 200), (237, 260), (243, 260), (243, 340), (237, 340), (237, 400)]), {}, []),
          ("7. rẽ đúng ở giao điểm: đường phải -> đường ngang -> đường dọc khác", dict(moc=[(237, 180), (237, 228.5), (317, 228.5), (317, 330)]), {}, []),
          ("7b. rẽ non: từ đường ngang lên đường trái khi còn thiếu 2 px", dict(moc=[(290, 228.5), (207, 228.5), (207, 221), (203, 221), (203, 130)]), {}, []),
          ("7c. cắt góc sâu ở giao điểm đủ ô", dict(moc=[(290, 228.5), (220, 228.5), (220, 215), (203, 215), (203, 130)]), {}, ["vi"]),
          ("7d. chạy ngang lệch 1 px ngoài mép dải rồi về", dict(moc=[(320, 228.5), (290, 228.5), (290, 224), (270, 224), (270, 228.5), (200, 228.5)]), {}, []),
          ("8. quay đầu, nhích qua lại 12 px dọc theo đường", dict(moc=[(237, 200), (237, 300), (237, 210)] + [(237, 222), (237, 210)] * 5), {}, []),
          ("9. vào giữa ô nhặt món ô 5,6", dict(moc=[(237, 200), (237, 250), (220, 250), (220, 262), (237, 262), (237, 340)]), dict(nhat=[(10.21, 6 * 15 + 5, 5.)]), ["ii"]),
          ("10. rời đường vì Đinh (có pro_dinh_dat)", dict(moc=[(237, 200), (237, 250), (220, 250), (220, 290)]), dict(sk=qd("dinh") + [dict(t=10.25, sk="pro_dinh_dat")]), ["iii"]),
          ("10b. não chỉ định dùng Đinh, không có sự kiện", dict(moc=[(237, 200), (237, 250), (220, 250), (220, 290)]), dict(sk=qd("dinh")), ["vi"]),
          ("10c. đang đẩy thùng", dict(moc=[(237, 200), (237, 250), (220, 250), (220, 290)]), dict(sk=qd("day")), ["gi"]),
          ("11. ra rồi vào lại đúng đoạn cũ, dù giao điểm trước mặt thiếu ô", dict(moc=[(237, 196), (237, 210), (222, 210), (237, 210), (237, 218)], chan=[(6, 6)]), {}, ["vi"]),
          ("12. đường cụt: hai ô trước mặt (5,6) (6,6) chặn, qua giữa ô sang đường trái rồi đi NGƯỢC lên (quay đầu tại chỗ là đủ)", dict(moc=[(237, 180), (237, 218), (203, 218), (203, 120)], chan=[(5, 6), (6, 6)]), {}, ["vi"]),
          ("12b. đường cụt như 12, qua giữa ô sang đường ngang bên trái", dict(moc=[(237, 180), (237, 220), (195, 220), (195, 228.5), (100, 228.5)], chan=[(5, 6), (6, 6)]), {}, ["v"]),
          ("13. chạy giữa ô suốt, chưa từng lên đường", dict(moc=[(220, 180), (220, 400)]), {}, []),
          ("14. đường phải có thùng bên cạnh (6,5)-(6,8): không có đường nên không tính là rời", dict(moc=[(237, 220), (237, 330), (220, 330), (220, 380)], chan=[(6, r) for r in range(4, 10)]), {}, [])]
    # Giữ nguyên 32 vệt và kỳ vọng gốc ở trên. Các đổi nhóm do #26 ghi riêng để đối chiếu.
    doi_nhom = {"4.5": ["vi"], "4.6": ["vi", "vi"], "3b": ["cut"], "3d": ["vi"], "3c": ["vi"],
                "5": ["vi"], "7d": ["nho"], "10b": ["mat"], "12b": ["vi"]}
    hong = 0; print("TỰ KIỂM bằng vệt giả (dải a / đường cố định b)")
    for ten, g, them, mong in CA:
        mong = doi_nhom.get(ten.split()[0].rstrip("."), mong)
        m = vet_gia(**g); z = tinh([m], them.get("sk", []), them.get("nhat", [])); ra = {k: [L["nhom"] for L in z["roi"][k]] for k in KIEU}
        ok = ra["a"] == mong and ra["b"] == mong and ("ĐƯỜNG CỤT" in ten) == any(L["chu"] == "ĐƯỜNG CỤT" for L in z["roi"]["b"]); hong += not ok; print(f"  {'ĐÚNG' if ok else 'SAI '} {ten}: mong {mong or 'không rời'}, ra a {ra['a'] or 'không rời'} b {ra['b'] or 'không rời'}")
    # các số 1, 2, 3, 5 trên vệt biết trước: xuống 160 trên đường, trái 34 giữa ô, xuống 80 giữa ô, đứng 0,5 s
    z = tinh([vet_gia([(237, 220), (237, 380), (220, 380), (220, 460)], dung=.5)], [], [])
    KQ = [("đổi hướng", z["doi"], 2), ("số đoạn", len(z["doan"]), 3), ("quãng px", round(z["px"]), 257), ("dọc trên đường a", round(z["tren"]["a"]["y"]), 160), ("dọc trên đường b", round(z["tren"]["b"]["y"]), 160), ("ngang trên đường", round(z["tren"]["a"]["x"]), 0), ("lượt đứng > 0,3 s", z["luot_dung"], 1)]
    for n, a, b in KQ: hong += a != b; print(f"  {'ĐÚNG' if a == b else 'SAI '} số đo {n}: {a} (mong {b})")
    hong += kiem_doc()
    hong += kiem_sua()
    print("TỰ KIỂM:", "ĐÚNG HẾT" if not hong else f"{hong} SAI"); return hong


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


def kiem_sua():
    """Chỉ gọi giao diện có từ 541265e để chạy chéo nguyên bộ ca mới trên nền cũ."""
    from ghi import TRUONG
    sai = 0
    def thu(ten, ra, mong):
        nonlocal sai
        ok = ra == mong
        sai += not ok
        print(f"  {'ĐÚNG' if ok else 'SAI '} {ten}: {ra} (mong {mong})")

    def do(m, sk=(), nhat=()): return tinh([m], sk, nhat)
    def nhom(m, sk=(), nhat=()): return [l["nhom"] for l in do(m, sk, nhat)["roi"]["b"]]
    def diem(m):
        return next((v for n, v in gop([do(m)]) if "[SỐ CHÍNH]" in n and "Ô trên đường" in n), None)

    print("TỰ KIỂM BỔ SUNG #24–27")
    thu("1a không đủ 6 px xác nhận", diem(vet_gia([(237, 200), (237, 205)])), "THIẾU MẪU")
    thu("1b lên đường mà không rời", diem(vet_gia([(237, 200), (237, 240)])), "0 lỗi vô cớ")
    nhay = vet_gia([(237, 200), (237, 212), (237, 225), (237, 237)], buoc_t=.04)
    z = do(nhay)
    thu("2a giữ 12, ngắt 13 px dù cách 40 ms", (round(z["T"], 3), z["px"], len(z["doan"])), (.08, 24., 2))
    thu("2b lệch ngắn", nhom(vet_gia([(237, 200), (237, 215), (234.4, 215), (237, 215), (237, 250)])), ["nho"])
    thu("2b lệch nông", nhom(vet_gia([(237, 200), (237, 215), (233, 215), (233, 230), (237, 230), (237, 260)])), ["nho"])

    def doc_gia(bom=(), mon=(), may=False):
        def nguoi(x, minh):
            n = dict(minh=minh, song=1, x=x, y=220, x2=x, y2=220)
            return [n.get(k, 0) for k in TRUONG]
        def ng(x): return [nguoi(x, True)] + ([nguoi(220, False)] if may else [])
        ds = [dict(t=1., gio=.1, man=4, xong=0, nguoi=ng(232), luoi="2"*20 + "0"*175, bong=[], tia=[], do=mon)]
        for i, x in enumerate([232, 232, 241, 250, 260, 250, 241, 232]):
            ds.append(dict(t=2. + i * .02, gio=1. + i * .02, nguoi=ng(x), luoi="0"*195,
                           bong=bom if i else [], do=[] if i else mon))
        with tempfile.TemporaryDirectory() as h:
            f = Path(h) / "vet_doc_sua.jsonl.gz"
            with gzip.open(f, "wt") as g: g.writelines(json.dumps(d) + "\n" for d in ds)
            return doc(f)

    def chan(chu):
        m = doc_gia(bom=[[7, 5, 5, 0, 0, 7, chu]])[0][0]
        return [80 in p.bom for p in (m[1], m[-1])]
    thu("2c bom máy và bom mình, quay lại sau khi rời", (chan(0), chan(1)), ([True, True], [False, True]))
    p = vet_gia([(237, 220)], bom=[(5, 5)])[0]
    thu("2d ô P có bom, ô kề trống", [co_duong(p, k, 5, 5) for k in "xy"], [False, False])
    doc_ = [(237, 180), (237, 218), (220, 218), (220, 300), (237, 300), (237, 400)]
    thu("2e ô bên trống nhưng đường cụt", nhom(vet_gia(doc_, chan=[(6, 6), (4, 7), (4, 4)])), ["cut"])
    ngang = [(120, 228.5), (180, 228.5), (180, 220), (260, 220), (260, 228.5), (300, 228.5)]
    thu("2f N → O → N tiến 80 ngang, 0 dọc", [nhom(vet_gia(ngang, chan=c)) for c in
        ([(5, 4), (5, 6)], [(5, 6), (6, 4), (3, 4)])], [["i"], ["cut"]])
    def goc(moc): return vet_gia(moc, chan=[(6, 6)])
    def tren(y): return vet_gia([(120, y), (220, y), (220, 200), (237, 200), (237, 270)], chan=[(6, 4)])
    thu("2g nối hàng trên 9,5 và 9,6 px", [nhom(tren(y)) for y in (186.5, 186.4)], [["iv"], ["v"]])
    thu("2g đổi vạch cùng trục", nhom(goc([(237, 180), (237, 220), (203, 220), (203, 290)])), ["vi"])
    thu("2g thiếu hai ô", nhom(vet_gia([(237, 180), (237, 220), (195, 220), (195, 228.5), (100, 228.5)],
                                        chan=[(5, 6), (6, 6)])), ["vi"])
    def mot_goc(x=220, y=220):
        return goc([(237, 180), (237, y), (x, y), (x, 228.5), (120, 228.5)])
    m = [p._replace(bom=frozenset({95})) if p.x >= 232 else p for p in mot_goc()]
    thu("2g ô kề Q bị chặn lúc rời, mở trước khi lên lại", nhom(m), ["vi"])
    thu("2g sai điểm rời hoặc lên lại", [nhom(mot_goc(y=215)), nhom(mot_goc(x=226))], [["vi"], ["vi"]])
    thu("2g sai chiều đến G", nhom(goc([(237, 233), (237, 220), (220, 220), (220, 228.5), (120, 228.5)])), ["vi"])
    vong = goc([(237, 180), (237, 220), (220, 220), (220, 210), (220, 228.5), (120, 228.5)])
    xa = goc([(237, 180), (237, 220), (180, 220), (180, 228.5), (120, 228.5)])
    thu("2g quá 40 px, phân biệt có và không có Q chung", [nhom(vong), nhom(xa)], [["v"], ["vi"]])

    def hai_goc(x):
        # Đi qua G đủ ở cột 6 rồi về cùng mã N. Nếu chỉ tới x=230 thì chưa qua.
        m = goc([(237, 180), (237, 220), (220, 220), (220, 228.5), (210, 228.5),
                 (x, 228.5), (220, 228.5), (220, 220), (203, 220), (203, 160)])
        sau = vet_gia([(220, 220)], chan=[(4, 6)])[0].luoi
        i = next(i for i, p in enumerate(m) if p.x <= 211)
        return m[:i] + [p._replace(luoi=sau) for p in m[i:]]
    thu("2h cùng mã, xét G thật khi quay lại", [nhom(hai_goc(x)) for x in (230, 260)], [["iv", "v"], ["iv", "iv"]])
    m = vet_gia([(237, 180), (237, 220), (220, 220), (220, 228.5), (180, 228.5),
                 (180, 220), (163, 220), (163, 160)], chan=[(6, 6), (3, 6)])
    # Bom đổi bên tại biên. Ô có N hiện tại luôn trống, nhưng không G nào đủ bốn ô.
    m = [p._replace(bom=frozenset({94 if p.x >= 200 else 95})) if 193 < p.x < 208 else p for p in m]
    thu("2h khác mã nhưng chưa qua G đủ", nhom(m), ["iv", "v"])
    m = goc([(239, 180), (239, 220), (234, 220), (240.1, 220), (220, 220), (220, 228.5), (120, 228.5)])
    L = do(m)["roi"]["b"][0]
    thu("2i bước trên vạch khác vẫn ra khỏi Q", (L["nhom"], L["chu"]), ("v", "sang ô thứ hai"))
    thu("2j mất vệt khi chưa lên lại", nhom(vet_gia([(237, 180), (237, 220), (220, 220)])), ["mat"])
    thu("3a máy cùng đè món, thân mình đè ô bên", [len(doc_gia(mon=[[c, 5, 2, -1]], may=may)[2])
                                                  for c, may in ((5, True), (6, False))], [0, 1])
    dai = vet_gia([(80, 228.5), (130, 228.5), (130, 220), (453, 220), (453, 228.5), (520, 228.5)])
    thu("1c ô trên đường chia đúng một lần vi", diem(dai), "2.925 ô")
    t = next(p.t for p in dai if p.x >= 290)
    # Nhặt ngay giữa một khúc dài. Lúc rời còn ở cột 3, lúc nhặt đã sang cột 7.
    L = do(dai, nhat=[(t, 5 * COT + 7, 9.)])["roi"]["b"][0]
    thu("3a chỉ ghi quãng tới và rời món", (L["nhom"], round(sum(p[4] for p in L.get("phan", ())))), ("vi", 80))
    for sk in ("pro_cham", "pro_dinh_dat"):
        L = do(dai, [dict(t=t, sk=sk)])["roi"]["b"][0]
        thu("3b " + sk + " chỉ 80 px giữa khúc 340 px", (L["nhom"], round(sum(p[4] for p in L.get("phan", ())))), ("vi", 80))
    L = do(dai, [dict(t=t, sk="pro_cham"), dict(t=t, sk="pro_dinh_dat")])["roi"]["b"][0]
    khoang = sum(p[3] - p[2] for p in L.get("phan", ()))
    thu("3b hai mốc chồng nhau chỉ trừ một lần", (round(sum(p[4] for p in L.get("phan", ()))),
        round(khoang + L.get("giay_con", 0.), 6)), (80, round(L["t1"] - L["t0"], 6)))
    kip = [dict(t=t-.1, sk="pro_kip_bam"), dict(t=t+.1, sk="pro_kip_xong")]
    tat = [dict(t=9., sk="pro_kip_bam"), dict(t=13., sk="pro_kip_xong")]
    thu("3c Bóng điều khiển chỉ giao một phần và trọn khúc", [nhom(dai, sk) for sk in (kip, tat)], [["vi"], ["gi"]])
    z = do(vet_gia([(237, 220), (243, 220), (237, 220), (243, 220)], toc=100, buoc_t=.02))
    thu("3d hai lần lắc qua biên, không cộng trùng giây", (z.get("luot_quay"), round(z.get("quay", 0.), 3)), (2, .12))
    return sai


def main():
    p = argparse.ArgumentParser(); p.add_argument("--lo", nargs="*", default=["26", "27"]); p.add_argument("--tran", nargs="*"); p.add_argument("--tu-kiem", action="store_true")
    p.add_argument("--ca", type=int, default=5); p.add_argument("--nguong", action="store_true"); p.add_argument("--khong-doi-chieu", action="store_true"); a = p.parse_args()
    print("PHIÊN BẢN", PHIEN_BAN)
    if tu_kiem(): sys.exit(1)
    if a.tu_kiem: return
    lo = {"trận chọn": a.tran} if a.tran else {"lô " + l: LO[l] for l in a.lo}
    du = {n: {t: doc(bd.file_(t)) for t in ds} for n, ds in lo.items()}; kq = {n: {t: tinh(*v) for t, v in ds.items()} for n, ds in du.items()}
    print("\nBẢNG GỘP LÔ"); in_bang([(n, list(ds.values())) for n, ds in kq.items()])
    print("\nTỪNG TRẬN"); in_bang([(t, [z]) for ds in kq.values() for t, z in ds.items()])
    print("\nNHÓM VI, đường cố định (b): ghi chú và việc não lúc rời")
    for n, ds in kq.items():
        L = [l for z in ds.values() for l in z["roi"]["b"]]; V = [l for l in L if l["nhom"] == "vi"]
        print(f"  {n}: {dict(collections.Counter(l['chu'] for l in V).most_common())} · việc {dict(collections.Counter(l['viec'] for l in V).most_common(6))} · ngoài đường mức giữa {tk.median([l['px'] for l in V] or [0]):.0f} px, {tk.median([l['t1'] - l['t0'] for l in V] or [0]):.2f} s · kết thúc vì đứt vệt {sum(l['cuoi'] is None for l in V)}")
        print(f"     nhóm khác, ghi chú: {dict(collections.Counter(l['nhom'] + ' ' + l['chu'] for l in L if l['nhom'] != 'vi').most_common())}")
    if not a.khong_doi_chieu:
        print("\nĐỐI CHIẾU cách đếm cũ (luật doan.py / dòng 0 do_buoc2, tính lại trên cùng trận)")
        for n, ds in kq.items():
            Z = [doi_chieu(t, z) for t, z in ds.items()]; T = sum(z["T"] for z in Z); trung = sum((z["trung"] for z in Z), collections.Counter())
            if not T or not any(z["dai"] for z in Z) or not sum(z["co"] for z in Z):
                print(f"  {n} THIẾU MẪU")
                continue
            print(f"  {n}: {T:.0f} s · đoạn / s {sum(z['doan'] for z in Z) / T:.1f} · mức giữa {tk.median(x for z in Z for x in z['dai']):.1f} px · dòng 0 cũ {100 * sum(z['tr'] for z in Z) / sum(z['co'] for z in Z):.1f} % · bậc thang trên -> ngoài {sum(z['bac'] for z in Z)}, chúng rơi vào nhóm {dict(trung)} · lần rời nhóm vi có chứa bậc thang cũ: {sum(z['trong'] for z in Z)}")
    if a.nguong:
        print("\nĐỘ NHẠY, đường cố định (b): ngưỡng (đang trên đường, ra ngoài, về đường, xa mép dải) px -> tổng lần · vi · v · iv")
        for g in ((6, 6, 6, 3), (6, 6, 6, 0), (6, 6, 6, 5), (6, 12, 6, 3), (12, 6, 6, 3), (12, 6, 12, 3), (20, 6, 20, 3), (20, 12, 20, 5)):
            print(f"  {g}: " + " | ".join(f"{n} {sum(C.values())} · {C['vi']} · {C['v']} · {C['iv']}" for n, ds in du.items() for C in [collections.Counter(l["nhom"] for v in ds.values() for l in tinh(*v, nguong=g)["roi"]["b"])]))
    n = "lô 27" if "lô 27" in kq else list(kq)[-1]; V = [(t, l) for t, z in kq[n].items() for l in z["roi"]["b"] if l["nhom"] == "vi"]
    for n2, ds in kq.items():
        C = [(t, l) for t, z in ds.items() for l in z["roi"]["b"] if l["chu"] == "ĐƯỜNG CỤT"]
        print(f"\nCA ĐƯỜNG CỤT của {n2} (để hỏi người dùng): {len(C)} lần: " + ", ".join(f"{t} giây {l['gio0']:.2f}" for t, l in C))
        for t, l in C[:3]: in_ca(t, l, None)
    if a.ca and V:
        print(f"\n{a.ca} CA 'KHÔNG CÓ LÝ DO' bất kỳ của {n} (bốc ngẫu nhiên, hạt giống 27, đường cố định b)")
        for t, l in sorted(random.Random(27).sample(V, min(a.ca, len(V))), key=lambda v: (v[0], v[1]["t0"])): in_ca(t, l, du[n][t][1])


if __name__ == "__main__":
    main()
