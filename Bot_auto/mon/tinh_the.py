"""Từ trạng thái thô của bộ nhớ (DocGame.doc() lúc chơi thật, hoặc mẫu trong bản ghi) -> TinhThe. Chỉ đọc.

    dt = DocTinhThe(phe={"MxD", "xyztt"}, loai="boss")        # "may_cuc_kho" | "nguoi"
    tt = dt.nhip(now, luoi, nguoi, bong, tia, bay, tui, suat=..., xa_minh=..., het_khien=..., h=...)
nguoi = list dict của bộ ghi; bong = {id: (c, r)}; pw = {id: tầm}; tia = {(c, r): giây còn}; bay = {(c, r): tên}. Địch lấy x2, y2 (vị trí mới của server), mình lấy x, y (SO_DO mục 2)."""
from nen_mon import COT_ as COT, Dich, TS, TinhThe


HUONG = {"Right": 0, "Left": 1, "Down": 2, "Up": 3}                   # trường "huong" + cờ "di" của bộ nhớ: khỏi phải suy từ toạ độ


class DocTinhThe:
    def __init__(self, phe, phan_xa=None, loai="boss"): self.phe = set(phe); self.loai = loai; self.phan_xa = TS["doi_thu"][loai]["phan_xa"] if phan_xa is None else phan_xa; self.hien = {}; self.mien = {}; self.kh = 0.0

    def nhip(self, now, luoi, nguoi, bong, tia=None, bay=None, tui=None, pw=None, xa=(), keo=(), suat=1, xa_minh=None, het_khien=None, h="do", gio=1.0, cho_space=()):
        for i in bong: self.hien.setdefault(i, now)
        self.hien = {i: t for i, t in self.hien.items() if i in bong}; m = next((n for n in nguoi if n["minh"]), None)
        if m is None: return None
        dich, ban = [], []
        for n in nguoi:
            if n["minh"] or n["guc"]: continue
            if n["ten"] in self.phe: ban.append((n["x2"], n["y2"])); continue
            i = n["id"]; mien = 0.0
            if n["khien"]: mien = now + max(0.05, (n.get("khien_ms") or 0) / 1000.0)
            if n["bat_tu"]: t0 = self.mien.setdefault(i, now); mien = max(mien, t0 + TS["bat_tu"], now + 0.05)
            else: self.mien.pop(i, None)
            dich.append(Dich(i, n["x2"], n["y2"], TS["bay"]["keo_toc"] if i in keo else max(n["toc"], 1) * TS["px_moi_nac"], HUONG.get(n["huong"]) if n["di"] else None, self.phan_xa, mien, bool(n["nhot"]), n["thu"] or "", i in keo, HUONG.get(n["huong"]), self.loai))
        if het_khien is None:
            self.kh = max(self.kh, now + (m.get("khien_ms") or 0) / 1000.0 - TS["khien"]["bien"]) if m["khien"] else 0.0; het_khien = self.kh
        B = {}
        for i, (c, r) in bong.items(): o = r * COT + c; t = None if i in xa else max(self.hien[i] + TS["no_thuong"], now + 0.01); B[o] = (t, (pw or {}).get(i) or max(m["suc"], 2), None)
        xo = frozenset(bong[i][1] * COT + bong[i][0] for i in (xa if xa_minh is None else xa_minh) if i in bong)
        return TinhThe(now, luoi, m["x"], m["y"], max(m["toc"], 1) * TS["px_moi_nac"], (HUONG.get(m["huong"]) if m["di"] else None) if h == "do" else h, m["suc"] or 2, suat, B, xa_minh=xo, bay={r * COT + c: k for (c, r), k in (bay or {}).items()},
                       tia={r * COT + c: now + z for (c, r), z in (tia or {}).items()}, het_khien=het_khien, tui=tui or {}, dich=dich, ban=ban, vao_game=gio > 0.1, hien={r * COT + c: self.hien[i] for i, (c, r) in bong.items()}, cho_space=frozenset(cho_space))
