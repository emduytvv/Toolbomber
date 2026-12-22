"""kiem_lego.py: kiểm bóng skin LEGO của BLUEE (MxD) (16/12/2026; nhin_ban.bong_lego, công tắc BONG_LEGO / LEGO_N / LEGO_Q). Không chụp, không bấm.
    cd ~/SacNuocAutoClick && .venv/bin/python ~/BomberTool/train/kiem_tra/kiem_lego.py [mẫu thư mục, mặc định '20261216_04[345]*_bluee_tap_boss'] [bước khung, mặc định 1]
Mỗi dòng `dat_bong [c, r]` trong quyet_dinh.txt (BLUEE đặt bóng) = 1 quả: "trúng" nếu bong_lego thấy ô đó (lệch <= 2 ô) trong [t - 0,3 ; t + 3,8] s. Đoạn lego thấy >= 3 khung
mà không khớp quả nào = "lạ" (nhận nhầm / bóng thường / quả HLM36 xem từ nick kia). Trận tu6 04:33–05:00: 76/82 trúng (6 trượt: người / mũ che quả), 0 lạ. Quái / áo choàng Dark Hero
(20261215_112332_*): chỉ nhiễu 1 khung. Thoát mã 1 nếu trúng < 90 % hoặc có đoạn lạ."""
import sys, os, glob, re
K = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(K))
import cv2
from chung import hang_so  # noqa
from chung.hang_so import GHI
from nhan_dien.nhin_ban import bong_lego

mau = sys.argv[1] if len(sys.argv) > 1 else "20261216_04[345]*_bluee_tap_boss"
buoc = int(sys.argv[2]) if len(sys.argv) > 2 else 1
tong = hit = so_la = 0
for d in sorted(glob.glob(os.path.join(GHI, mau))):
    ev = []
    qd = os.path.join(d, "quyet_dinh.txt")
    if os.path.exists(qd):
        ev = [(float(m[1]), int(m[2]), int(m[3])) for l in open(qd) for m in [re.match(r"^(\d+\.\d+) dat_bong \[(\d+), (\d+)\]", l)] if m]
    fs = sorted(glob.glob(d + "/*.jpg") + glob.glob(d + "/*.png"), key=lambda x: os.path.basename(x)[:-4])[::buoc]
    cur, runs = {}, []
    for f in fs:
        try: t = float(os.path.basename(f)[:-4])
        except ValueError: continue
        a = cv2.imread(f)
        if a is None: continue
        for k in bong_lego(a):
            if k in cur and t - cur[k][1] < 0.8: cur[k][1] = t; cur[k][2] += 1
            else:
                if k in cur: runs.append((k, *cur[k]))
                cur[k] = [t, t, 1]
    runs += [(k, *v) for k, v in cur.items()]
    dung = set(); h = 0
    for et, ec, er in ev:
        m = [i for i, r in enumerate(runs) if abs(r[0][0] - ec) + abs(r[0][1] - er) <= 2 and et - 0.3 <= r[2] <= et + 3.8]
        if m: h += 1; dung |= set(m)
    la = [(r[0], round(r[1], 1), r[3]) for i, r in enumerate(runs) if i not in dung and r[3] >= 3]
    tong += len(ev); hit += h; so_la += len(la)
    print(f"{os.path.basename(d)}: quả {len(ev)} trúng {h}  đoạn lạ {la[:5]}")
print(f"TỔNG: quả {tong}  trúng {hit}  đoạn lạ {so_la}")
sys.exit(1 if (tong and hit < 0.9 * tong) or so_la else 0)
