"""Nguồn mẫu cho não, 2 loại CÙNG giao diện:  .lay() -> Mau | None (mẫu lỗi / chưa có),  .het (hết nguồn),  .dong().

    NguonTrucTiep(pid)            đọc từ game qua DocGame (do_dac/doc_game.py): CHỈ ĐỌC; socket game chỉ 1 khách mỗi lúc
    NguonPhatLai(file, toc=1.0)   phát lại bản ghi .jsonl.gz (do_dac/ghi.py); toc 0 = nhanh nhất; file đang ghi dở vẫn đọc được

Không import gì liên quan gửi phím / chuột. Mau định nghĩa ở kieu.py.
"""
import gzip, json, os, struct, sys, time
from kieu import Mau, Nguoi, Bong, Tia, Do

DO_DAC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "do_dac")
TRUONG = ("minh", "ten", "ma", "huong", "thu", "x", "y", "x2", "y2", "di", "nhot", "song", "guc", "bat_tu", "khien", "bong", "suc", "toc",
          "hu", "toi_da", "radar", "khien_ms", "nguyen", "id")          # khớp do_dac/ghi.py (TRUONG); đổi thì sửa theo


def _nguoi(d):
    return Nguoi(d["id"] or "?", d["ten"] or "?", bool(d["minh"]), d["x"], d["y"], d["x2"], d["y2"], d["song"], d["guc"], d["nhot"], d["bat_tu"], d["khien"],
                 d["bong"], d["suc"], d["toc"], d["thu"], d["radar"])


def _bong(b, bst, che_pw):
    x, y = (b[7], b[8]) if len(b) >= 9 else (None, None)
    return Bong(b[0], b[1], b[2], b[3], b[4], 0 if che_pw else b[5], b[6], x, y, bst.get(b[0]) if bst else None)


def mau_tu_s(s, stt, kieu_bong=None, phim_giu=(), bst=None, che_pw=False):
    """s = dict trạng thái kiểu DocGame.doc() (nguoi = list dict) -> Mau. bst = {id bóng: số đếm}; che_pw: coi như KHÔNG Radar (pw = 0, radar = 0) để chấm thử"""
    ng = tuple(_nguoi(n)._replace(radar=0) if che_pw else _nguoi(n) for n in s["nguoi"])
    return Mau(stt, s["t"], s["gio"], s["con"], s["man"], s["xong"], s["luoi"],
               ng, tuple(_bong(b, bst, che_pw) for b in s["bong"]),
               tuple(Tia(*t) for t in s["tia"]), tuple(Do(*d) for d in s["do"]), tuple(tuple(x) for x in s["soi"]),
               dict(kieu_bong or {}), tuple(sorted(phim_giu)))


class NguonTrucTiep:
    def __init__(self, pid):
        sys.path.insert(0, DO_DAC)
        from doc_game import DocGame                 # chỉ đọc bộ nhớ (lệnh "anh" / "doc"); không có đường gửi phím
        self.g = DocGame(pid); self.stt = 0; self.het = False; self.loi = 0; self.kieu_bong = {}; self.man_cu = None; self.thu_kieu = 0; self.t_kieu = 0.0
        self.bst = {}; self.s = {}          # bst = {id bóng: số đếm} đọc thêm 1 lần cho mỗi bóng MỚI (DocGame.doc chưa trả bst); s = trạng thái thô mới nhất (+ "bong_them")

    def lay(self):
        try: s = self.g.doc()
        except (OSError, ValueError) as e: self.loi += 1; self.het = isinstance(e, (ConnectionError, BrokenPipeError)); return None
        if s is None: self.loi += 1; return None
        if s["man"] == 4 and self.man_cu != 4: self.kieu_bong, self.thu_kieu, self.bst = {}, 0, {}
        if s["man"] == 4 and not self.kieu_bong and self.thu_kieu < 10 and s["t"] - self.t_kieu > 1.0:   # kiểu bóng từng người (gợi ý chủ bóng): thử lại tới khi có
            self.thu_kieu += 1; self.t_kieu = s["t"]
            try: self.kieu_bong = self.g.kieu_bong()
            except Exception: self.kieu_bong = {}
        self.man_cu = s["man"]; self.stt += 1
        if any(b[0] not in self.bst for b in s["bong"]): self._doc_bst(s)
        s["bong_them"] = {i: {"bst": v} for i, v in self.bst.items()}; self.s = s
        return mau_tu_s(s, self.stt, self.kieu_bong, bst=self.bst)

    def _doc_bst(self, s):
        """bst (bóng +0x88) của mọi bóng đang nằm: đọc lại vector bóng thô (CHỈ ĐỌC), ghép theo id (+0x48). Lỗi / vector đổi giữa chừng: để None, thử lại mẫu sau"""
        try:
            g = self.g; dau, cuoi = struct.unpack("<2Q", g.doc_nhieu([(g.goc + 0x7bb420, 16)])[0])
            n, du = divmod(cuoi - dau, 0x90)
            if du or not 0 < n <= 120: return
            b = g.doc_nhieu([(dau, n * 0x90)])[0]
            for i in range(n):
                e = b[i * 0x90:(i + 1) * 0x90]; self.bst[struct.unpack_from("<i", e, 0x48)[0]] = struct.unpack_from("<i", e, 0x88)[0]
        except (OSError, ValueError, TypeError, struct.error): pass

    def dong(self): self.g.dong()


class NguonPhatLai:
    def __init__(self, file, toc=1.0, che_pw=False, bo_bst=False):
        """che_pw: coi như KHÔNG Radar (pw = 0, radar = 0); bo_bst: bỏ số đếm bst (như bản ghi cũ)"""
        sys.path.insert(0, DO_DAC)
        from ghi import TRUONG as T
        assert tuple(T) == TRUONG, "do_dac/ghi.py đổi TRUONG: sửa doc.py"
        self.f = gzip.open(file, "rt"); self.toc = toc; self.stt = 0; self.het = False
        self.s = {k: None for k in ("nguoi", "bong", "tia", "do", "soi", "luoi", "con", "xong", "man")}
        self.giu = set(); self.kieu_bong = {}; self.t_bat_dau = self.t_may = None
        self.che_pw, self.bo_bst, self.bst = che_pw, bo_bst, {}

    def _dong(self):
        try: l = self.f.readline()
        except (EOFError, OSError, gzip.BadGzipFile): return None          # file cắt giữa chừng: dùng phần đã có
        if not l: return None
        try: return json.loads(l)
        except ValueError: return None                                      # dòng cuối ghi dở

    def lay(self):
        while True:
            d = self._dong()
            if d is None: self.het = True; return None
            if "phim" in d and "sk" not in d:                                 # su kien cung co the co truong ten "phim" (ray_qua_cua cua ban lo 28, tran 020722 giay 132,58)
                (self.giu.add if d["phim"][1] else self.giu.discard)(d["phim"][0]); continue
            if "sk" in d:
                if d["sk"] == "vao_tran": self.kieu_bong = d.get("kieu_bong") or {}
                continue
            for i, h in (d.get("tho_bong") or {}).items():                   # byte thô của bóng mới / đổi (chỉ 2 bản ghi 22:03 trở đi có)
                try: self.bst[int(i)] = struct.unpack_from("<i", bytes.fromhex(h), 0x88)[0]
                except (ValueError, struct.error): pass
            if "nguoi" in d: d["nguoi"] = [dict(zip(TRUONG, n)) for n in d["nguoi"]]
            if "soi_con" in d and not isinstance(d["soi_con"], bool): d["soi_con"] = d["soi_con"] > 0
            self.s = {**self.s, **d}
            if any(self.s[k] is None for k in ("nguoi", "bong", "tia", "do", "soi", "con", "xong", "man")) or "t" not in self.s: continue
            break
        t = self.s["t"]
        if self.toc and self.toc > 0:                                       # nhịp theo giờ thật của bản ghi
            now = time.perf_counter()
            if self.t_bat_dau is None: self.t_bat_dau, self.t_may = now, t
            cho = self.t_bat_dau + (t - self.t_may) / self.toc - now
            if cho > 0: time.sleep(cho)
        self.stt += 1
        self.s["bong_them"] = {i: {"bst": v} for i, v in self.bst.items()}
        return mau_tu_s(self.s, self.stt, self.kieu_bong, self.giu, None if self.bo_bst else self.bst, self.che_pw)

    def dong(self):
        try: self.f.close()
        except OSError: pass
