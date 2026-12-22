"""Chuẩn bị 1 tab trước khi treo: mua đồ thiếu (vàng, theo QUY_TAC trong mua_do.py), xếp ô vật phẩm 1–6; BOT 800 thì
chọn Đấu loại 2 một lần (ban_do.py: xếp lại cây CHỌN BẢN ĐỒ để macro bấm đúng).

    .venv/bin/python treo/chuan_bi.py PID bot800|bot2000

App gọi cho BOT 800 (macro.py của tool cũ không tự mua / xếp đồ). BOT 2000 tự gọi mua_do + xep_do trong bot2000.py.
Mã thoát 0: ô vật phẩm đủ, treo được. 1: thiếu đồ / lỗi (xem log [mua đồ] / [xếp đồ]).
"""
import sys, os, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "dylib"))  # fcntl giả cho Windows
_TMP = __import__("tempfile").gettempdir()  # thay /tmp của Mac
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, D)
import mua_do, xep_do, ban_do, man_hinh
import fcntl  # bản giả Windows trong BomberTool/dylib


def log(*a): print(time.strftime("%H:%M:%S"), "[chuẩn bị]", *a, flush=True)


if __name__ == "__main__":
    if len(sys.argv) < 3 or sys.argv[2] not in mua_do.KIEU: print(__doc__); sys.exit(2)
    pid, kieu = int(sys.argv[1]), sys.argv[2]
    khoa = open(f"{_TMP}/sacnuoc_mua_do_{pid}.lock", "w")
    try: fcntl.flock(khoa, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError: log(f"tab {pid} đang mua đồ dở, bỏ qua"); sys.exit(1)
    # bật ở màn lạ (trong trận, bảng, shop…) thì về sảnh / phòng chờ trước, không thì các bước sau hỏng
    m = man_hinh.ve_man_quen(pid)
    if m not in ("sanh", "phong"): log(f"không về được sảnh / phòng chờ (màn: {m}): không treo tab này"); sys.exit(1)
    # BOT 800: chọn Đấu loại 2 trước (cây CHỌN BẢN ĐỒ chỉ mở sẵn nhóm của map chọn lần trước: vừa treo BOT 2000 thì
    # macro chọn nhầm Sự kiện 2). Làm trước mua / xếp đồ: tab đang kẹt ở bảng CHỌN BẢN ĐỒ thì shop không mở được
    if kieu == "bot800" and not ban_do.chon_dau_loai2(pid):
        log("chưa chọn được Đấu loại 2: nếu bấm F5 không vào trận thì macro tự sửa phòng / tạo phòng mới")
    # nhân vật phải là Thiên Sứ hoặc Siêu Thiên Sứ (người dùng chốt 18/12/2026; trước đó Siêu Lucy). Chọn ở phòng chờ.
    import nhan_vat, macro as M
    wid = M.find_wid(pid); r = M.grab(wid)
    if r is not None and M.in_room(r):
        if not nhan_vat.chon(lambda: M.grab8(wid), lambda x, y: M.click8(wid, x, y), log=log):
            log("không chọn được Thiên Sứ / Siêu Thiên Sứ: không treo tab này"); sys.exit(1)
    else:
        log("không ở phòng chờ nên chưa kiểm được nhân vật (macro kiểm lại khi sửa phòng; nhớ dùng Thiên Sứ / Siêu Thiên Sứ)")
    try:
        if not mua_do.chay(pid, kieu, False): log("mua đồ chưa xong hết - vẫn kiểm ô vật phẩm")
    except Exception as e: log(f"mua đồ lỗi: {e} - vẫn kiểm ô vật phẩm")
    ok = xep_do.xep(pid, kieu, False)
    log("xong, treo được" if ok else "ô vật phẩm chưa đủ: không treo tab này")
    sys.exit(0 if ok else 1)
