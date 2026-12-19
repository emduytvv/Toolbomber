"""LỐI THOÁT CỦA MÌNH: còn trễ được mấy giây nữa mới phải chạy, và nếu địch thả thêm 1 quả chặn đường thì còn lối không. Chung cho mọi não, chỉ trả số, không quyết.

    l = lich(tt, them=[(ô, tầm, giờ nổ)])        # {ô: [(tia tới, tia tan)]} của mọi bóng đang nằm + quả định thả + tia đang cháy
    tre(tt, l) -> giây còn TRỄ được ở chỗ đang đứng (MAI = đứng yên cũng sống, < 0 = hết lối)
    bit(tt, them) -> (trễ lúc thường, trễ lúc xấu nhất khi 1 địch gần thả 1 quả chặn, ô quả đó)       # số thứ hai < 0 = đang để địch bịt được
Đi theo px thật (tốc tt.v), được dừng chờ và được băng qua ô giữa 2 đợt tia. Không tính khiên, Lò xo: não tự cộng."""
import heapq
from nen_mon import BEN, MAI, TS, VEC, canh, tam_px

BIEN = 0.05                                                            # s: vào ô sau khi tia tan / ra trước khi tia tới tối thiểu ngần này


def lich(tt, them=()):
    B = {o: [b[0] if b[0] is not None else MAI, b[1]] for o, b in tt.bong.items()}; l = {o: [(tt.now - 1, t)] for o, t in tt.tia.items() if t > tt.now}
    for o, s, t in them: B[o] = [min(t, B[o][0]) if o in B else t, max(s, B[o][1]) if o in B else s]
    xong = set()
    while len(xong) < len(B):
        o = min((i for i in B if i not in xong), key=lambda i: B[i][0]); xong.add(o); t, s = B[o]
        if t >= MAI: break                                             # Bóng điều khiển còn lại: không tự nổ, không quả nào lây tới
        for j, k in canh(tt.luoi, o, s):
            g = t + max(0, k - 1) * TS["lan_tia"]; l.setdefault(j, []).append((g, g + TS["tia"]))
            if j in B and j not in xong: B[j][0] = min(B[j][0], g)       # Bóng điều khiển nằm trong tia cũng nổ theo (đo 3 / 3, nen_mon.vung)
    return {o: sorted(v) for o, v in l.items()}


def _trong(l, o):
    """các khoảng giờ ô o KHÔNG có tia"""
    ra = []; a = -MAI
    for x, y in l.get(o, ()):
        if x - BIEN > a: ra.append((a, x - BIEN))
        a = max(a, y + BIEN)
    ra.append((a, MAI)); return ra


def _han(tt, l, chan, toi_da=7):
    """{(ô, khoảng): giờ muộn nhất phải bước RA khỏi ô} tính ngược từ các ô sạch hẳn, trong vùng quanh mình"""
    o0 = tt.o; gan = {o0: 0}; hang = [o0]
    for i in hang:
        if gan[i] < toi_da:
            for _, j in BEN[i]:
                if j not in gan and tt.luoi[j] == "0" and j not in chan and tt.bay.get(j) not in ("glue", "net"): gan[j] = gan[i] + 1; hang.append(j)
    K = {o: _trong(l, o) for o in gan}; T = 40.0 / max(tt.v, 1.0); han = {}; h = []
    for o, ds in K.items(): heapq.heappush(h, (-MAI, o, len(ds) - 1))      # khoảng cuối (không còn tia nào) = sống
    while h:
        x, o, k = heapq.heappop(h); x = -x
        if (o, k) in han: continue
        han[(o, k)] = x; a, b = K[o][k]
        for _, j in BEN[o]:
            for q, (c, d) in enumerate(K.get(j, ())):
                if (j, q) in han or d >= MAI: continue
                g = min(d, b, x - T if x < MAI else MAI)               # giờ muộn nhất bước từ j sang o: j còn trống, o còn trống, còn kịp đi tiếp
                if g >= max(a, c): heapq.heappush(h, (-g, j, q))
    return han, K


def tre(tt, l=None, them=(), chan=()):
    l = lich(tt, them) if l is None else l; chan = (set(tt.bong) | {o for o, _, _ in them} | set(chan)) - {tt.o}; han, K = _han(tt, l, chan); o = tt.o; n = tt.now
    k = next((i for i, (a, b) in enumerate(K[o]) if a <= n < b), None)
    if k is None: return -1.0                                          # đang ở trong tia
    if K[o][k][1] >= MAI: return MAI
    cx, cy = tam_px(o); tot = -1.0; T = 40.0 / max(tt.v, 1.0)
    for h, j in BEN[o]:                                                # bước đầu tính theo px đang lệch
        dx, dy = tt.x - cx, tt.y - cy; doc = dx * VEC[h][0] + dy * VEC[h][1]; ngang = abs(dy if h < 2 else dx); ra = (max(0.0, 20 - doc) + max(0.0, ngang - 8)) / max(tt.v, 1.0)
        for q, (c, d) in enumerate(K.get(j, ())):
            if (j, q) not in han: continue
            x = han[(j, q)]; g = min(K[o][k][1], d, x - T if x < MAI else MAI)
            if g >= max(c, n + ra): tot = max(tot, g - n - ra)
    return tot


def bit(tt, them=(), xa=5, phan_xa=0.1, toi_da=6):
    """địch gần nhất thả ngay dưới chân nó hoặc sau khi bước tới 1 ô bên (không tính bước vào ô mình). Thử từng quả MỘT, lấy xấu nhất"""
    goc = tre(tt, None, them); co = set(tt.bong) | {o for o, _, _ in them}; c0, r0 = tt.o % 15, tt.o // 15; thu = {}
    for d in tt.dich:
        if d.nhot: continue
        i = d.o; kc = abs(i % 15 - c0) + abs(i // 15 - r0)
        if kc > xa: continue
        for j, t in [(i, phan_xa)] + [(j, phan_xa + 40.0 / max(d.v, 1.0)) for _, j in BEN[i]]:
            if tt.luoi[j] == "0" and j not in co and j != tt.o and t < thu.get(j, (MAI,))[0]: thu[j] = (t, getattr(d, "suc", 0) or 6)
    xau, o = goc, -1
    for j, (t, s) in sorted(thu.items(), key=lambda z: abs(z[0] % 15 - c0) + abs(z[0] // 15 - r0))[:toi_da]:
        z = tre(tt, None, [*them, (j, s, tt.now + t + TS["no_thuong"])])
        if z < xau: xau, o = z, j
    return goc, xau, o
