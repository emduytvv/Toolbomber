"""KIỂM ĐINH LƯỚT (../mon/don_no.Dinh) trên bàn giả: chạy thật từng nhịp, tính dính bằng công thức của game (nao/nguy.trung_nhieu). Không đụng game.

    python nao_pro/kiem_luot.py          mọi tốc 5-10, hướng, chỗ bắt đầu, trễ phím 0-2 nhịp, trễ nổ 0,039-0,12 s; + các ca phải từ chối"""
import os, sys
D = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [D, os.path.join(D, "..", "nao")]
from collections import Counter, deque
from nap_mon import nap_mon
don_no, nen = nap_mon("don_no", "nen_mon")
from nguy import trung_nhieu
from kieu import SoDo
from duong import VEC, o_, o_cua
RONG = "0" * 195; so = SoDo(); TRE_BOM = 0.016


def tt_(c=5, r=5, dx=0.0, dy=0.0, **k): return nen.TinhThe(**{**dict(now=100.0, luoi=RONG, x=c * 40 + 20.0 + dx, y=r * 40 + 20.0 + dy, v=333.0, suc=4, suat=3, tui={"pin": 2}), **k})


def choi(tt, h, tre_no=0.065, tre_phim=1, tre_dinh=0.085, dt=0.0083, hong=False, chot=lambda t: True, bit=None):
    """-> (kết quả, dính?, ô bom, lệch lúc bấm, giây cả đòn)"""
    m = don_no.Dinh(); m.mo_luot(tt, h); ph = deque([None] * tre_phim); viec = []; no = None; dinh = False; o_bom = None; bam = None; t0 = tt.now; P = m.o; kq = None
    while m.dang and tt.now - t0 < 3:
        l = m.nhip(tt, chot(tt)); kq = l.xong or kq
        if l.bam == "pin": viec.append((tt.now + tre_dinh, "pin", int((tt.y + 4) // 40) * 15 + int(tt.x // 40)))
        if l.space: bam = (tt.x - P % 15 * 40 - 20, tt.y - P // 15 * 40 - 20); o_bom = int((tt.y + 4) // 40) * 15 + int((tt.x + (1 if h == 0 else -1) * tt.v * TRE_BOM) // 40); viec.append((tt.now + tre_no, "no", o_bom))      # bom rơi theo chỗ đứng ~16 ms SAU khi bấm (224349 giây 23,35: bấm cách ranh 3,4 px ở tốc 6, bom rơi sang ô bên)
        if l.space and bit: viec.append((tt.now + bit[0], "bit", bit[1]))      # bit = (giây sau Space, ô)
        ph.append(l.h if not l.xong else None); h1 = ph.popleft(); tt.now += dt; tt.h = l.h
        if h1 is not None:
            x, y = tt.x + VEC[h1][0] * tt.v * dt, tt.y + VEC[h1][1] * tt.v * dt
            chan = lambda i: tt.luoi[i] != "0" or i in tt.bong and i != o_cua(tt.x, tt.y)
            if chan(o_cua(x + VEC[h1][0] * 19, y + VEC[h1][1] * 19)) and (x - tt.x) * (tt.x // 40 * 40 + 20 - tt.x) + (y - tt.y) * (tt.y // 40 * 40 + 20 - tt.y) <= 0: pass
            elif tt.luoi[o_cua(x + VEC[h1][0] * 19, y + VEC[h1][1] * 19)] == "0" or tt.luoi[o_cua(x, y)] == "0" and (x - tt.x) * (tt.x // 40 * 40 + 20 - tt.x) + (y - tt.y) * (tt.y // 40 * 40 + 20 - tt.y) > 0: tt.x, tt.y = x, y
        for v in [v for v in viec if v[0] <= tt.now]:
            viec.remove(v)
            if v[1] == "bit": tt.bong[v[2]] = (tt.now + 2.975, 4, False); continue
            if v[1] == "pin" and not hong: tt.bay[v[2]] = "pin"; tt.tui["pin"] -= 1
            elif v[1] == "no" and tt.bay.pop(v[2], None): no = tt.now; tia = [o_(i) for i, _ in nen.canh(tt.luoi, v[2], tt.suc)]
        if no and trung_nhieu(tt.x, tt.y, tia, so): dinh = True
    return kq, dinh, o_bom, bam and tuple(round(z, 1) for z in bam), round(tt.now - t0, 2)


def kiem(xem):
    """ĐỦ mọi ca, không lọc. Mỗi ca rơi vào đúng 1 loại: nổ đúng / bỏ TRƯỚC khi tiêu Đinh / HAO Đinh (đã tiêu mà không nổ đúng ô) / DÍNH"""
    dem = Counter(); sai = []; lau = []; tho = Counter()
    for toc in (5, 6, 7, 8, 9, 10):
        for h in (0, 1):
            for dx, dy in ((0, 0), (8, 0), (-12, 0), (0, -12), (0, 9), (14, 0)):
                for tre_phim in (0, 1, 2):
                    for tre_no, dt in ((0.039, 0.0083), (0.065, 0.0083), (0.12, 0.0083), (0.065, 0.0167), (0.045, 0.0125)):
                        tt = tt_(dx=dx, dy=dy, v=33.3 * toc); P = tt.o; kq, dinh, o_bom, bam, lau_ = choi(tt, h, tre_no, tre_phim, dt=dt); tieu = tt.tui["pin"] < 2; lau.append(lau_)
                        k = "dinh" if dinh else "no_dung" if kq == "an" and o_bom == P else "hao" if tieu else "bo_truoc"; dem[k] += 1; tho[k, dt] += 1
                        if k in ("dinh", "hao"): sai.append((k, toc, h, dx, dy, tre_phim, tre_no, dt, kq, o_bom == P, bam))
    xem(f"Đinh lướt, đủ {sum(dem.values())} ca: nổ đúng {dem['no_dung']}, bỏ trước khi tiêu {dem['bo_truoc']}, HAO {dem['hao']}, DÍNH {dem['dinh']}", not sai, len(sai), sai[:6]); lau.sort(); print(f"   theo nhịp: { {f'{a} {b}': n for (a, b), n in sorted(tho.items())} }; cả đòn trung vị {lau[len(lau) // 2]} s, lâu nhất {lau[-1]} s")
    xem("Đinh lướt: nhịp thường (8,3 ms) thì gần như không phải bỏ", tho["bo_truoc", 0.0083] <= 0.02 * sum(n for (_, d), n in tho.items() if d == 0.0083), tho)
    s_ = []
    for toc in (6, 8, 10):                                                   # máy thả bom BỊT Ô CHÉO ngay sau khi mình Space
        for tre in (0.0, 0.02, 0.05, 0.08, 0.12, 0.16):
            for dt in (0.0083, 0.0125): tt = tt_(v=33.3 * toc); r = choi(tt, 0, 0.065, 1, dt=dt, bit=(tre, tt.o + 16)); s_.append((r[1], r[0], toc, tre, dt, r[3]))
    xem(f"Đinh lướt: ô chéo bị bom bịt 0-0,16 s sau Space, {len(s_)} ca: không dính, Đinh vẫn nổ", not any(z[0] or z[1] != "an" for z in s_), [z for z in s_ if z[0] or z[1] != "an"][:5])
    D_ = don_no.Dinh(); t = lambda **k: D_.xet_luot(tt_(**k)); O = lambda c, r: r * 15 + c
    def luoi(*o): l = list(RONG); [l.__setitem__(O(*z), "1") for z in o]; return "".join(l)
    xem("Đinh lướt: bàn trống thì được, không cần khiên, chạy theo hướng đang đi", t().duoc and t().kieu == "L" and t(h=1).h == 1 and t(h=0).h == 0, t())
    xem("Đinh lướt: một bên bị chặn thì sang bên kia", t(luoi=luoi((6, 5))).h == 1 and t(luoi=luoi((6, 6))).h == 1 and t(luoi=luoi((4, 6))).h == 0)
    ca = [(dict(luoi=luoi((5, 6))), "khong_co_loi"), (dict(luoi=luoi((4, 5), (6, 6))), "khong_co_loi"), (dict(r=12), "khong_co_loi"), (dict(v=130.0), "toc_thap"), (dict(tui={"pin": 0}), "het_dinh"), (dict(suat=0), "het_suat"), (dict(bong={O(5, 5): (102.0, 4, True)}), "o_khong_trong"),
          (dict(bong={O(8, 5): (101.0, 4, True), O(8, 6): (102.0, 4, False)}), "khong_co_loi"), (dict(xa_minh=frozenset({3})), "con_bong_dieu_khien"), (dict(bay={O(5, 6): "glue"}), "khong_co_loi"), (dict(tia={O(5, 6): 100.5}), "khong_co_loi")]
    xem("Đinh lướt: các ca phải từ chối (chặn lối, hàng cuối, tốc chậm, bom nổ lây quét ô chéo, Keo, tia đang cháy...)", all(t(**k).ly_do == v for k, v in ca), [(v, t(**k).ly_do) for k, v in ca if t(**k).ly_do != v])
    M_ = lambda c, r, h=None: [nen.Dich("m", c * 40 + 20.0, r * 40 + 20.0, 200.0, h)]
    xem("Đinh lướt: máy đang đứng / sắp vào ô phải chạy qua thì đổi bên; hai bên đều có máy thì thôi", t(dich=M_(6, 5)).h == 1 and t(dich=M_(6, 4, 2)).h == 1 and not t(dich=M_(6, 5) + M_(4, 5)).duoc, t(dich=M_(6, 5)).h, t(dich=M_(6, 4, 2)).h)
    g = choi(tt_(), 0, hong=True); xem("Đinh lướt: Đinh không lên thì bỏ, không Space", g[0] == "xit:dinh_khong_len" and g[2] is None, g)
    g = choi(tt_(), 0, chot=lambda t: False); xem("Đinh lướt: não không chốt thì không bấm gì", g[0] == "xit:qua_lau" and g[2] is None, g)
    g = choi(tt_(), 0, chot=lambda t: not 100.1 < t.now < 100.4); xem("Đinh lướt: bị hoãn giữa chừng rồi vẫn nổ đúng, không dính", g[0] == "an" and not g[1], g)


if __name__ == "__main__":
    loi = []
    def xem(ten, dung, *ct): print("ĐẠT " if dung else "SAI ", ten, *(() if dung else ct)); loi.append(ten) if not dung else None
    kiem(xem); sys.exit(bool(loi))
