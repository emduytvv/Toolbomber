"""nhin.py: nhận diện cho tool cặp (map Golem truy đuổi). Chỉ nhìn, không bấm.
  nhin.py debug ANH...   in vị trí mũi tên đỏ (nick mình) và khối đá trên từng ảnh (ảnh cửa sổ 800x632)
"""
import os, sys, cv2, numpy as np
D = os.path.dirname(os.path.abspath(__file__))
MT = cv2.imread(f"{D}/mau/mui_ten.png"); KD = cv2.imread(f"{D}/mau/khoi_da.png")
# mặt nạ mũi tên: chỉ lấy điểm đỏ / viền trắng, bỏ nền
_r = (MT[..., 2].astype(int) - MT[..., 1] > 70)
_w = (MT.min(2) > 200)
MT_MASK = np.repeat(((_r | _w) * 255).astype(np.uint8)[..., None], 3, 2)
BAN = (70, 590, 20, 620)  # vùng bàn trong cửa sổ: y0, y1, x0, x1


def o(x, y): return int((x - BAN[2]) // 40), int((y - BAN[0]) // 40)  # toạ độ màn -> ô (cột, hàng) trên màn


def mui_ten(a):
    """(x, y, điểm) chân nick mình (giữa ô dưới mũi tên) hoặc None"""
    v = a[BAN[0]:BAN[1], BAN[2]:BAN[3]]
    r = cv2.matchTemplate(v, MT, cv2.TM_CCORR_NORMED, mask=MT_MASK)
    _, s, _, p = cv2.minMaxLoc(r)
    if s < 0.93: return None
    x = BAN[2] + p[0] + MT.shape[1] // 2; y = BAN[0] + p[1] + MT.shape[0] // 2
    return x, y + 78, round(s, 3)  # giữa ô nhân vật đứng: dưới tâm mũi tên 78 px


def khoi_da(a):
    v = a[BAN[0]:BAN[1], BAN[2]:BAN[3]]
    r = cv2.matchTemplate(v, KD, cv2.TM_CCOEFF_NORMED)
    _, s, _, p = cv2.minMaxLoc(r)
    if s < 0.7: return None
    return BAN[2] + p[0] + KD.shape[1] // 2, BAN[0] + p[1] + KD.shape[0] // 2, round(s, 3)


if __name__ == "__main__":
    if sys.argv[1] == "debug":
        for f in sys.argv[2:]:
            a = cv2.imread(f)
            if a.shape[1] > 800: a = a[:, 800:1600]  # ảnh ghép CHU|PHU của k.py: lấy PHU
            m, k = mui_ten(a), khoi_da(a)
            print(os.path.basename(f), "mũi tên", m, m and o(m[0], m[1]), "| khối đá", k, k and o(k[0], k[1]))
