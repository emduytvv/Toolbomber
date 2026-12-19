"""Nói chuyện với các tiến trình nick.py. Dùng trong tim_boss.py và khi thử từng bước bằng tay."""
import json, os, queue, subprocess, sys, threading, time
D = os.path.dirname(os.path.abspath(__file__)); GHI = os.path.join(D, "ban_ghi")



def ten_nick(pid):
    """tên trong trận của nick đang đăng nhập ở game PID, đọc từ bộ nhớ (0x7bce30, bo_nho/NHAN_VAT.md); None = không đọc được. Gọi TRƯỚC khi mở nick.py: mỗi game chỉ 1 kết nối.   python dieu_phoi.py PID ..."""
    sys.path.insert(0, os.path.join(D, "..", "do_dac")); from doc_game import DocGame
    try: g = DocGame(pid)
    except (OSError, RuntimeError): return None
    try: return g._chu(g.doc_nhieu([(g.goc + 0x7bce30, 24)])[0]) or None
    except (TypeError, IndexError): return None
    finally: g.dong()


class May:
    def __init__(self, pid, ten, log=print, nhom=()):
        """nhom = tên các nick chơi chung, nick đánh đứng đầu"""
        self.pid, self.ten, self.log = pid, ten, log; self.tin = []; self.q = queue.Queue(); self.so = 0
        os.makedirs(GHI, exist_ok=True); self.err = open(os.path.join(GHI, f"nick_{ten}.log"), "a")
        self.p = subprocess.Popen([sys.executable, "-u", os.path.join(D, "nick.py"), str(pid), ten, *nhom], stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=self.err, text=True, bufsize=1); threading.Thread(target=self._doc, daemon=True).start()

    def _doc(self):
        for l in self.p.stdout:
            d = json.loads(l)
            if "tin" in d: d["wall"] = time.time(); self.tin.append(d); self.log(f"  [{self.ten}] {d}")
            else: self.q.put(d)
        self.q.put({"ok": False, "ly_do": "tiến trình nick đã chết"})

    def gui(self, lenh, **k):
        self.so += 1; k["so"] = self.so
        try: self.p.stdin.write(json.dumps({"lenh": lenh, **k}) + "\n"); self.p.stdin.flush()
        except OSError: self.q.put({"ok": False, "ly_do": "tiến trình nick đã chết"})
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


def tat_ca(ds, lenh, han=60, **k):
    """gửi cùng lúc cho mọi nick, chờ đủ; trả lời theo đúng thứ tự ds"""
    for m in ds: m.gui(lenh, **k)
    return tuple(m.nhan(han) for m in ds)


def ca_hai(a, b, lenh, han=60, **k):
    """gửi cùng lúc cho 2 nick, chờ cả 2"""
    return tat_ca((a, b), lenh, han, **k)


if __name__ == "__main__":
    for p in sys.argv[1:]: print(p, ten_nick(int(p)))
