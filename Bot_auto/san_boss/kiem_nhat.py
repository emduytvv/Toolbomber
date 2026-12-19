"""BỘ KIỂM phép chia túi đỏ lúc boss gục (nhat_hut.ChiaTui) và DiHut có món riêng. Không đụng game.   python kiem_nhat.py"""
import os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nhat_hut import ChiaTui, DiHut, di_tu_luoi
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
print(f"{'HỎNG ' + str(len(HONG)) if HONG else 'TẤT CẢ ĐÚNG'}"); sys.exit(bool(HONG))
