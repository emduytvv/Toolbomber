# ap cac sua nho (thay chuoi dung 1 lan, sai thi dung)
import sys
F='/Users/duy/Toolbomber/Bot_auto/nao_pro/nao_pro.py'; s=open(F,encoding='utf-8').read()
def t(a,b,n=1):
    global s
    if s.count(a)!=n: sys.exit('KHONG KHOP %d lan: %r'%(s.count(a),a[:90]))
    s=s.replace(a,b)
# 6: luat 6 + dem giay
t("""            h = self._huong_diem(duong, i0, x, y, v, giu) if self.dno else self._huong_nc(duong, i0, x, y, v, giu)
        i, t, roi = duong[0]
""","""            if self.dno:
                self._khe_dem()
                if self.dno.get("duong_co_khe"): duong = self._doi_duong(duong, i0, x, y, giu)      # LUẬT 6: đường cùng số bước mà có khe
            h = self._huong_diem(duong, i0, x, y, v, giu) if self.dno else self._huong_nc(duong, i0, x, y, v, giu)
        i, t, roi = duong[0]
""")
# chot huong: mot thuoc phim
t("""        def truot(huong):
            doi = giu is not None and giu != huong
            g = duong_nc.truot_vao_tia(san, c, nl, x, y, v, huong, self.now, doi=doi)
            if g is None and doi:
                a, b = di_dung.diem_truot(san, x, y, giu, v * c["tre_p95"], self.now)
                g = duong_nc.truot_vao_tia(san, c, nl, a, b, v, huong, self.now, doi=True)
            return g
        g = truot(h)
""","""        def truot(huong): return self._truot_tia(x, y, v, giu, huong)
        g = truot(h)
""")
t("""        san, c, nl = self.san, self.dnc, self.cua.nl
        def truot(huong)""","""        san = self.san
        def truot(huong)""")
t("""    def _diem_chot_huong(self, duong, i0, x, y, v, giu, h):
""","""    def _truot_tia(self, x, y, v, giu, h):
        \"\"\"phím h (nhả phím cũ giu trước) có bị game trượt vào tia khi ô phía trước bị bịt không -> hướng trượt | None\"\"\"
        san, c, nl = self.san, self.dnc, self.cua.nl; doi = giu is not None and giu != h
        g = duong_nc.truot_vao_tia(san, c, nl, x, y, v, h, self.now, doi=doi)
        if g is None and doi:
            a, b = di_dung.diem_truot(san, x, y, giu, v * c["tre_p95"], self.now)
            g = duong_nc.truot_vao_tia(san, c, nl, a, b, v, h, self.now, doi=True)
        return g

    def _phim_duoc(self, x, y, v, giu, h):
        \"\"\"THƯỚC PHÍM chung của chỗ CHỌN khe (luật 4, dno.gio_than) và chỗ BẤM (_diem_chot_huong): không trượt vào tia, quét phím cuối theo giờ < 316\"\"\"
        return self._truot_tia(x, y, v, giu, h) is None and (not self.dno.get("quet_chung", True) or self._mot_quet(x, y, v, giu, h))

    def _diem_chot_huong(self, duong, i0, x, y, v, giu, h):
""")
# _huong_diem
t("""        vm = bool(dm.get("vong_mem")) and not dm["co_vong"]                   # ĐIỀU 2""","""        ngoai = san.luoi.count("2") <= c["farm_thung"]; gt = ngoai and bool(dm.get("gio_than")); hen = ngoai and bool(dm.get("hen_khi_noi"))      # GÓI 1 (22/12 tối): bốn luật chỉ ngoài pha farm
        if ngoai and dm.get("khe_hang_11"): c = {**c, "dy": [dm["dy_khe"]]}
        kh = self.kh; ve_noi = dm["ve_noi"]
        if hen and kh:                                                        # LUẬT 5: hẹn nối chỉ lái thân khi việc là "noi"; đã ở ô nối mà còn lâu mới tới giờ bấm thì cũng thôi
            ve_noi = 0.0
            if viec != "noi" or kh.get("o") == i0 and kh.get("tha", MAI) - now > dm["hen_canh"]: kh = None; self._khe_hen = True
        vm = bool(dm.get("vong_mem")) and not dm["co_vong"]                   # ĐIỀU 2""")
t("""        if self.kh and (not (dm["co_vong"] or vm) or self.kh.get("o") == i0 or self.kh.get("tha", MAI) - now < dm["ve_noi"]):""","""        if kh and (not (dm["co_vong"] or vm) or kh.get("o") == i0 or kh.get("tha", MAI) - now < ve_noi):""")
t("""        if self.kh and vm:
            tra = self._tra_vong(duong, i0, x, y, v, tra, giu)
""","""        if kh and vm:
            tra = self._tra_vong(duong, i0, x, y, v, tra, giu) if not hen else self._kip_noi(duong, i0, x, y, v, tra, c)
""")
t("""        i, t, roi = duong[0]
        if i == i0 and (len(duong) == 1 or roi - t > 0.03):                    # ---- đứng chờ: luon chỉ áp khi đi
""","""        i, t, roi = duong[0]
        du = None if sach or self.kq is None or dich not in self.kq.sach else self.kq.du(dich)      # LUẬT 3 (gio_than): dư của đường khi ô đang đứng chưa sạch
        if i == i0 and (len(duong) == 1 or roi - t > 0.03):                    # ---- đứng chờ: luon chỉ áp khi đi
""")
t("""            X, s, ly = duong_nc.diem_dung(san, c, nl, x, y, i0, now, cho, tra, tt[1] if tt and tt[0] == "cot" else None, giu, thu_bit=True, mot=mot, ca=cd, tg=tg)
            if X is None""","""            if gt:                                                            # đang ở khe thì chỉ hỏi phím DỌC sẽ bấm; chưa ở khe thì hỏi phím ngang vào khe
                X, s, ly = duong_nc.dung_gio(san, c, nl, x, y, i0, now, cho, lambda X, s, tr: tr or self._phim_duoc(x, y, v, giu, 0 if X > x else 1))
            else: X, s, ly = duong_nc.diem_dung(san, c, nl, x, y, i0, now, cho, tra, tt[1] if tt and tt[0] == "cot" else None, giu, thu_bit=True, mot=mot, ca=cd, tg=tg)
            if X is None""")
t("""        noi = "noi_giua" if self.kh and vm else "di_vong\"""","""        noi = "noi_giua" if kh and vm else "di_vong\"""")
t("""            if not (self.kh or cd and viec in dm["tre_viec"]) or not k or k * lech >= 0: return False""","""            if not (kh or cd and not gt and viec in dm["tre_viec"]) or not k or k * lech >= 0: return False""")
t("""            X, s, ly = duong_nc.lan_doc_diem(san, c, nl, x, y, v, o, sau, now, cho, tra, tt[1] if tt and tt[0] == "cot" else None, self.ts["lech_re"], giu, nhin, mot=mot, px_f=px_f, tg=tg)
""","""            if gt: X, s, ly = duong_nc.lan_doc_gio(san, c, dm, nl, x, y, v, o, sau, now, cho, self.ts["lech_re"], du, lambda X, s, tr: self._phim_duoc(x, y, v, giu, hy if tr else 0 if X > x else 1))
            else: X, s, ly = duong_nc.lan_doc_diem(san, c, nl, x, y, v, o, sau, now, cho, tra, tt[1] if tt and tt[0] == "cot" else None, self.ts["lech_re"], giu, nhin, mot=mot, px_f=px_f, tg=tg)
""")
t("""        Y, d, ly, xa = duong_nc.lan_ngang_diem(san, c, dm, nl, x, y, v, o, sau, now, cho, tra, dy_cu, self.ts["lech_re"], giu, px_f=px_f, mot=mot, nhin=nhin, tg=tg)
        if Y is None: return bo(ly)
        hx = 0 if buoc > 0 else 1
""","""        hx = 0 if buoc > 0 else 1
        if gt: (Y, d, ly), xa = duong_nc.lan_ngang_gio(san, c, dm, nl, x, y, v, o, now, cho, du, lambda Y, d, tr: self._phim_duoc(x, y, v, giu, hx if tr else 2 if Y > y else 3)), False
        else: Y, d, ly, xa = duong_nc.lan_ngang_diem(san, c, dm, nl, x, y, v, o, sau, now, cho, tra, dy_cu, self.ts["lech_re"], giu, px_f=px_f, mot=mot, nhin=nhin, tg=tg)
        if Y is None: return bo(ly)
""")
# _kip_noi + dem + doi duong, truoc _mot_quet
t("""    def _mot_quet(self, x, y, v, giu, h):
""","""    # ---- GÓI 1 TƯ DUY NỬA Ô (22/12/2026 tối; luật + số: duong_nc.DNO gio_than / hen_khi_noi / khe_hang_11 / duong_co_khe) ----
    _khe_hen = False; _khe_t = None; _khe_so = None; _khe_ly = ""; _khe_doi = None
    def _kip_noi(self, duong, i0, x, y, v, tra, c):
        \"\"\"LUẬT 5, đang ĐI NỐI (việc "noi"): vẫn đi khe, trừ khi giờ vào khe làm trễ giờ bấm: giờ bấm - giờ tới mép ô nối >= giờ vào khe + hen_vao -> px được tốn | None (đi giữa ô)\"\"\"
        kh = self.kh; v = max(v, 60.0); t = next((z[1] for z in duong if z[0] == kh.get("o")), None)
        if t is None: return None
        cx, cy = tam_px(i0); qs = duong_nc.quang_duong(duong, i0)
        vao = max(0.0, c["dx"] - abs(x - cx)) / v if qs and qs[0][0] == 1 else abs(c["dy"][0] - (y - cy)) / v
        return tra if kh.get("tha", MAI) - (t - (O_PX / 2 - self.tsp["bien_space"]) / v) >= vao + self.dno["hen_vao"] else None

    def _doi_duong(self, duong, i0, x, y, giu):
        \"\"\"LUẬT 6: đổi sang đường cùng số bước có khe (duong_nc.duong_co_khe). Chỉ khi chỗ đang đứng sạch hoặc đường còn dư >= du_vao giây. Ghi pro_duong_doi (mỗi đích tối đa 1 lần / ghi_cach giây)\"\"\"
        dm, san = self.dno, self.san; viec, dich = self.dang
        if viec not in ("cho", "mua", "noi", "nhat", "farm", "don") or self.lech is not None or self._tru_o or len(duong) < 2 or san.luoi.count("2") > self.dnc["farm_thung"]: return duong
        if not san.sach_diem(x, y, self.now) and not (dich in self.kq.sach and self.kq.du(dich) >= dm["du_vao"]): return duong
        r = duong_nc.duong_co_khe(san, {z[0] for z in self.cua.cho}, list(duong), i0, giu, self.now, dm["duong_toi_da"])
        if r is None: return duong
        if self._khe_doi is None or self._khe_doi[0] != dich or not 0.0 <= self.now - self._khe_doi[1] < self.dnc["ghi_cach"]:
            self._khe_doi = (dich, self.now); self.sk("pro_duong_doi", gio=round(self.ban.mau.gio, 2), o=i0, dich=dich, viec=viec, hep=(r[1], r[2]), cu=[z[0] for z in duong][:8], moi=[z[0] for z in r[0]][:8])
        return r[0]

    def _khe_dem(self):
        \"\"\"ĐO gói 1: cộng giây theo lý do của nhịp trước (tren / vao / het_lan / du_mong / vao_phia_chay / tia_gio / phim_chay / noi_giua...; "hen" = giây có hẹn nối mà không để nó lái thân),
        mỗi 10 s ghi pro_khe_giay (chỉ pha đánh). Không đổi quyết định\"\"\"
        now = self.now; t = self._khe_t; dm = self.dno; so = self._khe_so
        if so is None or t is None or now < t: so = self._khe_so = {"t": now}
        elif self._khe_ly:
            d = min(now - t, 0.1); so[self._khe_ly] = so.get(self._khe_ly, 0.0) + d
            if self._khe_hen: so["hen"] = so.get("hen", 0.0) + d
        self._khe_t = now; self._khe_hen = False; self._khe_ly = ""
        if now - so["t"] >= 10.0:
            if len(so) > 1 and any(dm.get(k) for k in ("gio_than", "hen_khi_noi", "khe_hang_11", "duong_co_khe")):
                self.sk("pro_khe_giay", gio=round(self.ban.mau.gio, 2), **{k: round(z, 2) for k, z in so.items() if k != "t"})
            self._khe_so = {"t": now}

    def _mot_quet(self, x, y, v, giu, h):
""")
t("""        if moi is None and lang and not (ly and ly != "dang_chay"):
            k = (lang, i0)""","""        if self.san.luoi.count("2") <= self.dnc["farm_thung"]: self._khe_ly = ("tren" if tren else "vao") if moi is not None else ly or lang      # đo gói 1 (_khe_dem)
        if moi is None and lang and not (ly and ly != "dang_chay"):
            k = (lang, i0)""")
open(F,'w',encoding='utf-8').write(s); print('ok')
