"""CHƠI TRẬN trong PHÒNG ĐÃ XÁC MINH bằng bản não ở thư mục --goc (bản cũ đóng băng hoặc cây làm việc). Hạ tầng, không phải não.
KHÔNG BAO GIỜ dựng phòng: phòng không đúng (mất phòng, mở khoá, thiếu máy, người lạ, khác mã phòng của lô) -> thoát mã 8, không bấm gì.
Mọi cú bấm / phím ngoài trận (chọn nhân vật, F5) đi qua cổng dieu_phong.Cong (nick + kênh + màn + cờ nhường, ngay trước từng lần gửi).

    python nao_pro/choi_lo.py --goc <thư mục gốc kho của bản> --pid PID --ma-phong MA [--so 1]
In 'KQ_TRAN {json}' sau mỗi trận (cha đọc). Mã: 0 xong · 1 không vào được trận · 3 dừng (DungLai) · 7 cần người · 8 phòng không đúng · 10 bận (khoá) · 143 SIGTERM.
Thường do nao_pro/danh_lo.py gọi (thừa kế khoá "đang đánh" qua SACNUOC_KHOA_FD). Dùng chung hàm mot() với vong_pro.py --choi.
"""
import argparse, json, os, signal, sys, time
D = os.path.dirname(os.path.abspath(__file__))


def nap_ban(goc):
    """nạp vong_pro.py của bản ở `goc` (đường nạp của bản đó đứng TRƯỚC) -> (module vong_pro, module choi). Hạ tầng (an_toan, dieu_phong) lấy ở cây thật"""
    np_ = os.path.join(goc, "Bot_auto", "nao_pro"); nao = os.path.join(goc, "Bot_auto", "nao")
    sys.path[:0] = [np_, nao]
    if D not in sys.path: sys.path.append(D)
    import vong_pro as vp, choi
    if os.path.dirname(os.path.abspath(vp.__file__)) != os.path.abspath(np_) or os.path.dirname(os.path.abspath(choi.__file__)) != os.path.abspath(nao):
        raise RuntimeError(f"nạp nhầm bản: vong_pro {vp.__file__}, choi {choi.__file__}")
    return vp, choi


def chuan_bi(vp, choi, pid, cong, lop=None):
    """nối lớp của bản não vào vòng trận chung, tạo PhongDo đã gắn cổng -> (ph, lớp vòng)"""
    import dieu_phong
    base = lop or vp.VongPro

    import an_toan

    class VongGac(base):
        dang = None; _t_nh = 0.0
        def __init__(s, *a, **k):
            super().__init__(*a, **k); VongGac.dang = s
            if getattr(s, "cb", None) is not None: s.cb = None          # bảng V do NGƯỜI mở: không tự đóng (soi Codex: chỉ đóng bảng do bot mở)

        def xu_ly(s, st, *a, **k):
            now = time.perf_counter()
            if not getattr(s, "xem", False) and now - s._t_nh > 0.2:      # cờ nhường quyền (cha / con / tool khác ghi): dừng gửi phím ngay giữa trận
                s._t_nh = now
                if an_toan.co_nhuong(cong.pid): raise choi.DungLai(f"người dùng cầm game (cờ nhường: {an_toan.co_nhuong(cong.pid)})")
            return super().xu_ly(st, *a, **k)
    choi.TEN_NHAN_VAT = cong.hs["ten"]; choi.VongChoi = VongGac; choi.NguonMau = vp.NguonMauPro; choi.DieuKhien = vp.DieuKhienV
    PhongDo = choi.nap_phong(); os.environ["NHAN_VAT"] = "sieu_lucy,sieu_thien_su"
    sys.setswitchinterval(0.0005); choi.uu_tien(); ph = PhongDo(pid, cong.hs["nick_tab"]); dieu_phong.gan(ph, cong); vp.VongPro.chup = staticmethod(ph.t.chup)
    return ph, VongGac


def _cho_bang_v(lop, log):
    """bảng V do BOT mở đang chạy luồng nền: huỷ và CHỜ luồng xong (nó tự đóng bảng nó mở)"""
    v = lop.dang; bm = getattr(v, "bm", None)
    if bm is None or not getattr(bm, "ban", False): return
    bm.huy(); t0 = time.time()
    while bm.ban and time.time() - t0 < 1.5: time.sleep(0.02)
    log(f"bảng V của bot: {'đã đóng xong' if not bm.ban else 'luồng chưa xong sau 1,5 s'}")


def mot(vp, choi, ph, cong, lop, ma_phong, log, duoi="_pro"):
    """1 trận trong phòng ma_phong đã xác minh -> (mã, kq dict). Không dựng phòng."""
    import dieu_phong
    DungLai = choi.DungLai                                                   # không `from choi import`: nap_phong đã gỡ choi khỏi sys.modules
    ok, ly, ma = dieu_phong.xac_minh(ph, cong, ma_phong)
    if not ok: log(f"KHÔNG vào trận: {ly}"); return dieu_phong.MA_MAT_PHONG, {"ly_do": ly}
    log(f"xác minh trước trận: {ly}")
    bg = os.path.join(D, "..", "do_dac", "ban_ghi"); f = os.path.join(bg, time.strftime("%Y%m%d_%H%M%S") + duoi + ".jsonl.gz")
    while os.path.exists(f): time.sleep(1.0); f = os.path.join(bg, time.strftime("%Y%m%d_%H%M%S") + duoi + ".jsonl.gz")
    log(f"trận: bản code {vp.BAN}, bản ghi {os.path.basename(f)}"); kq = {"file": os.path.basename(f), "ban": vp.BAN}
    try:
        v = choi.mot_tran(cong.pid, ph, None, f, None)
        if v is None: return 1, kq
        la = [n.ten for n in v.ban.may if not v.nao.la_may(n)]
        kq.update(guc=bool(v.guc), so_nhot=getattr(v, "so_nhot", None), mat_auto=getattr(v, "mat_auto", None), nguoi_that=la, tai=round(os.getloadavg()[0], 1))
        if v.bo_tran(): an_toan_nhuong(cong, "trận đứt giữa chừng lúc còn đang đánh: người dùng tự rời trận?"); kq["bo_tran"] = True; return 3, kq
        log(f"về phòng: {ph.cho_phong(30)}"); return 0, kq
    except DungLai as e:
        if "người dùng" in str(e): an_toan_nhuong(cong, str(e))
        log(f"DỪNG: {e}"); kq["dung"] = str(e); return 3, kq
    finally: _cho_bang_v(lop, log)


def an_toan_nhuong(cong, ly):
    import an_toan
    an_toan.nhuong(cong.pid, ly)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); ap.add_argument("--goc", required=True); ap.add_argument("--pid", type=int, required=True)
    ap.add_argument("--ma-phong", required=True); ap.add_argument("--so", type=int, default=1); a = ap.parse_args()
    vp, choi = nap_ban(os.path.abspath(a.goc))
    import an_toan, dieu_phong
    log = choi.in_log; cong = dieu_phong.Cong(a.pid, "hlm36", log)
    def term(*_):
        cong.dung = True; raise SystemExit(143)
    signal.signal(signal.SIGTERM, term)
    fd = an_toan.giu_khoa_lo()
    if fd is None: log("BẬN: không giữ được khoá 'đang đánh' (lô khác / việc nặng đang chạy)"); return dieu_phong.MA_BAN
    pid, ly = an_toan.tim_pid(cong.hs["lenh"], a.pid)
    if pid is None: log(f"KHÔNG chơi: {ly}"); return dieu_phong.MA_CAN_NGUOI
    cha = os.getppid()
    try:
        ph, lop = chuan_bi(vp, choi, a.pid, cong)
        for i in range(a.so):
            if os.getppid() != cha: log("tiến trình cha đã chết: dừng, không vào trận mới"); return 3
            ma, kq = mot(vp, choi, ph, cong, lop, a.ma_phong, log)
            print("KQ_TRAN " + json.dumps({**kq, "ma": ma}, ensure_ascii=False), flush=True)
            if ma: return ma
        return 0
    except dieu_phong.CanNguoi as e: log(f"CẦN NGƯỜI CAN THIỆP: {e}"); return dieu_phong.MA_CAN_NGUOI


if __name__ == "__main__":
    sys.exit(main())
