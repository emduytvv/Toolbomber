"""(chép từ nao_pro/dich_pro.py ngày 19/12/2026 cho não săn boss; `tsp` = thong_so_boss.json["noi"], `dich` = [boss])
TÍNH ĐÒN từ chỗ ĐỊCH: thả 1 quả ở ô i lúc t thì nổ lúc nào (nối gốc nào), địch nào không thoát kịp. Không đọc game, không bấm.

    td = TinhDon(tsp); td.moi_nhip(ban, tam, san, now, dich, la_minh)    # dich = [{id, x, y, v, h, mien}]
    d = td.don(i, t, suc) -> Don | None                                  # Don.p = tổng xác suất trúng, .w = báo trước (s), .kieu, .goc, .nham
Giờ nổ ở đây là giờ TRUNG VỊ (để nhắm); an toàn của mình do cua_pro.py lo bằng giờ xấu nhất.
"""
from math import exp
from typing import NamedTuple
from duong import BEN, VEC, N, cs, o_cua, phu_nho, tam_px

TRONG = frozenset()


class Don(NamedTuple):
    o: int; t: float; no: float; w: float; p: float; kieu: str; goc: tuple; nham: tuple; som: int      # som: số quả đang nằm bị kéo nổ sớm theo


class TinhDon:
    def __init__(self, tsp): self.ts = tsp; self.bong = []; self.dich = []

    def moi_nhip(self, ban, tam, san, now, dich, la_minh, dac_biet=None):
        ts = self.ts; self.san, self.now, self.dich, self.luoi = san, now, dich, ban.luoi; ds = []
        for b in ban.bong.values():
            if b.mat: continue
            z = tam.tam_cua(b.id); r = (z.tam_uoc or z.tam_ne) if z else 2; i = cs(b.o); ds.append([b.id, i, phu_nho(ban.luoi, i, min(r, 14))[0], max(b.t_dau + ts["no"], now + 0.02) if not dac_biet or b.id not in dac_biet else max(dac_biet[b.id], now + 0.02), b.id in la_minh])
        ds.sort(key=lambda z: z[3])
        doi = True
        while doi:                                                          # dây chuyền đang có sẵn: lan tới khi ổn định (1 lượt thì chuỗi 3 quả trở lên ra giờ sai)
            doi = False
            for a in ds:
                for b in ds:
                    if b[3] > a[3] + 1e-6 and b[1] in a[2]: b[3] = a[3]; doi = True
        ds.sort(key=lambda z: z[3])
        self.bong = ds; self.chay = {cs((x.c, x.r)): now + max(x.con, 0.0) + 0.12 for x in ban.tia}; self.o_bong = {b[1] for b in ds}

    def cum(self, cach=0.25, minh=True):
        """số cụm lệch giờ (cách nhau > `cach` s) đang nằm; minh: chỉ bóng mình"""
        n = 0; cu = -9.0
        for b in sorted(self.bong, key=lambda z: z[3]):
            if (b[4] or not minh) and b[3] < self.now + 10 and b[3] - cu > cach: n += 1; cu = b[3]
        return n

    def no_luc(self, i, t, suc):
        """-> (giờ nổ, [bóng gốc], {id: phủ} mọi quả nổ cùng lúc, số quả bị kéo sớm)"""
        hien = t + self.ts["tre_hien"]; phu = phu_nho(self.luoi, i, suc)[0]; no = hien + self.ts["no"]; goc = []
        for b in self.bong:
            if i in b[2] and b[3] > hien + 0.03 and b[3] < no - 0.05: no = b[3]; break      # bong đã xếp theo giờ nổ
        vung = {0: phu}; som = 0; hang = [phu]
        for b in self.bong:
            if abs(b[3] - no) < 0.03: goc.append(b); vung[b[0]] = b[2]
        while hang:
            p = hang.pop()
            for b in self.bong:
                if b[0] not in vung and b[3] > no and b[1] in p: vung[b[0]] = b[2]; som += 1; hang.append(b[2])
        return no, goc, vung, som

    lan_can = {}
    def vung_no(self, cac_o, t, suc):
        """các ô `cac_o` nổ NGAY lúc t (ô đang có bóng thì bóng đó, ô trống thì quả mới tầm suc), kéo theo chuỗi -> (tập ô có tia, [id bóng nổ theo])"""
        vung = set(); hang = []; theo = []; thay = set()
        for o in cac_o:
            b = next((b for b in self.bong if b[1] == o), None)
            if b is None: hang.append(phu_nho(self.luoi, o, suc)[0])
            else: hang.append(b[2]); thay.add(b[0]); theo.append(b[0])
        while hang:
            p = hang.pop(); vung |= p
            for b in self.bong:
                if b[0] not in thay and b[3] > t and b[1] in p: thay.add(b[0]); theo.append(b[0]); hang.append(b[2])
        return vung, theo

    def danh_gia(self, cac_o, t, w, suc=2):
        """nổ sớm lúc t, địch chỉ thấy trước w giây -> (p tổng xác suất không kịp ra, V mức phủ vùng địch, [id địch], [id bóng nổ theo], vùng)"""
        ts = self.ts; vung, theo = self.vung_no(cac_o, t, suc); p = 0.0; nham = []; cam = set()
        for b in self.bong:
            if b[0] not in theo and b[3] < t + 0.4: cam |= b[2]
        for d in self.dich:
            if d["mien"] > t - 0.05: continue
            x, y = self.cho_dich(d, t - w - self.now); q = self.gio_thoat(x, y, d["v"], -1, vung, cam) if o_cua(x, y) in vung else 0.0
            if q <= 0: continue
            z = self.p_du(w - q)
            if z > 0.1: p += z; nham.append((round(z, 2), d["id"]))
        nham.sort(reverse=True); return p, sum(self.lan_can.get(j, 0.0) for j in vung if j not in cam), [k for _, k in nham], theo, vung

    def cho_dich(self, d, dt):
        """đoán chỗ địch sau dt giây: đi tiếp hướng đang đi tới khi gặp vật cản"""
        x, y, h = d["x"], d["y"], d["h"]
        if h is None: return x, y
        q = d["v"] * min(dt, 0.6); i = o_cua(x, y); dc, dr = VEC[h]; cx, cy = tam_px(i); e = (x - cx) * dc + (y - cy) * dr; con = -e; k = i
        while con < q:
            j = next((j for g, j in BEN[k] if g == h), None)
            if j is None or self.luoi[j] != "0" or j in self.o_bong: break
            con += 40; k = j
        q = min(q, max(con, 0.0)); return x + dc * q, y + dr * q

    def p_du(self, du):
        """xác suất ăn theo DƯ = báo trước - giờ địch cần để ra hết vùng (mon_chung.md, 121 lượt boss: < 0: 33/38; 0-0,1: 15/23; 0,1-0,3: 9/25; > 0,3: 3/35)"""
        b = self.ts["p_du"]
        if du <= b[0][0]: return b[0][1]
        for (a, x), (c, y) in zip(b, b[1:]):
            if du <= c: return x + (y - x) * (du - a) / (c - a)
        return 0.0

    def mep(self, d, vung, cu, no):
        """boss đứng ngoài tia nhưng sát mép lúc nổ; cu: vùng gốc sẵn có (không phải công của quả mới)"""
        x, y = self.cho_dich(d, max(0.0, no - self.now)); c = o_cua(x, y); h = d["h"]
        if c in vung: return 0.0
        ke = [(g, j) for g, j in BEN[c] if self.luoi[j] == "0" and j not in self.o_bong]
        if any(j in cu for _, j in ke): return 0.0
        if h is not None and any(g == h and j in vung for g, j in ke): return self.ts["p_mep_vao"]
        return self.ts["p_mep"] if any(j in vung for _, j in ke) else 0.0

    def o_lai(self, w):
        """tỉ lệ boss còn trong vùng sau khi thấy bóng w giây (đo, boss chạy đủ tốc)"""
        b = self.ts.get("o_lai") or ((0, 0.0),)
        for (a, x), (c, y) in zip(b, b[1:]):
            if w <= c: return x + (y - x) * max(0.0, w - a) / (c - a)
        return 0.0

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
                    if j not in vung and j not in cam:
                        lech = (x - cx) * VEC[h][0] + (y - cy) * VEC[h][1] if b == 1 else 0.0; return max(0.02, (b * 40 - 4 - lech) / v)
            if not moi: return 9.0
            lop = moi
        return 9.0

    def don(self, i, t, suc, truoc=None):
        """quả ở ô i thả lúc t -> Don (p gồm mọi địch) hoặc None nếu không đáng xét"""
        if i in self.o_bong: return None
        ts = self.ts; no, goc, vv, som = self.no_luc(i, t, suc); hien = t + ts["tre_hien"]; w = no - hien; moi = vv[0] if not som else set().union(vv[0], *[p for k, p in vv.items() if k not in {g[0] for g in goc}])
        vung = set().union(*vv.values()); cam = set()
        for b in self.bong:
            if b[0] not in vv and b[3] < no + 0.5: cam |= b[2]
        tong = 0.0; nham = []; het_loi = mep = False; kem = max(ts["kem_min"], exp(-max(0.0, t - self.now) / ts["quen_vi_tri"])); cua_goc = set().union(*[p for k, p in vv.items() if k in {g[0] for g in goc}]) if goc else set()      # kem_min: chưa tới giờ thì vẫn phải lên kế hoạch được
        for d in self.dich:
            if d["mien"] > no - 0.05: continue
            x, y = self.cho_dich(d, hien - self.now); c = o_cua(x, y)
            if c not in vung:
                if w <= ts["w_mep"]:                                        # boss ĐỨNG NGOÀI, sát mép tia lúc nổ: nó hay tự bước vào tia đang cháy (Dark Hero: đang hướng vào 28% của 127 đợt, hướng khác 12% của 421)
                    p = self.mep(d, vung, cua_goc, no) * kem
                    if p > 0.05: tong += p; nham.append((round(p, 2), d["id"])); mep = True
                continue
            q = self.gio_thoat(x, y, d["v"], i, vung, cam)
            if q <= 0: continue
            cu = self.gio_thoat(x, y, d["v"], -1, cua_goc, cam)      # không có quả này thì nó cũng kẹt: không phải công của đòn
            if cu >= q: continue
            if w > 1.6 and q < 9.0: continue                               # nằm đủ giờ mà còn lối: chỉ là lùa
            p = max(self.p_du(w - q), self.o_lai(w)) * kem      # o_lai: kể cả lối ra rộng, boss vẫn có khi chậm chân (đo 33 trận)
            if w > 1.6: p *= 0.5; het_loi = True
            if p > 0.05: tong += p; nham.append((round(p, 2), d["id"]))
        if not nham: return None
        nham.sort(reverse=True); dich_goc = any(not g[4] for g in goc)
        kieu = "mep" if mep else "bit_loi" if het_loi and w > 1.6 else "kich_dich" if dich_goc else "noi_nhieu" if len(goc) + som >= 2 else "noi_1"
        return Don(i, t, no, w, tong, kieu, tuple(g[0] for g in goc), tuple(k for _, k in nham), som)
