F='/Users/duy/Toolbomber/Bot_auto/nao_pro/nao_pro.py'; s=open(F,encoding='utf-8').read()
a='''        kq = self.kq; self._khe_mong = can > 0 and not sach and (kq.du(dich) if kq is not None and dich in kq.sach else 0.0) < can / max(v, 60.0) + self.dno["du_vao"]
'''
assert s.count(a)==1
s=s.replace(a,'''        self._khe_mong = False
        if can > 0 and not sach:
            # dư = nhỏ hơn của dư đường và giờ còn lại của Ô ĐANG ĐỨNG: thân thấp >= 9 px thì San tính thân ở ô dưới, dư đường nhảy lên 2,2 s dù ô mình cháy sau 0,12 s (152905 giây 94,96: căn ngang phí ~100 ms rồi bí 95,21)
            kq = self.kq; du = kq.du(dich) if kq is not None and dich in kq.sach else 0.0
            du = min([du] + [a - self.now for a, b in self.san.khoang[o_cua(x, y)] if b > self.now])
            self._khe_mong = du < can / max(v, 60.0) + self.dno["du_vao"]
''')
open(F,'w',encoding='utf-8').write(s)
