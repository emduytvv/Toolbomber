"""BỘ KIỂM loi_thoat.py (bàn dựng tay, không đụng game).   python kiem_loi.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kiem_mon as K
from kiem_mon import O, boss, luoi, tt_, xem
from nen_mon import MAI, vung
from loi_thoat import bit, lich, tre
N = 100.0                                                              # tt_() để now = 100, tốc 200 px/s = 0,2 s / ô
HANG = [(c, 4, "1") for c in range(15)] + [(c, 6, "1") for c in range(15)]      # hành lang 1 hàng, r = 5


def ban_tay():
    tt = tt_(); xem("bàn trống: đứng yên cũng sống", tre(tt) == MAI)
    tt = tt_(bong={O(5, 3): (N + 2.0, 3, True)}); t = tre(tt); xem("đứng trong tia, rẽ ngang được: trễ ~ 2,0 - nửa ô - biên", 1.80 <= t <= 1.95, t)
    tt = tt_(v=334.0, bong={O(5, 3): (N + 2.0, 3, True)}); xem("chạy nhanh hơn thì trễ được lâu hơn", tre(tt) > t)
    tt = tt_(luoi=luoi(*HANG), bong={O(3, 5): (N + 1.0, 4, True)}); t = tre(tt); xem("hành lang: phải chạy 3 ô mới ra khỏi tia 4", 1.0 - 0.6 - 0.1 <= t <= 1.0 - 0.45, t)
    xem("tầm dài hơn cả hành lang còn lại: hết lối", tre(tt_(c=13, luoi=luoi(*HANG), bong={O(12, 5): (N + 1.0, 6, True)})) < 0)
    tt = tt_(c=13, luoi=luoi(*HANG, (13, 4, "0")), bong={O(12, 5): (N + 1.0, 6, True)}); xem("có 1 hốc kế bên: còn lối", 0.8 <= tre(tt) <= 0.95, tre(tt))
    tt = tt_(luoi=luoi(*HANG), bong={O(2, 5): (N + 3.0, 2, True), O(8, 5): (N + 0.5, 2, True)}); t = tre(tt); xem("đang ở ô sạch giữa 2 quả: không phải chạy", t == MAI, t)
    tt = tt_(luoi=luoi(*HANG), bong={O(3, 5): (N + 2.0, 2, True), O(4, 5): (N + 2.5, 6, True)}); l = lich(tt); xem("nổ dây chuyền: quả sau nổ theo giờ quả trước", l[O(5, 5)][0][0] < N + 2.1, l[O(5, 5)])
    tt = tt_(tia={O(5, 5): N + 0.3}); xem("đang đứng trong tia cháy: hết lối", tre(tt) < 0)
    tt = tt_(bong={O(5, 3): (None, 3, True)}); xem("Bóng điều khiển chưa kích: không có giờ nổ, không tính", tre(tt) == MAI)
    tt = tt_(luoi=luoi(*HANG), bong={O(1, 5): (N + 1.0, 2, False), O(3, 5): (None, 4, True)}); l = lich(tt); v, theo = vung(tt, O(1, 5), 2, N + 1.0)
    xem("Bóng điều khiển nằm trong tia bom khác: nổ theo (130544 giây 17,39), tia nó tới chỗ mình", O(5, 5) in l and abs(l[O(5, 5)][0][0] - (N + 1.0)) < 0.2 and theo == [O(3, 5)] and O(7, 5) in v and tre(tt) < 1.0, l.get(O(5, 5)), theo)
    tt = tt_(luoi=luoi(*HANG), bong={O(0, 5): (N + 1.0, 2, False), O(3, 5): (None, 4, True)}); xem("Bóng điều khiển ngoài tầm bom đó: vẫn nằm yên", tre(tt) == MAI and vung(tt, O(0, 5), 2, N + 1.0)[1] == [])
    # bịt lối: mình ở hành lang, vừa thả 1 quả bên trái, địch đứng bên phải
    L = luoi(*HANG, (9, 4, "0")); t0 = dict(luoi=L, c=5, bong={O(4, 5): (N + 2.9, 6, True)})
    g, x, o = bit(tt_(**t0)); xem("không có địch: số xấu nhất = số thường", g == x and o == -1, g, x)
    g, x, o = bit(tt_(**t0, dich=[boss(8, 5)])); xem("địch đứng giữa mình và hốc duy nhất: thường còn lối, thả 1 quả là hết", g > 1.0 and x < 0 and o in (O(6, 5), O(7, 5), O(8, 5), O(9, 5)), g, x, o)
    g, x, o = bit(tt_(**t0, dich=[boss(8, 5, nhot=True)])); xem("địch đang bị nhốt: không thả được", g == x)
    g, x, o = bit(tt_(**t0, dich=[boss(14, 5)])); xem("địch xa 9 ô: không tính", g == x)
    g, x, o = bit(tt_(luoi=luoi(), bong={O(4, 5): (N + 2.9, 6, True)}, dich=[boss(8, 5)])); xem("bàn trống: 1 quả không bịt nổi", x > 1.0, g, x, o)
    tt = tt_(luoi=luoi(*HANG)); xem("hỏi trước khi thả: thả trong ngõ dài là chết", tre(tt, None, [(O(5, 5), 12, N + 3.0)]) < 0, tre(tt, None, [(O(5, 5), 12, N + 3.0)]))
    xem("thả tầm 3 thì chạy ra kịp", tre(tt, None, [(O(5, 5), 3, N + 3.0)]) > 1.5)


if __name__ == "__main__": ban_tay(); print(f"{'HỎNG ' + str(len(K.HONG)) if K.HONG else 'TẤT CẢ ĐÚNG'}"); sys.exit(bool(K.HONG))
