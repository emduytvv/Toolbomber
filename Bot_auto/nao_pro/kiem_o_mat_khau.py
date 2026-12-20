"""Thử ngoại tuyến phép đo ô nhập bằng ảnh chụp ngày 20/12/2026."""
from pathlib import Path

import cv2

from phong_khoa import NGUONG_SO, muc_o_nhap


def kiem():
    mau = Path(__file__).parent / "mau" / "tao_phong_4_sao.png"
    sau = cv2.imread(str(mau))
    if sau is None:
        raise FileNotFoundError(mau)

    # Mỗi dấu chiếm 5 px từ x=505. Lấy nền bên phải và con trỏ thật ở x=526.
    trong = sau.copy()
    trong[447:466, 499:561] = sau[447:466, 580:581]

    def dung(n, nhay):
        a = trong.copy()
        x = 505 + 5 * n
        a[447:466, 505:x] = sau[447:466, 505:x]
        if nhay:
            a[447:466, x+1:x+3] = sau[447:466, 526:528]
        return a

    print(f"Ngưỡng tăng >= {NGUONG_SO} điểm tối")
    for n in range(5):
        for nhay in (False, True):
            anh = sau if n == 4 and nhay else dung(n, nhay)
            k1 = muc_o_nhap(anh)
            for truoc in (trong, dung(0, True)):
                k0 = muc_o_nhap(truoc)
                assert (k0, k1) == (0, 11 * n), (n, nhay, k0, k1)
                assert (k1 - k0 >= NGUONG_SO) == (n == 4)
            print(f"{n} dấu *, con trỏ {'hiện' if nhay else 'tắt'}: {k0} → {k1}, "
                  f"{'CÓ' if k1 - k0 >= NGUONG_SO else 'CHƯA'}")


if __name__ == "__main__":
    kiem()
