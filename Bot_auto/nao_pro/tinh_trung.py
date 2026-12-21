"""PHÉP TÍNH TRÚNG DÙNG CHUNG cho ba món kích nổ: Đinh (pin), Phi tiêu (dart), Bóng điều khiển (remote). Bước 3 gói A, 21/12/2026. Không đọc game, không bấm.
Thiết kế: tai_lieu/thiet_ke/pro_tan_cong.md mục C1 (phép tính), C2 (dự đoán hướng: quán tính + hình bàn + bom ép theo MẮT ĐỊCH), C3 (phản xạ là thông số).

    tr = TinhTrung(tsp)                                    # số: thong_so_pro.json["trung"] đè lên MAC_DINH
    kq = tr.tinh(td, mon, cac_o, t_no, t_som, t_thay, suc, mien, chan, bo, giet, px)
      td      TinhDon của nhịp này (bóng đang nằm + giờ nổ, lưới, tia đang cháy, địch [{id, x, y, v, h, mien}])
      cac_o   các ô NỔ lúc t_no (ô đang có bóng thì bóng đó, ô trống thì quả mới tầm suc); kéo theo cả chuỗi nổ lây, cả chuỗi nổ cùng nhịp
      t_no    giờ nổ MUỘN của món (tính trúng dùng biên xấu cho đòn); t_som: giờ nổ SỚM (chỉ để xét khiên / bất tử của địch còn hay hết)
      t_thay  mốc địch bắt đầu THẤY (Bóng điều khiển: lúc HỘP HIỆN, có thể đã qua; Phi tiêu: lúc tiêu rời tay; Đinh: lúc bom hiện trên Đinh)
      mien    {id địch: (giờ hết miễn, "khien" | "bat_tu")};  chan: ô sẽ có vật cản mới (quả sắp đặt);  bo: id địch không tính (sắp dính quả khác);  giet: id địch đã hết Kim
      px      {id địch: giây phản xạ} (thiếu thì lấy phan_xa.may);  nhot: [(id, x, y)] địch đang bị nhốt sẵn (chỉ để ghi lý do)
    kq.P = {id: xác suất trúng}, kq.tong = xác suất trúng ít nhất 1 địch, kq.dat = đạt ngưỡng bấm, kq.ly_do = "" | p_thap | dich_khien | khong_dich, kq.nhanh = nhánh lớn nhất

MÔ HÌNH (C1): từ bây giờ tới t_thay + phản xạ, địch đi theo các NHÁNH dự đoán (ở mỗi tâm ô: thẳng / rẽ / quay / đứng, nhân hình bàn và bom ép theo mắt họ); sau đó né theo đường tốt nhất tính bằng px THÂN
(luật một phần ba: hộp thân 32 x 15 px, dính khi tổng chồng trên các ô đang có tia >= 316 px²). Tia tới sớm hơn mốc phản xạ thì địch
không kịp né: dính hay không là do quán tính. Dư của nhánh = lớn nhất trên các đường né của (giờ tia tới ô - giờ thân rời ô), lấy chỗ hẹp nhất; P = tổng xác suất nhánh x bảng (dư -> dính).
Vị trí địch = x2 / y2 (máy chủ). CHƯA làm (để gói sau): ý định + thói quen từng người (C2.4-5), tự học phản xạ trong trận, đồ tay của địch (Lò xo / Khiên bấm tay sau t_thay).
"""
from typing import NamedTuple
from duong import BEN, VEC, o_cua, phu_nho, tam_px
from kieu import COT, SoDo
import nua_o

TIA_SONG = SoDo().tia_song

MAC_DINH = {
    "bat": True,                                                  # CÔNG TẮC: true = quyết định bấm 3 món theo P của phép tính này; false = quyết định như bản trước (vẫn tính + ghi P)
    "phan_xa": {"may": 0.20, "nguoi": 0.15, "rieng": {}, "khung": [0.08, 0.35]},      # s địch đi tiếp hướng cũ sau khi THẤY rồi mới né. rieng = {tên đối thủ: s} (khung để sau này chỉnh theo từng người). may: chỉnh trên 122 cú món lô 12 + 13 (xem JSON)
    "tre": {"hien_som": 0.05, "kich_som": 0.08, "kich_muon": 0.19, "dinh_som": 0.04, "dinh_muon": 0.12, "dinh_thay": 0.05, "tieu_thay": 0.02,
            "tieu_muon": [0.25, 0.25, 0.25, 0.25, 0.34, 0.38, 0.41, 0.50], "tieu_moi_o": 0.045},      # s. tieu_muon[d] = bấm -> quả cách d ô nổ, biên MUỘN (SO_DO I + 0,05); xa hơn 7 ô: + tieu_moi_o mỗi ô
    "lan_tia": 0.033,                                             # s tia lan mỗi ô
    "than": [15.0, 15.0, 6.2, 29.2],                              # px thân phải đi qua tâm ô tia (phải, trái, xuống, lên) thì hết dính ô đó
    "quan_tinh": {"thang": 1.0, "re": 0.3, "quay": 0.2, "dung": 0.3, "yen": 0.7, "yen_nguy": 0.2},      # trọng số ở mỗi tâm ô (C2.1); yen: đang đứng thì đứng tiếp (xác suất), yen_nguy: đang đứng trong ô họ thấy sắp nổ
    "ep": {"vao_nguy": 0.05, "ve_tru": 3.0, "tam_nhin": 1.6},     # C2.3: hướng dẫn vào ô họ thấy sắp nổ; hướng về chỗ trú gần nhất; bom nổ trong tam_nhin giây thì họ coi là nguy
    "bang_du": [[-0.04, 0.92], [0.0, 0.7], [0.05, 0.4], [0.12, 0.15]], "p_xa": 0.05,      # dư (s) nhỏ hơn mốc -> xác suất dính của nhánh; dư lớn hơn mọi mốc -> p_xa. Thiết kế: dính khi dư < -0,04
    "nguong": {"giet": 0.6, "bao": 0.7},                        # P tối thiểu để bấm: địch đã hết Kim (đòn GIẾT) / còn lớp đỡ (đòn BÀO). Có thể đặt riêng từng món: "nguong": {"dart": {"giet": .., "bao": ..}}
    "boc": ["pin"],                                               # món mà P chỉ BỌC cách cũ (phải qua CẢ P lẫn công thức cũ): Đinh giữ nguyên nhịp xả cũ (co_so 1,25), P chỉ lọc bớt. Món ngoài danh sách: P THAY cách cũ
    "chi_ghi": ["remote"],                                        # món chỉ GHI P, quyết định bấm như bản trước (công tắc riêng từng món: "remote" / "dart" / "pin"); bat = false thì cả ba như vậy. Bóng điều khiển: P lúc ĐẶT chấm kém hơn điểm cũ trên bộ mẫu 40 trận (xem JSON)
    "nhanh_min": 0.03, "re_toi_da": 3,                        # bỏ nhánh nhỏ hơn mức này; tối đa mấy lần quyết định ở tâm ô
    "gom": 0.25,                                                  # s: các nhịp xét liên tiếp cùng món + cùng ô cách nhau không quá mức này thì gộp một dòng pro_xet_mon
    "kq_sau": 0.4,                                                # s sau lúc nổ thì chốt kết quả thật từng địch (pro_mon_kq)
}


def thong_so(tsp):
    """khối `trung` của thong_so_pro.json đè lên MAC_DINH (khoá con là dict thì gộp từng khoá)"""
    c = {k: (dict(v) if isinstance(v, dict) else v) for k, v in MAC_DINH.items()}
    for k, v in (tsp.get("trung") or {}).items():
        if k.startswith("_"): continue
        if isinstance(v, dict) and isinstance(c.get(k), dict): c[k].update({a: b for a, b in v.items() if not a.startswith("_")})
        else: c[k] = v
    return c


class KQ(NamedTuple):
    mon: str; P: dict; tong: float; dat: bool; ly_do: str; vi: dict; nhanh: tuple      # vi = {id: lý do P = 0}; nhanh = (id, xác suất nhánh, ô cuối quãng phản xạ, hướng, dư) của nhánh lớn nhất

    def ghi(self):
        """phần đưa vào sự kiện. Khoá là P_vi ({id: lý do P = 0}, luôn là dict), KHÔNG dùng tên "vi": trong dự án khoá "vi" của mọi sự kiện pro_* là CHUỖI lý do (dien_tap.py, mo_tran.py nối chuỗi với nó)"""
        return dict(P={k: round(v, 2) for k, v in self.P.items()}, tong=round(self.tong, 2), nhanh=self.nhanh, P_vi=dict(self.vi))


RONG = KQ("", {}, 0.0, False, "khong_dich", {}, None)


class TinhTrung:
    def __init__(self, tsp): self.c = thong_so(tsp); self.bat = bool(self.c["bat"])

    # ---- số theo món
    def tieu_muon(self, d):
        b = self.c["tre"]["tieu_muon"]; return b[d] if d < len(b) else b[-1] + self.c["tre"]["tieu_moi_o"] * (d - len(b) + 1)

    def phan_xa(self, ten, la_may):
        """giây phản xạ của một đối thủ: số riêng theo tên (nếu đã ghi) > số chung theo loại; kẹp trong khung"""
        p = self.c["phan_xa"]; v = p["rieng"].get(ten); a, b = p["khung"]
        return min(max(v, a), b) if v is not None else p["may" if la_may else "nguoi"]

    def nguong(self, mon, giet):
        n = self.c["nguong"]; n = n.get(mon) if isinstance(n.get(mon), dict) else n; return n["giet"] if giet else n["bao"]

    # ---- C1.2: giờ tia tới từng ô
    def gio_tia(self, td, cac_o, t_no, suc):
        """-> ({ô: giờ tia tới}, [id bóng nổ theo]). Cả chuỗi nổ lây nổ cùng nhịp t_no; tia lan lan_tia giây mỗi ô tính từ quả gần ô đó nhất"""
        lan = self.c["lan_tia"]; tia = {}; hang = []; theo = []; thay = set()
        for o in cac_o:
            b = next((b for b in td.bong if b[1] == o), None)
            if b is None: hang.append((o, phu_nho(td.luoi, o, suc)[0]))
            else: hang.append((o, b[2])); thay.add(b[0]); theo.append(b[0])
        while hang:
            o, p = hang.pop(); c0, r0 = o % COT, o // COT
            for j in p:
                t = t_no + lan * max(0, abs(j % COT - c0) + abs(j // COT - r0) - 1)
                if t < tia.get(j, 9e9): tia[j] = t
            for b in td.bong:
                if b[0] not in thay and b[3] > t_no and b[1] in p: thay.add(b[0]); theo.append(b[0]); hang.append((b[1], b[2]))
        return tia, theo

    # ---- C1
    def tinh(self, td, mon, cac_o, t_no, t_som, t_thay, suc=2, mien=None, chan=(), bo=(), giet=(), px=None, nhot=()):
        if not td.dich and not nhot: return RONG
        c = self.c; now = td.now; tia, theo = self.gio_tia(td, cac_o, t_no, suc); t_dau = min(tia.values()); luoi = td.luoi; o_bong = td.o_bong; chay = td.chay
        mien = mien or {}; px = px or {}; cam = {}; nguy = None; P = {}; vi = {}; nh = {}; khien = 0
        for b in td.bong:
            if b[0] in theo or b[3] >= t_no + 0.4: continue
            for j in b[2]:
                d = abs(j % COT - b[1] % COT) + abs(j // COT - b[1] // COT)
                cam.setdefault(j, []).append(b[3] + c["lan_tia"] * max(d - 1, 0))
        nen = lambda j: luoi[j] == "0" and j not in o_bong and j not in chan      # địa hình đi được (đường né: ô đang cháy xét riêng theo giờ tắt)
        tu_do = lambda j: luoi[j] == "0" and j not in o_bong and j not in chan and chay.get(j, 0.0) <= now      # đi được + không đang cháy (nhánh quán tính: không ai chạy vào tia)
        for d in td.dich:
            i = d["id"]
            if i in bo: continue
            x, y, v = d["x"], d["y"], max(d["v"], 1.0); t_px = max(t_thay + px.get(i, c["phan_xa"]["may"]), now); t_cuoi = max(min(t_px, t_dau), now); q = v * (t_cuoi - now)      # tia tới trước mốc phản xạ: đi theo quán tính tới lúc tia tới
            if not self._gan(x, y, q + 56.0, tia): continue                    # xa vùng nổ: không tính
            m = mien.get(i) or (d["mien"], "khien")
            if m[0] > t_som - 0.02: vi[i] = m[1]; khien += 1; continue      # C1.7: lúc tia tới còn khiên / bất tử -> P = 0
            if nguy is None: nguy = self._nguy(td, theo, c["ep"]["tam_nhin"])
            p = 0.0; lon = None
            for pn, bx, by, bh in self._nhanh(d, q, nguy, tu_do):
                du = self._du(bx, by, v, t_px, tia, nen, chay, cam); p += self._p_du(du) * pn
                if lon is None or pn > lon[0]: lon = (round(pn, 2), o_cua(bx, by), bh, None if du is None else round(du, 3))
            nh[i] = lon
            if p >= 0.005: P[i] = min(p, 0.99)
        for i, x, y in nhot:                                                 # C1.7: đang bị nhốt sẵn trong vùng -> P = 0 (kích thêm vào bọc là phí)
            if self._gan(x, y, 30.0, tia): vi[i] = "dang_nhot"; khien += 1
        k = 1.0
        for i, p in P.items(): k *= 1.0 - p
        tong = 1.0 - k; dat = any(p >= self.nguong(mon, i in giet) for i, p in P.items()) or tong >= self.nguong(mon, False)
        i = max(P, key=P.get) if P else next(iter(nh), None); lon = (i, *nh[i]) if i is not None and nh.get(i) else None
        return KQ(mon, P, tong, dat, "" if dat else "dich_khien" if khien and tong < 0.3 else "p_thap" if nh else "khong_dich", vi, lon)

    @staticmethod
    def _gan(x, y, r, tia):
        """thân địch cách một ô sẽ có tia không quá r px (tính tới tâm ô, rộng tay)"""
        return any(abs(x - (j % COT * 40 + 20)) < r and abs(y - (j // COT * 40 + 20)) < r for j in tia)

    def _p_du(self, du):
        if du is None: return 0.0
        for g, p in self.c["bang_du"]:
            if du < g: return p
        return self.c["p_xa"]

    @staticmethod
    def _nguy(td, theo, tam_nhin):
        """bản đồ nguy THEO MẮT ĐỊCH: ô của các quả đang nằm sẽ nổ trong tam_nhin giây (đúng giờ riêng + dây chuyền đang thấy), ô đang cháy. Không có quả mình SẮP đặt, không tính việc mình sắp kích"""
        now = td.now; nguy = {j for j, t in td.chay.items() if t > now}
        for b in td.bong:
            if b[3] < now + tam_nhin: nguy |= b[2]
        return nguy

    # ---- C2: các nhánh trong quãng phản xạ
    def _nhanh(self, d, q, nguy, tu_do):
        """-> [(xác suất, x, y, hướng cuối | None)]: địch đi q px kể từ bây giờ. Quyết định ở TÂM Ô (chưa tới tâm thì chưa rẽ được): thẳng / rẽ / quay / đứng (quán tính) x hình bàn (bị chặn = 0)
        x bom ép theo mắt họ (hướng vào ô sắp nổ x vao_nguy; đang ở ô nguy thì hướng về chỗ trú gần nhất x ve_tru)"""
        c = self.c; qt = c["quan_tinh"]; ep = c["ep"]; pmin = c["nhanh_min"]; toi_da = c["re_toi_da"]; ra = []; tru = {}
        x0, y0, h0 = d["x"], d["y"], d["h"]

        def ve_tru(n):
            r = tru.get(n)
            if r is None:
                r = set(); lop = [(j, g) for g, j in BEN[n] if tu_do(j)]; thay = {n}
                for _ in range(4):
                    r = {g for j, g in lop if j not in nguy}
                    if r or not lop: break
                    thay |= {j for j, _ in lop}; lop = [(k, g) for j, g in lop for _, k in BEN[j] if k not in thay and tu_do(k)]
                tru[n] = r
            return r

        def tam(x, y, vao, con, p, sau):
            """đang ở tâm ô (hoặc đang đứng, vao = None): chia nhánh"""
            if con <= 0.5 or p < pmin or sau >= toi_da: ra.append((p, x, y, vao)); return
            n = o_cua(x, y); trong = n in nguy; ds = []; kd = (qt["yen_nguy"] if trong else qt["yen"]) if vao is None else qt["dung"] * (ep["vao_nguy"] if trong else 1.0); tong = 0.0; vt = ve_tru(n) if trong else ()
            for g, j in BEN[n]:
                if not tu_do(j): continue
                k = 1.0 if vao is None else qt["thang"] if g == vao else qt["quay"] if g == vao ^ 1 else qt["re"]
                if j in nguy: k *= ep["vao_nguy"]
                if g in vt: k *= ep["ve_tru"]
                ds.append((g, k)); tong += k
            if not ds: ra.append((p, x, y, None)); return
            if vao is None: pd = kd; he = (1.0 - kd) / tong            # đang đứng: yen là xác suất đứng tiếp
            else: pd = kd / (kd + tong); he = 1.0 / (kd + tong)
            if p * pd >= pmin: ra.append((p * pd, x, y, None))
            cx, cy = tam_px(n)
            for g, k in ds:
                if g == vao or vao is None: di(x, y, g, con, p * k * he, sau + 1)
                else: di(cx, cy, g, con, p * k * he, sau + 1)

        def di(x, y, g, con, p, sau):
            """đang đi hướng g từ (x, y): tới tâm ô kế trên đường thì quyết định tiếp"""
            if p < pmin: return
            n = o_cua(x, y); cx, cy = tam_px(n); dc, dr = VEC[g]; e = (x - cx) * dc + (y - cy) * dr
            if e < -0.5: toi = -e
            else:
                j = next((j for k, j in BEN[n] if k == g), None)
                if j is None or not tu_do(j): tam(x - dc * e, y - dr * e, g, con, p, sau); return      # trước mặt bị chặn: coi như đang ở tâm
                toi = 40.0 - e
            if con < toi: ra.append((p, x + dc * con, y + dr * con, g)); return
            tam(x + dc * toi, y + dr * toi, g, con - toi, p, sau)

        if q <= 0.5: return [(1.0, x0, y0, h0)]
        if h0 is None: tam(x0, y0, None, q, 1.0, 0)
        else: di(x0, y0, h0, q, 1.0, 0)
        # Giữ đúng tỉ lệ giữa các nhánh còn lại, không dồn vào một hướng.
        tong = sum(z[0] for z in ra)
        if not tong: return [(1.0, x0, y0, h0)]
        return [(p / tong, x, y, h) for p, x, y, h in ra] if tong != 1.0 else ra

    @staticmethod
    def _cham(x, y, tia, chay, cam):
        """Mốc đầu thân chồng đủ 316 px² trong lúc đòn nổ. Mỗi ô chỉ cộng một lần."""
        if not tia: return None
        quanh = nua_o.o_than(x, y)
        don = [j for j in quanh if j in tia]
        if len(quanh) == 1 and don:
            return tia[don[0]] if nua_o.chong(x, y, don) >= nua_o.MAC_DINH["dt_dinh"] else None
        if not don and not any(j in chay or j in cam for j in quanh): return None
        moc = {tia[j] for j in don}
        # Ngay khi tâm nổ có thể đã đủ diện tích trên các ô đang cháy,
        # rồi một ô tắt trước khi nhánh xa của chính đòn lan tới thân.
        if chay or cam: moc.add(min(tia.values()))
        # chay của TinhDon đã cộng 120 ms dự phòng. cam dạng tập dùng
        # cho bàn dựng không có giờ, coi như các tia đến cùng đợt.
        khac = {j: cam[j] for j in quanh if j in cam} if isinstance(cam, dict) else {}
        for ds in khac.values(): moc.update(ds)
        for t in sorted(moc):
            co = {j for j in don if tia[j] <= t < tia[j] + TIA_SONG}
            if not co and not any(a <= t < a + TIA_SONG for a in tia.values()): continue
            for j in quanh:
                if (chay.get(j, -9.0) - 0.12 > t or j in cam and
                        (j not in khac or any(a <= t < a + TIA_SONG for a in khac[j]))): co.add(j)
            if nua_o.chong(x, y, co) >= nua_o.MAC_DINH["dt_dinh"]: return t
        return None

    # ---- C1.5: dư của đường né tốt nhất theo px thân
    def _du_doan(self, x, y, h, dai, t, v, tia, chay, cam):
        """Dư trên đoạn thẳng. Mỗi lần một ô bật hoặc tắt tia, xét lại cả tập ô.
        Giữa hai lần mép thân qua ranh, diện tích là hàm bậc nhất của quãng đi.
        Nội suy đoạn chồng >= 316 để không bỏ lọt lúc dính giữa hai tâm."""
        dc, dr = VEC[h]
        dau, cuoi = (x - 16, x + 16) if dc else (y + 4, y + 19)
        sign = dc or dr
        moc = {0.0, dai}
        for a in (dau, cuoi):
            q = (-sign * a) % 40.0
            if q == 0: q = 40.0
            while q < dai:
                moc.add(q); q += 40.0
        diem = [(q, x + dc*q, y + dr*q) for q in sorted(moc)]
        o = {j for _, px, py in diem for j in nua_o.o_than(px, py)}
        lich = []
        for j in o:
            if j in tia: lich.append((j, tia[j], tia[j] + TIA_SONG))
            if j in cam:
                for a in (cam[j] if isinstance(cam, dict) else (min(tia.values()),)):
                    lich.append((j, a, a + TIA_SONG))
            if j in chay and chay[j] - 0.12 > t: lich.append((j, t, chay[j] - 0.12))
        du = 9.0; nguong = nua_o.MAC_DINH["dt_dinh"]
        gio = sorted({m for _, bat, tat in lich for m in (bat, tat)})
        for a, het in zip(gio, gio[1:]):
            if het <= t: continue
            co = {j for j, bat, tat in lich if bat <= a < tat}
            if not co: continue
            q0, dt0 = diem[0][0], nua_o.chong(x, y, co)
            for q, px, py in diem[1:]:
                dt = nua_o.chong(px, py, co)
                if max(dt, dt0) >= nguong:
                    vao = q0 if dt0 >= nguong else q0 + (q-q0)*(nguong-dt0)/(dt-dt0)
                    ra = q if dt >= nguong else q0 + (q-q0)*(nguong-dt0)/(dt-dt0)
                    if t + vao/v < het: du = min(du, a - t - ra/v)
                q0, dt0 = q, dt
        return du

    def _du(self, x, y, v, t0, tia, nen, chay, cam):
        """Tìm lối tới ô sạch. Ô có tia khác vẫn đi xuyên được nếu thân ra kịp."""
        T = self.c["than"]; o = o_cua(x, y); cx, cy = tam_px(o)
        cham = self._cham(x, y, tia, chay, cam)
        if cham is None: return None
        if o not in tia and o not in cam and chay.get(o, 0.0) - 0.12 <= cham and y > cy:
            # Thân còn vắt sang hàng dưới. Lùi trong chính ô đang đứng.
            for q in range(1, int(y - cy) + 2):
                if self._cham(x, y - q, tia, chay, cam) is None:
                    return min(cham - t0 - q/v, self._du_doan(x, y, 3, q, t0, v, tia, chay, cam))
        tot = -9.0; thay = {o: 9.0}; hang = [(o, 0, x, y, t0, 9.0)]
        for i, b, px, py, t, sl in hang:
            if b > 6: break
            if sl <= tot: continue
            cx, cy = tam_px(i)
            for h, j in BEN[i]:
                if not nen(j) or j == o or thay.get(j, -9.0) >= sl: continue
                dc, dr = VEC[h]; a, e = px, py; luc = t; s = sl
                le = py - cy if dc else px - cx
                if abs(le) > 6.0:
                    # Làn chéo bị chặn: về làn trước, cũng phải kiểm đoạn ngang này.
                    g = (2 if le > 0 else 3) if dc else (0 if le > 0 else 1)
                    if not any(k == g and nen(z) for k, z in BEN[j]):
                        q = abs(le) - 6.0
                        s = min(s, self._du_doan(a, e, g ^ 1, q, luc, v, tia, chay, cam))
                        a -= VEC[g][0]*q; e -= VEC[g][1]*q; luc += q/v
                lech = (a-cx)*dc + (e-cy)*dr
                dai = 40.0 - lech; den = luc + dai/v
                # Hộp [x-16,x+16] × [y+4,y+19] chỉ quét hai ô i, j.
                # Một tia duy nhất thì dùng ngay mốc rời tia đơn đã đo.
                hai_o = (-24 <= e-cy <= 1 and lech >= -4) if dc else (abs(a-cx) <= 4 and lech >= (-24 if dr > 0 else -1))
                if hai_o and j not in tia and i not in cam and j not in cam and i not in chay and j not in chay:
                    if i in tia and lech < T[h] and tia[i] + TIA_SONG > luc:
                        s = min(s, tia[i] - luc - (T[h] - lech)/v)
                    tot = max(tot, s)
                    continue
                else:
                    s = min(s, self._du_doan(a, e, h, dai, luc, v, tia, chay, cam))
                if s <= tot or s <= thay.get(j, -9.0): continue
                u, w = a + dc*dai, e + dr*dai
                tro = tia.get(j) if hai_o and j not in cam and j not in chay else self._cham(u, w, tia, chay, cam)
                if tro is None and chay.get(j, 0.0) - 0.12 <= den:
                    tot = s
                else:
                    thay[j] = s
                    hang.append((j, b + 1, u, w, den, s))
        return tot
