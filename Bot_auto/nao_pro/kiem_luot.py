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


def choi(tt, h, tre_no=0.065, tre_phim=1, tre_dinh=0.085, dt=0.0083, hong=False, chot=lambda t: True):
    """-> (kết quả, dính?, ô bom, lệch lúc bấm, giây cả đòn)"""
    m = don_no.Dinh(); m.mo_luot(tt, h); ph = deque([None] * tre_phim); viec = []; no = None; dinh = False; o_bom = None; bam = None; t0 = tt.now; P = m.o; kq = None
    while m.dang and tt.now - t0 < 3:
        l = m.nhip(tt, chot(tt)); kq = l.xong or kq
        if l.bam == "pin": viec.append((tt.now + tre_dinh, "pin", int((tt.y + 4) // 40) * 15 + int(tt.x // 40)))
        if l.space: bam = (tt.x - P % 15 * 40 - 20, tt.y - P // 15 * 40 - 20); o_bom = int((tt.y + 4) // 40) * 15 + int((tt.x + (1 if h == 0 else -1) * tt.v * TRE_BOM) // 40); viec.append((tt.now + tre_no, "no", o_bom))      # bom rơi theo chỗ đứng ~16 ms SAU khi bấm (224349 giây 23,35: bấm cách ranh 3,4 px ở tốc 6, bom rơi sang ô bên)
        ph.append(l.h if not l.xong else None); h1 = ph.popleft(); tt.now += dt; tt.h = l.h
        if h1 is not None:
            x, y = tt.x + VEC[h1][0] * tt.v * dt, tt.y + VEC[h1][1] * tt.v * dt
            if tt.luoi[o_cua(x + VEC[h1][0] * 19, y + VEC[h1][1] * 19)] == "0" or tt.luoi[o_cua(x, y)] == "0" and (x - tt.x) * (tt.x // 40 * 40 + 20 - tt.x) + (y - tt.y) * (tt.y // 40 * 40 + 20 - tt.y) > 0: tt.x, tt.y = x, y
        for v in [v for v in viec if v[0] <= tt.now]:
            viec.remove(v)
            if v[1] == "pin" and not hong: tt.bay[v[2]] = "pin"; tt.tui["pin"] -= 1
            elif v[1] == "no" and tt.bay.pop(v[2], None): no = tt.now; tia = [o_(i) for i, _ in nen.canh(tt.luoi, v[2], tt.suc)]
        if no and trung_nhieu(tt.x, tt.y, tia, so): dinh = True
    return kq, dinh, o_bom, bam and tuple(round(z, 1) for z in bam), round(tt.now - t0, 2)


def kiem(xem):
    dem = Counter(); sai = []; lau = []
    for toc in (5, 6, 7, 8, 9, 10):
        for h in (0, 1):
            for dx, dy in ((0, 0), (8, 0), (-12, 0), (0, -12), (0, 9), (14, 0)):
                for tre_phim in (0, 1, 2):
                    for tre_no, dt in ((0.039, 0.0083), (0.065, 0.0083), (0.12, 0.0083), (0.065, 0.0167), (0.045, 0.0125)):
                        if dt > 0.01 and tre_phim > 1 or dt > 0.015 and toc > 8: continue      # game vẽ 8,3 ms / khung; nhịp đứt 16,7 ms ở tốc 9-10 thì mỗi nhịp 5,6 px, thường là bỏ đòn chứ không dính
                        tt = tt_(dx=dx, dy=dy, v=33.3 * toc); P = tt.o; kq, dinh, o_bom, bam, lau_ = choi(tt, h, tre_no, tre_phim, dt=dt); dung = kq == "an" and not dinh and o_bom == P; dem[dung] += 1; lau.append(lau_)
                        if not dung: sai.append((toc, h, dx, dy, tre_phim, tre_no, dt, kq, dinh, bam))
    xem(f"Đinh lướt: {dem[True]} / {sum(dem.values())} lượt nổ đúng ô, không dính, không khiên (tốc 5-10, 2 hướng, trễ phím 0-2 nhịp, nhịp 8-17 ms, nổ sau 0,039-0,12 s)", not sai, len(sai), sai[:6]); lau.sort(); print(f"   cả đòn trung vị {lau[len(lau) // 2]} s, lâu nhất {lau[-1]} s")
    D_ = don_no.Dinh(); t = lambda **k: D_.xet_luot(tt_(**k)); O = lambda c, r: r * 15 + c
    def luoi(*o): l = list(RONG); [l.__setitem__(O(*z), "1") for z in o]; return "".join(l)
    xem("Đinh lướt: bàn trống thì được, không cần khiên, chạy theo hướng đang đi", t().duoc and t().kieu == "L" and t(h=1).h == 1 and t(h=0).h == 0, t())
    xem("Đinh lướt: một bên bị chặn thì sang bên kia", t(luoi=luoi((6, 5))).h == 1 and t(luoi=luoi((6, 6))).h == 1 and t(luoi=luoi((4, 6))).h == 0)
    ca = [(dict(luoi=luoi((5, 6))), "khong_co_loi"), (dict(luoi=luoi((4, 5), (6, 6))), "khong_co_loi"), (dict(r=12), "khong_co_loi"), (dict(v=130.0), "toc_thap"), (dict(tui={"pin": 0}), "het_dinh"), (dict(suat=0), "het_suat"), (dict(bong={O(5, 5): (102.0, 4, True)}), "o_khong_trong"),
          (dict(bong={O(8, 5): (101.0, 4, True), O(8, 6): (102.0, 4, False)}), "khong_co_loi"), (dict(xa_minh=frozenset({3})), "con_bong_dieu_khien"), (dict(bay={O(5, 6): "glue"}), "khong_co_loi"), (dict(tia={O(5, 6): 100.5}), "khong_co_loi")]
    xem("Đinh lướt: các ca phải từ chối (chặn lối, hàng cuối, tốc chậm, bom nổ lây quét ô chéo, Keo, tia đang cháy...)", all(t(**k).ly_do == v for k, v in ca), [(v, t(**k).ly_do) for k, v in ca if t(**k).ly_do != v])
    g = choi(tt_(), 0, hong=True); xem("Đinh lướt: Đinh không lên thì bỏ, không Space", g[0] == "xit:dinh_khong_len" and g[2] is None, g)
    g = choi(tt_(), 0, chot=lambda t: False); xem("Đinh lướt: não không chốt thì không bấm gì", g[0] == "xit:qua_lau" and g[2] is None, g)
    g = choi(tt_(), 0, chot=lambda t: not 100.1 < t.now < 100.4); xem("Đinh lướt: bị hoãn giữa chừng rồi vẫn nổ đúng, không dính", g[0] == "an" and not g[1], g)


if __name__ == "__main__":
    loi = []
    def xem(ten, dung, *ct): print("ĐẠT " if dung else "SAI ", ten, *(() if dung else ct)); loi.append(ten) if not dung else None
    kiem(xem); sys.exit(bool(loi))
