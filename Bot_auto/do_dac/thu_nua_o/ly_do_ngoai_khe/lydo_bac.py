"""lo 27: moi bac thang (chay - nhich ngang < 24 px - chay tiep cung huong) va moi lan ROI khe: nao ghi ly do gi, co tia / may gan khong"""
import sys, json, bisect, collections
sys.path = [p for p in sys.path if 'scratchpad' not in p]; sys.path.insert(0, '/Users/duy/Toolbomber/Bot_auto/cham')
sys.path.insert(0, '/private/tmp/claude-501/s/072625228524/scratchpad/vuot_lib')
import do_buoc2 as d2, bang_diem as bd, importlib.util
sp = importlib.util.spec_from_file_location('doan_', '/private/tmp/claude-501/s/072625228524/scratchpad/vuot/doan_lib.py'); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
S = '/private/tmp/claude-501/s/072625228524/scratchpad/lydo/'
K = collections.defaultdict(collections.Counter); V = collections.defaultdict(collections.Counter); tong = collections.Counter(); T = 0.
for t in '095952 100307 100621'.split():
    N = json.load(open(S + t + '.json')); ts = [n[0] for n in N]
    vet = d2.doc(bd.file_(t))[0]; D = m.doan(vet)
    for a, b, c in zip(D, D[1:], D[2:]):
        if not (b[7] and c[7]): continue
        if a[2] == c[2] and a[3] == c[3] and b[2] != a[2] and b[4] < 24 and a[4] >= 6 and c[4] >= 6:
            tr, s = m.tren(*a[6], a[2]), m.tren(*b[6], a[2]); k = ('tren' if tr else 'ngoai') + '->' + ('tren' if s else 'ngoai')
            n = N[max(bisect.bisect_right(ts, b[0]) - 1, 0)]      # nhip nao luc bat dau nhich
            K[k][n[1]] += 1; V[k][n[2]] += 1; tong[k] += 1
for k in tong:
    print(k, tong[k]); print('   ly do:', K[k].most_common(9)); print('   viec :', V[k].most_common(7))
