"""PHÂN LOẠI GỐC MÚA bị bỏ trống (gốc đặt để farm tách riêng).   python loai_goc.py TRAN ...    cần bản ghi gọn (README)"""
import sys, os; from ban_cham import *; from khop import SX; from collections import Counter, defaultdict
CUA = float(os.environ.get("CUA_GHEP", .25))          # ghép lệnh pro_don với bóng hiện đúng ô trong ngần này giây (mạng trễ: dat_lo.py nới theo trận)
TEN = {"noi": "ĐƯỢC NỐI (có quả của mình hiện trong 0,9 s cuối)", "lay": "nổ SỚM vì lây cụm khác (không tới lượt nối)", "chet": "mình bị nhốt / gục / trận xong", "suat": "hết suất bóng", "ban": "bận: đang nối gốc khác / ra đòn món / chạm",
       "khong_duong": "không vòng nào tới kịp từ chỗ mình đứng", "khong_muc_tieu": "tới được nhưng không vòng nào có lợi ích (địch đã đi)", "cua": "có vòng có lợi ích mà cửa an toàn chặn", "khac": "có vòng có lợi ích mà không làm (chọn việc khác)"}
def goc_mua(tr):
    """[(sự kiện pro_don, id bóng)] của các quả múa"""
    dung = set(); ra = []
    for e in tr.ev:
        if e["sk"] != "pro_don": continue
        i = min((i for i, b in tr.B.items() if i not in dung and b[1] == e["o"] and -.02 <= b[0] - e["t"] <= CUA), key=lambda i: tr.B[i][0], default=None)
        if i is not None: dung.add(i); ra.append((e, i))
    return ra
def mot(tr, id_, don_id):
    b = tr.B[id_]; no = b[4]; cum = {i for i, z in tr.B.items() if abs(z[4] - no) < .05}
    if any(i != id_ and tr.B[i][3] and .03 < no - tr.B[i][0] < .9 for i in cum): return "noi", None
    if no - b[0] < 2.7: return "lay", None
    ms = [tr.mau(no - z) for z in (1.0, .9, .8, .7, .6, .5)]
    if any(m[3][9] or m[3][10] for m in ms): return "chet", None
    bo = set(); co = loi = False; het = 0; best = 0.0; cach = None
    for m in ms:
        c = Canh(tr, m[0], bo, {}); het += c.suat <= 0
        if c.suat <= 0: continue
        g = next((x for x in c.bom if x[0] == id_), None)
        if g is None: continue
        ds = vong_.tim(c.tt, toi_da=2, chi_goc=(g[3],), khien_sat=.33)
        if ds:
            co = True; d = vong_.Doan(c.tt, c.gia); x = max((d.loi_ich(v, d.dt(v)) for v in sorted(ds, key=d.so_bo)[-4:]), default=0.0); best = max(best, x)
    kh = min((buoc(m[2], [b[1]], 12).get(o_cua(m[3][0], m[3][1]), 13) for m in ms))
    ev = [e for e in tr.ev if no - 1.1 < e["t"] < no - .25]
    if het >= 4: return "suat", kh
    if not co: 
        k = "khong_duong"
    elif best < .08: return "khong_muc_tieu", kh
    elif any(e["sk"] == "pro_vong" and e.get("bac") in ("khong_co_o_tru", "may_bit_het_cua", "ep_goc", "bit_cua", "may_ke_sat", "du_mong", "may_canh_cua") for e in ev): k = "cua"
    else: k = "khac"
    if any(e["sk"] in ("pro_vong_tha", "pro_mon", "pro_kip_bam", "pro_luot_mo") or e["sk"] == "qd" and e["viec"] in ("cham", "dinh", "ra_kip", "nem", "nhay") for e in ev): return "ban", kh
    return k, kh
if __name__ == "__main__":
    T = Counter(); F = Counter(); K = defaultdict(list); P = defaultdict(lambda: [0, 0]); n = 0
    for f in sys.argv[1:]:
        tr = Tr(f); ds = goc_mua(tr); het = tr.T[-1]
        for e, i in ds:
            if tr.B[i][4] > het - .3: continue
            if e["kieu"] == "farm": F["noi" if mot(tr, i, None)[0] == "noi" else "khong"] += 1; continue
            if e["kieu"] != "mua": continue
            k, kh = mot(tr, i, None); T[k] += 1
            if kh is not None: K[k].append(kh)
            w = min(int(e.get("gan", 9)), 8); P[w][0] += 1; P[w][1] += k == "noi"
    s = sum(T.values()); print(len(sys.argv) - 1, "tran, goc mua", s, "| farm rieng:", dict(F))
    for k in TEN: print(f"  {TEN[k]:62s} {T[k]:4d} {100*T[k]/max(s,1):3.0f}%", "  cach goc gan nhat (o) tv", sorted(K[k])[len(K[k]) // 2] if K[k] else "")
    print("  ti le noi theo khoang cach may gan nhat luc tha:", {k: f"{v[1]}/{v[0]}" for k, v in sorted(P.items())})
