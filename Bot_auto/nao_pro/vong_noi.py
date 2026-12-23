"""ĐÁNH THEO VÒNG (người dùng 19/12/2026, ưu tiên số 1): mỗi quả gốc phải có quả nối sát nút. Phần tìm vòng là ../mon/vong.py (chung 2 não); ở đây chỉ có TƯ DUY của não chuyên nghiệp: chọn vòng nào, gốc nào, đi đứng ra sao.

  _ke_hoach   chọn 1 vòng cho gốc đang nằm -> self.kh = {no, day, gio, k (quả thứ mấy), o, tha, cho, p, goc, ...}
  _uv_noi     chưa tới giờ thì quanh quẩn chỗ SẠCH quay lại kịp, tới giờ mới vào vùng
  _gia_vong   giá của 1 ô thả GỐC MỚI = có vòng không, phủ được chỗ địch không, lệch giờ với các gốc đang có không. Không có vòng = 0 = không thả
  _dat_vong   đúng ô + đúng giờ thì thả quả nối (cửa an toàn duyệt từng quả)
Không có ngưỡng "địch chắc kẹt mới nối": xác suất chỉ là điểm cộng."""
import time
from nap_mon import nap_mon
vong, _nen = nap_mon("vong", "nen_mon"); Dich, TinhThe = _nen.Dich, _nen.TinhThe
from duong import BEN, MAI, buoc_tu, o_cua, phu_nho, tam_px
from nua_o import o_than
from kieu import COT, O_PX
from dich_pro import Don
T_TRUOC = _nen.TS["vong"]["truoc"]


def tt_dich(tt, td): return td.dich


class VongNoi:
    kh = None; gia_goc = {}; t_goc_cuoi = -9.0; lech = None


    def _tt_chung(self, suat):
        """tình thế theo khuôn chung của mon/ (nhớ trong nhịp)"""
        if self._tt and self._tt[0] == (self.now, suat): return self._tt[1]
        td = self.td; m = self.ban.minh; xa = self.cua.xa
        tt = TinhThe(self.now, self.ban.luoi, m.x, m.y, self.san.v, self.giu_h, self.suc, suat, {b[1]: (None if b[0] in xa else b[3], b[5], b[4]) for b in td.bong}, bay=self.mon.o_bay, tia=td.chay, het_khien=self.cua.het_khien,
                     dich=[Dich(e["id"], e["x"], e["y"], e["v"], e["h"], mien=e["mien"], loai="may_cuc_kho") for e in td.dich])
        self._tt = ((self.now, suat), tt); self._gan = vong.gan_dich(tt, 2) if tt.dich else 0
        return tt
    _tt = None; _gan = 0

    _doan = None
    def _doan_dich(self, suat):
        """mon/vong.Doan của nhịp này: địch sẽ ở đâu lúc quả cuối hiện, còn kịp chạy ra khỏi cả cụm không"""
        if self._doan is None or self._doan[0] != self.now: self._doan = (self.now, vong.Doan(self._tt_chung(suat), {e["id"]: self._gia_dich(e["id"]) for e in self.td.dich}))
        return self._doan[1]

    def _thieu_cua(self, v):
        """số máy đứng gần cửa ra nhiều hơn số cửa bao nhiêu"""
        return max(sum(abs(e["x"] / 40 - .5 - v.ra[0] % COT) + abs(e["y"] / 40 - .5 - v.ra[0] // COT) <= 3 for e in self.td.dich) + 1 - v.so_ra, 0)

    def _gia_dich(self, i):
        """nhốt được máy đã hết kim thì gần như chắc có mạng; máy còn kim thì mới bào được 1 cái"""
        z = self.dich_tt.get(i) or {}; return self.tsp["vong"]["gia_het_kim"] if z.get("cuu", 0) >= self.tsp["cham"]["het_kim"] else 1.0

    def _toi(self, kq, het):
        toi = {}
        for k, v in kq.moi_nut():
            i = k >> 4
            if v[0] < het and (i not in toi or v[0] < toi[i]): toi[i] = v[0]
        return toi

    # ---- GÓI 2 TƯ DUY NỬA Ô (23/12/2026; đề tai_lieu/de_bai/agent_nua_o_goi2.md; công tắc trong khối vong: tha_khe / tron_diem / ra_chac / hen_chac, tắt hết = như cũ) ----
    _the_y = 0.0                                                             # lệch xuống của thế bấm đang nhắm (diem_cho_tha), NaoPro._lac_khe lắc quanh đó
    tron_den = -9.0                                                        # tới giờ này còn đang trốn cụm vừa nối: sân chính cũng tìm chỗ trú theo điểm (NaoPro._tim_tru)
    def _cua_diem(self, f, *a, **k):
        """hỏi cửa f(...) cho QUẢ NỐI: khi vong.tron_diem bật thì sân thử biết chỗ trú theo điểm (cua_pro.SanDiem). Chỉ bọc các lần hỏi của vòng nối, múa / farm / món vẫn như cũ"""
        cua = self.cua
        if not self._g2("tron_diem"): return f(*a, **k)
        cua.diem_bat = True; cua.diem_that = f != cua.duyet_tai
        try: return f(*a, **k)
        finally: cua.diem_bat = cua.diem_that = False

    def _g2(self, ten):
        """công tắc gói 2 có hiệu lực nhịp này không. Chỉ NGOÀI pha farm (sân còn <= thung thùng, cùng mốc với luật nửa ô): đầu trận farm là chính, sân hẹp, lối ra ít"""
        c = self.tsp["vong"]; return bool(c.get(ten)) and self.san.luoi.count("2") <= c["thung"]

    def _bam_con(self):
        """giờ bấm quả cuối tính bằng giây gốc CÒN LẠI: (tới mốc này thì bấm, dưới mốc này thì thôi, từ mốc này mới được bấm sớm khi đợi thêm không lợi) = bam_hien (gốc còn lúc bom HIỆN) + trễ bấm -> hiện ĐANG ĐO.
        Trễ hiện = hien_goc + khứ hồi (tt.mang[0]): máy cũ khứ hồi 36 ms, hiện giữa 68 ms; máy mới 11 ms, 45 ms (lô 24 / 25, 23/12/2026) -> hien_goc 0,034. Không có số khứ hồi (trận giả, phát lại cũ) thì hien_moc. Dư an toàn (cửa) không đổi theo số này"""
        c = self.tsp["vong"]; r = getattr(self.tt, "mang", (0.0,))[0]; h = min(c["hien_goc"] + r, 0.12) if r > 0.002 else c["hien_moc"]; a, b, s = c["bam_hien"]
        return a + h, max(b + h, c["muon_nhat"]), s + h

    def _han_bam(self, kh, tre):
        """giờ bấm muộn nhất của quả kế = tha + tre. tron_diem: quả CUỐI bấm theo ĐỒNG HỒ (gốc còn _bam_con()[1] giây), lịch cũ tính theo lối ra xa thì hết hạn trước mốc đó"""
        c = self.tsp["vong"]; h = kh["tha"] + tre
        return max(h, kh["no"] - self._bam_con()[1]) if self._g2("tron_diem") and kh["k"] == len(kh["day"]) - 1 else h

    _cho_cham = None; vong_hong = {}
    def _qua_dau(self, v):
        """vòng v nhưng chỉ có quả đầu"""
        z = vong.phu(self.ban.luoi, v.day[0], min(self.suc, 15)); G = v.vung & ~v.moi; return v._replace(day=v.day[:1], gio=v.gio[:1], vung=G | z, moi=z & ~G, cuoi=z & ~G)

    def _da_nam(self, kh):
        """mặt nạ vùng các quả của vòng này đã thả rồi"""
        m = 0
        for i in kh["day"][:kh["k"]]: m |= vong.phu(self.ban.luoi, i, min(self.suc, 15))
        return m

    _cho_duyet = None
    def _dau_ban(self):
        """dấu của bàn lúc cửa duyệt lịch dãy 2 quả: bóng nào đang nằm + lệnh đang chờ hiện + lưới. Khác đi thì lịch cũ phải duyệt lại"""
        return (self.ban.luoi, frozenset(b.id for b in self.ban.bong.values() if not b.mat), len(self.cua.cho))

    def _lich_da_duyet(self, v):
        """lịch (g0, g1) cửa đã duyệt cho đúng dãy này, bàn chưa đổi và còn kịp giờ -> tuple | None"""
        z = self.som_hai.get(v.day)
        return z[1] if z and abs(z[0] - v.no) < 0.09 and z[2] == self._dau_ban() and z[1][0] >= self.now + 0.02 else None

    def _nhan_vong(self, tot, lich=None):
        """lich = (g0, g1) dãy 2 quả vừa được cửa duyệt (_lich_hai): dùng ĐÚNG lịch đó. Review lô 6: trước đây _lich_hai đã trả lịch dời sớm rồi ở đây lại trừ số nhớ lần nữa -> duyệt một giờ, bấm giờ khác (lệch 10 ms)"""
        kh = self.kh; now = self.now; c = self.tsp["vong"]
        if not tot: self._bo_vong("khong_muc_tieu") if kh else None
        else:
            x, v, p = tot
            if len(v.day) > 1:
                if lich is not None: self.som_hai = {q: z for q, z in self.som_hai.items() if abs(z[0] - now) < 4}; self.som_hai[v.day] = (v.no, lich, self._dau_ban())
                else: lich = self._lich_da_duyet(v)                       # vòng cũ chọn lại, bàn chưa đổi: giữ nguyên lịch đã duyệt
                if lich is not None: v = v._replace(gio=tuple(lich) + tuple(v.gio[2:]))
            self.kh = {"no": v.no, "day": v.day, "gio": v.gio, "k": 0, "ra": v.ra, "o": v.day[0], "tha": v.gio[0] - (c["som_1"] if len(v.day) == 1 else 0.0), "cho": v.cho, "moi": v.moi, "cuoi": v.cuoi, "v": v, "buoc": buoc_tu(self.san, [v.day[0]], 10), "p": p, "x": x, "goc": v.goc, "tao": kh["tao"] if kh and abs(kh["no"] - v.no) < 0.09 else now}

    def _ke_hoach(self, kq, suat):
        """chia 2 nhịp cho nhẹ: nhịp này tìm mọi vòng + xếp theo điểm rẻ, nhịp sau mới tính xác suất của vài vòng đầu rồi chọn"""
        c = self.tsp["vong"]; now = self.now; kh = self.kh
        if kh and (now > kh["no"] - 0.12 or not any(abs(b[3] - kh["no"]) < 0.09 for b in self.td.bong)): self._bo_vong("het_gio" if now > kh["no"] - 0.12 else "goc_mat"); kh = None
        if kh and now > self._han_bam(kh, c["tre_nhat"]): self._bo_vong("lo_qua_sau" if kh["k"] else "lo_gio"); kh = None      # quả đầu cũng vậy: rút đổi đường mà giữ vòng (lô 6) thì vòng quá giờ bấm phải bỏ, đừng giữ chặn việc khác
        if self.tt.ngung_noi:                                                # DỮ LIỆU CŨ / mạng trễ (review lô 6): dừng nối sát, đang dở vòng thì rút
            if kh: self.vi_don = "du_lieu_cu"; self.t_vi = now; self._bo_vong("du_lieu_cu")
            self._cho_cham = self._cho_duyet = None; return
        if kh and not kh["k"] and len(kh["day"]) > suat: self._bo_vong("thieu_suat"); kh = None      # thiếu suất cho cả dãy (091251 giây 21,33: còn 1 suất mà vẫn bấm quả đầu của dãy 2 bằng điểm cả dãy, tự khoá đường): bỏ, lượt sau chấm lại như vòng MỘT quả
        if kh and kh.get("hoi"):                                             # quả KẾ: hỏi cửa (kể cả tình huống máy thả bom ngay) trước khi bước sang; không được thì rút từ đây, còn nhiều đường hơn
            kh["hoi"] = False; n = kh["k"]; ke = kh["day"][n + 1] if n + 1 < len(kh["day"]) else kh["ra"][0]
            if self.cua.khien_con() < kh["no"] - now + 0.9 and self._hoi_tai(kh["o"], kh["tha"], ke, *((kh["ra"][0], False) if n + 1 < len(kh["day"]) else (kh["ra"][-1], True)), 150) < self.tsp["du_don"]: self.vi_don = "cua_khong_cho_qua_ke"; self.t_vi = now; self._bo_vong("dung_keo")
            elif self.cua.khien_con() < kh["no"] - now + 0.9 and self._tui_lua(self.cua.kq_tai, kh["tha"]): self.vi_don = "tui_lua"; self.t_vi = now; self._bo_vong("dung_keo")      # quả kế chỉ trốn được vào túi lửa cạnh máy: rút từ đây, còn nhiều đường hơn
            return
        if self.mon.kip or suat <= 0 or self.nhe or kh and (kh["k"] or kh["tha"] - now < 0.12): self._cho_cham = self._cho_duyet = None; return
        if self._cho_duyet:
            (t0, tot, st), self._cho_duyet = self._cho_duyet, None; v = tot[1]; ke = v.day[1] if len(v.day) > 1 else v.ra[0]
            if now - t0 > (0.06 if st is None else 0.12): return
            if st is None and not self._vong_kip(v): v2 = None
            elif len(v.day) > 1:                                            # dãy 2 quả: mỗi nhịp chỉ 1 lần hỏi cửa (~2,3 ms), không thì p99 nhịp lên 18-21 ms
                v2, st = self._lich_hai(v, st or (0, 0, None))
                if st is not None: self._cho_duyet = (t0, tot, st); return
            else: v2 = v if self._hoi_tai(v.day[0], v.gio[0], ke, v.ra[-1], True, 130) >= self.tsp["du_don"] else None
            if v2 is None: self.vong_hong = {a: b for a, b in self.vong_hong.items() if b > now}; self.vong_hong[(v.day, round(v.no, 1))] = now + 0.25; self.t_ke = -9.0; self.dem_bac["cua_khong_cho"] = self.dem_bac.get("cua_khong_cho", 0) + 1      # cửa không bao giờ cho thả ở đó: tìm vòng khác
            else: self._nhan_vong((tot[0], v2, tot[2]), v2.gio[:2] if len(v2.day) > 1 else None)
            return
        if self._cho_cham:
            t0, ds = self._cho_cham; self._cho_cham = None
            if now - t0 > 0.06: return
            d = self._doan_dich(suat); tot = None
            for _, v in ds:
                if v.gio[0] < now - 0.02: continue
                dt = d.dt(v); p = d.loi_ich(v, dt)
                if len(v.day) > 1:                                              # dãy 2 quả chỉ ~nửa số lần thả đủ (18 / 39 quả cuối hụt của lô 4 là quả ĐẦU bị bỏ dở): giá = nửa cả dãy + nửa chỉ có quả đầu -> quả đầu vô ích thì đi thẳng tới ô thứ hai hơn
                    v1 = self._qua_dau(v); p = c["du_day"] * p + (1 - c["du_day"]) * max(d.loi_ich(v1, d.dt(v1)), 0.0)
                if p < (c["loi_giu"] if self._g2("hen_chac") and kh and v.day == kh["day"] and abs(v.no - kh["no"]) < 0.09 else c["loi_min"]): continue      # hen_chac: hẹn ĐÃ nhận chỉ bỏ khi điểm tụt hẳn (lô 24: 112 / 126 lần "hết mục tiêu" là hẹn nhận lúc điểm 0,08-0,14, dao động quanh mức nhận); lúc bấm vẫn đòi loi_min
                               # (loi_min) PHẢI CÓ MỤC TIÊU: không làm ai khó chạy ra hơn thì không phải đòn nối, giữ suất
                f = d.phu(v, dt); x = 5 * p + c["phu"] * f - c["it_cua"] * self._thieu_cua(v) + (c["giu"] if kh and v.day == kh["day"] and abs(v.no - kh["no"]) < 0.09 else 0.0)
                if self.vong_hong.get((v.day, round(v.no, 1)), -9.0) > now: continue
                if tot is None or x > tot[0]: tot = (x, v, p)
            cu_ = bool(tot and kh and kh["day"] == tot[1].day and abs(kh["no"] - tot[1].no) < 0.09)
            if cu_ and not kh["k"] and len(tot[1].day) > 1 and self._lich_da_duyet(tot[1]) is None: cu_ = False      # dãy 2 quả đã duyệt mà BÀN ĐỔI (bóng mới, lệnh đang chờ, thùng vỡ) hoặc lịch đã qua: duyệt lại cả hai giờ, không dùng lịch cũ
            if tot and not cu_ and self.cua.khien_con() < tot[1].no - now + 0.9: self._cho_duyet = (now, tot, None); return      # vòng MỚI: nhịp sau hỏi cửa an toàn rồi mới nhận (tách nhịp cho nhẹ)
            self._nhan_vong(tot)
            return
        if self.luot % 3 != 1 or now - self.t_ke < c["nghi"] or not any(T_TRUOC[0] < b[3] - now < T_TRUOC[1] for b in self.td.bong): return
        self.t_ke = now; tt = self._tt_chung(suat); toi = self._toi(kq, now + 2.0); mep = 14 / self.san.v; da = {round(k, 1) for k, n in self.noi_dem.items() if n >= c["toi_da"]}
        con = self._con_tran(); ds = [v for v in vong.tim(tt, toi_da=c["keo_toi_da"], khien_sat=c["khien_sat"]) if v.no - now < con and round(v.no, 1) not in da and not (now < self.cam_goc[1] and abs(v.no - self.cam_goc[0]) < 0.1) and toi.get(v.day[0], MAI) - mep <= v.gio[0] - c["du_toi"]]
        if not ds: self._bo_vong("het_vong") if kh else None; return
        self._toi_ds = (toi, mep); d = self._doan_dich(suat); self._cho_cham = (now, sorted(((d.so_bo(v) + (c["giu"] if kh and v.day == kh["day"] and abs(v.no - kh["no"]) < 0.09 else 0.0), v) for v in ds), key=lambda z: -z[0])[:c["xet"]])

    _toi_ds = ({}, 0.0); som_hai = {}
    def _lich_hai(self, v, st):
        """dãy 2 quả: hỏi cửa cho CẢ HAI giờ trước khi bấm quả đầu (lô 5: 23 / 27 dãy đứt vì cửa không cho quả hai, 15 ca chỉ thiếu 3-21 ms so với biên 0,04 s).
        Không qua thì thử bấm cả dãy sớm hơn 10-30 ms (cách 2 lệnh >= nghi_space, quả đầu vẫn tới kịp); vẫn không qua -> None (vòng 1 quả khác sẽ được chọn). KHÔNG hạ biên 0,04 s.
        Mỗi lần gọi hỏi cửa ĐÚNG 1 lần: st = (thứ tự lần dời, 0 hỏi quả đầu / 1 hỏi quả hai, giờ quả đầu đã qua) -> (vòng, None) xong | (None, None) hỏng | (None, st) nhịp sau hỏi tiếp"""
        du = self.tsp["du_don"]; ns = self.ts["nghi_space"]; toi, mep = self._toi_ds; c = self.tsp["vong"]; k, pha, g_ok = st; som = c["som_hai"]
        s = som[k]; sk, sd = (c["som_kep"], c["som_day"]) if self._g2("tron_diem") else (0.0, 0.0); g1 = v.gio[1] - s - sk; g0 = min(v.gio[0] - s - sk, g1 - ns) - sd      # som_day: từ quả 1 tới lúc bấm được quả 2 thật mất 0,16-0,19 s (lô 24), lịch chỉ chừa ~0,145 s; som_kep: tới ô quả cuối sớm hơn lịch một chút (tới sớm thì đợi, tới muộn 20 ms là cửa đóng)
        # dời CẢ dãy: giữ khoảng cách 2 lệnh của vòng (đủ giờ cho thân tới ô quả hai), không dưới nghi_space
        if g0 < self.now + 0.02 or toi.get(v.day[0], MAI) - mep > g0 - c["du_toi"]: return None, None
        if pha == 0 and g_ok != g0:
            if self._hoi_tai(v.day[0], g0, v.day[1], v.ra[0], False, 130) < du: return None, ((k + 1, 0, g_ok) if k + 1 < len(som) else None)
            return None, (k, 1, g0)
        if self._hoi_tai(v.day[1], g1, v.ra[0], v.ra[-1], True, 150, truoc=[(v.day[0], g0)]) >= du and not self._tui_lua(self.cua.kq_tai, g1):
            if s: self.dem_bac["som_hai"] = self.dem_bac.get("som_hai", 0) + 1
            return v._replace(gio=(g0, g1) + tuple(v.gio[2:])), None
        return None, ((k + 1, 0, g0) if k + 1 < len(som) else None)

    def _tui_lua(self, kq, t):
        """mọi chỗ trốn sau quả sẽ thả lúc t (dư đủ mức cửa) đều là TÚI LỬA: ô sạch mà mọi ô kề đi được cùng cháy đợt này, vào đó là đứng yên ~1 s; VÀ có máy ngay cạnh túi (<= tui_px): nó thả một quả vào ô đang cháy thẳng hàng là nổ lây sau ~0,15 s.
        Kịch bản máy thả của cửa chỉ thử lúc BẤM và 0,2 s sau, ở túi thì phải qua được cả đợt cháy (232748: vào túi H11C10 giây 65,8, máy cách 2 ô thả ở H11C14 giây 66,31, dính 66,65; lúc bấm quả 1 vẫn còn lối trái dư 0,23 s)"""
        c = self.tsp["vong"]; san = self.cua.san_thu
        if not self._g2("tron_diem") or kq is None or not kq.sach or san is None: return False
        nong = lambda i: any(a < t + 0.9 and b > t for a, b in san.khoang[i]); r = getattr(san, "tru", None); tui = []
        for j in kq.sach:
            if kq.du(j) < self.tsp["du_don"] or kq.sach[j] > t + 0.9: continue      # tới sau 0,9 s = đợi đợt cháy tắt rồi mới đi: không phải lối trốn đợt này
            o = j + (COT if r["loai"] == "duoi" else 0 if r["loai"] == "o_ben" else r["s"]) if r is not None and kq.khoa_sach[j] == j * 16 + 14 else j      # điểm trú lệch: ô sạch mà thân dựa sang
            if any(san.di[k] and k not in san.bong and not nong(k) for _, k in BEN[o]): return False
            tui.append(tam_px(o))
        return bool(tui) and any(abs(e["x"] - a) + abs(e["y"] - b) <= c["tui_px"] for e in self.td.dich for a, b in tui)

    def _ra_bi_khoa(self, x, y, con):
        """vong.ra_chac: thả quả này xong (sân thử cua.san_thu) mà lối ra tốt nhất MỎNG (dư < du_ra) và có máy gần kịp tới một ô để thả 1 quả làm mình hết đường không: ô nằm ngay trên lối ra, hoặc ô sắp nổ mà tia nổ lây quét tới chỗ trốn.
        _may_tai_cho chỉ thử chỗ máy đang đứng và chỗ nó đi THẲNG sau 0,2 s; ở đây thử mọi ô nó tới kịp trong toi_ra giây (125856 giây 96,87, 152905 giây 97,9, 152551 giây 151,24: thả lúc dư 0,03-0,15 s, máy rẽ vào đúng lối)"""
        c = self.tsp["vong"]; cua = self.cua; kq = cua.kq_thu; san = cua.san_thu
        if not kq or not kq.sach or san is None: return False
        j = max(kq.sach, key=kq.du)
        if kq.du(j) >= c["du_ra"]: return False
        if kq.du(j) < c["du_ra_min"] and any(abs(e["x"] - x) + abs(e["y"] - y) <= c["gan_ra_min"] for e in self.td.dich): return True      # dư chỉ vừa đủ mức cửa đòi (0,04) mà có máy gần: trễ một nhịp hay máy thả đâu đó là hết
        i0 = o_cua(x, y); loi = [p[0] for p in kq.duong(j) if p[0] != i0][:4]; tru = {j, *loi[-1:]}; han = min(con, c["toi_ra"]); ung = []
        for e in self.td.dich:
            if abs(e["x"] - x) + abs(e["y"] - y) > c["gan_ra"]: continue
            h = self.tam.may.get(e["id"]); tam = min(h.tam if h else 8, 14); v = max(e["v"], 60.0)
            for p, _ in buoc_tu(san, [o_cua(e["x"], e["y"])], 3).items():
                a, b = tam_px(p); t = max(abs(e["x"] - a) + abs(e["y"] - b) - 20, 0.0) / v      # tới MÉP ô là thả được
                if t > han or p == i0: continue
                if p in loi or san.khoang[p] and san.khoang[p][0][0] - self.now < 1.0 and tru & set(phu_nho(san.luoi, p, tam)[0]): ung.append((t, p, tam))
        qua = {p[0]: p[1] for p in kq.duong(j)}
        for t, p, tam in sorted(ung)[:4]:
            tp = self.now + t + 0.05
            if p in qua and qua[p] < tp and p != j: continue                 # mình đi qua ô đó trước khi nó kịp thả
            s = cua.san_them(san, p, tp, tam); k = s.tim(x, y)
            if not k.sach and not s.tim(x, y, cho=9.0, qua=True).sach: return True
        return False

    def _bi_bit_cuoi(self, con):
        """quả CUỐI (cực sát nên chỉ còn 1 lối dư là thường): có máy nào kịp tới / thả bom vào ô thoát trước khi mình qua không. Mình qua ô đó sau ~0,15 s"""
        kq = self.cua.kq_thu
        if not kq or not kq.sach: return True
        j = max(kq.sach, key=kq.du); ra = [p[0] for p in kq.duong(j)][:3]; q = self.tsp["vong"]["toi_bit"]
        r = getattr(self.cua.san_thu, "tru", None)
        if r is not None and kq.khoa_sach[j] == j * 16 + 14: ra += [i for i in o_than(*r["P"]) if i not in ra]      # chỗ trốn là điểm trú: xét cả ô bên / ô dưới mà thân lấn sang (soi 1 mục 7)
        return any(min(max(abs(e["x"] - (i % COT * 40 + 20)), abs(e["y"] - (i // COT * 40 + 20))) for i in ra) <= 20 + e["v"] * q for e in self.td.dich if e["mien"] < self.now + 9)

    def _het_cua(self, x, y):
        """số cửa ra khác nhau (ô bước đầu) sau khi thả <= số máy đang ở trong tầm bịt: 2 máy 2 cửa là kẹt (123313 giây 45,5; 124255 giây 65,0; 124610 giây 120,5: hết đường ngay sau quả 2-3)"""
        kq = self.cua.kq_thu
        if not kq or not kq.sach: return True
        i0 = o_cua(x, y); cua = {kq.buoc_dau(j) for j in kq.sach if kq.du(j) >= 0.03} - {None, i0}; gan = sum(abs(e["x"] - x) + abs(e["y"] - y) <= self.tsp["vong"]["gan_bit"] for e in self.td.dich)
        return gan > 0 and len(cua) <= gan

    def _bo_vong(self, vi):
        self._bo_lech(vi)
        kh = self.kh; self.kh = None
        if kh and kh["k"] and vi in ("rut", "dung_keo", "lo_qua_sau", "du_lieu_cu"): self.cam_goc = (kh["no"], self.now + 0.8)      # đã rút khỏi gốc này thì đi ra hẳn, đừng lập vòng mới cho chính nó (224704 giây 119,4: lập lại, quanh quẩn cạnh máy, hết đường)
        if kh: self.sk("pro_vong", gio=round(self.ban.mau.gio, 2), vi=vi, tha=kh["k"], du=len(kh["day"]), o=kh["o"], p=round(kh["p"], 2), x=round(kh["x"], 2), bac=self.vi_don if self.now - self.t_vi < 0.3 else "")
    t_vi = -9.0; cam_goc = (-9.0, -9.0); t_dong = (-9.0, -9.0)

    def _the_noi(self, i, j, sau, cuoi, ex=0.0):
        """THẾ BẤM quả nối ở ô i khi đi tiếp sang ô kề j rồi tới ô sau (vong.tha_khe, tư duy đánh luật 1 + 4) -> (lệch ngang, lệch xuống) so với tâm ô i.
        Đi tiếp NGANG: giữ khe hàng (lệch xuống the[1]) khi hàng dưới trống. Đi tiếp DỌC: giữ khe cột (lệch ngang the[0]) về phía sẽ rẽ ra; không biết phía thì giữ phía đang lệch. Quả CUỐI thì ở GÓC phía lối ra. Ô bên / ô dưới bị chặn: trục đó về tâm như cũ"""
        c = self.tsp["vong"]; q = c["lech_dung"]; X, Y = c["the"]; san = self.san; mo = lambda k: 0 <= k < 195 and san.di[k] and k not in san.bong
        dc, dr = j % COT - i % COT, j // COT - i // COT
        if abs(dc) + abs(dr) != 1: return 0.0, 0.0
        if dc: return dc * (X if cuoi else q), Y if mo(i + COT) and mo(j + COT) and (sau is None or sau // COT >= j // COT) else 0.0
        s = 0 if sau is None else sau % COT - j % COT; ds = [s] if s in (1, -1) else ([1, -1] if ex > 0 else [-1, 1])
        if cuoi and abs(ex) >= 8 and ex * s < 0:                             # đang ở khe phía BÊN KIA lối ra: phía này cũng thoát được thì khỏi băng qua tâm (28 px, ~0,09 s; 152905 giây 146,71)
            k = 1 if ex > 0 else -1; o = j + k
            if 0 <= i % COT + k < COT and mo(i + k) and mo(o) and not any(a < self.now + 0.6 and b > self.now for a, b in san.khoang[o]): ds = [k, s]
        for s in ds:
            if 0 <= i % COT + s < COT and mo(i + s) and mo(j + s): return s * X, dr * q
        return 0.0, dr * q

    def _hoi_tai(self, o, t, ke, sau, cuoi, xa, truoc=()):
        """hỏi trước cửa cho quả nối ở ô o lúc t (CuaPro.duyet_tai) -> dư. tha_khe: hỏi từ thế bấm ở khe / góc, thiếu dư thì hỏi thêm từ chỗ cũ (gần giữa ô); lúc tới nơi cửa thả vẫn duyệt từ chỗ thân thật"""
        may = self._may_tai_cho(*tam_px(o), xa); f = self.cua.duyet_tai; d = self._dung_noi(o, ke, sau, cuoi)
        if d is None: return self._cua_diem(f, o, t, ke, may, truoc=truoc)
        du = self._cua_diem(f, o, t, ke, may, truoc=truoc, dung=d)
        return du if du >= self.tsp["du_don"] else max(du, self._cua_diem(f, o, t, ke, may, truoc=truoc))

    def _con_giu_the(self, i0):
        """còn lắc dọc ở khe được để đợi thêm không: ô trên có bom / tường thì phím lên bị trượt ngang, cửa bác sat_ranh mãi (152551 giây 150,91: quả 1 nằm ngay ô trên) -> bấm luôn lúc đang chạy qua"""
        return not self._g2("tha_khe") or i0 >= COT and self.san.di[i0 - COT] and i0 - COT not in self.san.bong

    def _dung_noi(self, i, j, sau, cuoi):
        """chỗ đứng (px) mà cửa hỏi trước dùng cho quả nối ở ô i; None = mặc định của duyet_tai (lệch 9 px về phía j)"""
        if not self._g2("tha_khe"): return None
        x, y = tam_px(i); a, b = self._the_noi(i, j, sau, cuoi); return x + a, y + b

    def diem_cho_tha(self, i0):
        """đang đứng trong ô nối: chỗ đứng trong ô = lệch sẵn về phía đi tiếp (ô nối kế, hoặc lối ra) để quãng chạy còn lại ngắn nhất; vẫn trong biên chắc ô"""
        kh = self.kh; j = kh["day"][kh["k"] + 1] if kh["k"] + 1 < len(kh["day"]) else kh["ra"][0]; q = self.tsp["vong"]["lech_dung"]
        if self._g2("tha_khe"):
            m = self.ban.minh; cx, cy = tam_px(i0); cuoi = kh["k"] == len(kh["day"]) - 1; ra = kh.get("ra") or (None,); sau = (ra[1] if len(ra) > 1 else None) if cuoi else ra[0] if ra[0] is None or ra[0] % COT != j % COT else ra[-1]
            ax, ay = self._the_noi(i0, j, sau, cuoi, m.x - cx); self._the_y = ay; con = (kh["no"] - self._bam_con()[0] if cuoi else kh["tha"]) - self.now
            if (abs(cx + ax - m.x) + abs(cy + ay - m.y)) / max(self.san.v, 60.0) > max(con, 0.0) + 0.03:      # không kịp căn vuông góc: giữ nguyên lệch đang có, chỉ dồn về phía đi tiếp
                if j // COT == i0 // COT: ay = min(max(m.y - cy, -9.0), 12.0)
                else: ax = min(max(m.x - cx, -17.0), 17.0)
            return cx + ax, cy + ay
        return (i0 % COT * 40 + 20 + (j % COT - i0 % COT) * q, i0 // COT * 40 + 20 + (j // COT - i0 // COT) * q) if abs(j % COT - i0 % COT) + abs(j // COT - i0 // COT) == 1 else None

    def _sat_noi(self):
        """sắp tới giờ thả quả nối: đừng thả gì khác (Space vừa bấm là phải nghỉ 0,12 s, lỡ giờ nối), đừng quét việc khác"""
        return self.kh is not None and (self.kh["k"] > 0 or -0.12 < self.kh["tha"] - self.now < 0.2)

    def _vong_kip(self, v): return True                                      # thân tới ô đầu của vòng sắp nhận có kịp giờ bấm không (NaoRay hỏi ray; ở đây bộ tìm đã lọc theo giờ tới của ô)
    def _toi_noi(self, kq, i, kh):
        """giờ sớm nhất bấm được ở ô nối i | None = không kịp"""
        mep = 14 / self.san.v; nd = [v[0] for k, v in kq.moi_nut() if k >> 4 == i and v[0] < kh["tha"] + self.tsp["vong"]["tre_nhat"] + mep]      # thả được từ lúc qua mép ô ~5 px, không cần tới tâm
        return max(min(nd) - mep, self.now) if nd else None

    def _uv_noi(self, kq, nen, ds):
        kh = self.kh
        if not kh: return
        c = self.tsp["vong"]; now = self.now; tn = c["tre_nhat"]
        if kh["k"] and self.cua.khien_con() < kh["no"] - now + 0.9:            # đang đứng trong vùng sắp nổ: mỗi nhịp xem còn dư bao nhiêu, mỏng hoặc quá giờ quả kế là RÚT, không cố quả nữa
            du = max((kq.du(j) for j in kq.sach), default=0.0)                  # 132145 giây 77,8 và 132359 giây 84,7: cố chờ quả 3 thêm 0,1 s -> hết đường, dính
            if self._g2("tron_diem") and du < c["du_rut"]: du = max([du] + [r["du"] for r in self._tru_o.values()])      # chỗ trú theo điểm của sân chính (rút khỏi kq lúc chọn việc)
            if du < c["du_rut"] or now > self._han_bam(kh, c["tre_cuoi"]): self._bo_vong("rut"); return
        d = self.d; i = kh["o"]; T = O_PX / self.san.v; t = self._toi_noi(kq, i, kh)
        if t is not None:
            ranh = kh["tha"] - t                                # giây rảnh nếu chạy thẳng vào ngay bây giờ
            if kh["k"] or ranh <= c["vao_som"] or kh["tha"] - now < 0.15:
                ds.append((nen.get(i, 0.0) + d["co_viec"] + d["noi"] * (0.7 + 0.3 * min(max(kh["x"], 0.0), 2.0)) + 3.0 + (c["do_dang"] if self._g2("hen_chac") and kh["k"] and not any(z[1] == "cham" for z in ds) else 0.0), "noi", i, f"vòng: nối {kh['k'] + 1}/{len(kh['day'])}, gốc còn {kh['no'] - now:.2f} s, kẹt {kh['p']:.2f}", (0, t, kh["no"], max(t, kh["tha"])))); return
        for k, z in enumerate(ds):                                          # chưa tới giờ: làm gì cũng được miễn quay lại kịp; đứng chờ thì chờ ở ô sạch gần ô nối
            if z[1] in ("cho", "mua", "farm", "nhat") and z[2] in kq.sach:
                b = kh["buoc"].get(z[2], 12); tre = kq.sach[z[2]] + b * T * 1.15 - kh["tha"]
                if tre > 0: ds[k] = (z[0] - c["xa"] * min(tre / 0.25, 1.0), *z[1:])
                elif z[1] == "cho": ds[k] = (z[0] + c["gan_cho"] / (1 + b), *z[1:])

    # ---- gốc mới ----
    def _gia_vong(self, i, t, g, suat):
        """hệ số 0..~1,6 của 1 ô thả gốc: 0 = không có vòng nào. Nhớ nho_goc giây; mỗi nhịp chỉ tính thêm 1-2 ô"""
        c = self.tsp["vong"]; r = self.gia_goc.get(i)
        if r and self.now - r[0] < c["nho_goc"]: return r[1]
        if self.so_tinh >= c["moi_nhip"] or self.luot % 3 == 1 or self._cho_cham or time.perf_counter() - self.t_dau_nhip > c["tran"]: return r[1] if r else None
        self.so_tinh += 1; tt = self._tt_chung(suat); ds = vong.tim(tt, goc=[(i, max(t, self.now))])
        if self.tsp["mua"]["cham_goc"]: x = 1.0 if ds else 0.0; self.gia_goc[i] = (self.now, x); return x      # chỉ hỏi CÓ vòng nào không; đáng bao nhiêu đã chấm ở goc.py
        x = max((c["nen_goc"] + c["keo_goc"] * (len(v.day) - 1) + c["dich_goc"] * min(bin(v.moi & self._gan).count("1"), 10) / 10 for v in ds if v.moi & self._gan), default=0.0); self.gia_goc[i] = (self.now, x); return x

    def _gia_goc(self, i, t, g, suat):
        """giá thả gốc mới ở ô i lúc t = phủ quanh địch (g) x có vòng nối x lệch giờ với gốc đang có"""
        l = self._lech_gio(t)
        if l <= 0 or g <= 0 or any(abs(a - i % COT) + abs(b - i // COT) < 3 for a, b in self.gian): return 0.0      # địch vừa thoát nhốt, đang bất tử: giãn ra rồi mới đánh tiếp
        x = self._gia_vong(i, t, g, suat); return (g * l if self.tsp["mua"]["cham_goc"] else g * x * l) if x else 0.0

    def _lech_gio(self, t):
        """gốc thả lúc t nổ lệch các gốc đang có bao nhiêu: sát nhau quá thì không kịp nối cả hai"""
        no = t + 0.09 + self.tsp["no"]; g = min((abs(b[3] - no) for b in self.td.bong if b[4]), default=9.0); a, z = self.tsp["vong"]["lech"]; return min(max((g - a) / (z - a), 0.0), 1.0)

    # ---- thả ----
    def _dat_vong(self, x, y, h, i0, suat, n):
        """-> (n, Space?, lý do) hoặc None nếu chưa phải lúc"""
        kh = self.kh; c = self.tsp["vong"]; now = self.now
        if not kh or i0 != kh["o"] or not kh["tha"] - (c["som_cuoi"] if kh["k"] == len(kh["day"]) - 1 else c["som"]) <= now <= self._han_bam(kh, c["tre_nhat"]): return None
        no, goc, _, som = self.td.no_luc(i0, now, self.suc)
        if not goc or abs(no - kh["no"]) > 0.09: return None
        if not kh["k"] and len(kh["day"]) > suat: self.vi_don = "thieu_suat"; self.t_vi = now; self._bo_vong("thieu_suat"); return n, False, "thieu_suat"      # suất vừa mất ngay trước lúc bấm: không bấm quả đầu của dãy bằng điểm cả dãy
        if self.bac_dat[0] == i0 and now - self.bac_dat[1] < 0.012: return n, False, self.bac_dat[2]
        loi = kh["p"]; cuoi = kh["k"] == len(kh["day"]) - 1
        nl = self.cua.nl
        td = bool(self._g2("tron_diem")); lech = cuoi and not td and self._san_sang_lech(i0, x, y, h, no)
        if lech:
            self.cua.lech_o = (i0, self.lech["s"], None)
            try:
                ok, vi, du = self.cua.duyet_don(x, y, h, suat, lech=True)
                lech = ok and self._lech_goc()
            finally:
                self.cua.lech_o = None
        if not lech:
            ok, vi, du = self._cua_diem(self.cua.duyet_don, x, y, h, suat)
            if self._g2("tha_khe") and vi.startswith("o_ke"): vi = "sat_ranh"      # đang chạy qua gần ranh, bom có thể rơi ô bên mà ô bên thì bí: chưa bấm ở NHỊP NÀY, đừng rút cả vòng (153220 giây 94,34: ô nối đúng còn dư 0,23 s)
        if ok and no - now < c["muon_nhat"]: ok, vi = False, "qua_muon"
        if ok and not (kh["k"] and not cuoi):                               # nhìn lại địch NGAY lúc bấm quả đầu và quả cuối (bóng hiện sau ~75 ms nên gần như chắc chỗ nó đứng): hết mục tiêu thì giữ suất, đợi trong cửa sổ bấm xem nó có quay lại
            d = self._doan_dich(suat); dt = 0.075 if cuoi else d.dt(kh["v"]); loi = d.loi_ich(kh["v"], dt, self._da_nam(kh))      # quả sau không hưởng điểm của quả trước (C 42,13: 0,11 -> 0)
            if loi < c["loi_min"]:
                ok, vi = False, "mat_muc_tieu"
                if td and kh["k"] and self.cua.khien_con() < no - now + 0.9 and (du < c["du_doi"] or any(abs(e["x"] - x) + abs(e["y"] - y) <= c["gan_bit"] for e in self.td.dich)):      # đang đứng trong vùng sắp nổ đợi địch QUAY LẠI: dư đã mỏng hoặc máy đang ở gần (tầm bịt lối) thì đi ngay lúc còn chọn được lối, đừng đợi tới khi cửa đóng (232748 giây 65,58-65,71: dư 0,17 -> 0,01 s, chỉ còn lối vào túi lửa)
                    self.vi_don = vi; self.t_vi = now; self.dem_bac[vi] = self.dem_bac.get(vi, 0) + 1; self._bo_vong("dung_keo"); return n, False, vi
        if ok and cuoi and du > c["du_sat"] + 0.05 and self.cua.khien_con() <= 0 and any(abs(e["x"] - x) + abs(e["y"] - y) < 70 for e in self.td.dich) and self._bi_bit_cuoi(no - now):      # còn phải đợi lâu mà máy đang đứng ngay cửa ra: đi luôn, đừng đợi trong vùng (224349 giây 108,2)
            self.vi_don = "may_canh_cua"; self.t_vi = now; self.dem_bac["may_canh_cua"] = self.dem_bac.get("may_canh_cua", 0) + 1; self.cam_goc = (kh["no"], now + 0.3); self._bo_vong("dung_keo"); return n, False, "may_canh_cua"
        if ok and cuoi and du > c["du_sat"]:
            # Chưa chắc góc thì vẫn dùng chính dư và lịch của cửa thường.
            doi = no - now - self.tsp["tre_hien"] > c["w_min"] if not td else no - now > self._bam_con()[0] and (no - now > self._bam_con()[2] or self._con_giu_the(i0) and d.loi_ich(kh["v"], dt + 0.04, self._da_nam(kh)) >= loi)   # tron_diem: có chỗ trốn thì bấm theo ĐỒNG HỒ, dư chỉ trả lời được hay không (dư sắp hết thì đã bấm ở nhánh du <= du_sat)
            if lech:
                doi = self._con_lech(no) - self.tsp["tre_hien"] > max(nl["hien_truoc"], nl["hien_min"]) + nl["nhip_max"]
                # Gần lịch thường, nếu đợi thêm một quãng chốt ô sẽ mất mục tiêu thì bấm ngay.
                if doi and kh["tha"] - now <= nl["quyet"][1]:
                    doi = d.loi_ich(kh["v"], dt + nl["quyet"][1], self._da_nam(kh)) >= c["loi_min"]
            if self.lech and self.lech["t_bam"] is None:
                han = c["tre_cuoi"] if kh["k"] else c["tre_nhat"]
                doi &= now + nl["nhip_max"] < kh["tha"] + han
            if doi: return n, False, "doi_sat"
        if ok: vi = self._cua_diem(self._duyet_sau, i0, x, y, no, self.tsp["thoat"]["vong"], kh["k"], "vong"); ok = not vi     # cửa chung mọi nhánh, áp cho TỪNG quả kể cả quả đầu
        if ok and self._g2("ra_chac") and self.cua.khien_con() < no - now + 0.9 and self._cua_diem(self._ra_bi_khoa, x, y, no - now): ok, vi = False, "ra_mong"
        if ok and not cuoi and self.cua.khien_con() < no - now + 0.9:        # còn định kéo thêm: phải dư thật, máy gần không bịt hết cửa được
            if du < c["du_keo"]: ok, vi = False, "du_mong"
            elif kh["k"] and self._het_cua(x, y): ok, vi = False, "may_bit_het_cua"
        if not ok and kh["k"] and self.cua.khien_con() < no - now + 0.9 and vi not in ("qua_muon", "mat_muc_tieu", "sat_ranh"):      # đã ở trong vùng mà bị bác vì sống còn: RÚT ngay, không đợi quả nữa
            self.vi_don = vi; self.t_vi = now; self.dem_bac[vi] = self.dem_bac.get(vi, 0) + 1; self._bo_vong("dung_keo"); return n, False, vi
        if not ok and vi == "khong_co_o_tru" and no - now < 0.45 and self.cua.khien_con() <= 0:      # cửa đã đóng thì chỉ đóng thêm: 2 nhịp liền là rời ô ngay, đừng nán chờ (diễn tập hạt 253)
            if self.t_dong[0] == kh["no"] and 0.006 < now - self.t_dong[1] < 0.06: self.vi_don = vi; self.t_vi = now; self.cam_goc = (kh["no"], now + 0.5); self._bo_vong("cua_dong"); return n, False, vi
            if self.t_dong[0] != kh["no"] or now - self.t_dong[1] >= 0.06: self.t_dong = (kh["no"], now)
        if not ok: self.bac_dat = self.bac_dat if vi == "sat_ranh" else (i0, now, vi); self.vi_don = vi; self.t_vi = now; self.dem_bac[vi] = self.dem_bac.get(vi, 0) + 1; return n, False, vi      # sat_ranh không nhớ: đứng nhích qua lại 2 nhịp 1 vòng thì nhịp tốt luôn rơi vào lúc còn nhớ, đứt oan cả vòng
        if lech and self._con_lech(no) < nl["hien_min"] + self.tsp["tre_hien"]:
            # Duyệt đường mất lâu. Thử lại đúng một lần bằng cửa thường, không mượn lối góc.
            self._bo_lech("tre_gui")
            return self._dat_vong(x, y, h, i0, suat, n)
        d_ = self._doan_dich(suat); K = len(kh["day"]); d = Don(i0, now, no, no - now - self.tsp["tre_hien"], kh["p"], f"vong{K}", tuple(g[0] for g in goc), (), som)
        if lech: self._lech_bam(i0, x, y, h, no, du, [g[0] for g in goc])    # ghi pro_tha_lech + nhớ để giữ yên / lướt ra góc và ghi kết quả thật
        else:
            self._bo_lech("dat_thuong", "chua_yen" if h is not None or self.cua.giu is not None else "khong_du_goc")
        o = [o_cua(e["x"], e["y"]) for e in self.td.dich]; self.sk("pro_vong_tha", k=kh["k"] + 1, K=K, sach=sum(kh["moi"] >> i & 1 for i in o), dich=len(o), loi=round(loi, 2), phu=round(d_.phu(kh["v"], 0.075), 2) if cuoi else None, p=round(kh["p"], 2), w=round(d.w, 2), du=round(du, 3))      # sach: số máy đang ở ô SẠCH (ngoài vùng gốc) mà vòng này phủ tới
        self._ghi_don(d, i0, x, y, du, f"vong{K}", n, kh["x"]); k = round(no, 1); self.noi_dem[k] = self.noi_dem.get(k, 0) + 1; kh["k"] += 1; self.tron_den = no + 1.0 if td else -9.0
        if kh["k"] >= K or suat <= 1: self._bo_vong("xong")
        else:
            kh["o"] = kh["day"][kh["k"]]; kh["tha"] = max(kh["gio"][kh["k"]], now + self.ts["nghi_space"]); kh["hoi"] = True      # nhịp sau: hỏi lại cửa cho quả kế trước khi đi tới nó
        return n, True, ""
