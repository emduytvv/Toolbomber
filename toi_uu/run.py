"""run.py MACRO.json K [PID] -> chạy K trận, in từng trận + tổng kết."""
import sys, subprocess, re, time, os
m, K = sys.argv[1], int(sys.argv[2]); pid = sys.argv[3] if len(sys.argv) > 3 else "14344"
D = os.path.expanduser("~/SacNuocAutoClick")
p = subprocess.Popen([f"{D}/.venv/bin/python", "-u", f"{D}/macro.py", "play", m, "0", "80", "8.5", pid, "--spawn", "--taophong"],
                     stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, cwd=D)
res, n, side, cyc, end = {}, 0, "?", [], time.time() + K * 20 + 20
for line in p.stdout:
    line = line.rstrip()
    if "Error" in line or "Traceback" in line or "thấy bàn" in line: print("   ", line)
    if "phát lần" in line:
        cyc.append(time.time()); n = int(line.split()[-1]); side = "?"; print(f"F5 {n} {time.time():.3f}", flush=True)
        if n > K: break
    if "spawn TRÊN" in line: side = "T"
    if "spawn DƯỚI" in line: side = "D"
    if n >= 1 and (g := re.search(r"thấy THẮNG -> bỏ phần macro còn lại \((\d+\.\d+)s\)", line)): res[n] = (side, float(g.group(1)))
    if n >= 1 and ("chưa thấy THẮNG" in line or "không nhận ra spawn ở nick nào" in line): res.setdefault(n, (side, None))
    if time.time() > end: break
p.terminate()
try: p.wait(5)
except Exception: p.kill()
ts = [t for s, t in res.values() if t]
per = [b - a for a, b in zip(cyc, cyc[1:])]
print(f"KQ {os.path.basename(m)}: thắng {len(ts)}/{min(n, K)}  THẮNG tb {sum(ts)/len(ts) if ts else 0:.2f}s "
      f"[{' '.join(f'{s}{t:.2f}' if t else s + 'HỎNG' for s, t in res.values())}]  vòng tb {sum(per)/len(per) if per else 0:.2f}s")
