"""kiem_muot.py (16/12/2026): MÔ PHỎNG VÒNG KÍN LIÊN TỤC để so chỉ số LIỀN MẠCH (DI_MUOT) trước / sau. KHÔNG cần game, KHÔNG bấm.

    .venv/bin/python train/kiem_tra/kiem_muot.py            # chạy 2 tiến trình con DI_MUOT=0 / 1, in bảng so
    .venv/bin/python train/kiem_tra/kiem_muot.py --mot      # chỉ chạy cấu hình env hiện tại (in 1 dòng JSON)

Khác kiem_farm_kin.py (đi 1 ô mỗi bước): ở đây thân có VỊ TRÍ THỰC (ô/s), phím có hiệu lực sau 0,05 s, ảnh não thấy cũ 0,05 s, khung 0,08–0,12 s,
xung (v.bam) chặn vòng lặp như tran.py; não chạy đúng các bước của NaoNe.buoc liên quan đi lại (_o_dung, _tim_duong_ne, viec_yen, _lac_trong_o,
_huong_di, _phanh / di_o, _bi_chan, _hoc_vat_can). Bàn = bố cục gốc Thuyền chiến 15 (DiaHinh), 1 nick, KHÔNG máy, không đồ rơi; bóng mình nổ 3,3 s
sau lúc bấm (tầm 2), tia 0,5 s, khối vỡ, dây chuyền; hộp thân ±0,25 ô chạm tia = chết.
Mô hình thân (CHƯA đo kỹ, chỉ để so tương đối): đi thẳng tốc v; lệch làn ngang thì game tự kéo về tâm làn với tốc v trước khi tiến (trượt góc; đo 16/12:
rẽ khi lệch -0,2..+1,0 ô vẫn đi được 76–94 %); không vượt tâm ô khi ô phía trước bị chặn (tường / thùng / bóng / hàng 0–1).
Chỉ số: % thời gian đứng (dịch < 0,12 ô trong 0,2 s), số lần nhả hết mũi tên rồi bấm lại < 0,5 s / phút, xung / phút, quãng đứng >= 1 s / phút,
bóng đặt, khối vỡ, số lần chết. Tiêu chí (thoát mã 1): DI_MUOT=1 không chết nhiều hơn, không đặt ít hơn 10 %, đứng ít hơn."""
import os, sys, json, random, subprocess
GOC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, GOC)

DIRV = {126: (0, -1), 125: (0, 1), 123: (-1, 0), 124: (1, 0)}
XUAT_PHAT = [(1, 5), (13, 5), (2, 12), (12, 12), (7, 9)]
TAM_X, TAM_Y = 0.54, 0.47
TRE_ANH, TRE_PHIM = 0.05, 0.05
HOP = 0.25


def chay(start, v_that, T=90.0, seed=0):
    import numpy as np
    from chung import hang_so as hs
    from nao import nao as N
    from nao.nao import NaoNe, Viec
    from nao import cua_goc
    from nao.dia_hinh import SAN, KHOI
    N.do_roi = lambda a, xet: {}
    rng = random.Random(seed)
    n = NaoNe("bluee_tap", False); a = np.zeros((632, 800, 3), np.uint8)
    dia = n.dia; ban = n.ban; di = n.di_o
    n.tam_minh = 2; n.t_dk = 0.0; n.ks = None
    bombs = {}; tia = {}
    x, y = start[0] + TAM_X, start[1] + TAM_Y
    lich = [(0.0, None)]    # (giây có hiệu lực, phím)
    vet = [(0.0, x, y)]     # vị trí thật
    dem = {"k0": 0, "k0_an": 0, "k0_tu_y": 0, "nha_buoc": 0, "lech": 0, "dat": 0, "thung": 0, "chet": 0, "khung": 0, "xung": 0, "an": 0, "nao_vao": 0, "vao": 0, "vao_tranh": 0, "nguy": 0, "nguy_ket": 0}   # tu13: an = khung thân an toàn; nao_vao / vao = lệnh não / lệnh cuối đưa thân vào ô nguy hiểm; nguy_ket = thân trong vùng nguy mà lệnh cuối không còn đường ra
    ky = []                 # (giây gửi, phím|None, "h"/"b")
    nhat_ky = []; recs = []
    nhan = []               # (giây, việc, phím, lý do di_o, độ dài đường, xung?, nguy?) mỗi khung: gán nhãn lúc đứng

    def chan(c, r, cur):
        if (c, r) == cur: return False
        if not (0 <= c < hs.COT and 0 <= r < hs.HANG): return True
        if r < 2 and (c, r) not in ban.hang_mo: return True   # 17/12 chiều: hàng 0–1 sàn (DiaHinh) đi được khi não mở (hang_mo), như game; trước: luôn chặn -> não đòi lên (7,1) mà thân không đi
        if (c, r) in hs.TUONG_THUYEN or (c, r) in ban.tuong_di: return True
        if dia.t[r, c] != SAN: return True
        return (c, r) in bombs

    def vat_ly(t0, t1):
        nonlocal x, y
        t = t0
        while t < t1 - 1e-9:
            h = min(0.005, t1 - t)
            k = None
            for te, kk in lich:
                if te <= t + 1e-9: k = kk
            if k is not None:
                d = DIRV[k]; ax = 0 if d[0] else 1; s = d[ax]
                c, r = int(round(x - TAM_X)), int(round(y - TAM_Y))
                if ax == 0:
                    off = y - (r + TAM_Y)
                    if abs(off) > 0.02 and not chan(c + s, r, (c, r)):   # trượt góc: kéo về tâm làn trước
                        y -= max(-v_that * h, min(v_that * h, off))
                    elif abs(off) > 0.02: pass
                    else:
                        nx = x + s * v_that * h
                        if chan(c + s, r, (c, r)): nx = min(nx, c + TAM_X) if s > 0 else max(nx, c + TAM_X)
                        x = nx
                else:
                    off = x - (c + TAM_X)
                    if abs(off) > 0.02 and not chan(c, r + s, (c, r)):
                        x -= max(-v_that * h, min(v_that * h, off))
                    elif abs(off) > 0.02: pass
                    else:
                        ny = y + s * v_that * h
                        if chan(c, r + s, (c, r)): ny = min(ny, r + TAM_Y) if s > 0 else max(ny, r + TAM_Y)
                        y = ny
            t += h
            vet.append((t, x, y))

    def p_luc(t):
        for tt, xx, yy in reversed(vet):
            if tt <= t + 1e-9: return (round(xx, 2), round(yy, 2))
        return (round(vet[0][1], 2), round(vet[0][2], 2))

    now = 1.0; vet[0] = (now, x, y); lich = [(now, None)]
    while now < T:
        # nổ
        for o, (td, tm) in list(bombs.items()):
            if now < td + 3.3: continue
            del bombs[o]; blast = [o]
            for dc, dr in ((0, -1), (0, 1), (-1, 0), (1, 0)):
                for k in range(1, tm + 1):
                    c, r = o[0] + dc * k, o[1] + dr * k
                    if not (0 <= c < hs.COT and 0 <= r < hs.HANG) or (c, r) in hs.TUONG_THUYEN: break
                    tt = dia.t[r, c]
                    if tt == KHOI: dia.t[r, c] = SAN; dem["thung"] += 1; blast.append((c, r)); break
                    if tt != SAN: break
                    blast.append((c, r))
            for q in blast: tia[q] = now + 0.5
            for o2 in list(bombs):
                if o2 in blast: bombs[o2] = (now - 3.3, bombs[o2][1])
            ban.no_roi[o] = (now, n.tam_minh); getattr(ban, "_cu", {}).pop(o, None); ban.thay.pop(o, None); ban.tam_rieng.pop(o, None)
        tia = {q: t for q, t in tia.items() if t > now}
        for o in list(n.bong_minh):
            if now - n.bong_minh[o] > 3.9: n.bong_minh.pop(o)
        if any((c, r) in tia for c in (int(x - HOP), int(x + HOP)) for r in (int(y - HOP), int(y + HOP))):
            dem["chet"] += 1
            if os.environ.get("KM_VET"):
                print(f"CHẾT {start} v={v_that} lúc {now:.2f} thân ({x:.2f},{y:.2f}) tia {sorted(tia)}")
                for q in nhat_ky[-int(os.environ.get("KM_VET")):]: print("   ", q)
            break
        ban.hop = dia.hop() - ban.tuong_chan
        ban.no_roi = {o: vv for o, vv in ban.no_roi.items() if now < vv[0] + hs.TIA_LAU + 0.1}
        nuoc = set(tia)
        # não (ảnh cũ TRE_ANH)
        p = p_luc(now - TRE_ANH)
        v = Viec(); n.lenh_dio = None; n.move_ghi = None; n.dat_k = None
        n.p_cu, n.t_p, n.p_hien = p, now, p
        n.p_lich = [q for q in n.p_lich if now - q[0] <= 0.5] + [(now, p)]
        toi, than = n._o_dung(p, False); n.than_hien = set(than)
        if getattr(N, "MOVE_LIEN", False):   # như nao.buoc (17/12 chiều)
            tc_ = getattr(n, "than_cu", None); than0 = set(than)
            if tc_ is not None and now - tc_[0] <= 0.3: than = set(than) | {o for o in tc_[1] if abs(o[0] - toi[0]) <= 1 and abs(o[1] - toi[1]) <= 1}
            n.than_cu = (now, than0)
        n._hang_mo(toi, False)
        di.cap_nhat(now, p, False, bat_s=False, nuoc=nuoc)
        ban.buoc = di.toc.s_moi_o_cham() if (di.toc.do_duoc and not N.DI_MUOT) else n.buoc_nick; ban.tam_cong = 0
        ban.duong_cu = set(n.duong_cu); ban.toi_hien = toi; ban.che_than = {toi}; ban.che_o = set()
        duong, te, lan2, xuyen, viec, xa = n._tim_duong_ne(now, toi, than, [], nuoc, nuoc)
        if duong == [] and te is None and n._farm_duoc(now):
            d2, vi = n.viec_yen(a, now, toi, [], nuoc, xa, v)
            if d2: duong, viec = d2, vi
        dd = None
        if hs.DI_CO_DICH and not duong and te is None and not v.bam and not n.khong_di and (n.t_cho_dat is None or now - n.t_cho_dat >= hs.DAT_CHO_MAX):
            dd = n._lac_trong_o(toi, now, v)
        if dd is not None: duong, viec = dd.duong, "lac"
        n.duong_cu = list(duong) if duong else []
        khong = n.khong_di
        if dd is not None: huong = dd.huong; n.khong_di = False; khong = False
        elif khong: huong = None; n.khong_di = False
        else: huong = n._huong_di(duong, p, toi, False, nuoc, now)
        if dd is not None: di.ghi_lenh(now, huong)
        else:
            di.qua_dich = bool(N.MUOT_XUYEN and viec in ("tuan", "vong") and te is None and (not N.MUOT_QUA_SACH or n._truoc_sach(duong, toi, now, nuoc))) \
                or bool(N.GOC_QUA and viec in ("ne", "tuan", "vong") and n._qua_goc(duong, toi, nuoc))   # như nao.buoc (tu13)
            huong = n._phanh(v, now, p, huong, duong, toi, False, nuoc, khong, te)
            if N.MUOT_NE_LAI and not N.NE_GOC and viec == "ne" and te is not None and duong and n.lenh_dio is not None and n.lenh_dio.bac:   # như nao.buoc
                n.n_bac = getattr(n, "n_bac", 0) + 1
                if n.n_bac >= 2:
                    r = n._ne_lai(v, now, p, toi, than, [], nuoc, nuoc, duong, te)
                    if r is not None: duong, te, huong = r; n.duong_cu = list(duong)
            else: n.n_bac = 0
        if N.MUOT_LAC_CHO and not getattr(N, "MOVE_LIEN", False) and (huong is None or (dd is not None and (dd.ghi or {}).get("pha") == "lac")) and not v.bam and not khong \
           and viec not in ("toi_dat", "nhat", "dat", "day") and (n.t_cho_dat is None or now - n.t_cho_dat >= hs.DAT_CHO_MAX):
            k_lac = n._lac_cho(now, p, nuoc, te is not None or viec in ("ne", "ket"))   # như nao.buoc
            if isinstance(k_lac, tuple): huong = None; v.bam.append(k_lac)
            elif k_lac is not None: huong = k_lac
        n._goc_ctx = {"p": p, "doan": False, "nuoc_nay": nuoc, "nuoc": nuoc}   # tu13: như nao.buoc (cửa an toàn cua_goc)
        r0 = None if khong else cua_goc.kiem_lenh(n, now, huong, v.bam)   # lệnh của não TRƯỚC cửa
        if N.NE_GOC and not khong: huong, v.bam, _g = cua_goc.duyet_lenh(n, now, huong, v.bam)
        n._bi_chan([] if dd is not None else duong, huong, p, toi, False, now, v, te is not None, hs.NE_GIU_PHIM and dd is None and te is not None and te - now < hs.NE_GIU_TE)
        n._hoc_vat_can([] if dd is not None else duong, huong, p, toi, False, now, v)
        if getattr(N, "MOVE_LIEN", False): huong = n._move_lien(now, huong, v)   # 17/12 chiều: như nao.buoc (luật 48)
        n.k_giu = huong
        r1 = None if khong else (cua_goc.kiem_lenh(n, now, huong, v.bam) if (N.NE_GOC or getattr(N, "MOVE_LIEN", False)) else r0)   # lệnh cuối gửi đi
        if r0 is not None and r0["an"]:
            dem["an"] += 1; dem["nao_vao"] += r0["vao"]; dem["vao"] += r1["vao"]; dem["vao_tranh"] += r1["vao"] and r1["tranh_duoc"]
            if r1["vao"] and os.environ.get("KM_VAO"): print("VAO", round(now, 2), (n.move_ghi or {}).get("ly", "nao"), r1.get("k"), r1.get("moi"), r1.get("g"), viec, (n.lenh_dio.ly_do if n.lenh_dio is not None else ""), flush=True)
        elif r1 is not None:
            dem["nguy"] += 1; dem["nguy_ket"] += r1["vao"]
            if r1["vao"] and os.environ.get("KM_VAO"): print("KET", round(now, 2), (n.move_ghi or {}).get("ly", "nao"), r1.get("k"), r1.get("thoat"), r1.get("g"), viec, (n.lenh_dio.ly_do if n.lenh_dio is not None else ""), flush=True)   # (17/12 chiều: đo SAU lớp MOVE_LIEN = lệnh thật gửi đi)
        dem["k0"] += huong is None; dem["k0_an"] += huong is None and te is None
        if n.move_ghi and n.move_ghi.get("ly") == "nha_buoc": dem["nha_buoc"] += 1
        elif huong is None: dem["k0_tu_y"] += 1   # nhả mà không phải vì an toàn (MOVE_LIEN=0: mọi lần nhả)
        dat_cho = None
        for s in v.dong:
            if isinstance(s, str) and " dat_bong " in s:
                dat_cho = tuple(json.loads(s.split(" dat_bong ")[1].split(" chay ")[0])); dem["dat"] += 1
        dem["khung"] += 1
        recs.append({"t": round(now, 3), "toi": [p[0], p[1]], "duong": [list(o) for o in duong] if duong else duong, "doan": False, "viec": viec, "te": None if te is None else te - now,
                     "dio": {"ld": n.lenh_dio.ly_do if n.lenh_dio is not None else "", "h": huong}})
        nhat_ky.append((round(now, 2), (round(x, 2), round(y, 2)), p, toi, viec, duong[:4] if duong else duong, None if te is None else round(te - now, 2), huong, n.lenh_dio.ly_do if n.lenh_dio is not None else "", sorted(bombs)) + ((n.goc_ghi, n.move_ghi) if os.environ.get("KM_GOC") else ()))
        nhan.append((now, viec, huong, (n.lenh_dio.ly_do if n.lenh_dio is not None else ""), len(duong or []), bool(v.bam), te is not None))
        if dat_cho is not None:   # Space có hiệu lực sau TRE_PHIM (phím cũ còn giữ): bóng rơi ở ô THẬT của thân lúc đó (17/12 chiều: đo đặt khi đang đi)
            vat_ly(now, now + TRE_PHIM)
            o_that = (int(round(x - TAM_X)), int(round(y - TAM_Y)))
            if o_that != dat_cho:
                dem["lech"] += 1
                if os.environ.get("KM_LECH"): print("LECH", round(now, 2), "não", dat_cho, "thật", o_that, "p", p, "thân", (round(x, 2), round(y, 2)), "mau", [(round(t, 2), q) for t, q in list(di.mau)[-3:]], "lich", [(round(t, 2), k) for t, k in di.lich[-4:]], flush=True)
            bombs[o_that] = (now, 2)
        # gửi phím như tran.py: thả nếu None, xung chặn vòng, rồi giữ hướng
        dt_khung = rng.uniform(0.08, 0.12); t_gui = now
        if huong is None: lich.append((t_gui + TRE_PHIM, None)); ky.append((t_gui, None, "h"))
        for k, giu in v.bam:
            if k in DIRV:
                lich.append((t_gui + TRE_PHIM, k)); lich.append((t_gui + TRE_PHIM + giu, huong)); ky.append((t_gui, k, "b" if huong is None else "bg")); dem["xung"] += 1   # 17/12 chiều: xung lúc đang giữ phím khác (MOVE_LIEN, tran.py giữ phím trước): nhả xung là về phím đang giữ, không nhả hết
                t_gui += giu
        if huong is not None: lich.append((t_gui + TRE_PHIM, huong)); ky.append((t_gui, huong, "h"))
        lich = lich[-20:]
        vat_ly(vet[-1][0] if dat_cho is not None else now, t_gui + dt_khung); now = t_gui + dt_khung
    # chỉ số
    T_do = now - 1.0
    mau = vet[::10]
    dung = 0.0; lang = 0; cur = 0.0; theo = {}
    import bisect
    tn = [q[0] for q in nhan]
    j = 0
    for i in range(len(mau) - 1):
        t0, x0, y0 = mau[i]
        while j < len(mau) and mau[j][0] < t0 + 0.2: j += 1
        if j >= len(mau): break
        dt = mau[i + 1][0] - t0
        if max(abs(mau[j][1] - x0), abs(mau[j][2] - y0)) < 0.12:
            dung += dt; cur += dt
            k = bisect.bisect_right(tn, t0) - 1
            if k >= 0:
                q = nhan[k]; lb = f"{q[1]}|{'giu' if q[2] is not None else 'nha'}|{q[3]}|{'nguy' if q[6] else ''}"
                theo[lb] = theo.get(lb, 0.0) + dt
        else:
            if cur >= 1.0: lang += 1
            cur = 0.0
    if cur >= 1.0: lang += 1
    giu = None; t_nha = None; nha_bam = 0
    for t, k, loai in ky:
        if loai == "b":
            if giu is None and t_nha is not None and t - t_nha < 0.5: nha_bam += 1
            t_nha = t; continue
        if k is None:
            if giu is not None: t_nha = t
            giu = None
        else:
            if giu is None and t_nha is not None and t - t_nha < 0.5: nha_bam += 1
            giu = k
    ph = T_do / 60.0
    # 17/12 chiều (luật 48): quãng ĐỨNG liền >= 0,3 s (thân dịch < 0,12 ô trong 0,2 s): "nha" = có khung không giữ phím nào, "ep" = giữ phím suốt (ép tường có chủ đích); an = mọi khung te None
    qd = []; c0 = None
    for i in range(len(mau) - 1):
        t0, x0, y0 = mau[i]
        j = i
        while j < len(mau) and mau[j][0] < t0 + 0.2: j += 1
        if j >= len(mau): break
        if max(abs(mau[j][1] - x0), abs(mau[j][2] - y0)) < 0.12:
            if c0 is None: c0 = [t0, t0]
            c0[1] = mau[i + 1][0]
        elif c0 is not None: qd.append(c0); c0 = None
    if c0 is not None: qd.append(c0)
    d03 = {"nha_an": 0, "nha_nguy": 0, "ep_an": 0, "ep_nguy": 0}; s03 = 0.0
    for t0, t1 in qd:
        if t1 - t0 + 0.2 < 0.3: continue
        ks = [q for q in nhan if t0 - 0.12 <= q[0] <= t1]
        kieu = "nha" if any(q[2] is None for q in ks) else "ep"
        d03[kieu + ("_nguy" if any(q[6] for q in ks) else "_an")] += 1; s03 += t1 - t0 + 0.2
    nha_het = 0; _g = None
    for t, k, loai in ky:   # lần chuyển từ "đang giữ" sang "không phím nào" (nhả hết; xung mũi tên = bấm rồi nhả cũng tính, trừ xung lúc đang giữ phím khác "bg")
        if loai == "bg": continue
        if loai == "b": nha_het += 1; _g = None; continue
        if k is None and _g is not None: nha_het += 1
        _g = k
    from cong_cu.cham_diem import _truot
    tr = _truot(recs); truot = len(tr)
    if os.environ.get("KM_TRUOT"):
        import bisect, collections
        ts = [r["t"] for r in recs]; c = collections.Counter()
        for t, o, vv in tr:
            i = bisect.bisect_right(ts, t)
            win = [r for r in recs[max(0, i - 8):i] if t - 0.6 <= r["t"] <= t]
            plan = [r for r in win if r["t"] <= t - 0.3 and r.get("duong")]
            lds = {r["dio"]["ld"] for r in win}
            c[(plan[-1]["viec"] if plan else "?", ",".join(sorted(x for x in lds if x)))] += 1
        print("TRUOT", start, v_that, c.most_common(8))   # cùng định nghĩa cột "trượt" của cham_diem (vượt ô dừng / rẽ > 0,3 ô)
    return {"k0_pct": round(100 * dem["k0"] / max(1, dem["khung"]), 2), "k0_an_pct": round(100 * dem["k0_an"] / max(1, dem["khung"]), 2), "k0_tu_y_pct": round(100 * dem["k0_tu_y"] / max(1, dem["khung"]), 2), "nha_het_ph": round(nha_het / ph, 1), "nha_buoc": dem["nha_buoc"],
            "dung03_nha_an_ph": round(d03["nha_an"] / ph, 2), "dung03_nha_nguy_ph": round(d03["nha_nguy"] / ph, 2), "dung03_ep_an_ph": round(d03["ep_an"] / ph, 2), "dung03_ep_nguy_ph": round(d03["ep_nguy"] / ph, 2), "dung03_s_pct": round(100 * s03 / T_do, 1), "lech": dem["lech"],
            "truot_ph": round(truot / ph, 2), "T": round(T_do, 1), "dung_pct": round(100 * dung / T_do, 1), "nha_bam_ph": round(nha_bam / ph, 1), "xung_ph": round(dem["xung"] / ph, 1),
            "lang_ph": round(lang / ph, 2), "dat": dem["dat"], "thung": dem["thung"], "chet": dem["chet"], "_theo": theo,
            "an": dem["an"], "nao_vao": dem["nao_vao"], "vao": dem["vao"], "vao_tranh": dem["vao_tranh"], "nguy": dem["nguy"], "nguy_ket": dem["nguy_ket"]}


def mot():
    tong = {}; theo = {}
    for v_that in (5.0, 6.5):
        for i, st in enumerate(XUAT_PHAT):
            kq = chay(st, v_that, seed=i)
            th = kq.pop("_theo")
            for k, val in th.items(): theo[k] = theo.get(k, 0.0) + val
            for k, val in kq.items(): tong.setdefault(k, []).append(val)
    g = {k: (round(sum(v) / len(v), 2) if k not in ("dat", "thung", "chet", "an", "nao_vao", "vao", "vao_tranh", "nguy", "nguy_ket", "nha_buoc", "lech") else sum(v)) for k, v in tong.items()}
    T = sum(tong["T"])
    g["dung_vi"] = {k: round(100 * x / T, 1) for k, x in sorted(theo.items(), key=lambda z: -z[1])[:10]}
    print(json.dumps(g))


if __name__ == "__main__":
    if "--mot" in sys.argv: mot(); sys.exit(0)
    KHOA = sys.argv[sys.argv.index("--so") + 1] if "--so" in sys.argv else "DI_MUOT"   # tu13: --so NE_GOC = so cửa an toàn tắt / bật
    kq = {}
    for m in ("0", "1"):
        env = dict(os.environ, **{KHOA: m})
        r = subprocess.run([sys.executable, os.path.abspath(__file__), "--mot"], env=env, capture_output=True, text=True)
        dong = [s for s in r.stdout.splitlines() if s.startswith("{")]
        if not dong: print(f"{KHOA}={m}: lỗi\n{r.stderr[-2000:]}"); sys.exit(1)
        kq[m] = json.loads(dong[-1]); print(f"{KHOA}={m}: {kq[m]}")
    a, b = kq["0"], kq["1"]
    if KHOA == "DI_MUOT": ok = b["chet"] <= a["chet"] and b["dat"] >= 0.9 * a["dat"] and b["dung_pct"] < a["dung_pct"]
    else: ok = b["chet"] <= a["chet"] and b["dat"] >= 0.9 * a["dat"] and b["dung_pct"] <= a["dung_pct"] + 1.0 and b["vao"] <= a["vao"]
    print("ĐẠT" if ok else "HỎNG", f"(đứng {a['dung_pct']}% -> {b['dung_pct']}%, trượt {a['truot_ph']} -> {b['truot_ph']}/ph, nhả-bấm {a['nha_bam_ph']} -> {b['nha_bam_ph']}/ph, bóng {a['dat']} -> {b['dat']}, chết {a['chet']} -> {b['chet']}, "
          f"lệnh vào ô nguy {a['vao']}/{a['an']} -> {b['vao']}/{b['an']} khung an toàn (não đề nghị {a['nao_vao']} -> {b['nao_vao']}), vùng nguy hết đường {a['nguy_ket']}/{a['nguy']} -> {b['nguy_ket']}/{b['nguy']})")
    sys.exit(0 if ok else 1)
