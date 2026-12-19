"""CHỖ DUY NHẤT nhận thông tin phụ từ bộ nhớ (bảng bo_nho/TAN_DUNG.md). Thiếu trường = None / rỗng: não chạy theo cách an toàn cũ.

    tt = ThongTin(ts); tt.cap_nhat(s, ban, sks, tam)     # s = dict trạng thái thô (DocGame.doc() / NguonPhatLai.s); gọi mỗi mẫu
    tt.toc(now) tốc thật px/s · tt.mon_can() · tt.tien_lai(n, x, y) · tt.day_duoc(i) thùng đẩy được? · tt.dao_phim() đang bị đảo phím?
Khoá thô dùng: tho_khoi / khoi + ten_khoi (loại thùng), goi (giờ gói server), tho.bay / tho_bay (bẫy). Trường chưa kiểm nghĩa nằm sau "cong_tac".
"""
import struct
from collections import deque
from duong import cs, o_cua, VEC, NGUOC
from kieu import COT, HANG

HUONG = {"Right": 0, "Left": 1, "Down": 2, "Up": 3}
THUNG_DAY = ("O/Tile04/Box03",)                          # SO_DO.md 4: chỉ hình này đẩy được (Thuyền Chiến 15); tên có "Movable" cũng tính


class ThongTin:
    def __init__(self, ts): self.ts, self.ct = ts, ts["cong_tac"]; self.xoa()

    def xoa(self):
        self.s = {}; self.nguoi = {}; self.minh = {}; self.vet = deque(maxlen=40); self.toc_do = None; self.t_do = 0.0; self.goc = None; self.goi_cu = None; self.t_goi = None
        self.khong_day = set(); self.bong_minh = set(); self.khoi = {}; self.ten_khoi = None; self.o_day = None; self.khoi_cu = None
        self.het_dao = False; self.gui = deque(maxlen=60)

    def cap_nhat(self, s, ban, sks=(), tam=None):
        now = s["t"]; self.s = s; self.nguoi = {n["id"]: n for n in s["nguoi"]}; m = self.minh = next((n for n in s["nguoi"] if n["minh"]), {})
        if not m: return
        if self.goc is None or not m.get("toi_da"): self.goc = (m["bong"], m["suc"], m["toc"])       # đang Superman: giữ chỉ số gốc trước đó
        if m.get("nguyen") != "rev": self.het_dao = False
        self._do_toc(now, m); self._khoi(s)
        if s.get("goi") != self.goi_cu: self.goi_cu, self.t_goi = s.get("goi"), now
        for b in ban.bong.values():
            if b.id not in self.bong_minh and tam is not None:
                tb = tam.tam_cua(b.id)
                if tb and tb.minh: self.bong_minh.add(b.id)

    # ---- thùng đẩy được ----
    def _khoi(self, s):
        ds = s.get("tho_khoi") or s.get("khoi"); ten = s.get("ten_khoi")
        if ten: self.ten_khoi = ten
        if not ds or ds is self.khoi_cu: return
        self.khoi_cu = ds
        for k, h in (ds.items() if isinstance(ds, dict) else enumerate(ds)):
            b = bytes.fromhex(h) if isinstance(h, str) else h
            if len(b) >= 12: self.khoi[int(k)] = struct.unpack_from("<3i", b, 0)
        if self.ten_khoi:
            la = [t in THUNG_DAY or "Movable" in t for t in self.ten_khoi]
            self.o_day = {r * COT + c for r, c, k in self.khoi.values() if 0 <= k < len(la) and la[k] and 0 <= r < HANG and 0 <= c < COT}

    def day_duoc(self, i):
        """thùng ở ô i: True đẩy được / False không / None chưa biết"""
        if i in self.khong_day: return False
        return None if self.o_day is None else i in self.o_day

    # ---- tốc thật ----
    def _do_toc(self, now, m):
        v = self.vet
        if v and now - v[-1][0] > 0.06: v.clear()
        v.append((now, m["x"], m["y"]))
        while now - v[0][0] > 0.2: v.popleft()
        if len(v) < 8 or now - v[0][0] < 0.15: return
        dx, dy = v[-1][1] - v[0][1], v[-1][2] - v[0][2]
        if min(abs(dx), abs(dy)) > 0.5 or m["nhot"]: return                          # chỉ đo lúc chạy thẳng liên tục
        buoc = [abs(b[1] - a[1]) + abs(b[2] - a[2]) for a, b in zip(v, list(v)[1:])]
        tong = sum(buoc); giua = sorted(buoc)[len(buoc) // 2]
        if giua < 0.3 or min(buoc) < giua * 0.5 or abs(dx) + abs(dy) < 0.97 * tong: return      # có lúc đứng / quay đầu (lắc): không phải tốc chạy
        self.toc_do, self.t_do = (abs(dx) + abs(dy)) / (v[-1][0] - v[0][0]), now

    def toc(self, now):
        """px/s: theo chỉ số hiện tại; đo được thấp hơn rõ (bị chậm, cưỡi thú) thì dùng số đo trong 1,5 s kế"""
        tho = (self.s.get("tho") or {}).get("nguoi") or (); k = next((k for k, n in enumerate(self.s["nguoi"]) if n["minh"]), -1)
        ly = struct.unpack_from("<f", tho[k], 0x9c)[0] if 0 <= k < len(tho) else 0.0                    # tốc thật của mình trong bộ nhớ (TOAN_BO.md 8), gồm cả cưỡi thú
        if not 60 < ly < 500: ly = self.ts["px_moi_toc"] * max(self.minh.get("toc") or 6, 1)
        return self.toc_do if self.toc_do and now - self.t_do < 1.5 and 20 < self.toc_do < self.ts["toc_thap"] * ly else ly

    # ---- mình ----
    def mon_can(self):
        """{mã: bậc} món còn cần (bậc 2 = quý, mọi khoảng cách; 3 = thường); chỉ số gốc, không tính Superman"""
        b, n, g = self.goc or (9, 8, 10); ts = self.ts; r = {41: 2}
        if n < ts["tran_nuoc"]: r[4] = 2; r[2] = 3
        if g < ts["tran_giay"]: r[13] = 2; r[3] = 3
        if b < ts["tran_bong"]: r[1] = 3
        return r

    def dao_phim(self):
        """lời nguyền `rev` (12 s) đảo phím; vị trí thật cho thấy KHÔNG đảo thì thôi đảo"""
        return self.minh.get("nguyen") == "rev" and not self.het_dao

    def kiem_dao(self, now, h_phim):
        """h_phim = hướng PHÍM THẬT đang giữ. Đang bị `rev` mà người vẫn chạy đúng hướng phím >= 0,1 s thì lời nguyền này không đảo"""
        g = self.gui; g.append((now, h_phim, self.minh.get("x", 0), self.minh.get("y", 0)))
        if self.minh.get("nguyen") != "rev" or h_phim is None: return
        dau = None
        for p in reversed(g):
            if p[1] != h_phim or now - p[0] > 0.3: break
            dau = p
        if dau and now - dau[0] > 0.15:
            dc, dr = VEC[h_phim]
            if (g[-1][2] - dau[2]) * dc + (g[-1][3] - dau[3]) * dr > 12: self.het_dao = True

    def tre_them(self, now):
        """giây trễ mạng thêm (công tắc tre_mang): gói server bình thường cách 33 ms"""
        if not self.ct["tre_mang"] or self.t_goi is None: return 0.0
        return max(0.0, min(now - self.t_goi - 0.15, 0.5))

    # ---- máy ----
    def tien_lai(self, n, x, y):
        """máy n đang đi theo hướng lại gần điểm (x, y)"""
        d = self.nguoi.get(n.id) or {}; h = HUONG.get(d.get("huong"))
        return bool(d.get("di") and h is not None and (x - n.x2) * VEC[h][0] + (y - n.y2) * VEC[h][1] > 20)

    def buoc_may(self, n, x, y):
        """máy n có thể đặt bóng trong vòng mấy bước: thêm 1 khi đang chạy lại gần, thêm 1 khi bị nguyền tự rải bóng (`diar`)"""
        return self.ts["nhot_buoc_may"] + self.tien_lai(n, x, y) + ((self.nguoi.get(n.id) or {}).get("nguyen") == "diar")

    def o_cam(self):
        if not self.ct["bay"]: return ()
        ds = self.s.get("tho_bay") or (self.s.get("tho") or {}).get("bay") or (); o = [struct.unpack_from("<2i", bytes.fromhex(b) if isinstance(b, str) else b, 0) for b in ds]
        return tuple(cs(p) for p in o if 0 <= p[0] < COT and 0 <= p[1] < HANG)

