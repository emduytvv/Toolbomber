"""move_lien.py (17/12/2026 chiều, công tắc MOVE_LIEN; NGUOI_DUNG_CHOT 22 / 38 / 39 / 48): KHÔNG BAO GIỜ NHẢ HẾT PHÍM HƯỚNG.

Người dùng (48): "không bao giờ dừng, chỉ có move liên tục, không lúc nào được nhả 1 trong các phím move". Đo tu21 (GHI_CHU "Move liên tục
(17/12 chiều)"): mỗi lần nhả hết rồi bấm lại là 1 quãng đứng 0,3–1 s (trễ ảnh + phím 0,1 s, chờ đứng yên để đặt bóng, chờ tới khi não có việc
mới). Thay vì vá từng luật sinh "nhả" (tới đích, chờ đặt, cửa chặn, xung lắc...), lớp này đứng CUỐI khung (sau cửa an toàn nao/cua_goc.py):
lệnh cuối mà không giữ phím nào thì chọn 1 phím giữ:
  1. Space (đặt bóng) có phím chạy (nao.dat_k: bước đầu đường rút) -> giữ phím đó (tran.py gửi Space TRƯỚC, phím cũ còn giữ lúc Space).
  2. phím ÉP TƯỜNG: giữ 1 khung mà chỗ dừng dự báo gần như chỗ dừng khi nhả (< EP_DP ô; ô kế là tường / khối / bóng / mép bàn) -> thân
     đứng đúng như não muốn mà vẫn giữ phím. An toàn y như nhả.
  3. phím ĐI sang chỗ an toàn (Cua.an_toan: như mọi lệnh qua cửa) có chỗ dừng gần chỗ não muốn đứng nhất (qua lại giữa các ô an toàn); hoà thì
     giữ phím đang giữ (không đổi phím).
  4. không có -> nhả (luật 38 cao hơn: không bước vào ô nguy); đếm "nha_buoc".
Xung mũi tên (lắc nhẹ, xung cửa an toàn) = bấm rồi NHẢ -> bỏ, thay bằng phím giữ như trên. Thuần: không chụp, không bấm."""
from chung.hang_so import LEN, XUONG, TRAI, PHAI, SPACE
from nao import cua_goc
from nao.di_o import o_hop, THAN

MUI = (LEN, XUONG, TRAI, PHAI)
MOVE_LAC_RONG = __import__("os").environ.get("MOVE_LAC_RONG", "0") != "0"   # (TẮT: mô phỏng 90 lượt khung không phím 1,66 -> 1,40 % nhưng chết 0 -> 1) chon(): thân an toàn, không ép / đi / lắc trong ô được -> đi sang ô an toàn kề (luật cửa, không biên thêm) thay vì nhả
MOVE_DAT_NHA = __import__("os").environ.get("MOVE_DAT_NHA", "0") != "0"   # (TẮT từ 17/12 tối: người dùng chọn ĐẶT KHI ĐANG CHẠY, NGUOI_DUNG_CHOT 48 bổ sung)   # xem chon(): nhả ngắn ở ô đặt bóng không có tường để ép
TEN = {None: "nha", LEN: "len", XUONG: "xuong", TRAI: "trai", PHAI: "phai"}
EP_DP = 0.15   # ô: phím mà chỗ dừng cách chỗ dừng khi nhả ít hơn chừng này = ép tường (thân không đi thêm)
HOA = 0.3      # ô: chỗ dừng chênh ít hơn chừng này coi là như nhau -> giữ phím cũ


DI_BIEN = float(__import__("os").environ.get("MOVE_DI_BIEN", "0.45"))  # ô: nửa hộp thân khi xét phím ĐI thay cho đứng (THAN 0,3 + 0,15 sai số dự báo): không được chạm ô nguy hiểm nào (trừ ô thân đang phủ)


def _sat_nguy(c, u):
    """phím đi (thay cho đứng) mà hộp thân ±DI_BIEN dọc quỹ đạo chạm ô nguy hiểm D mới (ngoài ô thân đang phủ)"""
    from nao.di_o import o_hop
    S = set(o_hop(c.p[0], c.p[1], DI_BIEN))
    for _, x, y in u.qd[::3] + [u.qd[-1]]:
        if any(o in c.D and o not in S for o in o_hop(x, y, DI_BIEN)): return True
    return False


DIRK = {LEN: (0, -1), XUONG: (0, 1), TRAI: (-1, 0), PHAI: (1, 0)}


def _truot_nguy(c, k, qd=None):
    """phím k: ô kế theo k của MỌI ô thân phủ (hộp THAN) ở chỗ hiện tại và dọc quỹ đạo qd (thân còn trôi theo phím cũ) mà đi được (không chặn chắc)
    lại là ô nguy hiểm D -> True (game trượt góc / kéo về tâm làn: thân có thể vào ô đó). Bản đầu chỉ xét chỗ hiện tại: thân đang chạy sang ô bên,
    "ép" lên ô kế là sàn nguy (mô phỏng chết 2 lần)."""
    from nao.di_o import o_hop, THAN
    d = DIRK[k]
    cs = set(o_hop(c.p[0], c.p[1], THAN))
    for _, x, y in (qd or [])[::3] + (qd or [])[-1:]: cs.update(o_hop(x, y, THAN))
    for o in cs:
        n = (o[0] + d[0], o[1] + d[1])
        if n in c.D and (n in c.mien or not c.di._chan_o(n)): return True
    return False


def _kc(a, b): return ((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2) ** 0.5


def chon(nao, now, huong, bam):
    """lệnh cuối (huong, bam) -> (huong, bam, ghi). ghi None = không đổi. Cần nao._goc_ctx (p, nuoc_nay, nuoc) của khung."""
    xs = [b for b in bam if b[0] in MUI]
    if xs: bam = [b for b in bam if b[0] not in MUI]
    if huong is not None: return huong, bam, ({"ly": "bo_xung"} if xs else None)
    k_cu = getattr(nao, "k_giu", None)
    if any(k == SPACE for k, _ in bam) and getattr(nao, "dat_k", None) is not None:
        return nao.dat_k, bam, {"ly": "dat", "k": TEN[nao.dat_k]}
    ctx = getattr(nao, "_goc_ctx", None)
    if nao.di_o is None or ctx is None:
        return (k_cu, bam, {"ly": "cu"}) if k_cu is not None else (None, bam, {"ly": "nha_buoc"})
    if nao.da_nhot:   # trong bóng nhốt: thân không đi được, giữ phím cũ (hoặc bất kỳ)
        return (k_cu if k_cu is not None else LEN), bam, {"ly": "nhot"}
    c = cua_goc.Cua(nao, now, ctx["p"], ctx["nuoc_nay"], ctx["nuoc"])
    u0 = c.danh_gia(None)
    ep, di = [], []
    v0 = c.v0(0.05) if callable(c.v0) else c.v0
    ax_di = (0 if abs(v0[0]) >= abs(v0[1]) else 1) if max(abs(v0[0]), abs(v0[1])) > 1.0 else None   # thân đang chạy: chỉ phím ĐI cùng trục (đi tiếp / quay đầu); rẽ ngang lúc đang chạy dự báo sai (trượt góc, trễ ảnh: mô phỏng chết)
    for k in MUI:
        u = c.danh_gia(k)
        d = _kc(u.dung, u0.dung)
        if d < EP_DP:
            if u.g <= u0.g + 1e-6 and not _truot_nguy(c, k, u0.qd): ep.append((d, k))   # ép tường (dự báo không đi) và ô kế (của mọi ô thân phủ dọc quỹ đạo) theo k không phải ô nguy đi được: game trượt góc / tường thật thì vẫn không vào ô nguy
            continue
        if _truot_nguy(c, k, u0.qd) or (ax_di is not None and DIRK[k][ax_di] == 0): continue
        if c.an_toan(u) and u.gx <= 1e-9 and not _sat_nguy(c, u): di.append((d, k))   # phím đi: an toàn như cửa + đứng chờ ở chỗ dừng tới NHIN_XA không chạm cửa sổ tia + biên DI_BIEN quanh hộp thân (dự báo lệch: mô phỏng chết khi qua lại sát ô nguy)
    def giu_ep(tranh=None):   # phím ép tường để giữ trong lúc xung (khác phím xung); None nếu không có
        ds = [x for x in ep if x[1] != tranh]
        if not ds: return None
        return k_cu if any(x[1] == k_cu for x in ds) else min(ds)[1]
    def chon_di():
        dmin = min(di)[0]
        return k_cu if any(x[1] == k_cu and x[0] <= dmin + HOA for x in di) else min(di)[1]
    u0_an = c.an_toan(u0)
    if xs and not di:   # xung của cửa an toàn (tới sát mép ô nguy / nhích): giữ xung; giữ kèm phím ép tường (game: phím bấm sau đè phím đang giữ, nhả ra thì về phím ép) nếu có
        A = giu_ep(xs[0][0])
        return A, bam + xs[:1], {"ly": "xung_ep" if A is not None else "xung_buoc", "k": TEN[A], "x": TEN[xs[0][0]]}
    if u0_an and ep:
        k = giu_ep(); return k, bam, {"ly": "ep", "k": TEN[k]}
    m = getattr(nao, "muc", None)
    if MOVE_DAT_NHA and u0_an and c.an and m and m[0] == "dat" and tuple(m[1]) == (int(u0.dung[0]), int(u0.dung[1])):   # NGOẠI LỆ (MOVE_DAT_NHA, chờ người dùng duyệt): tới ô đặt bóng mà không có tường để ép -> nhả 1–2 khung cho thân đứng hẳn rồi Space (kèm phím chạy). Không nhả: thân chạy qua lại quanh ô, không bao giờ đứng yên -> mô phỏng bóng -63 %
        return None, bam, {"ly": "nha_dat"}
    if di:
        k = chon_di(); return k, bam, {"ly": "di", "k": TEN[k]}
    if not u0_an:   # đứng (hay ép tường) cũng nguy, không phím giữ nào an toàn: thử xung ngắn mọi hướng (nhích vào tâm ô / ra khỏi mép ô nguy) như cửa an toàn
        from nao.cua_goc import XUNG_GOC
        tot = [(u.thoat, _kc(u.dung, (int(c.p[0]) + 0.54, int(c.p[1]) + 0.47)), k, x) for k in MUI for x in XUNG_GOC for u in (c.danh_gia(k, x),) if c.an_toan(u)]
        if tot:
            _, _, k, x = min(tot); A = giu_ep(k)
            return A, bam + [(k, x)], {"ly": "xung_ep" if A is not None else "xung_buoc", "k": TEN[A], "x": TEN[k]}
    if ep:
        k = giu_ep(); return k, bam, {"ly": "ep", "k": TEN[k]}
    lac = []   # (luật 48 bổ sung, 17/12 tối) HẾT ĐƯỜNG, không tường kề: LẮC TRONG 1 Ô = giữ phím 1 khung mà thân không rời ô hiện tại, hộp thân không chạm ô nguy mới, không tệ hơn đứng; đổi phím qua lại (gối phím)
    o_nay = (int(c.p[0]), int(c.p[1]))
    for k in MUI:
        u = c.danh_gia(k)
        if (int(u.dung[0]), int(u.dung[1])) != o_nay or u.g > u0.g + 1e-6 or _truot_nguy(c, k, u0.qd): continue
        if any(o in c.D and o not in c.S0 for _, x, y in u.qd for o in o_hop(x, y, THAN)): continue
        lac.append((0 if (k_cu is not None and DIRK[k] == tuple(-z for z in DIRK.get(k_cu, (0, 0)))) else 1, _kc(u.dung, u0.dung), k))
    if lac:
        k = min(lac)[2]; return k, bam, {"ly": "lac", "k": TEN[k]}
    if c.an and MOVE_LAC_RONG:   # thân an toàn, không lắc được trong ô: đi qua lại sang ô an toàn bên cạnh với luật cửa (không biên DI_BIEN, không đòi cùng trục) thay vì đứng
        lo = [(_kc(u.dung, u0.dung), k) for k in MUI for u in (c.danh_gia(k),) if _kc(u.dung, u0.dung) >= EP_DP and c.an_toan(u) and u.gx <= 1e-9 and not _truot_nguy(c, k, u0.qd)]
        if lo:
            k = k_cu if any(x[1] == k_cu for x in lo) else min(lo)[1]; return k, bam, {"ly": "lac_rong", "k": TEN[k]}
    return None, bam, {"ly": "nha_buoc", "m": "an" if c.an else "nguy"}   # NGOẠI LỆ DUY NHẤT (luật 48 bổ sung): không lắc được an toàn -> đứng yên


def mat_dau(nao, now, v):
    """khung mất dấu (p None, chưa gục): bấm mò (xung mũi tên) -> giữ phím đó; không thì giữ phím cũ <= MOVE_MAT_S s; quá thì nhả"""
    from chung.hang_so import MOVE_MAT_S
    if getattr(nao, "chet", False): return None
    xs = [b for b in v.bam if b[0] in MUI]
    if xs:
        v.bam = [b for b in v.bam if b[0] not in MUI]; return xs[0][0]
    k_cu = getattr(nao, "k_giu", None)
    if k_cu is not None and now - getattr(nao, "t_p", -9.0) <= MOVE_MAT_S: return k_cu
    return None
