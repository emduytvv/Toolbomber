import sys
R='/Users/duy/Toolbomber/Bot_auto/nao_pro/'
def ap(F,ds):
    s=open(R+F,encoding='utf-8').read()
    for a,b,*n in ds:
        n=n[0] if n else 1
        if s.count(a)!=n: sys.exit('%s KHONG KHOP %d: %r'%(F,s.count(a),a[:110]))
        s=s.replace(a,b)
    open(R+F,'w',encoding='utf-8').write(s)
ap('nao_pro.py',[
(' and not dm["co_vong"]      # hen_khi_noi cần vong_mem',' and not dm["co_vong"]'),
('tren / vao / het_lan / du_mong / vao_phia_chay / tia_gio / phim_chay / noi_giua...','tren / vao / het_lan / hai_tia / lich_no / du_mong / phim_chay / noi_giua...'),
('thu = (lambda X, s, tr: self._phim_duoc(x, y, v, giu, hy if tr else 0 if X > x else 1)) if gt else None      # LUẬT 4','thu = (lambda X, s, tr: self._thu_khe(x, y, v, giu, hy if tr else 0 if X > x else 1, 0.0 if tr else abs(X - x), sach, dich)) if gt else None      # LUẬT 3 + 4'),
('thu = (lambda Y, d, tr: self._phim_duoc(x, y, v, giu, hx if tr else 2 if Y > y else 3)) if gt else None','thu = (lambda Y, d, tr: self._thu_khe(x, y, v, giu, hx if tr else 2 if Y > y else 3, 0.0 if tr else abs(Y - y), sach, dich)) if gt else None'),
('        def bo(ly): return self._dnc_ghi(','''        def bo(ly):
            if ly == "phim_chay" and self._khe_mong: ly = "du_mong"
            return self._dnc_ghi('''),
('_khe_ly = ""; _khe_doi = None\n','''_khe_ly = ""; _khe_doi = None; _khe_mong = False
    def _thu_khe(self, x, y, v, giu, h, can, sach, dich):
        """LUẬT 3 + 4 cho một khe định chọn: phải căn `can` px (0 = đang ở trên khe) mà ô đang đứng chưa sạch thì dư của đường phải >= giờ căn + du_vao; phím h phải qua thước phím của chỗ bấm -> bool"""
        kq = self.kq; self._khe_mong = can > 0 and not sach and (kq.du(dich) if kq is not None and dich in kq.sach else 0.0) < can / max(v, 60.0) + self.dno["du_vao"]
        return not self._khe_mong and self._phim_duoc(x, y, v, giu, h)

'''),
(' or san.luoi.count("2") > self.dnc["farm_thung"]: return duong\n',' or san.luoi.count("2") > self.dnc["farm_thung"]: return duong\n        if self.kh and (viec == "noi" or dich == self.kh.get("o") or self.kh.get("k", 0)): return duong      # đang đi nối: thêm chỗ rẽ là trễ giờ bấm, giữ đường cũ\n'),
])
ap('duong_nc.py',[
('any(s < t + T and e > t - 0.6 * T for s, e in san.khoang[b])','any(s < t + T + 0.2 and e > t - T for s, e in san.khoang[b])'),
('    ô mới của lớp k phải sạch quanh giờ tới lớp k của đường cũ. Giờ tới','    ô mới của lớp k phải sạch từ một bước trước tới một bước + 0,2 s sau giờ tới lớp k của đường cũ (đường mới có thể rẽ nhiều hơn: chậm ~0,1 s). Giờ tới'),
])
print('ok')
