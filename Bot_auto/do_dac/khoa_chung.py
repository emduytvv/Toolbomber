"""Giữ khoá CHIA SẺ trên /tmp/sacnuoc_dang_danh (flock) rồi chạy lệnh; khoá giữ tới khi lệnh xong (fd thừa kế qua exec, tiến trình chết là tự nhả).
Lô / trận thật giữ khoá ĐỘC QUYỀN (nao_pro/an_toan.giu_khoa_lo) -> việc nặng ĐỢI tới khi lô xong; đang có việc nặng thì lô báo bận.
    python3 do_dac/khoa_chung.py lệnh tham_số...          (do_dac/nang.sh gọi SAU khi đã lấy chỗ)"""
import fcntl, os, sys, time
KHOA = "/tmp/sacnuoc_dang_danh"
fd = os.open(KHOA, os.O_RDWR | os.O_CREAT, 0o644); bao = False
while True:
    try: fcntl.flock(fd, fcntl.LOCK_SH | fcntl.LOCK_NB); break
    except OSError:
        if not bao: print(f"{time.strftime('%H:%M:%S')} khoa_chung: đang có trận thật, đợi xong mới chạy", file=sys.stderr, flush=True); bao = True
        time.sleep(2)
os.set_inheritable(fd, True)
os.execvp(sys.argv[1], sys.argv[1:])
