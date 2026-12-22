import sys
R='/Users/duy/Toolbomber/Bot_auto/nao_pro/'
def ap(F,ds):
    s=open(R+F,encoding='utf-8').read()
    for a,b in ds:
        if s.count(a)!=1: sys.exit('%s KHONG KHOP %d: %r'%(F,s.count(a),a[:110]))
        s=s.replace(a,b)
    open(R+F,'w',encoding='utf-8').write(s)
ap('duong_nc.py',[
('if thu is None or thu(z[3], z[2], mot["mot_dx"] - mot["mot_tol"] <= ex * z[2]): return z[3], z[2], "mot_cot"','if thu is None or thu(z[3], z[2], mot["mot_dx"] - mot["mot_tol"] <= ex * z[2], c["dx_giu"][0] <= ex * z[2]): return z[3], z[2], "mot_cot"'),
('thu(moh[0], moh[1], abs(y - moh[0]) <= c["dy_giu"])','thu(moh[0], moh[1], abs(y - moh[0]) <= c["dy_giu"], ey >= dm["dy_san_giu"][0])'),
('thu(X, s, trên) (LUẬT 4) = thước PHÍM của chỗ bấm','thu(X, s, trên, đã ở khe) (LUẬT 3 + 4) = thước PHÍM của chỗ bấm; "đã ở khe" = chỉ nhích ra xa tia, không phải vào khe mới nên luật 3 không cấm'),
])
ap('nao_pro.py',[
('lambda X, s, tr: self._thu_khe(x, y, v, giu, hy if tr else 0 if X > x else 1, 0.0 if tr else abs(X - x), sach, dich)','lambda X, s, tr, o_khe=False: self._thu_khe(x, y, v, giu, hy if tr else 0 if X > x else 1, 0.0 if tr or o_khe else abs(X - x), sach, dich)'),
('lambda Y, d, tr: self._thu_khe(x, y, v, giu, hx if tr else 2 if Y > y else 3, 0.0 if tr else abs(Y - y), sach, dich)','lambda Y, d, tr, o_khe=False: self._thu_khe(x, y, v, giu, hx if tr else 2 if Y > y else 3, 0.0 if tr or o_khe else abs(Y - y), sach, dich)'),
])
print('ok')
