"""BỘ KIỂM phép chia túi đỏ lúc boss gục (nhat_hut.ChiaTui) và DiHut có món riêng. Không đụng game.   python kiem_nhat.py"""
import os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nhat_hut import ChiaNhieu, ChiaTui, DiHut, di_tu_luoi
HONG = []
def xem(ten, dung, *them): print(("ĐÚNG " if dung else "HỎNG ") + ten, *(() if dung else them)); HONG.append(ten) if not dung else None


DI = di_tu_luoi(["0" * 15] * 13); P = lambda c, r: (c * 40 + 20.0, r * 40 + 20.0)
def chia(c, tui, a, b, t=0.0, con=4.5, tat=()): return tuple(set(x) for x in c.chia(tui, (a and P(*a), b and P(*b)), t, DI, 6.0, con, tat))


A, B, C = (1, 1), (7, 1), (13, 1)
r = chia(ChiaTui(), [A, B, C], (0, 6), (14, 6)); xem("chưa ai có túi: mỗi nick được giữ riêng 1 túi gần mình", r == ({A, B}, {B, C}), r)
r = chia(ChiaTui(), [A, B, C], (0, 6), None); xem("nick kia gục: nick còn lại lấy hết", r == ({A, B, C}, set()), r)
c = ChiaTui(); chia(c, [A, B, C], (3, 1), (14, 9)); chia(c, [B, C], (4, 1), (14, 9), .3); r = chia(c, [C], (6, 1), (14, 9), .9); xem("nick đánh đã ăn 2 túi: túi còn lại là của nick kia", c.co == [2, 0] and r == (set(), {C}), c.co, r)
c = ChiaTui(); chia(c, [A, C], (12, 1), (2, 8)); r = chia(c, [A, C], (12, 1), (2, 8), .5); xem("đứng trong tầm 0,45 s không ăn: coi là bị từ chối, nhường", C not in r[0] and C in r[1], r)
c = ChiaTui(); chia(c, [C], (3, 1), (7, 9), tat=[A, C]); xem("túi mất trước lần gọi đầu vẫn được tính", c.co == [1, 0], c.co)
r = chia(ChiaTui(), [A], (2, 5), (12, 9)); xem("chỉ còn 1 túi, chưa ai có: nick gần đi", A in r[0], r)
r = chia(ChiaTui(), [A, B], (2, 2), (14, 12), con=0.4); xem("nick kia không tới kịp: không giữ túi cho nó", r[0] == {A, B}, r)
rd = random.Random(3); sai = 0
for _ in range(300):
    ds = rd.sample(sorted(DI), 5); c = ChiaTui(); r = chia(c, ds[:3], ds[3], ds[4]); sai += r[0] | r[1] != set(ds[:3])
xem("300 bàn ngẫu nhiên: không túi nào bị cả 2 nick bỏ", not sai, sai)
for rieng, muon in ((frozenset(), False), (frozenset({C}), True)):
    d = DiHut(DI).cho((13, 12), {C: 60, (2, 11): 1}, 25, 0.0, (9, 1), False, None, rieng); xem("món riêng: nick kia đi ngang vẫn tới lấy" if muon else "món chung: nhường nick kia (như cũ)", any(abs(p[1] - 1) <= 2 for p in d) == muon, d)
# 3 nick trở lên: ChiaNhieu
TR = set(DI); HUT, CHAM = ChiaNhieu.CHAC_HUT, ChiaNhieu.CHAC_CHAM
def nh(c, tui, vt, t=0.0, con=4.5, tat=()): return c.chia(tui, [v and P(*v) for v in vt], t, TR, 5.0, con, tat or tui)


r = nh(ChiaNhieu((HUT, HUT, CHAM)), [A, B, C], [(0, 1), (14, 1), (7, 4)]); xem("3 nick 3 túi: mỗi nick túi gần mình", r == [A, C, B], r)
r = nh(ChiaNhieu((HUT, HUT, CHAM)), [A, B, C], [(7, 3), (7, 4), (6, 2)]); xem("3 nick đứng chụm: vẫn ra 3 túi khác nhau", sorted(r) == [A, B, C], r)
c = ChiaNhieu((HUT, HUT, CHAM)); nh(c, [A, B, C], [(2, 1), (13, 9), (4, 9)]); r = nh(c, [B, C], [(3, 1), (13, 9), (4, 9)], .4, tat=[A, B, C]); xem("3 túi: nick đã ăn 1 túi thì 2 túi còn lại về 2 nick kia", c.co == [1, 0, 0] and r == [None, C, B], c.co, r)
E = (7, 11); c = ChiaNhieu((HUT, HUT, CHAM)); nh(c, [A, B, C, E], [(2, 1), (13, 9), (4, 9)]); xem("4 túi: ăn 1 túi chưa chắc có Rương", not (nh(c, [B, C, E], [(3, 1), (13, 9), (4, 9)], .4, tat=[A, B, C, E]), c.co_ruong(0))[1], c.co)
r = nh(c, [B, C, E], [(5, 1), (13, 9), (4, 9)], .5, tat=[A, B, C, E]); xem("  nick chưa có túi nào được ưu tiên, đủ 3 nick 3 túi", None not in r and len(set(r)) == 3, r)
c = ChiaNhieu((HUT, HUT, CHAM)); nh(c, [A, B], [(1, 2), (9, 9), (12, 12)]); r = nh(c, [A, B], [(1, 2), (9, 9), (12, 12)], .6); xem("đứng trong tầm mà không ăn: nhường túi cho nick chưa có", c.co_ruong(0) and r[0] is None and set(r[1:]) == {A, B}, r)
c = ChiaNhieu((HUT, HUT, CHAM)); c.biet = {A, B, C, E}; c.co = [1, 1, 1]; r = nh(c, [E], [(2, 1), (13, 9), (4, 9)], tat=[A, B, C, E]); xem("ai cũng đã 1 túi, còn 1 túi: mọi nick chưa chắc có Rương cùng tới", r == [E] * 3, r)
c.hong[1].add(E); r = nh(c, [E], [(2, 1), (13, 9), (4, 9)], tat=[A, B, C, E]); xem("  nick đã bị từ chối thì thôi", r == [E, None, E], r)
c = ChiaNhieu((HUT, HUT, CHAM)); c.biet = {A, B, C, E}; c.co = [1, 0, 1]; r = nh(c, [E], [(8, 8), (13, 9), (6, 9)], tat=[A, B, C, E]); xem("  còn nick chưa có túi nào: chừa cho nó", r == [None, E, None], r)
r = nh(ChiaNhieu((HUT, HUT, CHAM)), [A, B, C], [None, (14, 1), (7, 4)]); xem("nick đánh gục: 2 nick phụ vẫn đủ túi", r[0] is None and None not in r[1:], r)
r = nh(ChiaNhieu((HUT, HUT, CHAM)), [A], [(14, 12), (2, 3), (3, 3)]); xem("1 túi: nick gần nhất", r == [None, A, None], r)
c = ChiaNhieu((HUT, HUT, CHAM)); xem("pet hút 2,5 ô đã ăn được, không pet phải tới tận ô", c._buoc(TR, B, 0)[(7, 3)] == 0 and c._buoc(TR, B, 2)[(7, 3)] == 2)
r = nh(ChiaNhieu((HUT, HUT, CHAM, CHAM)), [A, B, C, E], [(0, 1), (14, 1), (7, 4), (7, 9)]); xem("4 nick 4 túi", r == [A, C, B, E], r)
r = nh(ChiaNhieu((HUT, HUT, CHAM, CHAM)), [A, B, C], [(0, 1), (14, 1), (7, 4), (7, 9)]); xem("4 nick 3 túi: đủ 3 túi có người lấy", sorted(m for m in r if m) == [A, B, C], r)
r = ChiaNhieu((CHAM, CHAM)).chia([(4, 6), (14, 6)], [P(7, 6), P(7, 7)], 0.0, TR, [5.0, 7.5], 4.5); xem("nick hết Sâm đi túi gần, nick còn Sâm đi túi xa", r == [(4, 6), (14, 6)], r)
import time; t0 = time.process_time(); sai = kho = 0
for _ in range(400):
    n = rd.choice((3, 4)); ds = rd.sample(sorted(DI), n + 4); c = ChiaNhieu([rd.choice((HUT, CHAM)) for _ in range(n)]); r = nh(c, ds[:n], ds[n:n + n], con=9.0); sai += len({m for m in r if m}) != n
xem("400 bàn ngẫu nhiên 3-4 nick: mỗi nick 1 túi khác nhau", not sai, sai); dt = (time.process_time() - t0) / 400 * 1e3; xem(f"1 lần chia {dt:.2f} ms (< 2)", dt < 2)
print(f"{'HỎNG ' + str(len(HONG)) if HONG else 'TẤT CẢ ĐÚNG'}"); sys.exit(bool(HONG))
