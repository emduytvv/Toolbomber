"""2 thứ: hàm don() dùng TinhThe (dưới), và lớp TinhDon (cuối file) = bản gộp của nao_pro/dich_pro.py + nao_boss_moi/tinh_don.py, GIỮ NGUYÊN cách gọi để 2 não chỉ đổi dòng import.

NỐI BOM: thả 1 quả ở ô `o` lúc `t` thì nổ lúc nào (nối gốc nào), ăn ai với xác suất bao nhiêu. Thay cho tinh_don.py (boss) và dich_pro.py (máy). Không đọc game, không bấm, không có ngưỡng.

    d = don(tt, o, t)      # -> Don | None;  d.p = {id: xác suất}, d.tong = tổng;  d.w = báo trước (s);  d.kieu: noi_1 | noi_nhieu | kich_dich | du_gio
    don(tt, o, t, truoc=...)  # chỉ tính phần THÊM so với các bóng đang nằm sẵn (mặc định): địch đằng nào cũng kẹt thì không phải công của quả này
Bỏ kiểu "bit_loi" (đủ giờ mà địch hết lối) của 2 bản cũ: 28 lượt tưởng hết lối, dính thật 1.
2 nửa của xác suất: p_an (đang trong tia mà không ra kịp) và p_vao (đang ngoài mà tự bước vào tia còn cháy 0,76 s)."""
from math import exp
from typing import NamedTuple
from nen_mon import noi_suy, BEN, MAI, TS, VEC, Dich, canh, kip, o_cua, p_an, p_vao, tam_px, trong, vung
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


# ---------------------------------------------------------------- TinhDon: chung 2 não, cùng giao diện 2 bản cũ
class DonNoi(NamedTuple):
    o: int; t: float; no: float; w: float; p: float; kieu: str; goc: tuple; nham: tuple; som: int      # som: số quả đang nằm bị kéo nổ sớm theo


class TinhDon:
    """td = TinhDon(ts, loai="boss" | "may_cuc_kho" | "nguoi");  td.moi_nhip(ban, tam, san, now, dich, la_minh, dac_biet)      # dich = [{id, x, y, v, h, mien, mat?}]
    d = td.don(i, t, suc) -> DonNoi | None      # .p tổng xác suất, .w báo trước, .kieu: noi_1 | noi_nhieu | kich_dich | mep
    ts = thông số của não: tre_hien, no, quen_vi_tri, kem_min (không có = 0), w_mep (không có = 0,6). Xác suất KHÔNG nằm trong ts nữa: lấy số đo chung (thong_so_mon.json con_trong, doi_thu[loai].vao).
    Khác 2 bản cũ: bỏ kiểu "bit_loi" (28 lượt tưởng hết lối, dính 1); xác suất theo 1 đường dư. Giờ nổ là giờ TRUNG VỊ để nhắm, an toàn của mình do cửa từng não lo."""
    lan_can = {}
    def __init__(self, ts, loai): self.ts = ts; self.loai = loai; self.bong = []; self.dich = []

    def moi_nhip(self, ban, tam, san, now, dich, la_minh, dac_biet=None):
        from duong import cs, phu_nho
        ts = self.ts; self.san, self.now, self.dich, self.luoi, self._phu = san, now, dich, ban.luoi, phu_nho; ds = []
        for b in ban.bong.values():
            if b.mat: continue
            z = tam.tam_cua(b.id); r = min((z.tam_uoc or z.tam_ne) if z else 2, 14); i = cs(b.o); ds.append([b.id, i, phu_nho(ban.luoi, i, r)[0], max(b.t_dau + ts["no"] if not dac_biet or b.id not in dac_biet else dac_biet[b.id], now + 0.02), b.id in la_minh, r])
        ds.sort(key=lambda z: z[3]); doi = True
        while doi:                                                        # dây chuyền đang có sẵn: lan tới khi ổn định (1 lượt thì chuỗi từ 3 quả ra giờ sai)
            doi = False
            for a in ds:
                for b in ds:
                    if b[3] > a[3] + 1e-6 and b[1] in a[2]: b[3] = a[3]; doi = True
        ds.sort(key=lambda z: z[3]); self.bong = ds; self.chay = {cs((x.c, x.r)): now + max(x.con, 0.0) + 0.12 for x in ban.tia}; self.o_bong = {b[1] for b in ds}

    def cum(self, cach=0.25, minh=True):
        """số cụm lệch giờ (cách nhau > `cach` s) đang nằm; minh: chỉ bóng mình"""
        n = 0; cu = -9.0
        for b in self.bong:
            if (b[4] or not minh) and b[3] < self.now + 10 and b[3] - cu > cach: n += 1; cu = b[3]
        return n

    def no_luc(self, i, t, suc):
        """-> (giờ nổ, [bóng gốc], {id: phủ} mọi quả nổ cùng lúc, số quả bị kéo sớm)"""
        hien = t + self.ts["tre_hien"]; phu = self._phu(self.luoi, i, suc)[0]; no = hien + self.ts["no"]; goc = []
        for b in self.bong:
            if i in b[2] and hien + 0.03 < b[3] < no - 0.05: no = b[3]; break      # bong đã xếp theo giờ nổ
        vung = {0: phu}; som = 0; hang = [phu]
        for b in self.bong:
            if abs(b[3] - no) < 0.03: goc.append(b); vung[b[0]] = b[2]
        while hang:
            p = hang.pop()
            for b in self.bong:
                if b[0] not in vung and b[3] > no and b[1] in p: vung[b[0]] = b[2]; som += 1; hang.append(b[2])
        return no, goc, vung, som

    def vung_no(self, cac_o, t, suc=2):
        """các ô `cac_o` nổ NGAY lúc t (ô đang có bóng thì bóng đó, ô trống thì quả mới tầm suc), kéo theo chuỗi -> (tập ô có tia, [id bóng nổ theo])"""
        vung = set(); hang = []; theo = []; thay = set()
        for o in cac_o:
            b = next((b for b in self.bong if b[1] == o), None)
            if b is None: hang.append(self._phu(self.luoi, o, suc)[0])
            else: hang.append(b[2]); thay.add(b[0]); theo.append(b[0])
        while hang:
            p = hang.pop(); vung |= p
            for b in self.bong:
                if b[0] not in thay and b[3] > t and b[1] in p: thay.add(b[0]); theo.append(b[0]); hang.append(b[2])
        return vung, theo

    def danh_gia(self, cac_o, t, w, suc=2):
        """nổ sớm lúc t, địch chỉ thấy trước w giây -> (p tổng xác suất không kịp ra, V mức phủ vùng địch, [id địch], [id bóng nổ theo], vùng)"""
        vung, theo = self.vung_no(cac_o, t, suc); p = 0.0; nham = []; cam = set()
        for b in self.bong:
            if b[0] not in theo and b[3] < t + 0.4: cam |= b[2]
        for d in self.dich:
            if d["mien"] > t - 0.05: continue
            x, y = self.cho_dich(d, t - w - self.now); q = self.gio_thoat(x, y, d["v"], -1, vung, cam) if o_cua(x, y) in vung else 0.0
            if q <= 0: continue
            z = self.p_du(w - q, d["v"])
            if z > 0.1: p += z; nham.append((round(z, 2), d["id"]))
        nham.sort(reverse=True); return p, sum(self.lan_can.get(j, 0.0) for j in vung if j not in cam), [k for _, k in nham], theo, vung

    def cho_dich(self, d, dt):
        """đoán chỗ địch sau dt giây: đi tiếp hướng đang đi tới khi gặp vật cản (tối đa 0,6 s)"""
        x, y, h = d["x"], d["y"], d["h"]
        if h is None: return x, y
        q = d["v"] * min(dt, 0.6); i = o_cua(x, y); dc, dr = VEC[h]; cx, cy = tam_px(i); con = -((x - cx) * dc + (y - cy) * dr); k = i
        while con < q:
            j = next((j for g, j in BEN[k] if g == h), None)
            if j is None or self.luoi[j] != "0" or j in self.o_bong: break
            con += 40; k = j
        q = min(q, max(con, 0.0)); return x + dc * q, y + dr * q

    def gio_thoat(self, x, y, v, i, vung, cam):
        """giây ngắn nhất để thân địch ra khỏi mọi ô trong `vung` (cam: ô không trú được: sắp có tia khác); quả mới ở ô i chặn đường. 9 = không lối ra"""
        c = o_cua(x, y)
        if c not in vung and c not in cam: return 0.0
        thay = {c}; lop = [c]; cx, cy = tam_px(c); chay = self.chay; now = self.now
        for b in range(1, 11):
            moi = []
            for a in lop:
                for h, j in BEN[a]:
                    if j in thay or self.luoi[j] != "0" or j in self.o_bong or j == i or chay.get(j, 0) > now + b * 40 / v: continue
                    thay.add(j); moi.append(j)
                    if j not in vung and j not in cam: lech = (x - cx) * VEC[h][0] + (y - cy) * VEC[h][1] if b == 1 else 0.0; return max(0.02, (b * 40 - 4 - lech) / v)
            if not moi: return 9.0
            lop = moi
        return 9.0

    def p_du(self, du, v=265.0):
        """xác suất ăn theo DƯ = báo trước - gio_thoat. gio_thoat đòi ra hẳn thêm 16 px so với lúc đo đường con_trong (tâm qua ranh ô) nên bù 16 / v giây"""
        return noi_suy(TS["con_trong"], du + 16.0 / max(v, 60.0)) * TS["an_neu_con"]

    def mep(self, d, vung, cu, no):
        """địch đứng NGOÀI tia nhưng sát mép lúc nổ: xác suất tự bước vào tia còn cháy, theo loại đối thủ. cu: vùng gốc sẵn có (không phải công của quả mới)"""
        x, y = self.cho_dich(d, max(0.0, no - self.now)); c = o_cua(x, y); g0 = d.get("mat"); g0 = d["h"] if g0 is None else g0
        if c in vung: return 0.0
        ke = [(g, j) for g, j in BEN[c] if self.luoi[j] == "0" and j not in self.o_bong]
        if any(j in cu for _, j in ke): return 0.0
        k = TS["doi_thu"][self.loai]["vao"]; return k["mat"] if any(g == g0 and j in vung for g, j in ke) else k["khac"] if any(j in vung for _, j in ke) else 0.0

    def don(self, i, t, suc, truoc=None):
        """quả ở ô i thả lúc t -> DonNoi (p gồm mọi địch) hoặc None nếu không đáng xét"""
        if i in self.o_bong: return None
        ts = self.ts; no, goc, vv, som = self.no_luc(i, t, suc); hien = t + ts["tre_hien"]; w = no - hien
        if w > 1.6: return None                                           # nằm đủ giờ: chỉ là gốc / lùa, chỗ địch lúc này không nói được gì
        id_goc = {g[0] for g in goc}; vung = set().union(*vv.values()); cua_goc = set().union(*[p for k, p in vv.items() if k in id_goc]) if goc else set(); cam = set()
        for b in self.bong:
            if b[0] not in vv and b[3] < no + 0.5: cam |= b[2]
        tong = 0.0; nham = []; mep = False; kem = max(ts.get("kem_min", 0.0), exp(-max(0.0, t - self.now) / ts["quen_vi_tri"]))      # chưa tới giờ thì vẫn lên kế hoạch được
        for d in self.dich:
            if d["mien"] > no - 0.05: continue
            x, y = self.cho_dich(d, hien - self.now); c = o_cua(x, y)
            if c not in vung:
                if w <= ts.get("w_mep", 0.6):
                    p = self.mep(d, vung, cua_goc, no) * kem
                    if p > 0.05: tong += p; nham.append((round(p, 2), d["id"])); mep = True
                continue
            q = self.gio_thoat(x, y, d["v"], i, vung, cam)
            if q <= 0 or self.gio_thoat(x, y, d["v"], -1, cua_goc, cam) >= q: continue      # không có quả này nó cũng kẹt: không phải công của đòn
            p = self.p_du(w - q, d["v"]) * kem
            if p > 0.05: tong += p; nham.append((round(p, 2), d["id"]))
        if not nham: return None
        nham.sort(reverse=True); kieu = "mep" if mep and len(nham) == 1 else "kich_dich" if any(not g[4] for g in goc) else "noi_nhieu" if len(goc) + som >= 2 else "noi_1"
        return DonNoi(i, t, no, w, tong, kieu, tuple(g[0] for g in goc), tuple(k for _, k in nham), som)
