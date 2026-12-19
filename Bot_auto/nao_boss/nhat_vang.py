"""PHA SAU KHI BOSS GỤC: lấy 1 túi đỏ (100.000 vàng, mỗi người chỉ 1 túi) rồi túi nhỏ / xu. Dùng cho cả BLUEE và xyztt (nick chỉ né).

Đo 1 trận (19/12/2026 05:38): 76 món hiện CÙNG LÚC rải khắp bàn, có ~5 s trước khi hết trận. Mã + giá trị ở thong_so_boss.json["vang"].
2 nick tự chia túi: hai tiến trình cùng tính một phép chia từ vị trí 2 người trong bộ nhớ nên ra cùng kết quả, không cần nói chuyện.
"""
from collections import Counter
from duong import cs, o_, o_cua, buoc_tu, tam_px
from kieu import MA_CAM, TEN_DO


def nhom_vang(ma): return 30 <= ma <= 38 or 67 <= ma <= 70 or 90 <= ma <= 98        # nhóm xu / túi trong mã game (TOAN_BO.md mục 12)
def nhat_thu(ma): return ma not in MA_CAM and (nhom_vang(ma) or ma not in TEN_DO)     # món lạ sau khi boss gục: nhặt thử; món hại đã biết: không


class NhatVang:
    dong_doi = frozenset()
    def __init__(self, cfg, su_kien): self.cfg, self.sk = cfg, su_kien; self.ma_tui = set(cfg["tui_do"]); self.gia = {int(k): v for k, v in cfg["gia"].items()}; self.xoa()
    def xoa(self): self.da_tui = self.ban_tui = False; self.tui_guc = set(); self.t_chet = None; self.cu35 = set(); self.bo = set(); self.thay = set(); self.dung = None; self.so = Counter()

    def mon(self, ban): return [d for d in ban.mau.do if nhat_thu(d.ma) and d.ma not in self.bo]
    def tui_ruong(self, ban): return sorted({cs((d.c, d.r)) for d in ban.mau.do if d.ma in self.ma_tui and d.ma not in self.bo} & self.tui_guc)

    def cap_nhat(self, ban, sks, now, vang=None, t_chet=None):
        """t_chet: giờ boss gục (None = còn sống). Túi đỏ có 2 loại CÙNG MÃ 35 (BOSS.md, 2 trận): rơi lúc boss BỊ NHỐT = không có Rương; mới hiện LÚC GỤC = có Rương Hero.
        vang = số vàng hiện tại nếu người gọi đọc được (chưa biết ô nhớ: None)"""
        mn = ban.minh; ds = [d for d in ban.mau.do if nhat_thu(d.ma)]; dem = Counter(d.ma for d in ds)
        nay = {cs((d.c, d.r)) for d in ds if d.ma in self.ma_tui}
        if t_chet is not None and now - t_chet < self.cfg["cua_so_guc"]: self.tui_guc |= nay - self.cu35
        if t_chet is None: self.cu35 = nay
        if t_chet is not None and self.t_chet is None: self.t_chet = t_chet; self.sk("boss_tui_guc", moi=[o_(i) for i in sorted(self.tui_guc)], cu=[o_(i) for i in sorted(self.cu35)])
        for m in dem:
            if m not in self.thay and (m in self.ma_tui or m not in TEN_DO): self.thay.add(m); self.sk("boss_mon_la", ma=m, so=dem[m], biet=m in self.gia or m in self.ma_tui, o=[(d.c, d.r) for d in ds if d.ma == m][:12])
        for k in sks:
            if k.loai != "do_nhat" or not nhat_thu(k.du["ma"]): continue
            m = k.du["ma"]; ai = k.du["nguoi"]
            if mn.id in ai: self.so[m] += 1; self.sk("boss_nhat", ma=m, o=(k.du["c"], k.du["r"]), vang=vang, mot_minh=len(ai) == 1)
            if m in self.ma_tui and cs((k.du["c"], k.du["r"])) in self.tui_guc:
                if ai == [mn.id]: self.da_tui = True; self.sk("boss_co_tui", ma=m, o=(k.du["c"], k.du["r"]))
                elif mn.id not in ai: self.ban_tui = True
        i = o_cua(mn.x, mn.y); ma = next((d.ma for d in ds if cs((d.c, d.r)) == i and d.dem_bay <= 0), None)      # đứng giữa món mà món không mất: hết phần mình với mã đó
        giua = max(abs(mn.x - tam_px(i)[0]), abs(mn.y - tam_px(i)[1])) < 12
        if ma is None or not giua: self.dung = None
        elif self.dung is None or self.dung[:2] != (i, ma): self.dung = (i, ma, now)
        elif now - self.dung[2] > self.cfg["khong_an_sau"] and ma not in self.bo:
            self.bo.add(ma); self.sk("boss_khong_nhat_duoc", ma=ma, o=o_(i))

    def tui_cua_minh(self, ban, san):
        """ô túi đỏ mình nên lấy | None. 2 người 2 túi khác nhau, tổng quãng nhỏ nhất; hoà thì theo id: 2 tiến trình ra cùng đáp án.
        Đo bằng số bước, không dùng Tốc: Tốc của đồng đội đọc từ nick kia SAI (BOSS.md)"""
        tui = self.tui_ruong(ban)                                   # chỉ túi hiện lúc gục. Có 1 túi rồi vẫn lấy tiếp (chưa chắc túi nào ra Rương), trừ túi bạn đang nhắm
        if not tui: return None
        ng = [ban.minh] + [n for n in ban.may if n.song and not n.guc and not n.nhot and n.id in self.dong_doi]
        di = {n.id: buoc_tu(san, [o_cua(*n.vt)], 60) for n in ng}; xa = 99; mid = ban.minh.id
        if len(ng) == 1: return min(tui, key=lambda i: (di[mid].get(i, xa), i))
        a, b = sorted(n.id for n in ng[:2])
        if len(tui) == 1: return tui[0] if min((di[a].get(tui[0], xa), a), (di[b].get(tui[0], xa), b))[1] == mid else None
        x, y = min(((i, j) for i in tui for j in tui if i != j), key=lambda p: (di[a].get(p[0], xa) + di[b].get(p[1], xa), p))
        return x if mid == a else y

    def ung_vien(self, ban, kq, nen, now, goc, co_viec, tui):
        """[(điểm, việc, ô, chữ, None)]"""
        ds = []; c = self.cfg; mon = [(cs((d.c, d.r)), d) for d in self.mon(ban) if d.dem_bay <= 0]; gia = {}
        for i, d in mon:
            if i not in self.tui_guc: gia[i] = c["gia_tui_cu"] if d.ma in self.ma_tui else self.gia.get(d.ma, c["gia_la"])
        for i, d in mon:
            if i not in kq.sach: continue
            q = kq.sach[i] - now
            if d.ma in self.ma_tui and i in self.tui_guc:
                if i == tui: ds.append((nen.get(i, 0.0) + co_viec + c["diem_tui"] + c["diem_tui"] / (q + goc), "tui", i, "TÚI ĐỎ", None))
                continue
            day = sum(gia.get(i + a + 15 * b, 0.0) for a in (-2, -1, 0, 1, 2) for b in (-2, -1, 0, 1, 2) if (a or b) and abs(a) + abs(b) <= 2 and 0 <= i % 15 + a < 15)
            ds.append((nen.get(i, 0.0) + co_viec + (gia[i] + c["diem_day"] * day) / (q + c["goc"]), "vang", i, f"vàng mã {d.ma}", None))
        return ds
