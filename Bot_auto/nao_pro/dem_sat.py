"""Đo CỰC SÁT: quả nối theo vòng HIỆN ra lúc gốc còn bao nhiêu giây (thật, theo lúc cụm nổ).   python dem_sat.py FILE.jsonl.gz ...   (chỉ đọc)
Ghép lệnh pro_vong_tha (k / K) với quả bóng hiện đúng ô trong 0,25 s sau đó (mạng trễ: nao_pro/dat_lo.py nới theo độ trễ của trận, hoặc đặt CUA_GHEP=giây). Quả CUỐI = quả cuối cùng thật sự thả của mỗi vòng."""
import gzip, json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "nao"))
from doc import NguonPhatLai
from ban import Ban
from kieu import SoDo


def mot(f, cua=0.25):
    L = []; o = None
    for l in gzip.open(f, "rt"):
        if '"sk":"pro_vong_tha"' in l: L.append(json.loads(l))
        elif '"sk":"pro_don"' in l and '"kieu":"vong' in l and L and "o" not in L[-1]: L[-1]["o"] = json.loads(l)["o"]
    ng = NguonPhatLai(f, 0); ban = Ban(SoDo()); B = {}
    while True:
        m = ng.lay()
        if m is None:
            if ng.het: break
            continue
        ban.cap_nhat(m)
        for b in ban.bong.values():
            if b.id not in B: B[b.id] = [b.t_dau, b.r * 15 + b.c, None]
            if b.mat and B[b.id][2] is None: B[b.id][2] = b.t_mat
    ra = []
    for d in L:
        z = min((b for b in B.values() if b[1] == d.get("o") and b[2] and -0.02 <= b[0] - d["t"] <= cua), key=lambda b: b[0], default=None)
        ra.append((d["k"], z[2] - z[0] if z else None))
    cuoi = [w for n, (k, w) in enumerate(ra) if w is not None and (n + 1 == len(ra) or ra[n + 1][0] <= k)]; return [w for _, w in ra if w is not None], cuoi


def in_(ten, a, c):
    a = sorted(a); c = sorted(c); n = len(a) or 1; nac = [0, .15, .2, .25, .3, .35, .4, .45, .5, .55, .6, .7, 9]
    print(f"{ten}: {len(a)} quả, từ mốc | " + " ".join(f"{x:.2f}: {sum(x <= w < y for w in a)}" for x, y in zip(nac, nac[1:])) + f" | trung vị {a[len(a) // 2] if a else 0:.2f} s | quả CUỐI: {len(c)} vòng, trung vị {c[len(c) // 2] if c else 0:.2f} s, <= 0,35 s: {100 * sum(w <= .35 for w in c) // max(len(c), 1)} %")


if __name__ == "__main__":
    A, C = [], []
    for f in sys.argv[1:]: a, c = mot(f, float(os.environ.get("CUA_GHEP", 0.25))); in_(os.path.basename(f)[9:15], a, c); A += a; C += c
    if len(sys.argv) > 2: in_("GỘP", A, C)
