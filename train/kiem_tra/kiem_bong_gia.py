"""kiem_bong_gia.py (17/12/2026): kiểm BONG_GIA (nao/nguy_hiem.py Ban.cap_nhat): "bóng" đứng liền > BONG_GIA_S s ở cùng ô = bóng điều khiển
(không tự nổ): vật cản, KHÔNG vào đồng hồ nổ. Không cần game, không bấm.   ~/SacNuocAutoClick/.venv/bin/python train/kiem_tra/kiem_bong_gia.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ["BONG_GIA"] = "1"
from nao.nguy_hiem import Ban
from chung import hang_so as H
ok = True
def kt(c, msg):
    global ok; ok &= bool(c); print(("  ĐẠT  " if c else "  HỎNG ") + msg)
def chay(khung, dt=0.15):
    b = Ban(); b.tam = 3; b.tam_dong = False; t = 0.0; ra = []
    for ds in khung:
        b.cap_nhat(list(ds), t); b.gio_no(t); ra.append((t, set(b.thay), set(b.dk_dung), dict(b.te_cuoi) if b.te_cuoi else {})); t += dt
    return b, ra
n = int(10.0 / 0.15)
b, ra = chay([[(10, 8)]] * n)
kt((10, 8) in ra[-1][2] and (10, 8) not in ra[-1][1], "bóng đứng 10 s: dk_dung, không còn trong thay")
kt(not b.di_duoc((10, 8)), "ô bóng điều khiển vẫn là vật cản (di_duoc False)")
t_dk = next(t for t, _, dk, _ in ra if (10, 8) in dk)
kt(H.BONG_GIA_S < t_dk < H.BONG_GIA_S + 1.0, f"nhận là bóng điều khiển lúc {t_dk:.1f} s (> BONG_GIA_S {H.BONG_GIA_S})")
b, ra = chay([[(5, 5)]] * int(4.5 / 0.15) + [[]] * 10 + [[(5, 5)]] * int(4.5 / 0.15))
kt(all(not dk for _, _, dk, _ in ra), "bóng thật 4,5 s (hai lần cách 1,5 s): không bị nhận nhầm")
b, ra = chay([[(5, 5)]] * int(7.0 / 0.15))
kt(all(not dk for _, _, dk, _ in ra), "bóng 7 s liền (chậm hơn thường nhưng < BONG_GIA_S): vẫn là bóng hẹn giờ")
b, ra = chay([[(10, 8)]] * n + [[]] * 10 + [[(10, 8)]] * 3)
kt(not ra[-1][2], "bóng điều khiển nổ / mất khỏi ô rồi hiện lại: bắt đầu đếm lại, chưa nhận")
print("KẾT QUẢ:", "TẤT CẢ ĐẠT" if ok else "CÓ HỎNG"); sys.exit(0 if ok else 1)
