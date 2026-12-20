"""BÀN CẢNH: chạy KHÉP KÍN não chuyên nghiệp từ một lúc có thật trong bản ghi. Máy + bom máy + thùng đi đúng như đã ghi (không phản ứng), mình do não điều khiển, bom mình + nổ lây + tia do bàn này tính.
Não chỉ thấy quá khứ. Mặc định TẮT MỌI ĐỒ (không khiên, Lò xo, Kim...) nên dính là dính. Đồng hồ ngân sách của não giả lập nên chạy lại ra y hệt.

    c = Canh(FILE.jsonl.gz); r = c.chay(gio, dai=2.5, lui=0.5, them={id bóng máy: lệch giây hiện}, phim_tre=1)  ->  Kq
    python canh.py TRAN ... [--buoc 2.0] [--dai 2.5]        rải đều cảnh cả trận sau giây 20: dính, hết đường, nối, lợi ích (so 2 bản code: đặt NAO_CU=thư mục chứa nao_pro + mon)"""
import argparse, copy, gzip, json, os, random, struct, sys, time as _time
from collections import Counter, defaultdict
D = os.path.dirname(os.path.abspath(__file__)); GOC = os.path.join(D, "..", ".."); NP = os.path.join(os.environ["NAO_CU"], "nao_pro") if os.environ.get("NAO_CU") else os.path.join(D, "..")
sys.path[:0] = [NP, os.path.join(NP, "..", "nao") if os.path.isdir(os.path.join(NP, "..", "nao")) else os.path.join(GOC, "nao")]
import nao_pro as np_, vong_noi, vong_pro
from doc import NguonPhatLai
from duong import BEN, VEC, cs, o_, o_cua, o_phu, tam_px
from giu_phim import DieuKhien
from kieu import SoDo
from nguy import trung_nhieu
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
    def __init__(self): self.dinh = None; self.het_duong = []; self.noi = 0; self.su = []; self.bong = []; self.vet = []; self.don = []; self.no = []; self.trung = 0; self.phu_moi = [0, 0]; self.goc = [0, 0]; self.sat = []; self.phu_t = []; self.goc_som = [0, 0]; self.goc_cum = [0, 0]      # trung = lượt máy (không khiên / nhốt) đứng trong tia bom MÌNH lúc nổ; phu_moi = [quả nối phủ ô mới có máy, quả nối]; goc = [gốc múa được nối, gốc múa đã nổ]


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
        self.minh = {b[0] for s in self.S for b in s["bong"] if b[6]}; self.v = None; self.k = 0; self.sk = []; self._moi()

    def _moi(self):
        sk = self.sk; tsp = vong_pro.doc_tsp(); self.v = vong_pro.VongPro(Phim(), None, "cảnh", lambda ten, **k: sk.append((ten, k)), xem=True, tsp=tsp); self.k = 0

    def toi_luc(self, gio):
        """nạp quá khứ tới giây `gio` (chỉ bàn, tầm bóng, chỉ số; không chạy não cho nhanh)"""
        v = self.v; nao = v.nao
        while self.k < len(self.S) and (self.S[self.k]["gio"] < gio or self.S[self.k]["gio"] > 179 and self.k < 50):
            s = self.S[self.k]; self.k += 1; tho = (s.get("tho") or {}).get("bong") or (); bst = {i: z["bst"] for i, z in (s.get("bong_them") or {}).items()}
            s2, _ = v._mot_kieu(s, self.kb, None) if hasattr(v, "_mot_kieu") else (s, None)
            from doc import mau_tu_s
            v.stt += 1; m = mau_tu_s(s2, v.stt, self.kb, bst=bst); sks = v.ban.cap_nhat(m); v.tam.cap_nhat(v.ban, sks)
            if any(x.loai == "tran_moi" for x in sks): nao.xoa()
            if v.ban.trong_tran and v.ban.minh is not None:
                nao.tt.cap_nhat(s2, v.ban, sks, v.tam); nao.ban, nao.tam, nao.now, nao.s_tho = v.ban, v.tam, s2["t"], s2
                nao._dich()
        return self.k < len(self.S)

    def chay(self, gio, dai=2.5, them=None, phim_tre=1, hat=0, vet=False, tat_mon=True):
        """chạy từ giây `gio`. them = {id: lệch}: bóng MÁY đó hiện sớm (-) / muộn (+) chừng này giây"""
        if self.k and self.S[self.k - 1]["gio"] > gio: self._moi()
        if not self.toi_luc(gio): return None
        random.seed(int(gio * 1000) * 100 + hat); kq = Kq(); s0 = self.S[self.k - 1]; me = next(n for n in s0["nguoi"] if n["minh"])
        if me["nhot"] or me["guc"] or me["khien"] or me["bat_tu"] or s0["xong"]: return None
        sk = []; dk = Phim(); t = s0["t"]; goc = self.v; v = vong_pro.VongPro(dk, None, "cảnh", lambda ten, **k: sk.append((t, ten, k)), xem=False, tsp=vong_pro.doc_tsp())      # não MỚI + chép trí nhớ bàn (deepcopy cả vòng thì hàm nối sẵn vẫn trỏ về bản gốc)
        v.ban, v.tam, v.stt = copy.deepcopy(goc.ban), copy.deepcopy(goc.tam), goc.stt; n2 = v.nao; n2.dich_tt = copy.deepcopy(goc.nao.dich_tt); n2.pha, n2.muon = "danh", 0.0
        for a_, b_ in goc.nao.tt.__dict__.items():
            if a_ not in ("ts", "tsp", "so"): n2.tt.__dict__[a_] = copy.deepcopy(b_)
        hn = s0.get("huong_nhan"); hn = tuple(hn) if hn else None; dk.giu = dk.phim = next((h for h, a in enumerate(VEC) if a == hn), None); x, y = me["x"], me["y"]; t0 = t; them = them or {}
        bong = {b[0]: [b[0], cs((b[1], b[2])), self.hien[b[0]], self.pw[b[0]] or 8, b[6], b] for b in s0["bong"]}; dem = 0; tia = {}                       # tia[ô] = [(từ, tới)]
        tia0 = {cs((z[0], z[1])) for z in s0["tia"]}; hang = []; ph = [dk.giu] * phim_tre; k = self.k; kmy = self.kb.get(self.toi, "M"); het = t0 + dai; cho_no = {}; hd_cu = False; loai = {}; chay_cu = {}; bst_m = max((z["bst"] for i, z in (s0.get("bong_them") or {}).items() if i in self.minh and z.get("bst")), default=0)
        if trung_nhieu(x, y, [o_(j) for j in tia0], SO): return None            # cảnh bắt đầu ngay trong tia: không tính
        while t < het and k < len(self.S) - 2:
            dt = NHIP; t += dt                                              # nhịp đều 8,3 ms, bàn lấy mẫu ghi gần nhất (bản ghi có lúc đứt 60-90 ms)
            while k < len(self.S) - 1 and self.S[k + 1]["t"] <= t: k += 1
            r = {**self.S[k], "gio": self.S[k]["gio"] + t - self.S[k]["t"], "t": t}; 
            if r["xong"] or r["man"] != 4: break
            luoi = r["luoi"]; me_r = next(n for n in r["nguoi"] if n["minh"])
            # ---- mình đi
            h = ph.pop(0) if phim_tre else dk.giu; ph.append(dk.giu) if phim_tre else None; o = o_cua(x, y); cx, cy = tam_px(o); v_ = 33.3 * max(me["toc"], 1) * 0.97
            if h is not None:
                a, b_ = VEC[h]; q = v_ * dt; e = (x - cx) * a + (y - cy) * b_; j = next((j for g, j in BEN[o] if g == h), None)
                if j is None or luoi[j] != "0" or any(z[1] == j for z in bong.values()): q = min(q, max(0.0, -e))
                x += a * q; y += b_ * q; o = o_cua(x, y)
            # ---- bóng mới
            for b in r["bong"]:
                if b[0] not in bong and b[0] not in self.minh and b[0] not in cho_no and self.hien[b[0]] > t0 and t >= self.hien[b[0]] + them.get(b[0], 0): bong[b[0]] = [b[0], cs((b[1], b[2])), t, self.pw[b[0]] or 8, "", b]; kq.su.append((r["gio"], "máy thả", b[0], (b[1], b[2])))
            for i, lech in them.items():
                if lech < 0 and i not in bong and i not in cho_no and self.hien[i] > t >= self.hien[i] + lech:
                    q = next(b for s in self.S[k:] for b in s["bong"] if b[0] == i); bong[i] = [i, cs((q[1], q[2])), t, self.pw[i] or 8, "", q]; kq.su.append((r["gio"], "máy thả", i, (q[1], q[2])))
            for z in [z for z in hang if z[0] <= t]:
                hang.remove(z)
                if not any(w[1] == z[1] for w in bong.values()) and luoi[z[1]] == "0": dem += 1; bst_m += 1; self._cham_hien(kq, z[1], bong, chay_cu, r, luoi, me["suc"], z[2], 10 ** 6 + dem, loai); bong[10 ** 6 + dem] = [10 ** 6 + dem, z[1], t, me["suc"], kmy, None]; kq.bong.append((r["gio"], o_(z[1])))
            # ---- nổ
            cum = []; no = [i for i, z in bong.items() if t - z[2] >= NO and not (z[5] and z[5][0] in self.minh and False)]; da = set()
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
            if trung_nhieu(x, y, [o_(j) for j in chay], SO) and kq.dinh is None: kq.dinh = (round(r["gio"], 3), o_(o), (round(x - tam_px(o)[0]), round(y - tam_px(o)[1])), v.q and (v.q.viec, v.q.ly_do)); kq.su.append((r["gio"], "DÍNH", kq.dinh))
            if kq.dinh: break
            # ---- mẫu đưa cho não
            m2 = {**me_r, "x": x, "y": y, "x2": x, "y2": y, "nhot": 0, "khien": 0, "khien_ms": 0, "bat_tu": 0, "guc": 0, "song": 1, "toc": me["toc"], "suc": me["suc"], "bong": me["bong"], "di": int(dk.giu is not None)}
            s = {**r, "nguoi": [m2 if n["minh"] else n for n in r["nguoi"]], "bong": [(z[0], *o_(z[1]), 0, 0, z[3] if z[4] or (z[5] and z[5][5]) else 0, z[4]) for z in bong.values()], "tia": [(*o_(j), min(c - 0.12, 0.64) if c > 0.12 else 0.0, 1, 0) for j, c in chay.items()], "tho": None, "phi_tieu": (), "huong_nhan": VEC[dk.giu] if dk.giu is not None else (0, 0)}
            if tat_mon: s["tui"] = {}
            s["tho"] = {"bong": [self._tho(z, r, bst_m) for z in bong.values()], "bay": [bytes.fromhex(h_) for h_ in r.get("tho_bay") or ()], "nguoi": ()}; dk.sp = 0; dk.ms = []; DH.n = 0
            v.xu_ly(s, self.kb, () if tat_mon else ("spring",) * 0); hd = bool(v.q and v.q.viec == "cuu_nguy")
            if hd and not hd_cu: kq.het_duong.append(round(r["gio"], 3)); kq.su.append((r["gio"], "hết đường", o_(o)))
            hd_cu = hd
            if vet: kq.vet.append((round(r["gio"], 3), o_(o), round(x - tam_px(o)[0]), round(y - tam_px(o)[1]), v.q and v.q.viec, v.q and v.q.dich >= 0 and o_(v.q.dich), v.q and v.q.huong, v.q and v.q.bac, round(min(v.q.du, 9), 2)))
            if dk.sp: hang.append((t + TRE_HIEN, o, next((b_["kieu"] for a_, b_ in ((y_[1], y_[2]) for y_ in reversed(sk[-6:])) if a_ == "pro_don"), "?"))); kq.su.append((r["gio"], "mình thả", o_(o)))
        kq.sk = sk; kq.x, kq.y = x, y; kq.don = [(ten, k) for _, ten, k in sk if ten in ("pro_don", "pro_vong_tha")]; return kq

    def _cham_hien(self, kq, i, bong, chay, r, luoi, suc, kieu, id_, loai):
        """quả của mình vừa HIỆN: nếu là quả nối thì có máy đứng trong phần nó phủ thêm không (thước dem_phu.py)"""
        loai[id_] = kieu
        if not kieu.startswith("vong"): return
        cu = set(chay)
        for z in bong.values(): cu |= set(o_phu(luoi, z[1], min(z[3], 14))[0])
        moi = set(o_phu(luoi, i, min(suc, 14))[0]) - cu; kq.phu_moi[1] += 1; tr = any(o_cua(n["x2"], n["y2"]) in moi for n in r["nguoi"] if not (n["minh"] or n["nhot"] or n["khien"] or n["bat_tu"] or n["guc"])); kq.phu_moi[0] += tr
        if tr: kq.phu_t.append(round(r["gio"], 2))

    def _tho(self, z, r, bst):
        e = bytearray(0x90); b = (r.get("bong_them") or {}).get(z[0]) or next((s["bong_them"].get(z[0]) for s in self.S[self.k:self.k + 400:40] if z[0] in (s.get("bong_them") or {})), None); struct.pack_into("<i", e, 0x88, b["bst"] if b else 0); return bytes(e)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("tran", nargs="+"); ap.add_argument("--buoc", type=float, default=2.0); ap.add_argument("--dai", type=float, default=2.5); ap.add_argument("--in", dest="ke", action="store_true"); a = ap.parse_args(); T = Counter(); LY = Counter()
    for f in a.tran:
        import glob; c = Canh(sorted(glob.glob(os.path.join(GOC, "do_dac", "ban_ghi", f"2026*_{f}_pro.jsonl.gz")))[0]); g = 20.0
        while g < 176:
            r = c.chay(g, a.dai)
            if r:
                T["canh"] += 1; T["dinh"] += r.dinh is not None; T["het_duong"] += bool(r.het_duong); T["qua"] += len(r.bong); T["noi"] += r.phu_moi[1]; T["noi_phu_moi"] += r.phu_moi[0]; T["trung"] += r.trung; T["goc_mua"] += r.goc[1]; T["goc_noi"] += r.goc[0]; T["mon_rut"] += sum(b == "pro_rut_chac" for _, b, _ in r.sk); T["goc_som"] += r.goc_som[1]; T["goc_som_noi"] += r.goc_som[0]; T["cum"] += r.goc_cum[1]; T["cum_noi"] += r.goc_cum[0]; T["sat_n"] += len(r.sat); T["sat_ok"] += sum(q <= 0.35 for q in r.sat); T["vong_bo"] += sum(b == "pro_vong" and k.get("tha", 0) == 0 for _, b, k in r.sk); T["het_dong_qua"] += sum(b == "pro_vong" and k.get("bac") == "cua_khong_cho_qua_ke" for _, b, k in r.sk); LY.update(f'{k["vi"]}:{k.get("bac", "")}:{k.get("tha", 0)}' for _, b, k in r.sk if b == "pro_vong")
                if r.dinh: print(f, "cảnh từ giây", g, "DÍNH", r.dinh, "| su", [(round(z[0], 2), *z[1:3]) for z in r.su][-8:], flush=True)
                elif r.het_duong and a.ke: print(f, "cảnh từ giây", g, "hết đường", r.het_duong, flush=True)
            g += a.buoc
        print(f, dict(T), flush=True)
    print("LY_DO_VONG", dict(LY.most_common(14)), flush=True)
