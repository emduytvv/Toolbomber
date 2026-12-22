

# ---------------------------------------------------------------- GÓI 1 TƯ DUY NỬA Ô (22/12/2026 tối; số + công tắc: DNO gio_than, hen_khi_noi, khe_hang_11, duong_co_khe)
def than_gio(san, diem, now, v, xe=1.5, dt_dinh=316.0):
    """LUẬT 2, MỘT câu hỏi: "lúc thân ở chỗ này, tia nào đang có, cộng lại có đủ dính không?". Thân đi qua các điểm `diem` từ giờ now với tốc v, lấy mẫu mỗi 4 px;
    ở mỗi mẫu cộng diện tích chồng với các ô ĐANG có tia đúng giờ đó (san.khoang: lịch đã có biên giờ nổ, nổ lây, trễ máy chủ), xê trục lệch ±xe px; >= dt_dinh (316, ngưỡng của game) là dính -> bool: qua được.
    Tia tắt trước khi tới, tới sau khi thân đã qua, hay hai tia không cùng lúc thì không tính (bỏ cửa sổ 0,6 / 1,0 s)."""
    v = max(v, 60.0); kh = san.khoang; x, y = diem[0]; t = now
    x0, x1 = min(p[0] for p in diem) - xe, max(p[0] for p in diem) + xe; y0, y1 = min(p[1] for p in diem) - xe, max(p[1] for p in diem) + xe
    if not any(kh[q] for q in _o_quet(x0, x1, y0, y1, 0.0)): return True
    for a, b in diem[1:]:
        q = abs(a - x) + abs(b - y); n = int(q // 4) + 1; ex, ey = (xe, 0.0) if a == x and b != y else (0.0, xe)
        for k in range(n + 1):
            px, py, tt = x + (a - x) * k / n, y + (b - y) * k / n, t + q * k / n / v
            ds = [j for j in _o_quet(px - ex, px + ex, py - ey, py + ey, 0.0) if kh[j] and any(s <= tt <= e for s, e in kh[j])]
            if ds and any(nua_o.chong(px + z * ex, py + z * ey, ds) >= dt_dinh for z in (-1, 0, 1)): return False
        t += q / v; x, y = a, b
    return True


def _mong(dm, du, vao):
    """LUẬT 3: du = dư (giây) của đường tới đích khi ô đang đứng chưa sạch | None (sạch, không lo). Phải vào khe mới (vao > 0) mà dư mỏng thì chạy thẳng, không căn"""
    return du is not None and vao > 0 and du < vao + dm["du_vao"]


def lan_doc_gio(san, c, dm, nl, x, y, v, o, sau, now, cho=(), lech=6.0, du=None, thu=None):
    """KHE CỘT cho quãng chạy DỌC, luật 2 + 3 + 4 (dno.gio_than; thay lan_doc_diem) -> (x mục tiêu, phía s, "") | (None, 0, lý do).
    Đòi trống: ô bên của ô đang đứng + ô kế (thân đang thấp thì cả ô bên dưới); xa hơn thì tới gần mới xét. Hỏi tia (than_gio) trên quãng còn khe.
    Thứ tự: khe đang đứng > ít px đi thêm > gần. thu(X, s, trên) = thước PHÍM của chỗ bấm: chỗ chọn chỉ nhận khe mà chỗ bấm cũng cho.
    Lý do: het_lan (vật cản), du_mong (luật 3), vao_phia_chay (luật 4), tia_gio (luật 2), phim_chay (thước phím)."""
    i0 = o[0]; cx, cy = tam_px(i0); ex, ey = x - cx, y - cy; cot = i0 % COT; D = c["dx"]; ly = "cho_hep"; dd = nl["dt_dinh"]; vv = max(v, 60.0)
    if not mo(san, cho, o[1]): return None, 0, "het_lan"
    re = 0 if sau is None else max(-1, min(1, sau % COT - o[-1] % COT)); ung = []
    for s in (-1, 1):
        if not 0 <= cot + s < COT: continue
        if not (mo(san, cho, i0 + s) and mo(san, cho, o[1] + s) and (ey <= 1.0 or i0 + COT >= N or mo(san, cho, i0 + COT + s))): ly = "het_lan"; continue
        tren = c["dx_giu"][0] <= ex * s < O_PX / 2
        ung.append((not tren, round(them_px(ex, s * D, re, lech) / 4), abs(ex - s * D), s, tren))
    for *_, s, tren in sorted(ung):
        X = cx + s * D; n = 1
        if _mong(dm, du, 0.0 if tren else abs(X - x) / vv): ly = "du_mong"; continue
        if not tren and not than_gio(san, [(x, y), (X, y), (X + s * v * c["tre_p95"], y)], now, v, 1.0, dd): ly = "vao_phia_chay"; continue      # LUẬT 4: đổi phím còn trôi tre_p95 (~9 px)
        while n + 1 < len(o) and mo(san, cho, o[n + 1] + s) and mo(san, cho, o[n + 1]): n += 1
        L = x if tren else X
        if not than_gio(san, [(x, y), (L, y), (L, tam_px(o[n])[1])], now, v, dm["xe"], dd): ly = "tia_gio"; continue
        if thu is not None and not thu(X, s, tren): ly = "phim_chay"; continue
        return X, s, ""
    return None, 0, ly


def lan_ngang_gio(san, c, dm, nl, x, y, v, o, now, cho=(), du=None, thu=None):
    """KHE HÀNG cho quãng chạy NGANG, luật 2 + 3 + 4 (dno.gio_than; thay lan_ngang_diem) -> (y mục tiêu, dy, "") | (None, 0, lý do như lan_doc_gio).
    c["dy"] = các mức lệch xuống thử lần lượt (khe_hang_11: chỉ 11 px, hàng dưới phải sạch lúc thân ở đó: than_gio)"""
    i0 = o[0]; cx, cy = tam_px(i0); ey = y - cy; ly = "tia_gio"; n = 1; dd = nl["dt_dinh"]
    if i0 // COT + 1 >= HANG: return None, 0, "cho_hep"
    if not all(mo(san, cho, q) for q in (o[1], i0 + COT, o[1] + COT)): return None, 0, "het_lan"
    while n + 1 < len(o) and mo(san, cho, o[n + 1]) and mo(san, cho, o[n + 1] + COT): n += 1
    x1 = tam_px(o[n])[0]
    for d in c["dy"]:
        tren = abs(ey - d) <= c["dy_giu"]; Y = cy + d
        if _mong(dm, du, 0.0 if tren else abs(ey - d) / max(v, 60.0)): ly = "du_mong"; continue
        if not tren and not than_gio(san, [(x, y), (x, Y), (x, Y + (1 if Y > y else -1) * v * c["tre_p95"])], now, v, 1.0, dd): ly = "vao_phia_chay"; continue
        L = y if tren else Y
        if not than_gio(san, [(x, y), (x, L), (x1, L)], now, v, dm["xe"], dd): ly = "tia_gio"; continue
        if thu is not None and not thu(Y, d, tren): ly = "phim_chay"; continue
        return Y, d, ""
    return None, 0, ly


def dung_gio(san, c, nl, x, y, i0, now, cho=(), thu=None):
    """ĐỨNG chờ ở KHE CỘT (dno.gio_than; thay diem_dung). Chỉ gọi khi ô đang đứng sạch: phần thân vắt sang ô bên 195-240 px² < 316 nên khe của ô sạch cũng sạch;
    chỉ còn hỏi quãng VÀO khe (luật 4) và thước phím -> (x mục tiêu, phía s, "") | (None, 0, lý do)"""
    cx, cy = tam_px(i0); ex = x - cx; ly = "het_lan"; v = san.v; ung = []
    if not mo(san, cho, i0 - COT) or not mo(san, cho, i0 + COT): return None, 0, ly
    for s in (-1, 1):
        if 0 <= i0 % COT + s < COT and all(mo(san, cho, q + s) for q in (i0 - COT, i0, i0 + COT)): ung.append((abs(ex - s * c["dx"]), s))
    for _, s in sorted(ung):
        tren = c["dx_giu"][0] <= ex * s < O_PX / 2; X = cx + s * c["dx"]
        if not tren and not than_gio(san, [(x, y), (X, y), (X + s * v * c["tre_p95"], y)], now, v, 1.0, nl["dt_dinh"]): ly = "vao_phia_chay"; continue
        if thu is not None and not thu(X, s, tren): ly = "phim_chay"; continue
        return X, s, ""
    return None, 0, ly


def duong_co_khe(san, cho, duong, i0, giu, now, toi_da=12):
    """LUẬT 6 (người dùng duyệt 3 hình tai_lieu/chon_duong_nua_o_3_vi_du.png): trong các đường CÙNG SỐ BƯỚC tới cùng đích, lấy đường ít bước KHÔNG CÓ KHE nhất; bằng nhau thì ít đổi hướng, giữ hướng đang chạy.
    Bước không có khe: bước dọc mà cả hai cột bên đều bị chặn ở một trong hai ô, bước ngang mà hàng dưới bị chặn. Quy hoạch theo lớp bước trong vùng giữa mình và đích;
    ô mới của lớp k phải sạch quanh giờ tới lớp k của đường cũ. Giờ tới / giờ rời lấy của đường cũ -> (đường mới, số bước hẹp cũ, mới) | None (không đổi)."""
    if duong and duong[0][0] == i0: duong = duong[1:]
    o = [p[0] for p in duong]; L = len(o)
    if not 2 <= L <= toi_da: return None
    nho = {}
    def m(q):
        r = nho.get(q)
        if r is None: r = nho[q] = mo(san, cho, q)
        return r
    def hep(a, b):
        if abs(a - b) == COT: k = a % COT; return not (k > 0 and m(a - 1) and m(b - 1) or k < COT - 1 and m(a + 1) and m(b + 1))
        return not (m(a + COT) and m(b + COT))
    cu = 0
    for a, b in zip([i0] + o, o):
        if abs(b - a) not in (1, COT): return None                            # đường có chỗ đứng chờ (ô lặp): giữ nguyên
        cu += hep(a, b)
    if not cu: return None
    T = O_PX / max(san.v, 60.0); D = o[-1]; dc, dr = D % COT, D // COT; vet = [{i0: (0, 0, giu, None)}]      # ô -> (bước hẹp, lần đổi hướng, hướng tới, ô trước)
    for k in range(L):
        t = duong[k][1]; moi = {}
        for a, z in vet[-1].items():
            for h, b in BEN[a]:
                if abs(b % COT - dc) + abs(b // COT - dr) > L - 1 - k: continue
                if b != o[k] and (not m(b) or any(s < t + T and e > t - 0.6 * T for s, e in san.khoang[b])): continue
                g = (z[0] + hep(a, b), z[1] + (z[2] != h), h, a)
                if b not in moi or g[:2] < moi[b][:2]: moi[b] = g
        if not moi: return None
        vet.append(moi)
    z = vet[-1].get(D)
    if z is None or z[0] >= cu: return None
    r = [D]
    for k in range(L, 1, -1): r.append(vet[k][r[-1]][3])
    return [(q,) + tuple(p[1:]) for q, p in zip(r[::-1], duong)], cu, z[0]
