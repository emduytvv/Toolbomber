"""Lịch nguy hiểm theo thời gian từng ô. Không bấm gì, không đọc game: chỉ tính từ Ban + Tam.

    lich = tinh(ban, tam, so, now)      # now = giờ máy của mẫu
    lich.o[(c, r)] -> [Khoang(som, muon, nguon, loai, chac)]   ô có / sẽ có tia trong [som, muon] (giờ máy)
Quy tắc (nao_tong_hop Phần 2 mục 5): tia dừng trước tường cứng và trước thùng còn nguyên; thùng có thể đã vỡ trước (do bóng khác) thì tia
đi tiếp; bóng và đồ KHÔNG chặn tia (SO_DO.md); bóng bị tia chạm nổ cùng nhịp (dây chuyền, lặp tới khi hết đổi); tia thật đang cháy thêm trực tiếp.
Tầm: tam.tam_ne (pw / mình / giả định dài). Mọi chỗ chưa chắc lấy HỢP các khả năng (nguy hơn).
"""
from collections import defaultdict
from kieu import COT, HANG, KE, Khoang, o_luoi


def trung(x, y, o, so):
    """thân đứng ở điểm (x, y) px (MÌNH: x, y hình vẽ) có trúng tia ở ô o = (cột, hàng) không. SO_DO.md mục 7: |dx| < 15 và -29 < dy < +6,
    dx, dy = (x, y) - tâm ô tia; dy < 0 là mình ở TRÊN ô tia (vùng trúng lấn lên trên, không đối xứng)."""
    dx, dy = x - (o[0] * 40 + 20), y - (o[1] * 40 + 20)
    return abs(dx) < so.trung_dx and -so.trung_dy_tren < dy < so.trung_dy_duoi


def dien_tich_chong(x, y, o):
    """diện tích (px²) hộp thân [x-16, x+16] x [y+4, y+19] chồng ô tia o (mã game 0x1001b69e0, bo_nho/TOAN_BO.md mục 8)"""
    ox = min(x + 16, o[0] * 40 + 40) - max(x - 16, o[0] * 40); oy = min(y + 19, o[1] * 40 + 40) - max(y + 4, o[1] * 40)
    return ox * oy if ox > 0 and oy > 0 else 0


def trung_hop(x, y, cac_o, so):
    """công thức của client: tổng diện tích chồng với MỌI ô tia (mỗi ô 1 lần) >= so.trung_dien_tich (316). Đứng vắt 2 ô tia cũng dính dù mỗi ô riêng chưa đủ"""
    return sum(dien_tich_chong(x, y, o) for o in set(cac_o)) >= so.trung_dien_tich


def trung_nhieu(x, y, cac_o, so):
    """dính tia nếu 1 trong 2 cách báo dính (lấy bên RỘNG hơn): vùng từng ô (trung) hoặc tổng diện tích (trung_hop)"""
    cac_o = list(cac_o); return any(trung(x, y, o, so) for o in cac_o) or trung_hop(x, y, cac_o, so)


class LichNguy:
    def __init__(self, t): self.t = t; self.o = defaultdict(list); self.du_bao = {}     # du_bao[id] = (som, muon, day_chuyen)

    def them(self, o, kh): self.o[o].append(kh)
    def khoang(self, o): return self.o.get(o, ())
    def nguy(self, o, t0, t1=None):
        t1 = t0 if t1 is None else t1
        return any(k.som <= t1 and k.muon >= t0 for k in self.o.get(o, ()))
    def co_nguy(self, o, t): return any(k.muon >= t for k in self.o.get(o, ()))      # ô còn / sẽ nguy từ giờ t
    def sap_nhat(self, o, t):
        """(giây tới lúc nguy sớm nhất còn lại, khoang) hoặc None"""
        ks = [k for k in self.o.get(o, ()) if k.muon >= t]
        if not ks: return None
        k = min(ks, key=lambda k: max(k.som, t)); return max(k.som - t, 0.0), k


def _quet(luoi, c0, r0, tam, qua_thung):
    """-> (ô, k) tia phủ (k = khoảng cách tới tâm, tâm k = 0), [(ô thùng chặn, k)]. qua_thung(ô, k) -> tia có đi tiếp qua thùng này không"""
    phu = [((c0, r0), 0)]; chan = []
    for dc, dr in KE:
        for k in range(1, tam + 1):
            o = (c0 + dc * k, r0 + dr * k); ch = o_luoi(luoi, *o)
            if ch == "1": break
            if ch == "2":
                if qua_thung(o, k): phu.append((o, k)); continue
                chan.append((o, k)); break
            phu.append((o, k))
    return phu, chan


def tinh(ban, tam, so, now):
    lich = LichNguy(now)
    if ban.luoi is None: return lich
    tre_min = lambda k: max(k - 1, 0) * so.tre_lan_min_moi_o
    tre_max = lambda k: max(k - 1, 0) * so.tre_lan_max_moi_o
    ds = [b for b in ban.bong.values() if not b.mat or now - b.t_mat <= so.giu_sau_no]
    som = {}; muon = {}; chuyen = {}; vi_tri = {}
    luoi_cua = {b.id: (b.luoi_no or ban.luoi) if b.mat else ban.luoi for b in ds}      # bóng đã nổ: dùng lưới LÚC nổ (thùng chưa vỡ)
    for b in ds:
        som[b.id], muon[b.id] = ban.du_bao_goc(b, now); chuyen[b.id] = False
        vi_tri[b.id] = [b.o] if not (b.bay and b.x is not None) else [b.o, (int(b.x // 40), int(b.y // 40))]
    pha = defaultdict(dict)                         # pha[ô thùng][nguồn] = giờ sớm nhất thùng có thể vỡ do nguồn đó
    tam_b = {b.id: tam.tam_ne(b.id)[0] for b in ds}
    for _ in range(12):
        doi = False
        for b in ds:
            i = b.id
            for o0 in vi_tri[i]:
                qua = lambda o, k, i=i: any(g < muon[i] + tre_max(k) for s, g in pha.get(o, {}).items() if s != i)
                phu, chan = _quet(luoi_cua[i], o0[0], o0[1], tam_b[i], qua)
                for o, k in chan + [z for z in phu if o_luoi(luoi_cua[i], *z[0]) == "2"]:      # gồm cả thùng tia đi XUYÊN qua: thiếu thì quả thứ hai tưởng thùng còn chắn (19/12)
                    g = som[i] + tre_min(k)
                    if g < pha[o].get(i, 1e18): pha[o][i] = g; doi = True
                for o, k in phu:
                    if k == 0: continue
                    for j in ds:
                        if j.id != i and not j.mat and o in vi_tri[j.id]:
                            g = som[i] + so.tre_lay_min          # dây chuyền: nổ CÙNG NHỊP với bóng gốc (SO_DO.md mục 6), không đợi tia lan tới
                            if g < som[j.id]: som[j.id] = g; chuyen[j.id] = True; doi = True
        if not doi: break
    for b in ds:
        i = b.id; tb = tam.tam_cua(i); chac = bool(tb and tb.chac) and not b.bay
        lich.du_bao[i] = (som[i], muon[i], chuyen[i])
        for o0 in vi_tri[i]:
            qua = lambda o, k, i=i: any(g < muon[i] + tre_max(k) for s, g in pha.get(o, {}).items() if s != i)
            phu, _ = _quet(luoi_cua[i], o0[0], o0[1], tam_b[i], qua)
            for o, k in phu:
                lich.them(o, Khoang(som[i] + tre_min(k), muon[i] + tre_max(k) + so.tia_song + so.bien_tan, i, "day_chuyen" if chuyen[i] else "bong", chac))
    for x in ban.tia:
        lich.them((x.c, x.r), Khoang(now, now + max(x.con, 0.0) + so.bien_tan, -1, "tia_that", True))
    return lich
