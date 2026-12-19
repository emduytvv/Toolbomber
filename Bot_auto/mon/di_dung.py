"""ĐI ĐỨNG trong ô, chung 2 não: ở yên 1 ô, trượt làn, chống kẹt ranh ô. Không đọc game, không bấm. `san` = San của nao/duong.py (dùng .luoi, .bong, .khoang); hướng 0 phải 1 trái 2 xuống 3 lên.

    h = giu_tam(san, x, y, v, i, giu, da_bong)      # ở yên trong ô i (± ~6 px). Dùng khi ĐANG RA ĐÒN / chờ thả, khiên đã che: đừng đưa ô này cho bộ tìm đường (nó cho "đi ra rồi quay lại")
    g = truot(san, x, y, h, now)                    # ép phím h lúc này thì game tự trượt mình sang làn nào | None
    x1, y1 = diem_truot(san, x, y, h, q, now)       # chỗ tới sau khi đi q px, có tính trượt làn: dùng trong cửa an toàn (diem_toi)
    ck = ChongKet(); h = ck.nhip(now, x, y, h, giu, o_ke, muon)      # giữ 1 phím mà không nhúc nhích quá KET_S giây: trả hướng gỡ"""
from nen_mon import BEN, TS, VEC, o_cua, tam_px
NGUOC = (1, 0, 3, 2); T = TS["di_dung"]


def _chan(san, j): return j is None or san.luoi[j] != "0" or j in san.bong


def giu_tam(san, x, y, v, i, giu=None, da_bong=False):
    """ép vật cản khi đang gần giữa ô (không trượt được), không có vật cản thì nhích qua lại quanh tâm. da_bong: mình đá được bóng (Quỷ đỏ) thì đừng ép vào bóng"""
    cx, cy = tam_px(i); ex, ey = x - cx, y - cy; ke = dict(BEN[i])
    if giu is not None: ex += VEC[giu][0] * v * 0.016; ey += VEC[giu][1] * v * 0.016      # phím ăn sau 1-2 nhịp
    if max(abs(ex), abs(ey)) <= 6:
        for h in ((giu, 0, 1, 2, 3) if giu is not None else (0, 1, 2, 3)):
            j = ke.get(h); e = ey if h < 2 else ex
            if (j is None or san.luoi[j] != "0" or j in san.bong and not da_bong) and abs(e) <= 4 and not truot(san, x, y, h): return h
        if giu is not None and ex * VEC[giu][0] + ey * VEC[giu][1] < 5 and not (da_bong and ke.get(giu) in san.bong): return giu
    r = (1 if ex > 0 else 0) if abs(ex) >= abs(ey) else (3 if ey > 0 else 2)
    if da_bong and ke.get(r) in san.bong and ex * VEC[r][0] + ey * VEC[r][1] > -8:      # sát tâm mà còn ấn về phía bóng kề là đá nó đi: nhích theo hướng không có bóng
        ds = [h for h in range(4) if ke.get(h) not in san.bong]; return min(ds, key=lambda h: (ex * VEC[h][0] + ey * VEC[h][1] + (0 if h == giu else 3), h)) if ds else None
    return r


def truot(san, x, y, h, now=None):
    """ép phím h vào ô bị chặn mà làn bên + ô chéo trống -> hướng game trượt mình | None. Ngưỡng lệch: thong_so_mon.json di_dung. Mép bàn: không trượt"""
    i = o_cua(x, y); cx, cy = tam_px(i); ke = dict(BEN[i]); j = ke.get(h)
    if j is None or not _chan(san, j): return None
    e = y - cy if h < 2 else x - cx; c = T["truot"]; g = (2 if e >= c["ngang_xuong"] else 3 if e <= -c["ngang_len"] else None) if h < 2 else (0 if e >= c["doc"] else 1 if e <= -c["doc"] else None); b = ke.get(g)
    if b is None or _chan(san, b): return None
    k = dict(BEN[b]).get(h)
    if k is None or k in san.bong or san.luoi[k] == "1": return None
    if san.luoi[k] == "2" and not (now is not None and san.khoang[b] and san.khoang[b][0][0] < now + 0.2): return None      # thùng chéo: chỉ khi sắp vỡ (làn mở ra đúng lúc có tia)
    return g


def diem_truot(san, x, y, h, q, now=None):
    if h is None: return x, y
    i = o_cua(x, y); cx, cy = tam_px(i); dc, dr = VEC[h]; e = (x - cx) * dc + (y - cy) * dr; j = dict(BEN[i]).get(h); d = min(q, max(0.0, -e)) if _chan(san, j) else q; x1, y1 = x + dc * d, y + dr * d
    g = truot(san, x, y, h, now)
    if g is None: return x1, y1
    r = q - max(0.0, -e); return (x1 + VEC[g][0] * r, y1 + VEC[g][1] * r) if r > 0 else (x1, y1)


class ChongKet:
    """não tưởng đang ở ô này mà game tính ở ô bên (sát ranh cột / hàng) nên giữ phím vào vật cản mãi: 112007 đứng 2,7 s cạnh bom mình rồi dính; 104054 2,8 s"""
    def __init__(self, sk=None): self.vt = None; self.t = 0.0; self.sk = sk or (lambda *a, **k: None); self.t_bao = -9.0
    def nhip(self, now, x, y, h, giu, o_ke, muon=True):
        """o_ke = ô kế trên đường đi; muon: đang thật sự muốn rời chỗ (không phải đang đứng chờ)"""
        if self.vt is None or abs(x - self.vt[0]) + abs(y - self.vt[1]) > 0.8 or giu is None: self.vt, self.t = (x, y), now
        if not muon or h is None or h != giu or o_ke is None or now - self.t < T["ket_s"]: return h
        i0 = o_cua(x, y); (jx, jy), (cx, cy) = tam_px(o_ke), tam_px(i0); dx, dy = jx - x, jy - y
        kia = ((0 if dx > 0 else 1) if abs(dx) > 1 else None) if h >= 2 else ((2 if dy > 0 else 3) if abs(dy) > 1 else None)      # gỡ theo trục kia, về phía ô kế; hết lệch thì lui về tâm
        if kia is None: kia = (0 if cx > x else 1) if abs(cx - x) >= abs(cy - y) else (2 if cy > y else 3)
        if kia == h: kia = NGUOC[h]
        if now - self.t_bao > 1.0: self.t_bao = now; self.sk("ket_ranh", o=(i0 % 15, i0 // 15), px=(round(x, 1), round(y, 1)), giu=h, doi=kia, giay=round(now - self.t, 2))
        return kia
