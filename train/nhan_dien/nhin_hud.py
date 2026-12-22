"""nhin_hud.py: NHÌN thanh vật phẩm cá nhân (6 ô dưới đáy: món nào ở ô nào, còn không, xN) và đồ rơi trên sàn (Giày / Bom /
Nước). Tách khỏi nhin_ban.py ngày 15/12/2026 (không đổi logic). Kiểm: kiem_tra/kiem.py mục "thanh"; hằng số: chung/hang_so.py."""
import os
import cv2, numpy as np
from chung.hang_so import MAU, COT, HANG, DO_LECH, DO_NGUONG, NHAT_UU_TIEN, DO_NGUONG_NUOC, NHAT_ULTRA, DO_NGUONG_ULTRA, NHAT_KIM, NHAT_KINH_DUONG, DO_NGUONG_KIM, DO_NGUONG_KINH, NHAT_QUY_DO, DO_NGUONG_QUYDO
from chung.khop_mau import doc_mau, diem_khop

# thanh vật phẩm CÁ NHÂN (6 ô dưới đáy, ô i = 1..6: x 240+40(i-1) .. +40, y 592–632; đo 15/12/2026 cửa sổ 800)
VP_TEN = ("radar", "khien_plus", "khien", "kim", "dinh", "bong_dk", "kinh_soi")
VP = {}
for _t in VP_TEN:
    for _h in ("", "__xam"):
        _m = doc_mau(f"vp_{_t}{_h}")
        if _m is not None: VP.setdefault(_t, []).append(_m)
VP_MN = cv2.imread(os.path.join(MAU, "vp_mat_na.png"), 0)
SO = {d: cv2.imread(os.path.join(MAU, f"so_{d}.png"), 0) for d in "0123456789"}
SO = {d: m for d, m in SO.items() if m is not None}
SO_X = cv2.imread(os.path.join(MAU, "so_x.png"), 0)


def _o_vp(a, i): x = 240 + 40 * (i - 1); return a[597:627, x + 3:x + 37]


def con_o(a, i):
    """ô i còn món không: chữ số ô (góc trên-trái, trắng) mờ hẳn khi x0 (đo: còn 8–19 điểm trắng, x0 = 0)"""
    x = 240 + 40 * (i - 1)
    return int((a[598:610, x + 2:x + 14].min(-1) > 170).sum()) > 3


def so_o(a, i):
    """số lượng xN của ô i (chữ vàng góc dưới-phải) hoặc None nếu không đọc được. Có mẫu chữ số 0,1,2,3,4,5,6 (7,8,9 chưa thấy trong kho ảnh). Chỉ đọc được ảnh THẬT / PNG: ảnh JPG nén (kho `du_lieu/ghi` sau khi nén) làm nhoè chữ số vàng 5 px, đọc sai / None (đo 16/12).
    Cửa sổ hàng 608..622: chữ số cao 8 px ở hàng 615–622; nhãn "AUTO" của ô 5–6 (Khiên tự động, 16/12/2026) nằm hàng 623–627 ngay dưới số, cắt ở 623 để
    khỏi dính vào chữ số (trước đây cửa sổ tới 630: ô 5–6 đọc None)."""
    x = 240 + 40 * (i - 1); d = a[608:623, x + 14:x + 40].astype(np.int16)
    y = ((d[..., 2] > 170) & (d[..., 1] > 130) & (d[..., 0] < 140)).astype(np.uint8)
    cols = list(y.any(0)) + [False]; segs = []; s = None
    for j, c in enumerate(cols):
        if c and s is None: s = j
        if not c and s is not None: segs.append((s, j)); s = None
    gl = []
    for s, e in segs:
        g = y[:, s:e]; rows = np.nonzero(g.any(1))[0]
        if len(rows) >= 5: gl.append(g[rows.min():rows.max() + 1])
    if len(gl) < 2: return None
    if SO_X is not None:   # bỏ mảnh biểu tượng lẫn màu vàng đứng trước chữ "x" (ô Bóng điều khiển có đèn vàng)
        def gx(g): return float(((cv2.resize(g * 255, SO_X.shape[::-1], interpolation=cv2.INTER_NEAREST) > 0) == (SO_X > 0)).mean())
        ix = max(range(len(gl) - 1), key=lambda i: gx(gl[i])); gl = gl[ix:]
    so = ""
    for g in gl[1:]:   # glyph đầu là chữ "x"
        if g.shape[1] <= 3: so += "1"; continue
        gg = cv2.resize(g * 255, (5, 8), interpolation=cv2.INTER_NEAREST) > 0; best = None
        for dd, m in SO.items():
            if m.shape[1] <= 3: continue
            k = float(((cv2.resize(m, (5, 8), interpolation=cv2.INTER_NEAREST) > 0) == gg).mean())
            if best is None or k > best[0]: best = (k, dd)
        if best is None or best[0] < 0.8: return None
        so += best[1]
    return int(so) if so else None


def thanh_vat_pham(a):
    """{tên món: (ô 1..6, còn?, số hoặc None)} – tìm món theo MẪU ẢNH (không gán cứng phím; người dùng đổi món ở 1–6)"""
    out = {}
    if VP_MN is None: return out
    for i in range(1, 7):
        o = _o_vp(a, i); best = (0.85, None)
        for t, ms in VP.items():
            for m in ms:
                s = diem_khop(o, m, VP_MN)
                if s > best[0]: best = (s, t)
        if best[1] and best[1] not in out: out[best[1]] = (i, con_o(a, i), so_o(a, i))
    return out


# đồ rơi trên sàn (3 món farm). Mẫu cắt 15/12/2026 từ ảnh kiem_tra (nuoc: bình thuốc, giay: giày trượt đỏ, bom: bóng có
# mắt) + mặt nạ màu; (dx, dy) = toạ độ mẫu so với góc ô của món. TM_CCOEFF_NORMED có mặt nạ, ngưỡng 0,8: bộ ảnh 26 đúng / 2 sai.
DO_MAU = {k: (doc_mau("do_" + k), cv2.imread(os.path.join(MAU, f"do_{k}_m.png"), 0)) for k in DO_LECH}
DO_MAU = {k: v for k, v in DO_MAU.items() if v[0] is not None and v[1] is not None}
# NHAT_UU_TIEN (17/12/2026): ngưỡng riêng Nước. Đo kho 16/12 (mon_trich/nhom.pkl, ô món thật xét cả ô dưới vì nhãn quét hay lệch 1 hàng): Nước điểm
# trung vị ~0,77 (mẫu do_nuoc chỉ khớp ~0,8 với bình đang nhấp nhô) -> ngưỡng 0,8 bắt 34 %, 0,7 bắt 97 %; 5,6 nghìn ô món khác / không phải món: 0 nhầm
# (15 ca 0,7–0,8 ở ô kề đều là bình Nước thật). Bóng / Giày xét đúng ô bắt 98–99 % ở 0,8: giữ.
DO_NGUONG_LOAI = {"nuoc": DO_NGUONG_NUOC} if NHAT_UU_TIEN else {}
if NHAT_ULTRA: DO_NGUONG_LOAI["ultra"] = DO_NGUONG_ULTRA   # Ultra: điểm thật 0,82–1,00 (242 / 244 >= 0,7), ô khác <= 0,46 (GHI_CHU "Nhặt Ultra")
if NHAT_KIM: DO_NGUONG_LOAI["kim"] = DO_NGUONG_KIM       # Kim rơi (luật 49): thật >= 0,91, ô khác <= 0,79 (GHI_CHU "Nhặt Kim + Kính")
if NHAT_QUY_DO: DO_NGUONG_LOAI["quydo"] = DO_NGUONG_QUYDO   # Quỷ đỏ: thật >= 0,91; Quỷ tím <= 0,73
if NHAT_KINH_DUONG: DO_NGUONG_LOAI["kinh"] = DO_NGUONG_KINH   # Kính rơi: thật >= 0,785 (95 % >= 0,94), ô khác < 0,5


def do_roi(a, o_xet=None):
    """{ô: (loại, điểm)} đồ rơi farm được (nuoc / giay / bom) trên bàn. o_xet: chỉ xét các ô này (nao: ô tới được, an toàn)"""
    out = {}
    # lọc nhanh: chỉ so mẫu quanh ô có nhiều điểm xanh đậm / đỏ (khớp có mặt nạ cả bàn mất ~200 ms)
    w = a[40:600, 10:630].astype(np.int16)
    m = ((w[..., 0] > 150) & (w[..., 0] - w[..., 2] > 60)) | ((w[..., 2] > 150) & (w[..., 2] - w[..., 1] > 70))
    ii = cv2.integral(m.astype(np.uint8))
    H, W = a.shape[:2]
    for rr in range(HANG):
        for c in range(COT):
            if o_xet is not None and (c, rr) not in o_xet: continue
            x, y = 20 + 40 * c, 70 + 40 * rr
            y0, y1, x0, x1 = y - 24 - 40, y + 30 - 40, x + 2 - 10, x + 38 - 10
            y0 = max(0, y0)
            if ii[y1, x1] - ii[y0, x1] - ii[y1, x0] + ii[y0, x0] < 60: continue
            for k, (t, mk) in DO_MAU.items():
                dx, dy = DO_LECH[k]
                X0, Y0 = max(0, x + dx - 10), max(0, y + dy - 10)
                v = a[Y0:min(H, y + dy + t.shape[0] + 10), X0:min(W, x + dx + t.shape[1] + 10)]
                if v.shape[0] < t.shape[0] or v.shape[1] < t.shape[1]: continue
                r = np.nan_to_num(cv2.matchTemplate(v, t, cv2.TM_CCOEFF_NORMED, mask=mk), nan=0, posinf=0, neginf=0)
                s = float(r.max())
                if s > DO_NGUONG_LOAI.get(k, DO_NGUONG) and ((c, rr) not in out or out[(c, rr)][1] < s): out[(c, rr)] = (k, round(s, 3))
    return out
