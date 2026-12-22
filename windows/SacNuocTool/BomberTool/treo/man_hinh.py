"""Đưa game về màn quen (sảnh / phòng chờ) từ màn lạ, dùng lúc bật tool (BOT 2000, chuẩn bị BOT 800).

    .venv/bin/python treo/man_hinh.py PID          # về màn quen, in màn cuối
    .venv/bin/python treo/man_hinh.py debug ANH.png  # nhận màn trên ảnh 800x632 hoặc 1200x932 (không bấm)

Người dùng 15/12/2026: "start ở chỗ lạ 1 xíu là tool bị đứng" (vd bật lúc đang trong trận, cú ĐỒNG Ý bị nuốt). Mỗi
vòng: nhận màn -> bấm nút thoát của màn đó -> nhìn lại. Màn không nhận ra: lưu ảnh, chờ 3 s (có thể đang chuyển màn)
rồi bấm "←" (116, 615). Thứ tự kiểm: bảng nổi lên trên trước, màn nền sau.
Cửa sổ 1200×932 (15/12/2026): chụp và bấm qua dylib/cua_so.py (ảnh thu về 800×632, toạ độ nhân 1,5); nhan(a, lon=True)
nới các so mẩu 24×24 (độ lệch màu tụt ở 1200) bằng tương quan, xem cua_so.khop_diem.
"""
import sys, os, time
_GOC = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))  # thư mục chứa BomberTool + SacNuocAutoClick
_TMP = __import__("tempfile").gettempdir()  # thay /tmp của Mac
import cv2, numpy as np
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_GOC, "SacNuocAutoClick"))
sys.path.insert(0, D)
sys.path.insert(0, os.path.join(_GOC, "BomberTool/dylib"))
import macro as M
import cua_so
import mua_do, xep_do, ban_do

M._mau.update(np.load(os.path.join(_GOC, "SacNuocAutoClick/tao_phong_mau.npz")))
MAU_DN = cv2.imread(f"{D}/mau/dang_nhap.png")
MAU_DN_1200 = cv2.imread(f"{D}/mau/dang_nhap_1200.png")   # nút ĐĂNG NHẬP cắt từ ảnh 1200 thu về (mẫu cũ chỉ khớp 0,87–0,89 ở 1200; như dang_nhap.py)
MAU_KENH = cv2.imread(f"{D}/mau/chon_kenh.png")
VE, KENH6, TAO_PHONG_OK = (116, 615), (676, 442), (341, 510)


def log(*a): print(time.strftime("%H:%M:%S"), "[màn]", *a, flush=True)


def lech(a, key, pts):
    return max(float(np.abs(a[y - 12:y + 12, x - 12:x + 12].astype(np.int16) - M._mau[f"{key}_{j}"]).mean())
               for j, (x, y) in enumerate(pts))


def khop(a, key, pts, lon=False, th=10):
    """Mọi mẩu 24×24 khớp mẫu (độ lệch < th; ảnh nguồn 1200 thì thêm tương quan, xem cua_so.khop_diem)."""
    return cua_so.khop_diem(a, M._mau, key, pts, lon, th)


def nhan(a, wid=None, lon=False):
    """Tên màn của ảnh a (BGR 800×632). lon=True: ảnh thu về từ cửa sổ 1200×932 (Tab.lon / CuaSo.lon)."""
    if a is None or a.shape[:2] != (632, 800): return "khong_chup_duoc"
    if khop(a, "dy", M.CONFIRM_PTS, lon): return "hoi_thoat_tran"          # "Bạn có chắc muốn thoát khỏi trận đấu?"
    if khop(a, "qua", M.GIFT_PTS, lon, 30): return "bang_qua"              # NHẬN KỸ NĂNG (chọn 1 trong 3 lá)
    if M.in_match(a): return "trong_tran"
    shop = mua_do.Shop.trong_shop(None, a)
    if shop and mua_do.Shop.co_bang_mua(None, a): return "bang_mua"
    if shop and mua_do.Shop.co_bang(None, a): return "bang_thong_bao_shop"
    if shop: return "shop"
    if ban_do.bang_mo(a, lon): return "chon_ban_do"
    if khop(a, "b1", M.REMAKE[1][2], lon): return "tao_phong"             # bảng tạo phòng (chọn chế độ)
    if sum(v is not None for v in xep_do.doc_o(a).values()) >= 2: return "ca_nhan"
    dn = float(cv2.matchTemplate(a[535:583, 390:518], MAU_DN, cv2.TM_CCOEFF_NORMED).max())
    if lon and MAU_DN_1200 is not None: dn = max(dn, float(cv2.matchTemplate(a[535:583, 390:518], MAU_DN_1200, cv2.TM_CCOEFF_NORMED).max()))
    if dn > 0.9: return "dang_nhap"
    if float(cv2.matchTemplate(a[148:198, 468:572], MAU_KENH, cv2.TM_CCOEFF_NORMED).max()) > 0.9: return "chon_kenh"
    if khop(a, "b0", M.REMAKE[0][2], lon): return "sanh"
    if wid is not None:
        b = M.grab(wid)
        if b is not None and M.in_room(b): return "phong"
    return "la"


def ve_man_quen(pid, gioi_han=60):
    """Bấm thoát dần tới sảnh / phòng chờ. Trả "sanh" / "phong", "dang_nhap" (bị đá ra, cần đăng nhập lại) hoặc None."""
    wid, cmd = M.find_wid(pid), M.cmd_file(pid)
    if not wid or not cmd: log("không thấy cửa sổ game / game mở ngoài tool"); return None
    if os.path.exists(f"{_TMP}/sacnuoc_autoclick_{pid}"): M.ONCE.add(cmd)
    cs = cua_so.CuaSo(wid, cmd, M.click, pid)   # chụp về 800×632 + bấm theo toạ độ 800 ở cả cửa sổ 1200×932
    bam = cs.bam
    end = time.perf_counter() + gioi_han
    cu, t_la, lan = None, None, {}
    while time.perf_counter() < end:
        a = cs.chup(); m = nhan(a, wid, cs.lon)
        if m in ("sanh", "phong", "dang_nhap"):
            if cu not in (None, m): log(f"đã về {m}")
            return m
        if m != cu: log(f"màn: {m}"); cu = m
        lan[m] = lan.get(m, 0) + 1
        if m == "hoi_thoat_tran": bam(*M.CONFIRM_XY); time.sleep(1.2)       # bảng mờ dần ~0,3 s: chờ rồi mới nhìn lại
        elif m == "bang_qua": bam(*M.GIFT_CARD); time.sleep(0.6); bam(*M.GIFT_OK); time.sleep(1.5)
        elif m == "trong_tran": bam(*M.EXIT_XY); time.sleep(1.0)            # chắc chắn đang trong trận (nút THOÁT RA xanh)
        elif m == "bang_mua": bam(*mua_do.HUY); time.sleep(1.0)
        elif m == "shop": bam(*mua_do.VE); time.sleep(1.2)
        elif m == "chon_ban_do": bam(*ban_do.HUY); time.sleep(0.8)
        elif m == "tao_phong":   # chọn ĐẤU TRƯỜNG rồi XÁC NHẬN (16/12/2026: bấm XÁC NHẬN luôn thì ra phòng thường, không thêm được máy)
            bam(*M.REMAKE[1][1]); time.sleep(0.6); bam(*TAO_PHONG_OK); time.sleep(1.5)
        elif m == "ca_nhan": bam(*xep_do.DONG_LAI); time.sleep(0.8)
        elif m == "chon_kenh": bam(*KENH6); time.sleep(2.0)
        elif m in ("la", "bang_thong_bao_shop", "khong_chup_duoc"):
            if t_la is None: t_la = time.perf_counter()
            if time.perf_counter() - t_la > 3:  # 3 s vẫn lạ (không phải đang chuyển màn): lưu ảnh, bấm "←"
                f = f"{_TMP}/sacnuoc_man_la_{pid}_{time.strftime('%H%M%S')}.png"
                if a is not None: cv2.imwrite(f, a)
                log(f"màn lạ 3 s (ảnh {f}) -> bấm ←"); bam(*VE); t_la = time.perf_counter(); time.sleep(1.5)
            else: time.sleep(0.3)
            continue
        t_la = None
    log(f"sau {gioi_han} s chưa về sảnh / phòng chờ (màn cuối: {cu})")
    return None


if __name__ == "__main__":
    if len(sys.argv) < 2: print(__doc__); sys.exit(2)
    if sys.argv[1] == "debug":
        for f in sys.argv[2:]:
            a, lon = cua_so.sang_800(cv2.imread(f)); print(os.path.basename(f), nhan(a, lon=bool(lon)))
        sys.exit(0)
    print(ve_man_quen(int(sys.argv[1])))
