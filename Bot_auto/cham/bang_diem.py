"""Chấm bản ghi, không gọi não, không tạo bản gọn.

    python cham/bang_diem.py --lo do_dac/ban_ghi/lo_A.json [--lo lo_B.json]
    python cham/bang_diem.py --cu 060434 060749 --moi 232433 232748 091251 --tung-tran
    python cham/bang_diem.py FILE... [--json RA.json]

BN = suy từ bản ghi bộ nhớ. GH = ghép lệnh với bằng chứng BN. TK = tự khai.
Chỉ lô đầy đủ, xác minh được hai bản, mới được quyết định.
"""
import argparse
import gzip
import hashlib
import json
import math
import re
import statistics
import sys
import zlib
from collections import Counter, defaultdict
from pathlib import Path

D = Path(__file__).resolve().parent
BG = D.parent / "do_dac" / "ban_ghi"
sys.path[:0] = [str(D), str(BG.parent)]
import sach_mang
from ghi import TRUONG

TEN_MON = {"spring": "Lò xo", "tshield": "Khiên đội", "shield": "Khiên", "shieldplus": "Khiên Plus", "glue": "Keo dính", "remote": "Bóng điều khiển", "pin": "Đinh bẫy", "dart": "Phi tiêu",
           "ginseng": "Nhân sâm", "needle": "Kim", "needleplus": "Kim Plus", "cneedle": "Kim đôi", "drill": "Khoan", "radar": "Radar", "scanner": "Kính soi", "trap": "Bẫy chuột", "banana": "Vỏ chuối",
           "hbomb": "Bóng tàng hình", "autoshield": "Khiên tự động", "cautoshield": "Khiên tự động đôi", "sginseng": "Siêu nhân sâm"}
KHIEN_TAY = ("shield", "shieldplus", "tshield")
KIM = ("needle", "needleplus", "cneedle")
MON_DANH = {"dinh": "pin", "nem": "dart", "kip": "remote"}
DAU_TRAN = ("ginseng", "drill", "radar", "scanner", "sginseng")
AUTO = ("autoshield", "cautoshield")
HUONG = ((-1, 0), (0, -1), (1, 0), (0, 1))
NGUON = {"minh": "mình", "may": "máy", "chung": "chung", "moi": "mồi", "khong_ro": "chưa rõ"}


def file_(ten):
    p = Path(ten).expanduser()
    if p.is_file():
        return p.resolve()
    if not re.fullmatch(r"[0-9]{6}", str(ten)):
        raise ValueError(f"không thấy tệp {p}")
    ds = list(BG.glob(f"????????_{ten}_pro.jsonl.gz"))
    if len(ds) != 1:
        raise ValueError(f"{ten} khớp {len(ds)} tệp. Cần đường dẫn đầy đủ.")
    return ds[0].resolve()


def o(x, y):
    return int(y // 40) * 15 + int(x // 40)


def cach(i, j):
    return abs(i % 15 - j % 15) + abs(i // 15 - j // 15)


def phu(luoi, i, tam):
    v = {i}
    for dc, dr in HUONG:
        c, r = i % 15, i // 15
        for _ in range(tam or 8):
            c, r = c + dc, r + dr
            if not (0 <= c < 15 and 0 <= r < 13) or luoi[r * 15 + c] != "0":
                break
            v.add(r * 15 + c)
    return v


def dien_tich(x, y, vung):
    tong = 0.
    for i in set(vung):
        a, b = i % 15 * 40, i // 15 * 40
        dx = min(x + 16, a + 40) - max(x - 16, a)
        dy = min(y + 19, b + 40) - max(y + 4, b)
        tong += max(0, dx) * max(0, dy)
    return tong


def tia_song(ds, tho):
    # tho_tia là thay đổi theo (c, r, loại, hướng). Giây còn lấy ở tia từng mẫu.
    for c, r, giay, loai, h in ds:
        if giay > .25 and tho.get((c, r, loai, h)) == 0:
            yield r * 15 + c, loai, h


def mau(f, dau):
    """Đọc đến EOF thật để lỗi gzip, JSON hoặc tệp bị cắt không thành số 0."""
    s = {}
    with gzip.open(f, "rb") as doc:
        for dong in doc:
            dau.update(dong)
            d = json.loads(dong)
            if "phim" in d or "sk" in d:
                yield s, d
                continue
            if "nguoi" in d:
                d["nguoi"] = [dict(zip(TRUONG, n)) for n in d["nguoi"]]
            s.update(d)
            yield s, d


class San:
    """Theo dõi lần hiện, mất và tia thực. Một tâm nổ tức thì có thể không có ID bóng."""
    def __init__(self):
        self.bong = {}
        self.cu = {}
        self.tam = []
        self.tia = {}
        self.thieu_nt = False
        self.nt = {}
        self.kieu = {}
        self.kip = set()

    def doc(self, s, d):
        t, g = s["t"], s["gio"]
        for k, raw in d.get("tho_tia", {}).items():
            key = tuple(map(int, k.split(",")))
            data = bytes.fromhex(raw)
            self.nt[key] = data[0x31]
            if key[2] == 0:
                self.kieu[key[1]*15+key[0]] = 0 < data[0x2f] < 24
        for k, raw in d.get("tho_bong", {}).items():
            if bytes.fromhex(raw)[0x5c]:
                self.kip.add(int(k))
        if "tia" in d and any((c,r,l,h) not in self.nt for c,r,_,l,h in d["tia"]):
            self.thieu_nt = True
        song = set(tia_song(s["tia"], self.nt))
        vung = {i for i, _, _ in song}
        moi = {b[0]: b for b in s["bong"]}
        mat = {}
        for id_ in self.cu.keys() - moi.keys():
            b = self.bong[id_]
            b.update(mat=t, no=g)
            mat[b["o"]] = b
        for id_ in moi.keys() - self.cu.keys():
            _, c, r, _, bay, pw, kieu, *_ = moi[id_]
            i = r * 15 + c
            v = phu(s["luoi"], i, pw)
            cu = set(vung)
            for j, a, z, _, _, tam, *_ in moi.values():
                if j != id_:
                    cu.update(phu(s["luoi"], z * 15 + a, tam))
            may = {o(n["x2"], n["y2"]) for n in s["nguoi"] if not n["minh"] and n["song"]
                   and not (n["nhot"] or n["khien"] or n["bat_tu"] or n["guc"])}
            self.bong[id_] = dict(id=id_, t=t, hien=g, dat=i, o=i, minh=bool(kieu), pw=pw,
                                  phu=bool((v - cu) & may), cu=bool(v & may & cu))
        for j, c, r, *_ in moi.values():
            self.bong[j]["o"] = r * 15 + c
        self.cu = moi
        # Ghi cả tâm của Đinh đặt và nổ giữa hai mẫu. Không tự tạo ID cho nó.
        them = song - self.tia.keys()
        for i, loai, h in sorted(them):
            if loai == 0:
                b = mat.get(i)
                tam = dict(o=i, t=t, gio=g, id=b and b["id"], minh=b and b["minh"],
                           kieu=self.kieu.get(i), tia={}, dot_tia=[],
                           vung=phu(s["luoi"], i, (b and b["pw"]) or 14), het=[15]*4)
                self.tam.append(tam)
        ht = {}
        for k in sorted(song):
            if k in self.tia:
                ht[k] = self.tia[k]
            else:
                i, loai, h = k
                ht[k] = []
                uv = []
                for a in reversed(self.tam):
                    if t - a["t"] > .65:
                        break
                    j = a["o"]
                    if not loai:
                        if j != i or a["t"] != t:
                            continue
                    else:
                        dc, dr = HUONG[h]
                        n = cach(i, j)
                        if not n or (i % 15 - j % 15, i // 15 - j // 15) != (dc*n, dr*n):
                            continue
                        if n > a["het"][h] or i not in a["vung"] or abs(t - a["t"] - (n-1)/30) > .15:
                            continue
                    uv.append(a)
                if loai == 2 and uv:
                    # Tia cùng hướng có thể chồng nhau. Một đầu mút chỉ thuộc
                    # đợt lan tới đây, không cắt các tia khác đi qua sau đó.
                    def lech(a):
                        return abs(t - a["t"] - (cach(i, a["o"])-1)/30)
                    gan = min(map(lech, uv))
                    uv = [a for a in uv if lech(a) <= gan + 1/60]
                    if len(uv) == 1:
                        a = uv[0]
                        if a["id"] is None or not self.bong[a["id"]]["pw"]:
                            a["het"][h] = min(cach(i, a["o"]), a["het"][h])
                for a in uv:
                    khoang = [t, t]
                    a["tia"][i] = khoang
                    # Một ô có thể cháy nhiều đợt hoặc từ nhiều hướng.
                    a["dot_tia"].append((i, khoang))
                    ht[k].append(khoang)
            for khoang in ht[k]:
                khoang[1] = t
        self.tia = ht
        return vung

    def cum_no(self):
        """Chỉ nối tâm nếu tia của quả trước tới tâm sau, trong cùng đợt mất bóng."""
        for a in self.tam:
            a["noi"] = [b for b in self.tam if b is not a and abs(a["t"] - b["t"]) < .05
                        and b["o"] in a["tia"]]
        for a in self.tam:
            ds = [a]
            thay = {id(a)}
            for z in ds:
                for b in z["noi"]:
                    if id(b) not in thay and abs(b["t"] - a["t"]) < .05:
                        thay.add(id(b))
                        ds.append(b)
            a["cum_tam"] = ds  # Giữ cả tâm tức thì không có ID.
            a["cum"] = {b["id"] for b in ds if b["id"] is not None}
            a["lay"] = False
            if a["id"] is not None:
                self.bong[a["id"]]["cum"] = sorted(a["cum"])
        for a in self.tam:
            if a["minh"] is not False or a["t"] - self.bong[a["id"]]["t"] >= 2.85:
                continue
            a["lay"] = any(b["minh"] and a["id"] in b["cum"] and
                           self.bong[b["id"]]["t"] < self.bong[a["id"]]["t"] for b in self.tam)


def tiep_xuc(n, ds):
    # Chưa có ID người hạ. Chỉ ghi bên chạm nếu đúng một bên ở sát khi gục.
    ben = {m["minh"] for m in ds if m is not n and m["song"] and not (m["guc"] or m["nhot"])
           and math.hypot(n["x2"] - m["x2"], n["y2"] - m["y2"]) <= 32}
    return "minh" if ben == {True} else "may" if ben == {False} else "khong_ro"


class DinhCu:
    """Cùng mẫu, đồng hồ máy và cửa sổ với dat_lo.bang. Tách khỏi phép ghép món."""
    def __init__(self):
        self.nhot, self.bat, self.tay = [], [], []
        self.auto = 0
        self.me = self.cu_auto = self.cu_tay = None

    def them(self, s, me):
        if me is None:
            self.me = None
            return
        if s.get("xong") or not .05 <= s["gio"] < 179.9:
            return
        t, tui = s["t"], s.get("tui") or {}
        a = tui.get("autoshield")
        if a is not None:
            if self.cu_auto is not None:
                self.auto += max(0, self.cu_auto - a)
            self.cu_auto = a
        if tui:
            tay = sum(tui.get(k) or 0 for k in KHIEN_TAY)
            if self.cu_tay is not None and tay < self.cu_tay:
                self.tay.append(t)
            self.cu_tay = tay
        if self.me is not None and not me["guc"]:
            if me["nhot"] and not self.me["nhot"]:
                self.nhot.append(t)
            if me["khien"] and (not self.me["khien"] or
                   (me["khien_ms"] or 0) > (self.me["khien_ms"] or 0) + 500):
                self.bat.append(t)
        self.me = me

    def dem(self):
        bat = sum(not any(-1 <= z-t <= 1.5 for z in self.tay)
                  and not any(0 <= z-t <= .5 for z in self.nhot) for t in self.bat)
        return len(self.nhot), max(bat, self.auto)


def doc_tho(f):
    san = San()
    dau = hashlib.sha256()
    ds, sk, dung, guc, khien = [], [], [], [], []
    bao_ve, dang_che = [], {}
    nhat = {}
    cu, dang, tui, mang = {}, {}, {}, {}
    loi = set()
    cu_dinh = DinhCu()
    thieu_tui = []
    khoa_tui = set()
    tong = bom = yen = lien = dai = gio = 0.
    truoc = me_id = vao = None
    xong = False
    for s, d in mau(f, dau):
        if "sk" in d:
            if d["sk"] == "vao_tran":
                if vao:
                    loi.add("nhiều trận trong tệp")
                vao = d
                tui = {k:v for k,v in (d.get("tui") or {}).items() if k in TEN_MON and type(v) is int}
                khoa_tui.update(tui)
                mang.update(dict.fromkeys(k for k in d.get("o_do") or [] if k in TEN_MON))
            if d["sk"].startswith("pro_"):
                sk.append(d)
            continue
        if xong or "phim" in d or s.get("man") != 4 or not s.get("nguoi"):
            continue
        g, t, ns = s["gio"], s["t"], s["nguoi"]
        me = next((n for n in ns if n["minh"]), None)
        cu_dinh.them(s, me)
        if me is None or not s.get("luoi"):
            continue
        if not cu and g > .5:
            loi.add("thiếu đầu trận")
        if len(ns) != 5 or sum(bool(n["minh"]) for n in ns) != 1 or any(
                not n["minh"] and not (n["ma"] or "").startswith("N") for n in ns):
            loi.add("có người lạ hoặc thiếu máy")
        if me_id and (me_id != me["id"] or cu.keys() != {n["id"] for n in ns}):
            loi.add("đổi người trong trận")
        me_id = me["id"]
        xong = bool(s["xong"])
        if not xong:
            gio = g
        if g > 0 or vao:
            mau_tui = s.get("tui") or {}
            if "tui" in d:
                thieu = khoa_tui - {k for k,v in mau_tui.items() if type(v) is int}
                if thieu or not mau_tui:
                    thieu_tui.append(g)
                tang = [k for k,v in mau_tui.items() if k in tui and type(v) is int and v > tui[k]]
                if tang:
                    nhat[t] = tang
            for k, v in mau_tui.items():
                if k not in TEN_MON or type(v) is not int:
                    continue
                if v > 0:
                    mang[k] = None
                if g > 0:
                    for _ in range(tui.get(k, v) - v):
                        dung.append(dict(mon=k, gio=g, t=t))
                tui[k] = v
                khoa_tui.add(k)
        vung = san.doc(s, d)
        for n in ns:
            i = n["id"]
            p = cu.get(i)
            if not n["minh"] and n["song"] and not n["guc"] and (n["khien"] or n["bat_tu"]):
                if i not in dang_che:
                    dang_che[i] = []
                    bao_ve.append((i, dang_che[i]))
                dang_che[i].append((t, n["x2"], n["y2"]))
            else:
                dang_che.pop(i, None)
            if not p or p["guc"] or not p["song"]:
                continue
            chet = n["guc"] or not n["song"]
            x, y = (n["x"], n["y"]) if n["minh"] else (n["x2"], n["y2"])
            vi_tri = dict(t=t, gio=g, ai=i, minh=n["minh"], x=x, y=y, hinh=(n["x"], n["y"]))
            if not n["minh"]:
                vi_tri["da_che"] = bool(p["khien"] or p["bat_tu"])
            if n["nhot"] and not p["nhot"]:
                dang[i] = dict(**vi_tri, loai="nhot", kq="het_tran")
                ds.append(dang[i])
            if chet or not n["nhot"]:
                nh = dang.pop(i, None)
                if nh:
                    nh.update(het=t, ra=g, kq="chet" if chet else "thoat")
                if chet:
                    guc.append(dict(ai=i, gio=g, minh=n["minh"], nhot=nh and nh["gio"],
                                    cham=tiep_xuc(n, ns) if nh else "khong_ro"))
            if n["khien"] and not chet and (not p["khien"] or (n["khien_ms"] or 0) > (p["khien_ms"] or 0) + 500):
                z = dict(**vi_tri, loai="khien", do=False, het_trong=False)
                if n["minh"]:
                    if khien and "het" not in khien[-1]:
                        khien[-1]["het"] = t
                    khien.append(z)
                else:
                    z["gia_han"] = bool(p["khien"])
                    ds.append(z)
        if khien and "het" not in khien[-1]:
            z = khien[-1]
            trung = dien_tich(me["x"], me["y"], vung) >= 316
            if me["khien"]:
                z["do"] |= trung
            else:
                z.update(het=t, het_trong=trung)
        dt = t - truoc if truoc and 0 < t - truoc < .5 and g > .05 else 0
        tong += dt
        if any(b[6] for b in s["bong"]):
            bom += dt
        p = cu.get(me_id)
        if dt and p and not (me["nhot"] or me["guc"]) and abs(me["x"]-p["x"]) + abs(me["y"]-p["y"]) < .5:
            yen += dt
            lien += dt
            dai = max(dai, lien)
        else:
            lien = 0.
        cu = {n["id"]: n for n in ns}
        truoc = t
    if not xong or not math.isfinite(gio) or gio <= 0 or not tong:
        raise ValueError(f"{f}: thiếu trận hoặc thiếu mẫu xong")
    kb = (vao or {}).get("kieu_bong") or {}
    if not kb.get(me_id) or any(kb.get(i) != "" for i in cu if i != me_id):
        loi.add("không xác minh được kiểu bóng")
    if not tui or not san.nt or san.thieu_nt:
        loi.add("thiếu túi hoặc byte tia")
    san.cum_no()
    dung, doi_do = tach_doi_do(dung, nhat, sk)
    return dict(san=san, sk=sk, mang=list(mang), dung=dung, doi_do=doi_do, bao_ve=bao_ve,
                ds=ds, guc=guc, khien=khien,
                gio=gio, tong=tong, bom=100*bom/tong, yen=yen, dai=dai, loi=sorted(loi),
                dau=dau.hexdigest(), ban=(vao or {}).get("ban"), dau_nao=(vao or {}).get("dau_nao"),
                dinh_cu=cu_dinh.dem(), thieu_tui=thieu_tui)


def ghep(ds, con, diem):
    """Ghép một lần mỗi phía. None là cấm ghép. Ưu tiên bằng chứng gần nhất."""
    uv = []
    for i, d in enumerate(ds):
        for j, c in enumerate(con):
            w = diem(d, c)
            if w is not None:
                uv.append((w, i, j))
    a, b = set(), set()
    for _, i, j in sorted(uv):
        if i not in a and j not in b:
            a.add(i)
            b.add(j)
            yield ds[i], con[j]


def diem_tui(b, u):
    dt = u["t"] - b["t"]
    if b["mon"] == u["mon"] and -.1 <= dt <= 1.5:
        return abs(dt)


def tach_doi_do(tru, nhat, sk):
    """Tăng món khác trong cùng mẫu túi. Mỗi lệnh chỉ giải thích một đơn vị giảm."""
    bam = [e for e in sk if e["sk"] == "pro_bam"]
    co_lenh = {id(u) for _, u in ghep(bam, tru, diem_tui)}
    dung, doi = [], []
    for u in tru:
        # Khiên tự động không có lệnh bấm, kể cả khi tiêu thật.
        if u["mon"] not in AUTO and u["t"] in nhat and id(u) not in co_lenh:
            doi.append(dict(u, nhat=nhat[u["t"]]))
        else:
            dung.append(u)
    return dung, doi


def cuu(r):
    kh, ds = r["khien"], r["ds"]
    nh = [z for z in ds if z["minh"]]
    dung = r["dung"]
    def diem(k, u):
        dt = u["t"] - k["t"]
        if -.4 <= dt <= (3.5 if u["mon"] in AUTO else 1.5):
            return abs(dt)
    tru = [u for u in dung if u["mon"] in KHIEN_TAY + AUTO]
    for k, u in ghep(kh, tru, diem):
        k["mon"] = u["mon"]
        u.update(bat=k["gio"], ich=k["do"], het_trong=k["het_trong"])
    for k in kh:
        if k.get("mon") in KHIEN_TAY:
            continue
        if not any(0 <= z["t"] - k["t"] <= .5 for z in nh):
            ds.append(k)
    for u in tru:
        if u["mon"] in AUTO and "bat" not in u and not any(0 <= z["t"]-u["t"] <= .5 for z in nh):
            ds.append(dict(minh=True, loai="khien", t=u["t"], gio=u["gio"], mon=u["mon"]))
    def diem_kim(z, u):
        if "het" in z and z["t"] - .1 <= u["t"] <= z["het"] + .7:
            return abs(u["t"] - z["het"])
    for z, u in ghep(nh, [u for u in dung if u["mon"] in KIM], diem_kim):
        z["kim"] = u["mon"]
        u.update(ich=z["kq"] == "thoat", nhot=z["gio"])
    for u in dung:
        if u["mon"] == "spring":
            u["ich"] = not any(z["minh"] and 0 <= z["t"] - u["t"] <= 2 for z in ds)
            if u["ich"] and u["gio"] + 2 > r["gio"]:
                u.pop("ich")
    ds.sort(key=lambda d: d["t"])


def gan_nguon(z, san):
    """Giữ phép gán chủ bóng BN của thước cũ. Không dùng để công nhận ích của món."""
    z.update(nguon="khong_ro", bong=[], tam=[], tranh=False)
    if "x" not in z:
        return []
    x, y, t = z["x"], z["y"], z["t"]
    som = .35 if z["loai"] == "khien" else .1
    ung_vien = []
    for a in san.tam:
        if not -som <= t - a["t"] <= 1.1:
            continue
        v = {i for i, (dau, het) in a["tia"].items() if dau - som <= t <= het + .035}
        if dien_tich(x, y, v) > 100:
            ung_vien.append((a, v))
    if not ung_vien:
        return []
    tam = [a for a, _ in ung_vien]
    z["tam"] = [a["o"] for a in tam]
    z["bong"] = [a["id"] for a in tam if a["id"] is not None]
    z["px"] = round(dien_tich(x, y, set.union(*(v for _, v in ung_vien))), 2)
    chu = set()
    for a in tam:
        ben = a["minh"]
        if ben is None and a["kieu"] and a["cum"] and all(san.bong[i]["minh"] for i in a["cum"]):
            ben = True
        chu.add(ben)
    if chu == {True}:
        z["nguon"] = "minh"
    elif chu == {False}:
        z["nguon"] = "moi" if any(a["lay"] for a in tam) else "may"
    elif True in chu and False in chu:
        z["nguon"] = "chung"
    z["tranh_bn"] = any(a is not b and b["o"] not in a["tia"] and a["o"] not in b["tia"]
                        and not a["cum"] & b["cum"] for a in tam for b in tam)
    return tam


def tia_cum(cum, t):
    return {i for a in cum for i, (dau, het) in a["dot_tia"] if dau <= t <= het}


def gap_khien(a, bao_ve):
    """Máy đã được che từ trước và còn được che ở mẫu nổ.

    Máy có thể rời vùng trước khi tia tới. Chỉ ở nhãn này mới so vị trí
    trước nổ với các ô thực sự đã cháy trong cụm.
    """
    t0, cum = a["t"], a["cum_tam"]
    vung = {i for b in cum for i in b["tia"]}
    for ai, mau_che in bao_ve:
        if not mau_che[0][0] < t0 <= mau_che[-1][0]:
            continue
        for t, x, y in mau_che:
            if t0 - .35 <= t <= t0 + .4 and dien_tich(x, y, vung if t <= t0 else tia_cum(cum, t)) >= 316:
                yield ai
                break


def tranh_nguon(a, z, san):
    """So riêng từng cụm còn lại. Không cộng diện tích giữa hai nguồn."""
    trong = {id(b) for b in a["cum_tam"]}
    for b in san.tam:
        if id(b) in trong or b["t"] > z["t"]:
            continue
        khac = (c for c in b["cum_tam"] if id(c) not in trong)
        if dien_tich(z["x"], z["y"], tia_cum(khac, z["t"])) >= 316:
            return True
    return False


def kich(r):
    """Mỗi lần tiêu món có tối đa một lệnh và một đợt kích thật."""
    san = r["san"]
    lenh = [e for e in r["sk"] if e["sk"] == "pro_mon" and e.get("kieu") in MON_DANH]
    bam = [e for e in r["sk"] if e["sk"] == "pro_bam"]
    dung = [u for u in r["dung"] if u["mon"] in MON_DANH.values()]
    def diem(e, b):
        dt = e["t"] - b["t"]
        if MON_DANH[e["kieu"]] == b["mon"] and -.05 <= dt <= 1.5:
            return abs(dt)
    def tui(eb, u):
        return diem_tui(eb[1], u)
    don = []
    for (e, b), u in ghep(list(ghep(lenh, bam, diem)), dung, tui):
        k = u["mon"]
        u.update(kich=e["gio"], o=e["o"], trung=[])
        uv = []
        han = 3.0 if k == "remote" else .9      # 22/12 (soi lô 20 #8): kíp bấm lại nổ sau lần kích đầu tới ~1 s (013149 #87: 998 ms); chỉ nhận đúng ID kíp của mình trong cụm lệnh nên nới cửa không ghép nhầm
        for a in san.tam:
            if not -.03 <= a["t"] - e["t"] <= han:
                continue
            if k == "pin":
                ok = a["o"] == e["o"] and a["kieu"]
            else:
                ok = a["id"] in (e.get("cum") or [])
                if k == "remote":
                    ok = ok and a["minh"] and a["id"] in san.kip
                elif ok:
                    ok = a["o"] == e["o"]
            if ok:
                uv.append(a)
        if len(uv) != 1:
            continue
        a = uv[0]
        u.update(no=a["gio"], cum=sorted(a["cum"]))
        if k == "dart":
            u["no_do_tieu"] = a["t"] < san.bong[a["id"]]["t"] + 2.85
            if not u["no_do_tieu"]:
                continue
        u["may_da_che"] = sorted(set(gap_khien(a, r["bao_ve"])))
        don.append((u, a))
    for z in r["ds"]:
        tt = gan_nguon(z, san)
        if z["minh"]:
            # Giữ cửa cũ cho chỉ báo tự dính. Phần ghép cờ máy bên dưới độc lập.
            for u, a in don:
                if tt and -.35 <= z["t"] - a["t"] <= .9 and all(
                        b is a or b["id"] in a["cum"] for b in tt):
                    u["tu_dinh"] = True
            continue
        if z.get("gia_han"):
            continue
        uv = []
        for u, a in don:
            if not a["t"] <= z["t"] <= a["t"] + .4:
                continue
            px = dien_tich(z["x"], z["y"], tia_cum(a["cum_tam"], z["t"]))
            if px < 316:
                continue
            uv.append((u, a, px))
        if not uv:
            continue
        u, a, px = uv[0]
        if len(uv) > 1 or tranh_nguon(a, z, san):
            z["tranh"] = True
            for u, _, _ in uv:
                u["tranh"] = True
        elif not z["da_che"] and z["ai"] not in u["may_da_che"]:
            u["ich"] = True
            u["trung"].append((z["gio"], z["ai"], z["loai"]))
            z["don"] = (u["mon"], u["kich"])
            z["px_mon"] = round(px, 2)
            if z["t"] == a["t"]:
                z["cung_mau"] = u["cung_mau"] = True
    for u, a in don:
        if u.get("ich") or u.get("tranh"):
            continue
        if u["may_da_che"]:
            u["gap_khien"] = True
        else:
            u["ich"] = False


def noi(r, cua=.25):
    """Ghép theo lệnh thả, giữ cả lệnh rơi và vòng rút sớm."""
    B = r["san"].bong
    ds, gm, cho = [], [], None
    for e in r["sk"]:
        if e["sk"] == "pro_vong_tha":
            cho = dict(t=e["t"], k=e["k"])
            ds.append(cho)
        elif e["sk"] == "pro_don":
            if e.get("kieu") == "mua":
                gm.append(dict(t=e["t"], o=e["o"], gio=e["gio"]))
            if cho and e.get("kieu", "").startswith("vong") and abs(e["t"] - cho["t"]) < .1:
                cho.update(o=e["o"], gio=e["gio"], goc=e.get("goc") or [])
                cho = None
    for i, d in enumerate(ds):
        d["cuoi"] = i+1 == len(ds) or ds[i+1]["k"] <= d["k"]

    def diem(d, b):
        dt = b["t"] - d["t"]
        if "o" not in d or not b["minh"] or not -.02 <= dt <= cua:
            return None
        lech = cach(b["dat"], d["o"])
        # Chỉ nhận lệch một ô nếu còn bằng chứng tia nối đến đúng gốc.
        if lech == 0 or (lech == 1 and any(j in b.get("cum", []) and B[j]["minh"] and b["id"] in B[j].get("cum", []) for j in d.get("goc", []))):
            return lech, abs(dt)
    for d, b in ghep(ds + gm, list(B.values()), diem):
        cum = b.get("cum", [])
        d.update(id=b["id"], dat=b["dat"], hien=b["hien"], no=b.get("no"), lech=d["o"] != b["dat"], phu=b["phu"])
        if "k" in d:
            goc = [j for j in d["goc"] if j in B and b["id"] in B[j].get("cum", []) and j != b["id"]]
            d["noi"] = bool(goc)
            d["goc_may"] = bool(goc) and all(not B[j]["minh"] for j in goc)
            if d["noi"]:
                d["doi"] = round(b["mat"] - b["t"], 5)
                d["sat"] = d["doi"] <= .35
        else:
            d["noi"] = any(j != b["id"] and B[j]["minh"] and .03 < b["mat"]-B[j]["t"] < .9 for j in cum)
    return ds, gm


def mon_tran(r):
    mon = {}
    doi = Counter(u["mon"] for u in r["doi_do"])
    for k in r["mang"]:
        lan = [u for u in r["dung"] if u["mon"] == k]
        x = dict(dung=len(lan), gio=[u["gio"] for u in lan], doi_do=doi[k], hieu_qua=None, phi=None)
        if k in (*MON_DANH.values(), *KHIEN_TAY, *KIM, "spring"):
            x["hieu_qua"] = sum(u.get("ich") is True for u in lan)
            x["phi"] = sum(u.get("ich") is False for u in lan)
            x["chua_ro"] = len(lan) - x["hieu_qua"] - x["phi"]
        if k in MON_DANH.values():
            x["gap_khien"] = sum(bool(u.get("gap_khien")) for u in lan)
            x["chua_ro"] -= x["gap_khien"]
            x["cung_mau"] = sum(bool(u.get("cung_mau")) for u in lan)
            x["nhot"] = sum(any(z[2] == "nhot" for z in u.get("trung", [])) for u in lan)
            x["chi_khien"] = x["hieu_qua"] - x["nhot"]
            x["tranh"] = sum(bool(u.get("tranh")) for u in lan)
            x["tu_dinh"] = sum(bool(u.get("tu_dinh")) for u in lan)
            x["no"] = sum("no" in u for u in lan)
            if k == "dart":
                x["no_do_tieu"] = sum(u.get("no_do_tieu", False) for u in lan)
        elif k in KHIEN_TAY:
            x["het_trong"] = sum(u.get("het_trong", False) for u in lan)
        elif k in DAU_TRAN:
            x["dau_tran"] = bool(lan and lan[0]["gio"] < 5)
        mon[k] = x
    return mon


def ti(ds, dieu_kien):
    return "ti", sum(bool(dieu_kien(x)) for x in ds), len(ds)


def mot_tran(f, qt):
    sm = sach_mang.mot(f, qt)
    if not sm["du"]:
        ly = ", ".join(sm["ly_do"]).removeprefix("THIẾU DỮ LIỆU · ")
        raise ValueError(f"THIẾU DỮ LIỆU · {f} · {ly}")
    r = doc_tho(f)
    nhot_cu, auto_cu = r["dinh_cu"]
    cuu(r)
    kich(r)
    vt, gm = noi(r, .25 if sm["tre_p95"] < .1 else min(sm["tre_p95"]+.35, 1.5))
    may = [z for z in r["ds"] if not z["minh"]]
    minh = [z for z in r["ds"] if z["minh"]]
    chet = [z for z in r["guc"] if not z["minh"]]
    guc = any(z["minh"] for z in r["guc"])
    thang = len(chet) == 4 and not guc
    nh = [z for z in may if z["loai"] == "nhot"]
    tu = [z for z in minh if z["loai"] == "nhot"]
    ket = [z for z in nh if z["kq"] == "chet"]
    cham = [z for z in chet if z["cham"] == "minh"]
    sk = r["sk"]
    nham = [d for d in sk if d["sk"] == "pro_cham" and d.get("nham")]
    mon = mon_tran(r)
    phut = r["gio"] / 60
    S = dict(_thieu_tui=r["thieu_tui"], _dau_nao=r["dau_nao"], _sach=sm, _gio=r["gio"], _loi=r["loi"], _dau=r["dau"], _ban=r["ban"],
             _vet=dict(bong=r["san"].bong, dinh=r["ds"], guc=r["guc"], dung=r["dung"],
                       doi_do=r["doi_do"], vong=vt, goc=gm),
             thang=("ti", int(thang), 1), minh_guc=("ti", int(guc), 1),
             may_chet_moi_tran=("dem", len(chet)), giay_ha_may_dau=("ds", [z["gio"] for z in cham[:1]]),
             giay_thang=("ds", [r["gio"]] if thang else []),
             nhot_den_chet_pt=("ti", len(ket), len(nh)),
             nhot_den_chet_s=("ds", [z["ra"]-z["gio"] for z in ket]),
             nhot_den_cham_pt=("ti", len(cham), len(nh)),
             nhot_den_cham_s=("ds", [z["gio"]-z["nhot"] for z in cham]),
             cham_tu_khai=ti(nham, lambda e: e.get("chet")),
             tranh_chap=("dem", sum(z["tranh"] for z in may)),
             goc_noi_pt=ti([d for d in gm if d.get("no") is not None], lambda d: d["noi"]),
             goc_roi=("dem", sum("id" not in d for d in gm)),
             lenh_roi=("dem", sum("id" not in d for d in vt)),
             khong_noi=("dem", sum("id" in d and not d["noi"] for d in vt)),
             goc_may=("dem", sum(d.get("goc_may", False) for d in vt)),
             dinh=("dem", nhot_cu + auto_cu), bi_nhot=("dem", nhot_cu),
             mat_khien_tu_dong=("dem", auto_cu), dinh_ghep=("dem", len(minh)),
             het_duong=("dem", sum(e["sk"] == "pro_het_duong" for e in sk)),
             het_duong_bn=None,
             kim_cuu=("dem", sum("kim" in n and n["kq"] == "thoat" for n in tu)),
             chet_truoc_kim=("dem", sum("kim" not in n and n["kq"] == "chet" for n in tu)),
             thoat_khong_kim=("dem", sum("kim" not in n and n["kq"] == "thoat" for n in tu)),
             pet_tu_khai=("dem", sum(d["sk"] == "pro_thoat" and d.get("nho") == "pet" for d in sk)),
             bom_dang_dem_pt=("ds", [r["bom"]]), dung_yen_s=("ds", [r["yen"]]),
             dung_yen_dai_s=("ds", [r["dai"]]), hop_le_s=("ds", [r["tong"]]),
             giay_dinh_may_dau=("ds", [z["gio"] for z in may if z["nguon"] == "minh"][:1]),
             giay_don_dau_tu_khai=("ds", [e["gio"] for e in sk if e["sk"] == "pro_don" and e.get("kieu") not in ("farm", None)][:1]),
             mon=("mon", mon))
    S["mon_khong_dung"] = ("chu", ", ".join(TEN_MON.get(k, k) for k, v in mon.items() if not v["dung"]) or "không") if sm["sach"] and not r["loi"] else None
    for ben in ("minh", "may", "khong_ro"):
        S["ha_"+ben] = "dem", sum(z["cham"] == ben for z in chet)
        S["dinh_vi_bom_"+ben] = "dem", sum((z["nguon"] if z["nguon"] in ("minh","may") else "khong_ro") == ben for z in minh)
    for loai, key in (("nhot", "nhot_may_moi_phut"), ("khien", "khien_may_bao_moi_phut")):
        dem = Counter(z["nguon"] for z in may if z["loai"] == loai)
        S[key] = "phut", dem["minh"], phut
        for ben in NGUON:
            S[loai+"_"+ben] = "dem", dem[ben]
    S["nhot_may_chi_bom_minh"] = S["nhot_may_moi_phut"]
    vong = Counter(min(d["k"], 3) for d in vt if d["cuoi"])
    S["keo_1_2_3"] = "bo", [vong[i] for i in (1, 2, 3)]
    S["phu_dung_o"] = ti([z for z in vt if z.get("noi") and not z["lech"]], lambda d: d["phu"])
    S["lech_o"] = "dem", sum(z.get("lech", False) for z in vt)
    for loai, ten in (("qua_cuoi", "phu_may_pt"), ("moi_qua", "phu_moi_qua_pt")):
        c = [d for d in vt if d.get("noi") and (loai == "moi_qua" or d["cuoi"])]
        S[loai+"_sat_pt"] = ti(c, lambda d: d["sat"])
        S[loai+"_s"] = "ds", [d["doi"] for d in c]
        S[ten] = ti(c, lambda d: d["phu"])
    return S


BANG = {
    "KẾT QUẢ": [
        ("thang", "Thắng suy từ cờ gục"), ("minh_guc", "Mình gục"),
        ("may_chet_moi_tran", "Máy chết"),
        ("ha_minh", "Mình chạm khi máy gục"), ("ha_may", "Máy khác chạm"), ("ha_khong_ro", "Chưa rõ ai hạ"),
        ("giay_ha_may_dau", "Giây mình hạ máy đầu"), ("giay_thang", "Giây thắng")],
    "TẤN CÔNG": [
        ("nhot_may_moi_phut", "CHÍNH · nhốt do bom mình / phút"),
        *[("nhot_"+k, "Nhốt · "+v) for k, v in NGUON.items()],
        ("khien_may_bao_moi_phut", "Bào khiên do bom mình / phút"),
        *[("khien_"+k, "Bào · "+v) for k, v in NGUON.items()],
        ("tranh_chap", "Máy dính · tranh chấp đòn", "GH"),
        ("nhot_den_chet_pt", "Nhốt → gục / mọi nhốt"), ("nhot_den_chet_s", "Nhốt → gục (s)"),
        ("nhot_den_cham_pt", "Mình chạm hạ / mọi nhốt"), ("nhot_den_cham_s", "Nhốt → mình chạm hạ (s)"),
        ("cham_tu_khai", "Chạm chết / lần nhắm", "TK")],
    "NỐI BOM": [
        ("goc_noi_pt", "Gốc múa đã nối", "GH"), ("goc_roi", "Lệnh múa rơi", "GH"),
        ("qua_cuoi_sat_pt", "Quả cuối ≤ 0,35 s", "GH"), ("qua_cuoi_s", "Đời quả cuối (s)", "GH"),
        ("phu_may_pt", "Quả cuối phủ mới", "GH"), ("moi_qua_sat_pt", "Mọi quả nối ≤ 0,35 s", "GH"),
        ("moi_qua_s", "Đời mọi quả nối (s)", "GH"), ("phu_moi_qua_pt", "Mọi quả nối phủ mới", "GH"),
        ("phu_dung_o", "Phủ mới · chỉ lệnh đúng ô", "GH"), ("lech_o", "Ghép lệch một ô", "GH"),
        ("goc_may", "Quả nối vào gốc máy", "GH"), ("lenh_roi", "Lệnh nối rơi", "GH"),
        ("khong_noi", "Có bóng, chưa xác nhận nối", "GH"), ("keo_1_2_3", "Vòng 1 / 2 / ≥3 quả", "TK")],
    "GIỮ MẠNG": [
        ("dinh", "DÍNH"), ("bi_nhot", "Bị nhốt"), ("mat_khien_tu_dong", "Mất khiên tự động"),
        ("dinh_ghep", "Dính ghép từng lượt (phân nguồn)"),
        ("dinh_vi_bom_minh", "Dính do bom mình"), ("dinh_vi_bom_may", "Dính do bom máy"),
        ("dinh_vi_bom_khong_ro", "Dính chưa rõ"), ("het_duong_bn", "Hết đường (chưa đo)"),
        ("het_duong", "Hết đường tự khai", "TK"), ("kim_cuu", "Kim trừ kèm thoát"),
        ("chet_truoc_kim", "Chết trước khi kịp Kim"), ("thoat_khong_kim", "Thoát không trừ Kim"),
        ("pet_tu_khai", "Pet cứu", "TK")],
    "NHỊP": [
        ("hop_le_s", "Thời lượng hợp lệ (s)"), ("bom_dang_dem_pt", "% thời gian có bóng mình"),
        ("dung_yen_s", "Đứng yên tổng (s)"), ("dung_yen_dai_s", "Đứng yên lâu nhất (s)"),
        ("giay_dinh_may_dau", "Giây máy dính bom mình đầu tiên"),
        ("giay_don_dau_tu_khai", "Giây đòn đầu ngoài farm", "TK")]
}


def gop(ds):
    ds = [x for x in ds if x is not None]
    if not ds:
        return "—"
    k = ds[0][0]
    if k == "ds":
        v = [y for _, a in ds for y in a]
        return f"{statistics.median(v):.2f} (n={len(v)})" if v else "—"
    if k == "bo":
        return " / ".join(str(sum(c)) for c in zip(*(z[1] for z in ds)))
    a = sum(z[1] for z in ds)
    if k == "dem":
        return str(a) if len(ds) == 1 else f"{a} ({a/len(ds):.2f}/trận)"
    b = sum(z[2] for z in ds)
    if not b:
        return "—"
    if k == "phut":
        return f"{a/b:.2f} ({a} lần / {b:.2f} phút)"
    return f"{a}/{b} ({100*a/b:.1f} %)"


def dong_mon(ds):
    n = sum(x["dung"] for x in ds)
    if not ds:
        return "—"
    s = f"dùng {n}" if "no_do_tieu" not in ds[0] else f"ném {n}"
    if "no" in ds[0]:
        s += f" · có nổ {sum(x['no'] for x in ds)}"
    if "no_do_tieu" in ds[0]:
        s += f" · nổ do tiêu {sum(x['no_do_tieu'] for x in ds)}"
    if ds[0]["hieu_qua"] is None:
        s += " · ích — · phí — (chưa đo)"
    else:
        h = sum(x["hieu_qua"] for x in ds)
        s += f" · ích {h}" + (f" ({100*h/n:.1f} %)" if n else "")
    for key, ten in [("gap_khien","gặp khiên"), ("phi","phí"), ("chua_ro","chưa rõ"),
                     ("cung_mau","cùng mẫu"), ("nhot","nhốt"),
                     ("chi_khien","chỉ bào"), ("tranh","có tranh chấp"), ("tu_dinh","tự dính"),
                     ("het_trong","hết trong tia")]:
        if ds[0].get(key) is not None:
            s += f" · {ten} {sum(x[key] for x in ds)}"
    doi = sum(x["doi_do"] for x in ds)
    if doi:
        s += f" · đổi đồ {doi}"
    if "dau_tran" in ds[0]:
        s += f" · trước 5 s {sum(x['dau_tran'] for x in ds)}/{len(ds)} · giây {[t for x in ds for t in x['gio']]}"
    return s


NHAN = {"cu": "Cũ", "moi": "Mới", "": "Gộp"}


def in_bang(nhom, tung):
    print("\nBN bộ nhớ · GH ghép lệnh với bản ghi · TK bot tự khai. Giây và % thời gian lấy trung vị.")
    print(" " * 37 + " | ".join(f"{NHAN[x].upper():>27}" for x in nhom))
    gop_tran = {x: [s for _, s in ds if s["_tinh"]] for x, ds in nhom.items()}
    for muc, dong in BANG.items():
        print(f"\n[{muc}]")
        for k, ten, *ng in dong:
            print(f"{(ng or ['BN'])[0]} {ten:32}  " + " | ".join(f"{gop([s[k] for s in ds]):>27}" for ds in gop_tran.values()))
            if tung:
                for x, ds in nhom.items():
                    print("   ", NHAN[x], " · ".join(f"{t} {gop([s[k]])}" for t, s in ds))
    print("\n[MÓN] Dùng theo túi BN, trừ đổi đồ. Nguồn đầu dòng áp dụng cho hiệu quả.")
    def hien(s, k):
        return k in s["mon"][1] and (s["mon_khong_dung"] or s["mon"][1][k]["dung"])
    for k in dict.fromkeys(k for ds in nhom.values() for _, s in ds if tung or s["_tinh"]
                           for k in s["mon"][1] if hien(s, k)):
        ng = "GH" if k in MON_DANH.values() else "BN"
        print(f"{ng} {TEN_MON.get(k, k):21} " + " | ".join(
            f"{NHAN[x]} {dong_mon([s['mon'][1][k] for s in ds if hien(s, k)])}" for x, ds in gop_tran.items()))
        if tung:
            for ds in nhom.values():
                for t, s in ds:
                    m = s["mon"][1].get(k)
                    if hien(s, k):
                        print(f"    {t} {dong_mon([m])}")
    print("BN Món mang mà không dùng (chỉ trận sạch)")
    for ds in nhom.values():
        for t, s in ds:
            if s["mon_khong_dung"]:
                print("   ", t, s["mon_khong_dung"][1])


def xet_cap(cap, qt):
    """Chỉ lấy số BN từ các cặp đã kiểm tra đầu vào. Mã 0 giữ, 1 bỏ, 2 chưa rõ."""
    c = qt["ket_luan"]
    gm, tc = c["giu_mang"], c["tan_cong"]
    if len(cap) < qt["mau"]["tran_sach_moi_ben"]:
        return 2, f"thiếu cặp sạch ({len(cap)})"
    ds = [s for p in cap for s in p]
    if any(not s["_sach"]["sach"] or s["_loi"] or not s.get("dinh") or
           not s.get(tc["so"]) or s[tc["so"]][2] <= 0 for s in ds):
        return 2, "trận lỗi hoặc thiếu số BN"
    tang = [b["dinh"][1]-a["dinh"][1] for a, b in cap]
    xau = sum(v >= gm["bo_khi_tang_tu_lan_moi_cap"] for v in tang)
    if xau >= gm["bo_tu_so_cap"]:
        return 1, f"dính tăng ở {xau}/{len(cap)} cặp. Chênh từng cặp {tang}"
    if sum(tang) > gm["dinh_them_toi_da"]:
        return 2, f"dính tăng {sum(tang)} lần. Chênh từng cặp {tang}"
    hd = [s.get("het_duong_bn") for s in ds]
    if any(hd):
        if not all(hd):
            return 2, "thiếu số hết đường BN ở một số trận"
        if sum(b["het_duong_bn"][1]-a["het_duong_bn"][1] for a,b in cap) > gm["het_duong_bn_them_toi_da"]:
            return 2, "hết đường BN tăng"
    def tong(ben):
        v = [p[ben][tc["so"]] for p in cap]
        return sum(z[1] for z in v), sum(z[2] for z in v)
    a, ta = tong(0)
    b, tb = tong(1)
    if min(a,b) < qt["mau"]["su_kien_min"] or not a:
        return 2, f"thiếu mẫu nhốt do bom mình ({a} và {b})"
    hon = sum(y[tc["so"]][1]*x[tc["so"]][2] > x[tc["so"]][1]*y[tc["so"]][2] for x,y in cap)
    ti_le = b*ta/(a*tb) - 1
    ly_do = f"dính {sum(tang):+d}, nhốt/phút {a/ta:.3f} → {b/tb:.3f} ({ti_le:+.2%}), hơn {hon}/{len(cap)} cặp"
    if ti_le + 1e-12 >= tc["tot_len_tuong_doi"] and hon*3 >= tc["cap_hon_moi_ba"]*len(cap):
        return 0, ly_do
    return 2, ly_do


def doc_lo(p):
    """Đối chiếu KQ_TRAN đúng tệp, cả chuỗi phải khớp. Không sửa JSON gốc."""
    lo = json.loads(p.read_text(encoding="utf-8"))
    if not p.stem.startswith("lo_"): return lo
    log = p.with_name(p.stem[3:] + ".log")
    if not log.is_file(): return lo
    ds = []
    for l in log.read_text(encoding="utf-8").splitlines():
        if l.strip().startswith("KQ_TRAN "):
            d = json.loads(l.strip()[8:])
            if any(d.get("file") == t.get("file") for t in lo["tran"]):
                ds.append(d)
    if len(ds) != len(lo["tran"]):
        raise ValueError("thiếu hoặc lặp KQ_TRAN trong nhật ký")
    for d, t in zip(ds, lo["tran"]):
        if (not d.get("ban") or any(d[k] != t[k] for k in ("file","ma","guc","so_nhot","nguoi_that"))
                or (t.get("dau_ban") and t["dau_ban"] != d["ban"])
                or (t.get("dau_nao") and t["dau_nao"] != d.get("dau_nao"))):
            raise ValueError("KQ_TRAN không khớp nhật ký lô")
        if not t.get("dau_ban"):
            print(f"  Đối chiếu {log.name} · {d['file']} · dấu {d['ban']}")
            t["_dau_log"] = d["ban"]
    return lo


def kiem_lo(lo, ds, qt, tham_khao=False):
    """ds theo thứ tự chơi, gồm cả trận bẩn. Chỉ bù cùng bên."""
    if not tham_khao:
        thieu = []
        for d, s in zip(lo["tran"], ds):
            dau = (d.get("dau_ban"), d.get("dau_nao"), s.get("_ban"), s.get("_dau_nao"))
            if any(not isinstance(x, str) or not x.strip() for x in dau):
                thieu.append("thiếu dấu")
                break
        if "ma_ra" not in lo or "bo_kiem_may" not in lo:
            thieu.append("thiếu mã kết thúc hoặc cờ bỏ kiểm máy")
        if thieu: raise ValueError(" · ".join(thieu))
    if "bo_kiem_may" in lo and lo["bo_kiem_may"] is not False:
        raise ValueError("bỏ kiểm máy hoặc cờ không hợp lệ")
    if not lo.get("xong") or lo.get("don") != "ok" or any(
            type(lo[k]) is not int or lo[k] != 0 for k in ("ma","ma_ra") if k in lo):
        raise ValueError("lô dở hoặc dọn phòng lỗi")
    if not lo.get("cu") or not lo.get("moi") or lo["cu"] == lo["moi"]:
        raise ValueError("thiếu bản hoặc hai bên cùng một bản")
    for d in [lo, *lo["tran"]]:
        if any(d.get(k) for k in ("chan_doan", "ca_khong_sach", "bo_kiem_may", "thu_kho", "thu_xem",
                                   "bo_tran", "loi", "dung", "nguoi_that", "nguoi_la")):
            raise ValueError("có cờ chẩn đoán, trận lỗi hoặc người lạ")
    if len(ds) != len(lo["tran"]) or not ds:
        raise ValueError("thiếu bản ghi của lô")
    ten = ("cu", "moi") if lo["tran"][0]["ban"] == "cu" else ("moi", "cu")
    sach = []
    bu = False
    dau = defaultdict(set)
    for d, s in zip(lo["tran"], ds):
        ben = d["ban"]
        if d.get("nguoi_that") != [] or type(d.get("so_nhot")) is not int or not 0 <= d["so_nhot"] < 2:
            raise ValueError("người lạ, nhốt ≥ 2 hoặc thiếu kết quả trận")
        if ben != ten[len(sach)%2] or d.get("danh_bu") is not bu:
            raise ValueError("sai thứ tự xen kẽ hoặc đánh bù")
        if type(d.get("ma")) is not int or d["ma"] != 0 or s["_loi"] or d.get("sach") is not s["_sach"]["sach"]:
            raise ValueError("trận lỗi hoặc độ sạch không khớp")
        if d.get("commit") != lo[ben]:
            raise ValueError("đổi bản giữa lô")
        ban = d.get("dau_ban") or d.get("_dau_log") or s.get("_ban")
        if not ban or (s.get("_ban") and s["_ban"] != ban) or d.get("dau_nao") != s.get("_dau_nao"):
            raise ValueError("dấu bản không khớp")
        dau[ben].add(ban)
        bu = not s["_sach"]["sach"]
        if not bu:
            sach.append(s)
        elif not sach:
            raise ValueError("trận đầu không sạch")
    if bu or len(sach) != qt["danh_lo"]["so_tran"] or len(ds)-len(sach) > qt["danh_lo"]["danh_bu_toi_da"]:
        raise ValueError("lô thiếu cặp sạch hoặc sai số trận bù")
    if any(len(dau[x]) != 1 for x in ten):
        raise ValueError("dấu bản thay đổi giữa lô")
    ban = (next(iter(dau["cu"])), next(iter(dau["moi"])))
    if not all(ban) or ban[0] == ban[1] or (
            all(re.fullmatch("[0-9a-f]{7,40}", k) for k in ban)
            and (ban[0].startswith(ban[1]) or ban[1].startswith(ban[0]))):
        raise ValueError("hai bên cùng dấu bản")
    cap = list(zip(sach[::2], sach[1::2]))
    return cap if ten[0] == "cu" else [(b,a) for a,b in cap], ban, ten[0]


def ket_luan(nhom, cac_lo, qt, chan_doan):
    if chan_doan:
        return 2, "dùng cờ chẩn đoán"
    if not cac_lo:
        n = [sum(s["_tinh"] for _,s in ds) for ds in nhom.values()]
        return 2, f"sạch cũ {n[0]}, mới {n[1]}. Cần --lo để xác minh cặp, trạng thái lô và bản"
    try:
        cap, luu_y = kiem_cac_lo(cac_lo, qt)
    except ValueError as e:
        return 2, str(e)
    if luu_y:
        return 2, luu_y
    return xet_cap(cap, qt)


def kiem_cac_lo(cac_lo, qt):
    """Kiểm trước khi in bất kỳ tổng gộp nào, kể cả khi chỉ đối chiếu."""
    cap, nao, dau = [], None, None
    gop_lo = len(cac_lo) > 1
    dau_cac_lo = []
    thieu = False
    cung = {k: ds[0] for ds in qt.get("gop_tham_khao", {}).get("cung_nao", []) for k in ds}
    da_doc = set()
    for lo, ds in cac_lo:
        for s in ds:
            if s.get("_dau") in da_doc:
                raise ValueError("trùng bản ghi")
            if s.get("_dau"):
                da_doc.add(s["_dau"])
        p, b, ben = kiem_lo(lo, ds, qt, tham_khao=gop_lo)
        thieu |= "ma_ra" not in lo or "bo_kiem_may" not in lo
        dau_cac_lo.append(f"{lo.get('ten','lô')} cũ {b[0]}, mới {b[1]}")
        an = []
        for x, ma in zip(("cu", "moi"), b):
            ds_nao = {t.get("dau_nao") for t in lo["tran"] if t["ban"] == x}
            if len(ds_nao) != 1:
                raise ValueError("đổi dấu não trong lô")
            d = ds_nao.pop()
            if d is not None and not re.fullmatch("[a-f0-9]{64}", d):
                raise ValueError("dấu não không hợp lệ")
            an.append(d or cung.get(ma, ma))
        if an[0] == an[1]:
            raise ValueError("hai bên cùng não")
        if nao and (nao != an or dau == ben):
            raise ValueError("lô bổ sung phải giữ hai não và đảo bên đánh trước")
        cap.extend(p)
        nao, dau = an, ben
    if gop_lo:
        ly = f"gộp có điều kiện · {len(cap)} cặp · " + " | ".join(dau_cac_lo)
        if thieu: ly += " · thiếu mã kết thúc hoặc cờ bỏ kiểm máy"
        return cap, ly
    return cap, None


def chay(a):
    qt = sach_mang.quy_tac()
    nhom, cac_lo = {}, []
    tep, dau = set(), set()

    def them(ben, f, d=None):
        f = file_(f)
        if f in tep:
            raise ValueError(f"trùng tệp {f}")
        tep.add(f)
        s = mot_tran(f, qt)
        if s["_dau"] in dau:
            raise ValueError(f"trùng nội dung bản ghi {f}")
        dau.add(s["_dau"])
        s["_file"] = str(f)
        s["_tinh"] = not s["_loi"] and (s["_sach"]["sach"] or a.ca_khong_sach)
        ten = f.name.removesuffix("_pro.jsonl.gz")
        nhom[ben].append((ten, s))
        print(f"{NHAN[ben]} {ten} · BN {s['_gio']:.3f} s · {sach_mang.chu(s['_sach'])}")
        if d:
            print(f"  Nhật ký lô · tải {d.get('tai_dau')} → {d.get('tai_cuoi')}, mã con {d.get('ma')}, dấu {d.get('dau_ban') or d.get('_dau_log') or s['_ban'] or '—'}")
        if s["_thieu_tui"]:
            print("  THIẾU MẪU TÚI · giây", ", ".join(map(str, s["_thieu_tui"])))
        if s["_loi"]:
            print("  LOẠI · " + ", ".join(s["_loi"]))
        return s

    if a.ca_khong_sach:
        print("CHẨN ĐOÁN · Gộp cả trận không sạch. Không quyết định.")
    if a.lo:
        if a.tran or a.cu is not None or a.moi is not None:
            raise ValueError("không trộn --lo với trận chọn tay")
        nhom = {"cu": [], "moi": []}
        for p in a.lo:
            lo = doc_lo(Path(p))
            print(f"Lô {p} · cũ {lo.get('cu')} · mới {lo.get('moi')}")
            ds = []
            for d in lo["tran"]:
                if not d.get("file") or d.get("ma") != 0:
                    raise ValueError(f"trận thiếu tệp hoặc tiến trình con lỗi (mã {d.get('ma')})")
                ds.append(them(d["ban"], BG / d["file"], d))
            cac_lo.append((lo, ds))
    elif a.cu is not None or a.moi is not None:
        if a.tran:
            raise ValueError("không trộn trận lẻ với hai nhóm")
        nhom = {"cu": [], "moi": []}
        for ben, ds in (("cu", a.cu), ("moi", a.moi)):
            for p in ds or []:
                them(ben, p)
    else:
        nhom = {"": []}
        for p in a.tran:
            them("", p)
    if not tep:
        raise ValueError("chưa chọn trận")
    if len(cac_lo) > 1:
        _, ly = kiem_cac_lo(cac_lo, qt)
        print(ly)
    in_bang(nhom, a.tung_tran)
    if a.json:
        ra = Path(a.json).resolve()
        if ra in tep or ra in {Path(p).resolve() for p in a.lo} or ra.suffix != ".json":
            raise ValueError("cần tệp .json đầu ra riêng")
        with ra.open("w", encoding="utf-8") as f:
            json.dump(nhom, f, ensure_ascii=False, indent=2)
    print("\nDấu SHA-256 của thước")
    for p in (D/"quy_tac.json", D/"bang_diem.py", D/"sach_mang.py", BG.parent/"ghi.py", BG.parent/"doc_game.py"):
        print(p.name, hashlib.sha256(p.read_bytes()).hexdigest())
    if len(nhom) == 1:
        return 2 if any(s["_loi"] for _,s in nhom[""]) else 0
    ma, ly = ket_luan(nhom, cac_lo, qt, a.ca_khong_sach)
    if ma == 2 and ly.startswith("thiếu dấu"):
        print("\nKẾT LUẬN · CHƯA KẾT LUẬN (thiếu dấu)" + ly[len("thiếu dấu"):])
        return ma
    print("\nKẾT LUẬN ·", ["GIỮ", "BỎ", "CHƯA KẾT LUẬN"][ma], "·", ly)
    if ma == 2 and len(cac_lo) < 2 and not any("ma_ra" not in lo or "bo_kiem_may" not in lo for lo, _ in cac_lo):
        print("Khi đủ điều kiện, đánh thêm một lô đảo bên đánh trước.")
    return ma


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("tran", nargs="*")
    ap.add_argument("--lo", action="append", default=[])
    ap.add_argument("--cu", nargs="+")
    ap.add_argument("--moi", nargs="+")
    ap.add_argument("--tung-tran", action="store_true")
    ap.add_argument("--ca-khong-sach", action="store_true")
    ap.add_argument("--json")
    try:
        return chay(ap.parse_args())
    except (ValueError, KeyError, OSError, EOFError, TypeError, IndexError, AttributeError, zlib.error) as exc:
        print(f"CHƯA KẾT LUẬN · {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
