"""Chấm bản sửa nguy_pro.tinh so với nao/nguy.tinh (không đụng game).

    python nao_pro/kiem_nguy_sua.py sau --nhom [FILE ...]     chạy nao/kiem_nguy.py với bản sửa ("truoc" = bản gốc)
    python nao_pro/kiem_nguy_sua.py doi FILE ...              đếm nhịp não né đổi quyết định nếu dùng bản sửa, số nhịp lịch nguy khác, thời gian tính
"""
import copy, os, sys, time
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D); sys.path.insert(0, os.path.join(D, "..", "nao"))
import nguy, cua, mo_xe
import nguy_pro
from viec import BoNao
from ban import Ban
from tam import Tam
from kieu import SoDo
from doc import NguonPhatLai
GOC = nguy.tinh


def doi(f):
    so = SoDo(); ts = mo_xe.doc_json("thong_so_choi.json"); ng = NguonPhatLai(f, 0); b = Ban(so); tam = Tam(so); n1, n2 = BoNao(so, copy.deepcopy(ts), True), BoNao(so, copy.deepcopy(ts), True); g1 = None; n = khac = lich = 0; tg = [[], []]
    def do(k, h):
        def z(*a): t = time.perf_counter(); r = h(*a); tg[k].append(time.perf_counter() - t); return r
        return z
    a1, a2 = do(0, GOC), do(1, nguy_pro.tinh)
    while True:
        m = ng.lay()
        if m is None:
            if ng.het: break
            continue
        sks = b.cap_nhat(m); tam.cap_nhat(b, sks); nguy.tinh = a1; q1 = n1.quyet(b, tam, ng.s, sks, g1); nguy.tinh = a2; q2 = n2.quyet(b, tam, ng.s, sks, g1); g1 = q1.huong      # cùng hướng đang giữ: chỉ đo khác biệt do lịch nguy
        if q1.viec == "ngoai": continue
        n += 1; khac += (q1.huong, q1.space, q1.viec, q1.dich) != (q2.huong, q2.space, q2.viec, q2.dich); lich += [bool(k) for k in n1.san.khoang] != [bool(k) for k in n2.san.khoang] if hasattr(n1, "san") else 0
    p = lambda v, q: sorted(v)[int(len(v) * q)] * 1e3
    print(f"{os.path.basename(f)}: {n} nhịp, lịch khác ô {lich}, quyết định khác {khac} ({100 * khac / max(n, 1):.2f} %); tinh() p50 {p(tg[0], .5):.3f} → {p(tg[1], .5):.3f} ms, p99 {p(tg[0], .99):.3f} → {p(tg[1], .99):.3f} ms", flush=True)


if __name__ == "__main__":
    k = sys.argv.pop(1)
    if k == "doi": [doi(f) for f in sys.argv[1:]]
    else:
        if k == "sau": nguy.tinh = nguy_pro.tinh
        import kiem_nguy
        kiem_nguy.main()
