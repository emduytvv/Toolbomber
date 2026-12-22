"""kiem_dia_hinh.py (đợt 1B): kiểm nao/dia_hinh.py + nhan_dien/nhin_ban.py (SAN_TRUOC) trên ảnh ghi. Không chụp, không bấm, không chạy game.

    cd ~/SacNuocAutoClick
    .venv/bin/python ~/BomberTool/train/nao/kiem_dia_hinh.py bo_cuc                      # bố cục gốc có khớp ảnh 1,4–2,6 s đầu mọi lượt không
    .venv/bin/python ~/BomberTool/train/nao/kiem_dia_hinh.py phat_lai <thư mục ghi> [--ra FILE]   # phát lại NaoNe có móc DiaHinh (lớp NaoSan, KHÔNG sửa nao.py)
    .venv/bin/python ~/BomberTool/train/nao/kiem_dia_hinh.py ep <truoc.txt> <sau.txt> <thư mục ghi>  # đếm đợt ép vật cản trước / sau
    .venv/bin/python ~/BomberTool/train/nao/kiem_dia_hinh.py o <thư mục ghi> c,r [c,r ...]          # trạng thái ô theo thời gian (B48: 5,6)
phat_lai ghi thêm <ra>.hop.json (giây -> danh sách ô chặn) cho lệnh ep / o. NaoSan là mẫu cho người ghép móc vào nao.py."""
import sys, os, glob, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # gốc train/
os.environ.setdefault("SAN_TRUOC", "1")
import cv2, numpy as np
from chung import hang_so   # noqa: thêm ../cap vào sys.path
from chung.hang_so import COT, HANG, PHIEN_BAN
from nhan_dien.nhin_ban import bang_chung_o, ke_dich, cac_mu
from nao.dia_hinh import DiaHinh, KHOI, CHUA_RO, SAN, TAU, TRU
from nao.nao import NaoNe

G = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "du_lieu", "ghi")


def anh_cua(thu):
    fs = sorted(glob.glob(os.path.join(thu, "*.jpg")) + glob.glob(os.path.join(thu, "*.png")), key=lambda x: os.path.basename(x)[:-4])
    out = []
    for f in fs:
        try: out.append((float(os.path.basename(f)[:-4]), f))
        except ValueError: pass
    return out


class NaoSan(NaoNe):
    """NaoNe + DiaHinh móc vào _cap_nhat_hop và _hoc_vat_can (đúng cách người ghép sẽ sửa nao.py)."""

    def __init__(self, ten, la_dh=False):
        super().__init__(ten, la_dh)
        self.dia = DiaHinh(); self.nk_da = 0; self.nguoi_o = set(); self.hop_log = {}; self.hoc_bo = []

    def _cap_nhat_hop(self, a, now, p, mu, than):
        if self.la_dh: return super()._cap_nhat_hop(a, now, p, mu, than)
        ban = self.ban
        nguoi = [p] + list(mu) + [(d[0] + 0.5, d[1] + 0.5) for d in ke_dich(a, p)]
        self.nguoi_o = {(int(q[0]), int(q[1])) for q in nguoi[1:]}   # ô bạn / máy đứng (vật cản tạm thật: được học chặn)
        radar_hien = now - self.radar["co2"] < 1.0   # làn Radar >= 2 ô liền vừa thấy
        hop = self.dia.cap_nhat(a, now, nguoi, radar_hien, chac_san=set(ban.thay) | set(self.nuoc_nho), p=p)
        for tt, o, loai, ly in self.dia.nhat_ky[self.nk_da:]:
            if loai == "san": self.mat_thung[o] = now   # nền Radar ô đó lỗi thời (như khoi_nho giảm trong nao.py)
        self.nk_da = len(self.dia.nhat_ky)
        ban.hop = (hop - ban.tuong_chan) - than
        self.hop_log[round(now, 2)] = sorted(ban.hop)

    def _hoc_vat_can(self, duong, huong, p, toi, doan, now, v):
        if self.la_dh: return super()._hoc_vat_can(duong, huong, p, toi, doan, now, v)
        ban = self.ban
        truoc = dict(ban.hoc); dem = dict(self.hoc_dem); vinh = set(self.chan_vinh)
        super()._hoc_vat_can(duong, huong, p, toi, doan, now, v)
        nhot = self.da_nhot or now - self.t_bb_cao < 1.0
        for o in [o for o in ban.hoc if ban.hoc[o] == now and truoc.get(o) != now]:
            if not self.dia.cho_hoc_chan(o, nhot=nhot, co_vat=o in ban.thay or o in self.nguoi_o or o in self.nuoc_nho):   # bỏ học: ô đã chắc là sàn / đang bị nhốt
                if o in truoc: ban.hoc[o] = truoc[o]
                else: del ban.hoc[o]
                self.hoc_dem[o] = dem.get(o, 0)
                if o not in vinh: self.chan_vinh.discard(o)
                self.hoc_bo.append((round(now, 2), o, "nhot" if nhot else "san"))
                v.dong[:] = [s for s in v.dong if not (isinstance(s, str) and s.startswith(f"{now:.2f} chan"))]
                v.log.append(f"bỏ học chặn {o}: {'đang nhốt' if nhot else 'ô là sàn'} ({now:.1f}s)")


def phat_lai(thu, ra=None):
    la_dh = not thu.rstrip("/").endswith("_boss")
    nao = NaoSan(os.path.basename(thu.rstrip("/")), la_dh)
    ra = ra or os.path.join(thu, "phat_lai_san.txt")
    n = 0
    with open(ra, "w") as f:
        for now, p in anh_cua(thu):
            a = cv2.imread(p)
            if a is None: continue
            v = nao.buoc(a, now); n += 1
            for s in v.dong: f.write(s + "\n")
            for s in v.log: f.write(f"# {now:.2f} {s}\n")
    json.dump({"hop": nao.hop_log, "nhat_ky": [[t, list(o), l, ly] for t, o, l, ly in nao.dia.nhat_ky], "hoc_bo": [[t, list(o), ly] for t, o, ly in nao.hoc_bo]},
              open(ra + ".hop.json", "w"))
    print(f"{n} khung, bản {PHIEN_BAN} + SAN_TRUOC={os.environ.get('SAN_TRUOC')} -> {ra} (+ .hop.json); bỏ học chặn {len(nao.hoc_bo)}, ô đổi {len(nao.dia.nhat_ky)}")
    return nao


# ---------------- kiểm bố cục gốc ----------------
def kiem_bo_cuc():
    """ảnh 1,4–2,6 s đầu mỗi lượt Thuyền chiến 15 mới (>= 18:34): ô bố cục KHỐI mà ảnh thấy sàn ĐÚNG màu, ô SÀN mà ảnh thấy khối đúng màu"""
    d0 = DiaHinh().t
    tong = [0, 0, 0, 0]
    for thu in sorted(glob.glob(G + "/*_tap_boss")):
        if os.path.basename(thu) < "20261215_18": continue
        fs = [(t, p) for t, p in anh_cua(thu) if 1.4 <= t <= 2.6]
        if not fs: continue
        t, f = fs[len(fs) // 2]; a = cv2.imread(f)
        from nhan_dien.nhin_ban import toi_o, cac_mu as cm
        nguoi = list(cm(a)) + [(d[0] + .5, d[1] + .5) for d in ke_dich(a)]
        p = toi_o(a)
        if p: nguoi.append(p)
        san, khoi_mau, toi = bang_chung_o(a)
        sai1, sai2 = [], []
        for r in range(HANG):
            for c in range(COT):
                if any(abs(c + .5 - q[0]) < 1.3 and -1.6 < r + .5 - q[1] < 1.3 for q in nguoi): continue
                if d0[r, c] in (KHOI, CHUA_RO) and san[r, c]: sai1.append((c, r))
                if d0[r, c] == SAN and khoi_mau[r, c]: sai2.append((c, r))
        tong[0] += 1; tong[1] += len(sai1); tong[2] += len(sai2)
        print(f"{os.path.basename(thu)[:20]} t={t:.2f} bố cục=KHỐI mà ảnh=sàn: {sai1}  bố cục=SÀN mà ảnh=khối: {sai2}")
    print(f"{tong[0]} lượt: khối->sàn {tong[1]} ô, sàn->khối {tong[2]} ô")


# ---------------- đếm ép ----------------
def doc_dong(path):
    out = []
    for s in open(path, errors="replace"):
        if s.startswith("{") and '"duong"' in s:
            try: r = json.loads(s)
            except ValueError: continue
            if r.get("toi") and r.get("duong") and not r.get("doan"): out.append(r)
    return out


def ep(path, hop_log, T_MIN=0.8):
    """đợt ép = >= T_MIN s liền cùng ô kế duong[0] mà thân tiến theo hướng đó < 0,2 ô. Chia: ô kế là vật cản thật (DiaHinh chặn lúc đó) / khác"""
    rs = doc_dong(path); kq = []; i = 0
    hl = {float(t): v for t, v in hop_log.items()}; ts = sorted(hl)
    def hop_luc(t):
        import bisect
        k = bisect.bisect_right(ts, t) - 1
        return set(map(tuple, hl[ts[k]])) if k >= 0 else set()
    while i < len(rs):
        o = tuple(rs[i]["duong"][0]); j = i
        while j + 1 < len(rs) and tuple(rs[j + 1]["duong"][0]) == o and rs[j + 1]["t"] - rs[j]["t"] < 0.6: j += 1
        d = rs[j]["t"] - rs[i]["t"]
        if d >= T_MIN:
            p0, p1 = rs[i]["toi"], rs[j]["toi"]; c0 = (int(p0[0]), int(p0[1]))
            hd = (o[0] - c0[0], o[1] - c0[1])
            if abs(hd[0]) + abs(hd[1]) == 1:
                tien = (p1[0] - p0[0]) * hd[0] + (p1[1] - p0[1]) * hd[1]
                if tien < 0.2: kq.append((rs[i]["t"], rs[j]["t"], o, o in hop_luc((rs[i]["t"] + rs[j]["t"]) / 2)))
        i = j + 1
    return kq


def lenh_ep(truoc, sau, thu):
    hl = json.load(open(sau + ".hop.json"))["hop"]
    for ten, path in (("trước (nhin7)", truoc), ("sau (SAN_TRUOC + DiaHinh)", sau)):
        kq = ep(path, hl)
        vc = [k for k in kq if k[3]]
        print(f"{os.path.basename(thu.rstrip('/'))[9:22]} {ten}: ép {len(kq)} đợt / {sum(k[1] - k[0] for k in kq):.1f} s; trong đó ô kế là vật cản thật {len(vc)} đợt / {sum(k[1] - k[0] for k in vc):.1f} s")
        for k in kq: print(f"    {k[0]:.2f}–{k[1]:.2f} -> {k[2]} {'VẬT CẢN' if k[3] else ''}")


def lenh_o(thu, os_):
    """trạng thái ô theo thời gian: các lần DiaHinh đổi + mốc 53,56 / 61,12 / 67,30 (B48)"""
    nao = NaoSan(os.path.basename(thu.rstrip("/")), False)
    moc = [53.56, 61.12, 67.30]
    for now, p in anh_cua(thu):
        a = cv2.imread(p)
        if a is None: continue
        nao.buoc(a, now)
        for t in moc:
            if abs(now - t) < 0.01: print(f"t={now:.2f}: " + "  ".join(f"{o}={'CHẶN' if o in nao.ban.hop else 'thông'}" for o in os_))
    for t, o, l, ly in nao.dia.nhat_ky:
        if o in os_: print(f"  {t:.2f} ô {o} -> {l} ({ly})")


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a: print(__doc__); sys.exit(2)
    if a[0] == "bo_cuc": kiem_bo_cuc()
    elif a[0] == "phat_lai": phat_lai(a[1], a[a.index("--ra") + 1] if "--ra" in a else None)
    elif a[0] == "ep": lenh_ep(a[1], a[2], a[3])
    elif a[0] == "o": lenh_o(a[1], [tuple(map(int, x.split(","))) for x in a[2:]])
