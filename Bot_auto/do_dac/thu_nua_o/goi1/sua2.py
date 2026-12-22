import sys
R='/Users/duy/Toolbomber/Bot_auto/nao_pro/'
def ap(F,ds):
    s=open(R+F,encoding='utf-8').read()
    for a,b in ds:
        if s.count(a)!=1: sys.exit('%s KHONG KHOP %d: %r'%(F,s.count(a),a[:100]))
        s=s.replace(a,b)
    open(R+F,'w',encoding='utf-8').write(s)
ap('duong_nc.py',[
('    "het_gan": False,  ','    "het_gan": None,   '),
('đi nửa ô tới ô trước chỗ hẹp rồi mới về giữa.\n','đi nửa ô tới ô trước chỗ hẹp rồi mới về giữa. None = tắt với luật cũ, bật với gio_than; false = tắt cả hai.\n'),
('chỗ CHỌN khe','chỗ CHỌN khe') if False else ('    # Chỉ ngoài pha farm. Cả bốn công tắc false = y hệt d54584d (não 201a5d6)\n','    # Chỉ ngoài pha farm. Cả bốn công tắc false = y hệt d54584d (não 201a5d6). gio_than cần ca_duong + tia_that, hen_khi_noi cần vong_mem: tắt công tắc nền thì luật mới cũng thôi\n'),
('khi việc đang làm là "noi" (đang múa / chờ / nhặt: đi khe như không có hẹn)','khi việc đang làm là "noi" hoặc đích chính là ô nối (đang múa / chờ / nhặt chỗ khác: đi khe như không có hẹn)'),
('def lan_doc_gio(san, c, dm, nl, x, y, v, o, sau, now, cho=(), lech=6.0, du=None, thu=None):','def lan_doc_gio(san, c, dm, nl, x, y, v, o, sau, now, cho=(), lech=6.0, du=None, thu=None, giu=None, mot=None):'),
('''    Đòi trống: ô bên của ô đang đứng + ô kế (thân đang thấp thì cả ô bên dưới); xa hơn thì tới gần mới xét. Hỏi tia (than_gio) trên quãng còn khe.
    Thứ tự: khe đang đứng > ít px đi thêm > gần.''','''    Đòi trống: ô bên của ô đang đứng + ô kế (thân đang thấp thì cả ô bên dưới); xa hơn thì tới gần mới xét (cột bên có tia trong quãng thì phải trống cả quãng). Hỏi tia (than_gio) trên quãng còn khe.
    Thứ tự: khe đang đứng > cột bên không có tia nào sắp tới (bom nổ lây sớm hơn lịch thì vẫn không dính) > ít px đi thêm > gần. mot: tia chỉ ở cột mình thì giữ khe ở lệch mot_dx cho có biên (như mot_cot cũ).'''),
('''    re = 0 if sau is None else max(-1, min(1, sau % COT - o[-1] % COT)); ung = []
    for s in (-1, 1):
        if not 0 <= cot + s < COT: continue
        if not (mo(san, cho, i0 + s) and mo(san, cho, o[1] + s) and (''','''    re = 0 if sau is None else max(-1, min(1, sau % COT - o[-1] % COT)); ung = []; gan = o[:3 if dm.get("het_gan") is False else 2]; y1 = tam_px(o[-1])[1]
    for s in (-1, 1):
        if not 0 <= cot + s < COT: continue
        if not (all(mo(san, cho, q + s) for q in gan) and ('''),
('''        ung.append((not tren, round(them_px(ex, s * D, re, lech) / 4), abs(ex - s * D), s, tren))
''','''        den = now + (abs(y1 - y) + abs(ex - s * D)) / vv + c["xa"]
        ben = bool(_tia(san, [q + s for q in o] + ([i0 + COT + s] if ey > 1.0 else []), now, den))
        if ben and not all(mo(san, cho, q + s) for q in o[len(gan):]): ly = "het_lan"; continue
        ung.append((not tren, ben, round(them_px(ex, s * D, re, lech) / 4), abs(ex - s * D), s, tren, den))
'''),
('    for *_, s, tren in sorted(ung):\n        X = cx + s * D; n = 1\n','    for *_, s, tren, den in sorted(ung):\n        X = cx + s * D; n = 1\n'),
('''        if thu is not None and not thu(X, s, tren): ly = "phim_chay"; continue
        return X, s, ""
    return None, 0, ly


def lan_ngang_gio(san, c, dm, nl, x, y, v, o, now, cho=(), du=None, thu=None):''','''        if thu is not None and not thu(X, s, tren): ly = "phim_chay"; continue
        if tren and mot is not None and _tia(san, o, now, den) and all(mo(san, cho, q + s) for q in o):
            Xm = mot_cot(san, c, nl, mot, x, y, v, giu, s, i0, [y, y + (VEC[giu][1] * v * c["tre_p95"] if giu is not None else 0.0), y1], now, den)
            if Xm is not None: return Xm, s, "mot_cot"
        return X, s, ""
    return None, 0, ly


def lan_ngang_gio(san, c, dm, nl, x, y, v, o, now, cho=(), du=None, thu=None, giu=None, mot=None):'''),
('''    c["dy"] = các mức lệch xuống thử lần lượt (khe_hang_11: chỉ 11 px, hàng dưới phải sạch lúc thân ở đó: than_gio)"""''','''    c["dy"] = các mức lệch xuống thử lần lượt (khe_hang_11: chỉ 11 px, hàng dưới phải sạch lúc thân ở đó: than_gio).
    Mức 8,5 mà hàng dưới còn đợt tia ở xa: đứng ở dy_san như lan_ngang_diem (quá 9 px San coi mình chịu tia hàng dưới) -> thêm giá trị cuối xa. mot: tia chỉ ở hàng mình thì hạ thêm cho có biên"""'''),
('''    if i0 // COT + 1 >= HANG: return None, 0, "cho_hep"
    if not all(mo(san, cho, q) for q in (o[1], i0 + COT, o[1] + COT)): return None, 0, "het_lan"
''','''    if i0 // COT + 1 >= HANG: return None, 0, "cho_hep", False
    gan = o[:3 if dm.get("het_gan") is False else 2]
    if not mo(san, cho, o[1]) or not all(mo(san, cho, q + COT) for q in gan): return None, 0, "het_lan", False
'''),
('''    x1 = tam_px(o[n])[0]
    for d in c["dy"]:
        tren = abs(ey - d) <= c["dy_giu"]; Y = cy + d
''','''    x1 = tam_px(o[n])[0]; xa = not dm.get("khe_hang_11") and any(san.sach_tu[q + COT] >= now for q in o); a, b = dm["dy_san_giu"]
    for d in [dm["dy_san"]] if xa else c["dy"]:
        tren = a <= ey <= b if xa else abs(ey - d) <= c["dy_giu"]; Y = cy + d
'''),
('''        if thu is not None and not thu(Y, d, tren): ly = "phim_chay"; continue
        return Y, d, ""
    return None, 0, ly
''','''        if thu is not None and not thu(Y, d, tren): ly = "phim_chay"; continue
        den = now + (abs(x1 - x) + abs(ey - d)) / max(v, 60.0) + c["xa"]
        if tren and mot is not None and _tia(san, o, now, den) and all(mo(san, cho, q + COT) for q in o):
            m = max(d, 11.5); Ym = mot_lan(san, c, nl, mot, x, y, v, giu, False, 1, i0, [x, x + (VEC[giu][0] * v * c["tre_p95"] if giu is not None else 0.0), x1], now, den, m)
            if Ym is not None: return Ym, m, "mot_hang", xa
        return Y, d, "", xa
    return None, 0, ly, xa
'''),
(') -> (y mục tiêu, dy, "") | (None, 0, lý do như lan_doc_gio).\n',') -> (y mục tiêu, dy, "", xa) | (None, 0, lý do như lan_doc_gio, xa).\n'),
])
ap('nao_pro.py',[
('''        ngoai = san.luoi.count("2") <= c["farm_thung"]; gt = ngoai and bool(dm.get("gio_than")); hen = ngoai and bool(dm.get("hen_khi_noi"))      # GÓI 1 (22/12 tối): bốn luật chỉ ngoài pha farm
''','''        ngoai = san.luoi.count("2") <= c["farm_thung"]                        # GÓI 1 (22/12 tối): bốn luật chỉ ngoài pha farm; mỗi luật cần công tắc nền của nó
        gt = ngoai and all(dm.get(k) for k in ("gio_than", "ca_duong", "tia_that")); hen = ngoai and bool(dm.get("hen_khi_noi") and dm.get("vong_mem")) and not dm["co_vong"]
'''),
('''            ve_noi = 0.0
            if viec != "noi" or kh.get("o") == i0 and kh.get("tha", MAI) - now > dm["hen_canh"]: kh = None; self._khe_hen = True
''','''            ve_noi = 0.0
            if viec != "noi" and dich != kh.get("o") or kh.get("o") == i0 and kh.get("tha", now) - now > dm["hen_canh"]: kh = None; self._khe_hen = True
'''),
('''self.ts["lech_re"], du, lambda X, s, tr: self._phim_duoc(x, y, v, giu, hy if tr else 0 if X > x else 1))''','''self.ts["lech_re"], du, lambda X, s, tr: self._phim_duoc(x, y, v, giu, hy if tr else 0 if X > x else 1), giu, mot)'''),
('''        if gt: (Y, d, ly), xa = duong_nc.lan_ngang_gio(san, c, dm, nl, x, y, v, o, now, cho, du, lambda Y, d, tr: self._phim_duoc(x, y, v, giu, hx if tr else 2 if Y > y else 3)), False
''','''        if gt: Y, d, ly, xa = duong_nc.lan_ngang_gio(san, c, dm, nl, x, y, v, o, now, cho, du, lambda Y, d, tr: self._phim_duoc(x, y, v, giu, hx if tr else 2 if Y > y else 3), giu, mot)
'''),
])
print('ok')
