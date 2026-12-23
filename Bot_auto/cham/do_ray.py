"""THƯỚC "đi theo đường nâng cao" (23/12/2026). Đã qua ba vòng soi (tai_lieu/phan_tich/20261223_thuoc_ray_soi3.md + ..._sua3.md);
Claude chính chạy lại tự kiểm + bảy trận rồi chép vào cham/ 23/12 ~16:30. Chỉ Claude chính sửa. Bản nháp gốc còn ở
do_dac/thu_nua_o/di_ray/do_ray_nhap.py cho các script cũ gọi: KHÔNG sửa tiếp ở đó. SỐ NỀN: lô 26 = 24,5 %; lô 27 = 45,3 %.
Chỉ ĐỌC bản ghi trận: không gọi não, không phát lại não.

    PY cham/do_ray.py                      bảng lô 26 + lô 27, đối chiếu bản nháp cũ, 5 ca "không lý do" của lô 27
    PY cham/do_ray.py --tu-kiem            chỉ tự kiểm bằng vệt giả (không đọc trận)
    PY cham/do_ray.py --lo 27 --ca 5 --nguong   (--nguong: bảng độ nhạy theo ngưỡng)
    PY cham/do_ray.py --tran 095952 100307      trận bất kỳ

LUẬT ĐẾM
Chỉ tính pha đánh còn tối đa 14 thùng, mình sống, không nhốt hoặc gục. P = (x, y + 4).
Tách mảng ở cặp mẫu cách hơn 0,1 s hoặc nhảy quá 12 px trên một trục. Bỏ cả giờ và px của cặp.
Bước từ 0,5 px tính theo trục đổi nhiều hơn. Chỉ đọc bản ghi, không suy lệnh từ vị trí.

SỐ CHÍNH: "% thời gian trên đường nâng cao" = trong 100 giây đánh nhau có bao nhiêu giây ở đúng trên đường (người dùng chốt 23/12 ~16:00).
   Từng cặp mẫu: P trong dải b của một đường CÓ THẬT. Hướng = trục dịch nhiều hơn trong ±40 ms, dưới 1 px là đứng. Đứng thì đường nào cũng tính,
   chạy thì phải cùng trục với đường, băng ngang qua không tính. Mẫu số là MỌI giây pha đánh, không trừ lý do nào, nên xếp nhãn sai không làm đổi số.
   Đứng yên hay lắc trên vạch vẫn 100 %: phải đọc kèm hai dòng "chặn gian". Dải đã khoá (DAI_COT, DAI_HANG): đổi dải là phải đo lại nền.
Các mục dưới là số phụ. Mục 1 và 2 chỉ để tham khảo, in cuối bảng.

1. Đổi hướng mỗi giây theo B10 là số đoạn bắt đầu chia số giây. In thêm số lần đổi sang hướng khác mỗi giây.
2. Đoạn thẳng gồm các bước cùng chiều, cùng trục, ngừng tối đa 0,06 s. Báo trung vị độ dài.
3. Đường phải có cả ô mình và ô kề đi được. Bom (mình hay máy) HIỆN RA lúc khung va vật 40 x 40 quanh (x, y) đang đè ô của nó
   thì được miễn tới khi khung rời hẳn, sau đó cứng như tường (đo 183 bản ghi, 20261223_luat_va_vat.md). Bom từng lăn / bay: luôn chặn,
   đếm riêng số mẫu có quả đó trong 3 x 3 ô quanh P.
   Chạy dọc xét độ lệch ngang tuyệt đối. Chạy ngang xét độ lệch xuống của hình so với tâm ô chứa P.
   Dải a dùng ≥15 và từ 6,2 đến dưới 16 px. Vạch b dùng 17 ± 2,5 (kéo tới tận kẻ cột) và 8,5 ± 2,3 px.
   Báo % px trên số px có đường theo trục đang chạy và trên mọi px. Dòng 0 cũ tính theo giờ.
4. Cần 6 px liên tiếp dọc đường để xác nhận đã lên hoặc về. Nhích đổi bên giữa hai vạch dọc là trung tính.
   Từ bước ra ngoài đến lúc bắt đầu chạy lại trên đường là một khúc. Rẽ ở G đủ bốn ô hở ≤12 px đếm riêng.
   Mỗi khúc còn lại chỉ mang một nhãn.
   - Lệch nhỏ nếu ngoài <6 px hoặc độ sâu <3 px (xét đủ hai mép dải). Nông mà ngoài >40 px in riêng "lệch sát kéo dài".
     Hết mảng khi chưa lên lại và thiếu lý do: hết trận ghi "het", đứt mẫu / nhốt / gục ghi "mat".
   - Kẹp / cụt xét TỪNG Ô của khúc. Mỗi lượt qua một ô có phía vào và phía ra. Đi thẳng qua ô: hợp lệ khi không phía nào nối liền
     (cho tối đa 8 px), kẹp nếu hai ô bên đều chặn, còn lại là đường cụt. Phía sau xét lúc vào ô, phía trước xét từng bước, nên
     quả bom vừa rời lại sau lưng không làm đứt đường. Rẽ ở giữa ô (vào / ra khúc thẳng) hợp lệ khi ô góc trong bị chặn và lệch
     tâm ≤8 px. Thừa quãng >8 px thì không miễn ô đó. Chỉ phần đi qua ô hợp lệ được miễn, phần còn lại xét tiếp.
   - Nhặt khi món mất không do tia, P hoặc thân đè món và không máy nào cùng đè. Cho trễ tới 0,3 s sau khúc.
   - Nhặt, chạm và Đinh chỉ tính trong 40 px vệt trước và sau mỗi mốc, đủ một ô tới và một ô về.
     Bóng điều khiển từ bấm tới xong thuộc việc cần giữa ô, cùng khoan, đẩy thùng, Lò xo, ra_kip.
     Lượt Đinh mở rồi xong mà chưa đặt quả nào: nhóm riêng "Đinh xịt", cùng cỡ cửa sổ, không cộng vào vi.
     Ưu tiên kẹp / cụt, nhặt, chạm / Đinh, việc giữa ô, Đinh xịt. Có dư thì xét tiếp phần dư.
   - Cắt đúng: hai đường khác trục cùng kề Q, đúng chiều, chỉ ô chéo chặn, P chỉ ở trong Q (ca 2, 4 thêm 9,5 px ở ô trên), qua tâm Q
     (±2,5 / ±2,3), rời -> tâm -> đường mới không vòng ngược. Quãng chuẩn 25,5 px (ca 1, 3) và 48,5 px (ca 2, 4), dung sai 4,8 px.
     Bốn nhãn in riêng: cắt đúng, cắt dài quá, cắt sang ô thứ hai, hai lần cắt liền (chưa qua G đủ bốn ô). Kèm hai cột: khung 40 đè
     ô chặn > 1 px; tia ở Q hoặc ô kề chồng thân >= 316 px². Điểm rời / gãy / lên lại in thêm mức gần đúng 4,3 / 4,6 / 5,6 px, chỉ
     để đối chiếu, không miễn. Không khớp lý do nào thì ghi vi đúng một lần.
   Ô trên đường / lần rời là (px vạch b / 40) / số lần vi. Dưới 40 px trên đường thì THIẾU MẪU (xét từng mảng, từng trận). Không có vi ghi 0 lỗi vô cớ.
   % giờ vô cớ lấy giây còn dư của vi chia giây pha đánh. Mọi phần khác in riêng giây và px, cộng lại đúng bằng giờ pha đánh.
5. Ở liền một ô >0,3 s tính cả lượt. Lắc A → B → A qua biên chung trong 0,5 s tính một lần và giây ở B.
6. Chạy lặp: số ô khác nhau mỗi 10 s; px chạy lại đúng cạnh vừa chạy trong 1 s; vòng kín (≥4 ô) lặp lại đúng bộ ô trong 10 s.
"""
import argparse, bisect, collections, gzip, hashlib, json, math, random, statistics as tk, sys, tempfile
from pathlib import Path
sys.dont_write_bytecode = True
sys.path = [p for p in sys.path if "scratchpad" not in p]
def goc_du_an(f):
    """Thư mục Bot_auto, tìm ngược từ vị trí tệp: đúng cả ở do_dac/thu_nua_o/di_ray/ lẫn khi chép sang cham/."""
    for p in Path(f).resolve().parents:
        if (p / "cham" / "bang_diem.py").is_file(): return p
    raise SystemExit(f"không thấy cham/bang_diem.py ở thư mục nào phía trên {f}")


R = goc_du_an(__file__)
sys.path.insert(0, str(R / "cham"))
import bang_diem as bd
import do_buoc2 as d2

PHIEN_BAN = "ray-20261224-sua4"      # sua4 (24/12): mep dai cong / tru 0,01 cho sai so so thuc (soi lo 28 #87: than dung dung mep 6,2 px tinh ra 6,1999999 nen bi coi la ngoai; lo 28 mat oan 3,7 s). Dinh nghia dai KHONG doi.
LO = {"26": "040054 040409 040723 041037".split(), "27": "095952 100307 100621".split()}
COT, HANG, CON_THUNG = 15, 13, 14
HO, DUNG, NHUC = .10, .06, .5          # s hở là đứt vệt; s dừng là hết đoạn thẳng; px nhỏ hơn coi như đứng
SAU = 3.                               # px ngoài mép dải, dưới mức này ghi lệch nhỏ
LEN, NGOAI, VE = 6., 6., 6.            # px: đã "đang trên đường"; đã "ra ngoài"; đã "về đường"
MOT_O = 40.                            # px: một ô (cửa sổ quanh mốc việc, số ô trên đường)
KEO_DAI = 40.                          # px ngoài dải: lệch nông mà dài hơn mức này in riêng "lệch sát kéo dài"
DU_MAU = 40.                           # px trên đường tối thiểu để chấm một mảng / một trận (số chính tính theo ô); bớt NHUC vì nhích cuối dưới NHUC chưa được cộng
THUA = 8.                              # px được dư khi đi qua một ô: có đường nối liền, thừa quãng, lệch tâm lúc rẽ
CHUAN = {True: 25.5, False: 48.5}      # px chuẩn của một lần cắt: ca 1, 3 (ô chéo ở dưới) | ca 2, 4 (ô chéo ở trên), đổi hướng ở đúng (cx, cy)
DS_VACH, DS_RE, DS_CUOI = (2.5, 2.3), (4.3, 4.6), 5.6       # px (x, y): đang trên vạch | đối chiếu hai lần rẽ đầu | đối chiếu rẽ cuối theo y
DU_CAT = DS_VACH[0] + DS_VACH[1]       # px một lần cắt được dài hơn chuẩn: mỗi trục một dung sai vạch
HO_G = 12.                            # px hở được phép khi rẽ ở giao điểm đủ 4 ô (B10)
# DẢI ĐƯỜNG ĐÃ KHOÁ (Claude chính, 23/12/2026 16:25). Đổi dải = đổi thước: phải đổi PHIEN_BAN và đo lại mọi số nền.
# Dọc: |lệch ngang| so với giữa cột = vạch 17 ± 2,5, kéo tới tận kẻ cột (20; + 0,01 cho sai số số thực). Hai vạch hai bên kẻ cách nhau 6 px,
# mỗi dải chỉ ± 2,5 thì hở 1 px ngay trên kẻ. Mỗi điểm chỉ thuộc một ô nên hai dải chạm nhau mà không chồng. Ngang: lệch xuống 8,5 ± 2,3.
SAI = 0.01                                                      # sai so so thuc o mep dai: mep nao cung tinh la TRONG dai
DAI_COT, DAI_HANG = (14.5 - SAI, 20. + SAI), (6.2 - SAI, 10.8 + SAI)
TEN_DAI = f"dọc {DAI_COT[0]:.1f}–{DAI_COT[1]:.0f} px từ giữa cột, ngang {DAI_HANG[0]:.1f}–{DAI_HANG[1]:.1f} px dưới giữa hàng".replace(".", ",")
KIEU = {"a": dict(cot=(15. - SAI, 20. + SAI), hang=(6.2 - SAI, 16.)), "b": dict(cot=DAI_COT, hang=DAI_HANG)}      # a = dải thước cũ, chỉ để đối chiếu
NHIN, DUNG_YEN = .04, 1.               # số chính: hướng đi = trục dịch nhiều hơn trong ± NHIN giây; dịch dưới DUNG_YEN px là đang đứng
NHOM = {"i": "hai bên bị chặn", "cut": "đường cụt", "ii": "nhặt món", "iii": "chạm máy nhốt / Đinh (có sự kiện)",
        "xit": "Đinh xịt (mở rồi bỏ, chưa đặt)", "gi": "việc cần giữa ô", "iv": "cắt ĐÚNG một ô", "v": "cắt không đúng",
        "nho": "lệch nhỏ", "het": "hết trận khi còn ở ngoài", "mat": "mất vệt (đứt mẫu / nhốt / gục)", "vi": "KHÔNG CÓ LÝ DO"}
CHAN = "chân vào / ra ô kẹp, cụt"
LOI_CAT = ("dài quá", "sang ô thứ hai", "hai lần cắt liền")
# Các phần chia hết giờ pha đánh. Khoá = nhóm, riêng nho / gi / v tách thêm theo ghi chú (xem ten_phan).
PHAN = ["trên đường", "rẽ ở giao điểm đủ ô, hở <= 12 px", "trước lần lên đường đầu", "lệch nhỏ ngắn", "lệch sát mép", "lệch sát kéo dài",
        "hai bên bị chặn", "đường cụt", CHAN, "nhặt món", "chạm / Đinh", "việc cần giữa ô", "Bóng điều khiển", "Đinh xịt", "cắt đúng",
        *("cắt: " + s for s in LOI_CAT), "hết trận khi còn ở ngoài", "mất vệt khi còn ở ngoài", "không có lý do"]
DUOC_ROI = ("hai bên bị chặn", "đường cụt", CHAN, "cắt đúng", "nhặt món", "chạm / Đinh")      # các phần người dùng cho phép rời đường
VIEC3, VIEC_G = ("cham", "dinh"), ("khoan", "day", "nhay", "ra_kip")
Mau = collections.namedtuple("Mau", "t gio x y thung luoi bom tia mien lan", defaults=(frozenset(),))      # bom = ô có bom CHẶN; mien = ô có bom được miễn; lan = ô có bom từng lăn / bay (nằm trong bom)
Buoc = collections.namedtuple("Buoc", "a b truc dau px lien")        # lien = nối liền với bước trước (không đứt vệt)
QuangViec = collections.namedtuple("QuangViec", "mon moc gio px")


# ---------- đọc bản ghi
class MangMau(list):
    """Một mảng mẫu liền nhau, kèm lý do hết mảng."""
    het = ""


def o_khung(x, y):
    """các ô (c, r) mà khung va vật 40 x 40 quanh (x, y) đang đè; đè dưới 0,05 px là đã rời (như va_do.py)"""
    return {(c, r) for c in {int((x - 19.95) // 40), int((x + 19.95) // 40)} for r in {int((y - 19.95) // 40), int((y + 19.95) // 40)}}


def de_chan(p):
    """px (cạnh ngắn) khung 40 đang lấn vào ô chặn nào sâu nhất. Bom được miễn không tính."""
    return max((min(40 - abs(p.x - c * 40 - 20), 40 - abs(p.y - r * 40 - 20)) for c, r in o_khung(p.x, p.y) if not di(p, c, r)), default=0.)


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
    tia_, tho, mien, bom_cu, da_lan = frozenset(), None, {}, None, set()
    def dut(vi="đứt mẫu"):
        nonlocal cu
        for phan in dut_mang(cu):
            mang.append(MangMau(phan))
            mang[-1].het = vi if phan[-1] is cu[-1] else "đứt mẫu"
        cu = []
    for s, d in bd.mau(f, hashlib.sha256()):
        if "sk" in d: sk.append(d); continue
        if "phim" in d: continue
        for k, raw in d.get("tho_tia", {}).items(): nt[tuple(map(int, k.split(",")))] = bytes.fromhex(raw)[0x31]
        if s.get("man") != 4 or s.get("xong"): dut("hết trận"); continue
        if not s.get("nguoi") or not s.get("luoi"): dut(); continue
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
        de = {r * COT + c for c, r in o_khung(m["x"], m["y"]) if 0 <= c < COT and 0 <= r < HANG} if m else set()
        # Luật va vật đo 23/12: miễn cho quả HIỆN RA lúc khung 40 đang đè ô nó (mình hay máy), tới khi khung rời hẳn. Khoá theo ID lẫn ô.
        # Quả từng đổi ô (lăn) hoặc đang bay: chưa biết luật, coi như chặn. Mẫu đầu: vật nằm sẵn không bao giờ bị khung đè nên cũng tính là vừa hiện.
        vi_tri = {i: b[2] * COT + b[1] for i, b in bong.items()}
        da_lan |= {i for i, o in vi_tri.items() if bong[i][4] or bom_cu is not None and bom_cu.get(i, o) != o}
        mien = {i: o for i, o in vi_tri.items() if o in de and i not in da_lan and (mien.get(i) == o or bom_cu is None or i not in bom_cu)}
        bom_cu = vi_tri
        bom_ = frozenset(o for i, o in vi_tri.items() if i not in mien)
        if m is None or not m["song"] or m["guc"] or m["nhot"]: dut("nhốt / gục"); continue
        if not da_thung or thung > CON_THUNG: dut(); continue
        if cu and s["t"] <= cu[-1].t: continue
        cu.append(Mau(s["t"], s["gio"], m["x"], m["y"], thung, s["luoi"], bom_, tia_, frozenset(mien.values()), frozenset(o for i, o in vi_tri.items() if i in da_lan)))
    dut("hết trận")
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
    K = KIEU[k]; c, r, lx, ly = d2.vi_tri(p.x, p.y); (h0, h1), (v, w) = K["hang"], K["cot"]; ra = [99.]
    if not di(p, c, r): return 99.
    if di(p, c - 1, r): ra.append(max(v + lx, -lx - w, 0.))        # đủ hai mép: sát kẻ cột hơn dải cũng là ngoài dải
    if di(p, c + 1, r): ra.append(max(v - lx, lx - w, 0.))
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
        L["nho"] = "ngắn" if L["px"] < NGOAI_ else "" if L["sau"] >= SAU_ else "sát kéo dài" if L["px"] > KEO_DAI else "sát mép"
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
                if da_len is not None and da_len[k] is None: da_len[k] = cho[2].t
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
    """Mốc thật của chạm / Đinh. Tách Bóng điều khiển và lượt Đinh xịt (mở -> xong mà chưa đặt quả nào) khỏi các lý do được miễn."""
    viec, ba, kip, xit = [], [], [], []
    mo = luot = None                                    # luot = [giờ mở, đã đặt Đinh chưa] của lượt đang chạy
    for e in sk:
        t, n = e["t"], e["sk"]
        if n == "qd": viec.append((t, e.get("viec")))
        elif n == "pro_cham": ba.append(t)
        elif n == "pro_dinh_dat" or (n == "pro_mon" and e.get("kieu") == "dinh"):
            ba.append(t)
            if luot: luot[1] = True
        elif n == "pro_luot_mo":
            if luot: (ba if luot[1] else xit).append(luot[0])
            luot = [t, False]
        elif n == "pro_luot_xong":
            (ba if e.get("kq") == "an" or luot and luot[1] else xit).extend([luot[0], t] if luot else [t])
            luot = None
        elif n == "pro_kip_bam": mo = t
        elif n == "pro_kip_xong" and mo is not None:
            kip.append((mo, t))
            mo = None
    if luot: (ba if luot[1] else xit).append(luot[0])
    return viec, sorted(ba), kip, xit


def viec_luc(viec, t):
    i = bisect.bisect_right([v[0] for v in viec], t) - 1
    return viec[i][1] if i >= 0 else None


def huong_ben(o, o2):
    """hướng từ ô o sang ô kề o2, hoặc None"""
    d = (o2[0] - o[0], o2[1] - o[1])
    return d if abs(d[0]) + abs(d[1]) == 1 else None


def ben_duong(e, o):
    """đường e nằm ở phía nào của ô o"""
    if e is None: return None
    if e[0] == "d": return (1, 0) if o[0] == e[1] else (-1, 0) if o[0] == e[1] + 1 else None
    return (0, 1) if o[1] == e[2] else (0, -1) if o[1] == e[2] + 1 else None


def px_vet(V): return sum(abs(b.x - a.x) + abs(b.y - a.y) for a, b in zip(V, V[1:]))


def luot_o(L):
    """Chia vệt khúc rời thành từng lượt P ở trong một ô: dict(o, a, b = chỉ số mẫu trong vet, vao, ra = phía vào / ra).
    Đầu và cuối khúc: phía là chỗ đường vừa rời / vừa lên. Vào và ra cùng một phía mà chỉ đi 9,5 px (7,5 + 2: từ đường dưới tới biên ô dưới) + THUA thì gộp vào ô kề."""
    V, ds = L["vet"], []
    for i, p in enumerate(V):
        o = d2.vi_tri(p.x, p.y)[:2]
        if ds and ds[-1]["o"] == o: ds[-1]["b"] = i
        else: ds.append(dict(o=o, a=i, b=i))
    for i, v in enumerate(ds):
        v["vao"] = huong_ben(v["o"], ds[i-1]["o"]) if i else ben_duong(L["dau"], v["o"])
        v["ra"] = huong_ben(v["o"], ds[i+1]["o"]) if i + 1 < len(ds) else ben_duong(L["cuoi"], v["o"])
    i = 0
    while i < len(ds):
        v = ds[i]
        if len(ds) > 1 and v["vao"] is not None and v["vao"] == v["ra"] and px_vet(V[max(v["a"] - 1, 0):v["b"] + 2]) <= 9.5 + THUA + 6:      # + 6: hai bước nối sang ô bên, mỗi bước ~3 px
            if i == 0: ds[1]["a"] = v["a"]; ds.pop(0)
            elif i == len(ds) - 1: ds[-2]["b"] = v["b"]; ds.pop()
            else: ds[i-1].update(b=ds[i+1]["b"], ra=ds[i+1]["ra"]); del ds[i:i+2]
            i = max(i - 1, 0)
        else: i += 1
    return ds


def xet_o(L, v):
    """Lượt qua ô này có buộc phải đi giữa ô không: "i" kẹp, "cut" đường cụt, "goc" rẽ ở giữa ô vì ô góc trong bị chặn, None = không."""
    vao, ra = v["vao"], v["ra"]
    if vao is None or ra is None or vao == ra: return None
    (c, r), V = v["o"], L["vet"][v["a"]:v["b"] + 1]
    cx, cy, p, q = 40 * c + 20, 40 * r + 20, V[0], V[-1]
    if px_vet(V) - sum(abs(a.x - cx) + abs(a.y - cy) for a in (p, q)) > THUA: return None      # đi vòng / lắc, không phải đi qua
    if ra != (-vao[0], -vao[1]):
        # Rẽ ở giữa ô. Lệch tâm lúc rời đường (theo hướng đi tiếp) và lúc lên lại (theo hướng đã tới) không quá THUA.
        dau, cuoi = v["a"] == 0, v["b"] == len(L["vet"]) - 1
        lech = max(abs((p.x - cx) * ra[0] + (p.y - cy) * ra[1]) if dau else 0., abs((q.x - cx) * vao[0] + (q.y - cy) * vao[1]) if cuoi else 0.)
        return "goc" if lech <= THUA and not di(p, c + vao[0] + ra[0], r + vao[1] + ra[1]) else None
    # Đi thẳng. Phía s nối liền = ô bên và ô bên của ô vừa qua (lúc VÀO ô) và ô bên của ô kế (lúc đang đi) đều trống.
    n = (abs(ra[1]), abs(ra[0]))                        # đơn vị vuông góc
    thong = kep = tong = 0.
    sau = {s: di(p, c + s * n[0] + vao[0], r + s * n[1] + vao[1]) for s in (-1, 1)}
    for a, b in zip(V, V[1:]):
        px = abs(b.x - a.x) if ra[0] else abs(b.y - a.y)
        ben = {s: di(b, c + s * n[0], r + s * n[1]) for s in (-1, 1)}
        tong += px
        kep += px * (not any(ben.values()))
        thong += px * any(ben[s] and sau[s] and di(b, c + s * n[0] + ra[0], r + s * n[1] + ra[1]) for s in (-1, 1))
    if thong > THUA: return None
    return "i" if kep * 2 >= tong else "cut"


def di_thang(L):
    """Từng phần của khúc rời đi thẳng qua ô kẹp / cụt -> [(từ giờ, tới giờ, nhóm, ghi chú)]. Chân vào / ra (rẽ giữa ô kề đó) cùng nhóm, ghi chú riêng."""
    ds = L["luot"] = luot_o(L)
    ma = L["ma_luot"] = [xet_o(L, v) for v in ds]
    ra, i, V = [], 0, L["vet"]
    thang = lambda j: 0 <= j < len(ma) and ma[j] in ("i", "cut")
    nhan = [m if m in ("i", "cut") else next((ma[j] for j in (k - 1, k + 1) if thang(j)), None) if m == "goc" else None for k, m in enumerate(ma)]
    while i < len(ds):
        j = i
        while j < len(ds) and nhan[j]: j += 1
        tien = 0.
        for v, m in zip(ds[i:j], ma[i:j]):
            if m in ("i", "cut"): tien += abs(V[v["b"]].x - V[v["a"]].x) if v["ra"][0] else abs(V[v["b"]].y - V[v["a"]].y)
        if tien >= 20:
            for k in range(i, j):
                ra.append((V[ds[k]["a"]].t, V[ds[k+1]["a"]].t if k + 1 < len(ds) else V[-1].t, nhan[k], CHAN if ma[k] == "goc" else "kẹp" if nhan[k] == "i" else "ĐƯỜNG CỤT"))
        i = max(j, i + 1)
    return ra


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


def goc_thieu(L):
    """Khúc rẽ hai đường khác trục chung ô Q, đúng chiều, đúng một ô chéo bị chặn lúc rời -> (Q, ô chéo) hoặc None."""
    g = goc_chung(L)
    if not g: return None
    q, cheo = g
    (c, r), (j, h) = g
    p = L["p"]
    if di(p, *cheo) or not all(di(p, *o) for o in (q, (j, r), (c, h))): return None
    s = j - c
    huong = (h - r, -s) if L["truc"] == "y" else (s, r - h)
    return g if (L["huong"], L["ve"]) == huong else None


def gan_tam(V, cx, cy):
    """điểm trên vệt (nối thẳng các mẫu) gần tâm nhất -> (lệch x, lệch y, chỉ số mẫu ngay sau)"""
    ra = (99., 99., 0)
    for i, (a, b) in enumerate(zip(V, V[1:]), 1):
        n = max(int((abs(b.x - a.x) + abs(b.y - a.y)) * 4), 1)
        for k in range(n + 1):
            x, y = abs(a.x + (b.x - a.x) * k / n - cx), abs(a.y + (b.y - a.y) * k / n - cy)
            if max(x / DS_VACH[0], y / DS_VACH[1]) < max(ra[0] / DS_VACH[0], ra[1] / DS_VACH[1]): ra = (x, y, i)
    return ra


def so_cat(L):
    """Số đo của một khúc cắt góc thiếu ô, so với bảng cắt theo luật va vật đo được: đổi hướng ở ĐÚNG tâm Q cho cả bốn ca."""
    g = goc_thieu(L)
    if not g: return None
    (c, r), (j, h) = g
    V, cx, cy, s, duoi, doc = L["vet"], 40 * c + 20, 40 * r + 20, j - c, h > r, L["truc"] == "y"
    d, n = (cx + 17 * s, cy), (cx, cy + (8.5 if duoi else -31.5))
    dau, cuoi = (d, n) if doc else (n, d)
    gx, gy, i = gan_tam(V, cx, cy)
    # Vòng ngược: px đi ngược hướng của từng đoạn (đoạn 1 tới tâm, đoạn 2 từ tâm ra đường mới).
    h1 = (-s, 0) if doc else (0, -1 if duoi else 1)
    h2 = (0, 1 if duoi else -1) if doc else (s, 0)
    nguoc = 0.
    for k, (a, b) in enumerate(zip(V, V[1:]), 1):
        hx, hy = h1 if k <= i else h2
        nguoc += max(-((b.x - a.x) * hx + (b.y - a.y) * hy), 0.)
    lech = dict(roi=(abs(L["ra_n"].x - dau[0]), abs(L["ra_n"].y - dau[1])), gay=(gx, gy), len=(abs(L["den"].x - cuoi[0]), abs(L["den"].y - cuoi[1])))
    trong = lambda e, ds: e[0] <= ds[0] and e[1] <= ds[1]
    ke_q = {(c, r), (c + 1, r), (c - 1, r), (c, r + 1), (c, r - 1)}
    x0, y0 = 40 * c, 40 * r - (0 if duoi else 9.5)
    vuot = max(max(x0 - p.x, p.x - (40 * c + 40), y0 - p.y - 4, p.y + 4 - (40 * r + 40), 0.) for p in V)
    return dict(vuot=vuot, ca=(1 if duoi else 2) if doc else 3 if duoi else 4, q=(c, r), dai=px_vet(V), chuan=CHUAN[duoi], nguoc=nguoc, lech=lech,
                chat={k: trong(e, DS_VACH) for k, e in lech.items()}, gan={k: trong(e, DS_RE if k != "len" else (DS_RE[0], DS_CUOI)) for k, e in lech.items()},
                de=max(map(de_chan, V)), tia=max(bd.dien_tich(p.x, p.y, {o for o in p.tia if (o % COT, o // COT) in ke_q}) for p in V))


def cat_o(L):
    """Xếp khúc cắt theo hình. None = không phải một lần cắt (thiếu chứng cứ góc, hoặc không qua tâm Q). Không suy ra bấm đúng hay sai."""
    z = L["cat"]
    if not z: return None
    if not trong_q(L, z["q"], z["ca"] in (2, 4)): return "v", "sang ô thứ hai"
    if not z["chat"]["gay"]: return None
    if z["dai"] > z["chuan"] + DU_CAT or z["nguoc"] > DS_VACH[0]: return "v", "dài quá"
    return "iv", f"ca {z['ca']}"


def noi_suy(x, xs, ys):
    """Hai dãy không giảm. Trả giá trị ở mép khi x ngoài dãy."""
    i = bisect.bisect_left(xs, x)
    if i == 0: return ys[0]
    if i == len(xs): return ys[-1]
    return ys[i-1] + (ys[i] - ys[i-1]) * (x - xs[i-1]) / (xs[i] - xs[i-1])


def quang_viec(m, buoc_di, M, nhat):
    """Đổi cửa sổ ±40 px thành khoảng giờ trên đúng mảng. Tính cả quãng đi rồi quay lại."""
    viec, ba, kip, xit = M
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
    moc.extend((*gan(luc), "xit", "Đinh xịt") for luc in xit if t[0] <= luc <= t[-1])
    return QuangViec(mon, moc, t, s)


def chia_quang(L, viec):
    """Trừ hợp các khoảng có bằng chứng. Giữ một lần rời kể cả khi còn dư ở cả hai đầu."""
    mon, moc, t, s = viec
    a, b = L["t0"], L["t1"]
    ds = di_thang(L)
    # Xét ô và thân tại giờ mất món trong doc. Chỉ lấy phần từ khi món đã có trên sàn.
    ds.extend((max(x, tu), y, "ii", f"món ô {o % COT},{o // COT}") for (x, y), luc, o, tu in mon if a <= luc <= b + .3)
    ds.extend(moc)
    ds = [(max(x, a), min(y, b), n, chu) for x, y, n, chu in ds if x < b and a < y and x < y]
    bien = sorted({a, b} | {v for d in ds for v in d[:2]})
    con = px = 0.
    for u, v in zip(bien, bien[1:]):
        ly_do = next(((n, chu) for x, y, n, chu in ds if x <= u and v <= y), None)
        q = noi_suy(v, t, s) - noi_suy(u, t, s)
        if ly_do: L["phan"].append((*ly_do, u, v, q))
        else: con += v - u; px += q
    L["giay_con"], L["px_con"] = con, px
    if not con and L["phan"]:
        # Đủ cả khúc: ghi theo lý do yếu nhất phải dùng tới, để không giấu Đinh xịt / việc giữa ô vào nhóm khác.
        return next(p[:2] for n in ("xit", "gi", "ii", "iii", "i", "cut") for p in L["phan"] if p[0] == n and p[1] != CHAN)


def xep(L, viec):
    """Đúng một nhóm cho mỗi lần. Phần dư không được hưởng lý do ở phần khác."""
    a, b = L["t0"], L["t1"]
    L["phan"], L["giay_con"], L["px_con"] = [], b - a, noi_suy(b, viec.gio, viec.px) - noi_suy(a, viec.gio, viec.px)
    L["cat"] = so_cat(L)
    if L["nho"]: return "nho", L["nho"]
    cat = cat_o(L)
    if cat and cat[0] == "iv": return cat
    ly_do = chia_quang(L, viec)
    if ly_do: return ly_do
    if L["cuoi"] is None: return ("het", L["het"]) if L["het"] == "hết trận" else ("mat", L["het"] or "chưa lên lại khi hết vệt")
    if cat: return cat
    if len(L["ma_luot"]) > 1 and set(L["ma_luot"]) == {"goc"}: return "v", LOI_CAT[2]
    if L["cuoi"] == L["dau"]: return "vi", "vào lại đúng đoạn cũ"
    return "vi", "cắt góc giao điểm đủ ô" if re_du_o(L) and L["px"] <= MOT_O else "góc thiếu ô, không qua tâm" if L["cat"] else "bỏ đường đi giữa ô"


def ten_phan(nhom, chu):
    """nhóm + ghi chú -> tên phần trong PHAN"""
    if nhom == "nho": return {"ngắn": "lệch nhỏ ngắn", "sát mép": "lệch sát mép", "sát kéo dài": "lệch sát kéo dài"}[chu]
    if nhom == "v": return "cắt: " + chu
    if chu == CHAN or nhom == "gi" and chu == "Bóng điều khiển": return chu
    return {"i": "hai bên bị chặn", "cut": "đường cụt", "ii": "nhặt món", "iii": "chạm / Đinh", "gi": "việc cần giữa ô", "xit": "Đinh xịt", "iv": "cắt đúng",
            "het": "hết trận khi còn ở ngoài", "mat": "mất vệt khi còn ở ngoài", "vi": "không có lý do"}[nhom]


def cong_phan(D, m, viec, len_dau, roi, nong):
    """Chia HẾT giờ và px của một mảng vào các phần. Đi lần lượt theo giờ, không lấy hiệu, để tổng tự kiểm được."""
    def them(ten, u, v):
        z = D.setdefault(ten, [0., 0.])
        z[0] += v - u
        z[1] += noi_suy(v, viec.gio, viec.px) - noi_suy(u, viec.gio, viec.px)
    if len_dau is None: them("trước lần lên đường đầu", m[0].t, m[-1].t); return
    them("trước lần lên đường đầu", m[0].t, len_dau)
    t = len_dau
    for L in sorted(roi + nong, key=lambda L: L["t0"]):
        them("trên đường", t, L["t0"])
        t = L["t1"]
        if "nhom" not in L: them("rẽ ở giao điểm đủ ô, hở <= 12 px", L["t0"], t); continue
        for n, chu, _, _, px in L["phan"]: z = D.setdefault(ten_phan(n, chu), [0., 0.]); z[1] += px
        for n, chu, u, v, _ in L["phan"]: D[ten_phan(n, chu)][0] += v - u
        z = D.setdefault(ten_phan(L["nhom"], L["chu"]), [0., 0.])
        if L["giay_con"] or not L["phan"]: z[0] += L["giay_con"]; z[1] += L["px_con"]
    them("trên đường", t, m[-1].t)


def vach(p, k="b"):
    """P đang nằm trong dải của đường CÓ THẬT nào -> tập trục đường ("y" dọc, "x" ngang)"""
    K = KIEU[k]; c, r, lx, ly = d2.vi_tri(p.x, p.y); ra = set()
    if not di(p, c, r): return ra
    if K["cot"][0] <= abs(lx) <= K["cot"][1] and di(p, c + (1 if lx > 0 else -1), r): ra.add("y")
    if K["hang"][0] <= ly <= K["hang"][1] and di(p, c, r + 1): ra.add("x")
    return ra


def lech_song(p, huong):
    """px từ P tới mép dải b của đường có thật gần nhất CÙNG hướng đang đi (đứng thì hướng nào cũng xét); 99 = không có đường hướng đó"""
    K = KIEU["b"]; c, r, lx, ly = d2.vi_tri(p.x, p.y); ra = [99.]
    if huong != "x" and lx and di(p, c + (1 if lx > 0 else -1), r): ra.append(max(K["cot"][0] - abs(lx), 0.))
    if huong != "y" and di(p, c, r + 1): ra.append(max(K["hang"][0] - ly, ly - K["hang"][1], 0.))
    if huong != "y" and di(p, c, r - 1): ra.append(ly + 40 - K["hang"][1])
    return min(ra)


def dem_gio(m, z):
    """SỐ CHÍNH: từng cặp mẫu, giây P ở đúng trên đường. Đứng: đường nào cũng tính. Chạy: phải cùng trục với đường, băng ngang qua không tính."""
    gio = [p.t for p in m]
    for a, b in zip(m, m[1:]):
        i, j = bisect.bisect_left(gio, a.t - NHIN), min(bisect.bisect_right(gio, a.t + NHIN), len(m) - 1)
        dx, dy = abs(m[j].x - m[i].x), abs(m[j].y - m[i].y)
        huong = "" if max(dx, dy) < DUNG_YEN else "x" if dx > dy else "y"
        v = vach(a)
        if v and (not huong or huong in v): z["gio_tren"] += b.t - a.t; continue
        d = lech_song(a, huong)
        if d < 6: z["gio_sat3" if d < 3 else "gio_sat6"] += b.t - a.t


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


def chay_lap(m, cac_buoc, z):
    """Bắt chạy lặp: ô khác nhau trong từng quãng 10 s trọn; px chạy lại đúng cạnh vừa chạy trong 1 s; vòng kín lặp lại."""
    O = [(p.t, d2.vi_tri(p.x, p.y)[:2]) for p in m]
    a = m[0].t
    while a + 10 <= m[-1].t + 1e-6:
        z["o_10s"].append(len({o for t, o in O if a <= t < a + 10}))
        a += 10
    # Cạnh = đường đang chạy (hai vạch cùng một kẻ cột là một), hoặc giữa ô thì theo cột / hàng của P. Đếm từng mốc k + 0,5 px đã cắt qua (chỗ quay đầu hay rơi đúng số nguyên).
    qua = {}
    for b in cac_buoc:
        c, r, _, _ = d2.vi_tri((b.a.x + b.b.x) / 2, (b.a.y + b.b.y) / 2)
        e = duong_cua(b, "b")
        canh = (b.truc, e[0], e[1] if b.truc == "y" else e[2]) if e else (b.truc, "o", c if b.truc == "y" else r)
        lo, hi = sorted((getattr(b.a, b.truc), getattr(b.b, b.truc)))
        for k in range(math.floor(lo + .5), math.floor(hi + .5)):
            z["lap_px"] += b.b.t - qua.get((canh, k), -9.) <= 1.
            qua[canh, k] = b.b.t
    # Vòng kín: đường đi qua các ô, gặp lại một ô thì cắt vòng ra (≥ 4 ô mới là vòng; A → B → A đếm ở quay lại).
    duong, xong = [], {}
    for t, o in O:
        if duong and duong[-1][0] == o: continue
        i = next((i for i, d in enumerate(duong) if d[0] == o), None)
        if i is None: duong.append((o, t)); continue
        if len(duong) - i >= 4:
            bo = frozenset(d[0] for d in duong[i:])
            z["vong"] += 1
            if t - xong.get(bo, -99.) <= 10.: z["vong_lap"] += 1; z["vong_giay"] += t - duong[i][1]
            xong[bo] = t
        duong[i:] = [(o, t)]


# ---------- một trận
def tinh(mang, sk, nhat, nguong=None):
    z = dict(T=0., px=0., doi=0, doan=[], tren={k: dict(x=0., y=0.) for k in KIEU}, co=dict(x=0., y=0.),
             tong=dict(x=0., y=0.), roi={k: [] for k in KIEU}, dung=0., luot_dung=0, quay=0., luot_quay=0,
             da_len=dict.fromkeys(KIEU, False), nong={k: [] for k in KIEU}, phan={k: {} for k in KIEU}, mang=[],
             o_10s=[], lap_px=0, vong=0, vong_lap=0, vong_giay=0., mau=0, mau_lan=0, gio_tren=0., gio_sat3=0., gio_sat6=0.)
    M = moc_viec(sk)
    for day in mang:
        cac_phan = list(dut_mang(day))
        for m in cac_phan:
            het = getattr(day, "het", "") if m[-1] is day[-1] else "đứt mẫu"
            z["T"] += m[-1].t - m[0].t
            truoc = {k: sum(z["tren"][k].values()) for k in KIEU}
            px0 = z["px"]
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
            dem_gio(m, z)
            chay_lap(m, cac_buoc, z)
            for p in m:
                if p.lan:
                    c, r, _, _ = d2.vi_tri(p.x, p.y)
                    z["mau_lan"] += any(abs(o % COT - c) <= 1 and abs(o // COT - r) <= 1 for o in p.lan)
            z["mau"] += len(m)
            viec = quang_viec(m, cac_buoc, M, nhat)
            gio = [p.t for p in m]
            da_len = dict.fromkeys(KIEU)
            for k in KIEU:
                sau_cat, nong, roi = None, [], []
                for L in roi_duong(m, k, nguong, nong, cac_buoc, da_len):
                    L["viec"], L["het"] = viec_luc(M[0], L["t0"]), het
                    L["nhom"], L["chu"] = xep(L, viec)
                    if L["nhom"] in ("iv", "v"):
                        if sau_cat is not None and not qua_g(m, sau_cat, bisect.bisect_left(gio, L["t0"])):
                            L["nhom"], L["chu"] = "v", LOI_CAT[2]
                        sau_cat = bisect.bisect_left(gio, L["t1"])
                    # (px khung 40 đè ô chặn, px² tia chồng thân) của khúc ở góc thiếu ô, kể cả hai lần cắt liền trong một khúc
                    g = goc_chung(L)
                    L["an_toan"] = (L["cat"]["de"], L["cat"]["tia"]) if L["cat"] else (max(map(de_chan, L["vet"])), max(bd.dien_tich(p.x, p.y, p.tia) for p in L["vet"])) \
                        if L["nhom"] == "v" or g and not di(L["p"], *g[1]) else None
                    roi.append(L)
                cong_phan(z["phan"][k], m, viec, da_len[k], roi, nong)
                z["roi"][k] += roi
                z["nong"][k] += nong
                z["da_len"][k] |= da_len[k] is not None
            z["mang"].append(dict(gio=m[0].gio, T=m[-1].t - m[0].t, px=z["px"] - px0, tren={k: sum(z["tren"][k].values()) - truoc[k] for k in KIEU},
                                  cho={k: (m[-1].t if da_len[k] is None else da_len[k]) - m[0].t for k in KIEU}, da_len={k: da_len[k] is not None for k in KIEU}, het=het))
    return z


def du_mau(z, k):
    """Một mảng hoặc một trận có đủ px trên đường để chấm không."""
    tren = z["tren"][k]
    return (tren if isinstance(tren, float) else sum(tren.values())) >= DU_MAU - NHUC and z["da_len"][k]


def gop(ds):
    def cong(f): return sum(f(z) for z in ds)
    T = cong(lambda z: z["T"]); px = cong(lambda z: z["px"]); D = sorted(x for z in ds for x in z["doan"])
    def pt(a, b): return f"{100 * a / b:.1f} %" if b else "THIẾU MẪU"
    def pt_px(a, b): return pt(a, b) if b >= DU_MAU - NHUC else "THIẾU MẪU"
    def toc(n): return f"{n / T:.1f}" if T else "THIẾU MẪU"
    def lan(n): return f"{n} · {toc(60 * n)}"
    M = [q for z in ds for q in z["mang"]]
    S = cong(lambda z: z["dung"])
    O = sorted(x for z in ds for x in z["o_10s"])
    duoc = cong(lambda z: sum(z["phan"]["b"].get(t, (0., 0.))[0] for t in DUOC_ROI))
    ra = [("% thời gian trên đường nâng cao [SỐ CHÍNH]", pt(cong(lambda z: z["gio_tren"]), T)),
          ("   được phép rời: kẹp, cụt, cắt góc đúng, nhặt, chạm / Đinh (% giờ; KHÔNG trừ khỏi số chính)", pt(duoc, T)),
          ("   chặn gian: % giờ ở liền một ô > 0,3 s", pt(S, T)),
          ("   chặn gian: số ô khác nhau mỗi 10 giây, mức giữa", f"{tk.median(O):.1f}" if O else "THIẾU MẪU"),
          ("   chạy song song với đường, lệch ngoài dải dưới 3 px (% giờ, không tính là trên đường)", pt(cong(lambda z: z["gio_sat3"]), T)),
          ("   chạy song song với đường, lệch ngoài dải 3–6 px (% giờ, không tính là trên đường)", pt(cong(lambda z: z["gio_sat6"]), T)),
          ("Giây pha đánh (sống, không nhốt)", f"{T:.0f}"), ("   Px đi được mỗi giây", toc(px)),
          ("   Mẫu có bom từng lăn / bay trong 3 x 3 ô quanh mình", f"{cong(lambda z: z['mau_lan'])} / {cong(lambda z: z['mau'])}")]
    for k, ten in (("a", "3a. % quãng đường trên đường, dải thước cũ"), ("b", "3b. % quãng đường SÁT đường cố định")):
        ra.append((ten, pt_px(cong(lambda z: sum(z["tren"][k].values())), cong(lambda z: sum(z["co"].values())))))
        for truc, t2 in (("y", "chạy dọc"), ("x", "chạy ngang")): ra.append(("    " + t2, pt_px(cong(lambda z: z["tren"][k][truc]), cong(lambda z: z["co"][truc]))))
        ra.append(("    chia cho MỌI quãng (B10), cả chỗ không có đường", pt_px(cong(lambda z: sum(z["tren"][k].values())), px)))
    for k in ("b", "a"):
        L = [l for z in ds for l in z["roi"][k]]
        C = collections.Counter(l["nhom"] for l in L)
        V = [l for l in L if l["nhom"] == "vi"]
        tren = cong(lambda z: sum(z["tren"][k].values()))
        thieu = [z for z in ds if not du_mau(z, k)]
        du = len(thieu) < len(ds)
        duoi = f" ({len(thieu)} / {len(ds)} trận thiếu mẫu)" if du and thieu else ""
        diem = "THIẾU MẪU" if not du else (f"{tren / 40 / len(V):.3f} ô" if V else "0 lỗi vô cớ") + duoi
        ra.append((f"4{k}. Lần rời đường, mọi nhóm (lần · /phút)", lan(len(L))))
        ra.append(("    Ô trên đường / lần rời không lý do ".rstrip(), diem))
        ra.append(("    Px trên đường", f"{tren:.1f}"))
        T_thieu = sum(q["T"] for q in M if not du_mau(q, k))
        ra.append(("    Mảng thiếu mẫu (dưới 40 px trên đường): mảng / tổng · giây", f"{sum(not du_mau(q, k) for q in M)} / {len(M)} · {T_thieu:.3f}"))
        giay = sum(l["giay_con"] for l in V)
        ra.append(("    Ngoài đường không lý do (giây · % giờ pha đánh)", f"{giay:.3f} · {pt(giay, T)}" + duoi if du else "THIẾU MẪU"))
        def con(n, w): return str(sum(l["nhom"] == n and l["chu"].startswith(w) for l in L))
        for n in NHOM:
            if n != "v": ra.append((f"    {n} {NHOM[n]}", lan(C[n])))
            if n == "gi":
                ra.append(("       trong gi: Bóng điều khiển", con("gi", "Bóng điều khiển")))
                ra.append(("       có quãng Bóng điều khiển, kể cả khúc còn dư", str(sum(any(p[1] == "Bóng điều khiển" for p in l["phan"]) for l in L))))
            if n == "xit": ra.append(("       có quãng Đinh xịt, kể cả khúc còn dư", str(sum(any(p[0] == "xit" for p in l["phan"]) for l in L))))
            if n == "v": ra += [(f"    v cắt: {w}", lan(int(con("v", w)))) for w in LOI_CAT]
            if n == "nho": ra += [("       ngắn < 6 px", con("nho", "ngắn")), ("       sát mép < 3 px, dài 6–40 px", con("nho", "sát mép")), ("       sát kéo dài > 40 px", con("nho", "sát kéo"))]
        for n, w in (("vào lại đúng đoạn cũ", "vào lại"), ("cắt góc giao điểm đủ ô", "cắt góc"), ("góc thiếu một ô nhưng không qua tâm", "góc thiếu"), ("bỏ đường đi giữa ô", "bỏ đường")): ra.append((f"       trong vi: {n}", str(sum(l["chu"].startswith(w) for l in V))))
        ra.append(("       trong vi: não đang định chạm / Đinh, không có sự kiện", str(sum(l["viec"] in VIEC3 and not any(p[0] == "iii" for p in l["phan"]) for l in V))))
        ra.append(("       khúc hết vệt khi chưa lên lại, mọi nhóm", str(sum(l["cuoi"] is None for l in L))))
        ra.append(("    (không tính là rời) rẽ ở giao điểm đủ ô, hở <= 12 px", str(cong(lambda z: len(z["nong"][k])))))
        # Hai cột an toàn cho MỌI khúc ở góc thiếu một ô, nhãn nào cũng in (cắt muộn vài px có thể ra "lệch nhỏ" mà vẫn đè ô chéo).
        nhan = [("cắt đúng", lambda l: l["nhom"] == "iv")] + [("cắt " + w, lambda l, w=w: l["nhom"] == "v" and l["chu"] == w) for w in LOI_CAT]
        nhan += [("góc thiếu ô nhưng ghi lệch nhỏ", lambda l: l["nhom"] == "nho"), ("góc thiếu ô, nhãn còn lại", lambda l: l["nhom"] not in ("iv", "v", "nho"))]
        for ten, dung in nhan:
            W = [l["an_toan"] for l in L if l["an_toan"] and dung(l)]
            ra.append((f"    {ten}: khung 40 đè ô chặn > 1 px · nhiều nhất · tia chồng thân >= 316 px²", f"{sum(d > 1 for d, _ in W)} · {max((d for d, _ in W), default=0.):.1f} px · {sum(t >= 316 for _, t in W)} / {len(W)}"))
        O2 = sorted(l["cat"]["vuot"] for l in L if l["nhom"] == "v" and l["chu"] == LOI_CAT[1])
        ra.append(("    cắt sang ô thứ hai: P ra ngoài Q bao xa (giữa · nhiều nhất)", f"{tk.median(O2):.1f} · {O2[-1]:.1f} px" if O2 else "—"))
        G = [l["cat"] for l in L if l["cat"] and l["nhom"] != "nho"]
        for ten, kh in (("rời", ("roi",)), ("gãy", ("gay",)), ("lên lại", ("len",)), ("cả ba", ("roi", "gay", "len"))):
            ra.append((f"    Góc thiếu một ô, điểm {ten}: đúng vạch · gần đúng / tổng", f"{sum(all(g['chat'][h] for h in kh) for g in G)} · {sum(all(g['gan'][h] for h in kh) for g in G)} / {len(G)}"))
        # Chia hết giờ và px pha đánh. Không phần nào bị trừ ngầm.
        P = {t: [cong(lambda z: z["phan"][k].get(t, (0., 0.))[i]) for i in (0, 1)] for t in PHAN}
        for t in PHAN: ra.append((f"    PHẦN {t} (giây · px)", f"{P[t][0]:.3f} · {P[t][1]:.0f}"))
        ngoai = [sum(P[t][i] for t in PHAN[2:]) for i in (0, 1)]
        ra.append(("    TỔNG ngoài đường, mọi lý do (giây · % giờ · px)", f"{ngoai[0]:.3f} · {pt(ngoai[0], T)} · {ngoai[1]:.0f}"))
        ra.append(("    Kiểm: mọi phần cộng lại trừ giờ pha đánh, trừ tổng px", f"{abs(sum(P[t][0] for t in PHAN) - T):.3f} s · {abs(sum(P[t][1] for t in PHAN) - px):.1f} px"))
    ra.append(("5. Giây ở liền một ô > 0,3 s (tổng · % giờ · lượt)", f"{S:.1f} · {pt(S, T)} · {cong(lambda z: z['luot_dung'])}"))
    ra.append(("   Quay lại vùng hai ô trong 0,5 s (lần · giây)", f"{cong(lambda z: z['luot_quay'])} · {cong(lambda z: z['quay']):.3f}"))
    ra.append(("6. Số ô khác nhau đã qua mỗi 10 s (giữa · ít nhất · số quãng)", f"{tk.median(O):.1f} · {O[0]} · {len(O)}" if O else "THIẾU MẪU"))
    ra.append(("   Px chạy lại đúng cạnh vừa chạy trong 1 s (px · % mọi px)", f"{cong(lambda z: z['lap_px'])} · {pt_px(cong(lambda z: z['lap_px']), px)}"))
    ra.append(("   Vòng kín từ 4 ô (tổng · lặp lại trong 10 s · giây lặp)", f"{cong(lambda z: z['vong'])} · {cong(lambda z: z['vong_lap'])} · {cong(lambda z: z['vong_giay']):.1f}"))
    ra += [("CHỈ THAM KHẢO, KHÔNG DÙNG ĐỂ CHẤM", "—"), ("1. Đổi hướng mỗi giây (đoạn thẳng bắt đầu / giây)", toc(len(D))),
           ("   chỉ tính lúc hướng khác trước", toc(cong(lambda z: z["doi"]))),
           ("2. Đoạn chạy thẳng: mức giữa", f"{tk.median(D):.1f} px" if D else "THIẾU MẪU"),
           ("   % đoạn >= 1 ô (40 px)", pt(sum(x >= 40 for x in D), len(D))), ("   % quãng đường trong đoạn >= 2 ô", pt(sum(x for x in D if x >= 80), px))]
    return ra


def in_mang(kq):
    """Đủ mẫu của từng mảng, in TRƯỚC khi gộp: một mảng gần như không chạy không được thành điểm đẹp."""
    print("| Trận | Mảng từ giây | Giây | Px / giây | Giây chưa lên đường lần đầu (b · a) | Px trên đường b | % px trên đường / MỌI px (b · a) | Đủ mẫu (b · a) | Hết mảng vì |\n|---|---|---|---|---|---|---|---|---|")
    for t, z in kq:
        for q in z["mang"]:
            print(f"| {t} | {q['gio']:.2f} | {q['T']:.1f} | {q['px'] / q['T'] if q['T'] else 0:.0f} | {q['cho']['b']:.3f} · {q['cho']['a']:.3f} | {q['tren']['b']:.0f} | "
                  + " · ".join(f"{100 * q['tren'][k] / q['px']:.1f}" if q["px"] else "—" for k in "ba") + " | " + " · ".join("đủ" if du_mau(q, k) else "THIẾU" for k in "ba") + f" | {q['het'] or '—'} |")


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
    def tren(p, truc): _, _, dx, dy = d2.vi_tri(*p); return abs(dx) >= 15. - SAI if truc == "y" else 6.2 - SAI <= dy < 16.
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
    if L["cat"]:
        g = L["cat"]
        print(f"  góc thiếu một ô, ca {g['ca']}, Q {g['q'][0]},{g['q'][1]}: dài {g['dai']:.1f} px (chuẩn {g['chuan']}), vòng ngược {g['nguoc']:.1f}, ra ngoài Q {g['vuot']:.1f}, khung 40 đè ô chặn {g['de']:.1f} px, tia chồng thân {g['tia']:.0f} px²; "
              + "lệch " + " · ".join(f"{t} {g['lech'][h][0]:.1f} / {g['lech'][h][1]:.1f}" for h, t in (("roi", "rời"), ("gay", "gãy"), ("len", "lên lại"))))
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
                "5": ["vi"], "7d": ["nho"], "10b": ["mat"], "12b": ["vi"],
                # Vòng 2. 4.2, 4.4 đổi hướng ở cy - 20: luật va vật đo được đổi hướng ở đúng cy, vệt này không qua tâm Q. Ca đúng: V2a.
                "4.2": ["vi"], "4.4": ["vi"]}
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
    hong += kiem_sua2()
    hong += kiem_sua3()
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
        return next((v for n, v in gop([do(m)]) if "Ô trên đường" in n), None)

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
    thu("2c bom máy và bom mình, quay lại sau khi rời", (chan(0), chan(1)), ([False, True], [False, True]))      # vòng 2: bom máy cũng được miễn khi hiện dưới khung 40
    p = vet_gia([(237, 220)], bom=[(5, 5)])[0]
    thu("2d ô P có bom, ô kề trống", [co_duong(p, k, 5, 5) for k in "xy"], [False, False])
    doc_ = [(237, 180), (237, 218), (220, 218), (220, 300), (237, 300), (237, 400)]
    thu("2e ô bên trống nhưng đường cụt", nhom(vet_gia(doc_, chan=[(6, 6), (4, 7), (4, 4)])), ["cut"])
    ngang = [(120, 228.5), (180, 228.5), (180, 220), (260, 220), (260, 228.5), (300, 228.5)]
    thu("2f N → O → N tiến 80 ngang, 0 dọc", [nhom(vet_gia(ngang, chan=c)) for c in
        ([(5, 4), (5, 6)], [(5, 6), (6, 4), (3, 4)])], [["i"], ["cut"]])
    def goc(moc): return vet_gia(moc, chan=[(6, 6)])
    def tren(y): return vet_gia([(120, y), (220, y), (220, 200), (237, 200), (237, 270)], chan=[(6, 4)])
    thu("2g nối hàng trên 9,5 và 9,6 px", [nhom(tren(y)) for y in (186.5, 186.4)], [["vi"], ["v"]])      # vòng 2: vệt đổi hướng ở cy - 20 nên không qua tâm; bản đúng tâm ở V2h
    thu("2g đổi vạch cùng trục", nhom(goc([(237, 180), (237, 220), (203, 220), (203, 290)])), ["vi"])
    thu("2g thiếu hai ô", nhom(vet_gia([(237, 180), (237, 220), (195, 220), (195, 228.5), (100, 228.5)],
                                        chan=[(5, 6), (6, 6)])), ["vi"])
    def mot_goc(x=220, y=220):
        return goc([(237, 180), (237, y), (x, y), (x, 228.5), (120, 228.5)])
    m = [p._replace(bom=frozenset({95})) if p.x >= 232 else p for p in mot_goc()]
    thu("2g ô kề Q bị chặn lúc rời, mở trước khi lên lại", nhom(m), ["vi"])
    thu("2g sai điểm rời hoặc lên lại", [nhom(mot_goc(y=215)), nhom(mot_goc(x=226))], [["v"], ["vi"]])      # vòng 2: rời sớm 5 px là dài hơn chuẩn 5 px (cho 4,8), không suy ra bấm sai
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


def kiem_sua2():
    """Ca của vòng sửa 2. Chỉ dùng giao diện có từ 46abea9 (tinh, gop, doc, vet_gia, NHOM) để chạy ngược được trên bản đó; lỗi khi chạy tính là SAI."""
    from ghi import TRUONG
    sai = 0
    def thu(ten, f, mong):
        nonlocal sai
        try: ra = f()
        except Exception as e: ra = f"LỖI {type(e).__name__} {e}"
        ok = ra == mong
        sai += not ok
        print(f"  {'ĐÚNG' if ok else 'SAI '} {ten}: {ra} (mong {mong})")
    def do(m, sk=(), nhat=()): return tinh([m], sk, nhat)
    def khuc(m, sk=()): return do(m, sk)["roi"]["b"]
    def nhom(m, sk=()): return [l["nhom"] for l in khuc(m, sk)]
    def chu(m): return [(l["nhom"], l["chu"]) for l in khuc(m)]
    def dong(z, dau, k="4b"):
        """dòng đầu tiên của gop (từ phần 4b hoặc 4a trở đi, k rỗng = từ đầu) có tên bắt đầu bằng dau"""
        B = gop([z]); i = next(i for i, (n, _) in enumerate(B) if n.startswith(k))
        return next(v for n, v in B[i:] if n.strip().startswith(dau))
    def lat(moc, s): return [(220 + s * (x - 220), y) for x, y in moc]
    def ghi_doc(moc, bong=lambda i, p: [], cuoi=(), toc=330.):
        """vệt giả -> bản ghi giả -> doc(). bong(i, mẫu) -> danh sách bom; cuoi = các dòng ghi thêm sau cùng (nhot / xong)"""
        def ng(x, y, nhot=0): return [[{"minh": True, "x": x, "y": y, "x2": x, "y2": y, "song": 1, "nhot": nhot}.get(k, 0) for k in TRUONG]]
        P = vet_gia(moc, t0=2., toc=toc)
        L = [dict(t=1., gio=.1, man=4, xong=0, nguoi=ng(20, 20), luoi="2" * 20 + "0" * 175, bong=[], tia=[], do=[])]
        for i, p in enumerate(P): L.append(dict(t=round(p.t, 5), gio=round(p.t - .9, 3), nguoi=ng(p.x, p.y), luoi="0" * 195, bong=bong(i, p)))
        p = P[-1]
        for i, v in enumerate(cuoi, 1): L.append(dict(t=p.t + .008 * i, gio=p.t, nguoi=ng(p.x, p.y, v == "nhot"), xong=int(v == "xong")))
        with tempfile.TemporaryDirectory() as h:
            f = Path(h) / "vet_sua2.jsonl.gz"
            with gzip.open(f, "wt") as g: g.writelines(json.dumps(d) + "\n" for d in L)
            return doc(f)

    print("TỰ KIỂM BỔ SUNG vòng 2")
    # 1. Luật va vật
    qua = lambda minh, o=(5, 5): lambda i, p: [[7, *o, 0, 0, 7, minh]] if i >= 1 else []
    def chan(minh):
        m = ghi_doc([(237, 246), (237, 290)], qua(minh))[0][0]      # khung 40 còn đè hàng 5 (226 < 240), thân 32 x 15 thì không
        return [80 in p.bom for p in (m[2], m[-1])]
    thu("V1a bom mình / bom máy hiện khi chỉ khung 40 đè: miễn, rời hẳn thì cứng", lambda: [chan(1), chan(0)], [[False, True], [False, True]])
    lan = lambda i, p: [[7, 5, 8 if i < 5 else 5, 0, 0, 7, 0]]
    thu("V1b bom lăn vào dưới khung: vẫn chặn, có đếm mẫu", lambda: (lambda v: (80 in v[0][0][8].bom, tinh(*v)["mau_lan"] > 0))(ghi_doc([(237, 220), (237, 290)], lan)), (True, True))
    thu("V1c bom máy hiện dưới chân lúc rời đường, hai bên trống suốt: không phải đường cụt",
        lambda: [l["nhom"] for l in tinh(*ghi_doc([(237, 190), (237, 222), (220, 222), (220, 258), (237, 258), (237, 330)], lambda i, p: [[7, 5, 5, 0, 0, 7, 0]] if p.y > 215 else []))["roi"]["b"]], ["vi"])
    # 2. Bảng cắt theo tâm ô
    C2, C4 = [(237, 290), (237, 220), (220, 220), (220, 188.5), (120, 188.5)], [(120, 188.5), (220, 188.5), (220, 220), (237, 220), (237, 300)]
    for s in (1, -1):
        for ca, g in ((2, C2), (4, C4)): thu(f"V2a ca {ca} đổi hướng ở đúng tâm ô, ngoài đường 48,5 px{'' if s > 0 else ' (lật)'}", lambda: chu(vet_gia(lat(g, s), chan=[(5 + s, 4)])), [("iv", f"ca {ca}")])
    def c1(y=220, x=220, them=()): return vet_gia([(237, 150), (237, y), (x, y), *them, (x, 228.5), (120, 228.5)], chan=[(6, 6)])
    thu("V2b rời sớm 2,4 px mà không đè ô chéo", lambda: nhom(c1(217.6)), ["iv"])
    thu("V2c rời sớm 12 px; vòng ngược 5 px", lambda: [chu(c1(208)), chu(c1(them=[(220, 215)]))], [[("v", "dài quá")], [("v", "dài quá")]])
    thu("V2d hai lần cắt nối nhau trong cùng một khúc", lambda: chu(vet_gia([(237, 150), (237, 220), (220, 220), (220, 260), (203, 260), (203, 340)], chan=[(6, 6), (4, 5)])), [("v", "hai lần cắt liền")])
    thu("V2e cột va vật: cắt đúng và rời muộn 2 px", lambda: [dong(do(c1(y)), "cắt đúng: khung 40") for y in (220, 222)], ["0 · 0.0 px · 0 / 1", "1 · 2.0 px · 0 / 1"])
    thu("V2f cột tia: Q đang cháy", lambda: dong(do([p._replace(tia=frozenset({80})) for p in c1()]), "cắt đúng: khung 40"), "0 · 0.0 px · 1 / 1")
    thu("V2g ra khỏi Q in riêng", lambda: [dong(do(vet_gia([(120, 186.4), (220, 186.4), (220, 220), (237, 220), (237, 300)], chan=[(6, 4)])), t).split(" · ")[0] for t in ("v cắt: dài quá", "v cắt: sang ô thứ hai", "v cắt: hai lần cắt liền")], ["0", "1", "0"])
    def tren9(y): return vet_gia([(120, y), (220, y), (220, 220), (237, 220), (237, 300)], chan=[(6, 4)])
    thu("V2h nối hàng trên 9,5 và 9,6 px, đổi hướng ở tâm Q", lambda: [chu(tren9(y)) for y in (186.5, 186.4)], [[("iv", "ca 4")], [("v", "sang ô thứ hai")]])
    # 3. Dung sai đối chiếu
    thu("V3a rời sớm 4 px: không đúng vạch, gần đúng", lambda: dong(do(c1(216)), "Góc thiếu một ô, điểm rời"), "0 · 1 / 1")
    thu("V3b lệch tâm 4 px cả hai trục: gần đúng nhưng KHÔNG được miễn", lambda: (nhom(c1(216, 224)), dong(do(c1(216, 224)), "Góc thiếu một ô, điểm gãy")), (["vi"], "0 · 1 / 1"))
    # 4. Đinh xịt
    ngan = vet_gia([(237, 200), (237, 250), (220, 250), (220, 262), (237, 262), (237, 340)])
    luot = lambda dat: [dict(t=10.2, sk="pro_luot_mo")] + dat * [dict(t=10.22, sk="pro_dinh_dat")] + [dict(t=10.25, sk="pro_luot_xong", kq="an" if dat else "xit:dich_di_mat")]
    thu("V4a lượt mở rồi xịt / lượt có đặt", lambda: [nhom(ngan, luot(d)) for d in (0, 1)], [["xit"], ["iii"]])
    dai = vet_gia([(80, 228.5), (130, 228.5), (130, 220), (453, 220), (453, 228.5), (520, 228.5)])
    t = next(p.t for p in dai if p.x >= 290)
    thu("V4b lượt xịt giữa khúc dài: phần riêng, không cộng vào vô cớ", lambda: (lambda L: (L["nhom"], [p[0] for p in L["phan"]], abs(L["giay_con"] + sum(p[3] - p[2] for p in L["phan"]) - (L["t1"] - L["t0"])) < 1e-6))(
        khuc(dai, [dict(t=t, sk="pro_luot_mo"), dict(t=t + .01, sk="pro_luot_xong", kq="xit:dich_di_mat")])[0]), ("vi", ["xit", "xit", "xit"], True))
    # 5. Kẹp / cụt theo từng ô
    doc_dai = vet_gia([(237, 180), (237, 220), (220, 220), (220, 420), (237, 420), (237, 500)], chan=[(4, 7), (6, 7)])
    thu("V5a một ô kẹp giữa khúc dài: chỉ ba ô 6–8 được miễn", lambda: (lambda L: (L["nhom"], [(p[0], round(p[4] / 40)) for p in L["phan"]]))(khuc(doc_dai)[0]), ("vi", [("cut", 1), ("i", 1), ("cut", 1)]))
    thu("V5b rời đường sớm 15 px trước ô kẹp: đoạn sớm không được miễn theo ô kẹp", lambda: (lambda L: (L["nhom"], [p[1] for p in L["phan"]]))(khuc(vet_gia([(237, 210), (237, 245), (220, 245), (220, 340), (237, 340), (237, 420)], chan=[(4, 7), (6, 7)]))[0]), ("vi", ["kẹp", "chân vào / ra ô kẹp, cụt"]))
    # 6. Băng ngang giữa hai ô chặn
    thu("V6 D → O → D băng ngang 34 px, trên và dưới đều chặn", lambda: nhom(vet_gia([(203, 206), (203, 220), (237, 220), (237, 234)], chan=[(5, 4), (5, 6)])), ["i"])
    # 7. Đủ mẫu
    def ba(m): z = do(m); return [dong(z, "Ô trên đường"), dong(z, "3b.", ""), dong(z, "Ngoài đường không lý do")]
    dung = vet_gia([(237, 200), (237, 207)], dung=10.)
    thu("V7a chạy 7 px trên đường rồi đứng 10 s", lambda: ba(dung), ["THIẾU MẪU"] * 3)
    thu("V7b 220 px giữa ô rồi 7 px trên đường: thiếu mẫu, in giây chưa lên", lambda: (lambda z: (dong(z, "Ô trên đường"), .7 < z["mang"][0]["cho"]["b"] < .8, dong(z, "chia cho MỌI", "3b.")))(
        do(vet_gia([(220, 180), (220, 400), (237, 400), (237, 407)]))), ("THIẾU MẪU", True, "2.9 %"))
    thu("V7c gộp với một trận đủ mẫu thì nói rõ", lambda: next(v for n, v in gop([do(dung), do(dai)]) if "Ô trên đường" in n).endswith("(1 / 2 trận thiếu mẫu)"), True)
    # 8. Chạy lặp
    lac = vet_gia([(237, 210)] + [(237, 222), (237, 210)] * 140)
    vong = vet_gia([(237, 220)] + [(237, 308.5), (317, 308.5), (317, 228.5), (237, 228.5)] * 6, toc=180.)
    thu("V8a lắc 12 px trong một ô: số ô / 10 s, % px lặp cạnh", lambda: (lambda z: (z["o_10s"], z["lap_px"] > .95 * z["px"], z["vong_lap"]))(do(lac)), ([1], True, 0))
    thu("V8b sáu vòng vuông cạnh 80 px: số ô / 10 s, vòng lặp", lambda: (lambda z: (z["o_10s"], z["vong"], z["vong_lap"]))(do(vong)), ([8], 6, 5))
    thu("V8c chạy thẳng 10 ô: không lặp", lambda: (lambda z: (z["lap_px"], z["vong"]))(do(vet_gia([(80, 228.5), (480, 228.5)]))), (0, 0))
    # 9. Chia hết giờ và px
    sat = vet_gia([(237, 200), (237, 230), (234.3, 230), (234.3, 330), (237, 330), (237, 400)])      # lượt 3: trước đây chạy ở x = 239,7, chỗ đó nay là trên đường (S4)
    thu("V9a lệch 0,2 px ngoài mép dải, dài 100 px", lambda: (lambda z: (z["roi"]["b"][0]["chu"], z["roi"]["b"][0]["sau"] > 0, dong(z, "PHẦN lệch sát kéo dài").split(" · ")[1]))(do(sat)), ("sát kéo dài", True, "103"))
    thu("V9b hết trận / bị nhốt khi còn ở ngoài", lambda: [[l["nhom"] for l in tinh(*ghi_doc([(237, 200), (237, 250), (220, 250), (220, 290)], cuoi=[c]))["roi"]["b"]] for c in ("xong", "nhot")], [["het"], ["mat"]])
    def tong(z):
        return [abs(sum(v[0] for v in z["phan"][k].values()) - z["T"]) < 1e-6 and abs(sum(v[1] for v in z["phan"][k].values()) - z["px"]) < 1e-6 for k in KIEU]
    kip = [dict(t=t - .1, sk="pro_kip_bam"), dict(t=t + .1, sk="pro_kip_xong")]
    thu("V9c mọi phần cộng lại đúng giờ và px pha đánh, năm vệt", lambda: [all(tong(do(m, sk))) for m, sk in ((dai, kip), (doc_dai, []), (sat, []), (vong, []), (vet_gia([(220, 180), (220, 400)]), []))], [True] * 5)
    thu("V9d Bóng điều khiển in riêng giây, không cộng vào vô cớ", lambda: dong(do(dai, kip), "PHẦN Bóng điều khiển").split(" · ")[0], "0.200")
    thu("V9e trước lần lên đường đầu", lambda: dong(do(vet_gia([(220, 180), (220, 246), (237, 246), (237, 340)])), "PHẦN trước lần").split(" · ")[1], "83")
    # 11. Đường dẫn
    def goc():
        with tempfile.TemporaryDirectory() as h:
            h = Path(h).resolve(); (h / "cham").mkdir(); (h / "cham" / "bang_diem.py").touch()
            return [goc_du_an(h / p / "thuoc.py") == h for p in ("cham", "do_dac/thu_nua_o/di_ray")]
    thu("V11 tìm thư mục gốc từ cham/ và từ di_ray/", goc, [True, True])
    return sai


def kiem_sua3():
    """Ca của lượt sửa 3: số chính theo giây, lấp khe trên kẻ cột, px đè ở góc thiếu ô."""
    sai = 0
    def thu(ten, f, mong):
        nonlocal sai
        try: ra = f()
        except Exception as e: ra = f"LỖI {type(e).__name__} {e}"
        ok = ra == mong
        sai += not ok
        print(f"  {'ĐÚNG' if ok else 'SAI '} {ten}: {ra} (mong {mong})")
    def B(m): return gop([tinh([m], [], [])])
    def so(m, dau="% thời gian trên đường"): return float(next(v for n, v in B(m) if n.strip().startswith(dau)).split()[0])
    def noi(a, *ds):
        """nối các vệt, mỗi vệt bắt đầu ngay chỗ vệt trước hết"""
        P = list(a)
        for m in ds:
            d = P[-1].t - m[0].t
            P += [p._replace(t=p.t + d, gio=p.t + d) for p in m[1:]]
        return P
    v = vet_gia
    print("TỰ KIỂM BỔ SUNG lượt 3")
    thu("S1 chạy vạch rồi đứng trên vạch 10 s", lambda: so(v([(237, 100), (237, 300)], dung=10.)), 100.)
    giua = v([(237, 60), (237, 460), (220, 460)], dung=8.)
    thu("S2 chạy vạch 1,2 s rồi đứng giữa ô 8 s: khoảng 13 %, không phải khoảng 96 % như số theo px", lambda: (so(giua), so(giua, "3b.")), (13.1, 95.9))
    thu("S3 vào vạch vuông góc rồi đứng 5 s", lambda: 95 < so(noi(v([(237, 100), (237, 220), (220, 220)]), v([(220, 220), (237, 220)], dung=5.), v([(237, 220), (237, 300)]))) < 100, True)
    thu("S4 chạy dọc ngay trên kẻ cột, x = 319,7 · 320 · 320,3 · 320,5", lambda: [(so(v([(x, 60), (x, 460)])), len(tinh([v([(x, 60), (x, 460)])], [], [])["roi"]["b"])) for x in (319.7, 320, 320.3, 320.5)], [(100., 0)] * 4)
    def quet():
        """quét 0,1 px: dải dọc liền từ 14,5 px bên này tới 14,5 px bên kia kẻ cột; dải ngang chỉ ở trên kẻ hàng; sát mép sân không có đường"""
        p = v([(20, 20)])[0]
        doc_ = [x for x in (i / 10 + .05 for i in range(6000)) if "y" in vach(p._replace(x=x, y=220.))]
        ngang = [y for y in (i / 10 + .05 for i in range(5150)) if "x" in vach(p._replace(x=220., y=y))]
        kh = lambda q: sum(b - a > .15 for a, b in zip(q, q[1:])) + 1
        return (kh(doc_), kh(ngang), *(round(q, 2) for q in (doc_[0], doc_[-1], ngang[0], ngang[-1])))
    thu("S5 quét cả sân: 14 dải dọc, 12 dải ngang, không khe, mép sân không có", quet, (14, 12, 34.55, 565.45, 26.25, 470.75))
    thu("S6 chạy ngang giữa hàng qua 12 kẻ cột: băng ngang không tính", lambda: so(v([(60, 220), (540, 220)])), 0.)
    muon = lambda y: v([(237, 150), (237, y), (220, y), (220, 228.5), (120, 228.5)], chan=[(6, 6)])
    def dong(m, dau): return next(x for n, x in B(m) if n.strip().startswith(dau))
    thu("S7 cắt muộn 4,4 px ra lệch nhỏ vẫn in px đè ô chặn", lambda: dong(muon(224.4), "góc thiếu ô nhưng ghi lệch nhỏ"), "1 · 4.4 px · 0 / 1")
    thu("S8 chạy song song lệch ngoài dải 1,5 px và 4,5 px", lambda: [(so(m), so(m, "chạy song song với đường, lệch ngoài dải dưới"), so(m, "chạy song song với đường, lệch ngoài dải 3")) for m in (v([(x, 60), (x, 460)]) for x in (233, 230))], [(0., 100., 0.), (0., 0., 100.)])
    def thu_tu():
        T = [n.strip() for n, _ in B(giua)]
        i = T.index("CHỈ THAM KHẢO, KHÔNG DÙNG ĐỂ CHẤM")
        return "[SỐ CHÍNH]" in T[0], sum("[SỐ CHÍNH]" in n for n in T), [n[:2] for n in T[i + 1:] if n[0].isdigit()], any(n.startswith(("1. ", "2. ")) for n in T[:i])
    thu("S9 số chính ở dòng đầu, đổi hướng và đoạn thẳng ở cuối bảng", thu_tu, (True, 1, ["1.", "2."], False))
    # Bot ray 100307 giây 126,78: chạy trên kẻ cột tới chỗ rẽ rồi cắt đúng; trước khi lấp khe thì ra vô cớ.
    thu("S10 chạy lên ở x = 240,2 (ngay trên kẻ cột) rồi cắt đúng", lambda: [(l["nhom"], l["chu"]) for l in tinh([v([(240.2, 380), (240.2, 220), (220, 220), (220, 188.5), (120, 188.5)], chan=[(6, 4)])], [], [])["roi"]["b"]], [("iv", "ca 2")])
    return sai


def main():
    p = argparse.ArgumentParser(); p.add_argument("--lo", nargs="*", default=["26", "27"]); p.add_argument("--tran", nargs="*"); p.add_argument("--tu-kiem", action="store_true")
    p.add_argument("--ca", type=int, default=5); p.add_argument("--nguong", action="store_true"); p.add_argument("--khong-doi-chieu", action="store_true"); a = p.parse_args()
    print("PHIÊN BẢN", PHIEN_BAN, "· DẢI ĐƯỜNG (đã khoá):", TEN_DAI)
    if tu_kiem(): sys.exit(1)
    if a.tu_kiem: return
    lo = {"trận chọn": a.tran} if a.tran else {"lô " + l: LO[l] for l in a.lo}
    du = {n: {t: doc(bd.file_(t)) for t in ds} for n, ds in lo.items()}; kq = {n: {t: tinh(*v) for t, v in ds.items()} for n, ds in du.items()}
    print("\nĐỦ MẪU TỪNG MẢNG (trước khi gộp)"); in_mang([(t, z) for ds in kq.values() for t, z in ds.items()])
    print("\nBẢNG GỘP LÔ"); in_bang([(n, list(ds.values())) for n, ds in kq.items()])
    print("\nTỪNG TRẬN"); in_bang([(t, [z]) for ds in kq.values() for t, z in ds.items()])
    print("\nNHÓM VI, đường cố định (b): ghi chú và việc não lúc rời")
    for n, ds in kq.items():
        L = [l for z in ds.values() for l in z["roi"]["b"]]; V = [l for l in L if l["nhom"] == "vi"]
        print(f"  {n}: {dict(collections.Counter(l['chu'] for l in V).most_common())} · việc {dict(collections.Counter(l['viec'] for l in V).most_common(6))} · ngoài đường mức giữa {tk.median([l['px'] for l in V] or [0]):.0f} px, {tk.median([l['t1'] - l['t0'] for l in V] or [0]):.2f} s · khúc hết vệt khi chưa lên lại (mọi nhóm) {sum(l['cuoi'] is None for l in L)}")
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
