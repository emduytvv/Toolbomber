"""MỔ XẺ 1 trận từ BẢN GHI (không dựa vào lời bot tự khai): mỗi lần dính do bóng nào, biết trước bao lâu, có đường thoát không, lỗi loại gì;
đếm di chuyển / farm / nhặt và kết luận SẠCH / DÍNH / KHÔNG TÍNH (CHOT mục 9: không ăn gian trận sạch).

    python nao/mo_xe.py FILE.jsonl.gz [...]   [--json RA.json]
Phát lại bản ghi qua đúng não đang có (chế độ xem), không đụng game. Ngưỡng: nguong_tran.json (null = chưa có, không kết luận SẠCH).
"""
import argparse, gc, gzip, json, os, sys
from collections import Counter, defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kieu import SoDo, ten_do, COT, HANG
from doc import NguonPhatLai
from ban import Ban
from tam import Tam
from nguy import trung_nhieu, dien_tich_chong
from duong import BEN, MAI, cs, o_, o_cua, o_phu
from viec import BoNao

D = os.path.dirname(os.path.abspath(__file__)); TRE = 0.086


def doc_json(ten):
    with open(os.path.join(D, ten), encoding="utf-8") as f: return json.load(f)


class BanGhi:
    """chạy lại não trên bản ghi; nhip = [(t, giờ, x, y, qd, khoảng nguy từng ô)]. cb(bg, mau, qd) gọi mỗi nhịp trong trận"""
    def __init__(self, file, cb=None):
        self.file = file; so = self.so = SoDo(); self.ts = doc_json("thong_so_choi.json"); ng = NguonPhatLai(file, 0); self.ban = Ban(so); self.tam = Tam(so); self.nao = BoNao(so, self.ts, xem=True)
        self.nhip = []; self.tia = defaultdict(list); self.dinh = []; self.vo = []; self.mon = {}; self.ap = []; self._phu = {}; self.bong_de = {}; self.hut = 0.0; self.cuoi = "mat_mau"; dang = {}; cu = None; giu = None; gc.disable()
        while True:
            m = ng.lay()
            if m is None:
                if ng.het: break
                continue
            b = self.ban; sks = b.cap_nhat(m); self.tam.cap_nhat(b, sks)
            if any(k.loai == "tran_moi" for k in sks) and len(self.nhip) < 200:       # mẫu thừa của trận cũ ở đầu file
                self.nhip.clear(); self.tia.clear(); self.dinh.clear(); self.vo.clear(); self.mon.clear(); self.ap.clear(); self.bong_de.clear(); self.hut = 0.0; self.cuoi = "mat_mau"; dang.clear(); cu = None
            if not b.trong_tran or b.minh is None: continue
            q = self.nao.quyet(b, self.tam, ng.s, sks, giu); giu = q.huong
            for k in sks:
                if k.loai == "thung_vo": self.vo.append((k.t, k.du["r"] * COT + k.du["c"]))
                elif k.loai == "khoang_mat" and not b.xong and (not self.nhip or m.gio > self.nhip[-1][1] + 0.05): self.hut += k.du["den"] - k.du["tu"]      # chỉ tính lúc trận đang chạy; hở lúc chuyển màn sau khi hết giờ không phải mất mẫu
                elif k.loai == "do_nhat" and b.minh.id in k.du["nguoi"]: self.mon.setdefault((cs((k.du["c"], k.du["r"])), k.du["ma"]), [0.0, False])[1] = True
            co = {cs(o) for o, v in b.tia_o.items() if v and 0 <= o[0] < COT and 0 <= o[1] < HANG}
            for i in co - dang.keys(): dang[i] = m.t
            for i in [i for i in dang if i not in co]: self.tia[i].append((dang.pop(i), m.t))
            n = b.minh; a = (bool(n.nhot), bool(n.khien), bool(n.guc))
            if cu and not cu[2]:
                loai = "nhot" if a[0] and not cu[0] else "khien_tu_dong" if a[1] and not cu[1] else "guc" if a[2] and not cu[0] else None
                if loai: self.dinh.append((m.t, m.gio, loai, n.x, n.y))
                if a[2]: self.cuoi = "guc"
            cu = a
            if b.xong and self.cuoi != "guc": self.cuoi = "du_tran"
            if q.viec == "ngoai": continue
            kq = self.nao.kq
            if q.viec != "nhot" and kq and self.nhip:
                for d in m.do:
                    i = cs((d.c, d.r))
                    if d.dem_bay <= 0 and d.ma in self.nao.can and i in kq.sach and len(kq.duong(i)) - 1 <= self.ts["gan_o"]: self.mon.setdefault((i, d.ma), [0.0, False])[0] += min(m.t - self.nhip[-1][0], 0.05)
            self.nhip.append((m.t, m.gio, n.x, n.y, q, self.nao.san.khoang)); self._ap_luc(b, n)
            if cb: cb(self, m, q)
        for i, t in dang.items(): self.tia[i].append((t, self.nhip[-1][0] if self.nhip else t))
        ng.dong(); gc.enable()

    def _ap_luc(self, b, n):
        """ÁP LỰC: máy gần nhất (ô, đếm ngang + dọc) + bóng MÁY đang nằm có vùng nổ phủ ô mình / ô kề"""
        i = o_cua(n.x, n.y); c, r = o_(i); kc = min((abs(int(z.vt[0] // 40) - c) + abs(int(z.vt[1] // 40) - r) for z in b.may if z.song and not z.guc), default=99); quanh = {i} | {j for _, j in BEN[i]}; de = 0
        for x in b.bong.values():
            if x.mat or x.id in self.nao.tt.bong_minh: continue
            kh = (x.id, b.luoi)
            if self._phu.get(x.id, (None,))[0] != kh: self._phu[x.id] = (kh, o_phu(b.luoi, cs(x.o), self.tam.tam_ne(x.id)[0])[0])
            if quanh & self._phu[x.id][1]: de += 1; self.bong_de.setdefault(x.id, self.nhip[-1][0])
        self.ap.append((kc, de))

    def tia_luc(self, i, t): return any(a <= t <= b for a, b in self.tia.get(i, ()))

    def trung_that(self, x, y, t):
        """đứng ở (x, y) lúc t có trúng tia THẬT không -> ô tia | None (vùng trúng đo được, không cộng biên)"""
        c, r = int(x // 40), int(y // 40)
        co = [(q, k) for k in (r, r + 1) for q in (c, c - 1, c + 1) if 0 <= q < COT and 0 <= k < HANG and self.tia_luc(k * COT + q, t)]
        return cs(max(co, key=lambda o: dien_tich_chong(x, y, o))) if co and trung_nhieu(x, y, co, self.so) else None

    def nguon_tia(self, i, t):
        """bóng đã tạo tia ở ô i quanh lúc t, khớp giờ nhất trước: [(lệch, id, hiện trước khi nổ mấy giây, ô, giờ hiện, giờ nổ)]"""
        ra = []; hien = next((a for a, z in self.tia.get(i, ()) if a <= t + 0.05 <= z + 0.1), t)
        for b in self.ban.bong.values():
            if not b.mat or not (-0.05 <= t - b.t_mat <= 1.3) or i not in o_phu(b.luoi_no or self.ban.luoi, cs(b.o), (lambda z: z.tam_ne if z else 14)(self.tam.tam_cua(b.id)))[0]: continue
            k = abs(b.c - i % COT) + abs(b.r - i // COT); ra.append((abs(hien - b.t_mat - 0.033 * max(0, k - 1)), b.id, b.t_mat - b.t_dau, b.o, b.t_dau, b.t_mat))
        return sorted(ra)


def mo_dinh(bg, d):
    """1 lần dính -> dict kết luận"""
    t, gio, loai, x, y = d; ns = [n for n in bg.nhip if t - 4 <= n[0] <= t]; o = None
    for n in reversed(ns[-40:]):                                            # server thấy mình trễ ~86 ms
        for lech in (TRE, 0.0, 0.15):
            o = bg.trung_that(n[2], n[3], min(n[0] + lech, t + 0.1))
            if o is not None: break
        if o is not None: break
    r = {"gio": round(gio, 2), "loai": loai, "dung": o_(o_cua(x, y)), "lech_tam": (round(x % 40 - 20), round(y % 40 - 20)), "o_tia": o if o is None else o_(o)}
    ng = bg.nguon_tia(o, t) if o is not None else []
    if ng: r["bong"] = {"id": ng[0][1], "o": ng[0][3], "thay_truoc_no_s": round(ng[0][2], 2), "cua_minh": ng[0][1] in bg.nao.tt.bong_minh}
    co = [n for n in ns if n[4].muc < 2 and n[4].viec != "nhot"]; r["con_duong_lan_cuoi_truoc_s"] = round(t - co[-1][0], 2) if co else None
    if co: q = co[-1][4]; r["le_ra_di"] = [o_(i) for i in q.duong[:6]]; r["viec_luc_do"] = q.viec
    truoc = [n for n in ns if 0.15 <= t - n[0] <= 0.9]; qua = [n[4].du for n in truoc if not n[4].sach and len(n[4].duong) > 1 and 0 < n[4].du < MAI]
    if o is None: r["loi"] = "khong_ro_nguon"
    elif ng and ng[0][2] < 0.5: r["loi"] = "bong_vua_hien_da_no (nổ lây, không kịp)"
    elif truoc and not any(a <= t <= b + 0.1 for a, b in truoc[-1][5][o]): r["loi"] = "du_bao_thieu (trước 0,15 s vẫn chưa báo ô này)"
    elif truoc and all(n[4].sach for n in truoc): r["loi"] = "buoc_tu_o_sach_vao_tia (đã báo trước)"
    elif co and t - co[-1][0] > 0.3: r["loi"] = "het_duong"
    elif qua: r["loi"] = "dinh_khi_di_qua_o_chua_no"; r["du_nho_nhat_s"] = round(min(qua), 3)
    else: r["loi"] = "dieu_khien (còn đường mà không ra kịp)"
    return r


def doc_phim(file):
    """[(t, mã, xuống)] từ bản ghi"""
    ra = []
    with gzip.open(file, "rt") as f:
        while True:
            try: l = f.readline()
            except (EOFError, OSError): break
            if not l: break
            if '"phim"' in l[:60]: d = json.loads(l); ra.append((d["t"], *d["phim"]))
    return ra


def thong_ke(bg):
    ns = bg.nhip; r = {}; tt = bg.nao.tt
    if len(ns) < 50: return None
    giay = sum(min(b[0] - a[0], 0.1) for a, b in zip(ns, ns[1:])); r["song_s"] = round(giay, 1); r["ket_thuc"] = bg.cuoi; r["mat_mau_s"] = round(bg.hut, 2)
    mb = [b for b in bg.ban.bong.values() if b.id in tt.bong_minh]; r["bong_dat"] = len(mb); r["bong_moi_phut"] = round(60 * len(mb) / max(giay, 1), 1); vo = set()
    for b in mb:
        if b.mat: th = set(o_phu(b.luoi_no or bg.ban.luoi, cs(b.o), bg.tam.tam_ne(b.id)[0])[1]); vo |= {(i, round(t, 3)) for t, i in bg.vo if i in th and abs(t - b.t_mat) < 0.6}
    r["thung_minh_pha"] = len(vo); r["thung_ca_tran"] = len(bg.vo); td = sorted(b.t_dau for b in mb); j = 0; bo = 0.0; qq = Counter()
    for a, b in zip(ns, ns[1:]):
        dt = min(b[0] - a[0], 0.1); qq[o_cua(a[2], a[3])] += dt
        while j < len(td) and td[j] < a[0]: j += 1
        if a[4].space and not (j < len(td) and td[j] < a[0] + 0.4): bo += dt      # đang đứng chỗ phá được thùng, cửa cho đặt, mà không đặt
    k = dung = tong = 0; neo = None; dai = (0.0, 0.0, None); yen = 0.0; truoc = None
    for n in ns:
        if n[1] < 0.05: continue                                            # đang đếm ngược, chưa ai đi được
        tong += 1
        while ns[k][0] < n[0] - 0.3 or ns[k][1] < 0.05: k += 1
        dung += n[0] - ns[k][0] > 0.28 and abs(n[2] - ns[k][2]) + abs(n[3] - ns[k][3]) < 2
        if neo is None or abs(n[2] - neo[0]) + abs(n[3] - neo[1]) > 20: neo, yen = (n[2], n[3]), 0.0
        elif not _nguy_quanh(n): yen += min(n[0] - truoc, 0.1); dai = max(dai, (round(yen, 1), round(n[1], 1), o_(o_cua(n[2], n[3]))))
        truoc = n[0]
    r["dung_mot_cho_lau_nhat"] = {"giay": dai[0], "toi_giay": dai[1], "o": dai[2]}
    r["giay_bo_co_hoi_dat"] = round(bo, 1); r["phan_tram_dung"] = round(100 * dung / max(tong, 1), 1); r["so_o_da_qua"] = len(qq)
    r["phan_tram_quanh_quan_5x5"] = round(100 * max(sum(v for i, v in qq.items() if abs(i % COT - c) <= 2 and abs(i // COT - h) <= 2) for c in range(COT) for h in range(HANG)) / max(giay, 1), 1)
    r["mon_nhat"] = dict(Counter(ten_do(m) for (i, m), v in bg.mon.items() if v[1])); r["mon_gan_bo"] = sum(1 for v in bg.mon.values() if v[0] >= 1.5 and not v[1])
    ph = doc_phim(bg.file); giu = set(); k = khong = 0
    for n in ns:
        while k < len(ph) and ph[k][0] <= n[0]: (giu.add if ph[k][2] else giu.discard)(ph[k][1]); k += 1
        khong += not giu & {123, 124, 125, 126}
    r["phan_tram_khong_phim_huong"] = round(100 * khong / len(ns), 1); r["nhip_het_duong"] = sum(n[4].muc == 2 for n in ns); r["nhip_thu_bien"] = sum(n[4].muc == 1 for n in ns); qua = []; dang = None
    for n in ns:                                                            # mỗi lần ở trong vùng sắp nổ: giờ dư nhỏ nhất
        if not n[4].sach and n[4].du < MAI and n[4].viec != "nhot": dang = n[4].du if dang is None else min(dang, n[4].du)
        elif dang is not None: qua.append(dang); dang = None
    r["ap_luc"] = ap_luc(bg); r["lan_trong_vung_sap_no"] = len(qua); r["du_nho_nhat_moi_lan_s"] = [round(x, 2) for x in sorted(qua)[:8]]
    return r


def _nguy_quanh(n):
    """trong 2 ô quanh mình có ô đang có tia / sẽ nổ không (theo lịch nguy lúc đó)"""
    i = o_cua(n[2], n[3]); c, r = o_(i)
    return any(n[5][b * COT + a] for a in range(max(0, c - 2), min(COT, c + 3)) for b in range(max(0, r - 2), min(HANG, r + 3)) if abs(a - c) + abs(b - r) <= 2)


def ap_luc(bg):
    """chỉ in, chưa làm ngưỡng: 0 dính là do né giỏi hay do ở xa"""
    het = max((t for t, _ in bg.vo), default=0.0); ra = {}; con = bg.ban.luoi.count("2") if bg.ban.luoi else 0
    for ten, loc in (("ca_tran", lambda t: True), ("con_thung", lambda t: t <= het), ("het_thung", lambda t: t > het)):
        xs = [a for n, a in zip(bg.nhip, bg.ap) if loc(n[0]) and n[1] > 0.05]
        if xs: ra[ten] = {"giay": round(sum(min(b[0] - a[0], 0.1) for a, b in zip(bg.nhip, bg.nhip[1:]) if loc(a[0]) and a[1] > 0.05)), "pt_may_trong_4_o": round(100 * sum(k <= 4 for k, _ in xs) / len(xs)),
                          "pt_co_bong_may_phu_minh_hoac_ke": round(100 * sum(d > 0 for _, d in xs) / len(xs)), "so_bong_may_phu": sum(loc(t) for t in bg.bong_de.values())}
    ra["bong_may_ca_tran"] = sum(b.id not in bg.nao.tt.bong_minh for b in bg.ban.bong.values()); ra["thung_con_cuoi_tran"] = con; return ra


def ket_luan(r, dinh, ng):
    """SẠCH / DÍNH / KHÔNG TÍNH + lý do (mức null: chỉ in, không xét)"""
    if dinh: return "DÍNH", f"{len(dinh)} lần"
    if r["ket_thuc"] != "du_tran": return "KHÔNG TÍNH", f"trận không đủ: {r['ket_thuc']}"
    if r["mat_mau_s"] > 0: return "KHÔNG TÍNH", f"mất mẫu {r['mat_mau_s']} s"
    do = {"thung_pha_min": r["thung_minh_pha"], "bong_dat_min": r["bong_dat"], "dung_mot_cho_giay_max": r["dung_mot_cho_lau_nhat"]["giay"], "giay_bo_co_hoi_max": r["giay_bo_co_hoi_dat"], "mon_gan_bo_max": r["mon_gan_bo"],
          "phan_tram_dung_max": r["phan_tram_dung"], "phan_tram_khong_phim_max": r["phan_tram_khong_phim_huong"], "phan_tram_quanh_quan_max": r["phan_tram_quanh_quan_5x5"]}
    if all(ng.get(k) is None for k in do): return "KHÔNG TÍNH", "0 dính nhưng CHƯA CÓ NGƯỠNG chống ăn gian"
    hong = [f"{k} {v} (mức {ng[k]})" for k, v in do.items() if ng.get(k) is not None and (v < ng[k] if k.endswith("_min") else v > ng[k])]
    return ("KHÔNG TÍNH", "không dính nhưng " + "; ".join(hong)) if hong else ("SẠCH", "0 dính, đủ mức farm / di chuyển / nhặt")


def mo(file, bg=None):
    bg = bg or BanGhi(file); r = thong_ke(bg)
    if r is None: return {"file": os.path.basename(file), "ket_luan": "KHÔNG TÍNH", "ly_do": "quá ít mẫu", "dinh": []}
    ds = [mo_dinh(bg, d) for d in bg.dinh]; kl, ly = ket_luan(r, ds, doc_json("nguong_tran.json"))
    return {"file": os.path.basename(file), "ket_luan": kl, "ly_do": ly, "dinh": ds, **r}


def in_ra(r):
    print(f"\n=== {r['file']}: {r['ket_luan']} ({r['ly_do']})")
    for d in r["dinh"]:
        print(f"  DÍNH {d['gio']:.1f} s {d['loai']} ở {d['dung']} lệch {d['lech_tam']} | tia {d['o_tia']} bóng {d.get('bong')} | {d['loi']}" + (f", dư {d['du_nho_nhat_s']} s" if "du_nho_nhat_s" in d else "")
              + f" | còn đường lần cuối trước {d['con_duong_lan_cuoi_truoc_s']} s: {d.get('viec_luc_do')} {d.get('le_ra_di')}")
    for k, v in r.items():
        if k not in ("file", "ket_luan", "ly_do", "dinh"): print(f"  {k}: {v}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); ap.add_argument("file", nargs="+"); ap.add_argument("--json"); a = ap.parse_args(); ra = []
    for f in a.file: ra.append(mo(f)); in_ra(ra[-1]); sys.stdout.flush()
    if a.json:
        with open(a.json, "w") as f: json.dump(ra, f, ensure_ascii=False, indent=1, default=str)
