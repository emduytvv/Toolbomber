import sys,re
R='/Users/duy/Toolbomber/Bot_auto/nao_pro/'
def ap(F,ds,cat=None):
    s=open(R+F,encoding='utf-8').read()
    if cat:
        a=s.index(cat[0]); b=s.index(cat[1]); s=s[:a]+s[b:]
    for a,b in ds:
        if s.count(a)!=1: sys.exit('%s KHONG KHOP %d: %r'%(F,s.count(a),a[:110]))
        s=s.replace(a,b)
    open(R+F,'w',encoding='utf-8').write(s)
ap('duong_nc.py',[
# _vet_gio: hep
('tren, now, den, chay=True, mc_gan=False):','tren, now, den, chay=True, mc_gan=False, hep=False):'),
('''    Thước KHÔNG đổi: nua_o.dinh (256 ở điểm, 316 trong sai số theo tốc) ở mọi mốc đổi dốc của khúc.''','''      - hep (GÓI 1, dno.gio_than): sau lúc CHẮC đã căn xong (trễ nhả phím + một nhịp dài + giờ căn ở 0,9 tốc + phanh) thì trục lệch chỉ còn quanh đích (đã trên làn: chỗ thật), không tính lại quãng căn.
    Thước KHÔNG đổi: nua_o.dinh (256 ở điểm, 316 trong sai số theo tốc) ở mọi mốc đổi dốc của khúc.'''),
('''    huong = 1.0 if cuoi > b else -1.0 if cuoi < b else 0.0; L = abs(cuoi - b)
''','''    huong = 1.0 if cuoi > b else -1.0 if cuoi < b else 0.0; L = abs(cuoi - b)
    t_can = c["tre_p95"] * 2 + c["nhip_dai"] + (0.0 if tren else (abs(a - dich) + abs(da) * troi) / max(vl, 60.0))
    if hep and now + t_can < den: moc = sorted({*moc, now + t_can})
'''),
('''        x0, x1, y0, y1 = (l0, l1, d0, d1) if doc else (d0, d1, l0, l1)      # trục lệch: cả quãng căn + trôi + phanh ở MỌI khúc''','''        e0, e1 = (l0, l1) if not hep or t0 - now < t_can - 1e-9 else (min(a, a + da * troi), max(a, a + da * troi)) if tren else (dich, dich)
        x0, x1, y0, y1 = (e0, e1, d0, d1) if doc else (d0, d1, e0, e1)      # trục lệch: cả quãng căn + trôi + phanh ở MỌI khúc'''),
# lan_doc_diem
('lech=6.0, giu=None, nhin=3, mot=None, px_f=None, tg=None):\n    """Làn bên sạch','lech=6.0, giu=None, nhin=3, mot=None, px_f=None, tg=None, gt=None, thu=None):\n    """Làn bên sạch'),
('''    tg (VÒNG 3, dno.tia_that) = số dno | None: lịch nổ xét theo GIỜ (_vet_gio: chỉ tia cùng lúc, chỗ thân có thể ở lúc đó), bỏ luật cửa sổ "cột mình và cột bên cùng có tia trong dung_xa"."""
''','''    tg (VÒNG 3, dno.tia_that) = số dno | None: lịch nổ xét theo GIỜ (_vet_gio: chỉ tia cùng lúc, chỗ thân có thể ở lúc đó), bỏ luật cửa sổ "cột mình và cột bên cùng có tia trong dung_xa".
    gt (GÓI 1 LUẬT 2, dno.gio_than) = số dno | None: cửa sổ nhìn chỉ tới lúc thân chạy xong quãng + sau_gio (không còn xa / dung_xa), bỏ chỗ thân chắc đã qua; thước px giữ nguyên.
    thu(X, s, trên) (LUẬT 4) = thước PHÍM của chỗ bấm: chỗ chọn chỉ nhận làn mà chỗ bấm cũng cho (lý do phim_chay)."""
'''),
('''        den = now + (abs(y1 - y) + abs(ex - s * D)) / max(v, 60.0) + (c["dung_xa"] if px_f is not None and tp > c["tra"] + 1e-6 else c["xa"])
        if px_f is not None:                                                  # ĐIỀU 1''','''        den = now + (abs(y1 - y) + abs(ex - s * D)) / max(v, 60.0) + (gt["sau_gio"] if gt else c["dung_xa"] if px_f is not None and tp > c["tra"] + 1e-6 else c["xa"])
        if px_f is not None:                                                  # ĐIỀU 1'''),
('''            d2 = now + (abs(y1 - y) + abs(ex - s * D)) / max(v, 60.0) + c["dung_xa"]
''','''            d2 = den if gt else now + (abs(y1 - y) + abs(ex - s * D)) / max(v, 60.0) + c["dung_xa"]
'''),
('''            elif _cung_luc(san, o, [q + s for q in o], now, d2): ly = "hai_tia"; continue''','''            elif not gt and _cung_luc(san, o, [q + s for q in o], now, d2): ly = "hai_tia"; continue'''),
('''        tia, bac = vet(san, c, nl, x, y, v, giu, True, cx + s * D, y, y1, tren, now, den, **({"mc_gan": bool(tg.get("tia_gan"))} if tg is not None else {}))
''','''        tia, bac = vet(san, c, nl, x, y, v, giu, True, cx + s * D, y, y1, tren, now, den, **({"mc_gan": bool(tg.get("tia_gan") or gt), "hep": bool(gt)} if tg is not None else {}))
'''),
('''        if ung_mot: z = min(ung_mot); return z[3], z[2], "mot_cot"
        return None, 0, ly
    s = min(ung)[-1]; return cx + s * D, s, ""
''','''        for z in sorted(ung_mot):
            if thu is None or thu(z[3], z[2], mot["mot_dx"] - mot["mot_tol"] <= ex * z[2]): return z[3], z[2], "mot_cot"
            ly = "phim_chay"
        return None, 0, ly
    for *_, s in sorted(ung):
        if thu is None or thu(cx + s * D, s, c["dx_giu"][0] <= ex * s < O_PX / 2): return cx + s * D, s, ""
    return None, 0, "phim_chay"
'''),
# ngang
('lech=6.0, giu=None, px_f=None, mot=None, nhin=None, tg=None):','lech=6.0, giu=None, px_f=None, mot=None, nhin=None, tg=None, gt=None, thu=None):'),
('''    -> (y mục tiêu, dy, lý do, xa: hàng dưới còn lịch)"""''','''    gt, thu (GÓI 1): như lan_doc_diem; khe_hang_11 thì không dùng dy_san: hàng dưới chỉ phải sạch lúc thân ở đó.
    -> (y mục tiêu, dy, lý do, xa: hàng dưới còn lịch)"""'''),
('''    xa = any(san.sach_tu[q + COT] >= now for q in o)
''','''    xa = any(san.sach_tu[q + COT] >= now for q in o) and not (gt and gt.get("khe_hang_11"))
'''),
('''+ (c["dung_xa"] if px_f is not None and tps[d] > c["tra"] + 1e-6 else c["xa"])      # như lan_doc_diem
        tia, bac = vet(san, c, nl, x, y, v, giu, False, cy + d, x, x1, tren, now, den, **({"mc_gan": bool(tg.get("tia_gan"))} if tg is not None else {}))
''','''+ (gt["sau_gio"] if gt else c["dung_xa"] if px_f is not None and tps[d] > c["tra"] + 1e-6 else c["xa"])      # như lan_doc_diem
        tia, bac = vet(san, c, nl, x, y, v, giu, False, cy + d, x, x1, tren, now, den, **({"mc_gan": bool(tg.get("tia_gan") or gt), "hep": bool(gt)} if tg is not None else {}))
'''),
('''                return None, 0, "lich_no", xa
        return cy + d, d, "", xa
    return moh if moh else (None, 0, ly, xa)
''','''                return None, 0, "lich_no", xa
        if thu is not None and not thu(cy + d, d, tren): ly = "phim_chay"; continue
        return cy + d, d, "", xa
    return moh if moh and (thu is None or thu(moh[0], moh[1], abs(y - moh[0]) <= c["dy_giu"])) else (None, 0, ly, xa)
'''),
# dung
('thu_bit=False, mot=None, ca=False, tg=None):','thu_bit=False, mot=None, ca=False, tg=None, gt=None):'),
('''    if ca and s_cu is not None and ex * s_cu <= 0: s_cu = None
''','''    if ca and s_cu is not None and ex * s_cu <= 0: s_cu = None
    if gt: c = {**c, "dung_xa": gt["dung_gio"]}      # GÓI 1 LUẬT 2: chờ thì chỉ nhìn đủ lâu để còn kịp rời (hỏi lại mỗi nhịp)
'''),
# DNO
('''                                      # dy_san, giới hạn px (lan_doc_gio / lan_ngang_gio / dung_gio). Khe chỉ đòi trống ở ô đang đứng + ô kế. Chọn khe và bấm phím hỏi CÙNG một thước phím (NaoPro._phim_duoc)
    "du_vao": 0.3,                    # s, LUẬT 3: ô đang đứng chưa sạch mà phải VÀO khe mới thì dư của đường tới đích phải >= giờ vào khe + ngần này; đang ở trên khe thì không đòi
    "xe": 1.5,                        # px xê trục lệch hai phía khi hỏi than_gio trên khe (chạy song song với ranh thì trục lệch giữ nguyên)
''','''    "sau_gio": 0.2,                   # s nhìn thêm sau lúc thân chạy xong quãng (rẽ ra + biên giờ nổ)
    "dung_gio": 0.6,                  # s nhìn trước khi ĐỨNG chờ ở khe (kịp căn + 0,3 s dư + trễ phím)
    "du_vao": 0.3,                    # s, LUẬT 3 + 6: ô đang đứng chưa sạch mà phải VÀO khe mới (hay đổi đường) thì dư của đường tới đích phải >= giờ vào khe + ngần này; đang ở trên khe thì không đòi
'''),
('LUẬT 2 + 3 + 4: khe tính theo GIỜ THÂN CÓ MẶT (than_gio: đi từng 4 px, cộng diện tích với tia đang có lúc đó, so 316), thay cửa sổ xa / dung_xa, hai_tia, lich_no, mot_cot, mot_hang,\n','''LUẬT 2 + 3 + 4: khe tính theo GIỜ THÂN CÓ MẶT (_vet_gio cắt đúng mốc bật / tắt tia, chỉ xét chỗ thân có thể ở lúc đó), bỏ cửa sổ dài xa 0,6 / dung_xa 1,0 s.
                                      # Biên px KHÔNG bỏ (soi Codex 22/12 mục 1.1, 1.2): < 256 tại điểm, < 316 khi xê 3-4 px hai trục, quét cả trôi + phanh. Khe chỉ đòi trống ở ô đang đứng + ô kế.
                                      # Chọn khe và bấm phím hỏi CÙNG một thước phím (NaoPro._phim_duoc)
'''),
('Hàng dưới phải sạch lúc thân ở đó: than_gio lo','Hàng dưới phải sạch lúc thân ở đó (thước như trên)'),
('''    "hen_khi_noi": False,             # LUẬT 5: hẹn nối chỉ lái thân khi việc đang làm là "noi" hoặc đích chính là ô nối (đang múa / chờ / nhặt chỗ khác: đi khe như không có hẹn). Đang đi nối: đi khe, trừ khi giờ vào khe làm trễ giờ bấm
    "hen_vao": 0.03,                  # s: giờ bấm - giờ tới mép ô nối phải >= giờ vào khe + ngần này
    "hen_canh": 0.12,                 # s: đã ở ô nối mà còn hơn ngần này tới giờ bấm thì vẫn đi / đứng khe
''','''    "hen_khi_noi": False,             # LUẬT 5 (sửa theo soi 5.1: _dat_vong bấm quả nối với MỌI việc): hẹn nối lái thân khi việc là "noi" / đích là ô nối, HOẶC đã bấm quả 1, HOẶC sắp đến hạn
                                      # (giờ bấm - giờ tới hộp bấm gồm rẽ + trôi + noi_du < hen_du). Hẹn xa hơn, hay chắc chắn đã lỡ, thì không lái (đi khe như không có hẹn)
    "hen_du": 0.15,                   # s: = vào khe + ra khe ở tốc 10 (2 x 17 px) + ~40 ms
'''),
],cat=('def than_gio(san','def duong_co_khe(san'))
ap('nao_pro.py',[
('''        if hen and kh:                                                        # LUẬT 5: hẹn nối chỉ lái thân khi việc là "noi"; đã ở ô nối mà còn lâu mới tới giờ bấm thì cũng thôi
            ve_noi = 0.0
            if viec != "noi" and dich != kh.get("o") or kh.get("o") == i0 and kh.get("tha", now) - now > dm["hen_canh"]: kh = None; self._khe_hen = True
''','''        if hen and kh and not self._hen_lai(duong, i0, x, y, v, giu): kh = None; self._khe_hen = True      # LUẬT 5: hẹn xa không lái thân
'''),
('''            tra = self._tra_vong(duong, i0, x, y, v, tra, giu) if not hen else self._kip_noi(duong, i0, x, y, v, tra, c)
''','''            tra = self._tra_vong(duong, i0, x, y, v, tra, giu)
'''),
('''        tg = dm if dm.get("tia_that") else None; nhin = 2 if dm.get("het_gan") else int(dm["nhin"])''','''        tg = dm if dm.get("tia_that") else None; nhin = 2 if dm.get("het_gan") or gt and dm.get("het_gan") is None else int(dm["nhin"]); g1 = dm if gt else None'''),
('''        du = None if sach or self.kq is None or dich not in self.kq.sach else self.kq.du(dich)      # LUẬT 3 (gio_than): dư của đường khi ô đang đứng chưa sạch
''',''),
('''            if gt:                                                            # đang ở khe thì chỉ hỏi phím DỌC sẽ bấm; chưa ở khe thì hỏi phím ngang vào khe
                X, s, ly = duong_nc.dung_gio(san, c, nl, x, y, i0, now, cho, lambda X, s, tr: tr or self._phim_duoc(x, y, v, giu, 0 if X > x else 1))
            else: X, s, ly = duong_nc.diem_dung(san, c, nl, x, y, i0, now, cho, tra, tt[1] if tt and tt[0] == "cot" else None, giu, thu_bit=True, mot=mot, ca=cd, tg=tg)
''','''            X, s, ly = duong_nc.diem_dung(san, c, nl, x, y, i0, now, cho, tra, tt[1] if tt and tt[0] == "cot" else None, giu, thu_bit=True, mot=mot, ca=cd, tg=tg, gt=g1)
'''),
('''            if not (kh or cd and not gt and viec in dm["tre_viec"])''','''            if not (kh or cd and viec in dm["tre_viec"])'''),
('''            if gt: X, s, ly = duong_nc.lan_doc_gio(san, c, dm, nl, x, y, v, o, sau, now, cho, self.ts["lech_re"], du, lambda X, s, tr: self._phim_duoc(x, y, v, giu, hy if tr else 0 if X > x else 1), giu, mot)
            else: X, s, ly = duong_nc.lan_doc_diem(san, c, nl, x, y, v, o, sau, now, cho, tra, tt[1] if tt and tt[0] == "cot" else None, self.ts["lech_re"], giu, nhin, mot=mot, px_f=px_f, tg=tg)
''','''            thu = (lambda X, s, tr: self._phim_duoc(x, y, v, giu, hy if tr else 0 if X > x else 1)) if gt else None      # LUẬT 4
            X, s, ly = duong_nc.lan_doc_diem(san, c, nl, x, y, v, o, sau, now, cho, tra, tt[1] if tt and tt[0] == "cot" else None, self.ts["lech_re"], giu, nhin, mot=mot, px_f=px_f, tg=tg, gt=g1, thu=thu)
'''),
('''        if gt: Y, d, ly, xa = duong_nc.lan_ngang_gio(san, c, dm, nl, x, y, v, o, now, cho, du, lambda Y, d, tr: self._phim_duoc(x, y, v, giu, hx if tr else 2 if Y > y else 3), giu, mot)
        else: Y, d, ly, xa = duong_nc.lan_ngang_diem(san, c, dm, nl, x, y, v, o, sau, now, cho, tra, dy_cu, self.ts["lech_re"], giu, px_f=px_f, mot=mot, nhin=nhin, tg=tg)
''','''        thu = (lambda Y, d, tr: self._phim_duoc(x, y, v, giu, hx if tr else 2 if Y > y else 3)) if gt else None
        Y, d, ly, xa = duong_nc.lan_ngang_diem(san, c, dm, nl, x, y, v, o, sau, now, cho, tra, dy_cu, self.ts["lech_re"], giu, px_f=px_f, mot=mot, nhin=nhin, tg=tg, gt=g1, thu=thu)
'''),
('ngoai and bool(dm.get("hen_khi_noi") and dm.get("vong_mem")) and not dm["co_vong"]','ngoai and bool(dm.get("hen_khi_noi") and dm.get("vong_mem")) and not dm["co_vong"]      # hen_khi_noi cần vong_mem'),
])
s=open(R+'nao_pro.py',encoding='utf-8').read()
a=s.index('    def _kip_noi('); b=s.index('    def _doi_duong(')
s=s[:a]+'''    def _hen_lai(self, duong, i0, x, y, v, giu):
        """LUẬT 5: hẹn nối có được lái thân nhịp này không. Có khi: việc "noi" / đích là ô nối / đang ở ô nối lúc còn < ve_noi giây; đã bấm quả 1; sắp đến hạn (dư giờ tới hộp bấm < hen_du).
        Không khi: hẹn còn xa, hoặc chạy thẳng tới tâm ô nối ngay bây giờ cũng đã quá giờ bấm muộn nhất (chắc lỡ)"""
        kh = self.kh; dm = self.dno; o = kh.get("o"); con = kh.get("tha", self.now) - self.now
        if self.dang[0] == "noi" or self.dang[1] == o or kh.get("k", 0) or i0 == o and con < dm["ve_noi"]: return True
        toi = self._gio_hop(duong, i0, x, y, v, giu)
        if toi is None: return False                                          # không biết đường tới ô nối (xa hơn 10 bước)
        cx, cy = tam_px(o); han = con + self.tsp["vong"]["tre_nhat"]
        if max(0.0, abs(x - cx) + abs(y - cy) - (O_PX - 2 * self.tsp["bien_space"])) / max(v, 60.0) > han: return False
        return self.now + con - toi - dm["noi_du"] < dm["hen_du"]

'''+s[b:]
# tach _gio_hop khoi _tra_vong
c1='''        (ý lấy từ patch Codex dở; bỏ phần dò nút kq.moi_nut của patch: khó soát, không cần cho hạn)"""
        kh, c = self.kh, self.dnc; o = kh.get("o"); v = max(v, 60.0)
'''
c2='''        toi = max(self.now, t - (O_PX / 2 - self.tsp["bien_space"]) / v) + re * 2 * c["tre_p95"]
        du = kh.get("tha", MAI) - toi - self.dno["noi_du"]
        return min(tra, du * v) if du > 0 else None
'''
assert s.count(c1)==1 and s.count(c2)==1
s=s.replace(c1,'''        (ý lấy từ patch Codex dở; bỏ phần dò nút kq.moi_nut của patch: khó soát, không cần cho hạn)"""
        toi = self._gio_hop(duong, i0, x, y, v, giu)
        if toi is None: return None
        du = self.kh.get("tha", MAI) - toi - self.dno["noi_du"]
        return min(tra, du * max(v, 60.0)) if du > 0 else None

    def _gio_hop(self, duong, i0, x, y, v, giu):
        """giờ tới hộp bấm của ô nối theo đường đang đi, gồm rẽ + trôi (công thức ở _tra_vong) | None: không biết"""
        kh, c = self.kh, self.dnc; o = kh.get("o"); v = max(v, 60.0)
''').replace(c2,'''        return max(self.now, t - (O_PX / 2 - self.tsp["bien_space"]) / v) + re * 2 * c["tre_p95"]
''')
open(R+'nao_pro.py','w',encoding='utf-8').write(s); print('ok')
