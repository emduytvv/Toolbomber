"""Nói chuyện với 2 tiến trình nick.py. Dùng trong tim_boss.py và khi thử từng bước bằng tay."""
import json, os, queue, subprocess, sys, threading, time
D = os.path.dirname(os.path.abspath(__file__)); GHI = os.path.join(D, "ban_ghi")


class May:
    def __init__(self, pid, ten, log=print):
        self.pid, self.ten, self.log = pid, ten, log; self.tin = []; self.q = queue.Queue(); self.so = 0
        os.makedirs(GHI, exist_ok=True); self.err = open(os.path.join(GHI, f"nick_{ten}.log"), "a")
        self.p = subprocess.Popen([sys.executable, "-u", os.path.join(D, "nick.py"), str(pid), ten], stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=self.err, text=True, bufsize=1); threading.Thread(target=self._doc, daemon=True).start()

    def _doc(self):
        for l in self.p.stdout:
            d = json.loads(l)
            if "tin" in d: d["wall"] = time.time(); self.tin.append(d); self.log(f"  [{self.ten}] {d}")
            else: self.q.put(d)
        self.q.put({"ok": False, "ly_do": "tiến trình nick đã chết"})

    def gui(self, lenh, **k): self.so += 1; k["so"] = self.so; self.p.stdin.write(json.dumps({"lenh": lenh, **k}) + "\n"); self.p.stdin.flush()
    def nhan(self, han=60):
        """câu trả lời của lệnh gửi GẦN NHẤT (bỏ câu trả lời muộn của lệnh cũ)"""
        het = time.time() + han
        while True:
            try: d = self.q.get(timeout=max(0.001, het - time.time()))
            except queue.Empty: return {"ok": False, "ly_do": f"quá {han} s không trả lời"}
            if d.get("so", self.so) == self.so: return d
    def goi(self, lenh, han=60, **k): self.gui(lenh, **k); return self.nhan(han)
    def dong(self):
        try: self.goi("dong", 10); self.gui("het"); self.p.wait(8)
        except Exception: self.p.terminate()


def ca_hai(a, b, lenh, han=60, **k):
    """gửi cùng lúc cho 2 nick, chờ cả 2"""
    a.gui(lenh, **k); b.gui(lenh, **k); return a.nhan(han), b.nhan(han)
