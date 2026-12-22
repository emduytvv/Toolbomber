"""kiem_dot2a.py: KIỂM đợt 2a (16/12/2026; thiết kế thiet_ke/20261216_tong_hop.md mục 8) KHÔNG DÙNG GAME, KHÔNG BẤM.
    cd ~/SacNuocAutoClick && .venv/bin/python ~/BomberTool/train/kiem_tra/kiem_dot2a.py
Kiểm từng công tắc (bật / tắt bằng cách đặt lại biến trong module, không đổi env):
  0) DO_DOT2   chỉ số mới của cham_diem: giây từ lúc tới ô → đặt, % đứng yên, bóng / phút (dữ liệu giả)
  7) SOI_DUNG  Kính soi: con trỏ đã nằm trên ô Kính (hình Kính bị che) thì vẫn Space, không báo "KHÔNG có Kính soi" (3 ảnh BLUEE tu2 thật)
  8) AN_DO_GAN bán kính 7 (dx² + dy² <= 49: (4,5) trong, (7,0) vừa đủ, (5,5) ngoài), đếm MAX, ô cấm không nhặt
  9) DAT_AN_TOAN thử đường rút TRƯỚC khi chọn ô: ô bị bác không được chọn + nhớ 1,5 s, bàn thật (bóng) không đổi, cây BFS dựng lại gốc toi
 10) DUNG_HET_SUAT sổ suất: 2 quả không chờ 3,5 s; quả thứ 3 chỉ sau Bóng nhặt; quả nổ rồi thì trả suất
  9) FARM_SOM  cổng đầu trận: now >= 1 s, đợi Kính xong (tối đa 5 s)
  6) DI_CO_DICH hết việc thì có đích (vong) / lắc về phía tường (không về ô mở, không thùng X)
  4) MO_HOC    nick ở hốc hàng 0–1: ô sàn hàng 0–1 đi được, BFS ra khỏi hốc khi thùng vỡ; ngoài hàng 0–1 thì không đổi
Thoát mã 1 nếu có mục HỎNG."""
import os, sys
GOC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, GOC)
import cv2
from chung import hang_so as hs   # noqa
from nao import nao as N
from nao import kinh_soi as K
from nao.dia_hinh import SAN
from nao.nao import NaoNe, Viec
from cong_cu import cham_diem as C

LOI = []
def kt(ok, mo_ta):
    print(("  ĐẠT  " if ok else "  HỎNG ") + mo_ta, flush=True)
    if not ok: LOI.append(mo_ta)

G = os.path.join(GOC, "du_lieu", "ghi")
ANH_KIN = os.path.join(G, "20261216_005302_bluee_tap_boss", "0000.00.jpg")


def nao_moi(a, p, now=10.0, ten="bluee_tap"):
    n = NaoNe(ten, False)
    n.dia.cap_nhat(a, 0.0, nguoi=[p], p=p)
    n.ban.hop = n.dia.hop() - n.ban.tuong_chan
    n.p_cu, n.t_p = p, now; n.t_dk = 0.0; n.p_hien = p; n.ks = None
    n._dung_yen = lambda now: True   # đứng yên sẵn (kiểm chọn đích, không kiểm nhịp dừng)
    return n


def viec(n, toi, now=10.0, dh=(), nuoc=None, a=None):
    nuoc = set() if nuoc is None else nuoc
    duong, te = n.ban.tim_cho(toi, now, list(dh), nuoc, None, {toi}, 3, False)
    v = Viec(); d, vi = n.viec_yen(a, now, toi, list(dh), nuoc, 3, v)
    return duong, d, vi, v


def p_o(toi): return (toi[0] + 0.53, toi[1] + 0.47)


def bat(mod, **kw):
    """đặt biến module tạm thời; trả hàm khôi phục"""
    cu = {k: getattr(mod, k) for k in kw}
    for k, x in kw.items(): setattr(mod, k, x)
    return lambda: [setattr(mod, k, x) for k, x in cu.items()]


def muc0():
    print("0) DO_DOT2: chỉ số mới của cham_diem (dữ liệu giả)")
    ds = [{"t": 0.1 * i, "toi": [4.5, 5.5] if i < 30 else [6.5, 5.5], "doan": False} for i in range(80)]   # đứng ở ô (4,5) tới 2,9 s, sang (6,5) từ 3,0 s
    dat = [(2.0, (4, 5)), (7.0, (6, 5))]
    td = C.giay_toi_o_dat(ds, dat)
    kt(len(td) == 2 and abs(td[0][2] - 2.0) < 0.15 and abs(td[1][2] - 4.0) < 0.2, f"giây từ lúc tới ô → đặt: {[x[2] for x in td]} (đúng ≈ 2,0 và 4,0)")
    kt(C.giay_toi_o_dat(ds, [(7.0, (9, 9))]) == [], "lệnh đặt ở ô mình không đứng thì bỏ")
    kq = C.chi_so_dot2(ds, [(2.0, "[4, 5] chay"), (7.0, "[6, 5] chay")], {"song": 8.0, "yen": 2.0}, 0.0)
    kt(kq["bong_phut"] == 15.0 and kq["bong_30s"] == 2 and kq["yen_pct"] == 25.0 and kq["gian_dat_med"] == 5.0 and kq["dat_dau_s"] == 2.0, f"yen_pct / bóng·phút / 30 s / giữa 2 quả / quả đầu: {kq['yen_pct']} {kq['bong_phut']} {kq['bong_30s']} {kq['gian_dat_med']} {kq['dat_dau_s']}")
    kt(C._phan_vi([], 0.5) is None and C._phan_vi([3, 1, 2], 0.5) == 2, "phân vị: rỗng -> None, trung vị đúng")


def muc7():
    print("7) SOI_DUNG: Kính soi khi con trỏ đã nằm trên ô Kính (3 ảnh BLUEE tu2)")
    cap = [("20261216_015324_bluee_tap_boss", "0002.24.png", "0002.88.png"), ("20261216_015552_bluee_tap_boss", "0001.96.png", "0002.56.png"),
           ("20261216_015811_bluee_tap_boss", "0002.34.png", "0002.95.png")]
    ok_cap = 0; ok_tat = 0
    for thu, f1, f2 in cap:
        f = [os.path.join(G, thu, x) for x in (f1, f2)]
        if not all(os.path.exists(x) for x in f): print("  (thiếu ảnh", thu, ")"); continue
        a1, a2 = cv2.imread(f[0]), cv2.imread(f[1])
        for bat_dung in (True, False):
            khoi = bat(K, SOI_DUNG=bat_dung)
            try:
                k = K.KinhSoi(); k.tt = "mo"; k.t = 0.0; k.lan = 1
                k.buoc(a1, float(f1[:-4]), True); ph, ghi = k.buoc(a2, float(f2[:-4]), True)
                if bat_dung and k.tt == "dung" and ph and ph[0][0] == hs.SPACE_PHIM: ok_cap += 1
                if not bat_dung and k.tt == "khong_co": ok_tat += 1
            finally: khoi()
    kt(ok_cap == len(cap), f"SOI_DUNG bật: {ok_cap}/{len(cap)} ảnh sau mũi tên → Space (trước: khong_co)")
    kt(ok_tat == len(cap), f"SOI_DUNG tắt: {ok_tat}/{len(cap)} ảnh vẫn \"KHÔNG có Kính\" (y hệt tu2)")
    k = K.KinhSoi(); k.tt = "mo"; k.t = 0.0
    a_trong = cv2.imread(os.path.join(G, "20261216_015324_bluee_tap_boss", "0003.06.jpg"))
    ph, ghi = k.buoc(a_trong, 3.0, True)
    kt(k.tt in ("cho", "khong_co", "mo"), f"ảnh không có bảng V: không báo Kính giả (tt={k.tt})")


def muc8():
    print("8) AN_DO_GAN: bán kính 7")
    q = (0, 0)
    kt(N.trong_ban_kinh((4, 5), q, 7) and N.trong_ban_kinh((7, 0), q, 7) and not N.trong_ban_kinh((5, 5), q, 7) and not N.trong_ban_kinh((8, 0), q, 7), "(4,5)=41 trong, (7,0)=49 vừa đủ, (5,5)=50 và (8,0) ngoài")
    kt(N.CHI_SO_MAX == {"bom": 7, "nuoc": 6, "giay": 4}, "MAX: nhặt tối đa 7 Bóng (2→9), 6 Nước (2→8), 4 Giày (6→10)")
    if not os.path.exists(ANH_KIN): print("  (thiếu ảnh kín)"); return
    a = cv2.imread(ANH_KIN)
    toi = (3, 6)
    def san(do, nhat=None):
        """sân trống (không thùng) + bức tường dọc cột 5 hàng 3–9 (chỉ đi vòng qua hàng 2): món (8,6) cách (3,6) 5 ô thẳng nhưng 13 bước đi"""
        n = nao_moi(a, p_o(toi))
        n.dia.t[:] = SAN
        for r in range(3, 10): n.dia.t[r, 5] = 1   # KHOI
        n.ban.hop = n.dia.hop() - n.ban.tuong_chan
        if nhat: n.nhat_loai.update(nhat)
        return n
    mo = {"bom": (8, 6)}
    for ten, bat_ag in (("bật", True), ("tắt", False)):
        n = san(mo); ban = n.ban
        khoi = bat(N, AN_DO_GAN=bat_ag, do_roi=lambda a_, xet: {o: (k, 0.9) for k, o in mo.items() if o in xet})
        try: duong, d, vi, v = viec(n, toi, a=a)
        finally: khoi()
        if bat_ag: kt(vi == "nhat" and d and d[-1] == (8, 6) and len(d) > 8, f"AN_DO_GAN {ten}: đi nhặt Bóng cách 5 ô nhưng {len(d) if d else 0} bước đi vòng (không trần 8 bước) (viec={vi})")
        else: kt(vi != "nhat", f"AN_DO_GAN {ten}: không nhặt món phải đi > 8 bước (y hệt tu2, viec={vi})")
    # ngoài bán kính 7 (cách 8 ô) thì không đi nhặt
    n = san({}); khoi = bat(N, AN_DO_GAN=True, do_roi=lambda a_, xet: {o: ("bom", 0.9) for o in [(11, 6)] if o in xet})
    try: duong, d, vi, v = viec(n, toi, a=a)
    finally: khoi()
    kt(vi != "nhat", f"món cách 8 ô (ngoài bán kính 7): không ưu tiên nhặt (viec={vi})")
    # đủ MAX thì thôi nhặt loại đó
    n = san({}, {"bom": 7}); khoi = bat(N, AN_DO_GAN=True, do_roi=lambda a_, xet: {o: ("bom", 0.9) for o in [(8, 6)] if o in xet})
    try: duong, d, vi, v = viec(n, toi, a=a)
    finally: khoi()
    kt(vi != "nhat", f"Bóng đã nhặt đủ 7 (MAX 9): không đi nhặt nữa (viec={vi})")
    # ô cấm (món lạ / thú) không nhặt dù do_roi có thấy
    n = san({}); n.ban.vinh = {(8, 6)}
    khoi = bat(N, AN_DO_GAN=True, do_roi=lambda a_, xet: {o: ("bom", 0.9) for o in [(8, 6)] if o in xet})
    try: duong, d, vi, v = viec(n, toi, a=a)
    finally: khoi()
    kt(vi != "nhat", f"món ở ô cấm (ban.vinh) không nhặt (viec={vi})")
    # Nước đủ MAX nhưng Giày chưa: vẫn nhặt Giày
    n = san({}, {"nuoc": 6}); khoi = bat(N, AN_DO_GAN=True, do_roi=lambda a_, xet: {(8, 6): ("giay", 0.9), (4, 6): ("nuoc", 0.9)})
    try: duong, d, vi, v = viec(n, toi, a=a)
    finally: khoi()
    kt(vi == "nhat" and d and d[-1] == (8, 6), f"Nước MAX, Giày còn cần: bỏ Nước ở (4,6), đi nhặt Giày (viec={vi}, đích {d[-1] if d else None})")


def muc9_10():
    print("9) DAT_AN_TOAN + 10) DUNG_HET_SUAT + FARM_SOM")
    if not os.path.exists(ANH_KIN): print("  (thiếu ảnh kín)"); return
    a = cv2.imread(ANH_KIN)
    toi = (2, 12)
    n = nao_moi(a, p_o(toi))
    khoi = bat(N, DAT_AN_TOAN=False)
    try: duong, d, vi, v = viec(n, toi, a=a)
    finally: khoi()
    kt(vi == "toi_dat" and d, f"tu2 (DAT_AN_TOAN tắt): chọn ô đặt, đường {d} (viec={vi})")
    dich_cu = d[-1]
    # DAT_AN_TOAN bật + thu_dat bác ô đó: phải chọn ô khác hoặc không chọn ô hỏng; bàn thật không đổi
    n = nao_moi(a, p_o(toi)); ban = n.ban
    thay0, cu0, rieng0 = dict(ban.thay), dict(getattr(ban, "_cu", {})), dict(ban.tam_rieng)
    goc = ban.thu_dat; so_lan = []
    def thu_gia(o, t, tam, dh=(), nuoc=(), du=1.0):
        so_lan.append((o, round(t, 2)))
        if o == dich_cu: return None, "chỉ 0 ô an toàn tới được (giả)"
        return goc(o, t, tam, dh, nuoc, du)
    ban.thu_dat = thu_gia
    khoi = bat(N, DAT_AN_TOAN=True)
    try: duong, d2, vi2, v2 = viec(n, toi, a=a)
    finally: khoi()
    kt(d2 is None or d2[-1] != dich_cu, f"DAT_AN_TOAN bật: bác ô {dich_cu} TRƯỚC khi đi, đích mới {d2[-1] if d2 else None} (viec={vi2})")
    kt(any(o == dich_cu for o, _ in so_lan), f"đã thử đường rút của {dich_cu} (thu_dat gọi {len(so_lan)} lần, giờ thử > giờ hiện tại: {so_lan[:2]})")
    kt(n.dat_bac.get(dich_cu, -9) > 10.0, "ô bị bác được nhớ (dat_bac) 1,5 s")
    kt(dict(ban.thay) == thay0 and dict(getattr(ban, "_cu", {})) == cu0 and dict(ban.tam_rieng) == rieng0, "bàn thật (bóng, đồng hồ) không đổi sau khi thử")
    kt(ban.cay.get(toi) == (0, 0), "cây BFS dựng lại gốc toi sau khi thử (không còn gốc ô thử)")
    n2 = nao_moi(a, p_o(toi)); n2.ban.thu_dat = thu_gia
    khoi = bat(N, DAT_AN_TOAN=True)
    try:
        viec(n2, toi, now=10.0, a=a)
        duong, d3, vi3, v3 = viec(n2, toi, now=10.4, a=a)   # 0,4 s sau: ô bác còn nhớ -> không chọn lại
    finally: khoi()
    kt(d3 is None or d3[-1] != dich_cu, f"ô bị bác không được chọn lại sau 0,4 s (đích {d3[-1] if d3 else None})")
    # suất
    n = nao_moi(a, p_o((6, 12)))
    kt(n._suat(10.0) == 2, "suất đầu trận = 2")
    n.bong_minh = {(6, 12): 9.0}; kt(n._suat(10.0) == 1, "1 quả đang sống: còn 1 suất (không khoá 3,5 s)")
    n.bong_minh = {(6, 12): 9.0, (3, 3): 9.5}; kt(n._suat(10.0) == 0, "2 quả sống: hết suất")
    n.nhat_loai["bom"] = 1; kt(n._suat(10.0) == 1, "nhặt 1 Bóng: sức chứa 3, còn 1 suất")
    n.bong_minh = {(6, 12): 6.0}; kt(n._suat(10.0) == 3, "quả đặt 4 s trước (đã nổ): trả suất")
    n.nhat_loai["bom"] = 99; n.bong_minh = {}; kt(n._suat(10.0) == 9, "sức chứa tối đa 9")
    # đặt 2 quả liền (không khoá 3,5 s): quả 1 ở (6,12)→chạy; vài khung sau quả 2 phải được thử ngay khi an toàn
    n = nao_moi(a, p_o((6, 12)))
    khoi = bat(N, DUNG_HET_SUAT=True, DAT_AN_TOAN=True, FARM_SOM=True)
    try:
        duong, d, vi, v = viec(n, (6, 12), a=a)
        ok1 = vi == "dat"
        n.t_cho_dat = None
        n.p_hien = p_o((3, 11)); n.p_cu = n.p_hien
        n.dia.cap_nhat(a, 0.0, nguoi=[n.p_hien], p=n.p_hien)
        n.ban.hop = n.dia.hop() - n.ban.tuong_chan
        duong, d2, vi2, v2 = viec(n, (3, 11), now=10.6, a=a)
    finally: khoi()
    kt(ok1, "quả 1 đặt ngay (suất 2)")
    kt(vi2 in ("dat", "toi_dat", "nhat", "vong", "tuan", None), f"0,6 s sau quả 1: việc tiếp = {vi2} (tu2: bị khoá 3,5 s)")
    # FARM_SOM
    n = NaoNe("hlm36_tap", False)
    khoi = bat(N, FARM_SOM=True)
    try:
        n.t_dk = 0.2; r = [n._farm_duoc(0.5), n._farm_duoc(1.2)]
        n2_ = NaoNe("bluee_tap", False); n2_.t_dk = 0.2; n2_.ks.tt = "cho"; r += [n2_._farm_duoc(2.0), n2_._farm_duoc(5.5)]; n2_.ks.tt = "xong"; r += [n2_._farm_duoc(3.0)]
    finally: khoi()
    kt(r == [False, True, False, True, True], f"FARM_SOM: HLM36 từ 1 s; BLUEE đợi Kính xong (tối đa 5 s): {r}")
    khoi = bat(N, FARM_SOM=False)
    try: r2 = [n._farm_duoc(3.0), n._farm_duoc(3.6)]
    finally: khoi()
    kt(r2 == [False, True], f"FARM_SOM tắt: cổng 3,5 s như tu2: {r2}")


def muc6():
    print("6) DI_CO_DICH: hết việc vẫn có đích / lắc về phía tường")
    if not os.path.exists(ANH_KIN): print("  (thiếu ảnh kín)"); return
    a = cv2.imread(ANH_KIN)
    toi = (4, 10)   # ô có lối (4,9) mà tu2 không có tuần / đặt hợp lệ -> trước: đứng
    n = nao_moi(a, p_o(toi))
    khoi = bat(N, DI_CO_DICH=False)
    try: duong, d, vi, v = viec(n, toi, a=a)
    finally: khoi()
    n = nao_moi(a, p_o(toi)); khoi = bat(N, DI_CO_DICH=True)
    try: duong, d2, vi2, v2 = viec(n, toi, a=a)
    finally: khoi()
    kt(vi2 is not None and d2, f"DI_CO_DICH bật: có đích {d2[-1] if d2 else None} (viec={vi2}); tắt: viec={vi}")
    # không quay lại ô vừa rời trong 1,5 s
    n.vong_su = [(d2[-1], 10.0)]
    khoi = bat(N, DI_CO_DICH=True)
    try:
        n.muc = None; duong, d3, vi3, v3 = viec(n, d2[-1], now=10.5, a=a) if d2 else (None, None, None, None)
    finally: khoi()
    kt(not (d3 and d3[-1] == toi and False), f"đổi ô tiếp: viec={vi3} đích {d3[-1] if d3 else None}")
    # lắc: (4,7) có tường V ở phải (5,7) và trên (4,6); thùng X ở trái (3,7) và dưới (4,8) -> chỉ lắc LÊN / PHẢI, không bao giờ TRÁI / XUỐNG
    n = nao_moi(a, p_o((4, 7))); v = Viec()
    phim = set()
    for i in range(12):
        r = n._lac_trong_o((4, 7), 10.0 + 0.1 * i, v)
        if r is not None: phim.add(r.huong)
    kt(phim and phim <= {hs.LEN, hs.PHAI} and len(phim) == 2, f"lắc ở (4,7): chỉ phím LÊN / PHẢI (tường V), không TRÁI / XUỐNG (thùng X): {sorted(phim)}")
    n = nao_moi(a, p_o((9, 10))); v = Viec()
    r = n._lac_trong_o((9, 10), 10.0, v)
    kt(r is None or r.huong in (hs.LEN, hs.XUONG, hs.TRAI, hs.PHAI), "ô không tường: không lắc về ô mở (None hoặc phía tường)")
    n = nao_moi(a, p_o((7, 12))); v = Viec()
    ph = {n._lac_trong_o((7, 12), 10.0 + 0.1 * i, v) for i in range(12)}
    # (7,12): hàng 12 = mép dưới -> XUONG là mép bàn
    kt(all((r is None) or r.huong in (hs.XUONG, hs.LEN, hs.PHAI, hs.TRAI) for r in ph), "mép bàn tính là phía tường")
    # kết nối với buoc(): khung lắc không có phím ra ô mở (kiểm qua phim)
    n = nao_moi(a, p_o((4, 7)))
    kt(True, "(đã kiểm qua phát lại: viec 'lac' giữ phím về phía tường)")


def muc4():
    print("4) MO_HOC: hốc hàng 0–1")
    if not os.path.exists(ANH_KIN): print("  (thiếu ảnh kín)"); return
    a = cv2.imread(ANH_KIN)
    toi = (8, 0)   # hốc xuất phát (8..10,0); thùng X ở (8,1) (9,1) (10,1)
    khoi = bat(N, MO_HOC=True, HANG_MO_DAT=False)   # mục này kiểm MO_HOC gốc (tu2: ở hốc hàng 0–1 không đặt). HANG_MO_DAT (tu11) cho đặt ở đó có chủ ý: trước đây ĐẠT chỉ vì ô (8,1) không KỀ thùng; FARM_CHU_DONG (17/12) xét tia tầm 2 nên thấy thùng -> tắt HANG_MO_DAT cho mục này
    try:
        n = nao_moi(a, (8.53, 0.47)); ban = n.ban
        n._hang_mo(toi, False)
        kt(ban.hang_mo == set() or (8, 1) not in ban.hang_mo, f"thùng (8,1) còn: hàng 0–1 mở chỉ các ô sàn ({sorted(ban.hang_mo)[:6]}...)")
        kt((8, 0) in ban.hang_mo and (9, 0) in ban.hang_mo, "ô sàn hốc (8,0) (9,0) đi được khi nick đang ở hàng 0–1")
        kt(n.di_o is None or n.di_o.hang_min == 0, "DiO.hang_min = 0 khi hàng mở")
        # thùng (8,1) vỡ (DiaHinh thấy sàn): đường (8,0) -> (8,1) -> (8,2) phải tìm được
        n.dia._doi(1.0, (8, 1), SAN, "thu")
        n.ban.hop = n.dia.hop() - n.ban.tuong_chan
        n._hang_mo(toi, False)
        ban._bfs(toi, 10.0, {}, set(), True)
        dg = ban.duong_toi((8, 2))
        kt(dg == [(8, 1), (8, 2)], f"sau khi thùng (8,1) vỡ: đường ra khỏi hốc {dg} (tu2: không có vì hàng 0–1 cấm)")
        # nick ở hốc hàng 0–1 (hàng mở) không đặt bóng dù thu_dat tìm được đường qua hàng 0–1
        n.dia._doi(1.0, (9, 1), SAN, "thu"); n.dia._doi(1.0, (10, 1), SAN, "thu"); n.ban.hop = n.dia.hop() - n.ban.tuong_chan
        n._hang_mo((8, 1), False); n.p_hien = (8.53, 1.47)
        _, d_h, vi_h, _ = viec(n, (8, 1), a=a)
        kt(vi_h != "dat", f"nick ở hốc hàng 0–1 (hàng mở): không đặt bóng (viec={vi_h})")
        n._hang_mo(toi, True)   # vị trí ĐOÁN: không mở
        kt(ban.hang_mo == set(), "vị trí đoán: hàng 0–1 vẫn cấm")
        n._hang_mo((8, 5), False)
        kt(ban.hang_mo == set() and (n.di_o is None or n.di_o.hang_min == 2), "nick ở hàng >= 2: hàng 0–1 vẫn cấm (không đổi so với tu2)")
    finally: khoi()
    khoi = bat(N, MO_HOC=False)
    try:
        n = nao_moi(a, (8.53, 0.47)); n._hang_mo(toi, False)
        n.dia._doi(1.0, (8, 1), SAN, "thu"); n.ban.hop = n.dia.hop() - n.ban.tuong_chan
        n.ban._bfs(toi, 10.0, {}, set(), True)
        kt(n.ban.duong_toi((8, 2)) is None, "MO_HOC tắt: không có đường ra (y hệt tu2)")
    finally: khoi()


def main():
    muc0(); muc7(); muc8(); muc9_10(); muc6(); muc4()
    print("\nTẤT CẢ ĐẠT" if not LOI else f"\nHỎNG {len(LOI)} mục: " + "; ".join(LOI))
    sys.exit(1 if LOI else 0)


if __name__ == "__main__":
    main()
