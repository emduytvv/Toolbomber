"""BẤM MÓN theo chỗ nó đang nằm (không gán cứng phím): ô 1-8 -> phím số; đang ở ô Ctrl -> Ctrl; còn lại -> bảng V (V, mũi tên, Ctrl = chọn + dùng; SO_DO.md mục H).

    bm = BamMon(dk); bm.bam(mon, o_do, ctrl) -> "so" | "ctrl" | "bang" | None;  bm.ban = đang mở bảng (lúc đó KHÔNG gửi phím hướng: mũi tên chạy con trỏ);  bm.huy() đóng bảng ngay
Con trỏ bảng luôn bắt đầu ở ô X giữa nên đi bằng số bước cố định. KHÔNG bấm Enter (bảng chưa mở thì Enter mở ô chat).
"""
import threading, time
from giu_phim import DieuKhien

V, CTRL, TRAI, PHAI, XUONG, LEN = 9, 59, 123, 124, 125, 126
# vị trí trên bảng 5x5 (cột, hàng) của từng ô trong danh sách o_do (bộ nhớ 0x7bd430): 8 ô số rồi 4 cụm góc theo thứ tự bộ nhớ (đối chiếu 19/12: 10 món đúng chỗ; cụm dưới phải chưa có món nên suy theo quy luật)
O_SO = ((2, 1), (1, 2), (2, 3), (3, 2), (2, 0), (0, 2), (2, 4), (4, 2))
O_GOC = ((1, 1), (0, 1), (1, 0), (0, 0), (3, 1), (4, 1), (3, 0), (4, 0), (1, 3), (0, 3), (1, 4), (0, 4), (3, 3), (4, 3), (3, 4), (4, 4))
O_BANG = O_SO + O_GOC


class DieuKhienPro(DieuKhien):
    """đang mở bảng V thì nuốt lệnh đi + Space"""
    def __init__(self, *a, **k): super().__init__(*a, **k); self.khoa = False
    def huong(self, h, dao=False):
        if self.khoa: self.giu = self.phim = None; return
        super().huong(h, dao)
    def space(self):
        if not self.khoa: super().space()
    def ctrl(self): self._nhap(CTRL, 0.045)
    def mon(self, o):
        if not self.khoa: super().mon(o)


class BamMon:
    def __init__(self, dk, sk=None): self.dk = dk; self.sk = sk or (lambda *a, **k: None); self.ban = False; self._huy = False; self.mon = None; self.gia = []; self.t = 0.0

    def duong(self, mon, o_do):
        """các phím mũi tên từ ô X tới món"""
        c, r = O_BANG[list(o_do).index(mon)]; return [TRAI if c < 2 else PHAI] * abs(c - 2) + [LEN if r < 2 else XUONG] * abs(r - 2)

    def bam(self, mon, o_do, ctrl):
        if self.ban or mon not in o_do: return None
        k = list(o_do).index(mon)
        if k < 8: self.dk.mon(k + 1); return "so"
        if ctrl == mon: self.dk.ctrl(); return "ctrl"
        if self.dk.p is None: self.gia.append(mon); return "bang"                 # diễn tập / phát lại
        self.ban = self.dk.khoa = True; self._huy = False; self.mon = mon; self.t = time.perf_counter(); p = self.dk.p; p.huong(None); self.dk.giu = self.dk.phim = None
        threading.Thread(target=self._chay, args=(p, self.duong(mon, o_do)), daemon=True).start(); return "bang"

    def huy(self): self._huy = True

    def _chay(self, p, phim):
        mo = xong = False
        try:
            p.bam(V, 0.04); mo = True; time.sleep(0.03)
            for k in phim:
                if self._huy: return
                p.bam(k, 0.024); time.sleep(0.018)
            if self._huy: return
            p.bam(CTRL, 0.04); xong = True; time.sleep(0.012)
        finally:
            if mo and not xong: p.bam(V, 0.04)                                     # nguy: đóng bảng
            self.sk("pro_bang", mon=self.mon, xong=xong, dai=round(time.perf_counter() - self.t, 3)); self.dk.khoa = False; self.ban = False
