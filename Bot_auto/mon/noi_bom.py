"""NỐI BOM: thả 1 quả ở ô `o` lúc `t` thì nổ lúc nào (nối gốc nào), ăn ai với xác suất bao nhiêu. Thay cho tinh_don.py (boss) và dich_pro.py (máy). Không đọc game, không bấm, không có ngưỡng.

    d = don(tt, o, t)      # -> Don | None;  d.p = {id: xác suất}, d.tong = tổng;  d.w = báo trước (s);  d.kieu: noi_1 | noi_nhieu | kich_dich | du_gio
    don(tt, o, t, truoc=...)  # chỉ tính phần THÊM so với các bóng đang nằm sẵn (mặc định): địch đằng nào cũng kẹt thì không phải công của quả này
Bỏ kiểu "bit_loi" (đủ giờ mà địch hết lối) của 2 bản cũ: 28 lượt tưởng hết lối, dính thật 1.
2 nửa của xác suất: p_an (đang trong tia mà không ra kịp) và p_vao (đang ngoài mà tự bước vào tia còn cháy 0,76 s)."""
from typing import NamedTuple
from nen_mon import BEN, MAI, TS, VEC, Dich, canh, kip, o_cua, p_an, p_vao, tam_px, trong, vung
TRE_HIEN = 0.083                                                          # Space -> bóng hiện (SO_DO mục 5)


class Don(NamedTuple): o: int; t: float; no: float; w: float; p: dict; kieu: str; goc: tuple; vung: dict; som: int
Don.tong = property(lambda s: sum(s.p.values()))


def cho_dich(tt, d, dt):
    """chỗ địch sau dt giây nếu đi tiếp hướng đang chạy tới khi gặp vật cản (tối đa 0,6 s: xa hơn thì đoán bừa)"""
    if d.h is None or dt <= 0: return d
    q = d.v * min(dt, 0.6); x, y, i = d.x, d.y, d.o; cx, cy = tam_px(i); dc, dr = VEC[d.h]; con = -((x - cx) * dc + (y - cy) * dr)
    while con < q:
        i = next((j for g, j in BEN[i] if g == d.h), None)
        if i is None or tt.luoi[i] != "0" or i in tt.bong: break
        con += 40
    q = max(0.0, min(q, con)); return Dich(**{**d.__dict__, "x": x + dc * q, "y": y + dr * q})


def gio_no(tt, o, t, suc=None):
    """-> (giờ nổ, ô gốc kéo nó nổ | None). Gốc = bóng đang nằm nổ sớm nhất mà tia tới ô o sau khi quả mới đã hiện"""
    hien = t + TRE_HIEN; no = hien + TS["no_thuong"]; goc = None
    ds = {i: b[0] for i, b in tt.bong.items() if b[0] is not None}                # giờ nổ thật của từng bóng sau khi tính dây chuyền có sẵn
    for i in sorted(ds, key=ds.get):
        for j, k in canh(tt.luoi, i, tt.bong[i][1]):
            if j in ds and ds[j] > ds[i] + 0.033 * max(0, k - 1): ds[j] = ds[i] + 0.033 * max(0, k - 1)
    for i, g in ds.items():
        for j, k in canh(tt.luoi, i, tt.bong[i][1]):
            a = g + 0.033 * max(0, k - 1)
            if j == o and hien + 0.03 < a < no - 0.05: no, goc = a, i
    return no, goc


def don(tt, o, t=None, suc=None, them=True):
    if o in tt.bong or tt.luoi[o] != "0": return None
    t = tt.now if t is None else t; suc = suc or tt.suc; no, goc = gio_no(tt, o, t); hien = t + TRE_HIEN; w = no - hien
    v, theo = vung(tt, o, suc, no); p = {}; goc_v = vung(tt, goc, tt.bong[goc][1], no)[0] if goc is not None else {}; tat = {**v, **{j: min(g, v.get(j, MAI)) for j, g in goc_v.items()}}
    for d in tt.dich:
        if trong(tt, d, no): continue
        c = TS["doi_thu"][d.loai]["lau" if w > 2.7 else "noi_lau"]
        if w > TS["lau_tu"]: q = c["trong"] if d.o in tat else c["ngoai"]; q0 = c["trong"] if d.o in goc_v else c["ngoai"] if goc_v else 0.0
        else: e = cho_dich(tt, d, hien - tt.now); q = p_an(kip(tt, e, tat, hien), e) if e.o in tat else p_vao(tt, e, tat); q0 = (p_an(kip(tt, e, goc_v, tt.now - 9), e) if e.o in goc_v else p_vao(tt, e, goc_v)) if goc_v else 0.0
        if them: q -= q0                                                 # không có quả này thì gốc vẫn nổ: trừ phần nó ăn sẵn (địch đã thấy gốc từ lâu)
        if q > 0.01: p[d.id] = round(min(q, 0.97), 3)
    if not p: return None
    kieu = "du_gio" if w > 1.6 else "kich_dich" if goc is not None and tt.bong[goc][2] is False else "noi_nhieu" if len(theo) + (goc is not None) >= 2 else "noi_1"
    return Don(o, t, no, w, p, kieu, (goc,) if goc is not None else (), v, sum(i != goc for i in theo))
