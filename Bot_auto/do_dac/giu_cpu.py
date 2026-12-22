"""GIU TRAN CPU cho viec phan tich (nguoi dung 22/12/2026: "lam viec thi <= 50% cpu thoi"). May 12 nhan: mac dinh 4 tien trinh Python nang, con lai SIGSTOP xep hang, co cho thi SIGCONT.
    python3 do_dac/giu_cpu.py [--so 4] [--tran 50] [--giay 5] [--thu]      --thu: chi in, khong ngung ai
Giu cai chay truoc (khong xoay vong: ngung giua chung nhieu lan lam sai so do gio). KHONG BAO GIO dung toi tien trinh dieu khien game (CAM). Dung (SIGTERM / Ctrl+C / het gio): cho chay tiep het.
Tien trinh dang bi ngung thi do p99 nhip nao khong tin duoc."""
import argparse, os, re, signal, subprocess, sys, time
CAM = re.compile(r"danh_lo|choi_lo|phong_lo|truoc_tran|vong_pro\.py|tim_boss|nick\.py|cay_vang|bang_theo_doi|giu_cpu|canh_|debugpy|ms-python")
NHAN = re.compile(r"/private/tmp/|scratchpad|nao_pro/|cham/|do_dac/|kiem_|\bks\.py|dien_tap|canh\.py|tre\.py")
def ps():
    ra = {}
    for l in subprocess.run(["ps", "-U", str(os.getuid()), "-o", "pid=,ppid=,pcpu=,state=,command="], capture_output=True, text=True).stdout.splitlines():
        a = l.split(None, 4)
        if len(a) == 5: ra[int(a[0])] = (int(a[1]), float(a[2].replace(",", ".")), a[3], a[4])
    return ra
def cua_ta(P, p):
    """tien trinh Python cua viec phan tich: chinh no hoac to tien gan (<= 4 doi) khop NHAN; ca chuoi khong dinh CAM"""
    if "Python" not in P[p][3].split(" -")[0] and "/python" not in P[p][3].split(" ")[0]: return False
    ok = False; q = p
    for _ in range(5):
        if q not in P or q == 1: break
        c = P[q][3]
        py = "ython" in c.split(" -")[0] or "nang.sh" in c.split(" -c")[0]      # to tien la shell / codex / claude: bo qua, chu trong lenh cua no khong tinh
        if py and CAM.search(c): return False
        ok |= py and bool(NHAN.search(c)); q = P[q][0]
    return ok
def cpu():
    o = subprocess.run(["top", "-l", "2", "-n", "0", "-s", "2"], capture_output=True, text=True).stdout
    return 100 - float(re.findall(r"([\d.]+)% idle", o)[-1])
def main():
    a = argparse.ArgumentParser(); a.add_argument("--so", type=int, default=4); a.add_argument("--tran", type=float, default=50); a.add_argument("--giay", type=float, default=5); a.add_argument("--gio", type=float, default=12); a.add_argument("--thu", action="store_true"); a = a.parse_args()
    ngung = []; het = time.time() + a.gio * 3600; cu = None
    def gui(p, s):
        if a.thu: return True
        try: os.kill(p, s); return True
        except OSError: return False
    def thoat(*_): raise SystemExit
    signal.signal(signal.SIGTERM, thoat)
    try:
        while time.time() < het:
            u = cpu(); P = ps(); ngung = [p for p in ngung if p in P]
            chay = sorted((p for p in P if p not in ngung and P[p][1] > 15 and "T" not in P[p][2] and cua_ta(P, p)))
            for p in chay[a.so:]:
                if gui(p, signal.SIGSTOP): ngung.append(p)
            n = min(len(chay), a.so)
            if n >= 2 and u > a.tran + 3 and len(chay) <= a.so and gui(chay[-1], signal.SIGSTOP): ngung.append(chay[-1]); n -= 1      # van qua tran (viec khac cua may an CPU): bot 1
            elif ngung and n < a.so and (n == 0 or u < a.tran - 9): gui(ngung.pop(0), signal.SIGCONT); n += 1      # 1 tien trinh ~8 %
            t = (n, len(ngung))
            if t != cu: print(time.strftime("%H:%M:%S"), f"CPU {u:.0f} %, chay {n}, xep hang {len(ngung)}", flush=True); cu = t
            if a.thu: return
            time.sleep(a.giay)
    finally:
        for p in ngung: gui(p, signal.SIGCONT)
        print(time.strftime("%H:%M:%S"), "thoi canh, cho chay tiep het", flush=True)
if __name__ == "__main__": main()
