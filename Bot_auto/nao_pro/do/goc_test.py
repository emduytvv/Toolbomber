"""chấm CHỌN Ô GỐC bằng code thật (nao_pro/goc.py + công thức phạt đường đi của nao_pro) trên phần trận giữ lại.  python goc_test.py DL_TEST.pkl"""
from goc_re3 import *; import goc
M_ = json.load(open(R + "/nao_pro/thong_so_pro.json"))["mua"]
def f_code(r):
    z = goc.Luoi.lay(r["luoi"]); p = z.lan([(o_cua(d[1], d[2]), d[4], d[3], r["gia"].get(d[0], 1)) for d in r["dich"]], M_["goc_giay"]); ra = {}; t = r["now"]
    for o, b, y, c in r["uv"]:
        q = b * 40 / r["v"]; no = t + q + .085 + NO; g = z.diem(p, o, min(r["suc"], 14)) * M_["goc_he"]
        if g < .2 or any(t + q < x[2] < no - .25 and phu_m(r["luoi"], x[0], x[1]) >> o & 1 for x in r["bom"]): g = 0
        ra[o] = min(g, 2.0) / (q + M_["goc_q"] + .6)
    return ra
if __name__ == "__main__":
    RR = pickle.load(open(sys.argv[1], "rb")); bo = [r for r in RR if max(f_code(r).values()) <= 0]; print("luc mua", len(RR), "cach moi KHONG tha", len(bo), "(Y o bot da chon o cac luc do: %.2f)" % (sum(next((y for o, b, y, c in r["uv"] if o == r["o"]), 0) for r in bo) / max(len(bo), 1)))
    con = [r for r in RR if max(f_code(r).values()) > 0]
    for ten, f in (("ô bot đã chọn", lambda r: f_that(r) or f_bua(r)), ("chọn bừa", f_bua), ("CODE MỚI", f_code)): bc(con, ten, f); danh_gia(con, "   " + ten, f)
    for nhom in (["150437", "150751", "232433", "232748"],): z = [r for r in con if r["f"] in nhom]; print("rieng 4 tran gan nhat"); bc(z, "ô bot đã chọn", lambda r: f_that(r) or f_bua(r)); bc(z, "CODE MỚI", f_code)
