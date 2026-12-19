"""Mở bản game RIÊNG cho 1 nick rồi đăng nhập (không đụng nick đang chạy).

    python mo_nick.py BAN NICK        # vd: 3 xyztt. BAN = số bản của dylib/mo_game.sh, NICK = "ten" trong treo/tai_khoan.json
Xoá trắng session.txt trước khi mở (SANH.md: mọi tab dùng chung phiên lưu; không xoá là tab mới tự vào nick cũ và đá tab cũ).
    python mo_nick.py dang_nhap PID NICK   # game đã mở, đang ở màn đăng nhập
Mật khẩu đưa vào ô NGUYÊN DẠNG: treo/dang_nhap.py đổi hết sang chữ thường, nick có mật khẩu chữ hoa (xyztt) bị báo sai (19/12/2026).
In PID cuối cùng. Mã thoát như treo/dang_nhap.py: 0 xong, 1 hỏng, 2 hỏng không nên thử lại (sai mật khẩu / xác minh email / đòi cập nhật).
"""
import fcntl, json, os, subprocess, sys, time
GOC = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
for d in ("treo", "Bot_auto/do_dac"): sys.path.insert(0, os.path.join(GOC, d))
import dang_nhap as dn
from doc_game import DocGame


def man_bo_nho(pid):
    """2 sảnh / 3 phòng / 4 trong trận (0x7bc3fc); None nếu không đọc được"""
    try:
        g = DocGame(pid)
        try: s = g.doc(); return s and s["man"]
        finally: g.dong()
    except (OSError, RuntimeError): return None


def dien_o(g, nick):
    """như dang_nhap.dien_o nhưng giữ nguyên hoa / thường của mật khẩu"""
    for _ in range(3):
        g.bam(*dn.O_TK); time.sleep(0.1); g.go(nick["tai_khoan"].lower(), dn.O_TK[1]); g.bam(*dn.O_MK); time.sleep(0.15); g.go(nick["mat_khau"], dn.O_MK[1])
        if g.co_chu(dn.O_TK[1]) and g.co_chu(dn.O_MK[1]): return True
        for o in (dn.O_MK, dn.O_TK): g.bam(*o); time.sleep(0.1); g.xoa_o(34)
    return False


def dang_nhap(pid, ten):
    nick = next((n for n in json.load(open(os.path.join(GOC, "treo", "tai_khoan.json"))) if ten in (n.get("ten"), n.get("tai_khoan"))), None)
    if nick is None: dn.log("không có nick này trong tai_khoan.json"); return 2
    khoa = open(f"/tmp/sacnuoc_dang_nhap_{pid}.lock", "w"); fcntl.flock(khoa, fcntl.LOCK_EX | fcntl.LOCK_NB)
    dn.dien_o = dien_o; g = dn.Game(pid); dn.chuot.di(g.cmd, 780, 300); time.sleep(0.5)      # con trỏ game che nút ĐĂNG NHẬP thì không nhận ra màn
    try: ok = dn.dang_nhap(g, nick)
    finally: g.dong()
    if not ok and not dn.KHONG_THU_LAI[0] and man_bo_nho(pid) in (2, 3): dn.log("bộ nhớ báo đã ở sảnh / phòng: ĐƯỢC (mẫu ảnh sảnh lệch màu 11,1 > 10)"); ok = True
    dn.ghi_trang_thai(nick["tai_khoan"], pid=pid, **({"trang_thai": "da_dang_nhap"} if ok else {"trang_thai": "loi", "loi": dn.LOI[0] or "đăng nhập không xong"}))
    return 0 if ok else 2 if dn.KHONG_THU_LAI[0] else 1


def main(ban, nick):
    truoc = dn.cac_game(); ten = "command.txt" if ban == 1 else f"command{ban}.txt"
    if any(f and os.path.basename(f) == ten for f in truoc.values()): dn.log(f"bản {ban} đang có game dùng"); return 1
    if os.path.exists(dn.SESSION): open(dn.SESSION, "w").close()
    r = subprocess.run(["/bin/zsh", os.path.join(GOC, "dylib", "mo_game.sh"), str(ban)], capture_output=True, text=True); dn.log(r.stdout.strip())
    het = time.time() + 40; pid = None
    while time.time() < het and pid is None:
        pid = next((p for p in set(dn.cac_game()) - set(truoc) if os.path.exists(f"/tmp/sacnuoc_autoclick_{p}")), None); time.sleep(0.3)
    if pid is None: dn.log("không thấy game mới"); return 1
    het = time.time() + 45; m = None
    while time.time() < het and m not in ("dang_nhap", "chon_kenh", "sanh", "phong", "cap_nhat"):
        try: g = dn.Game(pid); m = dn.man(g); g.dong()
        except Exception: pass
        time.sleep(0.5)
    dn.log(f"game mới PID {pid}, màn {m}")
    if m != "dang_nhap": dn.log("không phải màn đăng nhập (tự vào nick khác?): dừng, kiểm bằng mắt"); print(pid); return 1
    time.sleep(1); ma = dang_nhap(pid, nick)
    print(pid); return ma


if __name__ == "__main__":
    if len(sys.argv) == 4 and sys.argv[1] == "dang_nhap": sys.exit(dang_nhap(int(sys.argv[2]), sys.argv[3]))
    if len(sys.argv) != 3: print(__doc__); sys.exit(2)
    sys.exit(main(int(sys.argv[1]), sys.argv[2]))
