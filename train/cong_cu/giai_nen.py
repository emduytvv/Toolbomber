#!/usr/bin/env python
"""Doc / giai nen goi BVPK1 cua game (CHI DOC file game, khong ghi vao thu muc game).

Dinh dang (do 15/12/2026):
  "BVPK1"            5 byte
  so_muc             uint32 little-endian
  moi muc:           ten_dai uint16 LE | ten (utf-8) | offset uint32 LE | kich_thuoc uint32 LE
  vung du lieu       bat dau ngay sau bang muc; offset tinh tu dau vung du lieu
  du lieu moi muc    MA HOA (do 15/12/2026): byte tho khong phai PNG / json, entropy ~8,0; keystream khac
                     nhau tung file (XOR voi PNG header cho 16 byte khac nhau moi file). CHUA giai ma.
                     Neu sau nay biet cach giai ma thi them vao ham lay().

Dung:
  giai_nen.py --liet_ke FILE.dat [--loc mau]
  giai_nen.py --giai FILE.dat [--loc mau] [--ra THU_MUC]
  giai_nen.py --muc_luc            (ghi MUC_LUC.txt cho moi *.dat)
--loc: chuoi con (khong phan biet hoa thuong) hoac nhieu mau cach nhau dau phay.
"""
import argparse, os, struct, sys, zlib

DATA = os.path.expanduser("~/Library/Application Support/BoomViet/data")
GOC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "du_lieu", "game_goc")


def doc_muc(f):
    """Tra ve (danh sach (ten, off, size), vi_tri_bat_dau_du_lieu)."""
    f.seek(0)
    if f.read(5) != b"BVPK1":
        raise ValueError("khong phai BVPK1")
    n = struct.unpack("<I", f.read(4))[0]
    muc = []
    for _ in range(n):
        dai = struct.unpack("<H", f.read(2))[0]
        ten = f.read(dai).decode("utf-8", "replace")
        off, size = struct.unpack("<II", f.read(8))
        muc.append((ten, off, size))
    return muc, f.tell()


def lay(f, goc, off, size):
    f.seek(goc + off)
    b = f.read(size)
    if b[:4] in (b"\x89PNG", b"\xff\xd8\xff\xe0") or b[:1] in (b"{", b"["):
        return b
    try:
        return zlib.decompress(b)
    except Exception:
        return b


def nhan_ra(b):
    return b[:4] == b"\x89PNG" or b[:1] in (b"{", b"[") or b[:3] == b"ID3" or b[:4] in (b"OggS", b"RIFF")


def khop(ten, mau):
    if not mau:
        return True
    return any(m.lower() in ten.lower() for m in mau.split(","))


def duong_dan(p):
    return p if os.path.exists(p) else os.path.join(DATA, p)


def liet_ke(p, mau):
    with open(duong_dan(p), "rb") as f:
        muc, goc = doc_muc(f)
    for ten, off, size in muc:
        if khop(ten, mau):
            print(f"{size:9d} {ten}")
    return muc


def giai(p, mau, ra=None, tho=False):
    p = duong_dan(p)
    goi = os.path.splitext(os.path.basename(p))[0]
    ra = ra or os.path.join(GOC, goi)
    d = bo = 0
    with open(p, "rb") as f:
        muc, goc = doc_muc(f)
        for ten, off, size in muc:
            if not khop(ten, mau):
                continue
            dich = os.path.normpath(os.path.join(ra, ten))
            if not dich.startswith(os.path.normpath(ra) + os.sep):
                continue  # chan ten doc hai
            b = lay(f, goc, off, size)
            if not tho and not nhan_ra(b):
                bo += 1
                continue
            os.makedirs(os.path.dirname(dich), exist_ok=True)
            with open(dich, "wb") as g:
                g.write(b)
            d += 1
    print(f"giai {d} file -> {ra}")
    if bo:
        print(f"BO QUA {bo} file vi du lieu van ma hoa (khong ra PNG / json); them --tho de ghi byte tho")


def muc_luc():
    os.makedirs(GOC, exist_ok=True)
    dong = []
    for fn in sorted(os.listdir(DATA)):
        if not fn.endswith(".dat"):
            continue
        try:
            with open(os.path.join(DATA, fn), "rb") as f:
                muc, _ = doc_muc(f)
        except Exception as e:
            dong.append(f"== {fn}: loi {e}\n")
            continue
        dem = {}
        for ten, _, size in muc:
            k = "/".join(ten.split("/")[:3]) if ten.count("/") >= 3 else "/".join(ten.split("/")[:-1])
            c = dem.setdefault(k, [0, 0]); c[0] += 1; c[1] += size
        dong.append(f"== {fn}: {len(muc)} file, {len(dem)} thu muc\n")
        for k, (c, s) in sorted(dem.items()):
            dong.append(f"   {c:6d} file {s/1e6:8.2f} MB  {k}\n")
    out = os.path.join(GOC, "MUC_LUC.txt")
    open(out, "w").writelines(dong)
    print("ghi", out)


if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("--liet_ke"); a.add_argument("--giai"); a.add_argument("--loc", default="")
    a.add_argument("--ra"); a.add_argument("--tho", action="store_true"); a.add_argument("--muc_luc", action="store_true")
    r = a.parse_args()
    if r.liet_ke: liet_ke(r.liet_ke, r.loc)
    elif r.giai: giai(r.giai, r.loc, r.ra, r.tho)
    elif r.muc_luc: muc_luc()
    else: a.print_help()
