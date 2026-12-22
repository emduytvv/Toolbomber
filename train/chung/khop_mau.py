"""khop_mau.py: đọc mẫu ảnh (mau/*.png) và so mẫu (cv2.matchTemplate TM_CCOEFF_NORMED) dùng chung cho nhin / dieu_khien.
Kết quả giống hệt các đoạn cv2 viết tay trước đây (dời 15/12/2026, chỉ gom chỗ)."""
import os
import cv2
from chung.hang_so import MAU


def doc_mau(ten):
    """mau/<ten>.png dạng BGR, None nếu chưa có file (nơi gọi tự kiểm None)"""
    return cv2.imread(os.path.join(MAU, ten + ".png"))


def diem_khop(vung, mau, mask=None):
    """điểm khớp lớn nhất của mẫu trong vùng ảnh (0..1); mask (nếu có) cùng cỡ mẫu"""
    if mask is None: return float(cv2.matchTemplate(vung, mau, cv2.TM_CCOEFF_NORMED).max())
    return float(cv2.matchTemplate(vung, mau, cv2.TM_CCOEFF_NORMED, mask=mask).max())
