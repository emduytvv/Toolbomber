"""ĐÁNH THEO VÒNG (người dùng 19/12/2026, ưu tiên số 1): mỗi quả gốc phải có quả nối sát nút. Phần tìm vòng là ../mon/vong.py (chung 2 não); ở đây chỉ có TƯ DUY của não chuyên nghiệp: chọn vòng nào, gốc nào, đi đứng ra sao.

  _ke_hoach   chọn 1 vòng cho gốc đang nằm -> self.kh = {no, day, gio, k (quả thứ mấy), o, tha, cho, p, goc, ...}
  _uv_noi     chưa tới giờ thì quanh quẩn chỗ SẠCH quay lại kịp, tới giờ mới vào vùng
  _gia_vong   giá của 1 ô thả GỐC MỚI = có vòng không, phủ được chỗ địch không, lệch giờ với các gốc đang có không. Không có vòng = 0 = không thả
  _dat_vong   đúng ô + đúng giờ thì thả quả nối (cửa an toàn duyệt từng quả)
Không có ngưỡng "địch chắc kẹt mới nối": xác suất chỉ là điểm cộng."""
import time
from nap_mon import nap_mon
vong, _nen = nap_mon("vong", "nen_mon"); Dich, TinhThe = _nen.Dich, _nen.TinhThe
from duong import BEN, MAI, buoc_tu, o_cua, tam_px
from kieu import COT, O_PX
from dich_pro import Don
T_TRUOC = _nen.TS["vong"]["truoc"]


def tt_dich(tt, td): return td.dich


class VongNoi:
    kh = None; gia_goc = {}; t_goc_cuoi = -9.0; lech = None

    def _tre_nhat(self, kh):
        """hạn bấm muộn nhất của quả đang chờ, tính từ kh["tha"] (s). Đang THẢ LỆCH quả cuối ở ô này (nao_pro._lech_cho, lối góc dưới): được muộn tới lúc quả còn kịp HIỆN trước giờ gốc nổ nua_o.hien_min giây"""
        c = self.tsp["vong"]["tre_nhat"]; z = self.lech
        if z is None or z["t_bam"] is not None or z["o"] != kh["o"] or abs(z["no"] - kh["no"]) > 0.09: return c
        return max(c, kh["no"] - self.cua.nl["hien_min"] - self.tsp["tre_hien"] - kh["tha"] + 0.005)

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
        if kh and now > kh["tha"] + self._tre_nhat(kh): self._bo_vong("lo_qua_sau" if kh["k"] else "lo_gio"); kh = None      # quả đầu cũng vậy: rút đổi đường mà giữ vòng (lô 6) thì vòng quá giờ bấm phải bỏ, đừng giữ chặn việc khác
        if self.tt.ngung_noi:                                                # DỮ LIỆU CŨ / mạng trễ (review lô 6): dừng nối sát, đang dở vòng thì rút
            if kh: self.vi_don = "du_lieu_cu"; self.t_vi = now; self._bo_vong("du_lieu_cu")
            self._cho_cham = self._cho_duyet = None; return
        if kh and not kh["k"] and len(kh["day"]) > suat: self._bo_vong("thieu_suat"); kh = None      # thiếu suất cho cả dãy (091251 giây 21,33: còn 1 suất mà vẫn bấm quả đầu của dãy 2 bằng điểm cả dãy, tự khoá đường): bỏ, lượt sau chấm lại như vòng MỘT quả
        if kh and kh.get("hoi"):                                             # quả KẾ: hỏi cửa (kể cả tình huống máy thả bom ngay) trước khi bước sang; không được thì rút từ đây, còn nhiều đường hơn
            kh["hoi"] = False; n = kh["k"]; ke = kh["day"][n + 1] if n + 1 < len(kh["day"]) else kh["ra"][0]
            if self.cua.khien_con() < kh["no"] - now + 0.9 and self.cua.duyet_tai(kh["o"], kh["tha"], ke, self._may_tai_cho(*tam_px(kh["o"]), 150)) < self.tsp["du_don"]: self.vi_don = "cua_khong_cho_qua_ke"; self.t_vi = now; self._bo_vong("dung_keo")
            return
        if self.mon.kip or suat <= 0 or self.nhe or kh and (kh["k"] or kh["tha"] - now < 0.12): self._cho_cham = self._cho_duyet = None; return
        if self._cho_duyet:
            (t0, tot, st), self._cho_duyet = self._cho_duyet, None; v = tot[1]; ke = v.day[1] if len(v.day) > 1 else v.ra[0]
            if now - t0 > (0.06 if st is None else 0.12): return
            if len(v.day) > 1:                                              # dãy 2 quả: mỗi nhịp chỉ 1 lần hỏi cửa (~2,3 ms), không thì p99 nhịp lên 18-21 ms
                v2, st = self._lich_hai(v, st or (0, 0, None))
                if st is not None: self._cho_duyet = (t0, tot, st); return
            else: v2 = v if self.cua.duyet_tai(v.day[0], v.gio[0], ke, self._may_tai_cho(*tam_px(v.day[0]), 130)) >= self.tsp["du_don"] else None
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
                if p < c["loi_min"]: continue                                 # PHẢI CÓ MỤC TIÊU: không làm ai khó chạy ra hơn thì không phải đòn nối, giữ suất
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
        s = som[k]; g1 = v.gio[1] - s; g0 = min(v.gio[0] - s, g1 - ns)      # dời CẢ dãy: giữ khoảng cách 2 lệnh của vòng (đủ giờ cho thân tới ô quả hai), không dưới nghi_space
        if g0 < self.now + 0.02 or toi.get(v.day[0], MAI) - mep > g0 - c["du_toi"]: return None, None
        if pha == 0 and g_ok != g0:
            if self.cua.duyet_tai(v.day[0], g0, v.day[1], self._may_tai_cho(*tam_px(v.day[0]), 130)) < du: return None, ((k + 1, 0, g_ok) if k + 1 < len(som) else None)
            return None, (k, 1, g0)
        if self.cua.duyet_tai(v.day[1], g1, v.ra[0], self._may_tai_cho(*tam_px(v.day[1]), 150), truoc=[(v.day[0], g0)]) >= du:
            if s: self.dem_bac["som_hai"] = self.dem_bac.get("som_hai", 0) + 1
            return v._replace(gio=(g0, g1) + tuple(v.gio[2:])), None
        return None, ((k + 1, 0, g0) if k + 1 < len(som) else None)

    def _bi_bit_cuoi(self, con):
        """quả CUỐI (cực sát nên chỉ còn 1 lối dư là thường): có máy nào kịp tới / thả bom vào ô thoát trước khi mình qua không. Mình qua ô đó sau ~0,15 s"""
        kq = self.cua.kq_thu
        if not kq or not kq.sach: return True
        j = max(kq.sach, key=kq.du); ra = [p[0] for p in kq.duong(j)][:3]; q = self.tsp["vong"]["toi_bit"]
        return any(min(max(abs(e["x"] - (i % COT * 40 + 20)), abs(e["y"] - (i // COT * 40 + 20))) for i in ra) <= 20 + e["v"] * q for e in self.td.dich if e["mien"] < self.now + 9)

    def _het_cua(self, x, y):
        """số cửa ra khác nhau (ô bước đầu) sau khi thả <= số máy đang ở trong tầm bịt: 2 máy 2 cửa là kẹt (123313 giây 45,5; 124255 giây 65,0; 124610 giây 120,5: hết đường ngay sau quả 2-3)"""
        kq = self.cua.kq_thu
        if not kq or not kq.sach: return True
        i0 = o_cua(x, y); cua = {kq.buoc_dau(j) for j in kq.sach if kq.du(j) >= 0.03} - {None, i0}; gan = sum(abs(e["x"] - x) + abs(e["y"] - y) <= self.tsp["vong"]["gan_bit"] for e in self.td.dich)
        return gan > 0 and len(cua) <= gan

    def _bo_vong(self, vi):
        kh = self.kh; self.kh = None
        if kh and kh["k"] and vi in ("rut", "dung_keo", "lo_qua_sau", "du_lieu_cu"): self.cam_goc = (kh["no"], self.now + 0.8)      # đã rút khỏi gốc này thì đi ra hẳn, đừng lập vòng mới cho chính nó (224704 giây 119,4: lập lại, quanh quẩn cạnh máy, hết đường)
        if kh: self.sk("pro_vong", gio=round(self.ban.mau.gio, 2), vi=vi, tha=kh["k"], du=len(kh["day"]), o=kh["o"], p=round(kh["p"], 2), x=round(kh["x"], 2), bac=self.vi_don if self.now - self.t_vi < 0.3 else "")
    t_vi = -9.0; cam_goc = (-9.0, -9.0); t_dong = (-9.0, -9.0)

    def diem_cho_tha(self, i0):
        """đang đứng trong ô nối: chỗ đứng trong ô = lệch sẵn về phía đi tiếp (ô nối kế, hoặc lối ra) để quãng chạy còn lại ngắn nhất; vẫn trong biên chắc ô"""
        kh = self.kh; j = kh["day"][kh["k"] + 1] if kh["k"] + 1 < len(kh["day"]) else kh["ra"][0]; q = self.tsp["vong"]["lech_dung"]
        return (i0 % COT * 40 + 20 + (j % COT - i0 % COT) * q, i0 // COT * 40 + 20 + (j // COT - i0 // COT) * q) if abs(j % COT - i0 % COT) + abs(j // COT - i0 // COT) == 1 else None

    def _sat_noi(self):
        """sắp tới giờ thả quả nối: đừng thả gì khác (Space vừa bấm là phải nghỉ 0,12 s, lỡ giờ nối), đừng quét việc khác"""
        return self.kh is not None and (self.kh["k"] > 0 or -0.12 < self.kh["tha"] - self.now < 0.2)

    def _uv_noi(self, kq, nen, ds):
        kh = self.kh
        if not kh: return
        c = self.tsp["vong"]; now = self.now; tn = self._tre_nhat(kh)         # tn > tre_nhat: đang thả lệch quả cuối, hạn bấm muộn hơn (dư tính theo lối góc dưới)
        if kh["k"] and self.cua.khien_con() < kh["no"] - now + 0.9:            # đang đứng trong vùng sắp nổ: mỗi nhịp xem còn dư bao nhiêu, mỏng hoặc quá giờ quả kế là RÚT, không cố quả nữa
            du = max((kq.du(j) for j in kq.sach), default=0.0)                  # 132145 giây 77,8 và 132359 giây 84,7: cố chờ quả 3 thêm 0,1 s -> hết đường, dính
            if du < c["du_rut"] or now > kh["tha"] + (tn if tn > c["tre_nhat"] else c["tre_cuoi"]): self._bo_vong("rut"); return
        d = self.d; i = kh["o"]; T = O_PX / self.san.v; nd = [v[0] for k, v in kq.moi_nut() if k >> 4 == i and v[0] < kh["tha"] + tn + 14 / self.san.v]      # thả được từ lúc qua mép ô ~5 px, không cần tới tâm
        if nd:
            t = max(min(nd) - 14 / self.san.v, now); ranh = kh["tha"] - t                                # giây rảnh nếu chạy thẳng vào ngay bây giờ
            if kh["k"] or ranh <= c["vao_som"] or kh["tha"] - now < 0.15:
                ds.append((nen.get(i, 0.0) + d["co_viec"] + d["noi"] * (0.7 + 0.3 * min(max(kh["x"], 0.0), 2.0)) + 3.0, "noi", i, f"vòng: nối {kh['k'] + 1}/{len(kh['day'])}, gốc còn {kh['no'] - now:.2f} s, kẹt {kh['p']:.2f}", (0, t, kh["no"], max(t, kh["tha"])))); return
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
        if not kh or i0 != kh["o"] or not kh["tha"] - (c["som_cuoi"] if kh["k"] == len(kh["day"]) - 1 else c["som"]) <= now <= kh["tha"] + self._tre_nhat(kh): return None
        no, goc, _, som = self.td.no_luc(i0, now, self.suc)
        if not goc or abs(no - kh["no"]) > 0.09: return None
        if not kh["k"] and len(kh["day"]) > suat: self.vi_don = "thieu_suat"; self.t_vi = now; self._bo_vong("thieu_suat"); return n, False, "thieu_suat"      # suất vừa mất ngay trước lúc bấm: không bấm quả đầu của dãy bằng điểm cả dãy
        if self.bac_dat[0] == i0 and now - self.bac_dat[1] < 0.012: return n, False, self.bac_dat[2]
        loi = kh["p"]; ok, vi, du = self.cua.duyet_don(x, y, h, suat); cuoi = kh["k"] == len(kh["day"]) - 1
        lech = ok and cuoi and self._lech_goc(); nl = self.cua.nl             # THẢ LỆCH (bước 2 gói B): đường sống tốt nhất của lần duyệt này là lối góc dưới -> được đợi tới sát hơn cửa cũ; vẫn qua đủ các cửa bên dưới
        if ok and no - now < c["muon_nhat"]: ok, vi = False, "qua_muon"      # hiện < ~0,2 s trước nổ: không chắc nổ cùng gốc
        if ok and lech and no - now - self.tsp["tre_hien"] < nl["hien_min"]: ok, vi = False, "qua_muon"
        if ok and not (kh["k"] and not cuoi):                               # nhìn lại địch NGAY lúc bấm quả đầu và quả cuối (bóng hiện sau ~75 ms nên gần như chắc chỗ nó đứng): hết mục tiêu thì giữ suất, đợi trong cửa sổ bấm xem nó có quay lại
            d = self._doan_dich(suat); dt = 0.075 if cuoi else d.dt(kh["v"]); loi = d.loi_ich(kh["v"], dt, self._da_nam(kh))      # quả sau không hưởng điểm của quả trước (C 42,13: 0,11 -> 0)
            if loi < c["loi_min"]: ok, vi = False, "mat_muc_tieu"
        if ok and cuoi and du > c["du_sat"] + 0.05 and self.cua.khien_con() <= 0 and any(abs(e["x"] - x) + abs(e["y"] - y) < 70 for e in self.td.dich) and self._bi_bit_cuoi(no - now):      # còn phải đợi lâu mà máy đang đứng ngay cửa ra: đi luôn, đừng đợi trong vùng (224349 giây 108,2)
            self.vi_don = "may_canh_cua"; self.t_vi = now; self.dem_bac["may_canh_cua"] = self.dem_bac.get("may_canh_cua", 0) + 1; self.cam_goc = (kh["no"], now + 0.3); self._bo_vong("dung_keo"); return n, False, "may_canh_cua"
        if ok and cuoi and du > c["du_sat"] and no - now - self.tsp["tre_hien"] > (max(c["w_min"], nl["hien_truoc"]) if lech else c["w_min"]): return n, False, "doi_sat"      # CỰC SÁT: còn dư thì đợi tiếp trong ô (người dùng 19/12), nhịp nào dư vừa đủ mới bấm
        if ok and lech and (h is not None or not self.cua.bom_chac(x, y, None)): ok, vi = False, "lech_chua_yen"      # thả lệch chỉ bấm lúc ĐỨNG YÊN ở góc (thước chắc ô); đang nhích thì nhịp sau
        if ok: vi = self._duyet_sau(i0, x, y, no, self.tsp["thoat"]["vong"], kh["k"], "vong"); ok = not vi      # cửa chung mọi nhánh, áp cho TỪNG quả kể cả quả đầu
        if ok and not cuoi and self.cua.khien_con() < no - now + 0.9:        # còn định kéo thêm: phải dư thật, máy gần không bịt hết cửa được
            if du < c["du_keo"]: ok, vi = False, "du_mong"
            elif kh["k"] and self._het_cua(x, y): ok, vi = False, "may_bit_het_cua"
        if not ok and kh["k"] and self.cua.khien_con() < no - now + 0.9 and vi not in ("qua_muon", "mat_muc_tieu", "sat_ranh", "lech_chua_yen"):      # đã ở trong vùng mà bị bác vì sống còn: RÚT ngay, không đợi quả nữa
            self.vi_don = vi; self.t_vi = now; self.dem_bac[vi] = self.dem_bac.get(vi, 0) + 1; self._bo_vong("dung_keo"); return n, False, vi
        if not ok and vi == "khong_co_o_tru" and no - now < 0.45 and self.cua.khien_con() <= 0:      # cửa đã đóng thì chỉ đóng thêm: 2 nhịp liền là rời ô ngay, đừng nán chờ (diễn tập hạt 253)
            if self.t_dong[0] == kh["no"] and 0.006 < now - self.t_dong[1] < 0.06: self.vi_don = vi; self.t_vi = now; self.cam_goc = (kh["no"], now + 0.5); self._bo_vong("cua_dong"); return n, False, vi
            if self.t_dong[0] != kh["no"] or now - self.t_dong[1] >= 0.06: self.t_dong = (kh["no"], now)
        if not ok: self.bac_dat = self.bac_dat if vi in ("sat_ranh", "lech_chua_yen") else (i0, now, vi); self.vi_don = vi; self.t_vi = now; self.dem_bac[vi] = self.dem_bac.get(vi, 0) + 1; return n, False, vi      # sat_ranh không nhớ: đứng nhích qua lại 2 nhịp 1 vòng thì nhịp tốt luôn rơi vào lúc còn nhớ, đứt oan cả vòng
        d_ = self._doan_dich(suat); K = len(kh["day"]); d = Don(i0, now, no, no - now - self.tsp["tre_hien"], kh["p"], f"vong{K}", tuple(g[0] for g in goc), (), som)
        if lech: self._lech_bam(i0, x, y, h, no, du, [g[0] for g in goc])    # ghi pro_tha_lech + nhớ để giữ yên / lướt ra góc và ghi kết quả thật
        elif self.lech is not None and self.lech["t_bam"] is None: self.lech = None; self.cua.lech_o = None      # bấm theo đường thường (cửa cũ): thôi lối góc
        o = [o_cua(e["x"], e["y"]) for e in self.td.dich]; self.sk("pro_vong_tha", k=kh["k"] + 1, K=K, sach=sum(kh["moi"] >> i & 1 for i in o), dich=len(o), loi=round(loi, 2), phu=round(d_.phu(kh["v"], 0.075), 2) if cuoi else None, p=round(kh["p"], 2), w=round(d.w, 2), du=round(du, 3))      # sach: số máy đang ở ô SẠCH (ngoài vùng gốc) mà vòng này phủ tới
        self._ghi_don(d, i0, x, y, du, f"vong{K}", n, kh["x"]); k = round(no, 1); self.noi_dem[k] = self.noi_dem.get(k, 0) + 1; kh["k"] += 1
        if kh["k"] >= K or suat <= 1: self._bo_vong("xong")
        else:
            kh["o"] = kh["day"][kh["k"]]; kh["tha"] = max(kh["gio"][kh["k"]], now + self.ts["nghi_space"]); kh["hoi"] = True      # nhịp sau: hỏi lại cửa cho quả kế trước khi đi tới nó
        return n, True, ""
