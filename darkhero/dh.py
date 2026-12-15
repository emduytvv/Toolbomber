"""dh.py: lệnh chạy tool Dark Hero / tập né. Ghi chú: GHI_CHU.md. Code tách (15/12/2026 chiều):
    hang_so.py (phím, bàn, số đo game) · nhin_ban.py (NHÌN) · nguy_hiem.py (đồng hồ nổ, vùng nổ, tìm chỗ an toàn)
    nao.py (CHỌN VIỆC mỗi khung, thuần) · tran.py (ĐIỀU KHIỂN + ghi hình 1 trận) · tim.py (vòng tìm phòng / tập)
    phat_lai.py (chạy lại não trên ảnh đã ghi) · cham_diem.py (chấm điểm trận) · kiem_tra/kiem.py (bộ ảnh có đáp án)

    .venv/bin/python darkhero/dh.py PID TEN [--mot]       # 1 nick phòng riêng tìm Dark Hero
    .venv/bin/python darkhero/dh.py cap PHU_PID CHINH_PID [--mot]  # 2 nick chung phòng Đại chiến (phụ = chủ, F5)
    .venv/bin/python darkhero/dh.py tap PHU_PID CHINH_PID [--mot]  # tập né với máy (phòng Đấu trường dựng sẵn)
    .venv/bin/python darkhero/dh.py debug ANH...          # đọc ảnh 800x632 (không bấm)

Ô vật phẩm (bộ "darkhero", treo/xep_do.py): 1 Radar, 2 Khiên Plus, 3 Khiên, 4 Kim (thường; Kim Plus KHÔNG dùng được),
5 Đinh, 6 Bóng điều khiển, 7 Khiên đội, 8 Nhân sâm; Khiên tự động + Khiên tự động đôi ở ô góc.
Log: darkhero/log/chay_YYYYMMDD.txt; hình trận: darkhero/ghi/<giờ>_<TEN>/ (jpg ~7 khung/s + quyet_dinh.txt).
"""
import sys, os, signal
import cv2
import hang_so   # noqa: thêm ../cap vào sys.path
from nhin_ban import toi_o, hop, bong_va_nuoc, co_dark_hero, dark_hero
from nguy_hiem import Ban

TEN_PID = {17848: "bluee", 63626: "hlm36"}   # PID đổi khi mở lại game


def debug(files):
    import cap
    for f in files:
        a = cv2.imread(f)
        p = toi_o(a); h = hop(a); b, nu = bong_va_nuoc(a)
        ban = Ban(); ban.hop = h; ban.cap_nhat(b, 0.0)
        toi = (int(p[0]), int(p[1])) if p else None
        print(os.path.basename(f), "| DH bảng:", co_dark_hero(a), "| golem:", cap.la_golem(a), "| mình:", p and (round(p[0], 2), round(p[1], 2)),
              "| DH ô:", dark_hero(a), "| hộp:", len(h), "| bóng:", b, "| ô nước:", len(nu),
              "| đường:", toi and ban.tim_cho(toi, 0.0, dark_hero(a), nu))


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a: print(__doc__); sys.exit(2)
    if a[0] == "debug": debug(a[1:]); sys.exit(0)
    import tim
    signal.signal(signal.SIGTERM, lambda *_: sys.exit(0))
    if a[0] == "cap": tim.chay_cap(int(a[1]), int(a[2]), mot="--mot" in a); sys.exit(0)
    if a[0] == "tap":
        p1, p2 = int(a[1]), int(a[2])
        tim.chay_tap(p1, p2, TEN_PID.get(p1, str(p1)), TEN_PID.get(p2, str(p2)), so_tran=1 if "--mot" in a else 0); sys.exit(0)
    tim.chay(int(a[0]), a[1] if len(a) > 1 else str(a[0]), mot="--mot" in a)
