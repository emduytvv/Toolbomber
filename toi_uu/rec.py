"""rec.py GIAY -> chụp cửa sổ game liên tục, lưu rec/<t>.jpg (t = time.time())"""
import sys, time, cv2, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from g import grab_raw
D = os.path.dirname(os.path.abspath(__file__)) + "/rec"
end = time.time() + float(sys.argv[1])
n = 0
while time.time() < end:
    t = time.time(); a = grab_raw()
    cv2.imwrite(f"{D}/{t:.3f}.jpg", a, [cv2.IMWRITE_JPEG_QUALITY, 80]); n += 1
    time.sleep(max(0, 0.03 - (time.time() - t)))
print(n, "khung")
