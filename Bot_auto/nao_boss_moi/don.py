"""CÁC ĐÒN xả đồ (người dùng chốt 19/12/2026). Không gửi phím: mỗi nhịp trả yêu cầu, VongBoss bấm. Mọi bước chờ BỘ NHỚ xác nhận.

Đòn 1  khiên -> Đinh dưới chân -> bóng lên ô Đinh (nổ ngay).   Đúng thứ tự; bước nào không ăn thì bỏ đòn, về né.
Đòn 2  Bóng điều khiển đặt sẵn, bấm SPACE kích khi boss nằm trong tia và mình an toàn (ngoài tia hoặc có khiên). Còn quả trên sàn thì Space = kích, không đặt bóng.
KEO    đòn mở: thả trên đường boss -> nó còn ~65 px/s tới 12 s -> dồn bóng thường + Đinh. 3 tuýp chia ra cả trận.
Đồng đội đứng trong tia Đinh / bóng điều khiển thì không nổ, trừ khi đòn này gần chắc là lần nhốt CUỐI của boss.
Kèm: SÂM ngay khi trận chạy (người dùng 19/12/2026); boss ra CHIÊU -> khiên bật TRỄ cho phủ đúng lúc nổ (bật ngay thì hết trước khi nổ); hết đường -> khiên cứu.
"""
KHIEN_DANH = ("shield", "shieldplus", "tshield")            # đánh: dùng loại 3 s trước, để dành khiên đội 5 s
KHIEN_CHE = ("tshield", "shieldplus", "shield")             # che chiêu: khiên dài (5 s) trước cho rộng giờ


def ts_dai(tsb): return tsb["khien_dai"] - tsb["bien_khien"]


from duong import BEN, o_, o_cua


class Don:
    def __init__(self, tsb, su_kien): self.tsb, self.sk = tsb, su_kien; self.xoa()

    def xoa(self):
        self.buoc = None; self.o = None; self.t = 0.0; self.t_bat = 0.0; self.so = 0; self.t_mon = {}; self.hut = {}; self.o_do, self.tui = [], {}; self.dung = {}
        self.o_hut = {}; self.o_bay = {}; self.ly_do_kich = {}; self.cho_no_dinh = None; self.dinh_dat = self.dinh_no = 0; self.dinh_xit = ()
        self.hut_dinh = None; self.sam = None; self.sam_bam = 0; self.superman = False; self.sam_het = 0.0; self.goc = None; self.co_chieu = True; self.so_chieu = 0; self.chieu_xong = set(); self.che_ngay = False; self.xa_id = None; self.t_xa = 0.0; self.cho_xa = 0.0; self.t_no = None; self.cho_kich = 0.0; self.xa_cu = set(); self.het_cu = 0.0; self.khien_that = 0.0; self.ho_luc = 0.0; self.keo_xong = set(); self.t_khien_len = -9.0; self.kich = False; self.so_xa = 0; self.dinh_dat = self.dinh_no = 0; self.dinh_xit = (); self.vi_canh = ""; self.t_keo = -99.0; self.dang_keo = False; self.chac = False; self.lau = 0.0; self.gap = False; self.song_da = False; self.dd_trong = lambda phu: False; self.roi = None

    # ---- đồ ----
    def con(self, mon):
        """số món còn bấm được: phải nằm ở ô 1-8 và còn trong túi (tự trừ số đã dùng vì túi đọc thưa 0,3 s)"""
        if mon in self.tsb["mon_bo_qua"] or mon not in self.o_do or mon not in self.o_do[:8] and mon != self.ctrl and mon not in self.tsb["bang_duoc"] or self.hut.get(mon, (0, 0))[0] >= 2: return 0      # bấm 2 lần liền không thấy xác nhận: coi như không ăn, dùng món khác
        return max(0, self.tui.get(mon, 0))

    o_bay = {}; o_hut = {}; o_dung = -1

    ctrl = None; yen_bang = staticmethod(lambda: False); mo_bang = False

    def o_nhanh(self, mon): return mon in self.o_do[:8] or mon == self.ctrl

    def _bam(self, mon, now, ds):
        if self.mo_bang or not self.o_nhanh(mon) and not self.yen_bang(): return False      # món ở bảng V mất 0,2-0,36 s, lúc đó không đi được: chỉ bấm khi đứng chỗ yên
        if mon in ("pin", "glue"):                                  # ô đã có bẫy thì game từ chối (6 lần: 5 Keo, 1 Đinh, trận 095341 phí luôn 1 khiên); món vừa không lên ở ô này thì đổi ô
            if self.o_dung in self.o_bay or now - self.o_hut.get(self.o_dung, -9.0) < self.tsb["quen_o_hut"]: return False
        if self.con(mon) <= 0 or now - self.t_mon.get(mon, -9) < self.tsb["nghi_mon"] or now - max(self.t_mon.values(), default=-9) < self.tsb["cach_mon"]: return False
        if mon in ("pin", "glue"): self.cho_bay = (mon, self.o_dung, now)
        self.t_mon[mon] = now; ds.append(mon); self.sk("boss_bam", mon=mon, buoc=self.buoc); return True

    def _bam_khien(self, thu_tu, now, ds):
        if now < self.khien_that or any(now - self.t_mon.get(m, -9) < self.tsb["nghi_mon"] for m in KHIEN_DANH): return False      # khiên cũ còn thì bấm cái mới bị TỪ CHỐI (3/3 lần, trận 064603): đợi nó tắt hẳn
        for m in KHIEN_DANH:                                        # lần bấm trước đã quá hạn mà khiên không lên: ghi 1 lần hụt
            t = self.t_mon.get(m, -9); n, tt = self.hut.get(m, (0, None))
            if t > 0 and tt != t and not self.khien_len_sau(t): self.hut[m] = (n + 1, t); self.sk("boss_hut", mon=m)
        return any(self._bam(m, now, ds) for m in sorted(thu_tu, key=lambda m: self.hut.get(m, (0, 0))[0]))      # loại vừa hụt xếp sau: thử ngay loại khác

    def khien_len_sau(self, t): return self.t_khien_len >= t

    def co_khien(self): return sum(self.con(m) for m in KHIEN_DANH)
    def khien_danh(self):
        """số khiên được xả cho đòn: chừa đủ che những chiêu còn lại"""
        if self.con("needle") == 0 and not self.chac and not self.gap and self.lau < self.tsb["cho_lau"][1]: return self.co_khien() - 1      # hết Kim: luôn chừa 1 khiên để cứu
        if self.che_ngay or not self.co_chieu: return self.co_khien()
        c = self.tsb["cho_lau"]; bot = (self.lau > c[0]) + (self.lau > c[1])      # lâu không nhốt được nó: nhả dần khiên để dành. 091044: giữ 2 khiên + 2 Đinh + 2 bóng điều khiển suốt 163 s
        return self.co_khien() - max(1, self.tsb["chieu"]["so_toi_da"] - self.so_chieu - bot)      # boss còn chiêu thì LUÔN chừa 1 khiên (người dùng 19/12: BLUEE phải tự hạ boss một mình; 103344 hết khiên, dính chiêu giây 168,7 rồi gục)

    def so_chieu_toi(self, o_boss):
        """hết khiên mà boss còn chiêu và đang ở chỗ không chạy khỏi vùng chiêu được (bàn 15 cột, chiêu ±10): đừng chọc nó dính lúc này"""
        c = self.tsb["chieu"]; return self.co_chieu and self.co_khien() == 0 and self.so_chieu < c["so_toi_da"] and o_boss[0] - c["cot"] <= 0 and o_boss[0] + c["cot"] >= 14

    cam_dinh = False                                            # boss vừa lên thú: chưa đem Đinh ra phá (nao_boss.py)

    def san_don1(self, suat, khien_con, dinh=()): return not self.cam_dinh and (self.con("pin") > 0 or bool(dinh)) and suat > 0 and (khien_con > self.tsb["khien_can"] + 0.4 or self.khien_danh() > 0)

    def che_chieu(self, now, chieu, cua, ds):
        """chieu = {id: giờ hiện} đang nằm. Lên lịch 1 khiên phủ từ lúc nổ sớm nhất tới khi tia tan. Trả True nếu kế hoạch còn vững (đang che hoặc còn kịp)"""
        c = self.tsb["chieu"]; self.che_ngay = False
        for i, t in chieu.items():
            if i not in self.chieu_xong and now - t > 0.4: self.chieu_xong.add(i); self.so_chieu += 1; self.sk("boss_chieu", id=i, so=self.so_chieu, o=o_(cua.ban.bong[i].r * 15 + cua.ban.bong[i].c))      # 0,4 s: đã qua hạn kiểm hiệu ứng *_Skill
        sap = cua.no_chieu.get(-5000) if cua.sap_thoat else None
        if sap and cua.het_khien < sap[1] and sap[1] - now <= ts_dai(self.tsb) and sap[0] - now <= c["bam_truoc"] and (self.con("tshield") or self.co_khien() >= 2):      # khiên 5 s phủ được cả nổ sớm lẫn nổ đúng giờ; chỉ còn 1 khiên 3 s thì để dành cho giờ đúng
            self._bam_khien(KHIEN_CHE, now, ds) and self.sk("boss_che_som", con=round(sap[0] - now, 2))
        if not chieu: return False
        lich = [cua.no_chieu.get(i, (t + c["no"] - c["bien_no"], t + c["no"] + c["bien_no"] + c["tia"] + c["bien_tia"])) for i, t in chieu.items()]
        lich.sort(); con = [(a, z) for a, z in lich if cua.het_khien < z]                               # (nổ sớm nhất, tia tan muộn nhất); nổ lây thì sớm hơn 2,98 s
        if not con: return True
        no, het = con[0]                                            # 2 chiêu chồng nhau: lo quả nổ trước, quả sau tính tiếp sau đó
        if self.co_khien() < len(con): return False
        if max(now, self.khien_that) + self.tsb["tre_mon"] + 0.03 > no: return False      # khiên cũ tắt sát giờ nổ: cái mới bị từ chối tới lúc đó nên không kịp lên -> phải chạy khỏi vùng
        if het - now > ts_dai(self.tsb): return True                # bấm bây giờ thì khiên hết trước khi tia tan: đợi
        self.che_ngay = True                                        # từ đây 1 khiên vừa đánh vừa che chiêu
        if no - now <= c["bam_truoc"]: self._bam_khien(KHIEN_CHE, now, ds) and self.sk("boss_che", con=round(no - now, 2), khien_cu=round(cua.khien_con(), 2))
        return no - now > c["han_khien"]

    def _doi(self, buoc, now, **kw): self.sk("boss_don", tu=self.buoc, den=buoc, so=self.so, cho=round(now - self.t, 3), **kw); self.buoc, self.t = buoc, now

    def bo(self, now, ly_do):
        if self.buoc == "bong" and self.o is not None: self.cho_no_dinh = (self.o, now)      # đã Space trên Đinh rồi mới chuyển việc (130421: nó nổ và nhốt boss lần 5 mà bộ đếm ghi xịt): vẫn theo tới lúc biết nó nổ hay không
        if self.buoc: self._doi(None, now, bo=ly_do, **({"canh": self.vi_canh} if self.buoc == "canh" else {})); self.o = None

    def vao_tran(self, now, gio, minh, ds):
        """SÂM ngay khi trận chạy (đang đếm ngược thì game từ chối món). Xác nhận bằng chỉ số tăng vọt; hụt thì bấm lại. Trả True khi Sâm đã xong (ăn / không có) để tới lượt Radar"""
        cs3 = (minh.get("bong", 0), minh.get("suc", 0), minh.get("toc", 0))
        if gio < 0.1 or self.goc is None: self.goc = cs3; return False
        if self.sam is not None:
            if self.sam_het and cs3[1] < self.goc_sam[1] and cs3[2] < self.goc_sam[2] and now < self.sam_het: self.sk("boss_sam_het", dai=round(now - self.sam, 2)); self.sam_het = 0.0
            return True
        if self.con("ginseng") <= 0 and "ginseng" not in self.t_mon: self.sam = now; return True
        if cs3[1] >= self.goc[1] + 2 or cs3[2] >= self.goc[2] + 2:
            self.sam = now; self.sam_het = now + self.tsb["sam_dai"]; self.goc_sam = cs3; self.sk("boss_sam", tre=round(now - self.t_mon.get("ginseng", now), 3), chi_so=cs3, gio=round(gio, 2)); return True
        if self.sam_bam < 8 and self._bam("ginseng", now, ds): self.sam_bam += 1      # 8 lần không ăn thì thôi
        return gio > 3.0

    def co_sam(self, now): return now < self.sam_het or self.superman

    def theo_khien(self, now, het, that=0.0):
        self.khien_that = that                                      # giờ khiên đang bật tắt hẳn (0 = không có)
        """gọi mỗi nhịp: khiên vừa lên / được gia hạn / vừa tắt (theo bộ nhớ)"""
        if het > self.het_cu + 0.4 and het > now:
            self.t_khien_len = now; self.hut = {m: v for m, v in self.hut.items() if m not in KHIEN_DANH}
            self.sk("boss_khien", con=round(het - now, 2), noi=self.het_cu > now, con_cu=round(max(0.0, self.het_cu - now), 2), tre=round(now - max((self.t_mon.get(m, -9) for m in KHIEN_DANH)), 3))
        elif self.het_cu > now - 0.5 and het <= 0 and self.het_cu: self.sk("boss_khien_tat", lech=round(now - self.het_cu, 3))
        self.het_cu = het

    # ---- 1 nhịp ----
    cho_bay = None

    def _theo_bay(self, now, bay, i0):
        """bay = {ô: loại bẫy} đang nằm trên sàn (bộ nhớ)"""
        self.o_bay, self.o_dung = bay, i0
        if self.cho_no_dinh:
            o, t = self.cho_no_dinh
            if bay.get(o) != "pin": self.dinh_no += 1; self.cho_no_dinh = None
            elif now - t > 0.6: self.dinh_xit = (*self.dinh_xit, "bo_don"); self.sk("boss_dinh_xit", ly_do="bo_don", o=o_(o)); self.cho_no_dinh = None
        if self.cho_bay:
            mon, o, t = self.cho_bay
            if o in bay: self.cho_bay = None
            elif now - t > 0.35: self.o_hut[o] = now; self.cho_bay = None; self.sk("boss_bay_hut", mon=mon, o=o_(o))

    def nhip(self, now, b, mh, cua, x, y, i0, suc_phu, suat, giua, sach):
        """b: Boss; mh: mô hình; suc_phu(i): ô có tia nếu đặt ở i; giua: đứng đủ giữa ô; sach: ô đang đứng sạch
        -> (danh sách món bấm, muốn Space trên Đinh?)"""
        ds = []; ts = self.tsb
        self.kich = False
        if b.nhot: self.hut_dinh = None
        if self.buoc == "bong" and self.o not in cua.dinh: self.dinh_no += 1; self.hut_dinh = (now, self.o); self._doi(None, now, no=round(now - self.t, 3)); self.o = None      # Đinh biến mất = bóng đã nổ ngay (61-67 ms, 7/7 lần; quả bóng không kịp hiện trong bộ nhớ)
        if b.nhot and self.buoc in ("dinh", "bong"): return ds, self._don1(now, b, mh, cua, x, y, i0, suc_phu, suat, giua, sach, ds)      # đã đặt Đinh thì vẫn cho nổ, không để xịt
        if b.nhot and self.buoc: self.bo(now, "boss_da_dinh")      # dính rồi: bỏ đòn; lần chết được thì lao tới chạm (nao_boss.py "cham"), lần khác thì chuẩn bị đòn kế
        if b.nhot: self._keo(now, b, mh, x, y, i0, giua, cua, ds); return ds, False
        no = self._don1(now, b, mh, cua, x, y, i0, suc_phu, suat, giua, sach, ds); self._xa(now, b, mh, cua, x, y, i0, suc_phu, suat, giua, sach, ds)
        self._keo(now, b, mh, x, y, i0, giua, cua, ds, suat)
        return ds, no

    def keo_san(self, now, gio_con):
        """được xả 1 tuýp keo bây giờ không: chia 3 tuýp ra cả trận, không chồng lên lúc boss còn dính"""
        c = self.tsb["keo"]; return self.con("glue") > 0 and not self.dang_keo and (now - self.t_keo > c["cach"] or gio_con < c["cuoi_tran"])

    def _keo(self, now, b, mh, x, y, i0, giua, cua, ds, suat=1):
        """thả KEO ở ô đang đứng khi boss sắp chạy qua đúng ô này"""
        c = self.tsb["keo"]
        if suat <= 0 and not self.con("pin"): return                  # không có gì đánh tiếp thì đừng phí keo
        if ds or self.buoc or not giua or not self.keo_san(now, self.gio_con) or now - self.t_bat < 0.2: return
        if b.nhot: p = max((o.get(i0, 0.0) for o in mh.buoc[1:4]), default=0.0)      # đang nhốt: thả sẵn ở lối nó sẽ chạy ra
        else: p = mh.p_qua(i0, 0.1, 0.6)                             # chỉ đặt khi boss SẮP giẫm: 48/51 lần dính là trong 1 s đầu
        if self.dd_gan(i0): return                                   # đồng đội ở sát: nó giẫm trước boss (112918)
        if any(a < now + 1.0 for a, _ in cua.san.khoang[i0]): return      # tia nước rửa mất keo (3 lần, lô 1)
        if sum(cua.san.di[j] and j not in cua.san.bong for _, j in BEN[i0]) < 2: return      # ngõ cụt: thả xong là tự chặn lối rút của mình
        if p >= c["p"] and self._bam("glue", now, ds): self.t_keo = now; self.sk("boss_keo", o=o_(i0), p=round(p, 2), toc_boss=round(mh.v))

    def _don1(self, now, b, mh, cua, x, y, i0, suc_phu, suat, giua, sach, ds):
        ts = self.tsb; k = cua.khien_con(); cho = now - self.t; con_lai = ts["tre_mon"] * 2 + ts["tre_dinh_no"]
        can = ts["khien_can"] + 0.4; p_mo = ts["p_ap_sat"] if self.dang_keo or self.gap or self.lau > ts["cho_lau"][0] else ts["p_mo"]
        hut = ts["dinh"]["gan_hut"] if self.hut_dinh and now - self.hut_dinh[0] < ts["dinh"]["hut_s"] else None      # Đinh vừa nổ mà KHÔNG nhốt được nó (131433: bấm cả 3 Đinh trong 0,9 s, 2 cái đầu hụt): cái kế phải thật gần, không gỡ gạc ngay
        if self.buoc is None:
            if self.song_da and not self.che_ngay: return False            # Super Fighter vừa bị nhốt: nó sắp tự dính chiêu của chính nó (~3,5 s một lần), lo sống chứ không tham đòn
            if cua.xa_minh or now - self.t_mon.get("remote", -9) < 0.3: return False      # còn bóng điều khiển: Space sẽ kích nó chứ không thả lên Đinh
            if k <= can and now < self.khien_that: return False                    # khiên cũ sắp hết mà chưa tắt: bấm khiên mới bị từ chối, ĐỢI chứ không mở rồi bỏ
            if cua.chieu and not self.che_ngay and k <= ts["khien_can"] + 0.4: return False      # chiêu vừa ra: khiên bật bây giờ sẽ hết trước lúc nổ, đợi tới lúc 1 khiên che được cả hai
            if k <= ts["khien_can"] + 0.4 and (now - max(self.t_mon.values(), default=-9) < ts["cach_mon"] or any(now - self.t_mon.get(m, -9) < ts["nghi_mon"] for m in KHIEN_DANH)): return False
            if not sach:                                          # ô này sẽ có tia của bóng khác: vẫn đánh được nếu đợt đó nằm gọn trong lúc có khiên (khiên cần ~0,15 s để lên)
                han = now + (k if k > can else ts["tre_mon"] + ts_dai(ts)); sach = all(a > now + 0.45 and (z < han or a > han) for a, z in cua.san.khoang[i0])
            if self.sam_het and now - 0.2 < self.sam_het < now + con_lai + 0.15: return False      # Sâm hết trước lúc nổ: tầm 7 -> 2 (130544 giây 15,6: gửi Đinh 8 ms trước khi hết Sâm, tia không tới boss)
            if not (giua and sach and b.song and self.ho_luc - now <= con_lai and self.san_don1(suat, k, (i0,) if i0 in cua.dinh else ())) or i0 in cua.san.bong or any(c[0] == i0 for c in cua.cho) or mh.p_trung(suc_phu(i0), con_lai) < p_mo or not self.chac_trong(suc_phu(i0), con_lai, hut): return False      # cua.cho: vừa Space mà bom chưa hiện, đặt Đinh lúc đó là mất Đinh (3/3 lần)
            if i0 not in cua.dinh and (i0 in self.o_bay or now - self.o_hut.get(i0, -9.0) < ts["quen_o_hut"]): return False      # không đặt được Đinh ở đây: đừng phí khiên
            if not self.chac and self.dd_trong(suc_phu(i0)): return False
            self.so += 1; self.o = i0; self.t = self.t_bat = now; co_san = i0 in cua.dinh; self._doi("khien", now, o=i0, p=round(mh.p_trung(suc_phu(i0), con_lai), 2), dinh_san=co_san)
            if k <= ts["khien_can"] + 0.4 and not self._bam_khien(KHIEN_DANH, now, ds): self.bo(now, "chua_bam_duoc_khien")
            return False
        # KHÔNG ĐƯỢC XỊT ĐINH (người dùng 19/12/2026): canh TRƯỚC khi đặt; đã đặt thì ở yên trong ô và thả bom ngay nhịp Đinh lên sàn. Đặt rồi chỉ bỏ khi thả là mình chết
        du = k > ts["khien_can"] + ts["tre_mon"] + 0.05                       # khiên còn phủ: Đinh lên + nổ + tia tan
        if self.buoc in ("khien", "canh"):                                    # CHƯA tốn Đinh: đi theo boss được, ô đánh là ô đang đứng
            self.o = i0
            if self.buoc == "khien":
                if k > 0.5: self._doi("canh", now, khien=round(k, 2))          # khiên ĐÃ XÁC NHẬN
                elif cho > ts["cho_khien"]: self.bo(now, "khien_khong_len"); return False
                else: return False
            if not du: self.bo(now, "khien_sap_het"); return False
            san_ = i0 in cua.dinh; gio = (0.0 if san_ else ts["tre_mon"]) + ts["tre_dinh_no"]; phu = suc_phu(i0)
            vi = ("lech_tam" if not giua else "het_suat" if suat <= 0 else "bong_dieu_khien" if cua.xa_minh else "o_co_bong" if i0 in cua.san.bong or any(c[0] == i0 for c in cua.cho) else "o_co_bay" if not san_ and (i0 in self.o_bay or now - self.o_hut.get(i0, -9.0) < ts["quen_o_hut"])
                  else "het_dinh" if not san_ and self.con("pin") <= 0 else "boss_chua_ho" if self.ho_luc - now > gio else "sam_sap_het" if self.sam_het and now - 0.2 < self.sam_het < now + gio + 0.1 else "sap_dinh_qua_khac" if self.sap_dinh(0.35) else "boss_ngoai_tia" if min(mh.p_trung(phu, gio), mh.p_trung(phu, max(0.0, gio - 0.06))) < ts["p_tha"] or (hut or k > ts["khien_can"] + ts["het_kho"]) and not self.chac_trong(phu, gio, hut)      # còn thừa giờ khiên thì đợi lúc chắc; sắp hết khiên thì có cơ hội là đánh (trừ khi vừa hụt)
                  else "dong_doi" if not self.chac and self.dd_trong(phu) else "")
            if vi: self.vi_canh = vi; return False
            if san_: self._doi("dinh", now, san=True); return True
            if self._bam("pin", now, ds): self.dinh_dat += 1; self.t_pin = now; self._doi("dinh", now, p=round(mh.p_trung(phu, gio), 2), khien=round(k, 2))
            return False
        if self.buoc == "dinh":                                              # ĐÃ đặt: lên sàn là thả
            if self.o in cua.dinh: return True
            if cho > ts["cho_dinh"]: self._xit("dinh_khong_len"); self.o_hut[self.o] = now; self.bo(now, "dinh_khong_an")
            return False
        if self.buoc == "bong":
            if cho > 0.25 and self.o in cua.dinh and i0 == self.o: return True        # Space bị nuốt: bấm lại
            if cho > ts["cho_bong"] * 2: self._xit("space_khong_an" if i0 == self.o else "roi_o"); self.bo(now, "bong_khong_no_ngay")
        return False

    hut_dinh = None; cho_no_dinh = None; chac_trong = staticmethod(lambda phu, t, gan=None: True); dinh_dat = dinh_no = 0; dinh_xit = (); t_pin = -9.0; vi_canh = ""; sap_dinh = staticmethod(lambda s: False)

    def _xit(self, ly_do): self.dinh_xit = (*self.dinh_xit, ly_do); self.sk("boss_dinh_xit", ly_do=ly_do, o=o_(self.o) if self.o is not None else None)

    def da_space(self, now):
        if self.buoc != "bong": self._doi("bong", now)
        else: self.t = now - 0.01
        self.t_no = None
    def thay_no(self, id, o, t):
        """bóng của mình vừa nổ (bộ nhớ)"""
        self.t_no = t; self.sk("boss_no", id=id, o=o, tu_space=round(t - self.t, 3) if self.buoc == "bong" else None, tu_kich=round(t - self.cho_kich, 3) if self.cho_kich and 0 < t - self.cho_kich < 0.4 else None)

    def da_kich(self, now, ids): self.cho_kich = now; self.sk("boss_kich", id=sorted(ids), gia=round(now - self.t_xa, 2), **self.ly_do_kich)

    def _xa(self, now, b, mh, cua, x, y, i0, suc_phu, suat, giua, sach, ds):
        """Bóng điều khiển. Đặt bằng món, KÍCH bằng Space (bấm món lần nữa là đặt quả kế, không phải kích)"""
        ts = self.tsb; ids = cua.xa_minh; o_b = (int(b.x // 40), int(b.y // 40)); self.phu_xa = frozenset()
        if ids:
            if max(ids) != self.xa_id: self.xa_id = max(ids); self.t_xa = now; self.cho_kich = 0.0; self.sk("boss_xa_dat", id=self.xa_id, tre=round(now - self.t_mon.get("remote", now), 3))
            ds_o = [z.r * 15 + z.c for z in (cua.ban.bong.get(i) for i in ids) if z is not None and not z.mat]; phu = frozenset().union(*(suc_phu(o) for o in ds_o)) if ds_o else frozenset(); self.phu_xa = phu
            if not phu or now - self.cho_kich < ts["cho_kich"]: return                # vừa kích: chờ bộ nhớ báo nổ rồi mới bấm lại
            p = mh.p_trung(phu, ts["tre_kich"]); gia = now - self.t_xa; ho = self.ho_luc - now <= ts["tre_kich"]; nguy_chieu = self.so_chieu_toi(o_b) and p > 0.3
            p = max(self.p_kich_ngay(phu), self.p_mep_ngay(phu))          # đang trong tia: còn kịp ra không; đang ngoài, hướng vào: sẽ tự bước vào lửa
            trung = ho and b.song and p >= ts["noi"]["p_kich"]; sap = gia < ts["xa_cho"] and (mh.p_trung(phu, ts["tre_kich"] + 0.2) >= ts["p_kich"] and self.ho_luc - now < 0.4)      # boss chưa vào mà 0,2 s nữa vào: nán; còn lại cho nổ NGAY để lấy lại quyền Space
            if not nguy_chieu and (trung or not sap) and (self.chac and trung or not self.dd_trong(phu)) and cua.duyet_kich(x, y): self.kich = True; self.ly_do_kich = {"p": round(p, 2), "khien": round(cua.khien_con(), 2)}
            return
        self.xa_id = None; self.cho_kich = self.cho_kich if now - self.cho_kich < 1.0 else 0.0
        if now - self.t_mon.get("remote", -9) < 0.3 and self.o_xa is not None: self.phu_xa = frozenset(suc_phu(self.o_xa)); return      # vừa bấm, quả chưa hiện: đã phải chạy ra rồi
        if self.buoc or ds or self.song_da or self.con("remote") <= 0 or self.so_chieu_toi(o_b) or suat <= (1 if self.san_don1(suat, cua.khien_con()) else 0) or not giua or i0 in cua.san.bong or i0 in cua.dinh or not b.song: return      # ô có tia sắp tới thì xét ở dưới theo giờ nổ
        co = cua.khien_con() > ts["tre_mon"] + ts["tre_kich"] + ts["khien_can"]; phu = suc_phu(i0)      # KIỂU NHANH (người dùng 19/12/2026): đặt -> nổ gần như ngay. Có khiên: Space liền tại chỗ. Không khiên: ra khỏi tia là Space
        ra = 0.0 if co else self.ra_sau(phu)
        if ra > ts["ra_tia"]: return                                # không ra kịp: đừng đặt
        no = max(ra, 0.02) + ts["tre_mon"] + ts["tre_kich"] if co else max(ra, ts["tre_mon"]) + ts["tre_kich"] + ts["xa"]["tre_ra"]      # ĐO lô 9, 22 quả với Dark Hero (do/dk.py): không khiên thì quả nằm trung vị 0,45 s, lệnh kích đầu 0,13-0,48 s sau khi hiện = chậm hơn dự tính 0,05-0,15 s
        if self.ho_luc - now > no + 0.05: return                    # boss còn khiên / bất tử lúc nổ: đừng phí
        if any(a < now + no + 0.2 for a, _ in cua.san.khoang[i0]): return      # ô sắp bị bóng khác nổ tới: quả này sẽ nổ lây, không kích được theo ý
        if not co and any(a < now + no + 0.25 for j in mh.o_sau(0.1) if j in phu for a, _ in cua.san.khoang[j][:1]): return      # boss đứng chỗ sắp nổ, cùng hàng / cột: nó thả 1 quả là cả dây nổ sang quả này ngay
        p = self.p_ngay(i0, no - ts["tre_mon"])                     # boss thấy quả này trước (no - tre_mon) giây: có ra kịp không
        voi = self.gap or self.lau > ts["cho_lau"][0]; nguong = ts["noi"]["p_xa_lau" if voi else "p_xa"] if co else ts["xa"]["p_lau" if voi else "p"]      # có khiên: đặt -> Space liền, boss chỉ thấy ~0,15 s (131237 quả 15 nằm 0,158 s: nhốt). Không khiên: 1 / 15 quả nhốt -> chỉ khi boss kẹt thật (hành lang, dính Keo, cưỡi rùa)
        if p >= nguong and not (not self.chac and self.dd_trong(phu)) and self._bam("remote", now, ds): self.o_xa = i0; self.sk("boss_xa_bam", o=i0, p=round(p, 2), ra=round(ra, 2), khien=co)

    gio_con = 99.0; phu_xa = frozenset(); ly_do_kich = {}; ra_sau = staticmethod(lambda phu: 0.0); buoc_ra = staticmethod(lambda phu: 9); p_ngay = staticmethod(lambda i, w: 0.0); p_kich_ngay = p_mep_ngay = staticmethod(lambda phu: 0.0); dd_gan = staticmethod(lambda i: False)
