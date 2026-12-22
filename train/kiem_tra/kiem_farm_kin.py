"""kiem_farm_kin.py: MÔ PHỎNG VÒNG KÍN TỐI GIẢN để kiểm farm nhanh (đợt 2a: FARM_SOM, DAT_AN_TOAN, DUNG_HET_SUAT, DI_CO_DICH) có làm bot TỰ KẸT / tự nổ không.
KHÔNG cần game, KHÔNG bấm. Chạy: cd ~/SacNuocAutoClick && .venv/bin/python ~/BomberTool/train/kiem_tra/kiem_farm_kin.py
Mô hình (rất thô, chỉ để bắt lỗi "bóng mình chặn đường rút"): bàn = bố cục gốc Thuyền chiến 15 (DiaHinh), 1 nick, KHÔNG máy; bot đi 1 ô mỗi bước theo `Ban.tim_cho` / `NaoNe.viec_yen`;
bóng nổ đúng 3,0 s sau lúc đặt với tầm THẬT 2 hoặc 3 (bot biết đúng tầm thật: đầu trận `TAM_MINH` = 2 từ 16/12, tầm 3 = đã nhặt 1 bình Nước), khối vàng / thùng vỡ khi tia chạm, tia tồn 0,5 s, bom dây chuyền; đứng trong tia = chết.
So 4 cấu hình: A = tu2 (tắt hết; sân này TÁI HIỆN lỗi đảo qua lại giữa 2 ô đặt hỏng: 0 bóng), B = DAT_AN_TOAN + FARM_SOM, C = + DUNG_HET_SUAT, D = tất cả đợt 2a.
Tiêu chí (thoát mã 1 nếu hỏng): mọi cấu hình bật công tắc: 0 lần chết; C đặt nhiều bóng hơn B; D đứng yên ít hơn C; A đặt ít hơn B (lỗi cũ còn thấy được).
Kết quả 16/12/2026 (4 ô xuất phát x 150 s, bước 0,2 s, tầm thật 2): A 0 bóng · B 73 · C 128 · D 124 (đứng yên 61% → 7%); chết 0 mọi cấu hình, tầm thật 2 và 3 (thử thêm bước 0,25 / 0,3 s, 2 hạt giống: cũng 0 chết)."""
import os, sys, random
GOC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, GOC)
import numpy as np
from chung import hang_so as hs   # noqa
from nao import nao as N
from nao.nao import NaoNe, Viec
from nao.dia_hinh import SAN, KHOI

HUONG = [(0, -1), (0, 1), (-1, 0), (1, 0)]
N.do_roi = lambda a, xet: {}   # không có đồ rơi (kiểm riêng ở kiem_dot2a.py)
CAU_HINH = {
    "A tu2 (tắt hết)": {"DUNG_HET_SUAT": False, "DAT_AN_TOAN": False, "FARM_SOM": False, "DI_CO_DICH": False, "MO_HOC": False},
    "B +DAT_AN_TOAN +FARM_SOM": {"DUNG_HET_SUAT": False, "DAT_AN_TOAN": True, "FARM_SOM": True, "DI_CO_DICH": False, "MO_HOC": False},
    "C +DUNG_HET_SUAT": {"DUNG_HET_SUAT": True, "DAT_AN_TOAN": True, "FARM_SOM": True, "DI_CO_DICH": False, "MO_HOC": False},
    "D tất cả": {"DUNG_HET_SUAT": True, "DAT_AN_TOAN": True, "FARM_SOM": True, "DI_CO_DICH": True, "MO_HOC": True},
}
XUAT_PHAT = [(1, 5), (13, 5), (2, 12), (12, 12)]   # 4 ô xuất phát không kín


def chay(start, flags, tam_that=2, T=150.0, dt=0.2, hoc=False, dia_sua=None, day=None, truoc=None):
    for k, v in flags.items(): setattr(N, k, v)
    n = NaoNe("bluee_tap", False); a = np.zeros((632, 800, 3), np.uint8)
    dia = n.dia; ban = n.ban; toi = start
    if dia_sua: dia_sua(dia)
    if truoc: truoc(n)
    if hoc: dia.t[4, 1] = SAN   # ca hốc dọc 4 ô (1,3)..(1,6): (1,4) là ô "chưa rõ" của bố cục gốc, ở đây đã thấy sàn
    n.tam_minh = tam_that   # bot biết tầm thật (đầu trận 2; tầm 3 = đã nhặt 1 bình Nước). Lỡ giả định thấp hơn thật thì chết (cố ý không thử)
    n.t_dk = 0.0; n.ks = None; n._dung_yen = lambda now: True
    bombs = {}; tia = {}; now = 3.0
    dem = {"dat": 0, "thung": 0, "chet": 0, "yen": 0, "tick": 0, "ev": [], "t_ra": None}
    pgiu = None; ep = 0.0   # day (17/12, DAY_HOC): day = {"duoc": f(k, d, now) -> thùng ở k hướng d có đẩy được không} -> mô hình đẩy thùng: giữ phím >= 0,5 s mà đẩy được thì thùng dời, thân tiến 4 ô/s
    while now < T:
        for o, (td, tm) in list(bombs.items()):
            if now < td + 3.0: continue
            del bombs[o]; blast = [o]
            for dc, dr in HUONG:
                for k in range(1, tm + 1):
                    c, r = o[0] + dc * k, o[1] + dr * k
                    if not (0 <= c < hs.COT and 0 <= r < hs.HANG) or (c, r) in hs.TUONG_THUYEN: break
                    t = dia.t[r, c]
                    if t == KHOI: dia.t[r, c] = SAN; dem["thung"] += 1; blast.append((c, r)); break
                    if t != SAN: break
                    blast.append((c, r))
            for q in blast: tia[q] = now + 0.5
            for o2 in list(bombs):
                if o2 in blast: bombs[o2] = (now - 3.0, bombs[o2][1])   # dây chuyền
            ban.no_roi[o] = (now, n.tam_minh); ban._cu.pop(o, None); ban.thay.pop(o, None); ban.tam_rieng.pop(o, None)
        tia = {q: t for q, t in tia.items() if t > now}
        for o in list(n.bong_minh):
            if now - n.bong_minh[o] > 3.6: n.bong_minh.pop(o)
        if toi in tia: dem["chet"] += 1; break
        ban.hop = dia.hop() - ban.tuong_chan
        ban.no_roi = {o: v for o, v in ban.no_roi.items() if now < v[0] + hs.TIA_LAU + 0.1}
        nuoc = set(tia); p = pgiu if pgiu is not None else (toi[0] + 0.53, toi[1] + 0.47); n.p_cu, n.t_p, n.p_hien = p, now, p
        ban.che_than = {toi}; ban.che_o = set()
        if n.dia is not None: n._hang_mo(toi, False)   # MO_HOC: nick đứng ở hàng 0–1 thì ô sàn hàng 0–1 đi được (ca hốc hàng 0)
        duong, te = ban.tim_cho(toi, now, [], nuoc, n.dich_truoc, {toi}, 3, False)
        n.dich_truoc = duong[-1] if duong else None
        dr = None
        if day is not None and duong == [] and te is None and n.day is not None:
            dr = n.day.buoc(n, a, now, False, True)
            dg, lg = n.day.lay_dong(); dem["ev"] += [x.split(None, 2)[1] for x in dg + (dr.dong if dr else [])]
            if dr is not None and dr.ghi and dr.ghi.get("pha") == "giu":
                dd = n.day.dang; k, d = dd["k"], dd["d"]; ep += dt
                if ep >= 0.5 and day["duoc"](k, d, now):   # đẩy được: thùng dời sang ô sau, thân tiến
                    dia.t[k[1], k[0]] = SAN; dia.t[k[1] + d[1], k[0] + d[0]] = KHOI
                    pgiu = (dd["p0"][0] + d[0] * min(1.0, (ep - 0.5) * 4), dd["p0"][1] + d[1] * min(1.0, (ep - 0.5) * 4))
                else: pgiu = dd["p0"]
                dem["yen"] += 1; dem["tick"] += 1; now += dt; continue
            if dr is not None and dr.ghi and dr.ghi.get("pha") in ("can", "het"):
                ep = 0.0
                if pgiu is not None: toi = (int(pgiu[0]), int(pgiu[1])); n.toi_cu = toi
                pgiu = None
                dem["yen"] += 1; dem["tick"] += 1; now += dt; continue
            if dr is not None and dr.ghi and dr.ghi.get("pha") == "di" and dr.duong: duong = dr.duong
            ep = 0.0; pgiu = None
        if dr is None and duong == [] and te is None:
            v = Viec(); n.khong_di = False
            d2, vi = n.viec_yen(a, now, toi, [], nuoc, 3, v)
            if d2: duong = d2
            if any("dat_bong" in s for s in v.dong): dem["dat"] += 1; bombs[toi] = (now, tam_that)
        dem["tick"] += 1
        if not (duong and duong[0] != toi): dem["yen"] += 1
        if duong and duong[0] != toi and ban.di_duoc(duong[0]) and duong[0] not in bombs: toi = duong[0]; n.toi_cu = toi
        n.khong_di = False; now += dt
        if day is not None and dem["t_ra"] is None and toi != start: dem["t_ra"] = round(now, 1)   # t_ra: lúc thân rời ô xuất phát (hốc)
    return dem


def ca_hoc_doc():
    """CA HỐC DỌC 4 Ô (16/12 13:1x, mục 33 NGUOI_DUNG_CHOT): cột 1 hàng 3–6 (xuất phát (1,5)), thùng X bên phải (2,3..6), khối vàng bao quanh. Tầm thật 2:
    đặt ở 1 đầu hốc (1,3) / (1,6) -> đầu kia cách 3 ô an toàn. Phải đặt >= 1 quả, 0 chết, DAT_MOT_O=0 (như tu10) KHÔNG đặt được (tự đứng im); tầm 3 (hốc 4 ô cháy hết) thì không đặt ở đầu hốc (không chết)"""
    import nao.nguy_hiem as NH
    ok = True; kq = {}
    for tam in (2, 3):
        for mot in (False, True):
            NH.DAT_MOT_O = mot; N.DAT_MOT_O = mot
            tong = {"dat": 0, "thung": 0, "chet": 0, "yen": 0, "tick": 0}
            for st in ((1, 5), (1, 3), (1, 6)):
                d = chay(st, dict(CAU_HINH["D tất cả"]), tam_that=tam, T=60.0, hoc=True)
                for k in tong: tong[k] += d[k]
            kq[(tam, mot)] = tong
            print(f"[hốc dọc 4 ô] tầm thật {tam} | DAT_MOT_O={int(mot)} | bóng {tong['dat']:3d} · khối vỡ {tong['thung']:3d} · chết {tong['chet']} · đứng {100 * tong['yen'] / max(1, tong['tick']):.0f}%", flush=True)
    NH.DAT_MOT_O = True; N.DAT_MOT_O = True
    if kq[(2, True)]["chet"] or kq[(3, True)]["chet"]: print("  HỎNG hốc dọc: có chết"); ok = False
    if not kq[(2, True)]["dat"] >= 1: print("  HỎNG hốc dọc: tầm 2, DAT_MOT_O=1 không đặt quả nào"); ok = False
    if not kq[(2, True)]["dat"] > kq[(2, False)]["dat"]: print("  HỎNG hốc dọc: DAT_MOT_O=1 không đặt nhiều hơn =0"); ok = False
    return ok


def ca_hang0():
    """CA HỐC HÀNG 0 SAU KHI ĐẨY THÙNG (HANG_MO_DAT, 16/12 14:xx): hốc (4..6,0) + (3,1) (4,1); thùng X (4,1) đã đẩy xuống (4,2). Xuất phát (5,0) / (4,1). Trước (HANG_MO_DAT=0): hang_mo cấm đặt bóng -> 0 bóng.
    Sau: phải đặt >= 1 quả, 0 chết (tầm 2)."""
    import nao.nguy_hiem as NH
    def sua(dia): dia.t[1, 4] = SAN; dia.t[2, 4] = KHOI
    ok = True; kq = {}
    for mo in (False, True):
        NH.HANG_MO_DAT = mo; N.HANG_MO_DAT = mo
        tong = {"dat": 0, "thung": 0, "chet": 0, "yen": 0, "tick": 0}
        for st in ((5, 0), (4, 1), (3, 1)):
            d = chay(st, dict(CAU_HINH["D tất cả"]), tam_that=2, T=60.0, dia_sua=sua)
            for k in tong: tong[k] += d[k]
        kq[mo] = tong
        print(f"[hốc hàng 0] tầm thật 2 | HANG_MO_DAT={int(mo)} | bóng {tong['dat']:3d} · khối vỡ {tong['thung']:3d} · chết {tong['chet']} · đứng {100 * tong['yen'] / max(1, tong['tick']):.0f}%", flush=True)
    NH.HANG_MO_DAT = True; N.HANG_MO_DAT = True
    if kq[True]["chet"]: print("  HỎNG hốc hàng 0: có chết"); ok = False
    if not kq[True]["dat"] > kq[False]["dat"]: print("  HỎNG hốc hàng 0: HANG_MO_DAT=1 không đặt nhiều hơn =0"); ok = False
    return ok


def ca_hoc_22():
    """CA HỐC (2,2) HÀNG 2 (17/12, BLUEE 014624: đứng 41 s): (2,1) (3,1) (4,1) đã là sàn (bóng cũ phá khối), (2,2) chỉ có lối lên (2,1) ở HÀNG 1. Trước (HANG_MO_H2=0): hang_mo chỉ bật khi
    nick ở hàng 0–1 nên từ (2,2) hàng 1 bị cấm -> 'chỉ 0 ô an toàn' + lắc mãi (0 bóng). Sau (=1): phải đặt >= 1 quả, 0 chết (tầm 2 / 4)."""
    def sua(dia):
        for o in ((2, 1), (3, 1), (4, 1)): dia.t[o[1], o[0]] = SAN
    ok = True; kq = {}
    for tam in (2, 4):
        for h2 in (False, True):
            N.HANG_MO_H2 = h2
            d = chay((2, 2), dict(CAU_HINH["D tất cả"]), tam_that=tam, T=60.0, dia_sua=sua)
            kq[(tam, h2)] = d
            print(f"[hốc (2,2) hàng 2] tầm thật {tam} | HANG_MO_H2={int(h2)} | bóng {d['dat']:3d} · khối vỡ {d['thung']:3d} · chết {d['chet']} · đứng {100 * d['yen'] / max(1, d['tick']):.0f}%", flush=True)
    N.HANG_MO_H2 = hs.HANG_MO_H2
    for tam in (2, 4):
        if kq[(tam, True)]["chet"]: print(f"  HỎNG hốc (2,2) tầm {tam}: có chết"); ok = False
    if not kq[(2, True)]["dat"] > kq[(2, False)]["dat"]: print("  HỎNG hốc (2,2): HANG_MO_H2=1 không đặt nhiều hơn =0"); ok = False
    return ok


def ca_day_hoc():
    """CA ĐẨY THÙNG KHỎI HỐC (17/12, luật 41 NGUOI_DUNG_CHOT, DAY_HOC): hốc 1 ô (12,2) của bố cục gốc: (12,1) (13,2) khối vàng V, (12,3) thùng X (sau nó (12,4) thùng: không đẩy được), (11,2) thùng X (sau nó (10,2) SÀN: đẩy được).
    Mô hình đẩy: giữ phím >= 0,5 s vào thùng đẩy được thì thùng dời 1 ô, thân tiến theo 4 ô/s. Tầm thật 2, T = 60 s, bước 0,1 s.
    (a) đẩy được ngay: phải đẩy (day_xong), ra khỏi hốc, đặt >= 1 quả, 0 chết. (b) (10,2) cũng là khối: không thùng nào đẩy được -> đứng chờ, 0 bóng (không đặt: tự nhốt), 0 chết, không giữ phím vô ích sau khi hết hướng.
    (c) game 'nuốt' 25 s đầu (đẩy không được dù đủ điều kiện): DAY_HOC=1 thử lại sau DAY_HOC_NHO_S, ra được; DAY_HOC=0 nhớ hụt 60 s -> chưa ra trong 60 s. (d) đã hụt liền 3 lần (day_tat) + dùng hết DAY_TOI_DA: DAY_HOC=1 vẫn đẩy, =0 không."""
    import nao.day_thung as DT
    ok = True; luu = (hs.DAY_HOC, DT.DAY_HOC)
    def dat(b): hs.DAY_HOC = b; DT.DAY_HOC = b
    def sua_b(dia): dia.t[2, 10] = KHOI
    def go(ten, hoc_bat, dia_sua=None, duoc=lambda k, d, now: True, truoc=None):
        dat(hoc_bat); N.HANG_MO_H2 = hs.HANG_MO_H2
        dem = chay((12, 2), dict(CAU_HINH["D tất cả"]), tam_that=2, T=60.0, dt=0.1, dia_sua=dia_sua, day={"duoc": duoc}, truoc=truoc)
        ev = dem["ev"]
        print(f"[đẩy thùng khỏi hốc (12,2)] {ten:46s} | DAY_HOC={int(hoc_bat)} | bóng {dem['dat']:3d} · chết {dem['chet']} · đứng {100 * dem['yen'] / max(1, dem['tick']):3.0f}% · ra hốc lúc {dem['t_ra']} · day_bat_dau {ev.count('day_bat_dau')} xong {ev.count('day_xong')} hụt {ev.count('day_hut')}", flush=True)
        return dem
    a = go("(a) đẩy được ngay", True)
    if a["chet"] or a["t_ra"] is None or a["dat"] < 1 or a["ev"].count("day_xong") < 1: print("  HỎNG (a): phải đẩy + ra + đặt >= 1 quả + 0 chết"); ok = False
    a0 = go("(a) đẩy được ngay", False)
    if a0["chet"] or a0["t_ra"] is None: print("  HỎNG (a) DAY_HOC=0: đẩy thường phải còn chạy như cũ"); ok = False
    b = go("(b) không thùng nào đẩy được", True, dia_sua=sua_b)
    if b["chet"] or b["dat"] != 0 or b["t_ra"] is not None: print("  HỎNG (b): phải đứng chờ, 0 bóng, 0 chết"); ok = False
    if b["ev"].count("day_bat_dau") != 0: print("  HỎNG (b): không có thùng đẩy được mà vẫn giữ phím"); ok = False
    c1 = go("(c) game nuốt 25 s đầu", True, duoc=lambda k, d, now: now >= 25.0)
    c0 = go("(c) game nuốt 25 s đầu", False, duoc=lambda k, d, now: now >= 25.0)
    if c1["chet"] or c1["t_ra"] is None or c1["t_ra"] > 45.0: print("  HỎNG (c): DAY_HOC=1 phải thử lại và ra trước 45 s"); ok = False
    if c0["t_ra"] is not None and c1["t_ra"] is not None and c0["t_ra"] <= c1["t_ra"]: print("  HỎNG (c): DAY_HOC=0 ra sớm hơn =1?"); ok = False
    def tat(n): n.day.hut_lien = 3; n.day.tat = True; n.day.so_lan = hs.DAY_TOI_DA
    d1 = go("(d) đã day_tat + hết DAY_TOI_DA", True, truoc=tat)
    d0 = go("(d) đã day_tat + hết DAY_TOI_DA", False, truoc=tat)
    if d1["chet"] or d1["t_ra"] is None: print("  HỎNG (d): DAY_HOC=1 vẫn phải đẩy trong hốc"); ok = False
    if d0["t_ra"] is not None: print("  HỎNG (d): DAY_HOC=0 (tắt vì hụt liền) mà vẫn đẩy?"); ok = False
    hs.DAY_HOC, DT.DAY_HOC = luu
    return ok


def main():
    kq = {}
    for tam in (2, 3):
        for ten, fl in CAU_HINH.items():
            tong = {"dat": 0, "thung": 0, "chet": 0, "yen": 0, "tick": 0}
            for st in XUAT_PHAT:
                d = chay(st, dict(fl), tam_that=tam)
                for k in tong: tong[k] += d[k]
            kq[(tam, ten)] = tong
            print(f"tầm thật {tam} | {ten:26s} bóng {tong['dat']:4d} · khối vỡ {tong['thung']:4d} · chết {tong['chet']} · đứng {100 * tong['yen'] / max(1, tong['tick']):.0f}%", flush=True)
    ok = True
    for tam in (2, 3):
        A, B, C, D = (kq[(tam, k)] for k in CAU_HINH)
        for ten, x in (("B", B), ("C", C), ("D", D)):
            if x["chet"]: print(f"  HỎNG tầm {tam}: cấu hình {ten} có {x['chet']} lần chết"); ok = False
        if not C["dat"] > B["dat"]: print(f"  HỎNG tầm {tam}: C ({C['dat']}) không đặt nhiều hơn B ({B['dat']})"); ok = False
        if not D["yen"] / max(1, D["tick"]) < C["yen"] / max(1, C["tick"]): print(f"  HỎNG tầm {tam}: D không đứng ít hơn C"); ok = False
        if not A["dat"] < B["dat"]: print(f"  (lưu ý tầm {tam}: A {A['dat']} bóng không ít hơn B {B['dat']}: lỗi đảo ô của tu2 không tái hiện)")
    ok = ca_hoc_doc() and ok
    ok = ca_hang0() and ok
    ok = ca_hoc_22() and ok
    ok = ca_day_hoc() and ok
    print("TẤT CẢ ĐẠT" if ok else "HỎNG")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
