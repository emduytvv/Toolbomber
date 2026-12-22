"""chan_dung.py: nhân vật mình CÒN SỐNG hay đã GỤC, đọc từ CHÂN DUNG mình trong danh sách người chơi (HUD phải, ảnh 800x632).
Gục thì mặt chân dung khóc (nước mắt trắng ở nửa dưới mặt, ảnh tối đi). Đo 16/12/2026 trên 22 lượt tu2–tu4 (~17000 khung):
tỉ lệ điểm trắng (min(B,G,R) > 195) ở nửa dưới chân dung: HLM36 (hàng 0) sống 0,295–0,331 / khóc 0,387–0,400;
BLUEE (hàng 5) sống 0,090–0,114 / khóc 0,206–0,266. Ngưỡng theo nick: chung/hang_so.py CD_NGUONG, hàng: CD_HANG.
Vì sao cần: mất mũi tên + mũ (hàng 0–1 bị mép bàn cắt, nước che…) KHÔNG có nghĩa là gục (lô tu4 03:02–03:16: 2 trận coi nhầm)."""
import numpy as np
from chung.hang_so import CD_HANG, CD_NGUONG

BUOC_HANG = 42.7   # px giữa 2 hàng danh sách
Y0, X0, X1 = 133, 665, 700   # hàng 0: chân dung y 133–170, x 662–703; nửa dưới + giữa (không lấy mép)


def hang_cua(ten, rieng=None):
    """(hàng, ngưỡng) theo tên nick (chứa 'hlm36' / 'bluee'), hoặc None nếu không biết.
    rieng (mặc định hang_so.PHONG_RIENG; chế độ tap1, mục 34): mỗi nick tự là CHỦ phòng riêng -> hàng 0 (ngưỡng theo nick giữ nguyên:
    nao tự bỏ chân dung nếu đo lúc còn sống mà đã "khóc")"""
    import chung.hang_so as hs
    rieng = hs.PHONG_RIENG if rieng is None else rieng
    t = (ten or "").lower()
    for k, h in CD_HANG.items():
        if k in t: return (0 if rieng else h), CD_NGUONG[k]
    return None


def ty_le_trang(a, hang):
    """tỉ lệ điểm trắng ở nửa dưới chân dung hàng `hang`; None nếu ảnh không đúng cỡ"""
    if a is None or a.shape[1] < 740 or a.shape[0] < 400: return None
    y = Y0 + int(round(hang * BUOC_HANG))
    low = a[y + 22:y + 37, X0:X1].astype(np.int16)
    if low.size == 0: return None
    return float((low.min(-1) > 195).mean())


def khoc(a, hang, nguong):
    """True = chân dung khóc (đã gục); None = không đọc được"""
    r = ty_le_trang(a, hang)
    return None if r is None else r > nguong


# ======== CHẤM SAU TRẬN (cham_diem, 17/12/2026 mốc tu18): KHÓC THEO NỀN CỦA CHÍNH LƯỢT, không gắn nhân vật ========
# Ngưỡng tuyệt đối CD_NGUONG đo trên nhân vật CŨ (HLM36 = Tia Chớp nhầm từ 16/12, BLUEE = Siêu Lucy). Siêu Thiên Sứ (tóc trắng) sống đã 0,377–0,419
# > 0,36 -> mọi khung "khóc": nao bỏ chân dung ("chân dung hàng sai") về luật mất dấu 3 s, cham_diem `khoc_den_het` = 1,0 -> coi gục thật (HLM36 100701
# HÒA 191 s bị chấm "sống 24,8 s"). Đo 17/12 (5 lượt tu18 + 094500): Siêu Thiên Sứ nền 0,385, sống tới 0,419, khóc 0,53–0,56; Siêu Lucy nền 0,091,
# sống tới 0,13 (khung 0 s), khóc 0,19–0,23; Tia Chớp (16/12) sống 0,295–0,331, khóc 0,387–0,400. => khóc = tỉ lệ > NỀN + CD_TANG (nền = phân vị 25
# % các khung 1–30 s của chính lượt). Chỉ dùng cho chấm điểm; não (nao._vi_tri) vẫn dùng khoc() + CD_NGUONG (không sửa ở đây).
CD_TANG = 0.05
CD_NEN_TU, CD_NEN_DEN = 1.0, 30.0


def chuoi_trang(thu, hang=None, dung_cache=True):
    """[(giây, tỉ lệ trắng)] chân dung mình ở MỌI ảnh của trận (hàng None = theo tên nick, phòng riêng tap1 = 0). Cache <thu>/chan_dung.json
    (n = số ảnh, hang). None nếu không biết hàng / không có ảnh."""
    import os, json, cv2
    thu = thu.rstrip("/")
    if hang is None:
        rieng = None
        try:
            with open(os.path.join(thu, "lenh.jsonl")) as f: rieng = (json.loads(f.readline()).get("lo") or {}).get("lenh") == "tap1"
        except (OSError, ValueError): rieng = None
        h = hang_cua(os.path.basename(thu), rieng=bool(rieng))
        if not h: return None
        hang = h[0]
    ds = []
    for f in os.listdir(thu):
        if f[:1].isdigit() and f.endswith((".jpg", ".png")):
            try: ds.append((float(f[:-4]), os.path.join(thu, f)))
            except ValueError: pass
    ds.sort()
    if not ds: return None
    cf = os.path.join(thu, "chan_dung.json")
    if dung_cache and os.path.exists(cf):
        try:
            c = json.load(open(cf))
            if c.get("n") == len(ds) and c.get("hang") == hang: return [tuple(x) for x in c["chuoi"]]
        except (ValueError, KeyError): pass
    ch = []
    for t, p in ds:
        r = ty_le_trang(cv2.imread(p), hang)
        if r is not None: ch.append((t, round(r, 4)))
    if dung_cache:
        try: json.dump({"n": len(ds), "hang": hang, "chuoi": ch}, open(cf, "w"))
        except OSError: pass
    return ch


def nen_song(ch):
    """tỉ lệ trắng lúc SỐNG của chính lượt: phân vị 25 % các khung CD_NEN_TU..CD_NEN_DEN s (ít khung thì lấy 20 khung đầu); None nếu < 5 khung"""
    v = sorted(r for t, r in ch if CD_NEN_TU <= t <= CD_NEN_DEN) or sorted(r for t, r in ch[:20])
    return v[len(v) // 4] if len(v) >= 5 else None


def khoc_theo_nen(ch):
    """[(giây, True/False)] khóc = tỉ lệ > nền + CD_TANG; [] nếu không có nền"""
    n = nen_song(ch or [])
    return [] if n is None else [(t, r > n + CD_TANG) for t, r in ch]


def ty_le_khoc(ch, t_tu):
    """tỉ lệ khung khóc (theo nền) từ t_tu tới hết; None nếu < 5 khung"""
    k = [x for t, x in khoc_theo_nen(ch) if t >= t_tu]
    return sum(k) / len(k) if len(k) >= 5 else None


def luc_guc(ch, t_tu=0.0, so_khung=3, ty_le=0.8):
    """giây GỤC THẬT theo chân dung: khung đầu (>= t_tu) mở chuỗi >= so_khung khung khóc liền mà từ đó tới hết >= ty_le khung khóc; None = không gục"""
    k = [(t, x) for t, x in khoc_theo_nen(ch) if t >= t_tu]
    for i in range(len(k)):
        if not k[i][1] or not all(x for _, x in k[i:i + so_khung]) or len(k) - i < so_khung: continue
        sau = [x for _, x in k[i:]]
        if sum(sau) / len(sau) >= ty_le: return k[i][0]
    return None
