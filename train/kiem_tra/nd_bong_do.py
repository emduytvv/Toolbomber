"""nd_bong_do.py: phần ĐO của nd_bong_kho.py (gọi: `nd_bong_kho.py do ...`). Không đọc ảnh: chỉ cache (nd_bong_kho trich) + quyet_dinh.txt + lenh.jsonl.

"Sự thật" dựng từ HAI màn cùng trận (bluee + hlm36 nhìn cùng một bàn; đề 16/12: giải pháp chỉ được dùng 1 màn, nhưng ĐO thì dùng cả hai):
  1. Đợt bóng (ô, t đầu, t cuối): gộp mọi lần thấy bóng ở ô đó của cả hai màn; cách > TACH_S hoặc ô có nước mới giữa chừng thì tách.
  2. Giờ nổ T: lần đầu ô (hoặc ô kề, kém chắc) có NƯỚC MỚI trong [t cuối − 0,3, t cuối + 0,9] ở màn nào cũng được.
     Có T = bóng thật. Không T: < 4,5 s = "bóng ma" (báo nhầm), >= 4,5 s = "đứng yên" (đồ rơi / vật trang trí bị nhận là bóng).
  3. Giờ bóng hiện thật t_hien: bóng mình (Space trong lenh.jsonl, ô thân ±1, T − bấm trong 2,7–4,2 s) = bấm + DAT_TRE; còn lại
     T − SONG_S (đời bóng thấy được, đo lại từ bóng mình: in ra). Nổ dây chuyền (có vụ nổ khác cùng hàng / cột <= 8 ô ngay trước, T − t đầu < 2,5 s)
     thì không biết t_hien: không tính "muộn".
  4. Mỗi màn × mỗi bóng thật: thấy muộn (lần thấy đầu − t_hien), sót hẳn, độ phủ (tỉ lệ khung thấy trong [t_hien + 0,35, T − 0,15]),
     số lần chớp tắt (khoảng mất >= 1 khung sau khi đã thấy), nguyên nhân từng khung mất (bị thân mình / nick kia / máy che, trong nước,
     lego, mép trên hàng 0–1, vùng tàu, khác).
  5. Vụ nổ không có bóng nào trước (cụm nước mới không giải thích được bằng bóng thật): cả hai màn sót.
  6. Tia: mỗi bóng thật, độ dài 4 nhánh nước thấy được trên từng màn trong [T, T + 0,6] (lấy lớn nhất), so hai màn: lệch = một màn ngắn hơn.
     Nước một màn có mà màn kia không (khung gần nhất ±0,12 s, ô ổn định 2 khung) = nước lệch màn (che / thừa).
Nguồn được chấm: mặc định bóng trong cache = nhận diện HIỆN TẠI chạy lại trên ảnh, chỉ khung .png (JPG nén làm đổi màu: `--ca_jpg` tính cả);
`--qd` = bóng thô LÚC CHẠY THẬT ghi trong quyet_dinh (~12 khung/s, bản nhận diện của trận đó). Sự thật luôn dựng từ quyet_dinh + nguồn được chấm.
Khung ảnh bỏ sót bóng còn ghi `matdt:<tiêu chí trượt>` (ly_do_dt) để biết sửa chỗ nào."""
import os, sys, json, gzip, glob, re, bisect
from collections import defaultdict, Counter
K = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(K))
from chung.hang_so import GHI, DU_LIEU, COT, HANG
import nd_bong_kho as kho

TACH_S = 0.8      # hai lần thấy cùng ô cách hơn chừng này = 2 đợt (đợt > 3,7 s thì tách ở khoảng hở có nước mới: `tach`)
SONG_S = 2.9      # đời bóng thấy được (hiện -> nổ): CO_CHE hiện ~0,4 s, nổ ~3,3 s sau bấm; in lại số đo từ bóng mình
DAT_TRE = 0.4
NGUYEN = ("than_minh", "nick_kia", "mu", "may", "nuoc", "la_bong", "lego", "mep", "tau", "jpg", "khac")


def doc_lenh(d):
    """(wall0, [(giờ bấm Space, ô, p)], giờ hết: khung ngoai_tran đầu − 6 s = lúc bảng kết quả hiện ("Tự về phòng chờ sau 5 giây"))"""
    f = os.path.join(d, "lenh.jsonl"); wall0 = None; bam = []; het = None
    if not os.path.exists(f): return wall0, bam, het
    for ln in open(f, errors="replace"):
        try: j = json.loads(ln)
        except Exception: continue
        if j.get("loai") == "dau": wall0 = j.get("wall0")
        elif j.get("loai") == "ngoai_tran" and het is None and j.get("t", 0) > 10: het = float(j["t"]) - 6.0
        elif j.get("loai") == "khung":
            for k in j.get("ky") or []:
                if k[1] == 49 and k[2] == 1: bam.append((float(k[0]), tuple(j.get("o") or ()), tuple(j.get("p") or ())))
    return wall0, bam, het


class Man:
    """một màn (một nick) của một trận"""
    def __init__(self, d, cache_dir, nguon, chi_png):
        self.d = d; self.ten = os.path.basename(d); self.nick = "bluee" if "_bluee" in self.ten else "hlm36"
        self.wall0, self.bam, het = doc_lenh(d)
        qd = kho.doc_qd(d)
        if het is not None: qd = {t: v for t, v in qd.items() if t < het}
        self.qt = sorted(qd); self.q = [qd[t] for t in self.qt]
        f = os.path.join(cache_dir, self.ten + ".json.gz")
        self.co_cache = os.path.exists(f)
        kh = json.load(gzip.open(f, "rt"))["khung"] if self.co_cache else []
        if het is not None: kh = [k for k in kh if k["t"] < het]   # bỏ bảng kết quả cuối trận (hàng chọn xanh bị nhận là bóng / nước)
        self.at = [k["t"] for k in kh]; self.a = kh
        self.anh_w = [set(map(tuple, k["w"])) for k in kh]
        self.lego = set()
        for k in kh:
            for o in k["l"]: self.lego.add((tuple(o), round(k["t"], 1)))
        # dòng thời gian bóng (t, tập ô)
        self.qs = [set(map(tuple, j.get("bong") or [])) for j in self.q]
        self.nguon = nguon
        if nguon == "qd": self.bt = list(self.qt); self.bs = list(self.qs); self.bo = [None] * len(self.bt)
        else:
            ds = [(k["t"], set(map(tuple, k["b"])), k["o"]) for k in kh if not chi_png or k["f"] == "p"]
            self.bt = [t for t, _, _ in ds]; self.bs = [s for _, s, _ in ds]; self.bo = [o for _, _, o in ds]
        self.png = {k["t"]: k["f"] == "p" for k in kh}
        self.lech = 0.0   # cộng vào t để ra giờ chung

    def q_gan(self, t):
        i = bisect.bisect_left(self.qt, t)
        c = [j for j in (i - 1, i) if 0 <= j < len(self.qt)]
        if not c: return None
        j = min(c, key=lambda j: abs(self.qt[j] - t))
        return self.q[j] if abs(self.qt[j] - t) < 0.3 else None

    def a_gan(self, t, toi_da=0.12):
        i = bisect.bisect_left(self.at, t)
        c = [j for j in (i - 1, i) if 0 <= j < len(self.at)]
        if not c: return None
        j = min(c, key=lambda j: abs(self.at[j] - t))
        return j if abs(self.at[j] - t) <= toi_da else None

    def toi(self, t):
        q = self.q_gan(t)
        return tuple(q["toi"]) if q and q.get("toi") else None

    def may(self, t):
        q = self.q_gan(t)
        dh = q.get("dh") if q else None
        if not dh: return []
        if isinstance(dh[0], (int, float)): dh = [dh]
        return [tuple(x) for x in dh]


def che(o, nguoi, rong=0.9):
    """ô o có bị người (chân x, y số thực) che: người đứng cùng ô hoặc ô dưới (hình vẽ cao ~1,6 ô)"""
    cx, cy = o[0] + 0.5, o[1] + 0.5
    return any(abs(x - cx) < rong and -0.7 < y - cy < 1.8 for x, y in nguoi)


def nguyen_nhan(o, t, m, kia, lego, mau_jpg=False, xet_nuoc=True):
    """vì sao màn m không thấy (bóng / nước) ở ô o lúc t (giờ của m). xet_nuoc=False khi xét chính NƯỚC (tia): thay bằng "la_bong" (ô bị nhận là bóng)"""
    p = m.toi(t)
    if p and che(o, [p]): return "than_minh"
    pk = kia.toi(t + m.lech - kia.lech) if kia else None
    if pk and che(o, [pk]): return "nick_kia"
    j = m.a_gan(t, 0.2)
    if j is not None and che(o, [tuple(q) for q in m.a[j]["mu"]]): return "mu"
    if che(o, [(c + 0.5, r + 0.5) for c, r in m.may(t)], 1.0): return "may"
    if not xet_nuoc:
        if j is not None and list(o) in m.a[j]["b"]: return "la_bong"
    elif j is not None:
        w = m.anh_w[j]
        if o in w or any((o[0] + dc, o[1] + dr) in w for dc, dr in ((1, 0), (-1, 0), (0, 1), (0, -1))): return "nuoc"
    if lego: return "lego"
    if o[1] <= 1: return "mep"
    if 3 <= o[1] <= 6 and 5 <= o[0] <= 9: return "tau"
    if mau_jpg: return "jpg"
    return "khac"


def ly_do_dt(o, dt):
    """khung ảnh bỏ sót bóng ở ô o: tiêu chí nào của bong_va_nuoc trượt (theo đặc trưng thô trong cache)"""
    if dt is None: return "-"
    x = next((v for v in dt if v[0] == o[0] and v[1] == o[1]), None)
    if x is None: return "khong_diem"        # < 40 điểm xanh và < 100 điểm lego: bị che hết / không có gì
    _, _, n, r, tr, e5, e3, ln, lq = x
    if ln >= 300: return "lego_yeu"         # có khối lego nhưng < LEGO_N hoặc góc < LEGO_Q
    if n < 150: return "it_diem"
    if r > 114: return "R_cao"
    if tr > 6: return "trang"
    if not (e5 >= 20 or (e3 >= 70 and n < 330) or (e3 >= 36 and n < 200)): return "e5"
    return "loc_khac"                        # qua hết tiêu chí ô: bị bỏ vì nằm trong dãy tia (khong_bong) / xoá cánh quanh mình


def nuoc_moi(m):
    """[(t chung, ô)] ô có nước mới (khung trước không có, và không có nước ở ô đó trong 0,4 s trước)"""
    out = []; cuoi = {}
    for i, t in enumerate(m.at):
        tc = t + m.lech
        for o in m.anh_w[i]:
            if o not in cuoi or tc - cuoi[o] > 0.4: out.append((tc, o))
            cuoi[o] = tc
    return out


def lay_mau(ds_man, that, nm_o, mau, khung=None):
    """mẫu từng (khung ảnh png, ô có đặc trưng) để thử luật nhận bóng offline: nhãn 1 = bóng thật đang sống (sự thật), 0 = chắc không bóng
    (không có bóng thật ở ô ±0,5 s, không có nước mới ở ô trong 3,4 s sau = không phải bóng bị sót cả hai màn), -1 = không chắc (bỏ).
    khung (list): thêm nhãn CẢ KHUNG cho khung "đáng chú ý" (để dựng bộ chuẩn nd_bong.py): bong (thật, có điểm xanh), bong_an (thật, che kín),
    mo (không chắc), the: {ô: thẻ ca khó}"""
    song = defaultdict(list)
    for b in that:
        a0 = b["t_hien"] if b["t_hien"] is not None else b["t1"]
        song[b["o"]].append((a0, b["T"], b["lego"]))
    for k, m in enumerate(ds_man):
        if m.nguon == "qd": continue
        kia = ds_man[1 - k] if len(ds_man) == 2 else None
        het = m.at[-1] - 4.0 if m.at else 0   # 4 s cuối: bảng kết quả / bóng không kịp nổ -> không có sự thật
        for i, kh in enumerate(m.a):
            if kh["f"] != "p" or kh["t"] > het: continue
            t = kh["t"] + m.lech; b = set(map(tuple, kh["b"])); w = set(map(tuple, kh["w"]))
            co_dt = {(x[0], x[1]): x for x in kh["o"]}
            bong, an, mo, the = [], [], [], {}
            if khung is not None:
                for o, ls in song.items():
                    for a0, T, lg in ls:
                        if a0 + 0.2 <= t <= T - 0.1: (bong if o in co_dt else an).append(o); break
                        if a0 - 0.5 <= t <= T + 0.5: mo.append(o)
            for x in kh["o"]:
                o = (x[0], x[1]); nhan = 0; lego = False
                for a0, T, lg in song.get(o, ()):
                    if a0 + 0.2 <= t <= T - 0.1: nhan = 1; lego = lg; break
                    if a0 - 0.5 <= t <= T + 0.5: nhan = -1
                if nhan == 0 and any(t + 0.15 < tt < t + 3.4 for tt in nm_o.get(o, ())): nhan = -1   # nước mới SẮP tới ở ô = có thể bóng bị sót cả hai màn
                if nhan == -1:
                    if khung is not None and o not in mo and o not in bong: mo.append(o)
                    continue
                g = nguyen_nhan(o, kh["t"], m, kia, lego)
                mau.append((m.ten, kh["t"], o[0], o[1], *x[2:], int(o in b), int(o in w), nhan, g))
                if khung is not None:
                    if nhan == 1 and o not in b: the[o] = "sot:" + ly_do_dt(o, kh["o"]) + ":" + g
                    elif nhan == 1 and x[7] >= 300: the[o] = "lego"
                    elif nhan == 1 and o[1] <= 1: the[o] = "mep"
                    elif nhan == 1 and g == "nuoc": the[o] = "gan_nuoc"
                    elif nhan == 1 and g in ("than_minh", "nick_kia", "may", "tau"): the[o] = "che_thay:" + g
                    elif nhan == 0 and o in b: the[o] = "thua"
                    elif nhan == 0 and x[2] >= 100 and o not in w: the[o] = "khong_do_vat"
            if khung is not None and the:
                khung.append({"d": m.ten, "t": kh["t"], "bong": sorted(bong), "bong_an": sorted(an), "mo": sorted(set(mo) - set(bong)),
                              "the": {f"{o[0]},{o[1]}": v for o, v in the.items()}})


def do_tran(ds_man, ghi_ca=None, mau=None, khung=None):
    """ds_man: 1–2 Man cùng trận. Trả dict đếm."""
    kq = defaultdict(Counter); ca = defaultdict(list)
    ref = ds_man[0].wall0
    for m in ds_man: m.lech = (m.wall0 - ref) if (m.wall0 and ref) else 0.0
    # 1. đợt bóng (gộp hai màn)
    thay = defaultdict(list)   # ô -> [(t chung, màn)]
    for k, m in enumerate(ds_man):   # sự thật dựng từ bóng LÚC CHẠY (quyet_dinh) + bóng của nguồn đang chấm, cả hai màn
        for t, s in zip(m.bt, m.bs):
            for o in s: thay[o].append((t + m.lech, k, 1))
        if m.nguon != "qd":
            for t, s in zip(m.qt, m.qs):
                for o in s: thay[o].append((t + m.lech, k, 0))
    nm = []
    for m in ds_man: nm += nuoc_moi(m)
    nm.sort()
    nm_o = defaultdict(list)
    for t, o in nm: nm_o[o].append(t)
    dot = []
    def tach(o, ls):
        """đợt dài quá đời bóng (> 3,7 s) = 2 quả liền nhau cùng ô: tách ở khoảng hở lớn nhất có nước mới"""
        if ls[-1][0] - ls[0][0] <= 3.7 or len(ls) < 4: return [ls]
        best = None
        for i in range(1, len(ls)):
            g = ls[i][0] - ls[i - 1][0]
            if g >= 0.3 and any(ls[i - 1][0] < t < ls[i][0] for t in nm_o[o]) and (best is None or g > best[0]): best = (g, i)
        if best is None: return [ls]
        return tach(o, ls[:best[1]]) + tach(o, ls[best[1]:])
    for o, ls in thay.items():
        ls.sort(); cur = [ls[0]]
        for x in ls[1:]:
            if x[0] - cur[-1][0] > TACH_S: dot += [(o, y) for y in tach(o, cur)]; cur = [x]
            else: cur.append(x)
        dot += [(o, y) for y in tach(o, cur)]
    # 2. giờ nổ
    bong = []
    for o, ls in dot:
        t1, t2 = ls[0][0], ls[-1][0]
        T = next((t for t in nm_o[o] if t2 - 0.25 <= t <= t2 + 0.9), None); ke = False
        if T is None:
            for dc, dr in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                T2 = next((t for t in nm_o[(o[0] + dc, o[1] + dr)] if t2 - 0.25 <= t <= t2 + 0.9), None)
                if T2 is not None and (T is None or T2 < T): T = T2; ke = True
        man = {k for _, k, src in ls if src}
        b = {"o": o, "t1": t1, "t2": t2, "T": T, "ke": ke, "man": man, "n": len({(k, round(t, 2)) for t, k, _ in ls}),   # khung KHÁC NHAU (16/12 tối: quyet_dinh + ảnh cùng khung từng bị đếm 2 lần -> bọt nhốt 2 khung lọt "thấy >= 3 lần")
             "lego": any((o, round(t - ds_man[k].lech, 1)) in ds_man[k].lego for t, k, _ in ls)}
        bong.append(b)
    for b in bong:   # vật ĐỨNG YÊN (đồ rơi: bóng có mắt, bình...; R TB 125–141) bị nước quét: không phải bóng
        if b["T"] is None: continue
        tong_k = vat = 0
        for m in ds_man:
            for i in range(bisect.bisect_left(m.at, b["t1"] - m.lech - 4.0), bisect.bisect_left(m.at, b["t1"] - m.lech - 0.8)):
                tong_k += 1
                x = next((v for v in m.a[i]["o"] if v[0] == b["o"][0] and v[1] == b["o"][1]), None)
                if x is not None and x[2] >= 100 and x[3] > 114 and b["o"] not in m.anh_w[i]: vat += 1
        if tong_k >= 4 and vat >= 0.6 * tong_k: b["T"] = None; b["vat"] = True
    that = [b for b in bong if b["T"] is not None]
    # vụ nổ trùng ô thật (đợt tách do chớp) -> gộp: cùng ô, cùng T
    gop = {}
    for b in that:
        key = (b["o"], round(b["T"], 2))
        if key in gop:
            g = gop[key]; g["t1"] = min(g["t1"], b["t1"]); g["t2"] = max(g["t2"], b["t2"]); g["man"] |= b["man"]; g["n"] += b["n"]; g["lego"] |= b["lego"]
        else: gop[key] = dict(b)
    that = sorted(gop.values(), key=lambda b: b["T"])
    gia = [b for b in bong if b["T"] is None]
    # 3. giờ hiện thật
    bam_all = []
    for k, m in enumerate(ds_man):
        for tb, o, p in m.bam: bam_all.append((tb + m.lech, o, k))
    for b in that:
        b["t_hien"] = None; b["minh"] = None; b["chuoi"] = False
        for tb, o, k in bam_all:
            if o and abs(o[0] - b["o"][0]) + abs(o[1] - b["o"][1]) <= 1 and 2.7 <= b["T"] - tb <= 4.2:
                b["t_hien"] = tb + DAT_TRE; b["minh"] = k; b["bam"] = tb; break
        truoc = [x for x in that if x is not b and b["T"] - 0.3 <= x["T"] <= b["T"] + 0.02 and
                 (x["o"][0] == b["o"][0] and abs(x["o"][1] - b["o"][1]) <= 8 or x["o"][1] == b["o"][1] and abs(x["o"][0] - b["o"][0]) <= 8)]
        if b["t_hien"] is None:
            if truoc and b["T"] - b["t1"] < 2.5: b["chuoi"] = True
            else: b["t_hien"] = b["T"] - SONG_S
        if b["minh"] is not None: kq["dong_ho"]["bam_no"] += 0; ca["bam_no"].append(round(b["T"] - b["bam"], 2))
        if b["t_hien"] is not None and b["minh"] is None: ca["song_thay"].append(round(b["T"] - b["t1"], 2))
    # 3b. lọc sự thật không chắc (Codex chấm 24 ca "sót hẳn" 16/12: 15 báo nhầm = ô KỀ bóng thật / bọt nhốt / mảnh tia, thấy 1–2 khung rồi tia quét qua):
    # phải là bóng mình (Space) hoặc thấy >= 3 lần trải >= 0,25 s; hai đợt ô kề cùng giờ nổ (±0,3 s) chỉ giữ đợt thấy nhiều hơn (đợt kia = lệch ô)
    chac = []
    for b in that:
        if b["minh"] is None and not (b["n"] >= 3 and b["t2"] - b["t1"] >= 0.25): kq["chung"]["khong_chac"] += 1; gia.append(dict(b, T=None)); continue
        chac.append(b)
    bo = set()
    for i, b in enumerate(chac):
        for j, x in enumerate(chac):
            if i < j and abs(b["o"][0] - x["o"][0]) + abs(b["o"][1] - x["o"][1]) == 1 and abs(b["T"] - x["T"]) <= 0.3:
                yeu = j if (b["minh"] is not None or b["n"] >= x["n"]) and x["minh"] is None else i
                bo.add(yeu)
    for i in sorted(bo): kq["chung"]["lech_o_bo"] += 1; gia.append(dict(chac[i], T=None))
    that = [b for i, b in enumerate(chac) if i not in bo]
    # 4. mỗi màn
    for k, m in enumerate(ds_man):
        kia = ds_man[1 - k] if len(ds_man) == 2 else None
        ten = m.nick
        idx = defaultdict(list)
        for i, s in enumerate(m.bs):
            for o in s: idx[o].append(i)
        for b in that:
            o = b["o"]; c = kq[ten]
            c["bong"] += 1
            a0 = (b["t_hien"] if b["t_hien"] is not None else b["t1"]) - m.lech
            a1 = b["T"] - m.lech - 0.15
            fr = [i for i in range(bisect.bisect_left(m.bt, a0 + 0.35), bisect.bisect_left(m.bt, a1))]
            if not fr: c["ngan"] += 1; continue
            co = [o in m.bs[i] for i in fr]
            c["khung"] += len(co); c["khung_thay"] += sum(co)
            lan = [m.bt[i] for i in idx[o] if a0 - 0.5 <= m.bt[i] <= a1 + 0.15]
            if not lan:
                c["sot_han"] += 1
                nn = Counter(nguyen_nhan(o, m.bt[i], m, kia, b["lego"], not m.png.get(m.bt[i], True)) for i in fr)
                c["sot_han:" + nn.most_common(1)[0][0]] += 1
                c["sotdt:" + Counter(ly_do_dt(o, m.bo[i]) for i in fr).most_common(1)[0][0]] += 1
                ca[f"{ten}:sot_han:{nn.most_common(1)[0][0]}"].append((m.ten, o, round((a0 + a1) / 2, 2), round(b["T"] - m.lech, 2), "lego" if b["lego"] else ""))
                continue
            if b["t_hien"] is not None and not b["chuoi"]:
                t0m = b["t_hien"] - m.lech
                i0 = bisect.bisect_left(m.bt, t0m - 0.05)   # 16/12 tối: chấm ảnh bỏ khung .jpg -> khung đầu CÓ ẢNH sau lúc hiện mới là lúc "lẽ ra thấy" (ca_v2 muon 3/8 báo nhầm vì vậy)
                tre = lan[0] - max(t0m, m.bt[i0] if i0 < len(m.bt) else t0m)
                if b["minh"] is None and b["t1"] - b["t_hien"] > 0.5 and tre > 0.5:
                    # 16/12 tối (Codex chấm ca_v2 muon: 5/24 báo nhầm vì ô chưa có bóng lúc "lẽ ra hiện"): CẢ HAI màn đều thấy muộn và không có Space
                    # -> giờ hiện T - 2,9 không kiểm được (bóng bị máy che ở cả 2 màn, hoặc sự thật lệch ô): đếm riêng, không tính "muộn" của màn
                    c["muon_ca_hai"] += 1; ca_hai = True
                else: ca_hai = False
                if not ca_hai: c["co_gio"] += 1; ca[f"{ten}:tre"].append(round(tre, 2))
                if tre > 0.5 and not ca_hai:
                    c["muon>0.5"] += 1
                    i0 = bisect.bisect_left(m.bt, a0 + 0.1)
                    nn = Counter(nguyen_nhan(o, m.bt[i], m, kia, b["lego"]) for i in range(i0, bisect.bisect_left(m.bt, lan[0])))
                    g = nn.most_common(1)[0][0] if nn else "khac"
                    nd = Counter(ly_do_dt(o, m.bo[i]) for i in range(i0, bisect.bisect_left(m.bt, lan[0])))
                    c["muondt:" + (nd.most_common(1)[0][0] if nd else "-")] += 1
                    c["muon:" + g] += 1
                    ca[f"{ten}:muon:{g}"].append((m.ten, o, round(b["t_hien"] - m.lech + 0.3, 2), round(lan[0], 2), "lego" if b["lego"] else ""))
                if tre > 1.0 and not ca_hai: c["muon>1.0"] += 1
            # chớp tắt: sau lần thấy đầu
            sau = [(i, x) for i, x in zip(fr, co) if m.bt[i] > lan[0]]
            mat = 0; dang = False
            for i, x in sau:
                if not x:
                    g = nguyen_nhan(o, m.bt[i], m, kia, b["lego"], not m.png.get(m.bt[i], True))
                    c["mat_khung"] += 1; c["mat:" + g] += 1
                    ld = ly_do_dt(o, m.bo[i])
                    c["matdt:" + ld] += 1
                    if not dang:
                        mat += 1; ca[f"{ten}:matdt:{ld}"].append((m.ten, o, round(m.bt[i], 2), round(b["T"] - m.lech, 2), g)); ca[f"{ten}:mat:{g}"].append((m.ten, o, round(m.bt[i], 2), round(b["T"] - m.lech, 2), "lego" if b["lego"] else ""))
                    dang = True
                else: dang = False
            c["khung_sau"] += len(sau)
            if mat: c["chop"] += 1; c["chop_lan"] += mat
        # báo nhầm: đợt chỉ ở màn này, không nổ
        for b in gia:
            if k not in b["man"]: continue
            dai = b["t2"] - b["t1"]
            if b["n"] < 2 and dai < 0.05:   # 1 khung lẻ
                loai = "ma1"
            elif dai >= 4.5 or b.get("vat"): loai = "dung_yen"
            else: loai = "ma"
            # lệch ô: bóng thật kề trong cùng lúc
            if any(abs(x["o"][0] - b["o"][0]) + abs(x["o"][1] - b["o"][1]) == 1 and x["t1"] - 0.5 <= b["t1"] <= x["T"] for x in that): loai = "lech_o"
            kq[ten]["gia:" + loai] += 1
            ca[f"{ten}:gia:{loai}"].append((m.ten, b["o"], round(b["t1"] - m.lech, 2), round(dai, 2), b["n"]))   # (thư mục, ô, giây, dài, số lần thấy)
    # 5. vụ nổ không bóng: nước mới chưa giải thích
    for b in that:
        b["giai"] = True
    giai = []
    for b in that:
        giai.append((b["T"], b["o"]))
    con = []
    for t, o in nm:
        ok = any(-0.25 <= t - T <= 0.7 and (o[0] == bo[0] or o[1] == bo[1]) and abs(o[0] - bo[0]) + abs(o[1] - bo[1]) <= 12 for T, bo in giai)
        if not ok: con.append((t, o))
    cum = []
    for t, o in con:
        for g in cum:
            if t - g["t"] <= 0.5 and any(abs(o[0] - q[0]) + abs(o[1] - q[1]) <= 1 or (o[0] == q[0] or o[1] == q[1]) and abs(o[0] - q[0]) + abs(o[1] - q[1]) <= 3 for q in g["o"]):
                g["o"].add(o); break
        else: cum.append({"t": t, "o": {o}})
    for g in cum:
        if len(g["o"]) >= 3:
            kq["chung"]["no_khong_bong"] += 1
            tam = max(g["o"], key=lambda q: sum(1 for x in g["o"] if x[0] == q[0]) + sum(1 for x in g["o"] if x[1] == q[1]))
            ca["no_khong_bong"].append((ds_man[0].ten, tam, round(g["t"] - ds_man[0].lech, 2), sorted(g["o"])))
        else: kq["chung"]["nuoc_le"] += 1
    kq["chung"]["bong_that"] += len(that); kq["chung"]["chuoi"] += sum(b["chuoi"] for b in that)
    kq["chung"]["bong_minh"] += sum(b["minh"] is not None for b in that)
    # 6. tia: nhánh từng màn. 16/12 tối (Codex chấm ca_v2 tia_ngan: 17/24 báo nhầm): chỉ xét khung [T - 0,05, T + 0,45] (trước: + 0,6 gồm cả tia vụ sau / mảnh
    # cũ), màn dài phải thấy độ dài đó >= 2 khung, màn ngắn phải có >= 2 khung; bỏ ô đã ướt từ trước nổ (nước cũ), ô có bóng / bọt nhốt ở màn nào
    # trong [T - 0,6, T + 0,3] (nổ dây chuyền, bọt nhốt máy), ô là khối có thể chặn tia (không có nước ở màn nào trong 1 s sau).
    if len(ds_man) == 2:
        HG = ((1, 0), (-1, 0), (0, 1), (0, -1))
        def cua(m, a, b_): return range(bisect.bisect_left(m.at, a - m.lech), bisect.bisect_left(m.at, b_ - m.lech))
        def co_bong(o, a, b_):
            return any(o in m.bs[i] for m in ds_man for i in range(bisect.bisect_left(m.bt, a - m.lech), bisect.bisect_left(m.bt, b_ - m.lech)))
        def uot(o, a, b_): return any(o in m.anh_w[i] for m in ds_man for i in cua(m, a, b_))
        def bot_nguoi(o, tc):   # v3: ô có người (nick nào cũng được) đang bị NHỐT (bb > 0,3): bọt tròn bị nhận là nước / che
            for mm in ds_man:
                q = mm.q_gan(tc - mm.lech)
                if q and q.get("toi") and float(q.get("bb") or 0) > 0.3 and abs(o[0] + 0.5 - q["toi"][0]) <= 1.2 and -0.8 <= (o[1] + 0.5) - q["toi"][1] <= 1.6: return True
            return False
        for b in that:
            nh = []
            for m in ds_man:
                ds_L = []
                for i in cua(m, b["T"] - 0.05, b["T"] + 0.45):
                    w = m.anh_w[i]; L = []
                    for dc, dr in HG:
                        n = 0
                        while (b["o"][0] + dc * (n + 1), b["o"][1] + dr * (n + 1)) in w: n += 1
                        L.append(n)
                    ds_L.append(L)
                nh.append(ds_L)
            if len(nh[0]) < 2 or len(nh[1]) < 2: kq["tia"]["it_khung"] += 1; continue
            for h in range(4):
                a_, b_ = max(L[h] for L in nh[0]), max(L[h] for L in nh[1])
                kq["tia"]["nhanh"] += 1
                if a_ == b_: continue
                ngan = 0 if a_ < b_ else 1; m = ds_man[ngan]; kia = ds_man[1 - ngan]
                dc, dr = HG[h]
                o = (b["o"][0] + dc * (min(a_, b_) + 1), b["o"][1] + dr * (min(a_, b_) + 1))
                if sum(1 for L in nh[1 - ngan] if L[h] >= min(a_, b_) + 1) < 2: kq["tia"]["lech_1_khung"] += 1; continue
                # v3 (Codex chấm ca_v3 tia_ngan: tia LAN dần 0,2–0,5 s): màn ngắn thấy nước ở ô đó lúc nào đó tới T + 0,9 = chỉ lệch nhịp khung, không thiếu
                if any(o in m.anh_w[i] for i in cua(m, b["T"] - 0.05, b["T"] + 0.9)): kq["tia"]["lech_lan"] += 1; continue
                if uot(o, b["T"] - 0.7, b["T"] - 0.15): kq["tia"]["lech_nuoc_cu"] += 1; continue
                if co_bong(o, b["T"] - 0.6, b["T"] + 0.3): kq["tia"]["lech_co_bong"] += 1; continue
                if bot_nguoi(o, b["T"] + 0.1): kq["tia"]["lech_bot"] += 1; continue
                kq["tia"]["nhanh_lech"] += 1
                g = nguyen_nhan(o, b["T"] - m.lech + 0.1, m, kia, False, xet_nuoc=False)
                kq["tia"][f"ngan:{m.nick}:{g}"] += 1
                ca[f"tia_ngan:{g}"].append((m.ten, o, round(b["T"] - m.lech + 0.1, 2), b["o"], "phtd"[h], a_, b_))
        # 7. nước lệch màn từng khung. 16/12 tối (Codex chấm ca_v2 nuoc_thieu: 22/24 báo nhầm: lệch giờ 2 màn ~0,1–0,4 s quanh lúc nổ, chữ / thứ khác
        # bị nhận là nước ở màn kia, bọt nhốt người, bình Nước): màn thiếu phải KHÔNG có nước ở ô suốt ±0,35 s, nước ở màn kia phải thuộc một vụ nổ
        # thật (bóng thật cùng hàng / cột <= 12 ô, nổ trong [t - 0,7, t + 0,25]), bỏ 3 s đầu, bỏ ô có bóng / bọt nhốt.
        giai_tia = [(b["T"], b["o"]) for b in that]
        A, B = ds_man
        for i, t in enumerate(A.at):
            j = B.a_gan(t + A.lech - B.lech, 0.12)
            if j is None or i == 0 or i + 1 >= len(A.at) or t < 3.0: continue
            for m1, m2, i1, j2 in ((A, B, i, j), (B, A, j, i)):
                w1 = m1.anh_w[i1]; w2 = m2.anh_w[j2]
                for o in w1 - w2:
                    if 0 < i1 < len(m1.at) - 1 and o in m1.anh_w[i1 - 1] and o in m1.anh_w[i1 + 1] and \
                       all(o not in m2.anh_w[x] for x in (j2 - 1, j2 + 1) if 0 <= x < len(m2.at)):
                        tc = m1.at[i1] + m1.lech
                        if any(o in m2.anh_w[x] for x in cua(m2, tc - 0.35, tc + 0.6)): kq["tia"]["thieu_lech_gio"] += 1; continue   # v3: tia lan tới sau 0,2–0,4 s
                        # v3: ô phải nằm TRÊN nhánh tia của một vụ nổ thật: mọi ô giữa bóng và ô đều có nước ở màn kia (khung này)
                        def tren_nhanh(T, bo):
                            if not (-0.25 <= tc - T <= 0.7 and (o[0] == bo[0] or o[1] == bo[1]) and 0 < abs(o[0] - bo[0]) + abs(o[1] - bo[1]) <= 12): return False
                            d = abs(o[0] - bo[0]) + abs(o[1] - bo[1]); sc, sr = (o[0] - bo[0]) // d, (o[1] - bo[1]) // d
                            return all((bo[0] + sc * k, bo[1] + sr * k) in w1 for k in range(1, d))
                        if not any(tren_nhanh(T, bo) for T, bo in giai_tia): kq["tia"]["thieu_khong_no"] += 1; continue
                        if co_bong(o, tc - 0.5, tc + 0.5): kq["tia"]["thieu_co_bong"] += 1; continue
                        if bot_nguoi(o, tc): kq["tia"]["thieu_bot"] += 1; continue
                        g = nguyen_nhan(o, m2.at[j2], m2, m1, False, xet_nuoc=False)
                        kq["tia"][f"thieu:{m2.nick}:{g}"] += 1
                        ca[f"nuoc_thieu:{g}"].append((m2.ten, o, round(m2.at[j2], 2), m1.ten))
                kq["tia"]["o_nuoc"] += len(w1)
    if mau is not None: lay_mau(ds_man, that, nm_o, mau, khung)
    return kq, ca, that, gia


def cap_tran(ds):
    """nhóm thư mục theo trận (tiền tố ngày_giờ)"""
    g = defaultdict(list)
    for d in ds:
        m = re.match(r"(\d{8}_\d{6})_(bluee|hlm36)", os.path.basename(d))
        if m: g[m.group(1)].append(d)
    return g


def main(args):
    vt, co = kho.tach_tham_so(args)
    ten = co.get("--ten", "goc"); cache_dir = os.path.join(kho.CACHE, ten)
    nguon = "qd" if "--qd" in co else "anh"   # mặc định: nhận diện HIỆN TẠI trên ảnh (cache), chỉ khung .png (JPG nén đổi màu) trừ khi --ca_jpg
    ds = kho.chon_thu_muc(vt, co)
    ds = [d for d in ds if os.path.exists(os.path.join(cache_dir, os.path.basename(d) + ".json.gz"))]
    tong = defaultdict(Counter); tca = defaultdict(list); so = 0
    mau = [] if ("--mau" in co or "--khung" in co) else None
    khung = [] if "--khung" in co else None
    for g, dd in sorted(cap_tran(ds).items()):
        ms = [Man(d, cache_dir, nguon, "--ca_jpg" not in co) for d in sorted(dd, key=lambda x: "hlm36" not in x)]
        if "--hai" in co and len(ms) < 2: continue
        kq, ca, _, _ = do_tran(ms, mau=mau, khung=khung); so += 1
        for k, v in kq.items(): tong[k].update(v)
        for k, v in ca.items(): tca[k] += v
    in_bang(tong, tca, so, "-v" in co)
    if khung is not None:
        json.dump(khung, open(co["--khung"], "w")); print(f"đã ghi {len(khung)} khung có nhãn -> {co['--khung']}")
    if "--mau" in co:
        json.dump(mau, open(co["--mau"], "w")); print(f"đã ghi {len(mau)} mẫu ô -> {co['--mau']}")
    if "--json" in co:
        json.dump({"tong": {k: dict(v) for k, v in tong.items()}, "ca": tca}, open(co["--json"], "w"), ensure_ascii=False, default=list)


def pct(a, b): return f"{100 * a / b:.1f}%" if b else "-"


def tv(x):
    x = sorted(x)
    return f"trung vị {x[len(x) // 2]:.2f} (p10 {x[len(x) // 10]:.2f}, p90 {x[9 * len(x) // 10]:.2f}, n {len(x)})" if x else "-"


def in_bang(tong, ca, so, v=False):
    c = tong["chung"]
    print(f"# {so} trận · bóng thật (có nổ) {c['bong_that']} (bóng mình có Space {c['bong_minh']}, dây chuyền {c['chuoi']}; bỏ vì không chắc {c['khong_chac']}, lệch ô {c['lech_o_bo']}) · nổ không bóng {c['no_khong_bong']} · nước lẻ {c['nuoc_le']}")
    print(f"bấm -> nổ (bóng mình): {tv(ca['bam_no'])}; thấy đầu -> nổ (bóng khác): {tv(ca['song_thay'])}")
    for nick in ("hlm36", "bluee"):
        x = tong[nick]
        if not x["bong"]: continue
        print(f"\n## {nick}: {x['bong']} bóng thật")
        print(f"- sót hẳn {x['sot_han']} ({pct(x['sot_han'], x['bong'])}): " + ", ".join(f"{g} {x['sot_han:' + g]}" for g in NGUYEN if x['sot_han:' + g]))
        print(f"- thấy muộn > 0,5 s {x['muon>0.5']} / {x['co_gio']} có giờ ({pct(x['muon>0.5'], x['co_gio'])}), > 1 s {x['muon>1.0']}; trễ thấy đầu {tv(ca[nick + ':tre'])}: " +
              ", ".join(f"{g} {x['muon:' + g]}" for g in NGUYEN if x['muon:' + g]) + f" · muộn CẢ HAI màn (không tính) {x['muon_ca_hai']}")
        print(f"- độ phủ khung (trong đời bóng) {pct(x['khung_thay'], x['khung'])} · sau lần thấy đầu mất {x['mat_khung']} / {x['khung_sau']} khung ({pct(x['mat_khung'], x['khung_sau'])}); "
              f"bóng chớp tắt {x['chop']} ({pct(x['chop'], x['bong'])}), {x['chop_lan']} lần: " + ", ".join(f"{g} {x['mat:' + g]}" for g in NGUYEN if x['mat:' + g]))
        print(f"- khung mất theo tiêu chí trượt: " + ", ".join(f"{k[6:]} {n}" for k, n in sorted(x.items(), key=lambda z: -z[1]) if k.startswith("matdt:")) +
              " · thấy muộn theo tiêu chí: " + ", ".join(f"{k[7:]} {n}" for k, n in sorted(x.items(), key=lambda z: -z[1]) if k.startswith("muondt:")) +
              " · sót hẳn theo tiêu chí: " + ", ".join(f"{k[6:]} {n}" for k, n in sorted(x.items(), key=lambda z: -z[1]) if k.startswith("sotdt:")))
        print(f"- báo nhầm (đợt chỉ màn này thấy, không nổ): " + ", ".join(f"{k[4:]} {n}" for k, n in sorted(x.items()) if k.startswith("gia:")))
    t = tong["tia"]
    if t["nhanh"]:
        print(f"\n## tia: nhánh lệch giữa 2 màn {t['nhanh_lech']} / {t['nhanh']} ({pct(t['nhanh_lech'], t['nhanh'])}); ngắn hơn ở: " +
              ", ".join(f"{k[5:]} {n}" for k, n in sorted(t.items(), key=lambda z: -z[1]) if k.startswith("ngan:")))
        print(f"- bỏ (16/12 tối): tia {t['it_khung']} vụ < 2 khung, lệch 1 khung {t['lech_1_khung']}, tia lan tới sau {t['lech_lan']}, nước cũ {t['lech_nuoc_cu']}, có bóng {t['lech_co_bong']}, bọt nhốt người {t['lech_bot']}; "
              f"nước thiếu: lệch giờ / lan {t['thieu_lech_gio']}, không trên nhánh vụ nổ {t['thieu_khong_no']}, có bóng {t['thieu_co_bong']}, bọt nhốt người {t['thieu_bot']}")
        print(f"- ô nước một màn có (ổn định) mà màn kia không: " + ", ".join(f"{k[6:]} {n}" for k, n in sorted(t.items(), key=lambda z: -z[1]) if k.startswith("thieu:")) + f" / {t['o_nuoc']} ô-khung nước")
    if v:
        for k in sorted(ca):
            if k in ("bam_no", "song_thay") or k.endswith(":tre"): continue
            print(f"\n### {k} ({len(ca[k])})")
            for x in ca[k][:25]: print("  ", x)
