"""Nhận diện cho BOT 2000 (cửa sổ 800x632, map Sự kiện 2).

Lưới bàn: gốc (20, 72), ô 40 px, 15 cột x 13 hàng. Ô (c, r): cột c, hàng r.
python b2k.py ANH.jpg  -> in lưới lỗ đen, vị trí mình, máy; vẽ ra ANH_dbg.png
"""
import sys, os
import numpy as np, cv2

X0, Y0, CELL, NC, NR = 20, 72, 40, 15, 13
# lỗ đen của map Sự kiện 2: cố định, trận nào cũng vậy (đo 14/12/2026)
HOLES = {(0, 5), (1, 1), (1, 8), (2, 6), (3, 0), (3, 5), (3, 9), (4, 10), (4, 12), (5, 0), (5, 3), (5, 8), (6, 4),
         (7, 4), (7, 12), (8, 0), (8, 10), (9, 4), (9, 8), (10, 0), (10, 4), (11, 5), (11, 12), (12, 0), (12, 4),
         (12, 10), (14, 12)}


# Độ sáng dải dưới mỗi ô lúc đầu trận (đo 14/12/2026): sàn >= 125; khối (sọc, thùng, cột xanh) có chân tối.
_LOW = """174 186 115  25 109  25  49 151  25  67  25  67  25  95 170
178 214 152 170  67 145 186  67 150 151 151 151 151 101 150
170 177 156 137 161  67 152 183  67 106  67  67  67  67  67
183 179 154  67 167  83  67 152 151  49 191 151 191 151 168
 76  76  76 178 112  67  71 101  76  83  83  67  83  67  97
 25 145 187  83  67 161 107 137 145 112 107 109  67 161 161
170  95  83  67 161 137  67  67 137 137 137 187 137 161 161
137  41  67 138 161  67 137 161 106 173  67 161  67 161 161
 67  83 170  67 145  25  67 137 104  72 145 137 137 137 137
161  67 150  25  67 145 161  67 170 129  67  67 170  67 133
161 161  67 150  25  67 137 150  73 148 137 150  73 148 161
161 161 161 106 187 161  67  67 134 110  67 135 134  67 178
161 161 161  49  25 166 170  25 174  70 170  41 174 184  45"""
# thùng gỗ nâu bị nước phá -> tính là đi được (để không đánh giá thấp đường né của máy);
# thùng vàng (2,1) chịu được nước, chặn đường (dùng nó để dừng đúng trên lỗ (1,1)).
CRATES = {(6, 0), (13, 1), (9, 3), (1, 7), (8, 8), (3, 12)}
WALK = ({(c, r) for r, line in enumerate(_LOW.splitlines()) for c, v in enumerate(line.split()) if int(v) >= 125}
        | HOLES | CRATES) - {(2, 1)}
N4 = ((1, 0), (-1, 0), (0, 1), (0, -1))
# ô dính nước khi nổ dây chuyền: lỗ đen + ô đi được sát lỗ (chữ thập 1 ô)
DANGER = set(HOLES) | {(h[0] + d[0], h[1] + d[1]) for h in HOLES for d in N4 if (h[0] + d[0], h[1] + d[1]) in WALK}


def escape_steps(cell):
    """Số bước ít nhất để từ ô cell ra tới ô đi được không dính nước (0 = đang an toàn)."""
    if cell not in DANGER: return 0
    seen = {cell}; frontier = [cell]; k = 0
    while frontier:
        k += 1; nxt = []
        for u in frontier:
            for d in N4:
                v = (u[0] + d[0], u[1] + d[1])
                if v in WALK and v not in seen:
                    if v not in DANGER: return k
                    seen.add(v); nxt.append(v)
        frontier = nxt
    return 99


def fully_in(x, y, m=12):
    """Cả thân (tâm ± m px theo 2 trục) nằm trong vùng nước? Máy đứng vắt nửa ô nước nửa ô khô thì không dính
    (người dùng nói 14/12/2026)."""
    return all(cell_of(x + dx, y + dy) in DANGER for dx, dy in ((0, 0), (-m, 0), (m, 0), (0, -m), (0, m)))


def escape_dir(cell, d, turn=2):
    """Như escape_steps nhưng theo hướng máy đang đi d=(dx,dy): bước đầu tiên quay ngược tốn thêm `turn` bước
    (máy phải dừng, quay đầu). d=(0,0) (đứng yên) thì như escape_steps."""
    if cell not in DANGER: return 0
    import heapq
    back = (cell[0] - d[0], cell[1] - d[1]) if d != (0, 0) else None
    best = {cell: 0}; q = [(0, cell)]
    while q:
        k, u = heapq.heappop(q)
        if k > best.get(u, 99): continue
        for dd in N4:
            v = (u[0] + dd[0], u[1] + dd[1])
            if v not in WALK: continue
            nk = k + 1 + (turn if u == cell and v == back else 0)
            if v not in DANGER: return nk
            if nk < best.get(v, 99): best[v] = nk; heapq.heappush(q, (nk, v))
    return 99


def cell_of(x, y):
    c, r = int((x - X0) // CELL), int((y - Y0) // CELL)
    return (c, r) if 0 <= c < NC and 0 <= r < NR else None


def center(c, r):
    return X0 + CELL * c + CELL // 2, Y0 + CELL * r + CELL // 2


def blobs(mask, min_area):
    n, lab, st, cen = cv2.connectedComponentsWithStats(mask.astype(np.uint8))
    return [(st[i, cv2.CC_STAT_AREA], cen[i]) for i in range(1, n) if st[i, cv2.CC_STAT_AREA] >= min_area]


_D = os.path.dirname(os.path.abspath(__file__))
# Nền khu spawn lúc không có ai (cắt a[30:240, 0:140]): sáng (đang đánh) và tối (đếm ngược 3-2-1). Lấy trung vị từ
# ảnh log/ (kiem_me.py nen). Khu spawn: cột 0-1, hàng 0-3 = a[72:232, 20:100].
_NEN = [cv2.imread(f"{_D}/mau_nen_spawn.png"), cv2.imread(f"{_D}/mau_nen_spawn_toi.png")]
_NEN = [n.astype(np.int16) for n in _NEN if n is not None]


def me_nen(a):
    """Ô của mình trong khu spawn (cột 0-1, hàng 0-3), KHÔNG phụ thuộc trang phục (15/12/2026): so với ảnh nền khu
    lúc trống, điểm khác nền = người (+ thú cưng, hiệu ứng). Mỗi cột lấy dải giữa 28 px; cột có nhiều điểm khác nhất
    là cột của mình; mép dưới thân = hàng thấp nhất có >= 12 điểm khác (3 hàng liền) -> tâm ô = mép dưới - 17.
    Đầu chibi to, tràn lên ô trên, nên phải lấy mép dưới chứ không lấy ô nhiều điểm nhất.
    -> (x, y) hoặc None (đang nổ nước trong khu, màn khác, không có ai trong khu)."""
    if not _NEN: return None
    r = a[30:240, 0:140].astype(np.int16)
    best = None
    for n in _NEN:  # chọn nền sáng / tối khớp hơn
        m = np.abs(r - n).max(axis=2)[42:202, 20:100] > 45
        if best is None or m.mean() < best.mean(): best = m
    m = best
    if m.mean() > 0.55: return None  # khác nền quá nửa khu: không phải trận / màn khác
    p = a[72:232, 20:100].astype(np.int16)
    water = (p[..., 0] > 215) & (p[..., 1] > 185) & (p[..., 0] - p[..., 2] > 12)  # nước nổ (xanh trắng)
    if water.mean() > 0.08: return None
    hsv = cv2.cvtColor(a[72:232, 20:100], cv2.COLOR_BGR2HSV)
    m = m & ~water & ~(cv2.inRange(hsv, (27, 120, 60), (48, 255, 235)) > 0)  # máy (xanh vàng) thò đầu vào khu
    b = bot(a)  # máy đứng sát dưới khu (vd. (1,5)): đầu + sừng thò vào hàng 3 -> bỏ vùng quanh máy
    if b and b[1] - 80 < 232:
        x0, y0 = int(b[0]) - 25 - 20, int(b[1]) - 80 - 72
        m[max(0, y0):, max(0, x0):max(0, x0 + 50)] = False
    out = []
    for c in (0, 1):
        s = m[:, 40 * c + 6:40 * c + 34]
        ok = s.sum(axis=1) >= 12
        ys = np.where(ok[2:] & ok[1:-1] & ok[:-2])[0]
        out.append((int(s.sum()), int(ys.max()) + 2 if len(ys) else None, c))
    mass, b, c = max(out)
    if b is None or mass < 250: return None
    return X0 + CELL * c + CELL // 2, Y0 + b - 17


def me(a, src=False):
    """Tâm ô đang đứng của mình -> (x, y) hoặc None (src=True: thêm nguồn "nen" / "mui_ten").
    Chính: me_nen() (so nền khu spawn, không phụ thuộc trang phục).
    Phụ: mũi tên đỏ trên đầu (chỉ hiện lúc đếm ngược, bị cắt ở hàng 0-1): tâm ô = trọng tâm + 83.
    Băng đô đỏ (bản cũ, me_bang_do) KHÔNG dùng nữa: nick mặc đồ Noel có mũ / áo đỏ thành băng đô giả (15/12/2026)."""
    p = me_nen(a)
    if p: return (p[0], p[1], "nen") if src else p
    p = me_bang_do(a, src=True)
    if p and p[2] == "mui_ten": return p if src else p[:2]
    return None


def me_bang_do(a, src=False):
    """BẢN CŨ (tới 15/12/2026), chỉ để so: tâm ô của mình theo băng đô / mũi tên.
    Chính: băng đô đỏ trên tóc, cỡ ổn định ~18x7 px; tâm ô = (giữa băng đô + 4, mép trên băng đô + 44).
    Phụ: mũi tên đỏ trên đầu (cao >= 11 px, nhấp nháy to nhỏ): tâm ô = trọng tâm + 83.
    Đang bọc khiên / bóng thì màu đổi, trả None."""
    y0 = 34
    b = a[y0:Y0 + CELL * NR, X0:X0 + CELL * NC].astype(np.int16)
    m = ((b[..., 2] > 170) & (b[..., 1] < 90) & (b[..., 0] < 90)).astype(np.uint8)
    n, lab, st, cen = cv2.connectedComponentsWithStats(m)
    band = arrow = None
    for i in range(1, n):
        x, y, w, h, ar = st[i]
        if 14 <= w <= 22 and 5 <= h <= 9 and 45 <= ar <= 80:
            if band is None or ar > band[0]: band = (ar, x + w / 2 + X0 + 4, y + y0 + 44)
        elif h >= 11 and ar >= 60:
            # mũi tên bị cắt ở mép trên vùng tìm = người đứng hàng 0 (tâm từ nửa mũi tên sẽ ra nhầm hàng 1)
            cy = Y0 + CELL // 2 if y == 0 else cen[i][1] + y0 + 83
            if arrow is None or ar > arrow[0]: arrow = (ar, cen[i][0] + X0, cy)
    if band: return (band[1], band[2], "bang_do") if src else (band[1], band[2])
    if arrow: return (arrow[1], arrow[2], "mui_ten") if src else (arrow[1], arrow[2])
    return None


def bot(a):
    """Thân máy Zom Kang (xanh vàng) -> (x, y tâm ô đang đứng) hoặc None.
    Tìm từ y=34: máy ở hàng 0 thì đầu vẽ tràn lên trên mép bàn. Tâm ô ~ mép dưới thân (thân cao ~40 px)."""
    y0 = 34
    b = a[y0:Y0 + CELL * NR, X0:X0 + CELL * NC]
    hsv = cv2.cvtColor(b, cv2.COLOR_BGR2HSV)
    m = cv2.inRange(hsv, (27, 120, 60), (48, 255, 235))
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    n, lab, st, cen = cv2.connectedComponentsWithStats(m)
    best = None
    for i in range(1, n):
        if st[i, cv2.CC_STAT_AREA] >= 150 and (best is None or st[i, cv2.CC_STAT_AREA] > st[best, cv2.CC_STAT_AREA]): best = i
    if best is None: return None
    return cen[best][0] + X0, st[best, cv2.CC_STAT_TOP] + st[best, cv2.CC_STAT_HEIGHT] + y0 - 2


def bot_state(a, pos):
    """Quanh máy: 'bong' (bị nhốt trong bóng nước), 'hong' (khiên hồng hiện lúc nước chạm), 'thuong'."""
    if pos is None: return "thuong"
    x, y = int(pos[0]), int(pos[1])
    r = a[max(0, y - 75):y + 10, max(0, x - 40):x + 40].astype(np.int16)
    pink = int(((r[..., 2] > 200) & (r[..., 0] > 170) & (r[..., 1] < 140)).sum())
    blue = int(((r[..., 0] > 200) & (r[..., 1] > 170) & (r[..., 2] < 170)).sum())
    if pink > 100: return "hong"
    if blue > 1700: return "bong"
    return "thuong"


def holes(a):
    """Ô có mặt đen của lỗ đen (đen sâu > 25% ô)."""
    out = set()
    for r in range(NR):
        for c in range(NC):
            x, y = X0 + CELL * c, Y0 + CELL * r
            p = a[y + 4:y + 36, x + 4:x + 36]
            if (p.max(axis=2) < 40).mean() > 0.25: out.add((c, r))
    return out


def debug(path):
    a = cv2.imread(path)
    h, m, b = holes(a), me(a), bot(a)
    for r in range(NR):
        print("".join("#" if (c, r) in h else "." for c in range(NC)))
    print("mình", m, m and cell_of(*m), "| máy", b, b and cell_of(*b))
    d = a.copy()
    for (c, r) in h: cv2.rectangle(d, (X0 + CELL * c, Y0 + CELL * r), (X0 + CELL * c + 39, Y0 + CELL * r + 39), (0, 0, 255), 2)
    for p, col in ((m, (0, 255, 0)), (b, (255, 0, 255))):
        if p: cv2.circle(d, (int(p[0]), int(p[1])), 6, col, -1)
    cv2.imwrite(os.path.splitext(path)[0] + "_dbg.png", d)


if __name__ == "__main__":
    for p in sys.argv[1:]: debug(p)
