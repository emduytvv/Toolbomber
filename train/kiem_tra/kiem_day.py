"""kiem_day.py: KIỂM việc "đẩy thùng khi xuất phát bị kín" (nao/day_thung.py, công tắc DAY_THUNG) KHÔNG DÙNG GAME.
    ~/SacNuocAutoClick/.venv/bin/python ~/BomberTool/train/kiem_tra/kiem_day.py
Kiểm: (1) màu thùng X / khối V trên ảnh 0000.00 của 2 trận 20261216_005302 (BLUEE kín ở (10,7), HLM36 kín ở hốc hàng 0);
(2) vùng đi được theo bố cục gốc: 4 ô xuất phát kín (1 / 1 / 3 / 3 ô) khác ô xuất phát thường (>= 4);
(3) ứng viên: chỉ thùng X, ô sau phải sàn trống (bóng ở ô sau thì bỏ hướng đó), hốc hàng 0 đi sang (8,0) / (10,0) chứ không đẩy xuống từ (9,0);
(4) máy trạng thái với vị trí giả: đẩy được -> day_dich + day_xong + DiaHinh đổi ô; hụt -> day_hut, thử hướng khác, hết hướng thì None, nhớ rồi quên;
    nguy hiểm tới -> day_huy; (5) phát lại 2 khung đầu qua NaoNe: viec "day", công tắc tắt thì không."""
import os, sys, glob, json
GOC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, GOC)
import cv2
from chung import hang_so as hs   # noqa
from nao.nao import NaoNe
from nao import day_thung as DT
from nao.dia_hinh import SAN, KHOI
from nhan_dien.nhin_ban import loai_khoi_mau

LOI = []
def kt(ok, mo_ta):
    print(("  ĐẠT  " if ok else "  HỎNG ") + mo_ta, flush=True)
    if not ok: LOI.append(mo_ta)

G = os.path.join(GOC, "du_lieu", "ghi")
BL = os.path.join(G, "20261216_005302_bluee_tap_boss", "0000.00.jpg")
HL = os.path.join(G, "20261216_005302_hlm36_tap_boss", "0000.00.jpg")


def nao_moi(ten, anh, p):
    """NaoNe Thuyền chiến + DiaHinh đã đọc ảnh (mình ở p)"""
    n = NaoNe(ten, False)
    n.dia.cap_nhat(anh, 0.0, nguoi=[p], p=p)
    n.ban.hop = n.dia.hop() - n.ban.tuong_chan
    n.p_cu, n.t_p = p, 0.0
    return n


def chay_day(n, anh, ds_p, buoc_s=0.1, t0=0.3, an=lambda i, now: True):
    """gọi n.day.buoc từng khung; ds_p(i, now, d) -> vị trí giả. Trả [(now, Day|None, dong)]"""
    kq = []
    for i in range(400):
        now = t0 + i * buoc_s
        d = n.day.dang
        p = ds_p(i, now, d)
        if p is not None: n.p_cu, n.t_p = p, now
        r = n.day.buoc(n, anh, now, False, an(i, now))
        dong, log = n.day.lay_dong()
        kq.append((now, r, dong + (r.dong if r else [])))
    return kq


def main():
    if not (os.path.exists(BL) and os.path.exists(HL)): raise SystemExit("thiếu ảnh 20261216_005302 (du_lieu/ghi, ngoài git)")
    ab, ah = cv2.imread(BL), cv2.imread(HL)
    DT.DAY_HOC = False   # các mục dưới kiểm hành vi GỐC (nhớ hụt 60 s, day_tat...); DAY_HOC (hốc 1 ô thử lại sớm, bỏ giới hạn) kiểm ở kiem_farm_kin.ca_day_hoc + 1 mục thứ tự ở mục 3
    print("1) màu thùng X / khối V")
    xm, vm = loai_khoi_mau(ab)
    kt(all(xm[r, c] for c, r in [(11, 7), (10, 8)]), "BLUEE: thùng X ở (11,7) và (10,8) nhận đúng")
    kt(vm[7, 9] and not xm[7, 9], "BLUEE: khối V (9,7) là V, không phải X")
    kt(not xm[7, 12] and not vm[7, 12] and not xm[9, 10] and not vm[9, 10], "BLUEE: sàn sau thùng (12,7), (10,9) không phải X / V")
    xm, vm = loai_khoi_mau(ah)
    kt(all(xm[1, c] for c in (8, 9, 10)), "HLM36: 3 thùng X hàng 1 ở (8,1) (9,1) (10,1) nhận đúng")
    kt(all(vm[r, c] and not xm[r, c] for c, r in [(7, 0), (11, 0), (9, 2)]), "HLM36: khối V (7,0) (11,0) (9,2) là V")

    print("2) vùng đi được theo bố cục gốc")
    n = NaoNe("bluee", False)
    chan = n.dia.hop() | set(n.ban.tuong_chan) | set(n.ban.tuong_di)
    kich = {o: len(DT.vung_di_duoc(chan, o)) for o in [(10, 7), (4, 7), (5, 0), (9, 0), (1, 5), (13, 5), (2, 12), (12, 12)]}
    kt(kich[(10, 7)] == 1 and kich[(4, 7)] == 1 and kich[(5, 0)] == 3 and kich[(9, 0)] == 3, f"4 ô xuất phát kín: vùng {kich[(10, 7)]}/{kich[(4, 7)]}/{kich[(5, 0)]}/{kich[(9, 0)]} ô (1/1/3/3)")
    kt(all(kich[o] > hs.DAY_VUNG_KIN for o in [(1, 5), (13, 5), (2, 12), (12, 12)]), f"4 ô xuất phát thường: vùng {[kich[o] for o in [(1, 5), (13, 5), (2, 12), (12, 12)]]} > DAY_VUNG_KIN={hs.DAY_VUNG_KIN} (không đẩy)")

    print("3) ứng viên")
    n = nao_moi("bluee", ab, (10.55, 7.5)); chan = n.day._chan(n); vung = DT.vung_di_duoc(chan, (10, 7))
    uv = n.day.ung_vien(n, ab, 0.5, (10, 7), chan, vung)
    kt({(u["k"], u["d"]) for u in uv} == {((10, 8), (0, 1)), ((11, 7), (1, 0))}, f"BLUEE (10,7): chỉ 2 hướng xuống + phải (thùng X), không đẩy khối V: {[(u['k'], DT.TEN_HUONG[u['d']]) for u in uv]}")
    luu_hoc = DT.DAY_HOC; DT.DAY_HOC = True
    kt([DT.TEN_HUONG[u["d"]] for u in n.day.ung_vien(n, ab, 0.5, (10, 7), chan, vung)][0] == "phai", "DAY_HOC: BLUEE (10,7) thử PHẢI trước (xuống (10,8) đo 11 được / 62 hụt), cả 2 vẫn là ứng viên")
    DT.DAY_HOC = luu_hoc
    n.ban.thay[(12, 7)] = 0.0
    uv2 = n.day.ung_vien(n, ab, 0.5, (10, 7), n.day._chan(n), vung)
    kt([DT.TEN_HUONG[u["d"]] for u in uv2] == ["xuong"], "BLUEE: bóng ở ô sau thùng (12,7) thì bỏ hướng phải")
    n = nao_moi("hlm36", ah, (9.56, 0.5)); chan = n.day._chan(n); vung = DT.vung_di_duoc(chan, (9, 0))
    uv = n.day.ung_vien(n, ah, 0.5, (9, 0), chan, vung)
    kt({u["s"] for u in uv} == {(8, 0), (10, 0)} and all(u["d"] == (0, 1) for u in uv), f"HLM36 hốc: đứng (8,0) / (10,0) rồi đẩy xuống; (9,0) không đẩy (sau thùng là khối V): {[(u['s'], u['k']) for u in uv]}")

    print("4) máy trạng thái (vị trí giả)")
    # 4a đẩy được: thân tiến 5 ô/s sau 0,4 s giữ phím
    n = nao_moi("bluee", ab, (10.55, 7.5))
    def p_duoc(i, now, d, st={}):
        if d is not None and d["pha"] == "giu":
            st.setdefault("g0", now)
            tien = max(0.0, min(1.3, 5.0 * (now - st["g0"] - 0.4)))
            return (10.55 + d["d"][0] * tien, 7.5 + d["d"][1] * tien)
        return None
    kq = chay_day(n, ab, lambda i, now, d: p_duoc(i, now, d), an=lambda i, now: i < 40)
    cac = [d.split()[1] for _, _, ds in kq for d in ds]
    kt("day_bat_dau" in cac and "day_dich" in cac and "day_xong" in cac and "day_hut" not in cac, f"đẩy được: bat_dau -> dich -> xong ({[c for c in cac if c.startswith('day_')][:5]})")
    dich = [json.loads(d.split(None, 2)[2]) for _, _, ds in kq for d in ds if d.split()[1] == "day_dich"][0]
    kt(0.3 <= dich["sau_s"] <= 0.8, f"day_dich sau {dich['sau_s']} s giữ phím (giả: bắt đầu dịch sau 0,4 s + 0,05 s)")
    xong = [json.loads(d.split(None, 2)[2]) for _, _, ds in kq for d in ds if d.split()[1] == "day_xong"][0]
    k, b = tuple(xong["thung"]), tuple(xong["den"])
    kt(n.dia.t[k[1], k[0]] == SAN and n.dia.t[b[1], b[0]] == KHOI, f"DiaHinh sau khi đẩy: ô thùng cũ {k} = sàn, ô mới {b} = thùng")
    kt(n.day.so_lan == 1 and n.day.dem["duoc"] == 1, "đếm: 1 lần, đẩy được 1")
    # 4b hụt: thân đứng im
    n = nao_moi("bluee", ab, (10.55, 7.5))
    kq = chay_day(n, ab, lambda i, now, d: (10.55, 7.5), t0=4.0, an=lambda i, now: True)   # thân đứng im (mũi tên vẫn thấy); bắt đầu sau 3 s: đánh dấu 15 s
    hut = [(t, json.loads(d.split(None, 2)[2])) for t, _, ds in kq for d in ds if d.split()[1] == "day_hut"]
    kt(len(hut) >= 2 and {h["huong"] for _, h in hut[:2]} == {"xuong", "phai"}, f"hụt: thử cả 2 hướng ({[h['huong'] for _, h in hut[:3]]})")
    kt(all(1.4 <= h["giu_s"] <= 1.8 for _, h in hut), f"mỗi lần giữ ~ DAY_GIU_S={hs.DAY_GIU_S} s ({[h['giu_s'] for _, h in hut[:3]]})")
    het = [t for t, _, ds in kq for d in ds if d.split()[1] == "day_het_huong"]
    kt(len(het) >= 1 and het[0] > hut[1][0], "hết hướng: ghi day_het_huong rồi trả None (hành vi cũ)")
    giu_sau = [t for t, r, _ in kq if r is not None and r.huong is not None and hut[1][0] + 0.2 < t < hut[1][0] + 2.0]
    kt(not giu_sau, "sau khi cả 2 hướng hụt (từ 3 s): không giữ phím nữa trong lúc đánh dấu còn hiệu lực")
    kt(not any(r is not None and r.huong is not None and r.ghi and r.ghi.get("pha") in ("di", "giu", "can") and t > hut[1][0] + 0.2 for t, r, _ in kq), "nhớ hụt: không đẩy lại CÙNG thùng nào trong 40 s (16/12: HLM36 thử lại mỗi 1,7 s)")
    # nhớ hụt tới khi bàn quanh thùng đổi: đổi 1 ô quanh (10,8) thì thử lại được (10,8)
    k0 = (10, 8); n.dia.t[9, 10] = SAN if n.dia.t[9, 10] != SAN else KHOI; n.dia.t[10, 10] = KHOI if n.dia.t[10, 10] != KHOI else SAN
    kt(not n.day._da_hut(k0, (0, 1), 50.0), "bàn quanh thùng đổi: xoá nhớ hụt, được thử lại")
    # hụt liền >= DAY_HUT_TAT: tắt cả trận; kín mà hết hướng + viec_yen rỗng thì lắc, không đứng im
    n.day.hut_lien = hs.DAY_HUT_TAT; r = n.day.buoc(n, ab, 45.0, False, True)
    kt(n.day.tat and n.day.ranh is not None and r is None, "hụt liền >= DAY_HUT_TAT: day_tat, buoc trả None (viec_yen làm trước)")
    lac = [n.day.lac(45.0 + 0.3 * i) for i in range(8)]
    kt(all(x is not None and x.huong is not None for x in lac) and len({x.huong for x in lac}) >= 3, f"lắc trong ô kín: luôn có phím, đổi hướng ({[x.huong for x in lac]})")
    # 4c nguy hiểm tới giữa chừng
    n = nao_moi("bluee", ab, (10.55, 7.5))
    kq = chay_day(n, ab, lambda i, now, d: (10.55, 7.5), an=lambda i, now: i < 5)
    cac = [d.split()[1] for _, _, ds in kq for d in ds]
    kt("day_huy" in cac and "day_hut" not in cac, "nguy hiểm tới: day_huy (không tính là không đẩy được)")
    kt(all(r is None for t, r, _ in kq[5:]), "nguy hiểm: không trả hướng nào (né ưu tiên)")

    # 4d 1 khung nhiễu báo tiến 0,52 (HLM36 015552 lúc 1,33 s) rồi thân quay về chỗ cũ: KHÔNG được tính dịch / đẩy được
    n = nao_moi("hlm36", ah, (9.56, 0.5)); n = nao_moi("bluee", ab, (10.55, 7.5))
    def p_nhieu(i, now, d, st={}):
        if d is not None and d["pha"] == "giu":
            st.setdefault("g0", now)
            return (10.55 + d["d"][0] * 0.52, 7.64 + d["d"][1] * 0.52) if abs((now - st["g0"]) - 1.0) < 0.05 else (10.55, 7.5)
        return None
    kq = chay_day(n, ab, p_nhieu, an=lambda i, now: True)
    cac = [d.split()[1] for _, _, ds in kq for d in ds]
    kt("day_xong" not in cac and n.day.dem["duoc"] == 0 and n.dia.t[8, 10] == KHOI, f"1 khung nhiễu tiến 0,52: không day_xong, DiaHinh giữ thùng ({[c for c in cac if c.startswith('day_')][:4]})")
    # 4e húc không tiến -> chặn cứng (nao._bi_chan) bất kể DiaHinh nói sàn; thân tiến thì không chặn; đang né chặn nhanh hơn; hoan_day
    from nao.nao import Viec
    n = nao_moi("hlm36", ah, (4.55, 7.5)); n.dia._doi(1.0, (3, 7), SAN, "chac_san")
    ds = [(3, 7)]; v = Viec(); t = 5.0
    for i in range(12):   # phím trái bấm-nhả xen kẽ (phanh_tam), thân đứng im
        n._bi_chan(ds, hs.TRAI if i % 2 == 0 else None, (4.55, 7.5), (4, 7), False, t + 0.12 * i, v, False)
    kt((3, 7) in n.chan_cung and any("chan_cung" in x for x in v.dong), f"húc 1 ô không tiến (phím nhả xen kẽ): chan_cung {sorted(n.chan_cung)} dù DiaHinh nói sàn")
    n = nao_moi("hlm36", ah, (4.55, 7.5)); v = Viec()
    for i in range(12): n._bi_chan([(3, 7)], hs.TRAI, (4.55 - 0.15 * i, 7.5), (4, 7) if i < 4 else (3, 7), False, t + 0.12 * i, v, False)
    kt(not n.chan_cung, "thân đang tiến: không chặn")
    n = nao_moi("hlm36", ah, (4.55, 7.5)); v = Viec()
    for i in range(5): n._bi_chan([(3, 7)], hs.TRAI, (4.55, 7.5), (4, 7), False, t + 0.1 * i, v, True)
    kt(not n.chan_cung, "đang né: 0,5 s đầu (thân khởi động từ đứng yên) chưa chặn (đo lô 01:xx: ngưỡng 0,3 s báo nhầm 104/298)")
    for i in range(5, 12): n._bi_chan([(3, 7)], hs.TRAI, (4.55, 7.5), (4, 7), False, t + 0.1 * i, v, True)
    kt((3, 7) in n.chan_cung, "đang né: giữ phím > 0,8 s mà không tiến thì chặn")
    n = nao_moi("hlm36", ah, (4.55, 7.5)); v = Viec()
    for i in range(12): n._bi_chan([(3, 7)], None, (4.55, 7.5), (4, 7), False, t + 0.12 * i, v, False)
    kt(not n.chan_cung, "không giữ phím (chờ / phanh): không phải vật cản")
    n = nao_moi("hlm36", ah, (4.55, 7.5)); n.dia.day_xong(2.0, (3, 7), (2, 7)); v = Viec()
    for i in range(12): n._bi_chan([(3, 7)], hs.TRAI, (4.55, 7.5), (4, 7), False, t + 0.12 * i, v, False)
    kt(n.dia.t[7, 3] == KHOI and n.dia.t[7, 2] == SAN, "húc ô vừa 'đẩy được' mà không tiến: hoan_day trả (3,7) về KHỐI, (2,7) về sàn")

    print("5) phát lại qua NaoNe (khung đầu)")
    for ten, anh, p, mong in (("bluee", ab, (10.55, 7.5), {"xuong", "phai"}), ("hlm36", ah, (9.56, 0.5), {"xuong"})):
        n = NaoNe(ten, False)
        v = n.buoc(anh, 0.0)
        v = n.buoc(anh, 0.5)
        tong = [json.loads(s) for s in v.dong if s.startswith("{") and '"viec"' in s]
        kt(bool(tong) and tong[0].get("viec") == "day" and tong[0]["day"]["d"] in mong, f"{ten}: khung 0,5 s viec = day hướng {tong[0]['day']['d'] if tong and 'day' in tong[0] else None} (đáng ra {sorted(mong)})")
        if ten == "bluee":
            kt(v.huong in (hs.XUONG, hs.PHAI), "BLUEE: phím giữ là XUỐNG hoặc PHẢI")
    print("6) kiểu numpy trong khung (lô tu2 trận 3 16/12: np.bool_ giết luồng não ở json.dumps)")
    import numpy as np
    from chung.json_an import dumps_an
    kt(json.loads(dumps_an({"a": np.bool_(True), "b": np.float64(1.5), "c": np.int64(3), "d": np.array([1, 2]), "e": {(1, 2)}})) == {"a": True, "b": 1.5, "c": 3, "d": [1, 2], "e": [[1, 2]]}, "dumps_an: np.bool_ / float / int / mảng / set")
    n = nao_moi("bluee", ab, (10.55, 7.5))
    v = n.buoc(ab, 0.0)
    n.day_ghi = {"duoc": np.bool_(True), "tien": np.float64(0.7), "xk": np.bool_(False)}
    try: n._ghi_khung(v, 0.5, (10.55, 7.5), (10, 7), set(), False, 0.0, [], [], [], [], None, None, [], "day")
    except Exception as e: kt(False, f"_ghi_khung với day_ghi numpy: {e!r}")
    else: kt(True, "_ghi_khung với day_ghi numpy không lỗi")
    n = nao_moi("bluee", ab, (10.55, 7.5))
    pn = lambda x, y: (np.float64(x), np.float64(y))
    kq = chay_day(n, ab, lambda i, now, d: pn(10.55, 7.5) if d is None or d["t0"] is None else pn(d["p0"][0] + 0.6 * min(1.0, (now - d["t0"]) / 0.4) * d["d"][0], d["p0"][1] + 0.6 * min(1.0, (now - d["t0"]) / 0.4) * d["d"][1]))
    gh = [r.ghi for _, r, _ in kq if r is not None and r.ghi]
    try: dumps_an(gh); kt(True, f"{len(gh)} ghi của Day với vị trí np.float64 ghi được JSON")
    except Exception as e: kt(False, f"ghi Day numpy: {e!r}")
    kt(all(type(x.get("duoc", True)) is bool for x in gh), "ghi['duoc'] luôn là bool thật (không phải np.bool_)")
    print("\n" + ("TẤT CẢ ĐẠT" if not LOI else f"{len(LOI)} HỎNG: " + "; ".join(LOI)))
    sys.exit(1 if LOI else 0)


if __name__ == "__main__":
    main()
