"""LỚP ĐỌC BOSS DUY NHẤT: boss nằm ở đâu trong bộ nhớ CHƯA BIẾT tới khi gặp thật -> mọi nguồn gom về đây, đổi nguồn chỉ sửa file này.

    db = DocBoss(tsb, dong_doi=("ten nick ban",)); b = db.cap_nhat(s, ban)      # -> Boss | None
    db.dinh = {ô có Đinh}; db.xa = {id Bóng điều khiển đang nằm}                 # từ byte thô bẫy / bóng
Đo 19/12/2026: Super Fighter = 1 NGƯỜI mã N18, tên None, vùng 0x7bb308 toàn 0.
Nguồn, theo thứ tự tin: (1) danh sách người 0x7bb408 theo mã / tên boss; (2) vùng boss chung 0x7bb308 (s["boss_tho"], VongBoss đọc thêm, CHỈ ĐỌC);
(3) người lạ trong danh sách khi đã khai tên đồng đội. Không chắc thì None: não về chế độ né.
"""
import struct, unicodedata
from typing import NamedTuple, Optional
from kieu import COT, HANG

VUNG_BOSS, CO_VUNG = 0x7bb308, 0x98                       # boss chung (bo_nho/DO_THEM.md): CHƯA kiểm với Dark Hero / Super Fighter


class Boss(NamedTuple):
    id: str; ten: str; x: float; y: float; huong: Optional[int]; di: bool
    nhot: bool; khien: float; bat_tu: bool; song: bool           # khien: giây còn lại (0 = không)
    nguon: str; mau: Optional[int] = None; mau_max: Optional[int] = None

    @property
    def ho(self): return not self.nhot and self.khien <= 0 and not self.bat_tu and self.song      # đang ăn được dame


def khong_dau(s): return "".join(c for c in unicodedata.normalize("NFD", s or "") if unicodedata.category(c) != "Mn").replace("đ", "d").replace("Đ", "D").lower()


def _chu(b, o):
    n = b[o + 23]; return "" if n & 0x80 else b[o:o + n].decode("utf-8", "replace")


HUONG = {"Right": 0, "Left": 1, "Down": 2, "Up": 3}


class DocBoss:
    def __init__(self, tsb, dong_doi=(), coi_la_boss=None):
        """coi_la_boss = tên 1 máy: chỉ để phát lại bản ghi cũ"""
        self.tsb, self.dong_doi, self.coi = tsb, {khong_dau(t) for t in dong_doi}, coi_la_boss; self.xoa()

    def xoa(self): self.id = None; self.dinh = set(); self.xa = set(); self._bong = {}; self._loai = {}; self.da_thay = False; self.chieu = {}; self.nhot_cu = False; self.t_thoat = -9.0; self.t_nhot = None; self.so_nhot = 0; self.t_hu = -9.0; self.loai = set(); self.xac = set(); self.co_chieu = True; self.ma = None

    def la_boss(self, n):
        if n["minh"]: return False
        if self.coi: return n["ten"] == self.coi
        t = khong_dau(n["ten"])
        if t in self.dong_doi: return False
        return n["ma"] in self.tsb["ma_boss"] or any(k in t for k in self.tsb["ten_boss"]) or bool(self.dong_doi)

    def cap_nhat(self, s, ban, la_minh=lambda i: False):
        """la_minh(id bóng): bóng của MÌNH (không bao giờ là chiêu)"""
        self._bay_bong(s); ds = [n for n in s["nguoi"] if self.la_boss(n)]
        ds.sort(key=lambda n: (n["id"] != self.id, n["ma"] not in self.tsb["ma_boss"]))
        b = None
        if ds:
            n = ds[0]; self.id = n["id"]
            b = Boss(n["id"], n["ten"] or n["ma"] or "boss", n["x2"], n["y2"], HUONG.get(n.get("huong")), bool(n.get("di")), bool(n["nhot"]), (n.get("khien_ms") or 0) / 1000 if n["khien"] else 0.0,
                     bool(n["bat_tu"]), bool(n["song"]) and not n["guc"], "nguoi")
        v = s.get("boss_tho")
        if v and len(v) >= CO_VUNG and v[0]:
            x, y = struct.unpack_from("<2f", v, 0x68); hp, hm = struct.unpack_from("<2i", v, 0x7c)
            if b is not None: b = b._replace(mau=hp, mau_max=hm, bat_tu=b.bat_tu or bool(v[0x88]))
            elif 0 <= x < COT * 40 and 0 <= y < HANG * 40: b = Boss("vung_boss", _chu(v, 0x20) or "boss", x, y, HUONG.get(_chu(v, 0x50)), True, False, 0.0, bool(v[0x88]), hp > 0, "vung_boss", hp, hm)
        if b is not None: self.da_thay = True; self.ma = next((n["ma"] for n in ds[:1]), None); self.co_chieu = self.tsb["ma_boss"].get(next((n["ma"] for n in ds[:1]), None), {}).get("co_chieu", True); self._chieu(s, ban, b, la_minh)
        return b

    def _chieu(self, s, ban, b, la_minh):
        """nhận bóng CHIÊU: bóng mới hiện ngay ô boss lúc nó vừa thoát nhốt, hoặc lúc có hiệu ứng *_Skill của nó. chieu = {id bóng: giờ hiện}"""
        now = s["t"]
        if b.nhot and not self.nhot_cu: self.t_nhot = now; self.so_nhot += 1
        if not b.nhot and self.nhot_cu: self.t_thoat = now; self.t_nhot = None
        self.nhot_cu = b.nhot
        if any(h and h[0] == b.id and "Skill" in (h[1] or "") for h in s.get("hieu_ung") or ()): self.t_hu = now if now - self.t_hu > 1.5 else self.t_hu
        if s.get("hieu_ung") is not None:                                         # đọc được hiệu ứng mà 0,35 s sau vẫn không có *_Skill: chỉ là bóng thường
            for i, t in list(self.chieu.items()):
                if abs(t - self.t_hu) <= 0.6: self.xac.add(i)                  # đã có hiệu ứng xác nhận: chiêu sau ra cũng không gạch chiêu này
                elif i not in self.xac and now - t > 0.35 and i in ban.bong and not ban.bong[i].mat: del self.chieu[i]; self.loai.add(i)
        gan = b.song and self.co_chieu and min(abs(now - self.t_thoat), abs(now - self.t_hu)) < 0.25; o = (int(b.x // 40), int(b.y // 40))
        if gan:
            for k in ban.bong.values():
                if not k.mat and k.id not in self.chieu and k.id not in self.loai and min(abs(k.t_dau - self.t_thoat), abs(k.t_dau - self.t_hu)) < 0.2 and abs(k.c - o[0]) + abs(k.r - o[1]) <= (1 if abs(now - self.t_hu) < 0.25 else 0) and not la_minh(k.id): self.chieu[k.id] = k.t_dau

    def chieu_song(self, ban): return {i: t for i, t in self.chieu.items() if i in ban.bong and not ban.bong[i].mat}

    def _bay_bong(self, s):
        tho = s.get("tho") or {}; ds = tho.get("bay")
        if ds is None: ds = [bytes.fromhex(h) for h in s.get("tho_bay") or ()]
        self.dinh = {r * COT + c for c, r, loai in ((*struct.unpack_from("<2i", b, 0), _chu(b, 8)) for b in ds if len(b) >= 0x20) if loai == "pin" and 0 <= c < COT and 0 <= r < HANG}
        self.bay = [(*struct.unpack_from("<2i", b, 0), _chu(b, 8)) for b in ds if len(b) >= 0x20]
        if tho.get("bong") is not None: self.xa = {b[0] for b, e in zip(s["bong"], tho["bong"]) if e[0x5c]}
        else:
            for i, h in (s.get("tho_bong") or {}).items(): self._bong[int(i)] = len(h) > 0xb9 and h[0xb8:0xba] != "00"
            self.xa = {b[0] for b in s["bong"] if self._bong.get(b[0])}
