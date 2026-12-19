"""Đọc bộ nhớ game qua dylib (socket /tmp/sacnuoc_bonho_<pid>.sock): CHỈ ĐỌC (người dùng chốt 18/12/2026, Bot_auto/bo_nho/GHI_CHU.md).

Dò kiểu Cheat Engine:
  bo_nho.py PID vung                      các vùng nhớ đọc được (tổng MB)
  bo_nho.py PID anh                       game + thư viện đã nạp (địa chỉ gốc)
  bo_nho.py PID tim GIA_TRI [--kieu i32|i16|i8|f32|f64] [--ten T]   quét vùng GHI ĐƯỢC, lưu danh sách địa chỉ vào dot_T.npy
  bo_nho.py PID loc GIA_TRI [--ten T]     đọc lại các địa chỉ đã lưu, giữ chỗ bằng GIA_TRI mới
  bo_nho.py PID loc doi|giu|tang|giam [--ten T]   giá trị chưa biết: giữ chỗ đổi / không đổi / tăng / giảm so với lần trước
  bo_nho.py PID xem [--ten T] [--n 30]    in địa chỉ còn lại + giá trị hiện tại
  bo_nho.py PID chuoi "CHU"               tìm chuỗi UTF-8 trong mọi vùng đọc được
  bo_nho.py PID doc HEX N                 in N byte ở địa chỉ HEX (hex dump)
Chạy bằng ~/SacNuocAutoClick/.venv/bin/python (numpy).
"""
import os, socket, struct, sys
import numpy as np

THU_MUC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "do")
KIEU = {"i32": "<i4", "i16": "<i2", "i8": "<i1", "f32": "<f4", "f64": "<f8", "u32": "<u4"}
KHOI = 1 << 20


class BoNho:
    def __init__(self, pid):
        self.pid = pid
        self.s = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
        self.s.connect(f"/tmp/sacnuoc_bonho_{pid}.sock")
        self.f = self.s.makefile("rb")

    def _dong(self, lenh):
        self.s.sendall(lenh.encode() + b"\n")
        out = []
        while True:
            d = self.f.readline().decode(errors="replace").rstrip("\n")
            if d == "het" or d == "": return out
            out.append(d)

    def vung(self, chi_ghi=False):
        """[(địa chỉ, cỡ, prot)]; prot bit 1 = đọc, 2 = ghi, 4 = chạy"""
        v = [(int(a, 16), int(n), int(p)) for a, n, p in (x.split() for x in self._dong("vung"))]
        return [x for x in v if x[2] & 2] if chi_ghi else v

    def anh(self):
        out = []
        for x in self._dong("anh"):
            a, tr, ten = x.split(" ", 2)
            out.append((int(a, 16), int(tr, 16), ten))
        return out

    def doc(self, dia_chi, n):
        """bytes hoặc None (trang không đọc được)"""
        self.s.sendall(f"doc {dia_chi:x} {n}\n".encode())
        k = struct.unpack("<q", self.f.read(8))[0]
        if k < 0: return None
        return self.f.read(k)

    def doc_vung(self, a, n):
        """đọc cả vùng theo khối 1 MiB; khối hỏng thì thử từng trang 16 KiB; yield (địa chỉ, bytes)"""
        x = a
        while x < a + n:
            k = min(KHOI, a + n - x)
            b = self.doc(x, k)
            if b is not None: yield x, b
            else:
                for y in range(x, x + k, 16384):
                    bb = self.doc(y, min(16384, x + k - y))
                    if bb is not None: yield y, bb
            x += k


def _luu(ten, kieu, dia_chi, gia_tri):
    os.makedirs(THU_MUC, exist_ok=True)
    np.save(os.path.join(THU_MUC, f"dot_{ten}.npy"), dia_chi)
    np.save(os.path.join(THU_MUC, f"gt_{ten}.npy"), gia_tri)
    open(os.path.join(THU_MUC, f"kieu_{ten}.txt"), "w").write(kieu)


def _nap(ten):
    dc = np.load(os.path.join(THU_MUC, f"dot_{ten}.npy"))
    gt = np.load(os.path.join(THU_MUC, f"gt_{ten}.npy"))
    kieu = open(os.path.join(THU_MUC, f"kieu_{ten}.txt")).read().strip()
    return dc, gt, kieu


def tim(bn, gia_tri, kieu, ten):
    dt = np.dtype(KIEU[kieu]); v = dt.type(gia_tri)
    ds, tong = [], 0
    for a, n, p in bn.vung(chi_ghi=True):
        for x, b in bn.doc_vung(a, n):
            tong += len(b)
            m = len(b) // dt.itemsize * dt.itemsize
            arr = np.frombuffer(b[:m], dtype=dt)
            idx = np.nonzero(arr == v)[0]
            if len(idx): ds.append(x + idx.astype(np.uint64) * dt.itemsize)
    dc = np.concatenate(ds).astype(np.uint64) if ds else np.zeros(0, np.uint64)
    _luu(ten, kieu, dc, np.full(len(dc), v, dtype=dt))
    print(f"quét {tong / 1e6:.0f} MB, thấy {len(dc)} chỗ = {gia_tri} ({kieu}); lưu '{ten}'")


def doc_lai(bn, dc, kieu):
    """đọc lại giá trị ở các địa chỉ (gom theo trang cho nhanh); chỗ không đọc được -> nan / giữ mask"""
    dt = np.dtype(KIEU[kieu])
    gt = np.zeros(len(dc), dtype=dt); ok = np.zeros(len(dc), bool)
    if not len(dc): return gt, ok
    # gom theo khối 16 KiB liền nhau rồi đọc 1 lần mỗi dải (tối đa 1 MiB); dc đã sắp xếp tăng dần
    thu_tu = np.argsort(dc, kind="stable"); ds = dc[thu_tu].astype(np.int64)
    trang = ds // 16384
    i = 0; n = len(ds)
    while i < n:
        t0 = int(trang[i]); j = int(np.searchsorted(trang, t0 + KHOI // 16384, side="left"))
        a0 = t0 * 16384; hi = int(ds[j - 1]) + dt.itemsize
        b = bn.doc(a0, hi - a0)
        if b is None:  # dải có trang hỏng: đọc từng trang
            for t in np.unique(trang[i:j]):
                k0 = int(np.searchsorted(trang, t, "left")); k1 = int(np.searchsorted(trang, t, "right"))
                bb = bn.doc(int(t) * 16384, 16384 + dt.itemsize)
                if bb is None: continue
                arr = np.frombuffer(bb, dtype=np.uint8)
                off = ds[k0:k1] - int(t) * 16384
                v = np.stack([arr[off + q] for q in range(dt.itemsize)], 1).copy().view(dt).ravel()
                gt[thu_tu[k0:k1]] = v; ok[thu_tu[k0:k1]] = True
        else:
            arr = np.frombuffer(b, dtype=np.uint8)
            off = ds[i:j] - a0
            v = np.stack([arr[off + q] for q in range(dt.itemsize)], 1).copy().view(dt).ravel()
            gt[thu_tu[i:j]] = v; ok[thu_tu[i:j]] = True
        i = j
    return gt, ok


def loc(bn, dieu_kien, ten):
    dc, cu, kieu = _nap(ten)
    moi, ok = doc_lai(bn, dc, kieu)
    if dieu_kien == "doi": m = moi != cu
    elif dieu_kien == "giu": m = moi == cu
    elif dieu_kien == "tang": m = moi > cu
    elif dieu_kien == "giam": m = moi < cu
    else: m = moi == np.dtype(KIEU[kieu]).type(float(dieu_kien) if kieu.startswith("f") else int(dieu_kien))
    m &= ok
    _luu(ten, kieu, dc[m], moi[m])
    print(f"lọc '{dieu_kien}': {len(dc)} -> {int(m.sum())} chỗ")


def xem(bn, ten, n):
    dc, _, kieu = _nap(ten)
    gt, ok = doc_lai(bn, dc[:n], kieu)
    vung = bn.vung()
    for a, v, k in zip(dc[:n], gt, ok):
        nhan = next((f"vùng {x:x}+{int(a) - x:x} prot {p}" for x, s, p in vung if x <= int(a) < x + s), "?")
        print(f"{int(a):x}  {v if k else '(không đọc được)'}  {nhan}")
    print(f"tổng {len(dc)} chỗ")


def chuoi(bn, chu):
    can = chu.encode("utf-8"); dem = 0
    for a, n, p in bn.vung():
        for x, b in bn.doc_vung(a, n):
            i = b.find(can)
            while i >= 0:
                print(f"{x + i:x} prot {p}: {b[max(0, i - 16):i + len(can) + 16]!r}"); dem += 1
                if dem >= 50: return
                i = b.find(can, i + 1)
    print(f"thấy {dem} chỗ")


def main(a):
    if len(a) < 2: print(__doc__); return
    pid, lenh, a = int(a[0]), a[1], a[2:]
    def opt(k, md):
        return a[a.index(k) + 1] if k in a else md
    ten, kieu = opt("--ten", "mac_dinh"), opt("--kieu", "i32")
    bn = BoNho(pid)
    if lenh == "vung":
        v = bn.vung()
        g = [x for x in v if x[2] & 2]
        print(f"{len(v)} vùng đọc được, {sum(x[1] for x in v) / 1e6:.0f} MB; ghi được {len(g)} vùng, {sum(x[1] for x in g) / 1e6:.0f} MB")
    elif lenh == "anh":
        for x, tr, t in bn.anh()[:15]: print(f"{x:x} trượt {tr:x} {t}")
    elif lenh == "tim": tim(bn, float(a[0]) if kieu.startswith("f") else int(a[0]), kieu, ten)
    elif lenh == "loc": loc(bn, a[0], ten)
    elif lenh == "xem": xem(bn, ten, int(opt("--n", "30")))
    elif lenh == "chuoi": chuoi(bn, a[0])
    elif lenh == "doc":
        b = bn.doc(int(a[0], 16), int(a[1]))
        if b is None: print("không đọc được")
        else:
            for i in range(0, len(b), 16):
                print(f"{int(a[0], 16) + i:x}  {b[i:i + 16].hex(' ')}")
    else: print(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
