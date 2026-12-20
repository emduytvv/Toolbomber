"""CHƠI TRẬN trong PHÒNG ĐÃ XÁC MINH bằng bản não ở thư mục --goc (bản cũ đóng băng hoặc cây làm việc). Hạ tầng, không phải não.
KHÔNG BAO GIỜ dựng phòng: phòng không đúng (mất phòng, mở khoá, thiếu máy, người lạ, khác mã phòng của lô) -> thoát mã 8 hoặc khóa cổng mã 7, không bấm gì.
Mọi cú bấm / phím ngoài trận (chọn nhân vật, F5) đi qua cổng dieu_phong.Cong (nick + kênh + màn + cờ nhường, ngay trước từng lần gửi).

    python nao_pro/choi_lo.py --goc <thư mục gốc kho của bản> --pid PID --ma-phong MA [--so 1]
In 'KQ_TRAN {json}' sau mỗi trận (cha đọc). Mã: 0 xong · 1 không vào được trận · 3 dừng (DungLai) · 7 cần người · 8 phòng không đúng · 10 bận (khoá) · 143 SIGTERM.
Thường do nao_pro/danh_lo.py gọi (thừa kế khoá "đang đánh" qua SACNUOC_KHOA_FD). Dùng chung hàm mot() với vong_pro.py --choi.
"""
import argparse, hashlib, json, os, signal, sys, threading, time
from pathlib import Path
D = os.path.dirname(os.path.abspath(__file__))


def ghim_ha_tang():
    sys.path.insert(0, D)
    import an_toan, dieu_phong
    for m in (an_toan, dieu_phong):
        if Path(m.__file__).resolve().parent != Path(D).resolve():
            raise RuntimeError(f"nạp nhầm hạ tầng {m.__file__}")


def dau_nao(ba):
    """Giữ nguyên BAN của bản xuất. Dấu phụ bỏ riêng các tệp hạ tầng đã biết."""
    bo = {"an_toan.py", "dieu_phong.py", "phong_khoa.py", "choi_lo.py", "danh_lo.py",
          "phong_lo.py", "truoc_tran.py", "kiem_ha_tang.py", "kiem_xac_minh_map.py", "kiem_o_mat_khau.py"}
    h = hashlib.sha256()
    for thu_muc in ("nao_pro", "nao", "mon"):
        for f in sorted((ba / thu_muc).iterdir()):
            if f.suffix not in (".py", ".json") or (thu_muc == "nao_pro" and f.name in bo): continue
            h.update(str(f.relative_to(ba)).encode() + b"\0" + hashlib.sha256(f.read_bytes()).digest())
    return h.hexdigest()


def nap_ban(goc):
    """nạp vong_pro.py của bản ở `goc` (đường nạp của bản đó đứng TRƯỚC) -> (module vong_pro, module choi). Hạ tầng (an_toan, dieu_phong) lấy ở cây thật"""
    ghim_ha_tang()
    np_ = os.path.join(goc, "Bot_auto", "nao_pro"); nao = os.path.join(goc, "Bot_auto", "nao")
    sys.path[:0] = [np_, nao]
    import vong_pro as vp, choi
    if os.path.dirname(os.path.abspath(vp.__file__)) != os.path.abspath(np_) or os.path.dirname(os.path.abspath(choi.__file__)) != os.path.abspath(nao):
        raise RuntimeError(f"nạp nhầm bản: vong_pro {vp.__file__}, choi {choi.__file__}")
    return vp, choi


def chuan_bi(vp, choi, pid, cong, lop=None):
    """nối lớp của bản não vào vòng trận chung, tạo PhongDo đã gắn cổng -> (ph, lớp vòng)"""
    import dieu_phong
    base = lop or vp.VongPro

    class DieuKhienGac(vp.DieuKhienV):
        def __init__(self, *a, **kw):
            super().__init__(*a, **kw)
            if self.p: dieu_phong.gac_phim(self.p, cong)

        def dong(self):
            _cho_bang_v(VongGac, cong)
            super().dong()

    class VongGac(base):
        dang = None; _t_nh = 0.0
        def __init__(s, *a, **k):
            super().__init__(*a, **k); VongGac.dang = s
            if getattr(s, "cb", None) is not None: s.cb = None          # bảng V do NGƯỜI mở: không tự đóng (soi Codex: chỉ đóng bảng do bot mở)

            _theo_bang_v(s.bm, cong)

        def xu_ly(s, st, *a, **k):
            now = time.perf_counter()
            if not getattr(s, "xem", False) and now - s._t_nh > 0.2:      # cờ nhường quyền (cha / con / tool khác ghi): dừng gửi phím ngay giữa trận
                s._t_nh = now
                cong.co()
            return super().xu_ly(st, *a, **k)
    choi.TEN_NHAN_VAT = cong.hs["ten"]; choi.VongChoi = VongGac; choi.NguonMau = vp.NguonMauPro; choi.DieuKhien = DieuKhienGac
    PhongDo = choi.nap_phong(); os.environ["NHAN_VAT"] = "sieu_lucy,sieu_thien_su"
    sys.setswitchinterval(0.0005); choi.uu_tien(); ph = PhongDo(pid, cong.hs["nick_tab"]); dieu_phong.gan(ph, cong); vp.VongPro.chup = staticmethod(ph.t.chup)
    return ph, VongGac


def _theo_bang_v(bm, cong):
    """Giữ chính thread chạy BamMon, kể cả khi ban vừa hạ trước lúc thread trả về."""
    chay = bm._chay
    bm.luong_v = None
    def theo(*a, **kw):
        bm.luong_v = threading.current_thread()
        try:
            chay(*a, **kw)
        except BaseException as e:
            cong.hong = cong.hong or f"luồng V bị ngắt: {e}"
    bm._chay = theo


def _cho_bang_v(lop, cong):
    bm = getattr(lop.dang, "bm", None)
    if bm is None: return
    if bm.ban:
        bm.huy()
        het = time.monotonic() + 2
        while bm.ban and time.monotonic() < het:
            time.sleep(.01)
        if bm.ban: cong._khoa("luồng V chưa dừng, không đóng phím")
    if bm.luong_v:
        bm.luong_v.join(1)
        if bm.luong_v.is_alive(): cong._khoa("chưa chờ được luồng V")


def in_ket_qua(ma, kq):
    print("KQ_TRAN " + json.dumps({**kq, "ma": ma}, ensure_ascii=False), flush=True)


def mot(vp, choi, ph, cong, lop, ma_phong, log, duoi="_pro"):
    """1 trận trong phòng ma_phong đã xác minh -> (mã, kq dict). Không dựng phòng."""
    import dieu_phong
    DungLai = choi.DungLai                                                   # không `from choi import`: nap_phong đã gỡ choi khỏi sys.modules
    cong.co()
    cong.kiem_gan(ph)
    if not ma_phong or cong.phong_lo not in (None, ma_phong): cong._khoa("đổi phòng giữa lô")
    cong.phong_lo = ma_phong
    cong.dang_choi = True
    cong.v_mo = False
    cong.dau_ban = vp.BAN
    cong.dau_nao = dau_nao(Path(vp.__file__).resolve().parents[1])
    x = cong.kiem("xác minh trước trận", (2, 3))
    if x["man"] != 3: return dieu_phong.MA_MAT_PHONG, {"ly_do": "đã về sảnh"}
    cong.phong(x, du=True)
    ok, ly, ma = dieu_phong.xac_minh(ph, cong, ma_phong)
    cong.co()
    if not ok: cong._khoa(ly)
    log(f"xác minh trước trận: {ly}")
    bg = os.path.join(D, "..", "do_dac", "ban_ghi"); f = os.path.join(bg, time.strftime("%Y%m%d_%H%M%S") + duoi + ".jsonl.gz")
    while os.path.exists(f): time.sleep(1.0); f = os.path.join(bg, time.strftime("%Y%m%d_%H%M%S") + duoi + ".jsonl.gz")
    log(f"trận: bản code {vp.BAN}, bản ghi {os.path.basename(f)}"); kq = {"file": os.path.basename(f), "ban": vp.BAN, "dau_nao": cong.dau_nao}
    try:
        lop.dang = None
        try:
            v = choi.mot_tran(cong.pid, ph, None, f, None)
        finally:
            if cong.v_mo:
                kq["canh_bao"] = "bảng V có thể còn mở"
                log("CẢNH BÁO · " + kq["canh_bao"])
            cong.co()
        if v is None: return 1, kq
        la = [n.ten for n in v.ban.may if not v.nao.la_may(n)]
        kq.update(guc=bool(v.guc), so_nhot=getattr(v, "so_nhot", None), mat_auto=getattr(v, "mat_auto", None), nguoi_that=la, tai=round(os.getloadavg()[0], 1))
        if v.bo_tran(): an_toan_nhuong(cong, "trận đứt giữa chừng lúc còn đang đánh")
        if la or kq["so_nhot"] is None or kq["so_nhot"] >= 2:
            log(f"DỪNG: người thật {la}, nhốt {kq['so_nhot']}")
            return 3, kq
        ve = ph.cho_phong(30)
        cong.co()
        log(f"về phòng: {ve}")
        return (0 if ve else dieu_phong.MA_MAT_PHONG), kq
    except DungLai as e:
        if "người dùng" in str(e): an_toan_nhuong(cong, str(e))
        log(f"DỪNG: {e}"); kq["dung"] = str(e); return 3, kq
    except (dieu_phong.CanNguoi, SystemExit):
        if "canh_bao" in kq:
            # Nhánh dừng bỏ qua dòng KQ_TRAN thông thường ở main.
            cong.hong = cong.hong or kq["canh_bao"]
            in_ket_qua(dieu_phong.MA_CAN_NGUOI, kq)
        raise
    finally: cong.dang_choi = False


def an_toan_nhuong(cong, ly):
    import an_toan
    an_toan.nhuong(cong.pid, ly)
    cong._khoa(ly)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); ap.add_argument("--goc", required=True); ap.add_argument("--pid", type=int, required=True)
    ap.add_argument("--ma-phong", required=True); ap.add_argument("--so", type=int, choices=(1,), default=1); a = ap.parse_args()
    vp, choi = nap_ban(os.path.abspath(a.goc))
    import an_toan, dieu_phong
    log = choi.in_log; cong = dieu_phong.Cong(a.pid, "hlm36", log)
    def term(*_):
        if cong.dung: cong.hong = "TERM lần hai"
        cong.dung = True
    signal.signal(signal.SIGTERM, term)
    fd = an_toan.giu_khoa_lo()
    if fd is None: log("BẬN: không giữ được khoá 'đang đánh' (lô khác / việc nặng đang chạy)"); return dieu_phong.MA_BAN
    pid, ly = an_toan.tim_pid(cong.hs["lenh"], a.pid)
    if pid is None:
        os.close(fd)
        log(f"KHÔNG chơi: {ly}")
        return dieu_phong.MA_CAN_NGUOI
    cha = os.getppid()
    canh = dieu_phong.CanhNguoi(pid, cong)
    try:
        cong.co()
        ph, lop = chuan_bi(vp, choi, a.pid, cong)
        if os.getppid() != cha: cong._khoa("đã mất tiến trình cha")
        ma, kq = mot(vp, choi, ph, cong, lop, a.ma_phong, log)
        cong.co()
        in_ket_qua(ma, kq)
        return ma
    except SystemExit:
        if cong.hong: return dieu_phong.MA_CAN_NGUOI
        raise
    except dieu_phong.CanNguoi as e:
        log(f"CẦN NGƯỜI CAN THIỆP: {e}")
        return dieu_phong.MA_CAN_NGUOI
    finally:
        canh.dung()
        os.close(fd)


if __name__ == "__main__":
    sys.exit(main())
