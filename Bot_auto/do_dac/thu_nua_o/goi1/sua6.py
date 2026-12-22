F='/Users/duy/Toolbomber/Bot_auto/nao_pro/nao_pro.py'; s=open(F,encoding='utf-8').read()
a='''            _, px, py = self.nham_cham
            if abs(px - x) + abs(py - y) < self.tsp["cham"]["gan_px"] + 10: return toi_diem(v, self.ts, x, y, px, py, giu)
'''
assert s.count(a)==1
s=s.replace(a,'''            _, px, py = self.nham_cham
            # GÓI 1 LUẬT 3 (060749 giây 156,29 trễ phím 1-3 nhịp: đường bảo RA ô kế rồi mới quay lại chạm, mà cứ giữ phím nhắm Ghost tới khi dư = 0 rồi dính; bản gốc cũng dính khi bắt đầu lệch nửa giây):
            # ô đang đứng sắp nổ, đường tới chỗ chạm phải vòng ra ngoài và dư < du_vao thì theo đường, không nhắm nữa
            ra = self.dno and self.dno.get("gio_than") and self.dang[1] == i0 != duong[0][0] and i0 in self.kq.sach and self.kq.du(i0) < self.dno["du_vao"]
            if not ra and abs(px - x) + abs(py - y) < self.tsp["cham"]["gan_px"] + 10: return toi_diem(v, self.ts, x, y, px, py, giu)
''')
open(F,'w',encoding='utf-8').write(s)
