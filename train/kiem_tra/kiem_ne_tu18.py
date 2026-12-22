"""kiem_ne_tu18.py (17/12/2026): kiểm 4 công tắc "Né sau tu18" (GHI_CHU) trên tình huống dựng tay. KHÔNG cần game, không bấm.

    .venv/bin/python train/kiem_tra/kiem_ne_tu18.py

Bàn = bố cục gốc Thuyền chiến 15 (gần kín thùng), đục hành lang bằng tay (như kiem_goc.py), 1 nick, không máy.
 E. GOC_MOI (cua_goc): thân đang nguy (làn bóng A nổ sau 0,8 s); ô trái nằm trong làn bóng B nổ SỚM hơn (0,3 s) -> lệnh TRÁI (giữ / xung) bị cờ
    moi_som, cửa không chọn lệnh có cờ; bước dọc CÙNG làn (cùng giờ nổ) không bị cờ; tắt -> không cờ ảnh hưởng.
 F. GOC_LAC (di_o._lac_nhe): thân ở (c, 10) lệch xuống 0,35 ô, hàng 11 có làn sắp nổ -> không lắc xung XUỐNG (chỗ dừng + biên chạm hàng 11);
    tắt -> như cũ (ghi lại lệnh cũ để so).
 G. GOC_DAT_RUT (Ban.thu_dat): đường rút duy nhất khỏi bóng mình băng qua làn bóng khác (nổ sau 1,5 s) -> không đặt; tắt -> đặt (như tu18).
 H. GOC_XUYEN (Ban.tim_cho): thân trong làn nổ sau 1,2 s; lối trái NGẮN hơn nhưng băng qua ô nổ 0,6 s (sớm hơn ô thân), lối phải băng qua
    ô nổ 2,4 s -> bật: chọn lối phải."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from chung.hang_so import LEN, XUONG, TRAI, PHAI
from nao import nao as N, cua_goc, di_o as DI, nguy_hiem as NH
from nao.nao import NaoNe
from nao.dia_hinh import SAN, KHOI

N.do_roi = lambda a, xet: {}
TAM_X, TAM_Y = 0.54, 0.47
ok_het = True


def kt(dk, ten):
    global ok_het
    ok_het &= bool(dk); print(("  ĐẠT  " if dk else "  HỎNG ") + ten)


def nao_moi():
    n = NaoNe("bluee_tap", False); n.tam_minh = 2; n.ks = None
    n.ban.hop = n.dia.hop() - n.ban.tuong_chan
    return n


def duc(n, o_list):
    """chỉ các ô o_list là sàn trong vùng quanh (ô kề không thuộc danh sách = khối), để tình huống không phụ thuộc bố cục gốc"""
    for c, r in o_list:
        for dc, dr in ((0, 1), (0, -1), (1, 0), (-1, 0)):
            q = (c + dc, r + dr)
            if q not in o_list and 0 <= q[0] < 15 and 0 <= q[1] < 13: n.dia.t[q[1], q[0]] = KHOI
    for c, r in o_list: n.dia.t[r, c] = SAN
    n.ban.hop = n.dia.hop() - n.ban.tuong_chan
    if not all(n.ban.di_duoc(o) for o in o_list): raise SystemExit(f"không đục được {o_list}")


def dat(n, now, p, bong=()):
    ban = n.ban
    for o, t0, tam in bong: ban.thay[o] = t0; ban.tam_rieng[o] = tam
    ban.te_cuoi = ban.gio_no(now)
    n.di_o.cap_nhat(now - 0.1, p); n.di_o.cap_nhat(now, p)
    n._goc_ctx = {"p": p, "doan": False, "nuoc_nay": set(), "nuoc": set()}
    n.lenh_dio = None; n.da_nhot = False


def cac_lenh(n, now):
    c = cua_goc.Cua(n, now, n._goc_ctx["p"], set(), set())
    return c, {u.ten(): u for u in [c.danh_gia(k, xs) for k in (None, LEN, XUONG, TRAI, PHAI) for xs in ((None,) if k is None else (None, 0.08, 0.04))]}


def muc_e():
    from chung.hang_so import NO_SAU
    for bat in (False, True):
        cua_goc.GOC_MOI = bat
        n = nao_moi(); now = 10.0
        duc(n, [(c, 11) for c in range(3, 10)] + [(5, 9), (5, 10)])
        # A: bóng (9,11) tầm 5 -> làn hàng 11 cột 4..8, nổ sau 0,8 s. B: bóng (5,9) tầm 2 -> (5,10) (5,11), nổ sau 0,3 s
        p = (6 + TAM_X, 11 + TAM_Y)
        dat(n, now, p, [((9, 11), now + 0.8 - NO_SAU, 5), ((5, 9), now + 0.3 - NO_SAU, 2)])
        c, ds = cac_lenh(n, now)
        h, b, g = cua_goc.duyet_lenh(n, now, TRAI, [])
        k_cuoi = b[0][0] if b else h; xs = b[0][1] if b else None
        u = c.danh_gia(k_cuoi, xs)
        print(f"  E (GOC_MOI={int(bat)}): thân nguy {not c.an}; cờ: " + ", ".join(f"{k}{'*' if v.moi_som_x else ''}" for k, v in ds.items()) + f" -> lệnh cuối {u.ten()} ghi {g}")
        if bat:
            kt(not c.an and ds["trai"].moi_som_x and ds["trai_x"].moi_som_x, "E: thân nguy, lệnh TRÁI (giữ + xung) vào ô nổ sớm hơn = cờ moi_som")
            kt(not u.moi_som_x, "E: bật -> lệnh cuối không vào ô nguy mới nổ sớm hơn")
        else:
            kt(True, f"E: tắt -> lệnh cuối {u.ten()} (chỉ ghi để so)")
    # cùng làn: thân (6,11), bước PHẢI vào (7,11) cùng làn A (cùng giờ nổ) -> không cờ
    cua_goc.GOC_MOI = True
    kt(not ds["phai"].moi_som_x, "E: bước dọc CÙNG làn (cùng giờ nổ) không bị cờ")


def muc_f():
    from chung.hang_so import NO_SAU
    kq = {}
    for bat in (False, True):
        DI.GOC_LAC = bat
        n = nao_moi(); now = 10.0
        duc(n, [(c, 10) for c in range(4, 9)] + [(c, 11) for c in range(4, 9)])
        p = (6 + TAM_X, 10.33)   # như BLUEE 100824 46,42 s (y 10,35): xung xuống 0,05 s dừng ~10,7, hộp ±0,3 chưa chạm hàng 11; thêm biên 0,15 thì chạm
        dat(n, now, p, [((8, 11), now + 1.5 - NO_SAU, 14)])   # bóng (8,11): làn hàng 11 nổ sau 1,5 s
        from nao.di_o import xay_cam
        ban = n.ban; di = n.di_o
        di.toc.uoc, di.toc.do_duoc = 5.5, True   # tốc đã đo (BLUEE Siêu Lucy ~5–6,4 ô/s)
        cam = xay_cam(now, ban.te_cuoi, ban.vua, set(), di.nuoc_thay)
        ks = set()
        for i in range(4):   # _lac_nhe đổi phía mỗi 0,3 s: xét 4 nhịp liền
            t = now + 0.3 * i
            k = di._lac_nhe(t, p, cam, ban.te_cuoi, di.v0_ham(now), di.toc.toc_nhanh(), False)
            ks.add(k[0] if k else None)
        kq[bat] = ks
        print(f"  F (GOC_LAC={int(bat)}): phím lắc nhẹ trong 4 nhịp -> {sorted(map(str, ks))} (XUỐNG = {XUONG})")
    kt(XUONG not in kq[True], "F: bật -> không lắc XUỐNG về phía làn hàng 11 (chỗ dừng + biên 0,15 chạm hàng 11)")
    kt(True, f"F: tắt -> có XUỐNG: {XUONG in kq[False]} (ghi để so)")
    DI.GOC_LAC = False


def muc_g():
    from chung.hang_so import NO_SAU
    kq = {}
    for bat in (False, True):
        NH.GOC_DAT_RUT = bat
        n = nao_moi(); now = 10.0
        duc(n, [(c, 11) for c in range(4, 10)] + [(6, 8), (6, 9), (6, 10)])
        dat(n, now, (4 + TAM_X, 11 + TAM_Y), [((6, 8), now + 1.5 - NO_SAU, 3)])   # bóng khác (6,8) tầm 3: (6,9..11), nổ sau 1,5 s; ô (6,11) nằm trên đường rút
        d, ly = n.ban.thu_dat((4, 11), now, 1)
        kq[bat] = d
        print(f"  G (GOC_DAT_RUT={int(bat)}): thu_dat (4,11) tầm 1 -> {d} ({ly})")
    kt(kq[False] is not None, "G: tắt -> đặt được (đường rút băng qua làn (6,11) trước giờ nổ, như tu18)")
    kt(kq[True] is None, "G: bật -> không đặt (đường rút phải băng qua làn bóng khác)")
    NH.GOC_DAT_RUT = False


def muc_h():
    from chung.hang_so import NO_SAU
    kq = {}
    for bat in (False, True):
        NH.GOC_XUYEN = bat
        n = nao_moi(); now = 10.0
        o_list = [(c, 11) for c in range(3, 10)] + [(6, 9), (6, 10), (5, 10), (8, 10)]   # trái: (5,10) 2 bước (qua (5,11) nổ 0,6 s); phải: (8,10) 3 bước (qua ô nổ 2,4 s)
        duc(n, o_list)
        # thân (6,11) trong làn dọc bóng (6,9) tầm 2 (nổ 1,2 s). Trái: (5,11) sạch? -> không: bóng (2,11) tầm 3 phủ (3..5,11) nổ 0,6 s; phải: bóng (10,11) tầm 3 phủ (7..9,11) nổ 2,4 s
        dat(n, now, (6 + TAM_X, 11 + TAM_Y), [((6, 9), now + 1.2 - NO_SAU, 2), ((2, 11), now + 0.6 - NO_SAU, 3), ((10, 11), now + 2.4 - NO_SAU, 3)])
        d, te = n.ban.tim_cho((6, 11), now, None, set(), None, {(6, 11)}, 0, False)
        kq[bat] = d
        print(f"  H (GOC_XUYEN={int(bat)}): đường né {d}; xuyên {n.ban.xuyen_cuoi}")
    kt(True, f"H: tắt -> {kq[False]} (ghi để so)")
    kt(bool(kq[True]) and kq[True][0] == (7, 11), "H: bật -> lối phải (chỉ băng qua ô nổ MUỘN hơn ô thân), không qua (5,11) / (6,10)")
    NH.GOC_XUYEN = False


def main():
    cua_goc.NE_GOC = True
    print("=== kiem_ne_tu18: 4 công tắc né sau tu18 ===")
    muc_e(); muc_f(); muc_g(); muc_h()
    cua_goc.GOC_MOI = False
    print("KẾT QUẢ:", "TẤT CẢ ĐẠT" if ok_het else "CÓ MỤC HỎNG")
    return ok_het


if __name__ == "__main__":
    sys.exit(0 if main() else 1)
