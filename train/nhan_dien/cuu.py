"""cuu.py: NHẬN "lần trúng tia" và AI CỨU trên ảnh ghi (chấm điểm sau trận, KHÔNG dùng trong não, không cần game).
Đợt 1A (15/12/2026), công tắc `DIEM_DOI` (xem cong_cu/cham_diem.py). Dấu hiệu: tai_lieu/thiet_ke/20261215_claude.md mục 1.2,
tai_lieu/TU_DUY_CHOI.md "Chỉ số và điểm chấm song song", câu trả lời người dùng 15/12/2026 tối:
  - vòng răng cưa hồng / xanh quanh người = KHIÊN (khiên tự động, khiên bấm tay, hoặc pet tạo khiên) -> một lần TRÚNG được cứu;
  - bọt nhốt ngắn (0,1–0,3 s) + quả cầu vàng + tim = PET cứu; bọt dài rồi bấm Kim (HUD ô 4 giảm) = KIM; bọt tới lúc mất dấu = GỤC;
  - chữ "S" (huy hiệu Superman) kèm vòng tim = hiệu ứng pet tăng chỉ số tạm thời (như Nhân sâm, tăng cả tốc độ):
    KHÔNG phải trúng / được cứu. Chỉ ghi thành sự kiện `superman` (bật lúc nào, bao lâu) để biết lúc nào chạy nhanh hơn;
  - rơi khỏi thú cưỡi (đĩa bay): đi rất chậm rồi đột ngột đi nhanh (đoán theo tốc độ, luôn là "nghi").

Dùng:
    from nhan_dien.cuu import doc_khung_anh, tim_dot, tim_superman, tim_mat_thu
    kh = doc_khung_anh(thu, rec)                       # đặc trưng từng ảnh (có cache cuu_khung.json trong thư mục trận)
    dot = tim_dot(kh, su_kien, t_gục)                  # [{t, t_den, loai, nghi, bb_s, anh, ...}]
    sp  = tim_superman(kh); thu = tim_mat_thu(rec)
Mọi hằng số ngưỡng ở đầu file; đo trên 4 trận nhin7 (20261215_2145*/2148*). Ảnh 800x632, ô 40 px, góc bàn (20, 70)."""
import os, json, bisect
import cv2, numpy as np
from chung.hang_so import MAU

# ---- ngưỡng (đo 15/12/2026 trên 4 trận nhin7; chỉnh ở đây) ----
BB_BOT = 0.30          # bb >= ngưỡng = bọt nhốt / bọt khiên (bb: tỉ lệ điểm xanh nhạt quanh thân, do nhin_ban)
BOT_DAI = 0.40         # bọt kéo >= 0,4 s: nhốt thật (người dùng: Kim bấm khi bọt kín còn nhốt ~0,4 s)
VONG_MAG = 200         # điểm hồng / tím trong ô quanh thân >= 200 = vòng răng cưa (khiên)
VONG_YEU = 100         # vòng bị mũ che chỉ còn 100–200 điểm: nhận khi >= 3 khung liền (luôn là \"nghi\")
VANG = 150             # điểm vàng sáng trong lõi thân >= 150 = quả cầu vàng (pet)
S_KHOP = 0.60          # khớp mẫu huy hiệu Superman (mau/huy_hieu_superman.png)
KHIEN_LAU = 3.3        # khiên ~3 s: vòng trong 3,3 s sau lần đầu là cùng một lần (đang bất tử, không thể trúng lần nữa)
PET_CUA_SO = 1.5       # sau bọt ngắn: tìm cầu vàng / tim trong 1,5 s; các vòng hồng trong lúc đó là tim của pet, không phải khiên
GOP_BOT = 0.30         # bọt đứt <= 0,3 s coi là liền
THU_CHAM = 2.8         # ô/s: dưới mức này (đo thú: 1,76) là đang cưỡi
THU_NHANH = 3.6        # ô/s: lúc xuống thú (đi bộ 5,0 ô/s trung vị)
# ---- MỐC MỚI (17/12/2026, game 3.0.0 từ lô tu18 + mọi map Xứ Kẹo): vòng khiên đếm điểm HỒNG CHẶT ----
# Lỗi cũ: sàn HỒNG caro của Xứ Kẹo (B~160–190, G~96–127, R~224–255) lọt mặt nạ `mag` (R>140, B>140, G<120, B−G>50): mag 250–860 ở MỌI khung
# (BLUEE xk6 0,0 s / 2,5 s "khiên" là sàn hồng + ánh sao pet, không phải hiệu ứng xuất phát); máy Go Ril (tím, B >> R) cũng lọt (HLM36 tc15 63 s).
# Vòng răng cưa thật: B ≈ R ~190, G < 90. Mặt nạ chặt: R>140, B>140, G<90, B−G>80, |R−B|<40. Đo 5 lượt tu18 + 094500: sàn hồng / Go Ril p95 23–32,
# vòng thật 150–510 (tc15 101,1 s 331; 50,7 s 333; xk6 BLUEE 18,9 s 450; 20,1 s 511). Tc15 các lô CŨ (trước 3.0.0) giữ mặt nạ cũ: điểm cũ không đổi.
MOC_MOI_TU = "20261217_095500"   # thư mục trận từ giờ này (game 3.0.0) dùng mặt nạ chặt + ngưỡng dưới
VONG_MAG_C = 100; VONG_YEU_C = 60; VONG_MANH_C = 100   # chặt: khung >= 60 gom cụm; cụm 1 khung cần đỉnh >= 100 (NGHI); CHẮC khi đỉnh >= 100 và >= 2 khung (vòng 2 màu xanh + hồng: phần xanh không đếm, HLM36 101017 16,4 s chỉ 149 / 65)
VANG_CHAC = 200        # mốc mới: cầu vàng THẬT của pet = đỉnh >= 200 hoặc >= 2 khung liền (đo 17/12 tu18–tu21: pet thật đỉnh 208–309; nhiễu 1 khung 150–182 = nơ / mũ / đồ vàng); 150–200 chỉ 1 khung KHÔNG phải pet
TIM_C = 25             # mốc mới: tim của pet (mag trong [cầu vàng - 0,3 s, +1,2 s]) >= 25 = cầu vàng -> tim, pet CHẮC kể cả không thấy bọt / mép bàn (tim hồng nhỏ, bị mũ che còn 25–50)
PET_S_CUA_SO = 1.0     # mốc mới: pet NGHI (cầu vàng, không thấy bọt) mà huy hiệu S bật trong ±1,0 s = pet CỨU THẬT (S chỉ bật ngay sau 1 lần pet cứu, PETS.md)


def moc_moi(thu):
    """True = thư mục trận thuộc MỐC MỚI (game 3.0.0, tên >= MOC_MOI_TU) hoặc map Xứ Kẹo (`_xk<số>_`): dùng mặt nạ hồng chặt"""
    import re
    b = os.path.basename(str(thu).rstrip("/"))
    return bool(re.search(r"_xk\d", b)) or b[:15] >= MOC_MOI_TU


def _mau_s():
    p = os.path.join(MAU, "huy_hieu_superman.png")
    return cv2.imread(p) if os.path.exists(p) else None


TPL_S = _mau_s()


def doc_anh_thu(thu):
    """[(giây, đường dẫn)] mọi ảnh jpg / png của trận, theo giờ số trong tên file"""
    ds = []
    for f in os.listdir(thu):
        if f[:1].isdigit() and f.endswith((".jpg", ".png")):
            try: ds.append((float(f[:-4]), os.path.join(thu, f)))
            except ValueError: pass
    return sorted(ds)


def dac_trung(a, toi, chat=False):
    """đặc trưng 1 ảnh quanh mình (toi = (x, y) ô thập phân của dòng quyết định gần nhất):
    mag = điểm hồng / tím (vòng răng cưa của khiên, tim pet)   vang = điểm vàng sáng ở lõi thân (quả cầu vàng pet)
    s = điểm khớp huy hiệu Superman trên đầu (0..1, -1 nếu chưa có mẫu)
    xanh (chỉ chat) = điểm XANH DƯƠNG đậm (R 40–115, B 150–225, B − R > 80) quanh thân = răng cưa của Khiên tự động XANH (NGUOI_DUNG_CHOT 45; ảnh 103845 16,0 s: răng xanh, R~78 G~110 B~192;
      nước là xanh nhạt R~142 G~216 B~251 nên khác): CHỈ dùng tìm lại vòng khiên thiếu khi tổng HUD báo nhiều hơn (cuu.tim_dot / cham_diem.cham_moi), nhiễu cao (bóng xanh, nước) nên không tự báo
    chat = True (mốc mới, `moc_moi`): mag đếm theo mặt nạ hồng CHẶT (bỏ sàn hồng Xứ Kẹo, máy tím), xem đầu file"""
    px, py = int(20 + 40 * toi[0]), int(70 + 40 * toi[1])
    b = a.astype(np.int16)
    v = b[max(py - 54, 0):py + 24, max(px - 38, 0):px + 38]
    if chat: mag = int(((v[..., 2] > 140) & (v[..., 0] > 140) & (v[..., 1] < 90) & (v[..., 0] - v[..., 1] > 80) & (np.abs(v[..., 2] - v[..., 0]) < 40)).sum())
    else: mag = int(((v[..., 2] > 140) & (v[..., 0] > 140) & (v[..., 1] < 120) & (v[..., 0] - v[..., 1] > 50)).sum())
    c = b[max(py - 45, 0):py - 5, max(px - 22, 0):px + 22]
    vang = int(((c[..., 2] > 225) & (c[..., 1] > 195) & (c[..., 0] < 170)).sum())
    s = -1.0
    if TPL_S is not None:
        reg = a[max(py - 100, 0):py - 25, max(px - 30, 0):px + 30]
        if reg.shape[0] >= TPL_S.shape[0] and reg.shape[1] >= TPL_S.shape[1]:
            s = float(cv2.matchTemplate(reg, TPL_S, cv2.TM_CCOEFF_NORMED).max())
    xanh = 0
    if chat:
        B, G, R = v[..., 0], v[..., 1], v[..., 2]
        xanh = int(((B > 150) & (B < 225) & (R > 40) & (R < 115) & (G > R + 10) & (G < R + 75) & (B - R > 80)).sum())
    return mag, vang, round(s, 2), xanh


def diem_chu_s(a, p):
    """điểm khớp huy hiệu Superman (chữ S) trên đầu mình (p = (cột, hàng) số thực); 0..1, -1 nếu chưa có mẫu. nao.py dùng cho nao/di_o.py (bat_s): ~0,3 ms"""
    if TPL_S is None or p is None: return -1.0
    px, py = int(20 + 40 * p[0]), int(70 + 40 * p[1])
    reg = a[max(py - 100, 0):py - 25, max(px - 30, 0):px + 30]
    if reg.shape[0] < TPL_S.shape[0] or reg.shape[1] < TPL_S.shape[1]: return -1.0
    return float(cv2.matchTemplate(reg, TPL_S, cv2.TM_CCOEFF_NORMED).max())


def doc_khung_anh(thu, rec, dung_cache=True):
    """đặc trưng mọi ảnh của trận. rec = các dòng quyết định (dict có t, toi, bb). Cache: <thu>/cuu_khung.json
    (xoá file để tính lại). Trả [{t, mag, vang, s, bb}] theo giờ"""
    cf = os.path.join(thu, "cuu_khung.json"); ds = doc_anh_thu(thu)
    chat = moc_moi(thu); mau = "chat_v2" if chat else None   # mốc mới: cache ghi "mau" = chat_v1 (cache cũ không có khoá này / chat_v1 thiếu `xanh` -> tính lại)
    if dung_cache and os.path.exists(cf):
        try:
            c = json.load(open(cf))
            if c.get("n") == len(ds) and c.get("tpl") == (TPL_S is not None) and c.get("mau") == mau: return c["khung"]
        except (ValueError, KeyError): pass
    if not rec: return []
    rt = [r["t"] for r in rec]; kh = []
    for t, f in ds:
        a = cv2.imread(f)
        if a is None: continue
        i = min(bisect.bisect_left(rt, t), len(rec) - 1)
        if i and abs(rt[i - 1] - t) < abs(rt[i] - t): i -= 1
        r = rec[i]; mag, vang, s, xanh = dac_trung(a, r["toi"], chat)
        kh.append({"t": t, "mag": mag, "vang": vang, "s": s, "bb": r.get("bb", 0.0), **({"xanh": xanh} if chat else {})})
    if dung_cache:
        try: json.dump({"n": len(ds), "tpl": TPL_S is not None, "khung": kh, **({"mau": mau} if mau else {})}, open(cf, "w"))
        except OSError: pass
    return kh


def _vang_that(kh, sp=()):
    """mốc mới: các đợt cầu vàng THẬT [(t_dau, t_cuoi, dinh)]: khung vang >= VANG liền nhau (đứt <= 1 s), thật khi đỉnh >= VANG_CHAC hoặc >= 2 khung,
    hoặc yếu (1 khung 150–200) mà huy hiệu S bật (đầu đợt Superman, `sp`) trong ±PET_S_CUA_SO s"""
    runs = []
    for k in kh:
        if k["vang"] >= VANG:
            if runs and k["t"] - runs[-1][-1]["t"] <= 1.0: runs[-1].append(k)
            else: runs.append([k])
    return [(r[0]["t"], r[-1]["t"], max(x["vang"] for x in r)) for r in runs
            if len(r) >= 2 or max(x["vang"] for x in r) >= VANG_CHAC or any(abs(a - r[0]["t"]) <= PET_S_CUA_SO for a, _ in sp)]


def _bot(kh):
    """các đợt bọt: [(t_dau, t_cuoi)] khung bb >= BB_BOT liền nhau (đứt <= GOP_BOT)"""
    ds, cur = [], None
    for k in kh:
        if k["bb"] >= BB_BOT:
            if cur and k["t"] - cur[1] <= GOP_BOT + 0.25: cur[1] = k["t"]
            else:
                if cur: ds.append(tuple(cur))
                cur = [k["t"], k["t"]]
    if cur: ds.append(tuple(cur))
    return ds


def tim_dot(kh, su_kien, t_guc=None, chat=False, sp=()):
    """các lần TRÚNG tia, mỗi lần một nhóm: kim / guc / pet / khien / bot_khong_ro. Mỗi lần: {t, t_den, loai, nghi, bot_s, mag, vang, anh}.
    su_kien = [(t, loại, chi tiết)] của cham_diem.doc (dùng "kim_tieu", "kim", "khien" bấm tay).
    `nghi` = True khi dấu hiệu yếu (1 khung, vòng ngoài ngưỡng mạnh, bị mũ che...) -> chờ duyệt, điểm mới báo khoảng.
    Vòng hồng ngay sau cầu vàng là TIM của pet: không đếm thành khiên. S (Superman) KHÔNG phải trúng.
    chat = True (mốc mới, `moc_moi`): kh tính bằng mặt nạ hồng chặt -> ngưỡng vòng VONG_*_C; sp = đợt Superman [(bật, tắt)]: pet NGHI có S bật trong
    ±PET_S_CUA_SO s thành pet CHẮC (mỗi đợt S chỉ 1 pet, lấy pet gần nhất)."""
    if t_guc is not None: kh = [k for k in kh if k["t"] <= t_guc]   # sau khi gục chỉ còn khung đoán
    if not kh: return []
    ts = [k["t"] for k in kh]
    kim_tieu = [t for t, k, _ in su_kien if k == "kim_tieu"]
    kim_bam = [t for t, k, _ in su_kien if k == "kim"]
    bot = _bot(kh); dot = []; ban_den = -1.0   # ban_den: tới giờ này còn trong đợt trước (khiên 3 s / pet 1,5 s)
    def khung(a, b): return kh[bisect.bisect_left(ts, a):bisect.bisect_right(ts, b)]
    # mốc mới: chỉ cầu vàng THẬT (đỉnh >= VANG_CHAC hoặc >= 2 khung) mới là pet; vang_k(f) = đỉnh cầu vàng thật trong danh sách khung f
    vt = _vang_that(kh, sp) if chat else None
    def vang_k(f):
        if vt is None: return max([x["vang"] for x in f], default=0)
        return max([x["vang"] for x in f if any(a - 0.01 <= x["t"] <= b + 0.01 for a, b, _ in vt)], default=0)
    song_chet = None if t_guc is None else t_guc - 3.0   # lúc mất dấu (quy ước cũ: t_guc = song + 3)
    # 1) bọt: kim / gục / pet / chưa rõ
    for b0, b1 in bot:
        d = b1 - b0
        guc_khop = t_guc is not None and b0 <= t_guc - 3.0 + 0.5 and b1 >= t_guc - 3.0 - 1.5
        tt = t_t = None
        if chat:   # mốc mới (17/12, Codex tu19+tu20): Kim chỉ khi TIÊU (HUD ô 4 giảm: kim_tieu); bấm Kim mà không tiêu (Chưa dùng được / còn x1) KHÔNG phải Kim;
            # bọt liền tới lúc mất dấu = GỤC (kể cả bấm Kim còn x1: 103626 1237, 111123 0540), trừ khi Kim đã tiêu và bọt đứt sớm hơn
            tieu = any(b0 - 0.4 <= t <= b1 + 0.8 for t in kim_tieu)
            if guc_khop and (not tieu or b1 >= song_chet - 0.7): loai, nghi = "guc", False
            elif tieu: loai, nghi = "kim", False
            else: loai, nghi = None, None
        elif any(b0 - 0.4 <= t <= b1 + 0.8 for t in kim_tieu + kim_bam): loai, nghi = "kim", False
        elif guc_khop: loai, nghi = "guc", False
        else: loai, nghi = None, None
        f = khung(b0, b1 + PET_CUA_SO)
        if loai is None:
            vg = max([x["vang"] for x in f], default=0)   # bọt ngắn + cầu vàng (kể cả yếu, mép bàn: 101017 74,5 s): pet
            if vg >= VANG and d < BOT_DAI + 0.35: loai, nghi = "pet", False   # bọt ngắn rồi quả cầu vàng
            elif chat and max([x["mag"] for x in khung(b0 - 0.3, b1 + 0.5)], default=0) >= VONG_MAG_C:
                # bọt khiên: bọt hiện cùng vòng răng cưa, không cầu vàng, không Kim tiêu, không gục (103627 0450: bấm Kim "Chưa dùng được", thật là khiên)
                loai, nghi = "khien", False
                fv = [x for x in khung(b0 - 0.3, b1 + 0.5) if x["mag"] >= VONG_YEU_C]
                tt = fv[0]["t"]; t_t = fv[-1]["t"]
            else: loai, nghi = "bot_khong_ro", True                           # nhốt không Kim, không gục: ai cứu? (bạn phá bọt?)
        dot.append({"t": round(tt if tt is not None else b0, 2), "t_den": round(t_t if t_t is not None else b1, 2), "loai": loai, "nghi": nghi, "bot_s": round(d, 2),
                    "mag": max([x["mag"] for x in f], default=0), "vang": vang_k(f), **({"via": "bot"} if tt is not None else {})})
    # 2) bọt kép sau cầu vàng của pet: gom đợt pet sát nhau (< 1 s) thành một
    # 3) pet không có bọt rõ (khung 0,2 s dễ lọt): cầu vàng đứng riêng, không nằm trong đợt nào
    quanh = [(d["t"] - 0.5, d["t_den"] + PET_CUA_SO + 0.5) for d in dot]
    vg_run = None
    for k in kh:
        if k["vang"] >= VANG and (vt is None or any(a - 0.01 <= k["t"] <= b + 0.01 for a, b, _ in vt)) and not any(a <= k["t"] <= b for a, b in quanh):
            if vg_run is None or k["t"] - vg_run[1] > 1.0:
                if vg_run is not None and vg_run[2]:   # đợt trước đủ chắc
                    pass
                vg_run = [k["t"], k["t"], False]; moi = True
            else: vg_run[1] = k["t"]; moi = False
            if moi:
                f = khung(k["t"] - 0.6, k["t"] + 0.6)
                co_tim = max([x["mag"] for x in f], default=0) >= (TIM_C if chat else 100)
                dot.append({"t": round(k["t"], 2), "t_den": round(k["t"], 2), "loai": "pet", "nghi": not (chat and co_tim), "bot_s": 0.0,
                            "mag": max([x["mag"] for x in f], default=0), "vang": k["vang"], "ghi_chu": "khong thay bot" + ("" if co_tim else ", khong tim") + ("; cau vang -> tim" if chat and co_tim else "")})
                quanh.append((k["t"] - 0.5, k["t"] + PET_CUA_SO + 0.5))
    dot.sort(key=lambda d: d["t"])
    # 4) vòng răng cưa (khiên): chỉ khi không nằm trong đợt khác (bọt / pet) và cách khiên trước > KHIEN_LAU
    quanh = [(d["t"] - 0.3, d["t_den"] + PET_CUA_SO + 0.3) for d in dot if d["loai"] in ("pet", "kim", "guc", "bot_khong_ro") or d.get("via") == "bot"]
    vong = []
    cum, cur = [], None   # cụm khung có điểm hồng >= VONG_YEU, đứt <= 0,45 s
    for k in kh:
        if k["mag"] < (VONG_YEU_C if chat else VONG_YEU): continue
        if cur and k["t"] - cur[-1]["t"] <= 0.45: cur.append(k)
        else:
            if cur: cum.append(cur)
            cur = [k]
    if cur: cum.append(cur)
    for fs in cum:
        pk = max(x["mag"] for x in fs)
        if chat:   # mốc mới: mặt nạ chặt gần như không có nhiễu nền (p95 < 35)
            if pk < VONG_MAG_C and len(fs) < 2: continue
        else:
            if pk < VONG_MAG and len(fs) < 3: continue   # vòng mờ chỉ nhận khi kéo dài >= 3 khung (mũ che)
            if len(fs) < 2 and pk < 400: continue        # 1 khung yếu = màu lạ (nơ pet, phi tiêu, máy tím), bỏ
        t = fs[0]["t"]
        if any(a <= t <= b for a, b in quanh): continue
        # tim của pet: có cầu vàng trong 1,2 s trước -> không phải khiên
        if vang_k(khung(t - 1.2, t)) >= VANG: continue
        if vong and t - vong[-1][0] <= KHIEN_LAU: vong[-1][1] = fs[-1]["t"]; vong[-1][2].extend(fs); continue
        vong.append([t, fs[-1]["t"], list(fs)])
    for t0, t1, fs in vong:
        manh = max(x["mag"] for x in fs)
        if chat: nghi = not (manh >= VONG_MANH_C and len(fs) >= 2)
        else:
            n_manh = sum(1 for x in fs if x["mag"] >= VONG_MAG * 1.5)
            nghi = not (manh >= 400 and n_manh >= 2)   # 1 khung / vòng mờ: dễ là hiệu ứng người bên cạnh hoặc bị mũ che
        dot.append({"t": round(t0, 2), "t_den": round(t1, 2), "loai": "khien", "nghi": nghi, "bot_s": 0.0, "mag": manh, "vang": 0})
    if chat and sp:   # mốc mới: pet cứu kích S (PETS.md) -> pet NGHI sát lúc S bật là pet THẬT
        for a, _ in sp:
            ung = [d for d in dot if d["loai"] == "pet" and d["nghi"] and abs(d["t"] - a) <= PET_S_CUA_SO]
            if ung:
                d = min(ung, key=lambda d: abs(d["t"] - a)); d["nghi"] = False; d["ghi_chu"] = (d.get("ghi_chu", "") + f"; S bật {a:.1f}s").lstrip("; ")
    dot.sort(key=lambda d: d["t"])
    return dot


def vong_xanh_thieu(kh, dot, n_thieu, t_guc=None):
    """mốc mới: tìm lại `n_thieu` vòng Khiên tự động XANH mà HUD báo có nhưng tim_dot không thấy (vòng xanh nhạt / bị mũ che, mag hồng ~0). Cụm khung có `xanh` >= 120 (đứt <= 0,6 s),
    đỉnh <= 700 (hơn là bóng xanh / nước tràn), kéo dài <= 3,5 s (hơn là bọt / nước), trước bọt gục 2 s, bỏ cụm nằm trong ±1,5 s một đợt đã có (bọt / pet / khiên), chọn cụm DÀI nhất (nhiều khung nhất, rồi đỉnh cao). Trả [dot khiên] (nghi False,
    ghi_chu 'HUD + xanh'). Không gán giờ theo lúc số HUD đổi (HUD 3.0.0 cập nhật chậm)."""
    if n_thieu <= 0 or not kh or "xanh" not in kh[0]: return []
    cl, cur = [], None
    for k in kh:
        if t_guc is not None and k["t"] > t_guc - 3.0: break
        if k["xanh"] >= 120:
            if cur and k["t"] - cur["t1"] <= 0.6: cur["t1"] = k["t"]; cur["pk"] = max(cur["pk"], k["xanh"]); cur["n"] += 1
            else:
                if cur: cl.append(cur)
                cur = {"t0": k["t"], "t1": k["t"], "pk": k["xanh"], "n": 1}
    if cur: cl.append(cur)
    co = [(d["t"] - 1.5, d["t_den"] + 1.5 + (PET_CUA_SO if d["loai"] != "khien" else KHIEN_LAU)) for d in dot]
    gh = min([d["t"] for d in dot if d["loai"] == "guc"], default=1e9) - 2.0   # bọt gục (xanh, kéo dài) không phải vòng
    ung = [c for c in cl if c["pk"] <= 700 and c["n"] >= 2 and c["t1"] - c["t0"] <= 3.5 and c["t0"] < gh and not any(a <= c["t0"] <= b for a, b in co)]
    ung.sort(key=lambda c: (-c["n"], -c["pk"]))
    kq = []
    for c in ung:
        if len(kq) >= n_thieu: break
        if any(abs(c["t0"] - x["t"]) < 3.3 for x in kq): continue
        kq.append({"t": round(c["t0"], 2), "t_den": round(c["t1"], 2), "loai": "khien", "nghi": False, "bot_s": 0.0, "mag": 0, "vang": 0, "xanh": c["pk"], "ghi_chu": "HUD + xanh"})
    return kq


def tim_superman(kh):
    """đợt Superman (huy hiệu S trên đầu, pet kích hoạt, tăng tốc tạm thời): [(t_bat, t_tat)]. KHÔNG phải trúng"""
    ds, cur = [], None
    for k in kh:
        if k["s"] >= S_KHOP:
            if cur and k["t"] - cur[1] <= 1.0: cur[1] = k["t"]
            else:
                if cur: ds.append(tuple(cur))
                cur = [k["t"], k["t"]]
    if cur: ds.append(tuple(cur))
    return [(round(a, 2), round(b, 2)) for a, b in ds if b - a >= 0.4]   # 1–2 khung lẻ = nhiễu


def tim_mat_thu(rec):
    """rơi khỏi thú cưỡi (đĩa bay): đoạn đi chậm (< THU_CHAM ô/s, >= 3 s, đo ở lúc di chuyển) rồi đi nhanh (> THU_NHANH).
    [{t, t_len, toc_cham, toc_nhanh}], luôn là "nghi" (chưa có mẫu ảnh thú)"""
    v = []   # (t, tốc ô/s) mỗi cặp khung liền, chỉ lúc đang đi
    for a, b in zip(rec, rec[1:]):
        dt = b["t"] - a["t"]
        if not 0.05 <= dt <= 0.3 or a.get("doan") or b.get("doan"): continue
        d = ((b["toi"][0] - a["toi"][0]) ** 2 + (b["toi"][1] - a["toi"][1]) ** 2) ** 0.5
        if d > 0.15: v.append((b["t"], d / dt))
    kq = []; i = 0
    def trung_vi(l): l = sorted(l); return l[len(l) // 2] if l else 0.0
    while i < len(v):
        j = i
        while j < len(v) and v[j][0] - v[i][0] < 3.0: j += 1
        w = [x for _, x in v[i:j]]
        if len(w) >= 8 and trung_vi(w) < THU_CHAM and v[j - 1][0] - v[i][0] >= 2.8:
            k = j   # kéo dài đoạn chậm tới hết
            while k < len(v) and trung_vi([x for _, x in v[max(i, k - 6):k + 1]]) < THU_CHAM: k += 1
            tiep = [x for _, x in v[k:k + 8]]
            if len(tiep) >= 4 and trung_vi(tiep) > THU_NHANH:
                t_x = max([tt for tt, x in v[i:k] if x < THU_CHAM], default=v[k][0])   # mẫu chậm cuối = lúc xuống thú
                kq.append({"t": round(t_x, 2), "t_len": round(v[i][0], 2), "toc_cham": round(trung_vi(w), 2), "toc_nhanh": round(trung_vi(tiep), 2)})
            i = k + 1
        else: i += 1
    return kq
