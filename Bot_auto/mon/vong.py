"""VÒNG NỐI SÁT NÚT, chung 2 não (người dùng 19/12/2026): gốc -> chờ ở ô SẠCH cạnh đó -> vào đúng lúc, kéo 1-3 quả liền nhau trên đường chạy ra -> thoát. Không đọc game, không bấm, không có ngưỡng liều.

    ds = tim(tt)                       # mọi vòng khả thi cho các gốc đang nằm (bom của ai cũng được) -> [Vong]
    ds = tim(tt, goc=[(o, t)])         # như trên nhưng giả sử thả thêm GỐC MỚI ở ô o lúc t: dùng để chọn chỗ thả gốc. Rỗng = gốc đó sẽ bị bỏ trống, đừng thả
    p = cham(tt, v)                    # {id địch: xác suất ăn} của 1 vòng (tính kỹ hơn, chỉ gọi cho vài vòng tốt nhất)
Vong: goc, no (giờ nổ) · day = ô nối theo thứ tự thả · gio = giờ BẤM Space từng quả (muộn nhất mà còn thoát; sớm hơn vẫn được) · cho = ô sạch đứng chờ · ra = (các ô chạy ra) · vung = mặt nạ ô cả vòng phủ ·
      moi = phần phủ THÊM ngoài vùng gốc (địch biết né vùng gốc nên đứng ở đây) · du = giây rảnh trước khi phải vào · bien = giây từ lúc bấm quả cuối tới giờ nổ ·
      cuoi = phần chỉ QUẢ CUỐI phủ thêm (địch chỉ được báo trước ngắn nhất: nhắm địch vào đây) · so_ra = số cửa ra khác nhau từ ô quả cuối
Mặt nạ = số nguyên, bit i = ô i (hàng * 15 + cột): `v.moi >> o & 1`; o_trong(m) -> danh sách ô. NÃO PHẢI duyệt lại cửa an toàn của mình trước từng Space.

CỰC SÁT (người dùng 19/12 ~14:50): lịch tính NGƯỢC từ giờ nổ. Quả cuối bấm trước giờ nổ `ra_noi[0] + px / tốc`; px = quãng thật phải chạy để ra khỏi tia khi đã lệch sẵn `lech_ra` px về phía lối ra: thoát XUỐNG dưới hàng
tia chỉ cần ~9 px (trúng khi dy < 6), sang ngang ~17, LÊN trên ~30 -> chọn lối ngắn nhất. Đó là giờ DỰ TÍNH; não nên đợi trong ô tới khi cửa an toàn của mình báo dư vừa đủ rồi mới bấm. Các quả trước chỉ là cầu nối, cách nhau 1 ô đường."""
from typing import NamedTuple
from nen_mon import BEN, TS, VEC, kip, o_cua, p_an, tam_px, trong
from noi_bom import TRE_HIEN, cho_dich

T = TS["vong"]; _nho = {"luoi": None}


class Vong(NamedTuple): goc: int; no: float; day: tuple; gio: tuple; cho: int; ra: tuple; vung: int; moi: int; du: float; bien: float; cuoi: int = 0; so_ra: int = 1


def o_trong(m):
    ra = []
    while m: b = m & -m; ra.append(b.bit_length() - 1); m ^= b
    return ra


def phu(luoi, o, tam):
    """mặt nạ chữ thập của quả ở ô o; nhớ theo lưới"""
    if _nho["luoi"] != luoi: _nho.clear(); _nho["luoi"] = luoi
    k = o * 16 + min(tam, 15); m = _nho.get(k)
    if m is None:
        m = 1 << o
        for h in range(4):
            i = o
            for _ in range(min(tam, 15)):
                i = next((j for g, j in BEN[i] if g == h), None)
                if i is None or luoi[i] != "0": break
                m |= 1 << i
        _nho[k] = m
    return m


def cum(tt, them=()):
    """[(giờ nổ, mặt nạ vùng nổ, [ô bóng])] từng cụm nổ cùng lúc, sớm trước; tính cả dây chuyền. them = [(ô, giờ hiện)] gốc giả định"""
    ds = [[b[0], i, phu(tt.luoi, i, b[1])] for i, b in tt.bong.items() if b[0] is not None] + [[t + TS["no_thuong"], i, phu(tt.luoi, i, tt.suc)] for i, t in them]; ds.sort(); ra = []
    while ds:
        no, i, m = ds.pop(0); o = [i]; hang = [m]
        while hang:
            z = hang.pop(); con = []
            for b in ds:
                if z >> b[1] & 1: o.append(b[1]); m |= b[2]; hang.append(b[2])
                else: con.append(b)
            ds = con
        ra.append((no, m, o))
    return ra


def _day(luoi, i, tam):
    """các dãy ô nối bắt đầu ở i: 1-3 ô liền nhau, thẳng hoặc rẽ 1 góc. [(dãy, mặt nạ vùng, mặt nạ các ô của dãy)]; nhớ theo lưới"""
    phu(luoi, i, tam); k = ("d", i, tam); r = _nho.get(k)
    if r is not None: return r
    r = [((i,), phu(luoi, i, tam), 1 << i)]
    for _, a in BEN[i]:
        if luoi[a] != "0": continue
        m2 = phu(luoi, i, tam) | phu(luoi, a, tam); r.append(((i, a), m2, 1 << i | 1 << a))
        for _, b in BEN[a]:
            if luoi[b] == "0" and b != i: r.append(((i, a, b), m2 | phu(luoi, b, tam), 1 << i | 1 << a | 1 << b))
    _nho[k] = r; return r


def _buoc(tt, o0, xa, cam):
    ra = {o0: 0}; lop = [o0]
    for b in range(1, xa + 1):
        moi = []
        for a in lop:
            for _, j in BEN[a]:
                if j not in ra and tt.luoi[j] == "0" and j not in tt.bong and not cam >> j & 1: ra[j] = b; moi.append(j)
        lop = moi
        if not lop: break
    return ra


def _loi_ra(luoi, e):
    """[(px phải chạy, ô 1, ô 2, bit 1, bit 2)] mọi lối bước 1 ô rồi rẽ / đi tiếp từ ô e, ngắn trước; nhớ theo lưới"""
    phu(luoi, e, 1); k0 = ("r", e); r = _nho.get(k0)
    if r is None:
        c = T["ra_px"]; r = []
        for h, j in BEN[e]:
            if luoi[j] != "0": continue
            for g, k in BEN[j]:
                if k != e and luoi[k] == "0": r.append((40 - T["lech_ra"] + (40 if g == h else c["ngang"] if g < 2 else c["xuong"] if g == 2 else c["len"]), j, k, 1 << j, 1 << k))
        r.sort(); _nho[k0] = r
    return r


def _thoat(tt, e, xau, cam, no):
    """lối chạy ra NGẮN NHẤT từ quả cuối e khỏi mọi tia -> (các ô, px phải chạy, số cửa ra khác nhau) | None"""
    tot = None; cua = 0; tia = tt.tia
    for px, j, k, bj, bk in _loi_ra(tt.luoi, e):
        if cam & (bj | bk) or xau & bk or cua & bj or tia and (tia.get(j, 0) > no - 0.3 or tia.get(k, 0) > no - 0.2): continue
        cua |= bj
        if tot is None: tot = ((j, k), px)
    return (*tot, bin(cua).count("1")) if tot else None


def tim(tt, goc=(), toi_da=3, chi_goc=None, khien_sat=None):
    """goc = [(ô, giờ bấm)] gốc mới giả định: chỉ trả vòng của gốc mới đó. toi_da = số quả nối tối đa. chi_goc = chỉ xét các giờ nổ này (lệch < 0,05 s).
    khien_sat = có khiên che thì bấm quả cuối trước giờ nổ ngần này (mặc định thong_so_mon.json; quả HIỆN < 0,15 s trước nổ không nổ cùng gốc 0 / 4, review HLM36 lô 3)"""
    v = max(tt.v, 60.0); nhip = max(40.0 / v + T["du_nhip"], T["nghi_space"]); suat = min(tt.suat - len(goc), toi_da); now = tt.now; ra = []
    if suat <= 0: return ra
    C = cum(tt, [(o, t + TRE_HIEN) for o, t in goc]); moi_o = {o for o, _ in goc}; cx, cy = tam_px(tt.o); lech0 = 0.0 if goc else 0.5 * (abs(tt.x - cx) + abs(tt.y - cy))
    cam0 = sum(1 << i for i in tt.bay); o0, t0 = goc[0] if goc else (tt.o, now); xa = None; nb = cam0
    for i in tt.bong: nb |= 1 << i
    for i in moi_o: nb |= 1 << i
    for n0, (no, vg, os_) in enumerate(C):
        if moi_o and not moi_o & set(os_) or chi_goc is not None and all(abs(no - z) > 0.05 for z in chi_goc) or no - now < T["truoc"][0] or not moi_o and no - now > T["truoc"][1]: continue
        kn = tt.het_khien > no + TS["tia"] + 0.1; sau = chan = 0
        for n1, (a, m, _) in enumerate(C):
            if n1 == n0: continue
            if no - 0.95 < a < no + T["sach_sau"]: sau |= m          # trú ở đó thì dính cụm khác (tia còn cháy / sắp nổ)
            if no - 1.6 < a < no - 0.03: chan |= m                           # quả nối đặt vào vùng cụm nổ trước: nổ theo nó mất
        if xa is None: xa = _buoc(tt, o0, T["xa_goc"] if goc else T["xa_o"], cam0)
        for i, b in xa.items():
            if not (vg & ~chan & ~nb) >> i & 1: continue
            toi = t0 + (b * 40 + lech0) / v * 1.05
            if toi > no - T["ra_noi"][0]: continue
            cho = -2; xau0 = vg | sau; tranh = nb | chan
            for day, vd, md in _day(tt.luoi, i, tt.suc):
                K = len(day)
                if K > suat or tranh & md or toi > no - T["ra_noi"][0] - (K - 1) * nhip: continue
                U = vg | vd; cam = nb | md
                if kn: duong, cuoi, sr = (day[-1],), no - (T["khien_sat"] if khien_sat is None else khien_sat), 4
                else:
                    z = _thoat(tt, day[-1], xau0 | vd, cam, no)
                    if z is None: continue
                    duong, cuoi, sr = z[0], no - T["ra_noi"][0] - z[1] / v, z[2]
                g0 = cuoi - (K - 1) * nhip
                if toi > g0 or g0 < now - 0.02: continue
                if cho == -2: cho = next((j for _, j in BEN[i] if tt.luoi[j] == "0" and not (nb | vg | chan) >> j & 1), -1)
                ra.append(Vong(next((o for o in os_ if o in moi_o), os_[0]), no, day, tuple(g0 + n * nhip for n in range(K)), cho if cho not in day else -1, duong, U, vd & ~vg, g0 - toi, no - cuoi, phu(tt.luoi, day[-1], tt.suc) & ~vg & ~(phu(tt.luoi, day[0], tt.suc) if K > 1 else 0) & ~(phu(tt.luoi, day[1], tt.suc) if K > 2 else 0), sr))
    return ra


def cham(tt, v):
    """{id: xác suất ăn}: địch thấy quả nối đầu tiên phủ ô nó rồi chạy ra khỏi CẢ vùng, kịp không. Địch đang nằm trong vùng gốc từ trước: nó đã biết, chỉ tính phần bị quả mới bịt thêm"""
    vd = {i: v.no for i in o_trong(v.vung)}; p = {}; gm = v.vung & ~v.moi
    for d in tt.dich:
        if trong(tt, d, v.no): continue
        e = cho_dich(tt, d, max(v.gio[0] - tt.now, 0.0)); o = e.o
        if not v.vung >> o & 1: continue
        k = next((n for n, j in enumerate(v.day) if phu(tt.luoi, j, tt.suc) >> o & 1), len(v.day) - 1); q = p_an(kip(tt, e, vd, v.gio[k] + TRE_HIEN), e)
        if gm >> o & 1: q -= p_an(kip(tt, e, {i: v.no for i in o_trong(gm)}, tt.now - 9), e)
        xa = v.gio[0] - tt.now
        if xa > 0.35: q *= max(0.15, 1.35 - xa)                        # đoán chỗ địch càng xa càng kém tin
        if q > 0.01: p[d.id] = round(min(q, 0.97), 3)
    return p


class Nem(NamedTuple): dung: int; h: int; bom: int; d: int; toi: float; bay: float; vung: int; tranh: int; som: float


def chuoi(tt, o):
    """mặt nạ vùng nổ nếu quả ở ô o nổ NGAY, kéo theo mọi quả trong tia"""
    m = phu(tt.luoi, o, tt.bong[o][1]); con = {i: phu(tt.luoi, i, b[1]) for i, b in tt.bong.items() if i != o and b[0] is not None}
    while True:
        them = [i for i in con if m >> i & 1]
        if not them: return m
        for i in them: m |= con.pop(i)


def tim_nem(tt, xa=4, cua_minh=True):
    """KẾT VÒNG KIỂU "NÉM CHO NỔ": mọi chỗ đứng ném Phi tiêu làm cụm đang nằm nổ sớm -> [Nem]. Bom nổ sau `bay` giây kể từ lúc bấm, địch không có báo trước nào ngoài lúc tiêu bay.
    dung, h = ô đứng + hướng quay mặt; bom = ô quả trúng tiêu, cách d ô, đường trống; toi = giờ tới chỗ đứng; tranh = -1 nếu chỗ đứng đã sạch, không thì ô phải bước NGANG sang ngay sau khi ném (bom tầm dài: ô thẳng
    hàng gần như luôn trong tia); som = nổ sớm hơn giờ tự nổ bao nhiêu giây. Có khiên che thì khỏi tránh. Chấm bằng cham_nem"""
    c = TS["phi_tieu"]; v = max(tt.v, 60.0); ra = []; di = _buoc(tt, tt.o, xa, sum(1 << i for i in tt.bay)); cx, cy = tam_px(tt.o); lech = 0.5 * (abs(tt.x - cx) + abs(tt.y - cy)); C = cum(tt); no = {i: a for a, _, os_ in C for i in os_}
    for o, b in tt.bong.items():
        if b[0] is None or cua_minh and b[2] is False: continue
        m = None
        for h in range(4):                                              # đi từ quả bom ra theo hướng h; người đứng đó ném theo hướng ngược lại
            i = o
            for d in range(1, c["xa_nhat"] + 1):
                i = next((j for g, j in BEN[i] if g == h), None)
                if i is None or tt.luoi[i] != "0" or i in tt.bong: break
                if d < c["gan_nhat"] or i not in di: continue
                toi = tt.now + (di[i] * 40 + lech) / v * 1.05; bay = c["goc"] + c["moi_o"] * d
                if no[o] - toi < bay + T["nem_som"]: continue            # sắp tự nổ rồi: ném phí
                if m is None: m = chuoi(tt, o)
                khac = 0
                for a, z, _ in C:
                    if a < toi + bay + 0.9 and not z >> o & 1: khac |= z
                if tt.het_khien > toi + bay + TS["tia"] + 0.1 or not (m | khac) >> i & 1: tranh = -1
                else:
                    tranh = next((j for g, j in BEN[i] if g // 2 != h // 2 and tt.luoi[j] == "0" and j not in tt.bong and not (m | khac) >> j & 1 and tt.tia.get(j, 0) < toi + 0.05), None)
                    if tranh is None or T["nem_tranh"][0] + T["nem_tranh"][1] / v > bay - c["bien"] * 0.5: continue
                ra.append(Nem(i, h ^ 1, o, d, toi, bay, m, tranh, no[o] - toi - bay))
    return ra


def p_kip_ra(tt, ds, vung, bom, con):
    """{id: xác suất dính} khi cụm ở `vung` nổ sau `con` giây kể từ lúc địch BẮT ĐẦU THẤY (tiêu bay ra): nó chạy ngay, đo 59 cú ném: chỉ 16 máy còn trong vùng lúc nổ. Tính tới lúc TIA TỚI thân nó (lan 0,033 s / ô từ quả `bom`).
    ds = [(Dich, {ô: xác suất đứng ở đó lúc thấy})]"""
    bong = sum(1 << i for i in tt.bong); xau = sum(1 << i for i, het in tt.tia.items() if het > tt.now + 0.1); p = {}
    for d, pb in ds:
        q = 0.0; o0 = d.o
        for o, w in pb.items():
            if w <= 0.06 or not vung >> o & 1: continue
            x, y = (d.x, d.y) if o == o0 else tam_px(o); k = abs(o % 15 - bom % 15) + abs(o // 15 - bom // 15); q += w * p_dinh(giay_du(tt.luoi, bong & ~(1 << o), o, x, y, max(d.v, 1.0), vung, xau, con + TS["lan_tia"] * max(0, k - 1)))
        if q > 0.01: p[d.id] = round(min(q, 0.97), 3)
    return p


def cham_nem(tt, n):
    """{id: xác suất ăn} của 1 cú ném: địch chỉ biết từ lúc tiêu bay"""
    vd = {i: n.toi + n.bay for i in o_trong(n.vung)}; p = {}
    for d in tt.dich:
        if trong(tt, d, n.toi + n.bay): continue
        e = cho_dich(tt, d, max(n.toi - tt.now, 0.0))
        if not n.vung >> e.o & 1: continue
        q = p_an(kip(tt, e, vd, n.toi), e) * max(0.15, min(1.0, 1.35 - (n.toi - tt.now)))
        if q > 0.01: p[d.id] = round(min(q, 0.97), 3)
    return p


def cham_nem_du(tt, n):
    """như cham_nem nhưng theo GIÂY DƯ (số đo máy Cực khó, não chuyên nghiệp dùng): địch còn đi tiếp tới lúc mình ném (n.toi), thấy tiêu là chạy"""
    d = Doan(tt); dt = max(n.toi - tt.now, 0.0); return p_kip_ra(tt, [z for z in d.cho(dt) if z[0].mien <= n.toi + n.bay], n.vung, n.bom, n.bay)


def gan_dich(tt, buoc=2):
    """mặt nạ các ô địch đang đứng + tới được trong `buoc` bước: (v.moi & mặt nạ này) càng nhiều thì vòng càng trúng chỗ địch hay trú"""
    m = 0
    for d in tt.dich:
        for i in _buoc(tt, d.o, buoc, 0): m |= 1 << i
    return m


# ---------------------------------------------------------------- CHẤM VÒNG THEO "LỢI ÍCH" (19/12/2026 đêm, đo 41 trận HLM36 với máy Cực khó; não nào đấu đối thủ khác thì đo lại 2 bảng dưới)
# "Quả nối có phủ địch không" KHÔNG dự báo được dính (phủ thật 24 % có máy dính, không phủ 22 %, 401 quả). Dự báo được: GIÂY DƯ để địch chạy ra khỏi CẢ CỤM tính từ lúc quả cuối hiện.
DI = (0.302, 0.216, 0.648, 0.26, 0.714)                                    # ở mỗi tâm ô, so với đi thẳng = 1: rẽ, quay đầu, đứng lại, hệ số khi ô kế sắp nổ, đứng yên thì đứng tiếp
DINH = ((-0.05, 0.9), (0.0, 0.6), (0.1, 0.45), (0.2, 0.2), (9.0, 0.16)); DINH_NGOAI = 0.05      # xác suất dính theo giây dư; ngoài vùng nổ


def p_dinh(du): return DINH_NGOAI if du is None else next(p for g, p in DINH if du < g or g == 9.0)


def phan_bo(luoi, bong, nguy, x, y, v, h, dt):
    """{ô: xác suất địch ở đó sau dt giây}. bong, nguy = mặt nạ ô có bóng / ô sắp nổ"""
    re_, quay, dung, w, yen = DI; i = o_cua(x, y); cx, cy = tam_px(i); ra = {}; q = v * dt

    def di(n, vao, con, p):
        if con <= 0 or p < 0.01: ra[n] = ra.get(n, 0.0) + p; return
        ds = []; kd = dung * (w if nguy >> n & 1 else 1.0); tong = kd
        for g, j in BEN[n]:
            if luoi[j] != "0" or bong >> j & 1: continue
            k = (1.0 if g == vao else quay if vao is not None and g == vao ^ 1 else re_) * (w if nguy >> j & 1 else 1.0); ds.append((g, j, k)); tong += k
        if not ds: ra[n] = ra.get(n, 0.0) + p; return
        ra[n] = ra.get(n, 0.0) + p * kd / tong
        for g, j, k in ds:
            if con < 20: ra[n] += p * k / tong
            elif con <= 40: ra[j] = ra.get(j, 0.0) + p * k / tong
            else: di(j, g, con - 40, p * k / tong)
    if h is None: ra[i] = min(yen * (w if nguy >> i & 1 else 1.0), 0.98); di(i, None, q, 1 - ra[i]); return ra
    e = (x - cx) * VEC[h][0] + (y - cy) * VEC[h][1]
    if e <= 0:
        if q <= -e: return {i: 1.0}
        di(i, h, q + e, 1.0); return ra
    j = next((j for g, j in BEN[i] if g == h), None)
    if j is None or luoi[j] != "0" or bong >> j & 1: di(i, h, max(q - e, 0.0), 1.0); return ra
    if q <= 40 - e: return {(i if q < 20 - e else j): 1.0}
    di(j, h, q - (40 - e), 1.0); return ra


def giay_du(luoi, bong, o, x, y, v, vung, xau, con):
    """địch ở ô o chạy NGAY thì ra khỏi `vung` còn dư mấy giây trước khi nổ (âm = không kịp); None = đang ở ngoài. xau = ô đang cháy, không qua được"""
    if not vung >> o & 1: return None
    cx, cy = tam_px(o); tot = 9.0; thay = 1 << o; hang = [(o, 0, None)]
    for i, b, h0 in hang:
        if b > 6 or tot < (b * 40 - 20) / v: break
        for h, j in BEN[i]:
            if thay >> j & 1 or luoi[j] != "0" or bong >> j & 1: continue
            thay |= 1 << j; g = h if h0 is None else h0
            if vung >> j & 1: hang.append((j, b + 1, g))
            elif not xau >> j & 1: tot = min(tot, max((b + 1) * 40 - 20 - (x - cx) * VEC[g][0] - (y - cy) * VEC[g][1], 0.0) / v)
    return con - tot


class Doan:
    """đoán của 1 nhịp, dùng chung cho mọi vòng. gia = {id địch: trọng số}

        d = Doan(tt, gia);  d.so_bo(v)          điểm rẻ để lọc;  d.phu(v, dt)   xác suất có địch ĐỨNG TRONG phần chỉ quả cuối phủ thêm (trừ vùng mọi bom đang nằm)
        d.loi_ich(v, dt)                        tổng xác suất dính TĂNG THÊM nhờ vòng này so với không thả. dt = giây từ bây giờ tới lúc quả cuối HIỆN"""
    def __init__(self, tt, gia=None):
        self.tt = tt; self.gia = gia or {}; self.bong = sum(1 << i for i in tt.bong); self.dich = [d for d in tt.dich if not d.nhot]; self._o = {}; self.cam = 0; self.mn = []
        for i, b in tt.bong.items():
            m = phu(tt.luoi, i, b[1]); self.mn.append((b[0] if b[0] is not None else 1e18, m))
            if b[0] is not None and b[0] - tt.now < 1.6: self.cam |= m
        for i, het in tt.tia.items(): self.cam |= (het > tt.now) << i

    def dt(self, v): return min(max(v.gio[-1] + 0.075 - self.tt.now, 0.0), 0.6)

    def cho(self, dt):
        k = round(dt / 0.04); r = self._o.get(k)
        if r is None: r = self._o[k] = [(d, phan_bo(self.tt.luoi, self.bong, self.cam, d.x, d.y, d.v, d.h, k * 0.04 if dt > 0.1 else dt)) for d in self.dich if d.mien <= self.tt.now + dt + 0.3]
        return r

    def phu(self, v, dt):
        luc = self.tt.now + dt; m = v.cuoi; q = 1.0
        for no, z in self.mn:
            if no > luc - 0.02: m &= ~z
        for i, het in self.tt.tia.items():
            if het > luc: m &= ~(1 << i)
        if m:
            for _, pb in self.cho(dt): q *= 1 - min(sum(p for i, p in pb.items() if m >> i & 1), 1.0)
        return 1 - q

    def so_bo(self, v):
        r = 0.0; l = self.tt.luoi
        for d, pb in self.cho(self.dt(v)):
            for o, p in pb.items():
                if v.cuoi >> o & 1: r += p
                elif v.vung >> o & 1: r += 0.5 * p * sum(v.moi >> j & 1 for _, j in BEN[o] if l[j] == "0")
        return r

    def loi_ich(self, v, dt, da=0):
        """da = mặt nạ vùng các quả ĐẦU của vòng đã nằm trên sàn: chỉ tính phần quả còn lại tăng thêm"""
        tt = self.tt; luc = tt.now + dt; U = v.vung; G = U & ~v.moi | da & U; con = v.no - luc; xau = sum(1 << i for i, het in tt.tia.items() if het > luc + 0.1); b = b0 = self.bong; r = 0.0      # b0: không thả thì các quả giả định không chặn đường
        for i in v.day: b |= 1 << i
        for d, pb in self.cho(dt):
            g = self.gia.get(d.id, 1.0); o0 = d.o
            for o, p in pb.items():
                if p <= 0.06 or not U >> o & 1: continue
                x, y = (d.x, d.y) if o == o0 else tam_px(o); r += g * p * (p_dinh(giay_du(tt.luoi, b, o, x, y, max(d.v, 1.0), U, xau, con)) - (p_dinh(giay_du(tt.luoi, b0, o, x, y, max(d.v, 1.0), G, xau, con)) if G >> o & 1 else DINH_NGOAI))
        return r


# ---------------------------------------------------------------- PHI TIÊU theo THÂN (review HLM36 lô 5: 0 / 6 cú nhốt; máy rẽ thoát mà điểm vẫn cao). Chỉ não chuyên nghiệp dùng, thêm ở cuối, không đổi hàm cũ
THAN = (15, 15, 6, 29)      # px từ tâm ô theo hướng đi (phải, trái, xuống, lên) để thân 32 x 15 (y+4..y+19) chồng 1 ô tia < 316 px² (hình học hộp thân SO_DO)


def giay_du_than(luoi, bong, o, x, y, v, vung, xau, con, bom, lan=None):
    """như giay_du nhưng (1) tia tới TỪNG ô theo khoảng cách tới quả `bom` (lan s / ô), (2) thân ra khỏi một ô khi đã đi THAN[hướng] px qua tâm ô đó,
    (3) xét mọi nhánh rẽ trong vùng, mỗi ô trên đường đều phải rời trước khi tia tới ô đó -> dư lớn nhất (âm = không kịp); None = đang ở ngoài"""
    if not vung >> o & 1: return None
    lan = TS["lan_tia"] if lan is None else lan; cx, cy = tam_px(o); tot = None; thay = 1 << o; hang = [(o, 0, None, 9.0)]
    for i, b, h0, sl in hang:
        if b > 6: break
        han = con + lan * max(0, abs(i % 15 - bom % 15) + abs(i // 15 - bom // 15) - 1)
        for h, j in BEN[i]:
            if luoi[j] != "0" or bong >> j & 1 or vung >> j & 1 and thay >> j & 1: continue
            g = h if h0 is None else h0; s = min(sl, han - max(b * 40 + THAN[h] - (x - cx) * VEC[g][0] - (y - cy) * VEC[g][1], 0.0) / v)
            if vung >> j & 1: thay |= 1 << j; hang.append((j, b + 1, g, s))
            elif not xau >> j & 1: tot = s if tot is None else max(tot, s)
    return con - 9.0 if tot is None else tot


def p_kip_ra_than(tt, ds, vung, bom, con):
    """như p_kip_ra, dùng giay_du_than"""
    bong = sum(1 << i for i in tt.bong); xau = sum(1 << i for i, het in tt.tia.items() if het > tt.now + 0.1); p = {}
    for d, pb in ds:
        q = 0.0; o0 = d.o
        for o, w in pb.items():
            if w <= 0.06 or not vung >> o & 1: continue
            x, y = (d.x, d.y) if o == o0 else tam_px(o); q += w * p_dinh(giay_du_than(tt.luoi, bong & ~(1 << o), o, x, y, max(d.v, 1.0), vung, xau, con, bom))
        if q > 0.01: p[d.id] = round(min(q, 0.97), 3)
    return p
