import sys
R='/Users/duy/Toolbomber/Bot_auto/nao_pro/'
def ap(F,ds):
    s=open(R+F,encoding='utf-8').read()
    for a,b in ds:
        if s.count(a)!=1: sys.exit('%s KHONG KHOP %d: %r'%(F,s.count(a),a[:110]))
        s=s.replace(a,b)
    open(R+F,'w',encoding='utf-8').write(s)
ap('nao_pro.py',[
('''đã bấm quả 1; sắp đến hạn (dư giờ tới hộp bấm < hen_du).
        Không khi: hẹn còn xa, hoặc chạy thẳng tới tâm ô nối ngay bây giờ cũng đã quá giờ bấm muộn nhất (chắc lỡ)"""''','''đã bấm quả 1; sắp đến hạn = đi khe có thể trễ (dư < hen_du) MÀ đi giữa ô còn kịp.
        Không khi: hẹn còn xa, hoặc theo đường đang đi thì đi giữa ô cũng quá giờ bấm muộn nhất (về giữa không cứu được hẹn; đo 22/12: ~45 % số nhịp có hẹn là như vậy)"""'''),
('''        cx, cy = tam_px(o); han = con + self.tsp["vong"]["tre_nhat"]
        if max(0.0, abs(x - cx) + abs(y - cy) - (O_PX - 2 * self.tsp["bien_space"])) / max(v, 60.0) > han: return False
        return self.now + con - toi - dm["noi_du"] < dm["hen_du"]
''','''        if self._gio_hop(duong, i0, x, y, v, giu, 0) > self.now + con + self.tsp["vong"]["tre_nhat"]: return False      # lac quan cho đi giữa ô (không trừ noi_du), dè dặt cho đi khe
        return self.now + con - toi - dm["noi_du"] < dm["hen_du"]
'''),
('''    def _gio_hop(self, duong, i0, x, y, v, giu):
        """giờ tới hộp bấm của ô nối theo đường đang đi, gồm rẽ + trôi (công thức ở _tra_vong) | None: không biết"""''','''    def _gio_hop(self, duong, i0, x, y, v, giu, rl=None):
        """giờ tới hộp bấm của ô nối theo đường đang đi, gồm rẽ + trôi (công thức ở _tra_vong) | None: không biết. rl = số lần đổi trục vì vào + ra làn (None: dno.re_lan; 0 = đi giữa ô)"""'''),
('''        rl = self.dno.get("re_lan", 2)
''','''        rl = self.dno.get("re_lan", 2) if rl is None else rl
'''),
])
ap('duong_nc.py',[('''HOẶC sắp đến hạn
                                      # (giờ bấm - giờ tới hộp bấm gồm rẽ + trôi + noi_du < hen_du). Hẹn xa hơn, hay chắc chắn đã lỡ, thì không lái (đi khe như không có hẹn)
''','''HOẶC sắp đến hạn
                                      # (giờ tới hộp bấm gồm rẽ + trôi: đi khe còn dư < hen_du mà đi giữa ô thì kịp). Hẹn xa hơn, hay đi giữa ô cũng không kịp, thì không lái (đi khe như không có hẹn)
''')])
print('ok')
