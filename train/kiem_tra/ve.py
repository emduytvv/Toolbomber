"""ve.py: vẽ lưới ô (cột, hàng) + kết quả nhận diện hiện tại lên ảnh kiểm tra -> kiem_tra/ve/ (để soát / ghi đáp án tay).
Xanh lá = mình, vàng = bóng, xanh lơ = nước, tím = máy (tên đỏ). Có đáp án (nhan.json) thì vẽ thêm đáp án viền trắng."""
import sys, os, glob, json
K = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(K))   # gốc train/
import cv2
from chung import hang_so  # noqa: thêm ../cap vào sys.path
from nhan_dien.nhin_ban import toi_o, toi_o_mu, bong_va_nuoc, ke_dich

def ve(p, nhan=None):
    a = cv2.imread(p); b = a.copy()
    for c in range(16): cv2.line(b, (20 + 40 * c, 70), (20 + 40 * c, 590), (90, 90, 90), 1)
    for r in range(14): cv2.line(b, (20, 70 + 40 * r), (620, 70 + 40 * r), (90, 90, 90), 1)
    for c in range(15): cv2.putText(b, str(c), (32 + 40 * c, 66), 0, 0.4, (255, 255, 255), 1)
    for r in range(13): cv2.putText(b, str(r), (2, 95 + 40 * r), 0, 0.4, (255, 255, 255), 1)
    pp = toi_o(a) or toi_o_mu(a)
    toi = (int(pp[0]), int(pp[1])) if pp else None
    bong, nuoc = bong_va_nuoc(a, toi, p=pp)
    for c, r in nuoc: cv2.rectangle(b, (22 + 40 * c, 72 + 40 * r), (58 + 40 * c, 108 + 40 * r), (255, 255, 0), 1)
    for c, r in bong: cv2.rectangle(b, (24 + 40 * c, 74 + 40 * r), (56 + 40 * c, 106 + 40 * r), (0, 255, 255), 2)
    for c, r in ke_dich(a, pp): cv2.drawMarker(b, (40 + 40 * c, 90 + 40 * r), (255, 0, 255), cv2.MARKER_TILTED_CROSS, 18, 2)
    if pp: cv2.circle(b, (int(20 + 40 * pp[0]), int(70 + 40 * pp[1])), 7, (0, 255, 0), 2)
    return b

if __name__ == "__main__":
    os.makedirs(os.path.join(K, "ve"), exist_ok=True)
    for p in sorted(glob.glob(os.path.join(K, "anh", "*.jpg"))):
        cv2.imwrite(os.path.join(K, "ve", os.path.basename(p)), ve(p), [cv2.IMWRITE_JPEG_QUALITY, 85])
