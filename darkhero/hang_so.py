"""hang_so.py: hằng số dùng chung (phím, bàn, thời gian game) + log. Số đo game: xem CO_CHE.md (đo 15/12/2026)."""
import os, sys, time

D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, "..", "cap"))
MAU = os.path.join(D, "mau")

LEN, XUONG, TRAI, PHAI, SPACE, F5 = 126, 125, 123, 124, 49, 96
RADAR, KHIEN_PLUS, KHIEN, KIM, DINH, BONG_DK, KHIEN_DOI, SAM = 83, 84, 85, 86, 87, 88, 89, 91  # số phụ 1–8
HUONG = {(0, -1): LEN, (0, 1): XUONG, (-1, 0): TRAI, (1, 0): PHAI}
COT, HANG = 15, 13
# tường cố định map Dark Hero (đo 15/12/2026 trên ảnh Mac 800x632): đá xám 4 góc + chân bia mộ (chặn tia nước)
TUONG_CHAN = {(1, 1), (13, 1), (1, 11), (13, 11), (6, 4), (8, 4), (5, 5), (9, 5), (5, 7), (9, 7), (6, 8), (8, 8)}
# nửa trên bia mộ cao: chưa chắc đi được không -> không đi vào, nhưng KHÔNG coi là chặn nước (an toàn hơn)
TUONG_DI = TUONG_CHAN | {(6, 3), (8, 3), (6, 7), (8, 7)}
NO_SAU = float(os.environ.get("NO_SAU", "2.85"))    # bóng nổ 3 s sau khi đặt (người dùng); tool thấy trễ ~0,1 s
NUOC_LAU = 0.7                                       # tia nước còn trên ô bao lâu sau khi nổ
BUOC = float(os.environ.get("BUOC", "0.5"))         # thời gian đi 1 ô (s): đo từ ảnh ghi 15/12 trung vị 1,6 ô/s, 80% ≤ 2 ô/s (cũ đoán 0,24 – quá nhanh)
TAM = int(os.environ.get("TAM", "15"))              # tầm nước giả định (Dark Hero ~ cả hàng)
GHI_MOI = 0.14

LOG = None
def log(*a):
    s = time.strftime("%H:%M:%S ") + " ".join(str(x) for x in a)
    print(s, flush=True)
    if LOG: LOG.write(s + "\n"); LOG.flush()
