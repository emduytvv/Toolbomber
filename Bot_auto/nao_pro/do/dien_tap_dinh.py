"""diễn tập TẤT ĐỊNH để bắt lần dính / hết đường: cùng hạt ra cùng kết quả.   [NAO_CU=thư mục] python dien_tap_dinh.py HAT_TU HAT_DEN [giây = 60]"""
import sys, os, io, contextlib; D = os.path.dirname(os.path.abspath(__file__)); NP = os.path.join(os.environ["NAO_CU"], "nao_pro") if os.environ.get("NAO_CU") else os.path.join(D, ".."); sys.path[:0] = [NP]
import time as _time, dien_tap, nao_pro as np_, vong_noi
class DongHo:
    """nhịp càng về sau càng 'tốn giờ', tốc trôi đổi theo hạt để phủ cả lúc máy nhanh lẫn chậm"""
    n = 0; buoc = 25e-6
    def perf_counter(self): self.n += 1; return 1e6 + self.n * self.buoc
    def __getattr__(self, k): return getattr(_time, k)
if os.environ.get("VA_VAT") == "1" and not hasattr(dien_tap, "va_vat"): sys.exit("VA_VAT=1 nhung dien_tap.py cua ban nay (NAO_CU?) chua co luat va vat")
DH = DongHo(); np_.time = DH; vong_noi.time = DH
T = [0, 0, 0]; giay = float(sys.argv[3]) if len(sys.argv) > 3 else 60.0
for h in range(int(sys.argv[1]), int(sys.argv[2])):
    DH.n = 0; DH.buoc = (15e-6, 40e-6, 90e-6, 200e-6)[h % 4]; b = io.StringIO(); loi = ""
    try:
        with contextlib.redirect_stdout(b): d = dien_tap.chay(giay, h, True)
    except Exception as e: print("hat", h, "VANG LOI", repr(e), flush=True); T[2] += 1; continue
    T[0] += d["MINH_DINH"]; T[1] += d["pro_het_duong"]
    if d["MINH_DINH"] or d["pro_het_duong"]:
        L = b.getvalue().split("\n"); print("hat", h, "dinh", d["MINH_DINH"], "het duong", d["pro_het_duong"], flush=True)
        for n, l in enumerate(L):
            if "MINH_DINH" in l or "pro_het_duong" in l: print("\n".join("   " + x[:330] for x in L[max(0, n - 6):n + 1]), flush=True)
print("XONG", sys.argv[1], sys.argv[2], "dinh", T[0], "het duong", T[1], "vang", T[2], flush=True)
