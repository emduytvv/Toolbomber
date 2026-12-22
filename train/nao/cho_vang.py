"""cho_vang.py (đợt 2b bước 5, công tắc CANH_CUA, 16/12/2026): DẠT VỀ CHỖ VẮNG, cân bằng TRƯỚC khi máy áp sát. Thuần (không nhìn ảnh, không bấm): chỉ tính trên Ban.
Thiết kế (thiet_ke/20261216_tong_hop.md mục 3 "Chọn chỗ vắng", mục 6): người chơi giỏi không đợi máy chặn lối mới chạy; thấy máy tới gần thì rời chỗ chật (ít lối, nhiều bóng
cùng hàng / cột, gần máy) sang chỗ thoáng (xa máy, ít bóng, nhiều lối thoát, nhiều ô trú).

  V(ô) = 25·M + 25·B + 25·L + 15·T + 10·R − 20·G          (mỗi thành phần chặn trong [0, 1]; V trong [−20, 100])
    M = số bước SÀN từ máy gần nhất tới ô / 6                (thiếu dấu máy: M = 0 ở mọi ô, không ảnh hưởng so sánh)
    B = trung bình của (1 − min(1, số bóng trong 4 ô Manhattan / 4)) và (1 − min(1, số bóng có tia quét tới ô / 2))   (kể cả bóng ma / bóng mình)
    L = số LỐI thoát / 2: lối = ô kề đi được mà từ đó còn >= 4 ô tới được (không qua ô đang xét) trong 4 bước; hai lối thông nhau vẫn tính 2 (xấp xỉ)
    T = giây tới đợt tia kế phủ ô / 3                        (không có đợt: 1)
    R = số ô an toàn tới được trong ~1 s / 10
    G = 1 ở ngõ cụt (<= 1 lối đi được), còn lại 0

Gọi từ nao.NaoNe._dat_cho khi máy cách <= CANH_KC bước sàn và đang ở chỗ yên (không có tia / bóng sắp nổ). Không đổi bước né (tim_cho)."""
from collections import deque
from chung.hang_so import COT, HANG, HUONG


def _di(ban, o):
    """ô thân đi vào được (cùng luật Ban.di_duoc; hàng 0–1 chỉ khi hang_mo)"""
    return ban.di_duoc(o)


def khoang_may(ban, may, toi_da=14):
    """{ô: số bước sàn tới máy gần nhất} (BFS nhiều nguồn; máy đi qua mọi ô không phải tường / thùng, kể cả hàng 0–1, bóng)"""
    d = {}
    q = deque()
    for m in may:
        m = (int(m[0]), int(m[1]))
        if m not in d: d[m] = 0; q.append(m)
    while q:
        o = q.popleft()
        if d[o] >= toi_da: continue
        for dc, dr in HUONG:
            n = (o[0] + dc, o[1] + dr)
            if n in d or not (0 <= n[0] < COT and 0 <= n[1] < HANG) or n in ban.tuong_di or n in ban.hop: continue
            d[n] = d[o] + 1; q.append(n)
    return d


def so_loi(ban, o, tu=None, sau=4, du=4):
    """số lối thoát khỏi ô o: ô kề đi được mà từ đó (không qua o) còn >= du ô trong `sau` bước. tu = ô đang đứng (coi là đi được)"""
    n_loi = 0
    for dc, dr in HUONG:
        n = (o[0] + dc, o[1] + dr)
        if not (_di(ban, n) or n == tu): continue
        thay = {o, n}; tang = [n]
        for _ in range(sau - 1):
            moi = []
            for q in tang:
                for ec, er in HUONG:
                    m = (q[0] + ec, q[1] + er)
                    if m not in thay and _di(ban, m): thay.add(m); moi.append(m)
            tang = moi
            if not tang: break
        if len(thay) - 1 >= du: n_loi += 1
    return n_loi


def o_an_toan_1s(ban, o, te, nuoc, buoc, tu=None):
    """số ô an toàn (không te, không nước, đi được) tới được từ o trong ~1 s (không tính o)"""
    sau = max(2, int(round(1.0 / max(buoc, 0.1))))
    thay = {o}; tang = [o]; dem = 0
    for _ in range(sau):
        moi = []
        for q in tang:
            for dc, dr in HUONG:
                m = (q[0] + dc, q[1] + dr)
                if m in thay or not (_di(ban, m) or m == tu): continue
                thay.add(m); moi.append(m)
                if m not in te and m not in nuoc: dem += 1
        tang = moi
        if not tang: break
    return dem


def diem(ban, o, now, dm, te, nuoc, tu=None):
    """(V, {thành phần}) của ô o. dm = khoang_may (rỗng = không thấy máy)"""
    M = min(1.0, dm.get(o, 14) / 6.0) if dm else 0.0
    bong = list(ban.thay)
    n1 = sum(1 for b in bong if abs(b[0] - o[0]) + abs(b[1] - o[1]) <= 4)
    n2 = sum(1 for b in bong if (b[0] == o[0] or b[1] == o[1]) and o in ban.vung(b))
    B = ((1.0 - min(1.0, n1 / 4.0)) + (1.0 - min(1.0, n2 / 2.0))) / 2.0
    nl = so_loi(ban, o, tu)
    L = min(1.0, nl / 2.0)
    if o in te and te[o] > now: T = max(0.0, min(1.0, (te[o] - now) / 3.0))
    elif o in te: T = 0.0
    else: T = 1.0
    R = min(1.0, o_an_toan_1s(ban, o, te, nuoc, ban.buoc, tu) / 10.0)
    G = 1.0 if ban.loi(o, tu) <= 1 else 0.0
    V = 25 * M + 25 * B + 25 * L + 15 * T + 10 * R - 20 * G
    return V, {"M": round(M, 2), "B": round(B, 2), "L": round(L, 2), "T": round(T, 2), "R": round(R, 2), "G": G}


def chon(ban, toi, now, may, cay, te, nuoc, kc=5, xa=6, chenh=10.0, hmin=2):
    """None nếu không cần dạt; không thì (ô đích, V đích, V hiện tại, bước tới, khoảng máy hiện tại, thành phần V hiện tại / đích).
    Cần dạt: máy gần nhất cách toi <= kc bước sàn, và có ô an toàn trong `xa` bước (BFS không xuyên) xa máy hơn (>= khoảng hiện tại + 1, hoặc > kc) mà V hơn >= chenh."""
    dm = khoang_may(ban, may)
    d0 = dm.get(toi, 99)
    if not dm or d0 > kc: return None
    v0, p0 = diem(ban, toi, now, dm, te, nuoc, tu=toi)
    tot = None
    for o, (k, x) in cay.items():
        if o == toi or x != 0 or not (1 <= k <= xa) or o in te or o in nuoc or o[1] < hmin: continue
        if dm.get(o, 99) < max(d0 + 1, 3): continue
        v, pv = diem(ban, o, now, dm, te, nuoc, tu=toi)
        dd = v - 1.0 * k   # đường xa trừ nhẹ
        if tot is None or dd > tot[0]: tot = (dd, o, v, k, pv)
    if tot is None or tot[2] - v0 < chenh: return None
    return tot[1], round(tot[2], 1), round(v0, 1), tot[3], d0, p0, tot[4]
