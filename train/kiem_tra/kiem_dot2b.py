"""kiem_dot2b.py: KIỂM đợt 2b "né chắc" (16/12/2026; thiết kế thiet_ke/20261216_tong_hop.md mục 8 bước 1, 2, 3, 5) KHÔNG DÙNG GAME, KHÔNG BẤM.
    cd ~/SacNuocAutoClick && .venv/bin/python ~/BomberTool/train/kiem_tra/kiem_dot2b.py            # kiểm đơn vị từng công tắc (~10 s)
    cd ~/SacNuocAutoClick && .venv/bin/python ~/BomberTool/train/kiem_tra/kiem_dot2b.py --ms       # thêm đo ms / khung: TACH_NICK tắt so với bật (2 nick giả, ảnh thật; ~1 phút)
    cd ~/SacNuocAutoClick && .venv/bin/python ~/BomberTool/train/kiem_tra/kiem_dot2b.py --phat_lai # thêm phát lại vòng hở các lượt có "trúng đầu" (tu3–tu5): so DOT2B tắt / bật (~6 phút)
Kiểm từng công tắc (bật / tắt bằng cách đặt lại biến trong module, không đổi env):
  2) BONG_DOI   bóng bị người / mũ che: giữ tới giờ nổ, giờ gốc không reset khi thấy lại; bóng mới ở ô vừa bị che thì giờ gốc lùi về lúc bắt đầu che
  3) LICH_TIA   lịch tia từng đợt (ô nổ 2,85 và 3,75 s: bước 3,50–3,80 s bị bác), thùng vỡ sau đợt sớm, giờ riêng của quả bị kích sớm, chuỗi nổ > 6 quả, xay_cam của di_o
  5) CANH_CUA   chọn chỗ vắng (cho_vang.chon), dạt khi máy <= 5 bước, giữ đích, nghỉ; DAT_TRANH_BONG: bóng máy cùng hàng / cột thì không đặt ở ô hẹp
  1) TACH_NICK  cac_mu / ke_dich nhớ theo ảnh (kết quả y hệt, mỗi luồng 1 bộ nhớ), ghi ảnh ở luồng riêng (không mất ảnh khi hàng đợi chưa đầy, đếm khi đầy), tran.ne chạy được với nick giả
Thoát mã 1 nếu có mục HỎNG."""
import os, sys, glob, json, time, tempfile, threading, subprocess
GOC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, GOC); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cv2
from chung import hang_so as hs   # noqa
from nao import nguy_hiem as NH
from nao import di_o as DO
from nao import nao as N
from nao import cho_vang as CV
from nao.nguy_hiem import Ban, Te
from nao.nao import NaoNe, Viec
import kiem_dot2a as K2

LOI = []
def kt(ok, mo_ta):
    print(("  ĐẠT  " if ok else "  HỎNG ") + mo_ta, flush=True)
    if not ok: LOI.append(mo_ta)

bat = K2.bat
G = os.path.join(GOC, "du_lieu", "ghi")


def ban_moi(tam=4):
    b = Ban(0.2); b.tam = tam
    return b


def muc2():
    print("2) BONG_DOI: giữ bóng bị che + giờ gốc")
    o = (6, 9)
    def chay(bat_doi, che_tu=None):
        b = ban_moi()
        khoi = bat(NH, BONG_DOI=bat_doi)
        try:
            for i in range(6): b.che_nguoi = set(); b.cap_nhat([o], i * 0.15)   # thấy 0,75 s liên tục (chưa "chắc" >= 1 s)
            t0 = b.thay.get(o)
            giu = []
            for t in (0.9, 1.05, 1.2, 1.5, 1.8, 2.0):   # biến mất trong lúc có người đứng sát
                b.che_nguoi = {(5, 9), (6, 9), (7, 9), (5, 10), (6, 10), (7, 10), (6, 8)}
                b.cap_nhat([], t); giu.append(o in b.thay)
            b.che_nguoi = set(); b.cap_nhat([o], 2.2); t0_lai = b.thay.get(o)   # thấy lại
            ma = dict(b.ma)
            return t0, giu, t0_lai, ma, b
        finally: khoi()
    t0, giu, t0_lai, ma, b = chay(True)
    kt(t0 == 0.0 and all(giu), f"BONG_DOI bật: bóng bị che vẫn trong thay suốt 1,1 s mất dấu {giu}, giờ gốc {t0}")
    kt(t0_lai == 0.0, f"thấy lại sau 1,45 s: giờ gốc vẫn {t0_lai} (không reset)")
    t0, giu, t0_lai, ma, b = chay(False)
    kt(not all(giu) and t0_lai != 0.0, f"BONG_DOI tắt (tu5): mất dấu thì bỏ {giu}, thấy lại reset giờ gốc {t0_lai}")
    # hết giờ nổ thì thôi giữ (và ghi vùng nổ vừa nổ)
    b = ban_moi(); khoi = bat(NH, BONG_DOI=True)
    try:
        for i in range(6): b.che_nguoi = set(); b.cap_nhat([o], i * 0.15)
        for t in (1.0, 2.0, 2.9, 3.1, 3.4):
            b.che_nguoi = {(6, 9)}; b.cap_nhat([], t)
        ok = o not in b.thay and o in b.no_roi
    finally: khoi()
    kt(ok, "quá giờ nổ + 0,15 s: bóng ma hết, đổi sang vùng vừa nổ (no_roi)")
    # không che thì không giữ (bóng giả / sàn trống đã thấy)
    b = ban_moi(); khoi = bat(NH, BONG_DOI=True)
    try:
        for i in range(6): b.che_nguoi = set(); b.cap_nhat([o], i * 0.15)
        b.che_nguoi = set(); b.cap_nhat([], 1.0); b.cap_nhat([], 1.3); ok = o not in b.thay
    finally: khoi()
    kt(ok, "ô KHÔNG bị che mà bóng mất: bỏ như tu5 (không tạo bóng ma)")
    # bóng thoáng qua (< 0,3 s) không thành ma
    b = ban_moi(); khoi = bat(NH, BONG_DOI=True)
    try:
        b.che_nguoi = set(); b.cap_nhat([o], 0.0); b.cap_nhat([o], 0.05); b.cap_nhat([o], 0.1); b.cap_nhat([o], 0.15)   # đủ 4 khung (>= BONG_KHUNG) nhưng chỉ 0,15 s
        b.che_nguoi = {o}; b.cap_nhat([], 0.4); b.cap_nhat([], 1.2)
        ok = o not in b.thay or b.ma == {}
    finally: khoi()
    kt(ok, "bóng thấy chưa tới 0,3 s thì bị che không thành ma")
    # giờ gốc lùi
    def moi_o(bat_doi, goc=1.0):
        b = ban_moi(); khoi = bat(NH, BONG_DOI=bat_doi, BONG_DOI_GOC_S=goc)
        try:
            for i in range(7): b.che_nguoi = {(6, 9), (6, 10)}; b.cap_nhat([], i * 0.15)   # che liên tục từ 0 tới 0,9 s
            for i in range(6): b.che_nguoi = {(6, 9), (6, 10)}; b.cap_nhat([o], 1.0 + i * 0.15)   # bóng hiện từ 1,0 s
            return b.thay.get(o)
        finally: khoi()
    kt(abs(moi_o(True) - 0.0) < 1e-6, f"bóng mới ở ô bị che từ 0 s, thấy 1,0 s: giờ gốc lùi tới {moi_o(True)} (tối đa 1,0 s)")
    kt(abs(moi_o(True, 0.4) - 0.6) < 1e-6, f"BONG_DOI_GOC_S = 0,4: giờ gốc {moi_o(True, 0.4)} (mong 0,6)")
    kt(abs(moi_o(False) - 1.0) < 1e-6, f"BONG_DOI tắt: giờ gốc = lúc thấy đầu {moi_o(False)}")
    # nao._che_nguoi
    n = NaoNe("bluee_tap", False)
    n.a_ke = cv2.imread(os.path.join(G, "20261216_024413_bluee_tap_boss", "0010.00.jpg")) if os.path.exists(os.path.join(G, "20261216_024413_bluee_tap_boss", "0010.00.jpg")) else None
    if n.a_ke is not None:
        che = n._che_nguoi((5.5, 6.5), [(9.5, 6.5)])
        kt({(4, 5), (5, 5), (6, 5), (4, 7), (6, 7), (8, 6), (10, 6)} <= che and (5, 9) not in che, f"_che_nguoi: ±1 cột × ±1 hàng quanh mình và mũ bạn ({len(che)} ô)")


def muc3():
    print("3) LICH_TIA: lịch tia từng đợt")
    def hai_dot(bat_lich):
        b = ban_moi(3)
        b.thay = {(3, 6): 0.0, (7, 6): 0.9}   # nổ 2,85 và 3,75 s; (5, 6) bị cả hai quét (tầm 3)
        khoi = bat(NH, LICH_TIA=bat_lich, PHAN_HOI_BFS=0.1)
        try:
            te = b.gio_no(0.0)
            tot = b._bfs((5, 7), 3.5, te, set(), True)   # đứng (5,7), 3,5 s: tu5 thấy (5,6) hết nổ sau 3,45 s
            return te, tot, b
        finally: khoi()
    te, tot, b = hai_dot(True)
    kt(te.lich is not None and te.lich[(5, 6)] == [2.85, 3.75], f"te.lich[(5,6)] = {te.lich.get((5, 6)) if te.lich else None} (mong [2.85, 3.75])")
    kt(tot.get((5, 6), (99,))[0] >= 4, f"vào (5,6) lúc 3,5–3,8 s bị bác: sớm nhất bước {tot.get((5, 6))} (>= 4)")
    te0, tot0, _ = hai_dot(False)
    kt(te0.lich is None and tot0.get((5, 6), (99,))[0] == 1, f"LICH_TIA tắt (tu5): vào (5,6) ở bước {tot0.get((5, 6))} (= 1: đụng đợt sau)")
    kt(dict(te) == dict(te0), "te (giờ nổ SỚM NHẤT) giống tu5 ở mọi ô")
    # thùng vỡ: A (2,6) nổ 2,85, thùng (4,6); B (8,6) nổ 3,35, tầm 4 quét tới (4,6)=thùng dừng; sau khi A phá thùng B xuyên tới (3,6)
    b = ban_moi(5); b.thay = {(2, 6): 0.0, (8, 6): 0.5}; b.hop = {(4, 6)}
    khoi = bat(NH, LICH_TIA=True)
    try:
        te = b.gio_no(0.0)
        l36 = te.lich.get((3, 6)); l26 = te.lich.get((2, 6))
    finally: khoi()
    kt(l36 is not None and 3.35 in l36 and 2.85 in l36, f"thùng vỡ: ô (3,6) sau thùng bị cả A 2,85 và B (xuyên chỗ thùng cũ) 3,35: {l36}")
    b = ban_moi(5); b.thay = {(2, 6): 0.0, (8, 6): 0.0}; b.hop = {(4, 6)}   # CÙNG giờ: thùng chưa vỡ khi B nổ
    khoi = bat(NH, LICH_TIA=True)
    try: te = b.gio_no(0.0); l36 = te.lich.get((3, 6))
    finally: khoi()
    kt(l36 == [2.85], f"nổ cùng giờ: không giả định xuyên thùng ((3,6) {l36})")
    # kích sớm: giữ cả giờ riêng
    b = ban_moi(3); b.thay = {(3, 6): 0.0, (5, 6): 1.0}   # (5,6) nằm trong tầm (3,6): nổ cùng 2,85 thay vì 3,85
    khoi = bat(NH, LICH_TIA=True)
    try: te = b.gio_no(0.0); l = te.lich.get((7, 6)); l2 = te.lich.get((6, 6))
    finally: khoi()
    kt(l is not None and l == [2.85, 3.85] or (l is not None and 3.85 in l and 2.85 in l), f"quả (5,6) bị kích sớm: ô (7,6) giữ cả 2,85 và giờ riêng 3,85: {l}")
    # chuỗi dài hơn 6 quả: 9 quả cách nhau 3 ô, quả cuối nổ sớm nhất
    b = ban_moi(3); thay = {}
    for i in range(9): thay[(1 + 1 * 0 + i if False else 2 + (i % 5) * 0, 2 + i)] = 0.1 * (8 - i) + 0.0   # cột 2, hàng 2..10, quả hàng 10 đặt sớm nhất? (đặt muộn dần ở hàng nhỏ)
    b.thay = {(2, 2 + i): 0.5 * i for i in range(9)}   # quả hàng 2 đặt lúc 0, hàng 10 lúc 4,0: lan từ hàng nhỏ tới lớn mỗi bước 1 hàng (tầm 3 phủ 3 ô kề)
    b.tam = 3
    ket = {}
    for chap_tia in (True, False):
        khoi = bat(NH, LICH_TIA=chap_tia)
        try: te = b.gio_no(0.0); ket[chap_tia] = [round(te.get((2, 2 + i), 0), 2) for i in range(9)]
        finally: khoi()
    kt(ket[True][-1] == 2.85 and all(abs(x - 2.85) < 1e-6 for x in ket[True]), f"chuỗi 9 quả: tất cả nổ cùng 2,85 s với LICH_TIA (không giới hạn 6 vòng): {ket[True]}")
    # di_o.xay_cam
    b = ban_moi(3); b.thay = {(3, 6): 0.0, (7, 6): 0.9}
    khoi = bat(NH, LICH_TIA=True); khoi2 = bat(DO, LICH_TIA=True)
    try: te = b.gio_no(2.8); cam = DO.xay_cam(2.8, te, b.vua, set(), None)
    finally: khoi(); khoi2()
    kt(len(cam.get((5, 6), [])) == 2, f"xay_cam: ô (5,6) có 2 cửa sổ cấm (mỗi đợt một cửa sổ): {cam.get((5, 6))}")
    khoi2 = bat(DO, LICH_TIA=False)
    try: cam0 = DO.xay_cam(2.8, te, b.vua, set(), None)
    finally: khoi2()
    kt(len(cam0.get((5, 6), [])) == 1, "LICH_TIA tắt: xay_cam chỉ 1 cửa sổ (giờ sớm nhất) như tu5")
    kt(abs(DO.TRE_PHIM + DO.TUOI_ANH + (hs.LICH_TRE if hs.LICH_TIA else 0.0) - DO.T_TRE) < 1e-9, f"T_TRE = {DO.T_TRE:.3f} s (LICH_TRE {hs.LICH_TRE} s khi LICH_TIA bật)")


def muc5():
    print("5) CANH_CUA: dạt chỗ vắng + DAT_TRANH_BONG")
    from chung.hang_so import TUONG_THUYEN, THAN_TAU
    b = ban_moi(); b.tuong_chan = set(TUONG_THUYEN); b.tuong_di = set(TUONG_THUYEN) | set(THAN_TAU)
    b.hop = {(c, r) for c in (3, 5, 7, 9, 11) for r in range(2, 13) if (c + r) % 2 == 1 and (c, r) not in b.tuong_di}
    toi = (4, 8); may = [(6, 9)]
    cay = b._bfs(toi, 10.0, Te(), set(), True)
    r = CV.chon(b, toi, 10.0, may, cay, Te(), set())
    kt(r is not None and r[4] <= 5 and r[1] - r[2] >= 10, f"máy cách {r[4] if r else None} bước, chỗ đứng V {r[2] if r else None} -> dạt {r[0] if r else None} V {r[1] if r else None}")
    dm = CV.khoang_may(b, may)
    kt(r is not None and dm.get(r[0], 99) > r[4], f"chỗ mới xa máy hơn chỗ cũ ({dm.get(r[0])} > {r[4]} bước)")
    kt(CV.chon(b, toi, 10.0, [(13, 2)], b._bfs(toi, 10.0, Te(), set(), True), Te(), set()) is None, "máy cách > 5 bước: không dạt")
    kt(CV.chon(b, toi, 10.0, [], cay, Te(), set()) is None, "không thấy máy: không dạt")
    # bóng cùng hàng làm V giảm
    b2 = ban_moi(); b2.tuong_chan, b2.tuong_di, b2.hop = b.tuong_chan, b.tuong_di, b.hop
    v1, _ = CV.diem(b2, (4, 5), 10.0, {}, Te(), set()); b2.thay = {(4, 8): 9.0, (4, 4): 9.0}
    v2, _ = CV.diem(b2, (4, 5), 10.0, {}, Te(), set())
    kt(v2 < v1, f"2 bóng cùng cột: V {v1:.0f} -> {v2:.0f}")
    # NaoNe._dat_cho
    anh = os.path.join(G, "20261216_005302_bluee_tap_boss", "0000.00.jpg")
    if os.path.exists(anh):
        a = cv2.imread(anh); toi = (6, 12)
        n = K2.nao_moi(a, K2.p_o(toi)); n.ban.tim_cho(toi, 10.0, [], set(), None, {toi}, 3, False)
        v = Viec(); khoi = bat(N, CANH_CUA=True)
        goc_chon = CV.chon
        CV.chon = lambda *a, **k: ((6, 11), 90.0, 40.0, 1, 3, {}, {})   # chọn sẵn đích để kiểm giữ / nghỉ (chọn thật đã kiểm ở trên)
        try:
            r1 = n._dat_cho(10.0, toi, [(8, 12)], set(), v)
            giu = n._dat_cho(10.2, toi, [(8, 12)], set(), v) if r1 else None
            toi2 = (6, 11); r_toi = n._dat_cho(10.4, toi2, [(8, 12)], set(), v); muc_sau = n.cho_muc   # tới nơi: thôi
            r3 = n._dat_cho(11.0, toi2, [(8, 12)], set(), v)   # còn trong CANH_NGHI (2,5 s) sau khi tới nơi -> không dạt lại
            r4 = n._dat_cho(13.0, toi2, [(8, 12)], set(), v)   # hết nghỉ: xét lại
        finally: khoi(); CV.chon = goc_chon
        kt(r1 is not None and r1[1] == "dat_cho" and r1[0][-1] == (6, 11), f"_dat_cho trả {r1}")
        kt(giu is not None and giu[1] == "dat_cho", "giữ đích dạt khung sau")
        kt(r_toi is None and muc_sau is None, f"tới nơi: bỏ đích (r_toi {r_toi}, cho_muc {muc_sau})")
        kt(r3 is None, "vừa tới nơi thì nghỉ CANH_NGHI s (không đi qua đi lại với việc farm)")
        kt(r4 is not None, "hết nghỉ thì xét lại")
    # DAT_TRANH_BONG
    anh = K2.ANH_KIN
    if os.path.exists(anh):
        a = cv2.imread(anh); toi = (6, 12)
        res = {}
        for cfg in ("tat", "bat_khac_hang", "bat_cung_cot"):
            n = K2.nao_moi(a, K2.p_o(toi))
            if cfg == "bat_cung_cot": n.ban.thay = {(6, 8): 9.0}; n.ban._cu = {(6, 8): (9.0, 9.5, 9.0)}   # bóng máy cùng cột, cách 4 ô
            if cfg == "bat_khac_hang": n.ban.thay = {(10, 8): 9.0}; n.ban._cu = {(10, 8): (9.0, 9.5, 9.0)}
            khoi = bat(N, DAT_TRANH_BONG=(cfg != "tat"), DAT_LOI_HEP=4, DUNG_HET_SUAT=True, DAT_AN_TOAN=True, FARM_SOM=True)
            try: duong, d, vi, v = K2.viec(n, toi, a=a)
            finally: khoi()
            res[cfg] = vi
        kt(res["tat"] == "dat" and res["bat_khac_hang"] == "dat", f"DAT_TRANH_BONG tắt / bóng máy khác hàng: vẫn đặt ({res})")
        kt(res["bat_cung_cot"] != "dat", f"bóng máy cùng cột cách 4 ô, ô đặt <= 4 lối: KHÔNG đặt (viec={res['bat_cung_cot']})")


def muc1():
    print("1) TACH_NICK: nhớ theo ảnh, ghi ảnh luồng riêng")
    from nhan_dien import nhin_ban as NB
    fs = sorted(glob.glob(os.path.join(G, "20261216_024413_bluee_tap_boss", "*.jpg")))[10:14]
    anh = [cv2.imread(f) for f in fs]
    ok = True; p = (5.5, 6.5)
    for a in anh:
        r1 = NB.cac_mu(a); r2 = NB.cac_mu(a); k1 = NB.ke_dich(a, p); k2 = NB.ke_dich(a, p); k3 = NB.ke_dich(a)
        ok = ok and r1 == r2 and k1 == k2
        ok = ok and r1 is not r2 and k1 is not k2   # bản sao: não sửa danh sách không làm hỏng bộ nhớ
    kt(ok, "cac_mu / ke_dich: lần 2 cùng ảnh cùng kết quả (bản sao)")
    if hs.TACH_NICK:
        a = anh[0].copy(); t0 = time.perf_counter(); NB.ke_dich(a, p); d1 = time.perf_counter() - t0; t0 = time.perf_counter(); NB.ke_dich(a, p); d2 = time.perf_counter() - t0
        kt(d2 < d1 * 0.3, f"ke_dich lần 2 nhanh hơn {d1 * 1000:.1f} -> {d2 * 1000:.2f} ms")
        a2 = anh[1].copy(); kq = []
        def luong(): kq.append(NB.ke_dich(a2, p))   # luồng khác: không dùng bộ nhớ của luồng này
        th = threading.Thread(target=luong); th.start(); th.join()
        kt(kq and kq[0] == NB.ke_dich(a2, p), "luồng khác cùng ảnh: cùng kết quả")
        x = NB.ke_dich(a, p); x.append(("rác",)); kt(("rác",) not in NB.ke_dich(a, p), "sửa danh sách trả về không làm hỏng bộ nhớ")
    else: print("   (TACH_NICK tắt: bỏ qua nhớ theo ảnh)")
    # GhiAnh
    from dieu_khien import tran
    tmp = tempfile.mkdtemp(prefix="kiem_dot2b_")
    dem = {}; ga = tran.GhiAnh(True, dem)
    for i in range(6): ga.ghi(os.path.join(tmp, f"{i:03d}.jpg"), anh[0], [cv2.IMWRITE_JPEG_QUALITY, 75])
    ga.dong()
    kt(len(glob.glob(tmp + "/*.jpg")) == 6 and dem["anh_ghi"] == 6 and dem["anh_mat"] == 0, f"GhiAnh: ghi đủ 6 ảnh ở luồng riêng ({dem})")
    khoi = bat(hs, ANH_HANG_DOI=1)
    try:
        dem = {}; ga = tran.GhiAnh(True, dem); ga.q = tran.queue.Queue(maxsize=1)   # hàng đợi 1; luồng ghi bị chặn: giả bằng không chạy
        ga.q.put(("x", None, None)) if False else None
    finally: khoi()
    q = tran.queue.Queue(maxsize=1); ga2 = tran.GhiAnh(False, {}); ga2.bat = True; ga2.q = q; ga2.dem = {"anh_mat": 0, "anh_ghi": 0}
    for i in range(5): ga2.ghi(os.path.join(tmp, "x.jpg"), anh[0], [])
    kt(ga2.dem["anh_mat"] == 4, f"hàng đợi đầy: bỏ ảnh và đếm ({ga2.dem['anh_mat']} / 5; ghi luôn nhận 1)")
    dem3 = {}; ga3 = tran.GhiAnh(False, dem3); ga3.ghi(os.path.join(tmp, "dong.jpg"), anh[0], [cv2.IMWRITE_JPEG_QUALITY, 75])
    kt(os.path.exists(os.path.join(tmp, "dong.jpg")), "TACH_NICK tắt: ghi ảnh tại chỗ như tu5")
    # tran.ne với nick giả
    import kiem_nhip_lo as kn
    import kiem_xung as kx
    tmp2 = tempfile.mkdtemp(prefix="kiem_dot2b_ne_"); tran.GHI = os.path.join(tmp2, "ghi")
    khung = kn.nap_khung()[:22]; khung = [k for k in khung if k is not None]
    g = kn.Game(khung); nk = kn.NickGia(g, 1, "bluee"); nk.idx = 0; nk.o_tran = True
    kn.cam_that()
    tran.ne(nk, "bluee_dot2b", False)
    thu = glob.glob(os.path.join(tmp2, "ghi", "*"))[0]
    ls = kn.doc_lenh(thu)
    het = [x for x in ls if x.get("loai") == "het"]
    kt(bool(het) and het[0]["dem"].get("anh_mat") == 0 and het[0]["dem"].get("anh_ghi", 0) >= 3, f"tran.ne với nick giả: lenh.jsonl dòng cuối có đếm ảnh {het[0]['dem'] if het else None}")
    kt(len(glob.glob(thu + "/*.jpg")) + len(glob.glob(thu + "/*.png")) == het[0]["dem"]["anh_ghi"] if het else False, "số ảnh trên đĩa = anh_ghi")
    kt(not nk.giu_con() if hasattr(nk, "giu_con") else True, "cuối trận không còn phím giữ")


def do_ms():
    """đo ms / khung của vòng trong tran.ne với 2 nick giả (chụp giả 39 ms như đo thật, ảnh thật, não thật) tắt / bật TACH_NICK: chạy hai tiến trình"""
    kq = {}
    for cfg in ("0", "1"):
        env = dict(os.environ); env["TACH_NICK"] = cfg
        r = subprocess.run([sys.executable, os.path.abspath(__file__), "--mot_ms"], env=env, capture_output=True, text=True)
        for l in r.stdout.splitlines():
            if l.startswith("MS "): kq[cfg] = json.loads(l[3:])
        if cfg not in kq: print(r.stdout[-400:], r.stderr[-400:])
    for cfg in ("0", "1"):
        if cfg in kq: print(f"  TACH_NICK={cfg}: " + "; ".join(f"{ten}: khung trung vị {v['khung_med']:.0f} ms, p95 {v['khung_p95']:.0f} ms, não {v['nao_med']:.0f} ms" for ten, v in kq[cfg].items()))
    if "0" in kq and "1" in kq:
        for ten in kq["0"]:
            a, b = kq["0"][ten]["khung_med"], kq["1"][ten]["khung_med"]
            kt(b <= a * 1.02, f"{ten}: khung trung vị {a:.0f} -> {b:.0f} ms ({100 * (b - a) / a:+.0f}%)")


def mot_ms():
    import kiem_nhip_lo as kn
    from dieu_khien import tran
    st = glob.glob(os.path.join(G, "20261216_034607_bluee_tap_boss", "*.jpg"))
    st = sorted(st, key=lambda x: float(os.path.basename(x)[:-4]))[:260]
    khung = [cv2.imread(f) for f in st]
    tmp = tempfile.mkdtemp(prefix="kiem_ms_"); tran.GHI = os.path.join(tmp, "ghi")
    class Nick(kn.NickGia):
        def chup(self):
            a = super().chup(); time.sleep(0.039)   # chụp thật ~39 ms (lenh.jsonl lô tu5)
            return a
    g = kn.Game(khung); nicks = [Nick(g, i + 1, ten) for i, ten in enumerate(("bluee", "hlm36"))]
    for nk in nicks: nk.idx = 0; nk.o_tran = True
    kn.cam_that()
    ths = [threading.Thread(target=tran.ne, args=(nk, nk.ten + "_ms", False)) for nk in nicks]
    for th in ths: th.start()
    for th in ths: th.join()
    kq = {}
    for thu in glob.glob(os.path.join(tmp, "ghi", "*")):
        ten = "bluee" if "bluee" in thu else "hlm36"
        ks = [x for x in kn.doc_lenh(thu) if x.get("loai") == "khung" and "tb" in x]
        gap = sorted((b["tc1"] - a["tc1"]) * 1000 for a, b in zip(ks, ks[1:]))
        nao = sorted((k["tb"] - k["tc1"]) * 1000 for k in ks)
        kq[ten] = {"khung_med": gap[len(gap) // 2], "khung_p95": gap[int(len(gap) * 0.95)], "nao_med": nao[len(nao) // 2], "n": len(ks)}
    print("MS " + json.dumps(kq))


# ---------------- phát lại vòng hở ----------------
def ca_kiem():
    """[(thư mục trận, giây trúng đầu)] từ cột "trúng đầu" của tai_lieu/tom_tat/*.md (tu3–tu5)"""
    import re
    ds = []
    for f in sorted(glob.glob(os.path.join(GOC, "tai_lieu", "tom_tat", "20261216_0*.md"))):
        if not any(x in f for x in ("023440", "030210", "034019")): continue
        for l in open(f, encoding="utf-8"):
            if not l.startswith("| 2026"): continue
            c = [x.strip() for x in l.strip().strip("|").split("|")]
            if len(c) < 28: continue
            m = re.match(r"([\d.]+)s ", c[-3])
            if m: ds.append((f"{c[0]}_{c[1].lower()}_tap_boss", float(m.group(1))))
    return ds


def mot_phat_lai(thu, ra, ta, cells=None):
    """chạy NaoNe trên ảnh tới ta + 1,5 s (ghi quyet_dinh + dòng KB: dự báo của não về các ô nơi thân bị trúng); in MS"""
    anh = sorted(glob.glob(thu + "/*.jpg") + glob.glob(thu + "/*.png"), key=lambda x: os.path.basename(x)[:-4])
    k = os.path.basename(thu.rstrip("/")); nao = NaoNe(k, False); tg = []
    with open(ra, "w") as f:
        for p in anh:
            try: now = float(os.path.basename(p)[:-4])
            except ValueError: continue
            if now > ta + 1.5: break
            a = cv2.imread(p)
            if a is None: continue
            t1 = time.perf_counter(); v = nao.buoc(a, now); tg.append(time.perf_counter() - t1)
            for s in v.dong: f.write(s + "\n")
            for s in v.log: f.write(f"# {now:.2f} {s}\n")
            if cells and now >= ta - 8:
                te = nao.ban.te_cuoi; lich = getattr(te, "lich", None)
                f.write("KB " + json.dumps({"t": now, "kb": {f"{c[0]},{c[1]}": {"te": te.get(tuple(c)), "lich": (lich or {}).get(tuple(c))} for c in cells}}) + "\n")
    print("MS", len(tg), round(1000 * sum(tg) / max(1, len(tg)), 1))


def phat_lai():
    import concurrent.futures as cf
    ca = ca_kiem(); tmp = tempfile.mkdtemp(prefix="kiem_pl_")
    PHIEN = {"tu5 (DOT2B=0)": {"DOT2B": "0", "FARM": "0"}, "2b (DOT2B=1)": {"DOT2B": "1", "FARM": "0"}}
    def chay(args):
        ten, k, ta = args; env = dict(os.environ); env.update(PHIEN[ten])
        ra = os.path.join(tmp, f"{ten[:3].strip()}_{k}.txt")
        r = subprocess.run([sys.executable, os.path.abspath(__file__), "--mot_pl", os.path.join(G, k), ra, str(ta)], env=env, capture_output=True, text=True)
        return ten, k, ra, r.stdout
    jobs = [(ten, k, ta) for ten in PHIEN for k, ta in ca if os.path.isdir(os.path.join(G, k))]
    with cf.ThreadPoolExecutor(8) as ex: out = list(ex.map(chay, jobs))
    def doc(ra):
        rec = {}
        for l in open(ra):
            if l.startswith("{"):
                try: d = json.loads(l)
                except ValueError: continue
                if "toi" in d and "viec" in d: rec[d["t"]] = d
        return rec
    tong = {ten: {"ket": 0, "n": 0} for ten in PHIEN}
    for ten, k, ra, o in out:
        if not os.path.exists(ra): continue
        rec = doc(ra); ta = dict(ca)[k]
        W = [r for t, r in rec.items() if ta - 6 <= t <= ta]
        tong[ten]["ket"] += sum(1 for r in W if r.get("te") is not None and r.get("duong") is None and r.get("bb", 0) <= 0.3)
        tong[ten]["n"] += len(W)
    for ten in PHIEN: print(f"  {ten}: khung 'kẹt' (có tia, không có đường) trong 6 s trước trúng đầu: {tong[ten]['ket']} / {tong[ten]['n']} khung ({len(ca)} lượt)")
    print("   (chi tiết so sánh từng lượt: xem GHI_CHU.md mục 'Công tắc ĐỢT 2b' và nhật ký)")


def main():
    if "--mot_ms" in sys.argv: mot_ms(); return
    if "--mot_pl" in sys.argv:
        i = sys.argv.index("--mot_pl"); mot_phat_lai(sys.argv[i + 1], sys.argv[i + 2], float(sys.argv[i + 3])); return
    if "--ms" in sys.argv: do_ms()   # chạy tiến trình con: làm TRƯỚC muc1 (muc1 chặn subprocess.Popen)
    if "--phat_lai" in sys.argv: phat_lai()
    muc2(); muc3(); muc5(); muc1()
    print("\nTẤT CẢ ĐẠT" if not LOI else f"\n{len(LOI)} MỤC HỎNG:\n  " + "\n  ".join(LOI))
    sys.exit(1 if LOI else 0)


if __name__ == "__main__":
    main()
