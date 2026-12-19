"""Gửi phím thẳng vào PID game (không chiếm bàn phím máy) + ghi lại mọi phím kèm giờ.

    p = Phim(pid, ghi=ham)         # ham(t, ma, xuong) được gọi sau mỗi lần gửi (bộ ghi dùng)
    p.huong(PHAI)                  # giữ đúng 1 hướng: bấm phím mới TRƯỚC rồi nhả phím cũ; None = nhả hết mũi tên
    p.xuong(ma) / p.len(ma) / p.bam(ma, giu=0.06) / p.nha_het()
Dùng tiến trình `key stream` sẵn có (~/SacNuocAutoClick/key, CGEvent.postToPid). Luôn gọi nha_het() ở finally.
"""
import os, subprocess, threading, time

TRAI, PHAI, XUONG, LEN, SPACE, F5, CTRL = 123, 124, 125, 126, 49, 96, 59
MUI_TEN = (TRAI, PHAI, XUONG, LEN)
VEC_HUONG = {TRAI: (-1, 0), PHAI: (1, 0), XUONG: (0, 1), LEN: (0, -1)}     # (dcột, dhàng)
TEN = {TRAI: "trai", PHAI: "phai", XUONG: "xuong", LEN: "len", SPACE: "space"}
KEY = os.path.expanduser("~/SacNuocAutoClick/key")


class Phim:
    def __init__(self, pid, ghi=None):
        self.pid, self.ghi = int(pid), ghi
        self.giu = set(); self.khoa = threading.RLock(); self._mo()

    def _mo(self):
        self.p = subprocess.Popen([KEY, "stream"], stdin=subprocess.PIPE, text=True, bufsize=1)

    def gui(self, ma, xuong):
        with self.khoa:
            for _ in range(2):
                try: self.p.stdin.write(f"{self.pid} {ma} {int(xuong)}\n"); self.p.stdin.flush(); break
                except (BrokenPipeError, ValueError): self._mo()
            t = time.perf_counter()
            (self.giu.add if xuong else self.giu.discard)(ma)
        if self.ghi: self.ghi(t, ma, int(xuong))
        return t

    def xuong(self, ma): return self.gui(ma, True)
    def len(self, ma): return self.gui(ma, False)

    def bam(self, ma, giu=0.06):
        t = self.gui(ma, True); time.sleep(giu); self.gui(ma, False); return t

    def huong(self, ma):
        """giữ đúng hướng `ma` (None = không hướng nào); trả giờ gửi lệnh đầu tiên (None nếu đã đúng)"""
        with self.khoa:
            cu = [k for k in self.giu if k in MUI_TEN and k != ma]; t = None
            if ma is not None and ma not in self.giu: t = self.gui(ma, True)
            for k in cu: x = self.gui(k, False); t = t or x
            return t

    def nha_het(self):
        for k in set(self.giu) | set(MUI_TEN): self.gui(k, False)

    def dong(self):
        try: self.nha_het(); self.p.stdin.close(); self.p.wait(2)
        except Exception: self.p.kill()
