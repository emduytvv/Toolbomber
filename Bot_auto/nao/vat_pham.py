"""Vật phẩm ở sân test: Radar (nối tiếp suốt trận), Kính soi (đầu trận), Kim khi đã bị nhốt (vẫn tính 1 lần dính). KHÔNG khiên tay.

    vp = VatPham(ts); o = vp.nhip(qd, ban, o_do, tui, now, soi)     # o = số ô 1-8 cần bấm hoặc None
Ô + số lượng đọc từ bộ nhớ mỗi trận (o_do: món theo ô, tui: {món: số còn}); không gán cứng. Món ở ô góc phải mở bảng V và NHÌN ẢNH
để chọn (bộ nhớ chưa đọc được con trỏ bảng) nên bỏ qua, ghi vào `thieu`.
"""
from duong import cs


class VatPham:
    def __init__(self, ts): self.ts = ts; self.xoa()
    def xoa(self): self.t_bam = {}; self.lan = {}; self.soi_truoc = None; self.t_soi = None; self.thieu = set()

    def _bam(self, mon, o_do, tui, now):
        """số ô 1-8 đang chứa món (None nếu không có / hết / vừa bấm)"""
        if tui.get(mon, 0) <= 0 or now - self.t_bam.get(mon, -9) < self.ts["nghi_radar" if mon == "radar" else "nghi_mon"]: return None
        if mon not in o_do[:8]:
            if mon in o_do: self.thieu.add(mon)
            return None
        self.t_bam[mon] = now; self.lan[mon] = self.lan.get(mon, 0) + 1; return o_do.index(mon) + 1

    def nhip(self, qd, ban, o_do, tui, now, soi=()):
        ts, m = self.ts, ban.minh
        if qd.viec == "ngoai" or m is None: return None
        if qd.viec == "nhot": return self._bam("needle", o_do, tui, now) if ts["dung_kim_khi_nhot"] else None
        if ts["dung_radar"] and (m.radar or 0) < ts["radar_con_ms"] and self.lan.get("radar", 0) < 30:        # còn ~0,1-0,2 s mới bấm nối (đặt lại 30 s, không cộng dồn); ms Radar chưa tăng thì bấm lại
            o = self._bam("radar", o_do, tui, now)
            if o: return o
        if ts["dung_kinh"] and self.t_soi is None and ban.mau.gio < ts["kinh_toi_gio"] and qd.sach:
            o = self._bam("scanner", o_do, tui, now)
            if o: self.soi_truoc, self.t_soi = tuple(soi), now; return o
        return None

    def mon_thung(self, soi, luoi, cu, now):
        """{ô thùng: mã món} từ Kính; chỉ tin khi dữ liệu ĐỔI sau lúc bấm Kính (vector giữ của trận trước). Thùng vỡ / dịch thì bỏ."""
        if self.t_soi is None or luoi is None: return {}
        if tuple(soi) != self.soi_truoc and now - self.t_soi < 1.5: cu = {cs((a, b)): ma for a, b, ma in soi}; self.soi_truoc = tuple(soi)
        return {i: ma for i, ma in cu.items() if luoi[i] == "2"}
