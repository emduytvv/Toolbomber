"""nhan_vat.py: KIỂM + CHỌN NHÂN VẬT ở phòng chờ trước mỗi trận (17/12/2026: HLM36 chơi nhầm Tia Chớp từ 16/12 00:53 vì tool
chưa bao giờ kiểm; LOI_HAY_GAP.md). Nhân vật ĐÚNG = **Siêu Lucy HOẶC Siêu Thiên Sứ** (người dùng 17/12, NGUOI_DUNG_CHOT mục 44: 2 nhân vật
cùng chỉ số; game 3.0.0). Đang là 1 trong 2 thì không bấm gì; nhân vật khác thì chọn Siêu Lucy nếu lưới có, không thì Siêu Thiên Sứ; không có
cả hai thì log lỗi, KHÔNG bắt đầu trận (không lùi về nhân vật khác). Đổi: env NHAN_VAT="ten1,ten2" (tên nào cũng đúng; thứ tự = ưu tiên khi chọn lại).

    .venv/bin/python ~/BomberTool/train/dieu_khien/nhan_vat.py debug ANH.png...   # chỉ nhìn ảnh (800x632 hoặc 1200x932): nhân vật đang chọn
    .venv/bin/python ~/BomberTool/train/dieu_khien/nhan_vat.py PID [NICK]        # BẤM THẬT: kiểm, sai thì chọn lại (không bắt đầu trận)

Cách nhận (cửa sổ 1200 thu về 800): BĂNG RÔN trên lưới nhân vật (vùng x 495-755, y 56-132) vẽ tên + ảnh nhân vật ĐANG CHỌN;
mẫu `mau/nv_<ten>_bang.png` (khớp đúng 1,00, nhân vật khác <= 0,1). Rê chuột lên một ô thì băng rôn hiện nhân vật của Ô ĐÓ (xem
trước), nên trước khi đọc phải dời con trỏ game ra chỗ trống (chuot.di). Tìm ô nhân vật: rê chuột lần lượt từng ô, đọc băng rôn
(không cần mẫu ô; ô khoá "X" thì băng rôn giữ nhân vật đang chọn). Lưới 4 cột x 3 hàng thấy được, cuộn bằng mũi tên phải
(lên (779, 153), xuống (779, 274)); nút chỉ ăn khi con trỏ đã rê lên nó trước (bấm thẳng không di thì game bỏ qua, đo 17/12).
Chi tiết: CHARACTERS.md mục "Chọn nhân vật trong phòng chờ", train/GHI_CHU.md mục "Kiểm nhân vật Siêu Lucy (17/12)".
"""
import sys, os, time, subprocess
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # gốc train/
import cv2
from chung import hang_so as hs   # thêm ../cap vào sys.path
from chung.khop_mau import doc_mau
import phong, chuot, cua_so

TEN_HIEN = {"sieu_thien_su": "Siêu Thiên Sứ", "sieu_lucy": "Siêu Lucy (Lucy Rô)",   # 2.9.9: người dùng báo Siêu Lucy đổi tên thành Lucy Rô (băng rôn phòng chờ vẫn ghi "Siêu Lucy")
             "lucy": "Lucy", "tia_chop": "Tia Chớp"}
MAU_BANG = {k: doc_mau(f"nv_{k}_bang") for k in TEN_HIEN}   # băng rôn (260x76, ảnh 1200 thu về 800); thiếu file thì None
MAU_BANG = {k: v for k, v in MAU_BANG.items() if v is not None}
VUNG_BANG = (46, 142, 485, 765)          # y0, y1, x0, x1: tìm băng rôn (mẫu cắt ở y 56, x 495; chừa ±10 px)
NGUONG = 0.9                             # đúng 1,00 / nhân vật khác <= 0,10 (17/12)
CHON_MAC_DINH = ("sieu_lucy", "sieu_thien_su")   # 17/12 (mục 44): cả 2 đều ĐÚNG; chọn lại thì tên đầu tiên CÓ trong lưới. Không lùi về tên ngoài danh sách
O_X, O_Y = (521, 593, 665, 737), (169, 216, 263)   # tâm 12 ô thấy được (800x632)
CUON_LEN, CUON_XUONG = (779, 153), (779, 274)
CHO_800 = (790, 40)                      # chỗ đỗ con trỏ ở cửa sổ 800 (cửa sổ 1200: cua_so.CHO_CHUOT, toạ độ thật)


def log(*a): hs.log("[nhân vật]", *a)


def nv_dang_chon(a):
    """(tên, điểm) nhân vật trên băng rôn của ảnh 800x632 (phòng chờ, con trỏ KHÔNG rê trên lưới); tên None nếu không mẫu nào >= NGUONG"""
    if a is None: return None, 0.0
    y0, y1, x0, x1 = VUNG_BANG; v = a[y0:y1, x0:x1]
    tot = (None, -1.0)
    for k, m in MAU_BANG.items():
        s = float(cv2.matchTemplate(v, m, cv2.TM_CCOEFF_NORMED).max()); phong.ghi(f"nv_{k}", s)
        if s > tot[1]: tot = (k, s)
    return (tot[0] if tot[1] >= NGUONG else None), tot[1]


def dang_chon_sieu_lucy(a): return nv_dang_chon(a)[0] == "sieu_lucy"
def dang_chon_sieu_thien_su(a): return nv_dang_chon(a)[0] == "sieu_thien_su"
def dang_chon_dung(a): return nv_dang_chon(a)[0] in uu_tien()


def uu_tien():
    v = os.environ.get("NHAN_VAT", "").strip()
    return tuple(x.strip() for x in v.split(",") if x.strip()) if v else CHON_MAC_DINH


def _di(t, x, y):
    """rê con trỏ game tới (x, y) đo ở 800 (không bấm)"""
    chuot.di(t.cmd, x, y, lon=t.lon)


def _doi_ra(t):
    """dời con trỏ game khỏi lưới (băng rôn quay về nhân vật đang chọn)"""
    if t.lon: chuot.di(t.cmd, *cua_so.CHO_CHUOT)
    else: chuot.di(t.cmd, *CHO_800)


def nhin(t, cho=0.35):
    """dời con trỏ ra rồi chụp: (ảnh, tên đang chọn)"""
    if t.co_di: _doi_ra(t); time.sleep(cho)
    a = t.chup(); return a, nv_dang_chon(a)[0]


def _bam_rê(t, x, y):
    """rê lên nút rồi mới bấm (nút cuộn / ô lưới bỏ qua cú bấm khi con trỏ chưa rê lên trước, đo 17/12)"""
    if t.co_di: _di(t, x, y); time.sleep(0.2)
    t.bam(x, y)   # Tab.bam: cửa sổ 1200 + có "di" thì dời con trỏ ra sau cú bấm


def _luoi(a): return a[140:290, 485:770].astype(int)


def _cuon(t, xy, toi_da=6):
    """bấm mũi tên cuộn tới khi lưới không đổi nữa (hết đường cuộn)"""
    cu = _luoi(t.chup())
    for _ in range(toi_da):
        _bam_rê(t, *xy); time.sleep(0.35)
        moi = _luoi(t.chup())
        if abs(moi - cu).mean() < 2: return
        cu = moi


def quet(t, can, dang):
    """rê chuột qua các ô thấy được (từ dưới lên), đọc băng rôn. Trả {tên: (x, y)} cho các tên trong `can` (bỏ tên = nhân vật đang chọn:
    ô khoá cũng hiện tên đó)."""
    thay = {}
    for y in reversed(O_Y):
        for x in O_X:
            _di(t, x, y); time.sleep(0.4)
            k = nv_dang_chon(t.chup())[0]
            if k in can and k != dang and k not in thay: thay[k] = (x, y)
            if can and k == can[0] and k != dang: return thay   # thấy ô ưu tiên số 1: thôi quét
    return thay


def chon(t, nick="", lan=2):
    """Ở phòng chờ: bảo đảm nhân vật là 1 tên trong uu_tien() (đúng rồi thì không bấm); sai thì chọn tên đầu tiên CÓ trong lưới. True nếu xong.
    Hỏng thì log lý do + lưu ảnh, trả False (nơi gọi KHÔNG bắt đầu trận). Nhớ tên không có trong lưới (t._nv_khong_co) để trận sau khỏi quét."""
    ds = uu_tien()
    if not t.trong_phong(): log(f"[{nick}] không ở phòng chờ: không kiểm được nhân vật"); return False
    khong_co = getattr(t, "_nv_khong_co", set())
    muc = [k for k in ds if k not in khong_co]
    if not muc: log(f"[{nick}] không còn nhân vật nào trong {ds} có trong lưới"); return False
    a, dang = nhin(t)
    if dang in ds: return True   # tên nào trong danh sách cũng đúng: không bấm gì
    if not t.co_di:
        log(f"[{nick}] nhân vật đang chọn {TEN_HIEN.get(dang, dang)}, cần {TEN_HIEN.get(muc[0])}: dylib không có lệnh 'di' (không rê chuột được) -> "
            f"không tìm được ô, ảnh {t.luu('nhan_vat')}"); return False
    log(f"[{nick}] nhân vật đang chọn: {TEN_HIEN.get(dang, dang or 'KHÔNG RÕ')}, cần {TEN_HIEN.get(muc[0])} -> tìm trong lưới")
    for i in range(lan):
        thay = {}   # tên -> (mũi tên cuộn đã bấm trước khi thấy, x, y)
        _cuon(t, CUON_XUONG)   # quét phía dưới trước (thấy hàng 2-4; Siêu Thiên Sứ ở hàng 2 cột 4, Lucy / Siêu Lucy hàng cuối)
        for k, xy in quet(t, muc, dang).items(): thay[k] = (CUON_XUONG,) + xy
        if muc[0] not in thay:
            _cuon(t, CUON_LEN)
            for k, xy in quet(t, muc, dang).items(): thay.setdefault(k, (CUON_LEN,) + xy)
        cai = next((k for k in muc if k in thay or k == dang), None)
        if i == 0 and cai is not None:   # lưới đọc được: tên đứng trước `cai` mà không thấy = nick không có nhân vật đó
            for k in muc:
                if k == cai: break
                khong_co.add(k); log(f"[{nick}] lưới KHÔNG có {TEN_HIEN.get(k, k)} -> dùng {TEN_HIEN.get(cai, cai)} (đổi: env NHAN_VAT)")
            t._nv_khong_co = khong_co
        if cai is None:
            log(f"[{nick}] quét lưới lần {i + 1}: không thấy ô nào của {[TEN_HIEN.get(k, k) for k in muc]}"); _doi_ra(t); continue
        if cai == dang: _doi_ra(t); return True
        cuon, x, y = thay[cai]
        if cuon != CUON_LEN: _cuon(t, cuon)   # quét xong đang ở trên cùng: cuộn lại về chỗ đã thấy ô
        _bam_rê(t, x, y)
        a, moi = nhin(t, 0.5)
        if moi == cai: log(f"[{nick}] đã chọn {TEN_HIEN.get(cai, cai)} (ô {x},{y})"); return True
        log(f"[{nick}] bấm ô ({x},{y}) mà nhân vật vẫn là {TEN_HIEN.get(moi, moi or 'KHÔNG RÕ')} (lần {i + 1}) -> thử lại")
    log(f"[{nick}] chưa chọn được nhân vật đúng sau {lan} lần, ảnh {t.luu('nhan_vat')} -> KHÔNG bắt đầu trận")
    return False


def ten_nick(pid):
    """nick theo AUTOCLICK_FILE của tiến trình game (mo_game.sh: command.txt = hlm36, command2.txt = bluee), như chay.py"""
    try:
        o = subprocess.run(["ps", "eww", "-o", "command=", "-p", str(pid)], capture_output=True, text=True).stdout
        if "AUTOCLICK_FILE=" in o:
            f = o.split("AUTOCLICK_FILE=")[1].split(" ")[0]
            return "bluee" if f.endswith("command2.txt") else "hlm36" if f.endswith("command.txt") else str(pid)
    except Exception: pass
    return str(pid)


def chon_sieu_lucy(t, nick=""):
    """giữ tên cũ: chọn nhân vật theo uu_tien() (từ 17/12: Siêu Lucy hoặc Siêu Thiên Sứ); True nếu xong"""
    return chon(t, nick)
chon_sieu_thien_su = chon_sieu_lucy


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a: print(__doc__); sys.exit(2)
    if a[0] == "debug":
        for f in a[1:]:
            x, _ = cua_so.sang_800(cv2.imread(f))
            k, s = nv_dang_chon(x)
            print(os.path.basename(f), "| nhân vật:", TEN_HIEN.get(k, k), f"({s:.2f})", "| đúng (" + " / ".join(TEN_HIEN.get(x, x) for x in uu_tien()) + "):", k in uu_tien())
        sys.exit(0)
    pid = int(a[0]); nick = a[1] if len(a) > 1 else ten_nick(pid)
    t = phong.Tab(pid, nick)
    ok = chon(t, nick)
    a2, k = nhin(t)
    f = t.luu("nhan_vat_xong")
    print("XONG" if ok else "HỎNG", "| nhân vật:", TEN_HIEN.get(k, k), "| ảnh", f)
