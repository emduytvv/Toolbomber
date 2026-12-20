"""THỬ TRÌNH ĐIỀU KHIỂN PHÒNG (dieu_phong) mà KHÔNG đánh trận: để Claude chính thử thật từng chốt theo thứ tự an toàn.

    python nao_pro/phong_lo.py kho [--pid PID]          chỉ đọc: PID đúng 1 game command3.txt, nick, kênh, màn, cờ nhường, khoá
    python nao_pro/phong_lo.py dung_roi [--pid PID]     giữ khoá -> dựng phòng KHOÁ + xác minh -> rời phòng -> xác nhận sảnh + không hộp thoại
    python nao_pro/phong_lo.py roi --ma-phong MA [--pid PID]   chỉ rời đúng phòng MA (đang trận thì chờ hết trận) + xác nhận
Mã: 0 xong · 1 dựng hỏng (đã dọn) · 7 cần người · 9 dọn không xác nhận · 10 bận · 11 phòng có thể đang mở không khoá · 143 SIGTERM. SIGTERM bất kỳ lúc nào: dừng dựng, dọn, xác nhận."""
import argparse, os, signal, sys, time
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
import an_toan, dieu_phong


def log(s): print(f"{time.strftime('%H:%M:%S')} [phòng] {s}", flush=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); ap.add_argument("viec", choices=("kho", "dung_roi", "roi")); ap.add_argument("--pid", type=int); ap.add_argument("--ma-phong")
    a = ap.parse_args()
    if a.viec == "roi" and not a.ma_phong: ap.error("cần --ma-phong")
    hs = an_toan.HO_SO["hlm36"]
    pid, ly = an_toan.tim_pid(hs["lenh"], a.pid); log(ly)
    if pid is None: return dieu_phong.MA_CAN_NGUOI
    if a.viec == "kho":
        x = an_toan.doc_sanh(pid, phong=True); log(f"bộ nhớ: {x and {k: v for k, v in x.items() if k != 'phong'}}"); log(f"json phòng: {x and x.get('phong')}")
        log(f"kiểm nick / kênh: {an_toan.kiem_nick_kenh(pid, hs['ten'], hs['kenh'])}; cờ nhường: {an_toan.co_nhuong(pid)}; khoá đang bị giữ: {an_toan.khoa_ban()}"); return 0
    fd = an_toan.giu_khoa_lo()
    if fd is None: log("BẬN: khoá 'đang đánh' đang bị giữ"); return dieu_phong.MA_BAN
    if an_toan.co_nhuong(pid): log(f"cờ nhường quyền còn: {an_toan.co_nhuong(pid)}"); return dieu_phong.MA_CAN_NGUOI
    cong = dieu_phong.Cong(pid, "hlm36", log); ph = None; ma = 1; canh = None
    def term(*_):
        if cong.dung or cong.don: cong.hong = "TERM khi đang dừng"
        cong.dung = True
    signal.signal(signal.SIGTERM, term)
    try:
        canh = dieu_phong.CanhNguoi(pid, cong); ph = dieu_phong.tao_ph(cong)
        if a.viec == "dung_roi":
            m = dieu_phong.dung_phong(ph, cong, log); log(f"dựng xong phòng {m}; giờ rời phòng"); ma = 0
        else: cong.phong_lo = a.ma_phong; ma = 0
    except dieu_phong.CanNguoi as e: log(f"CẦN NGƯỜI: {e}"); ma = dieu_phong.MA_CAN_NGUOI
    except dieu_phong.Hong as e: log(f"DỰNG HỎNG: {e}"); ma = 1
    except SystemExit: ma = 143
    finally:
        if ph is not None and not cong.hong:
            if not dieu_phong.don(ph, cong, log, cong.phong_lo): ma = dieu_phong.MA_CAN_NGUOI if cong.hong else dieu_phong.MA_DON_HONG
        elif cong.hong: ma = dieu_phong.MA_CAN_NGUOI
        if canh: canh.dung()
        if cong.dung and ma in (0, 1): ma = 143
        if cong.phong_mo:
            cong.bao_phong_mo()
            ma = dieu_phong.MA_PHONG_MO
        os.close(fd)
    return ma


if __name__ == "__main__":
    sys.exit(main())
