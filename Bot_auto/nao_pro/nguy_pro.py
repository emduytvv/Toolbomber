"""Lịch nguy của nao/nguy.py + SỬA 1 LỖI BÁO THIẾU (19/12/2026, dính thật ở 20261219_070251_pro giây 16,2).

Lỗi gốc: `pha` (giờ sớm nhất thùng vỡ, theo từng bóng) chỉ ghi ở nhánh "thùng chặn". Hai quả A, B cùng với tới 1 thùng: xét A trước thì ghi {A}; tới B thì thùng
đã coi là xuyên được (nhờ A) nên B KHÔNG được ghi; quay lại A, chỉ còn chính nó phá thùng đó -> A bị chặn -> ô sau thùng báo SẠCH dù B phá thùng trước rồi tia A đi tiếp.
Sửa: thùng nào tia chạm tới (chặn hay xuyên) đều ghi vào pha. Đưa sang nao/ khi đạt kiểm thì xoá file này.
"""
from collections import defaultdict
from kieu import Khoang, o_luoi
from nguy import LichNguy, _quet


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
                for o, k in chan + [z for z in phu if o_luoi(luoi_cua[i], *z[0]) == "2"]:      # SỬA: thùng tia đi XUYÊN cũng là thùng quả này phá được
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
