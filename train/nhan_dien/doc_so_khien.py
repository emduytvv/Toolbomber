"""doc_so_khien.py: đọc SỐ LƯỢNG xN ở ô 5 (Khiên tự động, mỗi trận mang tối đa 2) và ô 6 (Khiên tự động đôi, tối đa 1)
trên thanh vật phẩm (kiểu xếp `tap_ne`, TUI_DO.md, 16/12/2026). Số giảm giữa 2 khung = khiên tự bật = vừa ăn dame.
Hàm THUẦN (nhận ảnh 800x632, không bấm, không trạng thái); dùng lại `nhin_hud.so_o` (mẫu chữ số so_0,1,2,3,5: đủ 0–2).
CHƯA móc vào nao/. Luật: mỗi khiên chỉ kích hoạt 1 lần/trận (xem TheoDoiKhien). Thử trên ảnh tĩnh:  .venv/bin/python nhan_dien/doc_so_khien.py ANH [o1,o2,...]   (mặc định ô 5,6)
In số đọc từng ô + lưu ảnh phóng to vùng thanh vật phẩm cạnh ANH (<ANH>_thanh.png) để xem chữ "xN" / nhãn AUTO có đè nhau không."""
import os, sys
import cv2, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from nhan_dien import nhin_hud as H

TOI_DA = {5: 2, 6: 1}   # số khiên mang vào trận (ITEMS.md): ô 5 Khiên tự động x2, ô 6 Khiên tự động đôi x1


def doc_so(a, i):
    """số xN của ô i hoặc None (không đọc được / số ngoài khoảng 0..TOI_DA: coi là đọc sai)."""
    if a is None or a.shape[:2] != (632, 800): return None
    v = H.so_o(a, i)
    return v if v is not None and 0 <= v <= TOI_DA.get(i, 9) else None


def doc_khien_auto(a):
    """(so_o5, so_o6): số Khiên tự động / Khiên tự động đôi còn lại, None nếu khung này không đọc được."""
    return doc_so(a, 5), doc_so(a, 6)


def vua_an_dame(truoc, nay):
    """truoc / nay = (so5, so6) của 2 khung (đã lọc nhiễu: dùng khi cả 2 khung đọc được). True nếu số giảm ở ô nào đó."""
    return any(t is not None and n is not None and n < t for t, n in zip(truoc, nay))


class TheoDoiKhien:
    """(đề xuất, CHƯA móc vào nao/; công tắc đề nghị NAO_SO_KHIEN=1, mặc định TẮT) theo dõi số khiên qua các khung.
    LUẬT GAME (người dùng chốt 16/12/2026): mỗi khiên tự động chỉ kích hoạt ĐƯỢC 1 LẦN mỗi trận. Ô 5 mang 2 khiên (x2) = tối đa 2 lần hứng, ô 6 mang 1 (x1) = 1 lần;
    số tụt 1 nấc = 1 khiên đã kích hoạt (ô về x0 thì xám, hết). Nên ô nào cũng chỉ báo tối đa (số mang vào) lần, khi ô về 0 thì ô đó KHÔNG báo được nữa.
    => số khiên chỉ bắt được lần trúng ĐẦU và lần 2 (ô 5), lần 3 (ô 6) cũng được nếu ô 6 từng kích hoạt (đo 20 lượt: CHƯA lần nào; ô 6 vẫn x1 tới hết trận kể cả sau khi ô 5 hết và bị nhốt);
    từ lúc `het` = True thì mọi lần trúng sau đó số khiên không báo (dùng bb / vòng bọt như cũ).
    `cap_nhat(a)` nhận ảnh 800x632 mỗi khung, trả None hoặc {"o": 5|6, "tu": x, "den": y, "dung": x-y, "con": tổng khiên còn lại, "het": True nếu cả 2 ô về 0, "het5": ô 5 về 0}
    khi một ô GIẢM và giá trị mới đọc được liên tiếp `XAC_NHAN` khung (lọc nhiễu / ảnh chuyển cảnh). Số tăng chỉ cập nhật mốc. 'dung' = 2 khi 2→0 trong 1 khung (2 khiên kích hoạt
    cách nhau < ~0,3 s, hoặc 1 đòn tiêu cả 2: ảnh ghi ~4 khung / s chưa phân biệt). Chi phí ~0,08 ms/khung. Đo 16/12/2026: GHI_CHU.md mục "Quét món rơi + đọc số HUD"."""
    XAC_NHAN = 2

    def __init__(self):
        self.mo = [None, None]    # mốc đã xác nhận (so5, so6)
        self.cho = [None, None]   # giá trị đang chờ xác nhận
        self.dem = [0, 0]

    @property
    def het(self):
        """True khi mọi khiên đã đọc được đều về 0 (từ đây số khiên không báo thêm lần trúng nào)."""
        m = [x for x in self.mo if x is not None]
        return bool(m) and all(x == 0 for x in m)

    def cap_nhat(self, a):
        v = doc_khien_auto(a); ev = None
        for k in (0, 1):
            x = v[k]
            if x is None: continue
            if self.mo[k] is None: self.mo[k] = x; continue
            if self.mo[k] == 0: continue   # ô đã hết: khoá, không báo nữa (mỗi khiên chỉ kích hoạt 1 lần)
            if x == self.mo[k]: self.cho[k] = None; self.dem[k] = 0; continue
            if x == self.cho[k]: self.dem[k] += 1
            else: self.cho[k] = x; self.dem[k] = 1
            if self.dem[k] >= self.XAC_NHAN:
                if x < self.mo[k]:
                    ev = {"o": 5 + k, "tu": self.mo[k], "den": x, "dung": self.mo[k] - x}
                self.mo[k] = x; self.cho[k] = None; self.dem[k] = 0
        if ev: ev["con"] = sum(m for m in self.mo if m is not None); ev["het"] = self.het; ev["het5"] = self.mo[0] == 0
        return ev


def debug(f, o=(5, 6)):
    a = cv2.imread(f)
    print(f, "kích thước", None if a is None else a.shape)
    if a is None: return
    for i in o: print(f"  ô {i}: số={H.so_o(a, i)} (đọc hợp lệ={doc_so(a, i)}) còn món={H.con_o(a, i)}")
    v = a[585:632, 230:490]
    cv2.imwrite(os.path.splitext(f)[0] + "_thanh.png", cv2.resize(v, None, fx=4, fy=4, interpolation=cv2.INTER_NEAREST))


if __name__ == "__main__":
    if len(sys.argv) < 2: print(__doc__); sys.exit(2)
    debug(sys.argv[1], tuple(int(x) for x in sys.argv[2].split(",")) if len(sys.argv) > 2 else (5, 6))
