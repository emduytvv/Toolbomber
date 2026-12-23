"""BÀN CẢNH: chạy KHÉP KÍN não chuyên nghiệp từ một lúc có thật trong bản ghi. Máy + bom máy + thùng đi đúng như đã ghi (không phản ứng), mình do não điều khiển, bom mình + nổ lây + tia do bàn này tính.
Não chỉ thấy quá khứ. Mặc định TẮT MỌI ĐỒ (không khiên, Lò xo, Kim...) nên dính là dính. Đồng hồ ngân sách của não giả lập nên chạy lại ra y hệt.

    c = Canh(FILE.jsonl.gz); r = c.chay(gio, dai=2.5, lui=0.5, them={id bóng máy: lệch giây hiện}, phim_tre=1)  ->  Kq
    python canh.py TRAN ... [--buoc 2.0] [--dai 2.5]        rải đều cảnh cả trận sau giây 20: dính, hết đường, nối, lợi ích (so 2 bản code: đặt NAO_CU=thư mục chứa nao_pro + mon)
Thêm sau review lô 6 (mặc định TẮT, bàn 187 cảnh chạy y như trước): no_that = bóng có trong bản ghi nổ đúng lúc bản ghi mất ID (không theo tuổi thấy); nap_lenh = nạp các lệnh Space thật của bản ghi vào cửa
(bản mới giữ lịch nổ theo giờ bấm); tre = hồ sơ mạng trễ (tre.py: vị trí máy chủ thấy mình chậm sau hình, dính chấm ở vị trí đó, bóng mình hiện muộn, gói về dồn, bật vị trí); tiep = dính xong chạy tiếp (đếm);
chi_so_ghi = chỉ số bóng / nước / giày lấy theo bản ghi từng lúc (chạy cả trận từ giây 0, có pha farm). Số mới: phu_cuoi = [quả nối CUỐI của vòng phủ máy mới, quả cuối] (thước dem_phu.py)."""
import argparse, copy, gzip, json, os, random, struct, sys, time as _time
from collections import Counter, defaultdict
D = os.path.dirname(os.path.abspath(__file__)); GOC = os.path.join(D, "..", ".."); NP = os.path.join(os.environ["NAO_CU"], "nao_pro") if os.environ.get("NAO_CU") else os.path.join(D, "..")
sys.path[:0] = [NP, os.path.join(NP, "..", "nao") if os.path.isdir(os.path.join(NP, "..", "nao")) else os.path.join(GOC, "nao")]
sys.path.append(os.path.join(GOC, "do_dac"))                                # bản não đóng băng (NAO_CU) không có do_dac cạnh nó: ghi.py lấy ở bản đang chạy
sys.path.append(D); import va_vat                                         # VA_VAT=1: thân mình đi theo luật va vật ĐO được (kéo, trượt, miễn bom dưới khung); không đặt thì đi như cũ
import nao_pro as np_, vong_noi, vong_pro
from doc import NguonPhatLai
from duong import BEN, COT, VEC, cs, o_, o_cua, o_phu, tam_px
from giu_phim import DieuKhien
from kieu import SoDo
from nguy import trung_nhieu
if os.environ.get("TAT_CU") or os.environ.get("DOI"):                      # thử nghiệm: TAT_CU=1 tắt phần bảo vệ dữ liệu cũ (để tách riêng tác dụng từng sửa đổi); DOI='{"vong.loi_min": 0}' đổi thông số
    _goc = vong_pro.doc_tsp
    def _tsp():
        z = _goc()
        if os.environ.get("TAT_CU") and "cu" in z: z["cu"].update({k: 9e9 for k in ("tre_mang", "tuoi_goi", "lech_px", "nhay_tre", "nhay_tuoi", "nhay_lech", "tre_hien_la")})
        for k, v in json.loads(os.environ.get("DOI") or "{}").items():
            d = z; *dau, cuoi = k.split(".")
            for q in dau: d = d[q]
            d[cuoi] = v
        return z
    vong_pro.doc_tsp = _tsp
SO = SoDo(); NO = 2.975; TIA = 0.76; LAN = 0.033; TRE_HIEN = 0.08; NHIP = 0.0083


class DongHo:
    """thay time trong não: mỗi lần hỏi giờ trôi 25 micro giây, đầu nhịp về 0 -> ngân sách tất định"""
    def __init__(self): self.n = 0
    def perf_counter(self): self.n += 1; return 1e6 + self.n * 25e-6
    def __getattr__(self, k): return getattr(_time, k)


DH = DongHo(); np_.time = DH; vong_noi.time = DH


class Phim(DieuKhien):
    def __init__(self): super().__init__(None); self.sp = 0; self.ms = []
    def space(self): self.sp += 1
    def mon(self, o): self.ms.append(o)


class Kq:
    def __init__(self): self.dinh = None; self.het_duong = []; self.noi = 0; self.su = []; self.bong = []; self.vet = []; self.don = []; self.no = []; self.trung = 0; self.phu_moi = [0, 0]; self.goc = [0, 0]; self.sat = []; self.phu_t = []; self.goc_som = [0, 0]; self.goc_cum = [0, 0]; self.phu_cuoi = [0, 0]; self.ds_dinh = []; self.cu = [0, 0]; self.noi_cu = []      # trung = lượt máy (không khiên / nhốt) đứng trong tia bom MÌNH lúc nổ; phu_moi = [quả nối phủ ô mới có máy, quả nối]; goc = [gốc múa được nối, gốc múa đã nổ]


class Canh:
    def __init__(self, f, buoc_truoc=True):
        self.f = f; ng = NguonPhatLai(f, 0); self.S = []
        while True:
            m = ng.lay()
            if m is None:
                if ng.het: break
                continue
            if ng.s["man"] == 4 and ng.s["nguoi"] and ng.s.get("luoi"): self.S.append(dict(ng.s))
        self.kb = ng.kieu_bong; self.toi = next(n["id"] for n in self.S[0]["nguoi"] if n["minh"]); self.hien = {}; self.mat = {}; self.pw = {}
        for s in self.S:
            for b in s["bong"]: self.hien.setdefault(b[0], s["t"]); self.mat[b[0]] = s["t"]; self.pw[b[0]] = max(self.pw.get(b[0], 0), b[5])
        self._pw_thieu()
        self.minh = {b[0] for s in self.S for b in s["bong"] if b[6]}; self.v = None; self.k = 0; self.sk = []; self.k_lenh = 0
        self.lenh = [(d["t"], d["o"]) for d in (json.loads(l) for l in gzip.open(f, "rt") if '"sk":"dat"' in l[:60])]; self._moi()      # lệnh Space thật của bản ghi (giờ máy, ô)

    def _pw_thieu(self):
        """quả KHÔNG có pw trong bản ghi (máy đó không có Radar): đo từ tia THẬT lúc nó nổ = tay ngắn nhất dừng ở ô TRỐNG (quả khác nổ dây chuyền chỉ làm tay dài ra). Không đo được thì 8 như cũ.
        23/12/2026: ca 060749 g65,92 dính giả vì quả 131 (tầm thật 2) bị gán 8."""
        for i in [i for i, p in self.pw.items() if not p]:
            c, r = next((b[1], b[2]) for s in self.S for b in s["bong"] if b[0] == i); m = self.mat[i]; tia = {(z[0], z[1]) for s in self.S if m - 0.05 <= s["t"] <= m + 0.35 for z in s["tia"]}
            luoi = next(s["luoi"] for s in reversed(self.S) if s["t"] <= m); tay = []
            for dc, dr in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                k = 0
                while (c + dc * (k + 1), r + dr * (k + 1)) in tia: k += 1
                a, b = c + dc * (k + 1), r + dr * (k + 1)
                if k and 0 <= a < COT and 0 <= b < len(luoi) // COT and luoi[b * COT + a] == "0": tay.append(k)
            if tay: self.pw[i] = min(tay)

    def _moi(self):
        sk = self.sk; tsp = vong_pro.doc_tsp(); self.v = vong_pro.VongPro(Phim(), None, "cảnh", lambda ten, **k: sk.append((ten, k)), xem=True, tsp=tsp); self.k = 0; self.k_lenh = 0

    def toi_luc(self, gio, nap_lenh=False):
        """nạp quá khứ tới giây `gio` (chỉ bàn, tầm bóng, chỉ số; không chạy não cho nhanh). nap_lenh: nạp lệnh Space thật vào cửa + đối chiếu ID (bản não có _doi_chieu)"""
        v = self.v; nao = v.nao; nap_lenh = nap_lenh and hasattr(nao.cua, "_doi_chieu")
        while self.k < len(self.S) and (self.S[self.k]["gio"] < gio or self.S[self.k]["gio"] > 179 and self.k < 50):
            s = self.S[self.k]; self.k += 1; tho = (s.get("tho") or {}).get("bong") or (); bst = {i: z["bst"] for i, z in (s.get("bong_them") or {}).items()}
            s2, _ = v._mot_kieu(s, self.kb, None) if hasattr(v, "_mot_kieu") else (s, None)
            from doc import mau_tu_s
            v.stt += 1; m = mau_tu_s(s2, v.stt, self.kb, bst=bst); sks = v.ban.cap_nhat(m); v.tam.cap_nhat(v.ban, sks)
            if any(x.loai == "tran_moi" for x in sks): nao.xoa()
            if v.ban.trong_tran and v.ban.minh is not None:
                nao.tt.cap_nhat(s2, v.ban, sks, v.tam); nao.ban, nao.tam, nao.now, nao.s_tho = v.ban, v.tam, s2["t"], s2
                nao._dich()
                if nap_lenh:
                    while self.k_lenh < len(self.lenh) and self.lenh[self.k_lenh][0] <= s2["t"]: nao.cua.da_bam_space(self.lenh[self.k_lenh][1], self.lenh[self.k_lenh][0], max(v.ban.minh.suc, 1)); self.k_lenh += 1
                    nao.cua.now = s2["t"]; nao.cua._doi_chieu(v.ban, s2["t"])
        return self.k < len(self.S)

    def chay(self, gio, dai=2.5, them=None, phim_tre=1, hat=0, vet=False, tat_mon=True, no_that=False, nap_lenh=False, tre=None, tiep=False, chi_so_ghi=False, ca_bat_tu=False):
        """chạy từ giây `gio`. them = {id: lệch}: bóng MÁY đó hiện sớm (-) / muộn (+) chừng này giây. Các tham số mới: xem đầu file"""
        if self.k and self.S[self.k - 1]["gio"] > gio: self._moi()
        if not self.toi_luc(gio, nap_lenh): return None
        random.seed(int(gio * 1000) * 100 + hat); kq = Kq(); self._ct = {}; s0 = self.S[self.k - 1]; me = next(n for n in s0["nguoi"] if n["minh"])
        if me["nhot"] or me["guc"] or (me["khien"] or me["bat_tu"]) and not ca_bat_tu or s0["xong"]: return None
        sk = []; dk = Phim(); t = s0["t"]; goc = self.v; v = vong_pro.VongPro(dk, None, "cảnh", lambda ten, **k: sk.append((t, ten, k)), xem=False, tsp=vong_pro.doc_tsp())      # não MỚI + chép trí nhớ bàn (deepcopy cả vòng thì hàm nối sẵn vẫn trỏ về bản gốc)
        v.ban, v.tam, v.stt = copy.deepcopy(goc.ban), copy.deepcopy(goc.tam), goc.stt; n2 = v.nao; n2.dich_tt = copy.deepcopy(goc.nao.dich_tt); n2.pha, n2.muon = "danh", 0.0
        for a_, b_ in goc.nao.tt.__dict__.items():
            if a_ not in ("ts", "tsp", "so"): n2.tt.__dict__[a_] = copy.deepcopy(b_)
        if nap_lenh and hasattr(n2.cua, "_doi_chieu"): n2.cua.cho = list(goc.nao.cua.cho); n2.cua.gio_bam = dict(goc.nao.cua.gio_bam)
        vt = [(z["t"], next(n["x"] for n in z["nguoi"] if n["minh"]), next(n["y"] for n in z["nguoi"] if n["minh"])) for z in self.S[max(self.k - 260, 0):self.k]]; xs, ys = (me["x2"], me["y2"]) if tre else (me["x"], me["y"])      # vệt hình của mình (để biết máy chủ đang thấy mình ở đâu)
        tau = next((a for a, b, c in reversed(vt) if abs(b - xs) + abs(c - ys) <= 6), t) if tre else t; mien = -9.0; goi_so = 0; view = None; nhat = set(); dong_cu = False; rtt = 0.0; t_cu = t
        hn = s0.get("huong_nhan"); hn = tuple(hn) if hn else None; dk.giu = dk.phim = next((h for h, a in enumerate(VEC) if a == hn), None); x, y = me["x"], me["y"]; t0 = t; them = them or {}
        bong = {b[0]: [b[0], cs((b[1], b[2])), self.hien[b[0]], self.pw[b[0]] or 8, b[6], b] for b in s0["bong"]}; dem = 0; tia = {}                       # tia[ô] = [(từ, tới)]
        tia0 = {cs((z[0], z[1])) for z in s0["tia"]}; hang = []; ph = [dk.giu] * phim_tre; k = self.k; kmy = self.kb.get(self.toi, "M"); het = t0 + dai; cho_no = {}; hd_cu = False; loai = {}; chay_cu = {}; bst_m = max((z["bst"] for i, z in (s0.get("bong_them") or {}).items() if i in self.minh and z.get("bst")), default=0)
        if trung_nhieu(x, y, [o_(j) for j in tia0], SO) and not (me["bat_tu"] or me["khien"]): return None            # cảnh bắt đầu ngay trong tia: không tính
        if me["khien"]: v.nao.mon.khien_tay = t + 9; mien = t + (me["khien_ms"] or 0) / 1000.0      # ca_bat_tu: bắt đầu lúc đang có khiên: tia chỉ tính từ lúc khiên ĐÓ hết (khiên bật thêm trong bản ghi không tính)
        elif me["bat_tu"]: v.nao.mon.khien_tay = t + 9; mien = next((z["t"] for z in self.S[self.k:self.k + 400] if not next(n for n in z["nguoi"] if n["minh"])["bat_tu"]), t)      # ca_bat_tu: bắt đầu lúc còn bất tử (vừa thoát nhốt), tia chỉ tính từ lúc hết bất tử
        while t < het and k < len(self.S) - 2:
            dt = NHIP; t += dt                                              # nhịp đều 8,3 ms, bàn lấy mẫu ghi gần nhất (bản ghi có lúc đứt 60-90 ms)
            while k < len(self.S) - 1 and self.S[k + 1]["t"] <= t: k += 1
            r = {**self.S[k], "gio": self.S[k]["gio"] + t - self.S[k]["t"], "t": t}; 
            if r["xong"] or r["man"] != 4: break
            luoi = r["luoi"]; me_r = next(n for n in r["nguoi"] if n["minh"])
            if chi_so_ghi: me = me_r
            # ---- mình đi
            h = ph.pop(0) if phim_tre else dk.giu; ph.append(dk.giu) if phim_tre else None; o = o_cua(x, y); cx, cy = tam_px(o); v_ = 33.3 * max(me["toc"], 1) * 0.97
            if va_vat.BAT: x, y = va_vat.di(x, y, h, v_ * dt, luoi, {z[1] for z in bong.values()}); o = o_cua(x, y)
            elif h is not None:
                a, b_ = VEC[h]; q = v_ * dt; e = (x - cx) * a + (y - cy) * b_; j = next((j for g, j in BEN[o] if g == h), None)
                if j is None or luoi[j] != "0" or any(z[1] == j for z in bong.values()): q = min(q, max(0.0, -e))
                x += a * q; y += b_ * q; o = o_cua(x, y)
            if tre:                                                          # MẠNG TRỄ (khung giờ của máy mình): máy chủ thấy mình ở chỗ hình đã đứng `rtt` giây trước, x2 / y2 báo về cũng là chỗ đó, tia chấm trúng ở chỗ đó
                g1, g2 = t_cu - t0 + gio, t - t0 + gio; t_cu = t; rtt = tre.rtt(g2); dong = tre.dong(g2); vt.append((t, x, y))
                if not dong:
                    tau = max(tau, t - rtt)
                    while len(vt) > 2 and vt[1][0] <= tau: vt.pop(0)
                    xs, ys = vt[0][1], vt[0][2]
                if tre.sua(g1, g2) and abs(x - xs) + abs(y - ys) > 3: kq.su.append((r["gio"], "bật vị trí", (round(x), round(y)), (round(xs), round(ys)))); x, y = xs, ys; o = o_cua(x, y); vt = [(t, x, y)]; tau = t      # máy chủ sửa vị trí: hình bật về chỗ máy chủ thấy
                goi_moi = tre.goi(g1, g2) or view is None
            # ---- bóng mới
            for b in r["bong"]:
                if b[0] not in bong and b[0] not in self.minh and b[0] not in cho_no and self.hien[b[0]] > t0 and t >= self.hien[b[0]] + them.get(b[0], 0): bong[b[0]] = [b[0], cs((b[1], b[2])), t, self.pw[b[0]] or 8, "", b]; kq.su.append((r["gio"], "máy thả", b[0], (b[1], b[2])))
            for i, lech in them.items():
                if lech < 0 and i not in bong and i not in cho_no and self.hien[i] > t >= self.hien[i] + lech:
                    q = next(b for s in self.S[k:] for b in s["bong"] if b[0] == i); bong[i] = [i, cs((q[1], q[2])), t, self.pw[i] or 8, "", q]; kq.su.append((r["gio"], "máy thả", i, (q[1], q[2])))
            for z in [z for z in hang if z[0] <= t]:
                hang.remove(z)
                if not any(w[1] == z[1] for w in bong.values()) and luoi[z[1]] == "0": dem += 1; bst_m += 1; self._cham_hien(kq, z[1], bong, chay_cu, r, luoi, me["suc"], z[2], 10 ** 6 + dem, loai, z[3] if len(z) > 3 else None); bong[10 ** 6 + dem] = [10 ** 6 + dem, z[1], t, me["suc"], kmy, None]; kq.bong.append((r["gio"], o_(z[1])))
            # ---- nổ
            cum = []; no = [i for i, z in bong.items() if t - z[2] >= NO and not (z[5] and z[5][0] in self.minh and False) and not (no_that and i < 10 ** 6 and self.mat[i] < self.S[-1]["t"])]; da = set()
            if no_that: no += [i for i in bong if i < 10 ** 6 and self.mat[i] < self.S[-1]["t"] and t > self.mat[i]]      # bóng có trong bản ghi: nổ đúng lúc bản ghi mất ID (mạng trễ thì tuổi thấy không còn là 2,975 s)
            no += [i for i, z in bong.items() if i in self.mat and i not in self.minh and t > self.mat[i] + 0.02 and t - z[2] < NO - 0.05 and self.mat[i] < self.S[-1]["t"] and i not in no and not any(cs((w[0], w[1])) == z[1] for w in ()) and i in cho_no]      # (chừa chỗ) máy kích sớm
            while no:
                i = no.pop()
                if i in da or i not in bong: continue
                kq.no.append((round(r["gio"], 3), i, o_(z0[1]) if (z0 := bong[i]) else None, round(t - z0[2], 2), z0[3])); da.add(i); z = bong.pop(i); cum.append(z); cho_no[i] = t; p = o_phu(self.S[max(k - 5, 0)]["luoi"], z[1], min(z[3], 14))[0]      # lưới ~35 ms trước: thùng vỡ vì chính vụ này vẫn chặn tia
                for j in p: d = abs(j % 15 - z[1] % 15) + abs(j // 15 - z[1] // 15); a = t + LAN * max(0, d - 1); tia.setdefault(j, []).append((a, a + TIA))
                no += [m for m, w in bong.items() if w[1] in p and t - w[2] >= 0.15]      # bom hiện < 0,15 s trước cụm nổ thì KHÔNG nổ cùng (0 / 4, sống đủ 2,96 s: review lô 3)
            if cum:
                cua_minh = [z for z in cum if z[0] in self.minh or z[0] >= 10 ** 6]
                if cua_minh:
                    V_ = set().union(*(o_phu(luoi, z[1], min(z[3], 14))[0] for z in cua_minh)); r5 = self.S[min(k + 7, len(self.S) - 1)]; kq.trung += sum(o_cua(n["x2"], n["y2"]) in V_ for n in r5["nguoi"] if not (n["minh"] or n["nhot"] or n["khien"] or n["bat_tu"] or n["guc"]))      # ~0,06 s sau
                    vg = [z for z in cua_minh if str(loai.get(z[0], "")).startswith("vong")]
                    if vg: kq.sat.append(round(t - max(z[2] for z in vg), 3))      # quả nối CUỐI thật của cụm hiện lúc gốc còn bao nhiêu giây (thước dem_sat)
                    mua = [z for z in cua_minh if loai.get(z[0]) == "mua"]
                    for z in mua:
                        n_ = any(w is not z and 0.03 < t - w[2] < 0.9 and w[0] >= 10 ** 6 for w in cua_minh); kq.goc[1] += 1; kq.goc[0] += n_
                        if t - z[2] < 2.7: kq.goc_som[1] += 1; kq.goc_som[0] += n_      # gốc bị kéo nổ sớm (tuổi < 2,7 s)
                    if mua: kq.goc_cum[1] += 1; kq.goc_cum[0] += any(0.03 < t - w[2] < 0.9 and w[0] >= 10 ** 6 and w not in mua for w in cua_minh)      # mỗi CỤM có gốc múa tính 1 lần (một quả nối không tính cho 3 gốc)
            chay = chay_cu = {j: max(b - t for a, b in ks if a <= t < b) for j, ks in tia.items() if any(a <= t < b for a, b in ks)}
            rt = {cs((z[0], z[1])): max(z[2], 0) + 0.12 for z in r["tia"]}; tia0 &= set(rt)      # tia có từ trước cảnh: theo đúng bản ghi
            for j in tia0: chay[j] = max(chay.get(j, 0), rt[j])
            px, py = (xs, ys) if tre else (x, y)
            if t >= mien and trung_nhieu(px, py, [o_(j) for j in chay], SO):
                dd = (round(r["gio"], 3), o_(o_cua(px, py)), (round(px - tam_px(o_cua(px, py))[0]), round(py - tam_px(o_cua(px, py))[1])), v.q and (v.q.viec, v.q.ly_do), (round(x), round(y))); kq.ds_dinh.append(dd); kq.su.append((r["gio"], "DÍNH", dd)); kq.dinh = kq.dinh or dd
                if tiep: mien = t + 2.0; x, y = px, py; o = o_cua(x, y); vt = [(t, x, y)]; tau = t      # chạy tiếp để đếm: coi như thoát ngay, bất tử 2 s, hình bật về chỗ bị dính
            if kq.dinh and not tiep: break
            # ---- mẫu đưa cho não
            m2 = {**me_r, "x": x, "y": y, "x2": x, "y2": y, "nhot": 0, "khien": int(t < mien and ca_bat_tu), "khien_ms": int(max(mien - t, 0) * 1000) if ca_bat_tu else 0, "bat_tu": 0, "guc": 0, "song": 1, "toc": me["toc"], "suc": me["suc"], "bong": me["bong"], "di": int(dk.giu is not None)}
            s = {**r, "nguoi": [m2 if n["minh"] else n for n in r["nguoi"]], "bong": [(z[0], *o_(z[1]), 0, 0, z[3] if z[4] or (z[5] and z[5][5]) else 0, z[4]) for z in bong.values()], "tia": [(*o_(j), min(c - 0.12, 0.64) if c > 0.12 else 0.0, 1, 0) for j, c in chay.items()], "tho": None, "phi_tieu": (), "huong_nhan": VEC[dk.giu] if dk.giu is not None else (0, 0)}
            if tat_mon: s["tui"] = {}
            s["tho"] = {"bong": [self._tho(z, r, bst_m) for z in bong.values()], "bay": [bytes.fromhex(h_) for h_ in r.get("tho_bay") or ()], "nguoi": ()}; dk.sp = 0; dk.ms = []; DH.n = 0
            if chi_so_ghi:                                                   # chạy dài từ đầu trận: món mình đã đi qua thì coi như đã nhặt (chỉ số vẫn theo bản ghi)
                for d_ in r["do"]:
                    if d_[3] <= 0 and cs((d_[0], d_[1])) == o: nhat.add((d_[0], d_[1], d_[2]))
                if nhat: s["do"] = [d_ for d_ in r["do"] if (d_[0], d_[1], d_[2]) not in nhat]
            if tre:                                                          # gói về dồn: thế giới (bóng, tia, máy, lưới, vị trí báo về) chỉ mới lại khi có gói; hình của mình thì luôn mới
                if goi_moi: goi_so += 1; view = {k_: s[k_] for k_ in ("bong", "tia", "tho", "luoi", "do")}; view["may"] = [n for n in s["nguoi"] if not n["minh"]]; view["xs"] = (xs, ys); view["rtt"] = rtt; view["vt"] = next(k_ for k_, n in enumerate(s["nguoi"]) if n["minh"])
                m2 = {**m2, "x2": view["xs"][0], "y2": view["xs"][1]}; s = {**s, **{k_: view[k_] for k_ in ("bong", "tia", "tho", "luoi", "do")}, "nguoi": view["may"][:view["vt"]] + [m2] + view["may"][view["vt"]:], "tre_mang": max(view["rtt"] - 0.045, 0.0), "goi": goi_so}
            v.xu_ly(s, self.kb, () if tat_mon else ("spring",) * 0); hd = bool(v.q and v.q.viec == "cuu_nguy"); cu_ = bool(getattr(v.nao.tt, "cu", False)); kq.cu[1] += 1; kq.cu[0] += cu_; cu_ = cu_ or bool(getattr(v.nao.tt, "ngung_noi", False))
            if hd and not hd_cu: kq.het_duong.append(round(r["gio"], 3)); kq.su.append((r["gio"], "hết đường", o_(o)))
            hd_cu = hd
            if vet: kq.vet.append((round(r["gio"], 3), o_(o), round(x - tam_px(o)[0]), round(y - tam_px(o)[1]), v.q and v.q.viec, v.q and v.q.dich >= 0 and o_(v.q.dich), v.q and v.q.huong, v.q and v.q.bac, round(min(v.q.du, 9), 2)))
            if dk.sp:
                ob = o_cua(x, y + 4)      # ô bom = ô chứa (x, y + 4) của HÌNH (SO_DO mục L); trước 23/12/2026 lấy nhầm (x, y)
                kieu = next((b_["kieu"] for a_, b_ in ((y_[1], y_[2]) for y_ in reversed(sk[-6:])) if a_ == "pro_don"), "?"); hang.append((t + TRE_HIEN + (max(rtt - 0.086, 0.0) if tre else 0.0), ob, kieu, sum(1 for y_ in sk if y_[1] == "pro_vong_tha") - 1 if kieu.startswith("vong") else None)); kq.su.append((r["gio"], "mình thả", o_(ob)))
                if tre and (cu_ or rtt >= 0.2) and kieu not in ("farm", "mua"): kq.noi_cu.append((round(r["gio"], 2), kieu, o_(ob), round(rtt, 3), cu_))      # nối sát / đòn lúc mạng đang trễ: phải là 0
        L = [k_["k"] for _, ten, k_ in sk if ten == "pro_vong_tha"]; cuoi = {n for n in range(len(L)) if n + 1 == len(L) or L[n + 1] <= L[n]}; kq.phu_cuoi = [sum(self._ct.get(n, False) for n in cuoi if n in self._ct), sum(n in self._ct for n in cuoi)]
        kq.sk = sk; kq.x, kq.y = x, y; kq.don = [(ten, k) for _, ten, k in sk if ten in ("pro_don", "pro_vong_tha")]; return kq

    _ct = {}
    def _cham_hien(self, kq, i, bong, chay, r, luoi, suc, kieu, id_, loai, stt=None):
        """quả của mình vừa HIỆN: nếu là quả nối thì có máy đứng trong phần nó phủ thêm không (thước dem_phu.py). stt = thứ tự lệnh pro_vong_tha của quả này (để biết quả nào là quả CUỐI của vòng)"""
        loai[id_] = kieu
        if not kieu.startswith("vong"): return
        cu = set(chay)
        for z in bong.values(): cu |= set(o_phu(luoi, z[1], min(z[3], 14))[0])
        moi = set(o_phu(luoi, i, min(suc, 14))[0]) - cu; kq.phu_moi[1] += 1; tr = any(o_cua(n["x2"], n["y2"]) in moi for n in r["nguoi"] if not (n["minh"] or n["nhot"] or n["khien"] or n["bat_tu"] or n["guc"])); kq.phu_moi[0] += tr
        if tr: kq.phu_t.append(round(r["gio"], 2))
        if stt is not None: self._ct[stt] = tr

    def _tho(self, z, r, bst):
        e = bytearray(0x90); b = (r.get("bong_them") or {}).get(z[0]) or next((s["bong_them"].get(z[0]) for s in self.S[self.k:self.k + 400:40] if z[0] in (s.get("bong_them") or {})), None); struct.pack_into("<i", e, 0x88, b["bst"] if b else 0); return bytes(e)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("tran", nargs="+"); ap.add_argument("--buoc", type=float, default=2.0); ap.add_argument("--dai", type=float, default=2.5); ap.add_argument("--tu", type=float, default=20.0, help="giây của cảnh đầu (dời mốc: 21.5, 22.05)"); ap.add_argument("--den", type=float, default=176.0); ap.add_argument("--in", dest="ke", action="store_true"); a = ap.parse_args(); T = Counter(); LY = Counter()
    for f in a.tran:
        import glob; c = Canh(sorted(glob.glob(os.path.join(GOC, "do_dac", "ban_ghi", f"2026*_{f}_pro.jsonl.gz")))[0]); g = a.tu
        while g < a.den:
            r = c.chay(g, a.dai)
            if r:
                T["canh"] += 1; T["dinh"] += r.dinh is not None; T["het_duong"] += bool(r.het_duong); T["qua"] += len(r.bong); T["noi"] += r.phu_moi[1]; T["noi_phu_moi"] += r.phu_moi[0]; T["trung"] += r.trung; T["goc_mua"] += r.goc[1]; T["goc_noi"] += r.goc[0]; T["mon_rut"] += sum(b == "pro_rut_chac" for _, b, _ in r.sk); T["goc_som"] += r.goc_som[1]; T["goc_som_noi"] += r.goc_som[0]; T["cum"] += r.goc_cum[1]; T["cum_noi"] += r.goc_cum[0]; T["sat_n"] += len(r.sat); T["sat_ok"] += sum(q <= 0.35 for q in r.sat); T["cuoi_n"] += r.phu_cuoi[1]; T["cuoi_phu_moi"] += r.phu_cuoi[0]; T["nhip_cu"] += r.cu[0]; T["vong_bo"] += sum(b == "pro_vong" and k.get("tha", 0) == 0 for _, b, k in r.sk); T["het_dong_qua"] += sum(b == "pro_vong" and k.get("bac") == "cua_khong_cho_qua_ke" for _, b, k in r.sk); LY.update(f'{k["vi"]}:{k.get("bac", "")}:{k.get("tha", 0)}' for _, b, k in r.sk if b == "pro_vong")
                if r.dinh: print(f, "cảnh từ giây", g, "DÍNH", r.dinh, "| su", [(round(z[0], 2), *z[1:3]) for z in r.su][-8:], flush=True)
                elif r.het_duong and a.ke: print(f, "cảnh từ giây", g, "hết đường", r.het_duong, flush=True)
            g += a.buoc
        print(f, dict(T), flush=True)
    print("LY_DO_VONG", dict(LY.most_common(14)), flush=True)
