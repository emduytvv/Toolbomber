"""cham_diem.py: CHẤM ĐIỂM trận từ quyet_dinh.txt (trận thật) hoặc phat_lai.txt (chạy lại). Không cần game.

    .venv/bin/python train/cong_cu/cham_diem.py          # chấm mọi trận trong du_lieu/ghi/, viết lại tai_lieu/BANG_DIEM.md
    .venv/bin/python train/cong_cu/cham_diem.py du_lieu/ghi/<thư mục>|FILE.txt ...   # chấm vài trận, in ra

Chỉ số mỗi trận:
  song   giây sống (tới lúc "chet" = mất dấu > 3 s; không chết = hết trận)    het: trận dài bao lâu
  ket    giây đang trong vùng nổ (te có) mà KHÔNG có đường (duong null), trừ lúc bị nhốt (bb > 0,3)  -> phần né thiếu chỗ chạy
  dung   giây có đường đi mà 1 s không nhích nổi 0,25 ô                      -> kẹt vật cản / học chặn sai
  nguy   giây đứng ở ô nổ trong < 0,5 s                                      -> né muộn
  mu     giây vị trí đoán (vùng mù hàng 0–1) + số bước mù
  yen    giây đứng yên (1 s không nhích 0,25 ô), nhin4: mục tiêu giảm (người dùng: đứng im dễ bị kill)
  khien / kim / radar / chan: số lần dùng / học chặn
  le_khien: số lần "lẽ ra khiên" (khiên tắt, chỉ ghi tình huống: nổ < 0,45 s mà không kịp chạy)   kim_phi: bấm Kim mà HUD ô 4 không giảm (nhin7)
  dat / nhat / tu: số bóng mình đặt / đồ nhặt / lần bị nhốt bởi bóng của mình (nhin4, farm)
  chet_vi: đoán lý do (khung cuối trước khi mất dấu): "nổ" (te < 0,6), "nhốt" (Kim / nhốt ≤ 3 s trước), "mù", "?"
Điểm (để so bản): song / het × 100, trừ 2 điểm mỗi khiên (khiên là "cứu nguy", né giỏi thì ít khiên).

ĐỢT 1A (15/12/2026, công tắc env DIEM_DOI, mặc định 1; DIEM_DOI=0 = bảng y hệt nhin7): chấm THÊM song song, cột mới nối bên phải, phiên bản
công thức CT_DIEM. Cần ảnh trong thư mục trận (nhan_dien/cuu.py đọc ảnh, cache cuu_khung.json). Cột mới (xem TU_DUY_CHOI.md):
  diem_moi  = 100 × t_sach / T  (T: từ lúc điều khiển tới hết trận gồm cả lúc mất dấu; t_sach dừng ở LẦN TRÚNG ĐẦU: kể cả được cứu)
              chỉ tính ca CHẮC; diem_min = tính thêm ca NGHI (chờ duyệt)   khoang = "diem_min–diem_moi"
  trung     = cuu_kim + cuu_khien + cuu_pet + roi_thu + cuu_khong_ro + guc   (mỗi biến cố một lần, ca nghi để rieng ở `nghi`)
  cuu_khien = vòng răng cưa hồng / xanh (khiên tự động / tay / pet tạo khiên)   cuu_pet = bọt ngắn + cầu vàng + tim   cuu_kim = bọt dài + Kim
  guc       = bọt tới lúc mất dấu   superman_s = giây có huy hiệu S (pet tăng chỉ số, KHÔNG phải trúng; n_sp = số đợt)
  huc / huc_s = số đợt / giây đi mà không nhích (ép vật cản)   dung_vo_ich_s = đứng > 1 s lúc không nguy, không nhốt, không V
  truot = lần vượt ô dừng / rẽ > 0,3 ô   mu_s = giây mù (gồm cả từ đầu trận tới lúc thấy mình)   dat_thay = lệnh đặt thấy bóng ở ô trong 2,9 s
  chet_goc  = nguyên nhân gốc lần gục (xem chet_goc())   Cột thiếu dữ liệu ghi NA.
LUẬT 45 (17/12/2026, mốc tu18; NGUOI_DUNG_CHOT 44, 45; GHI_CHU "Bộ chấm mốc mới (17/12)"): cột COT_45 nối cuối, DÙNG để so bản từ tu18:
  ket_qua THUA / HOA (sống tới ảnh cuối >= 175 s) / THANG   dinh = dính chắc (khiên = max(vòng răng cưa, Khiên tự động tụt trên HUD) + pet + Kim + thú + gục)
  dinh_phut = dinh / phút đã sống (mẫu >= 30 s)   diem_dinh = 100 / (1 + dinh_phut)   trung_dau_s   dinh_truoc_guc   khien_hud
  Mốc mới (`cuu.moc_moi`: thư mục >= 20261217_095500 hoặc map Xứ Kẹo): mặt nạ hồng chặt cho vòng khiên, pet NGHI có S bật ±1 s = chắc.
  Dòng chet của tool mà sau đó vẫn thấy mình đi: chân dung KHÓC THEO NỀN của lượt (`chan_dung.luc_guc`) quyết gục thật / không gục (`guc_sua`).
Chạy:  cham_diem.py [--tom_tat [--ra FILE] [--rieng [--nick TEN]]] [thư mục trận ...]   --tom_tat: viết 1 file Markdown ngắn cho Codex đọc (mặc định lô mới nhất).
  --rieng: chế độ phòng riêng (`chay.py tap1`, mục 34; thư mục có lenh.jsonl lo.lenh = tap1 tự được nhận, không cần cờ): MỖI THƯ MỤC LÀ 1 LƯỢT (không ghép với nick kia, không có nguồn
  "bóng nick kia", chân dung hàng 0); điểm lô = TB MỌI lượt hợp lệ của mọi nick; --nick TEN: tên file tóm tắt thêm đuôi `_TEN` (2 nick chạy song song không đè nhau)."""
import sys, os, glob, json, re, bisect
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # gốc train/ (chạy rieng file này)
from chung.hang_so import GHI, BANG_DIEM, DIEM_DOI, SO_TRAN_MAC_DINH, DO_DOT2


def doc(file):
    rec, su_kien = [], []   # rec: dict khung; su_kien: (t, loại, chi tiết)
    for s in open(file, errors="replace"):
        s = s.strip()
        if not s: continue
        if s.startswith("{"):
            try: d = json.loads(s)
            except ValueError: continue
            if "toi" in d: rec.append(d)
            elif d.get("chet"): su_kien.append((d["t"], "chet", f'{d.get("t_mat", "")}|{d.get("bang", "")}'))   # t_mat: giây mất dấu, bang: chan_dung / qua_lau (tool từ 16/12); cũ: "|"
            elif "mu" in d: su_kien.append((d["t"], "mu", d["mu"]))
            elif "mat_nhung_song" in d: su_kien.append((d["t"], "mat_nhung_song", str(d["mat_nhung_song"])))   # tool mới: mất dấu mà chân dung còn sống
        elif s.startswith("#"):
            m = re.match(r"#\s+([\d.]+)\s+(.*)", s)
            if m:
                t, msg = float(m.group(1)), m.group(2)
                if "Radar" in msg: su_kien.append((t, "radar", msg))
        else:
            p = s.split(None, 2)
            try: t = float(p[0])
            except (ValueError, IndexError): continue
            su_kien.append((t, p[1] if len(p) > 1 else "?", p[2] if len(p) > 2 else ""))
    return rec, su_kien


def doc_chu(file):
    """[(giây, nội dung)] mọi dòng "# giây nội dung" của quyet_dinh.txt (lời tool tự ghi, để tóm tắt 10 s trước chết)"""
    kq = []
    for s in open(file, errors="replace"):
        m = re.match(r"#\s+([\d.]+)\s+(.*)", s.strip())
        if m: kq.append((float(m.group(1)), m.group(2)))
    return kq


def day_thong_ke(file):
    """ĐẨY THÙNG (DAY_THUNG, nao/day_thung.py): đếm các dòng `giây day_xxx {json}` của quyet_dinh.txt / phat_lai.txt. None = trận không có dòng day_*.
    Trả dict: lan (số lần bắt đầu giữ phím), duoc, hut, huy, het_huong; sau_s = [giây từ lúc giữ phím tới lúc thân / thùng bắt đầu dịch] (mỗi lần có dịch);
    giu_duoc / giu_hut = [tổng giây giữ phím]; tien_hut = [tiến tối đa mỗi lần hụt, ô]; ds = [(giây, hướng, ô thùng, kết quả)]; thay = các dòng day_thay (DiaHinh thấy thùng đổi)"""
    ev = []
    for ln in open(file, errors="replace"):
        m = re.match(r"([\d.]+)\s+(day_\w+)\s*(.*)", ln.strip())
        if not m: continue
        try: j = json.loads(m.group(3)) if m.group(3) else {}
        except ValueError: j = {}
        ev.append((float(m.group(1)), m.group(2), j))
    if not ev: return None
    kq = {"lan": 0, "duoc": 0, "hut": 0, "huy": 0, "het_huong": 0, "sau_s": [], "giu_duoc": [], "giu_hut": [], "tien_hut": [], "ds": [], "thay": []}
    cho = {}
    for t, k, j in ev:
        if k == "day_bat_dau": kq["lan"] += 1; cho = {"t": t, "huong": j.get("huong"), "thung": j.get("thung")}
        elif k == "day_dich": kq["sau_s"].append(j.get("sau_s"))
        elif k == "day_xong":
            kq["duoc"] += 1; kq["giu_duoc"].append(j.get("giu_s")); kq["ds"].append((t, j.get("huong"), j.get("thung"), f"được ({j.get('ly')}, tới {j.get('den')})"))
        elif k == "day_hut":
            kq["hut"] += 1; kq["giu_hut"].append(j.get("giu_s")); kq["tien_hut"].append(j.get("tien_max")); kq["ds"].append((t, j.get("huong"), j.get("thung"), f"hụt ({j.get('ly')}, tiến {j.get('tien_max')})"))
        elif k == "day_huy": kq["huy"] += 1; kq["ds"].append((t, None, j.get("thung"), f"huỷ ({j.get('ly')})"))
        elif k == "day_het_huong": kq["het_huong"] += 1
        elif k == "day_thay": kq["thay"].append((t, j.get("o"), j.get("loai"), j.get("ly"), j.get("sau_ket_s")))
    return kq


def day_tom_tat(kq):
    """1 dòng chữ từ day_thong_ke"""
    if not kq: return "không đẩy"
    tb = lambda l: (f"{sum(x for x in l if x is not None) / max(1, len([x for x in l if x is not None])):.2f}" if l else "-")
    return (f"{kq['lan']} lần giữ phím: được {kq['duoc']}, hụt {kq['hut']}, huỷ {kq['huy']}; hết hướng {kq['het_huong']}; "
            f"giữ tới khi dịch TB {tb(kq['sau_s'])} s (n={len(kq['sau_s'])}); giữ khi được TB {tb(kq['giu_duoc'])} s; giữ khi hụt TB {tb(kq['giu_hut'])} s")


def khoc_den_het(thu, t_tu, toi_da=30):
    """16/12 (nghi gục nhầm bị chân dung bác): đọc ảnh trong thư mục trận từ t_tu tới hết, trả về tỉ lệ khung chân dung mình KHÓC (None nếu không đọc được / < 5 khung).
    Chết thật = khóc liền tới hết trận (ca tu6_2b0 050331 HLM36, 051048 BLUEE, tu6 044351 BLUEE: chết thật rồi tool nhận mũ đỏ của nick kia làm "mình" nên vẫn có vị trí đi lại)
    17/12 (mốc tu18): khóc đo THEO NỀN của chính lượt (`chan_dung.chuoi_trang` / `ty_le_khoc`), không dùng ngưỡng tuyệt đối theo nick (Siêu Thiên Sứ sống
    đã vượt ngưỡng HLM36 0,36). Không có nền (< 5 khung) thì về cách cũ."""
    try:
        from nhan_dien.chan_dung import chuoi_trang, ty_le_khoc
        ch = chuoi_trang(thu)
        if ch:
            r = ty_le_khoc(ch, t_tu)
            if r is not None: return r
    except Exception: pass
    try:
        import cv2
        from nhan_dien.chan_dung import hang_cua, khoc
    except ImportError: return None
    hn = hang_cua(os.path.basename(thu), rieng=_la_rieng(thu))
    if not hn: return None
    ds = []
    for p in glob.glob(os.path.join(thu, "*.jpg")) + glob.glob(os.path.join(thu, "*.png")):
        try: t = float(os.path.basename(p)[:-4])
        except ValueError: continue
        if t >= t_tu: ds.append((t, p))
    ds.sort()
    if len(ds) > toi_da: ds = [ds[int(i * (len(ds) - 1) / (toi_da - 1))] for i in range(toi_da)]
    kh = [khoc(cv2.imread(p), *hn) for _, p in ds]
    kh = [k for k in kh if k is not None]
    return sum(kh) / len(kh) if len(kh) >= 5 else None


def cham(file, moi=True):
    rec, sk = doc(file)
    if not rec: return None
    thu = os.path.dirname(file); jpg = []
    for p in glob.glob(os.path.join(thu, "*.jpg")) + glob.glob(os.path.join(thu, "*.png")):
        try: jpg.append(float(os.path.basename(p)[:-4]))
        except ValueError: pass
    het = max([r["t"] for r in rec] + [t for t, *_ in sk] + jpg)   # trận dài tới ảnh ghi cuối
    ev_chet = sorted((t, ct) for t, k, ct in sk if k == "chet")
    t_chet = ev_chet[0][0] if ev_chet else None
    t_mat, bang_chet = None, ""
    if ev_chet:
        a_, _, b_ = ev_chet[0][1].partition("|"); bang_chet = b_
        try: t_mat = float(a_)
        except ValueError: t_mat = None
    t_thay = rec[-1]["t"]   # lần cuối biết vị trí (kể cả đoán)
    # NGHI GỤC NHẦM (16/12): "chet" mà SAU ĐÓ vẫn thấy mình đi (>= 5 khung có vị trí thật, dịch >= 0,5 ô) = mất dấu chứ chưa gục (lô tu4: 031053 HLM36, 030210 BLUEE)
    nham = False
    if t_chet is not None:
        sau = [r for r in rec if r["t"] > t_chet + 0.5 and not r.get("doan")]
        if len(sau) >= 5 and max(abs(r["toi"][0] - sau[0]["toi"][0]) + abs(r["toi"][1] - sau[0]["toi"][1]) for r in sau) >= 0.5: nham = True
    if t_chet is not None:   # "chet" ghi sau 3 s mất dấu (cũ); tool mới: chân dung khóc -> gục lúc ~ t_chet - 0,6 (3 khung khóc), không sớm hơn lúc mất dấu t_mat (có thể mất dấu lâu rồi mới gục); qua_lau: tới lúc mất dấu
        song = (max(t_mat, t_chet - 0.6) if bang_chet == "chan_dung" else t_mat) if t_mat is not None else t_chet - 3.0
    elif het - t_thay > 3.0:   # bản cũ chưa ghi "chet": mất dấu tới hết trận = chết
        song = t_thay; t_chet = t_thay + 3.0
        if het - t_thay > 10.0 and any(k == "mat_nhung_song" and t >= t_thay for t, k, _ in sk): nham = True   # tool mới: mất dấu > 10 s tới hết trận mà chân dung còn sống = chưa chắc gục, không chấm
    else: song = het
    guc_sua = ""
    if nham:   # chân dung khóc liền tới hết trận = chết thật (tool nhận nhầm mũ đỏ nick kia / máy làm "mình" nên còn vị trí đi lại) -> không phải gục nhầm, vẫn chấm
        kd = khoc_den_het(thu, (t_chet if t_chet is not None else t_thay) + 1.0)
        if kd is not None and kd >= 0.8: nham = False
        elif kd is not None:   # 17/12: chân dung (theo nền) KHÔNG khóc sau dòng chet = dòng chet sai (vd HLM36 Siêu Thiên Sứ: nao bỏ chân dung, luật mất dấu 3 s)
            try:
                from nhan_dien.chan_dung import chuoi_trang, luc_guc
                t_k = luc_guc(chuoi_trang(thu), (t_chet if t_chet is not None else t_thay) + 1.0)
            except Exception: t_k = None
            if t_k is not None: song = t_k; t_chet = t_k; guc_sua = f"chan dung: guc that {t_k:.1f}s (dong chet {ev_chet[0][0] if ev_chet else t_thay:.1f}s sai)"
            else: song = het; t_chet = None; guc_sua = f"chan dung: KHONG guc (dong chet {ev_chet[0][0] if ev_chet else t_thay:.1f}s sai)"
            nham = False
    ban = sorted({r.get("v", "cu") for r in rec})
    ket = dung = nguy = mu = yen = 0.0
    ds = [r for r in rec if r["t"] <= song]
    for a, b in zip(ds, ds[1:]):
        dt = min(b["t"] - a["t"], 0.5)
        if a.get("te") is not None and a.get("duong") is None and a.get("bb", 0) <= 0.30: ket += dt   # nhin4: lúc bị nhốt không tính kẹt
        if a.get("te") is not None and a["te"] < 0.5: nguy += dt
        if a.get("doan"): mu += dt
    # "dung": có đường mà 1 s không nhích 0,25 ô
    j = 0
    for i, r in enumerate(ds):
        if not r.get("duong") or r.get("doan"): continue
        while j < len(ds) and ds[j]["t"] < r["t"] + 1.0: j += 1
        if j >= len(ds): break
        q = ds[j]
        if abs(q["toi"][0] - r["toi"][0]) + abs(q["toi"][1] - r["toi"][1]) < 0.25 and q.get("duong"):
            dung += min((ds[i + 1]["t"] - r["t"]) if i + 1 < len(ds) else 0, 0.5)
    # "yen": giây đứng yên (1 s sau vẫn cách < 0,25 ô), bất kể có đường hay không (người dùng: đứng im dễ bị kill)
    j = 0
    for i, r in enumerate(ds):
        if r.get("doan"): continue
        while j < len(ds) and ds[j]["t"] < r["t"] + 1.0: j += 1
        if j >= len(ds): break
        q = ds[j]
        if abs(q["toi"][0] - r["toi"][0]) + abs(q["toi"][1] - r["toi"][1]) < 0.25:
            yen += min((ds[i + 1]["t"] - r["t"]) if i + 1 < len(ds) else 0, 0.5)
    dem = lambda k: sum(1 for t, kk, _ in sk if kk == k and t <= song + 0.5)
    chet_vi = ""
    if t_chet is not None:
        cuoi = [r for r in rec if r["t"] <= song]
        lc = cuoi[-1] if cuoi else None
        if any(k == "tu_nhot" and song - 4 <= t <= song + 0.5 for t, k, _ in sk): chet_vi = "bóng mình"
        elif any(k in ("kim", "nhot_het_kim") and song - 3 <= t <= song + 0.5 for t, k, _ in sk) or \
           any(r.get("bb", 0) > 0.30 for r in cuoi[-15:]): chet_vi = "nhốt"
        elif lc and lc.get("te") is not None and lc["te"] < 0.6: chet_vi = "nổ"
        elif lc and lc.get("doan"): chet_vi = "mù"
        else: chet_vi = "?"
    kq = {"song": round(song, 1), "het": round(het, 1), "ket": round(ket, 1), "dung": round(dung, 1), "nguy": round(nguy, 1),
          "mu": round(mu, 1), "buoc_mu": dem("mu"), "khien": dem("khien"), "kim": dem("kim"), "radar": dem("radar"),
          "chan": dem("chan"), "chet_vi": chet_vi, "ban": ",".join(ban), "yen": round(yen, 1),
          "dat": dem("dat_bong"), "nhat": dem("nhat"), "tu": dem("tu_nhot"),
          "le_khien": dem("le_ra_khien"), "kim_phi": dem("kim_khong_tieu")}
    kq["diem"] = round(100 * kq["song"] / max(kq["het"], 1) - 2 * kq["khien"], 1)
    kq["_t_chet"] = t_chet   # lúc "chet" quy về quy ước cũ (mất dấu + 3 s): cham_moi / cuu.tim_dot dùng song + 3 (16/12: dòng chet mới ghi lúc chân dung khóc, sớm hơn 3 s -> cửa sổ tìm bọt gục lệch -> chết gốc NA)
    kq["nham"] = nham   # True = nghi gục nhầm: không tính điểm (tóm tắt ghi NA, trung bình bỏ qua)
    kq["guc_sua"] = guc_sua   # 17/12: dòng chet sai đã được chân dung (theo nền) sửa: ghi chú cho tóm tắt
    kq["ket_qua"] = ("THUA" if t_chet is not None else ("HOA" if het >= KQ_HOA_S else "THANG")) if not nham else "NA"   # luật 45: sống hết giờ = HÒA
    kq["day"] = day_thong_ke(file)   # không vào bảng điểm; viet_tom_tat + `cham_diem.py --day` dùng
    if DIEM_DOI and moi:
        try: cham_moi(file, rec, sk, kq)
        except Exception as e:   # thiếu ảnh / hỏng mẫu: cột cũ vẫn có
            for c in COT_MOI + (COT_DOT2 if DO_DOT2 else []): kq[c] = "NA"
            kq["chet_goc"] = f"NA ({type(e).__name__}: {e})"
    return kq


# ======================= ĐỢT 1A: chấm song song (điểm mới, trúng, ai cứu, húc, trượt, 10 s trước chết) =======================
CT_DIEM = "diem_moi-v1"   # phiên bản công thức điểm mới
COT_MOI = ["diem_moi", "khoang", "T", "t_sach", "trung", "cuu_kim", "cuu_khien", "cuu_pet", "roi_thu", "cuu_khong_ro", "guc", "nghi",
           "superman_s", "huc", "huc_s", "dung_vo_ich_s", "truot", "mu_s", "dat_thay", "nhat_that", "soi_ok", "chet_goc",
           "trung_dau", "dang_lam", "ly_do"]   # 3 cột cuối: lần TRÚNG ĐẦU (giây + nguồn), việc lúc đó, kẹt / né muộn / trượt (16/12)
COT_DOT2 = ["yen_pct", "bong_phut", "bong_30s", "toi_dat_med", "toi_dat_p90", "dat_dau_s", "gian_dat_med"]   # đợt 2a bước 0 (DO_DOT2): chỉ số năng suất / đứng yên
# LUẬT 45 (NGUOI_DUNG_CHOT 44, 45; 17/12/2026, mốc tu18): so bản bằng SỐ LẦN DÍNH DAME + GIÂY TRÚNG ĐẦU, không bằng sống bao lâu (pet cứu 60 % hên xui)
COT_45 = ["ket_qua", "dinh", "dinh_phut", "diem_dinh", "trung_dau_s", "dinh_truoc_guc", "khien_hud"]
KQ_HOA_S = 175.0    # còn sống tới lúc ảnh cuối >= 175 s = hết giờ (giới hạn 3:00, ảnh cuối ~189–191 s) = HÒA; sống mà hết sớm hơn = THẮNG (máy chết hết)
DINH_MAU_S = 30.0   # mẫu số dính/phút tối thiểu 30 s (gục quá sớm không làm số nổ tung)
MOI_TEN = {"kim": "cuu_kim", "khien": "cuu_khien", "pet": "cuu_pet", "thu": "roi_thu", "bot_khong_ro": "cuu_khong_ro", "guc": "guc"}


def _anh_dir(file):
    return os.path.dirname(file)


def _giay(ten):
    """tên thư mục YYYYMMDD_HHMMSS_... -> giây (để so lệch giờ giữa 2 nick), None nếu sai dạng"""
    import datetime
    try: return datetime.datetime.strptime(os.path.basename(ten.rstrip("/"))[:15], "%Y%m%d_%H%M%S").timestamp()
    except ValueError: return None


LECH_GHEP_S = 5   # 2 nick cùng trận: tên thư mục có thể lệch 1–2 s (16/12)


RIENG_TAT_CA = False   # --rieng trên dòng lệnh: mọi thư mục coi là phòng riêng (tap1)
_RIENG_NHO = {}


def _la_rieng(thu):
    """thư mục trận do chế độ `chay.py tap1` (mục 34: mỗi nick 1 phòng riêng, không cùng trận với nick kia): dòng đầu lenh.jsonl có lo.lenh = tap1
    (hoặc cờ --rieng). Lượt riêng KHÔNG ghép với nick kia, không có nguồn "bóng nick kia"."""
    if RIENG_TAT_CA: return True
    thu = thu.rstrip("/")
    if not os.path.isabs(thu): thu = os.path.join(GHI, thu)
    if thu in _RIENG_NHO: return _RIENG_NHO[thu]
    r = False
    try:
        with open(os.path.join(thu, "lenh.jsonl")) as f: r = (json.loads(f.readline()).get("lo") or {}).get("lenh") == "tap1"
    except (OSError, ValueError): pass
    _RIENG_NHO[thu] = r
    return r


def _nick_ten(ten):
    b = os.path.basename(ten.rstrip("/"))
    return "bluee" if "_bluee" in b else ("hlm36" if "_hlm36" in b else None)


def ghep_luot(tens):
    """ghép tên thư mục 2 nick thành lượt theo giờ GẦN NHẤT (lệch <= LECH_GHEP_S s, mỗi thư mục chỉ 1 lần, cùng phần đuôi sau tên nick).
    Trả {tên: khoá lượt (YYYYMMDD_HHMMSS của thư mục sớm hơn trong cặp; thư mục lẻ thì giờ của chính nó)}"""
    tens = [os.path.basename(t.rstrip("/")) for t in tens]
    kq = {t: t[:15] for t in tens}
    bl = [t for t in tens if _nick_ten(t) == "bluee"]; hl = [t for t in tens if _nick_ten(t) == "hlm36"]
    cap = []
    for t in tens:   # tap1 (phòng riêng): khoá lượt = giờ + nick (2 nick bắt đầu cùng giây vẫn là 2 lượt)
        if _la_rieng(t): kq[t] = t[:15] + "_" + (_nick_ten(t) or "?")
    bl = [t for t in bl if not _la_rieng(t)]; hl = [t for t in hl if not _la_rieng(t)]
    for a in bl:
        for b in hl:
            ta, tb = _giay(a), _giay(b)
            if ta is None or tb is None or a.split("_bluee", 1)[1] != b.split("_hlm36", 1)[1]: continue
            if abs(ta - tb) <= LECH_GHEP_S: cap.append((abs(ta - tb), a, b))
    da, db = set(), set()
    for _, a, b in sorted(cap):
        if a in da or b in db: continue
        da.add(a); db.add(b); kq[a] = kq[b] = min(a[:15], b[:15])
    return kq


def _ban_dong_doi(thu):
    """thư mục trận của nick kia (giờ gần nhất, lệch <= LECH_GHEP_S s, khác tên nick) hoặc None"""
    thu = thu.rstrip("/"); b = os.path.basename(thu); d = os.path.dirname(thu)
    if _la_rieng(thu): return None   # tap1: nick kia ở phòng khác, không có bóng chung
    for a, c in (("_bluee", "_hlm36"), ("_hlm36", "_bluee")):
        if a in b:
            q = os.path.join(d, b.replace(a, c))   # khớp đúng tên: nhanh nhất
            if os.path.isdir(q): return q
            dau, duoi = b.split(a, 1)
            ta = _giay(b)
            if ta is None: return None
            tot = None
            for x in glob.glob(os.path.join(d, "*" + c + duoi)):
                tx = _giay(x)
                if tx is not None and abs(tx - ta) <= LECH_GHEP_S and (tot is None or abs(tx - ta) < tot[0]): tot = (abs(tx - ta), x)
            return tot[1] if tot else None
    return None


def _truot(ds):
    """lần vượt ô dừng / rẽ > 0,3 ô. Đi theo từng đoạn thẳng (cùng trục, cùng chiều, tổng >= 0,6 ô). Hết đoạn (dừng hoặc đổi hướng): ô đích =
    ô cuối của đoạn thẳng đầu của `duong` ở khung ~0,3–0,6 s TRƯỚC khi hết đoạn (lúc đó bot còn đang đi theo kế hoạch đó); vượt = chân đã qua
    tâm ô đích dọc hướng cũ bao xa (tâm ô: x = c + 0,53, y = r + 0,47: gia_lap/THIET_KE.md). Danh sách [(t, ô đích, vượt)]"""
    kq = []; run = []   # run: các khung của đoạn thẳng hiện tại [(rec, trục, dấu)]
    def ket(run):
        if len(run) < 3: return
        ax, sg = run[0][1], run[0][2]
        tong = abs(run[-1][0]["toi"][ax] - run[0][0]["toi"][ax])
        if tong < 0.6: return
        tcuoi = run[-1][0]["t"]
        cu = [r for r, _, _ in run if tcuoi - 0.6 <= r["t"] <= tcuoi - 0.3 and r.get("duong")]
        if not cu: return
        pa = cu[-1]; o = (int(pa["toi"][0]), int(pa["toi"][1])); thang = None
        for c in pa["duong"]:
            d = (c[0] - o[0], c[1] - o[1])
            if d == ((sg, 0) if ax == 0 else (0, sg)): thang = c; o = tuple(c)
            else: break
        if thang is None: return
        tam = (thang[0] + 0.53, thang[1] + 0.47)[ax]
        if (tam - pa["toi"][ax]) * sg < -0.2: return   # đích ở sau lưng (kế hoạch đã đổi)
        vuot = (run[-1][0]["toi"][ax] - tam) * sg
        if vuot > 0.3: kq.append((round(tcuoi, 2), tuple(thang), round(vuot, 2)))
    for a, b in zip(ds, ds[1:]):
        dt = b["t"] - a["t"]
        if not 0.04 <= dt <= 0.3 or a.get("doan") or b.get("doan"):
            ket(run); run = []; continue
        dx, dy = b["toi"][0] - a["toi"][0], b["toi"][1] - a["toi"][1]
        if max(abs(dx), abs(dy)) < 0.08: ket(run); run = []; continue
        ax = 0 if abs(dx) >= abs(dy) else 1; sg = 1 if (dx, dy)[ax] > 0 else -1
        if run and (run[0][1], run[0][2]) != (ax, sg): ket(run); run = []
        if not run: run = [(a, ax, sg)]
        run.append((b, ax, sg))
    ket(run)
    return kq


def _doan_chay(flags, dt_gop=0.6):
    """flags: [(t, dt, co)] -> [(t0, t1)] các đoạn liên tiếp có cờ (đứt <= dt_gop)"""
    kq = []; cur = None
    for t, dt, co in flags:
        if not co: continue
        if cur and t - cur[1] <= dt_gop: cur[1] = t + dt
        else:
            if cur: kq.append(tuple(cur))
            cur = [t, t + dt]
    if cur: kq.append(tuple(cur))
    return kq


def chet_goc(rec, sk, t_hit, dat_cua_ban=()):
    """nguyên nhân gốc của lần gục (bọt đầu tiên của đợt cuối, t_hit): chuỗi ngắn "nguồn / cách". nguồn: bóng mình | bóng bạn | máy hoặc chưa rõ.
    cách: kẹt (không có đường trong vùng nổ) | né muộn (nổ < 0,5 s) | không thấy bóng (không bóng nào cùng hàng / cột trong 3,5 s) |
    trượt (vượt ô dừng ngay trước) | nhốt lúc hết Kim"""
    tr = [r for r in rec if t_hit - 3.5 <= r["t"] <= t_hit]
    if not tr: tr = [r for r in rec if r["t"] <= t_hit + 0.2][-8:]   # không có khung trong cửa sổ (mất dấu lâu): lấy vài khung cuối còn trước đó
    if not tr: return "NA"
    cuoi = tr[-1]; c = (int(cuoi["toi"][0]), int(cuoi["toi"][1]))
    nguon = "may/chua ro"
    for t, k, ct in sk:   # bóng mình đặt cách 2,3–4 s trước, cùng hàng / cột
        if k == "dat_bong" and 2.2 <= t_hit - t <= 4.2:
            m = re.findall(r"\d+", ct)
            if len(m) >= 2 and (int(m[0]) == c[0] or int(m[1]) == c[1]): nguon = "bong minh"
    if nguon != "bong minh":
        for t, o in dat_cua_ban:
            if 2.0 <= t_hit - t <= 4.5 and (o[0] == c[0] or o[1] == c[1]): nguon = "bong ban"
    cach = []
    thay = any(b[0] == c[0] or b[1] == c[1] for r in tr for b in r.get("bong", []))
    if not thay: cach.append("khong thay bong cung hang/cot")
    if any(r.get("duong") is None and r.get("te") is not None for r in tr[-12:]): cach.append("ket (khong co duong)")
    if any(r.get("te") is not None and r["te"] < 0.5 for r in tr[-12:]): cach.append("ne muon")
    tru = _truot([r for r in rec if t_hit - 2.0 <= r["t"] <= t_hit + 0.2])
    if tru: cach.append("truot %.2f o" % tru[-1][2])
    if any(k in ("nhot_het_kim",) and t_hit - 0.5 <= t <= t_hit + 6 for t, k, _ in sk): cach.append("het Kim")
    return nguon + ": " + (", ".join(cach) if cach else "khong ro")


def _phan_vi(xs, q):
    """phân vị q (0..1) của list số (nội suy gần nhất); [] -> None"""
    if not xs: return None
    xs = sorted(xs); return xs[min(len(xs) - 1, int(round(q * (len(xs) - 1))))]


def giay_toi_o_dat(ds, dat):
    """ĐỢT 2a bước 0: với mỗi lệnh đặt bóng (giây, (cột, hàng)), số giây từ lúc chân VÀO ô đặt lần cuối (khung đầu của dãy khung liền nhau, cách <= 0,5 s, cùng ô int(toi))
    tới lúc có lệnh đặt. Gồm cả lúc đứng chờ đủ điều kiện (chưa tách rieng). Trả [(giây đặt, ô, giây)]; khung không thấy mình ở ô đó thì bỏ."""
    kq = []
    for t, o in dat:
        cs = [r for r in ds if r["t"] <= t + 1e-6 and not r.get("doan")]
        if not cs or (int(cs[-1]["toi"][0]), int(cs[-1]["toi"][1])) != o or t - cs[-1]["t"] > 0.6: continue
        t0 = cs[-1]["t"]; prev = cs[-1]["t"]
        for r in reversed(cs[:-1]):
            if (int(r["toi"][0]), int(r["toi"][1])) != o or prev - r["t"] > 0.5: break
            t0 = r["t"]; prev = r["t"]
        kq.append((round(t, 2), o, round(t - t0, 2)))
    return kq


def chi_so_dot2(ds, dat, kq, t_dau):
    """ĐỢT 2a bước 0: % thời gian đứng yên (yen / (sống − t_dau)), bóng đặt / phút, bóng đặt trong 30 s đầu, trung vị / p90 giây từ lúc tới ô đặt → đặt"""
    thoi = max(kq["song"] - t_dau, 1.0)
    dd = []
    for t, ct in dat:
        mm = re.findall(r"\d+", ct)
        if len(mm) >= 2: dd.append((t, (int(mm[0]), int(mm[1]))))
    td = giay_toi_o_dat(ds, dd)
    xs = [x[2] for x in td]
    med, p90 = _phan_vi(xs, 0.5), _phan_vi(xs, 0.9)
    ts = sorted(t for t, _ in dd)
    gian = _phan_vi([b - a for a, b in zip(ts, ts[1:])], 0.5)   # trung vị giây giữa 2 lệnh đặt liên tiếp (nhịp farm)
    return {"dat_dau_s": "NA" if not ts else round(ts[0], 1), "gian_dat_med": "NA" if gian is None else round(gian, 1), "yen_pct": round(100 * kq["yen"] / thoi, 1), "bong_phut": round(60 * len(dat) / thoi, 2), "bong_30s": sum(1 for t, _ in dat if t <= 30.0),
            "toi_dat_med": "NA" if med is None else round(med, 2), "toi_dat_p90": "NA" if p90 is None else round(p90, 2), "_toi_dat": td}


def cham_moi(file, rec, sk, kq):
    """cột điểm mới + danh sách sự kiện trúng (kq["_dot"], kq["_sp"], kq["_thu"], kq["_truot"], kq["_huc"]) cho --tom_tat"""
    from nhan_dien import cuu
    thu = _anh_dir(file)
    t_guc = None if kq.get("_t_chet") is None else kq["song"] + 3.0   # quy ước cũ của cuu.tim_dot: bọt gục quanh t_guc - 3 = lúc gục (không dùng thẳng t của dòng chet: chân dung khóc ghi sớm hơn 3 s)
    kh = cuu.doc_khung_anh(thu, rec)
    if not kh: return {c: "NA" for c in COT_MOI + (COT_DOT2 if DO_DOT2 else [])}
    t_dau = max(0.0, min([kh[0]["t"], rec[0]["t"]] + [t for t, k, _ in sk if k == "mu"]))
    het = kq["het"]; T = max(het - t_dau, 1.0)
    chat = cuu.moc_moi(thu)   # 17/12: mốc mới (game 3.0.0 / Xứ Kẹo): mặt nạ hồng chặt + pet có S = chắc
    sp = cuu.tim_superman([k for k in kh if t_guc is None or k["t"] <= t_guc])
    dot = cuu.tim_dot(kh, sk, t_guc, chat=chat, sp=sp if chat else ())
    thu_r = cuu.tim_mat_thu([r for r in rec if t_guc is None or r["t"] <= t_guc])
    for x in thu_r:   # lúc trúng tia thật sớm hơn lúc hết chậm 1–2 s (nhấp nháy ~1 s): lấy khung đầu có tia trên chân (te <= 0,05) trong 3 s trước, không có thì trừ 1,5 s
        tr = [r["t"] for r in rec if x["t"] - 3.0 <= r["t"] <= x["t"] and r.get("te") is not None and r["te"] <= 0.05]
        x["t"] = round(min(tr) if tr else max(x["t"] - 1.5, 0.0), 2)
    for x in thu_r: dot.append({"t": x["t"], "t_den": x["t"], "loai": "thu", "nghi": True, "bot_s": 0.0, "mag": 0, "vang": 0,
                                "ghi_chu": "toc %.1f -> %.1f o/s" % (x["toc_cham"], x["toc_nhanh"])})
    dot.sort(key=lambda d: d["t"])
    # 17/12: dùng TỔNG khiên tụt trên HUD để tìm lại vòng thiếu (không gán giờ theo lúc số đổi: HUD 3.0.0 cập nhật chậm): khiên chắc ít hơn HUD thì nâng
    # các vòng khiên NGHI (mạnh nhất trước) thành chắc; còn thiếu thì `diem_45` vẫn cộng đủ theo tổng HUD (khien = max(vòng, HUD))
    dead = kq.get("_t_chet") is not None and not kq.get("nham")
    hud = khien_hud(thu, (kq["song"] + 3.0) if dead else None)
    kq["_hud"] = hud
    if chat and hud:
        thieu = hud - sum(1 for d in dot if d["loai"] == "khien" and not d["nghi"])
        for d in sorted([d for d in dot if d["loai"] == "khien" and d["nghi"]], key=lambda d: -d["mag"])[:max(thieu, 0)]:
            d["nghi"] = False; d["ghi_chu"] = (d.get("ghi_chu", "") + "; nang theo HUD").lstrip("; ")
        thieu = hud - sum(1 for d in dot if d["loai"] == "khien" and not d["nghi"])
        if thieu > 0:   # vẫn thiếu: tìm vòng XANH (Khiên tự động xanh) chưa nhận
            dot.extend(cuu.vong_xanh_thieu(kh, dot, thieu, t_guc)); dot.sort(key=lambda d: d["t"])
    chac = [d for d in dot if not d["nghi"]]; nghi = [d for d in dot if d["nghi"]]
    t_a = min([d["t"] for d in chac], default=het); t_b = min([d["t"] for d in dot], default=het)
    t_a, t_b = min(t_a, het), min(t_b, het)
    d_moi = 100 * (t_a - t_dau) / T; d_min = 100 * (t_b - t_dau) / T
    m = {c: 0 for c in COT_MOI}
    for d in chac: m[MOI_TEN[d["loai"]]] += 1
    m["trung"] = sum(m[v] for v in MOI_TEN.values())
    m["nghi"] = len(nghi)
    m["diem_moi"] = round(d_moi, 1); m["T"] = round(T, 1); m["t_sach"] = round(t_a - t_dau, 1)
    m["khoang"] = f"{d_min:.1f}–{d_moi:.1f}" if nghi and d_min < d_moi - 0.05 else f"{d_moi:.1f}"
    m["superman_s"] = round(sum(b - a for a, b in sp), 1)
    ds = [r for r in rec if r["t"] <= kq["song"]]
    # húc: đi mà 1 s sau không nhích 0,25 ô; chạy theo cửa sổ 1 s như "dung"
    cờ = []; j = 0
    for i, r in enumerate(ds):
        if not r.get("duong") or r.get("doan"): continue
        while j < len(ds) and ds[j]["t"] < r["t"] + 1.0: j += 1
        if j >= len(ds): break
        q = ds[j]
        nhich = abs(q["toi"][0] - r["toi"][0]) + abs(q["toi"][1] - r["toi"][1]) >= 0.25
        cờ.append((r["t"], min((ds[i + 1]["t"] - r["t"]) if i + 1 < len(ds) else 0, 0.5), (not nhich) and bool(q.get("duong"))))
    huc = [(a, b) for a, b in _doan_chay(cờ) if b - a >= 0.4]
    m["huc"] = len(huc); m["huc_s"] = round(sum(b - a for a, b in huc), 1)
    # đứng vô ích: yên liền > 1 s, không nguy (te None), không nhốt, không V (kinh_soi), việc không phải "ne"
    kv = [t for t, k, ct in sk if k == "kinh_soi"]
    cờ2 = []; j = 0
    for i, r in enumerate(ds):
        if r.get("doan"): continue
        while j < len(ds) and ds[j]["t"] < r["t"] + 1.0: j += 1
        if j >= len(ds): break
        q = ds[j]
        yen = abs(q["toi"][0] - r["toi"][0]) + abs(q["toi"][1] - r["toi"][1]) < 0.25
        ok = yen and r.get("te") is None and r.get("viec") not in ("ne", "kinh_soi", "ket") and r.get("bb", 0) <= 0.30 and not any(abs(r["t"] - t) < 1.2 for t in kv)
        cờ2.append((r["t"], min((ds[i + 1]["t"] - r["t"]) if i + 1 < len(ds) else 0, 0.5), ok))
    dv = [(a, b) for a, b in _doan_chay(cờ2, 0.3) if b - a > 1.0]
    m["dung_vo_ich_s"] = round(sum(b - a for a, b in dv), 1)
    tru = _truot(ds); m["truot"] = len(tru)
    m["mu_s"] = round(kq["mu"] + max(0.0, rec[0]["t"] - t_dau), 1)
    # đặt / nhặt / soi
    dat = [(t, ct) for t, k, ct in sk if k == "dat_bong" and t <= kq["song"] + 0.5]
    thay = 0
    for t, ct in dat:
        mm = re.findall(r"\d+", ct)
        if len(mm) < 2: continue
        o = (int(mm[0]), int(mm[1]))
        if any(t + 0.1 <= r["t"] <= t + 2.9 and any(abs(b[0] - o[0]) + abs(b[1] - o[1]) <= 1 for b in r.get("bong", [])) for r in rec): thay += 1
    m["dat_thay"] = f"{thay}/{len(dat)}" if dat else "NA"
    m["nhat_that"] = kq["nhat"] if kq["nhat"] or dat else "NA"
    m["soi_ok"] = sum(1 for t, k, _ in sk if k == "kinh_soi" and _ == "xong")
    if DO_DOT2: m.update(chi_so_dot2(ds, dat, kq, t_dau))
    # nguồn bóng bạn (đặt của nick kia, cùng đồng hồ trận ± vài trăm ms) và gốc lần gục
    ban = []
    q = _ban_dong_doi(thu)
    if q and os.path.exists(os.path.join(q, "quyet_dinh.txt")):
        _, sk2 = doc(os.path.join(q, "quyet_dinh.txt"))
        for t, k, ct in sk2:
            mm = re.findall(r"\d+", ct) if k == "dat_bong" else []
            if len(mm) >= 2: ban.append((t, (int(mm[0]), int(mm[1]))))
    g = [d for d in dot if d["loai"] == "guc"]
    if g: m["chet_goc"] = chet_goc(rec, sk, g[0]["t"], ban)
    elif t_guc is None: m["chet_goc"] = "khong chet"
    else:   # không có bọt loại "guc" (bọt gục bị xếp Kim / chưa rõ vì Kim bấm đè, hoặc ảnh thiếu): lấy bọt cuối còn sát lúc gục, không có thì ước = song - 1 s; đánh dấu "~"
        gan = [d for d in dot if d["loai"] in ("kim", "bot_khong_ro", "pet") and d["t"] <= kq["song"] + 0.5 and d["t_den"] >= kq["song"] - 3.0]
        t_h = gan[-1]["t"] if gan else max(kq["song"] - 1.0, 0.0)
        m["chet_goc"] = "~" + chet_goc(rec, sk, t_h, ban) + (f" [bot {gan[-1]['loai']}]" if gan else " [uoc luong]")
    kq["_rec"] = rec; kq["_sk"] = sk; kq["_chu"] = doc_chu(file); kq["_dot"] = dot; kq["_sp"] = sp; kq["_truot"] = tru; kq["_huc"] = huc; kq["_t_dau"] = t_dau; kq["_ban"] = ban
    if chac:
        m["trung_dau"], m["dang_lam"], m["ly_do"] = trung_dau_chi_tiet(rec, sk, chac[0], ban)
        kq["_nguon"] = nguon_trung(rec, sk, chac[0]["t"], ban)[0]
    else: m["trung_dau"] = m["dang_lam"] = m["ly_do"] = "khong trung"; kq["_nguon"] = "khong trung"
    for c in COT_MOI + (COT_DOT2 if DO_DOT2 else []): kq[c] = m[c]
    if kq.get("nham"):   # nghi gục nhầm: không tính điểm (cột điểm = NA, tóm tắt / trung bình bỏ qua)
        kq["diem_moi"] = kq["khoang"] = "NA"; kq["chet_goc"] = m["chet_goc"] = "NGHI GUC NHAM (mat dau roi lai thay minh di)"
    if DO_DOT2: kq["_toi_dat"] = m["_toi_dat"]
    diem_45(thu, kq, m, t_dau, T, t_a, het)
    return m


def khien_hud(thu, t_den=None, n=8):
    """số Khiên tự động ĐÃ BẬT theo số xN ô 5 (17/12: bỏ ô 6 khiên đôi, tối đa 2; chỉ ảnh PNG; `doc_so_khien.doc_so`: ô 5 <= 2, ô khác món (Đinh x3...) đọc None):
    trung vị n khung PNG đầu − trung vị n khung PNG cuối (<= t_den). None = không đọc được. HUD 3.0.0 vẽ lại số CHẬM (đo 17/12 HLM36 100701:
    khiên bật 50,5 s / 101,1 s, số tụt lúc bấm Radar kế 65,3 s / 125,7 s) nên chỉ dùng TỔNG, không dùng giờ."""
    try:
        import cv2
        from nhan_dien.doc_so_khien import doc_so
    except ImportError: return None
    ps = []
    for f in os.listdir(thu):
        if f[:1].isdigit() and f.endswith(".png"):
            try: t = float(f[:-4])
            except ValueError: continue
            if t >= 1.0 and (t_den is None or t <= t_den): ps.append((t, os.path.join(thu, f)))
    ps.sort()
    if len(ps) < 2 * n: return None
    def tv(ds, o):
        v = sorted(x for x in (doc_so(cv2.imread(p), o) for _, p in ds) if x is not None)
        return v[len(v) // 2] if len(v) >= n // 2 else None
    # 17/12 (NGUOI_DUNG_CHOT 45): CHỈ Khiên tự động XANH (ô 5, tối đa 2) có tác dụng; Khiên tự động đôi (ô 6, đỏ-vàng, cần người yêu cùng đội) không tính, bỏ
    a, b = tv(ps[:n], 5), tv(ps[-n:], 5)
    return min(2, max(0, a - b)) if a is not None and b is not None else None


def diem_45(thu, kq, m, t_dau, T, t_a, het):
    """LUẬT 45 (17/12): ket_qua THUA / HOA / THANG; dinh = số lần DÍNH DAME chắc (khiên + pet + Kim + rơi thú + gục; khiên = max(vòng răng cưa chắc,
    số Khiên tự động tụt trên HUD)); dinh_phut = dinh / phút đã sống (mẫu số >= DINH_MAU_S); diem_dinh = 100 / (1 + dinh_phut) (0 dính = 100,
    1 / phút = 50, 2 / phút = 33); trung_dau_s = giây tới lần trúng chắc đầu (không trúng = T); dinh_truoc_guc = dính trước lần gục (sống = "-")."""
    dead = kq.get("_t_chet") is not None and not kq.get("nham")
    kh = kq["_hud"] if "_hud" in kq else khien_hud(thu, (kq["song"] + 3.0) if dead else None)
    khien = max(m["cuu_khien"], kh or 0)
    dinh = m["trung"] - m["cuu_khien"] + khien + (1 if dead and not m["guc"] else 0)   # gục mà bọt gục không nhận ra (Kim đè / thiếu ảnh) vẫn là 1 lần dính
    t_song = max((min(kq["song"], het) if dead else het) - t_dau, DINH_MAU_S)
    dp = dinh / (t_song / 60.0)
    kq["dinh"] = dinh; kq["dinh_phut"] = round(dp, 2); kq["diem_dinh"] = round(100.0 / (1.0 + dp), 1)
    kq["trung_dau_s"] = round(t_a - t_dau, 1); kq["khien_hud"] = "NA" if kh is None else kh
    kq["dinh_truoc_guc"] = (dinh - 1) if dead else "-"
    if kq.get("nham"):
        for c in ("dinh", "dinh_phut", "diem_dinh", "dinh_truoc_guc"): kq[c] = "NA"


NHOM_VIEC = {"dat": "farm", "toi_dat": "farm", "nhat": "farm", "day": "farm", "kinh_soi": "farm", "ne": "ne", "ket": "ne", "yen": "dung", "lac": "dung", "tuan": "di", "vong": "di"}


def nguon_trung(rec, sk, t_hit, ban=()):
    """nguồn của lần trúng ở t_hit (lúc bọt / vòng khiên hiện = lúc tia chạm): bóng mình | bóng nick kia | dây chuyền | bóng máy | không rõ.
    Bóng nổ ~3 s sau khi đặt (CO_CHE); bọt / vòng khiên hiện chậm ~0,5 s (đo 16/12 trên lô tu3–tu5: đỉnh t_hit - t_đặt = 3,5 s): đặt cách t_hit 3,0–4,0 s, cùng hàng / cột, cách <= 5 ô = trực tiếp; đặt cách 0,3–3,0 s = nổ sớm hơn lịch = dây chuyền (kèm chủ).
    Không có bóng nào của mình / nick kia khớp: có bóng (rec["bong"]) cùng hàng / cột trong 4 s trước = bóng máy, không có = không rõ. Trả (nguồn, chi tiết)."""
    tr = [r for r in rec if r["t"] <= t_hit + 0.1]
    if not tr: return "khong ro", ""
    r0 = tr[-1]; c = (int(r0["toi"][0]), int(r0["toi"][1]))
    cung = lambda o: (o[0] == c[0] or o[1] == c[1]) and abs(o[0] - c[0]) + abs(o[1] - c[1]) <= 5
    mine = []
    for t, k, ct in sk:
        if k == "dat_bong":
            m = re.findall(r"\d+", ct)
            if len(m) >= 2: mine.append((t, (int(m[0]), int(m[1]))))
    def thu(ds, lo, hi): return sorted([(abs(t_hit - t - 3.5), t, o) for t, o in ds if lo <= t_hit - t <= hi and cung(o)])
    a = thu(mine, 3.0, 4.0)
    if a: return "bong minh", f"đặt {a[0][1]:.1f}s ô {a[0][2]}"
    b = thu(ban, 3.0, 4.0)
    if b: return "bong nick kia", f"đặt {b[0][1]:.1f}s ô {b[0][2]}"
    cm = thu(mine, 0.3, 3.0); cb = thu(ban, 0.3, 3.0)
    if cm or cb:
        x = (cm or cb)[0]
        return "day chuyen", f"bóng {'mình' if cm else 'nick kia'} đặt {x[1]:.1f}s ô {x[2]}"
    if any(cung(tuple(b)) for r in rec if t_hit - 4.0 <= r["t"] <= t_hit for b in r.get("bong", [])): return "bong may", ""
    return "khong ro", ""


def trung_dau_chi_tiet(rec, sk, d, ban):
    """lần trúng đầu d (dict của cuu.tim_dot): (chuỗi "T s loại: nguồn", việc lúc đó, kẹt / né muộn / trượt)"""
    t_hit = d["t"]
    nguon, ct = nguon_trung(rec, sk, t_hit, ban)
    tr = [r for r in rec if t_hit - 3.5 <= r["t"] <= t_hit + 0.1]
    cach = []
    if any(r.get("duong") is None and r.get("te") is not None for r in tr[-12:]): cach.append("ket")
    if any(r.get("te") is not None and r["te"] < 0.5 for r in tr[-12:]): cach.append("ne muon")
    if _truot([r for r in rec if t_hit - 2.0 <= r["t"] <= t_hit + 0.2]): cach.append("truot")
    vs = []   # việc trong 2 s trước, gộp liên tiếp
    for r in rec:
        if t_hit - 2.0 <= r["t"] <= t_hit + 0.1:
            v = r.get("viec", "?")
            if not vs or vs[-1] != v: vs.append(v)
    gan = [r for r in rec if t_hit - 0.8 <= r["t"] <= t_hit + 0.1]
    nhom = NHOM_VIEC.get(gan[-1].get("viec", "?"), "khac") if gan else "?"
    return f"{t_hit:.1f}s {LOAI_VI[d['loai']]}: {nguon}", f"{nhom} ({'>'.join(vs[-4:]) or '?'})", ", ".join(cach) or "-"


def muoi_giay_truoc(rec, chu, t_hit, cua_so=10.0):
    """tóm tắt dòng chữ trong `cua_so` s trước t_hit (chu = doc_chu): gộp dòng cùng mẫu (bỏ số, ô, ngoặc) thành "×n"; kèm đếm việc và số bóng tối đa"""
    gop = []
    for t, tx in chu:
        if not t_hit - cua_so <= t <= t_hit + 0.2: continue
        tx = re.sub(r"\s*\([\d.]+s\)\s*$", "", tx)   # bỏ đuôi "(12.3s)"
        mau = re.sub(r"[\[\(][^\]\)]*[\]\)]", "()", re.sub(r"\d+(\.\d+)?", "#", tx))
        if gop and gop[-1][0] == mau: gop[-1][2] += 1; gop[-1][3] = t
        else: gop.append([mau, t, 1, t, tx])
    ds = [r for r in rec if t_hit - cua_so <= r["t"] <= t_hit + 0.2]
    viec = {}
    for r in ds: viec[r.get("viec", "?")] = viec.get(r.get("viec", "?"), 0) + 1
    tv = max((len(r.get("bong", [])) for r in ds), default=0)
    out = [f"{g[1]:.1f}s {g[4]}" + (f" (x{g[2]} tới {g[3]:.1f}s)" if g[2] > 1 else "") for g in gop]
    return out, viec, tv


COT = ["diem", "song", "het", "chet_vi", "ket", "dung", "yen", "nguy", "mu", "khien", "kim", "radar", "chan", "dat", "nhat", "tu", "le_khien", "kim_phi", "ban"]


def bang(ds):
    moi = DIEM_DOI and any("diem_moi" in kq for _, kq in ds)
    cot = COT + (COT_MOI + (COT_DOT2 if DO_DOT2 else []) + COT_45 if moi else [])   # COT_45 (luật 45, 17/12) nối cuối
    s = "| trận | " + " | ".join(cot) + " |\n|" + "---|" * (len(cot) + 1) + "\n"
    for ten, kq in ds: s += f"| {ten} | " + " | ".join(str(kq.get(c, "NA")) for c in cot) + " |\n"
    return s


LOAI_VI = {"kim": "Kim", "khien": "khien (vong rang cua)", "pet": "pet (bot ngan + cau vang)", "thu": "roi thu", "bot_khong_ro": "bot khong ro", "guc": "GUC"}


def _nick(ten): return "BLUEE" if "bluee" in ten else ("HLM36" if "hlm36" in ten else ten)


def lo_moi_nhat(n=None):
    """n trận mới nhất (cùng tiền tố giờ) trong GHI; mỗi trận 2 thư mục nick"""
    n = n or int(os.environ.get("SO_TRAN", str(SO_TRAN_MAC_DINH)))
    ds = [d for d in sorted(glob.glob(os.path.join(GHI, "*"))) if os.path.exists(os.path.join(d, "quyet_dinh.txt"))]
    gh = ghep_luot(ds)
    gio = sorted(set(gh.values()))[-n:]
    return [d for d in ds if gh[os.path.basename(d)] in gio]


def chi_so_lo(ds):
    """ĐỢT 2a bước 0: bảng chỉ số lô theo nick + cả lô (trung bình % đứng yên / bóng mỗi phút / bóng 30 s đầu; trung vị + p90 giây tới ô → đặt gộp mọi lần đặt)"""
    L = ["", "## Chỉ số năng suất của lô (đợt 2a bước 0; mốc để so các lô sau)", "",
         "| nhóm | lượt | % đứng yên TB | bóng/phút TB | bóng 30 s đầu TB | quả đầu TB (s) | giữa 2 quả med TB (s) | số lần đặt đo được | tới ô→đặt med (s) | p90 (s) |", "|---|---|---|---|---|---|---|---|---|---|"]
    nhom = [("BLUEE", [kq for t, kq in ds if "bluee" in t]), ("HLM36", [kq for t, kq in ds if "hlm36" in t]), ("cả lô", [kq for t, kq in ds])]
    for ten, l in nhom:
        l = [kq for kq in l if isinstance(kq.get("yen_pct"), (int, float))]
        if not l: continue
        tb = lambda k: round(sum(kq[k] for kq in l) / len(l), 2)
        xs = [x[2] for kq in l for x in kq.get("_toi_dat", [])]
        med, p90 = _phan_vi(xs, 0.5), _phan_vi(xs, 0.9)
        n = lambda k: [kq[k] for kq in l if isinstance(kq.get(k), (int, float))]
        mt = lambda k: round(sum(n(k)) / len(n(k)), 1) if n(k) else "NA"
        L.append(f"| {ten} | {len(l)} | {tb('yen_pct')} | {tb('bong_phut')} | {tb('bong_30s')} | {mt('dat_dau_s')} | {mt('gian_dat_med')} | {len(xs)} | {'NA' if med is None else med} | {'NA' if p90 is None else p90} |")
    return L


def truot_loai(rec, song):
    """16/12 (sau tu9): phân loại các lần "trượt" (_truot) theo việc lúc lên kế hoạch + lệnh di_o cuối đoạn: {(việc, lệnh): [vượt ô]}"""
    ds = [r for r in rec if r["t"] <= song]; ts = [r["t"] for r in ds]; kq = {}
    for t, o, v in _truot(ds):
        i = bisect.bisect_right(ts, t)
        win = [r for r in ds[max(0, i - 8):i] if t - 0.6 <= r["t"] <= t]
        plan = [r for r in win if r["t"] <= t - 0.3 and r.get("duong")]
        lds = [(r.get("dio") or {}).get("ld") or "" for r in win]
        ld = next((x for x in ("muot_qua", "muot_re", "toi_noi", "phanh_tam", "bac_tia", "xung_tam") if x in lds), "giu")
        viec = plan[-1]["viec"] if plan else "?"
        kq.setdefault((viec if viec in ("ne", "tuan", "vong", "toi_dat", "nhat") else "khac", ld), []).append(v)
    return kq


def lien_mach_lo(ds):
    """16/12 (luật 22: đi liên tục): chỉ số liền mạch theo nick + cả lô + 5 quãng đứng >= 1 s dài nhất mỗi lượt (cong_cu/lien_mach.py)"""
    from cong_cu import lien_mach as LM
    kq = [(t, LM.do(os.path.join(GHI, t))) for t, _ in ds]
    L = ["", "## Liền mạch (luật 22: di chuyển liên tục; `cong_cu/lien_mach.py`, đọc lenh.jsonl)", "",
         "Đứng = thân dịch < 0,12 ô trong 0,2 s (khung có vị trí thật, trước khi gục). Vô lý = đứng mà không phải: nhốt, bảng V, bác bước chạm tia, kẹt không đường né, chờ tại chỗ theo đường né (đợi tia qua), khung đặt bóng, 1 s đầu.", ""]
    for ten in ("BLUEE", "HLM36"):
        L.append(LM.dong_tom_tat(LM.gop([d for t, d in kq if _nick(t) == ten]), ten))
    L.append(LM.dong_tom_tat(LM.gop([d for _, d in kq]), "cả lô"))
    tl = {}
    for t, k in ds:
        if "_rec" not in k: continue
        for key, vs in truot_loai(k["_rec"], k.get("song", 9e9)).items(): tl.setdefault(key, []).extend(vs)
    if tl:
        n = sum(len(v) for v in tl.values())
        L.append(f"- **Trượt theo loại** ({n} lần, {n / max(1, len(ds)):.1f} / lượt; việc lúc lên kế hoạch | lệnh di_o cuối đoạn: số lần, vượt trung vị): " + "; ".join(f"{a}|{b} {len(v)} ({sorted(v)[len(v) // 2]:.2f})" for (a, b), v in sorted(tl.items(), key=lambda x: -len(x[1]))[:8]))
    for t, d in kq:
        if d and d["lang"]:
            top = sorted(d["lang"], key=lambda x: -x[1])[:5]
            L.append(f"  - {t[:15]} {_nick(t)}: đứng {d['dung_pct']}% (vô lý {d['vo_ly_pct']}%), quãng >= 1 s: " + "; ".join(f"{a}s {b}s {LM.TEN.get(c, c)}" for a, b, c in top))
    return L


def _so(x): return isinstance(x, (int, float))


def muc_45(ds):
    """mục "Điểm luật 45" của tóm tắt: mỗi lượt 1 dòng + TB lô + TB theo nick (lượt NA bỏ)"""
    L = ["", "## Điểm LUẬT 45 (mốc tu18 trở đi: DÙNG CÁI NÀY để so bản; NGUOI_DUNG_CHOT 44, 45)", "",
         "`dính` = lần dính dame chắc (khiên răng cưa / Khiên tự động tụt trên HUD, pet cứu, Kim, rơi thú, gục); `dính/phút` = dính / phút đã sống (mẫu >= 30 s); "
         "`điểm dính` = 100 / (1 + dính/phút) (cao = tốt); `trúng đầu` = giây tới lần dính chắc đầu (không dính = cả trận); KQ: THUA / HOA (sống hết giờ) / THANG.", "",
         "| lượt | nick | KQ | dính | dính/phút | điểm dính | trúng đầu (s) | dính trước gục | Khiên tự động tụt (HUD) | sống/T (s) |", "|---|---|---|---|---|---|---|---|---|---|"]
    ok = []
    for ten, kq in ds:
        L.append(f"| {ten[:15]} | {_nick(ten)} | {kq.get('ket_qua', 'NA')} | {kq.get('dinh', 'NA')} | {kq.get('dinh_phut', 'NA')} | {kq.get('diem_dinh', 'NA')} | "
                 f"{kq.get('trung_dau_s', 'NA')} | {kq.get('dinh_truoc_guc', 'NA')} | {kq.get('khien_hud', 'NA')} | {kq['song']}/{kq.get('T', kq['het'])} |")
        if _so(kq.get("diem_dinh")): ok.append((ten, kq))
    def tb(l, c): return f"{sum(k[c] for _, k in l) / len(l):.2f}" if l else "NA"
    if ok:
        kqs = {}
        for _, k in ok: kqs[k["ket_qua"]] = kqs.get(k["ket_qua"], 0) + 1
        L.append(f"| **TB lô ({len(ok)} lượt)** | | {', '.join(f'{a} {b}' for a, b in sorted(kqs.items()))} | {tb(ok, 'dinh')} | **{tb(ok, 'dinh_phut')}** | **{tb(ok, 'diem_dinh')}** | {tb(ok, 'trung_dau_s')} | | | |")
        for n_ in ("BLUEE", "HLM36"):
            l = [(t, k) for t, k in ok if _nick(t) == n_]
            if l: L.append(f"| TB {n_} ({len(l)} lượt) | | | {tb(l, 'dinh')} | {tb(l, 'dinh_phut')} | {tb(l, 'diem_dinh')} | {tb(l, 'trung_dau_s')} | | | |")
    return L


def viet_tom_tat(ds, ra):
    """ds: [(tên thư mục, kq)] đã chấm (kq có _rec, _sk, _dot...). Ghi Markdown ngắn cho Codex đọc."""
    gh = ghep_luot([t for t, _ in ds])
    gio = sorted(set(gh.values()), key=lambda g: g[:15] + g)   # khoá lượt riêng có đuôi _nick: xếp theo giờ
    rieng_g = {gh[t]: _la_rieng(t) for t, _ in ds}
    cs_rieng = any(rieng_g.values())
    L = [f"# Tóm tắt lô {gio[0][:15]} – {gio[-1][:15]} ({len(gio)} " + ("lượt, phòng RIÊNG từng nick (tap1): điểm lô = TB mọi lượt hợp lệ" if cs_rieng else "trận") + f", {len(ds)} lượt nick)", "",
         f"Tự sinh bởi `cong_cu/cham_diem.py --tom_tat` (công thức {CT_DIEM}). Điểm cũ giữ nguyên để so. **Điểm mới** = 100 × giây sạch / T, "
         "dừng ở LẦN TRÚNG ĐẦU (kể cả được cứu bằng khiên / pet / Kim). Ca *nghi* chưa tính vào `diem_moi`, `khoang` = từ thấp (tính cả nghi) tới cao. "
         "Chữ S (Superman) là hiệu ứng pet, không phải trúng. `NA` = thiếu dữ liệu.", "",
         "| trận | nick | bản | cũ | mới | khoảng | sống/T (s) | chết gốc | Kim | khiên | pet | thú | gục | nghi | húc s | đứng vô ích s | trượt | mù s | đặt thấy | nhặt |" + (" % đứng yên | bóng/phút | bóng 30 s | tới ô→đặt s (med/p90) | quả đầu (s) | giữa 2 quả med (s) |" if DO_DOT2 else "") + " trúng đầu: giây loại: nguồn | lúc đó làm gì | kẹt / né muộn / trượt |",
         "|" + "---|" * (29 if DO_DOT2 else 23)]
    for ten, kq in ds:
        if "_dot" not in kq: L.append(f"| {ten[:15]} | {_nick(ten)} | {kq['ban']} | {kq['diem']} | NA | | {kq['song']}/{kq['het']} | NA |" + " |" * (21 if DO_DOT2 else 15)); continue
        L.append(f"| {ten[:15]} | {_nick(ten)} | {kq['ban']} | {'NA' if kq.get('nham') else kq['diem']} | {kq['diem_moi']} | {kq['khoang']} | {kq['song']}/{kq['T']}{' (NGHI GUC NHAM)' if kq.get('nham') else ''} | {kq['chet_goc']} | "
                 f"{kq['cuu_kim']} | {kq['cuu_khien']} | {kq['cuu_pet']} | {kq['roi_thu']} | {kq['guc']} | {kq['nghi']} | {kq['huc_s']} | {kq['dung_vo_ich_s']} | "
                 f"{kq['truot']} | {kq['mu_s']} | {kq['dat_thay']} | {kq['nhat_that']} |"
                 + (f" {kq.get('yen_pct', 'NA')} | {kq.get('bong_phut', 'NA')} | {kq.get('bong_30s', 'NA')} | {kq.get('toi_dat_med', 'NA')}/{kq.get('toi_dat_p90', 'NA')} | {kq.get('dat_dau_s', 'NA')} | {kq.get('gian_dat_med', 'NA')} |" if DO_DOT2 else "")
                 + f" {kq.get('trung_dau', 'NA')} | {kq.get('dang_lam', 'NA')} | {kq.get('ly_do', 'NA')} |")
    # theo lượt: nick thấp hơn
    # 16/12: lượt có nick NA (nghi gục nhầm / thiếu) thì BỎ, không lấy nick kia (trước đây làm điểm lô bị đội lên)
    L += ["", "## Điểm mới theo lượt (" + ("PHÒNG RIÊNG: mỗi thư mục 1 lượt, điểm lượt = điểm của nick đó, TB lô = TB mọi lượt hợp lệ; lượt NA thì BỎ" if cs_rieng else "lấy nick thấp hơn; lượt có nick NA thì BỎ, không tính vào TB chính") + ")", "", "| lượt | BLUEE | HLM36 | " + ("điểm lượt" if cs_rieng else "thấp hơn") + " |", "|---|---|---|---|"]
    tb = []; rieng = {"BLUEE": [], "HLM36": []}
    for g in gio:
        v = {_nick(t): kq.get("diem_moi") for t, kq in ds if gh[t] == g}
        for n_, x in v.items():
            if isinstance(x, (int, float)) and n_ in rieng: rieng[n_].append(x)
        ok_ = (len(v) >= 2 or rieng_g[g]) and all(isinstance(x, (int, float)) for x in v.values())   # lượt riêng (tap1): 1 nick là đủ
        th = min(v.values()) if ok_ else None
        if ok_: tb.append(th)
        L.append(f"| {g[:15]}{g[15:] if rieng_g[g] else ''} | {v.get('BLUEE', 'NA')} | {v.get('HLM36', 'NA')} | {th if ok_ else 'bỏ (có nick NA)'} |")
    if tb: L.append(f"| **trung bình (lượt hợp lệ)** | | | **{sum(tb) / len(tb):.1f}** |")
    else: L.append("| **trung bình (lượt hợp lệ)** | | | NA |")
    L.append(f"| **số lượt hợp lệ** | | | **{len(tb)}/{len(gio)}** |")
    L.append("| **TB theo nick (lượt hợp lệ của nick đó)** | " + " | ".join(f"{sum(rieng[n_]) / len(rieng[n_]):.1f} ({len(rieng[n_])} lượt)" if rieng[n_] else "NA" for n_ in ("BLUEE", "HLM36")) + " | |")
    L += muc_45(ds)
    if DO_DOT2: L += chi_so_lo(ds)
    try: L += lien_mach_lo(ds)   # 16/12 DI_MUOT: dòng "Liền mạch" (cong_cu/lien_mach.py, đọc lenh.jsonl)
    except Exception as e: L += ["", f"- **Liền mạch**: lỗi {type(e).__name__}: {e}"]
    try:   # 16/12: cơ hội bỏ lỡ cả trận (cong_cu/bo_lo.py; phát lại ảnh lần đầu ~1 phút / lượt, có cache bo_lo_ban.json)
        if os.environ.get("BO_LO", "1") != "0":   # BO_LO=0: bỏ mục này (nhanh)
            from cong_cu import bo_lo
            L += bo_lo.muc_tom_tat(ds, ra, procs=int(os.environ.get("BO_LO_PROCS", "3")))
    except Exception as e: L += ["", f"- **Cơ hội bỏ lỡ**: lỗi {type(e).__name__}: {e}"]
    dn =[(t, kq.get("day")) for t, kq in ds if kq.get("day")]
    if dn:
        L += ["", "## Đẩy thùng khi xuất phát bị kín (DAY_THUNG; số liệu để điền CO_CHE.md \"Cần đo: thùng đẩy được\")", ""]
        for t, d in dn:
            L.append(f"- {t[:15]} {_nick(t)}: " + day_tom_tat(d))
            for tt, h, th, kqua in d["ds"][:8]: L.append(f"  - {tt:.1f}s thùng {th} hướng {h}: {kqua}")
            for x in d["thay"][:6]: L.append(f"  - day_thay {x}")
    L += ["", "## Chi tiết từng lượt nick", ""]
    for ten, kq in ds:
        if "_dot" not in kq: continue
        L.append(f"### {ten[:15]} {_nick(ten)}  (cũ {'NA' if kq.get('nham') else kq['diem']}, mới {kq['khoang']}, sống {kq['song']}/{kq['T']} s{' – NGHI GỤC NHẦM: mất dấu rồi lại thấy mình đi, không tính điểm' if kq.get('nham') else ''}, chết gốc: {kq['chet_goc']})")
        if kq.get("guc_sua"): L.append(f"- Dòng chet của tool SAI, đã sửa theo chân dung: {kq['guc_sua']}")
        L.append("- Trúng theo thời gian: " + ("; ".join(f"{d['t']:.1f}s {LOAI_VI[d['loai']]}{' (NGHI)' if d['nghi'] else ''}" for d in kq["_dot"]) or "không"))
        if kq["_sp"]: L.append("- Superman (S, tăng tốc, KHÔNG phải trúng): " + ", ".join(f"{a:.1f}–{b:.1f}s" for a, b in kq["_sp"]))
        if kq["_truot"]: L.append("- Trượt quá ô: " + "; ".join(f"{t}s ô {o} +{v} ô" for t, o, v in kq["_truot"][:6]))
        if kq["_huc"]: L.append("- Húc / ép vật cản: " + "; ".join(f"{a:.1f}–{b:.1f}s" for a, b in kq["_huc"][:8]) + (" ..." if len(kq["_huc"]) > 8 else ""))
        g = [d for d in kq["_dot"] if d["loai"] == "guc"]
        if g:
            out, viec, tv = muoi_giay_truoc(kq["_rec"], kq["_chu"], g[0]["t"])
            L.append(f"- 10 s trước gục ({g[0]['t']:.1f}s): việc " + ", ".join(f"{k} {v}" for k, v in sorted(viec.items(), key=lambda x: -x[1])) + f"; tối đa {tv} bóng thấy")
            L += [f"  - {x}" for x in out[-10:]]
        ng = [d for d in kq["_dot"] if d["nghi"]]
        if ng: L.append("- Ca NGHI cần duyệt ảnh: " + "; ".join(f"{d['t']:.2f}s {LOAI_VI[d['loai']]}" + (f" [{d['ghi_chu']}]" if d.get("ghi_chu") else "") for d in ng))
        L.append("")
    os.makedirs(os.path.dirname(ra) or ".", exist_ok=True)
    open(ra, "w").write("\n".join(L))
    return ra


if __name__ == "__main__":
    a = sys.argv[1:]; tom = "--tom_tat" in a; ra = None; day = "--day" in a; nguon = "--nguon" in a; nick_ra = None
    if "--rieng" in a: RIENG_TAT_CA = True
    if "--ra" in a: k = a.index("--ra"); ra = a[k + 1]; a = a[:k] + a[k + 2:]
    if "--nick" in a: k = a.index("--nick"); nick_ra = a[k + 1]; a = a[:k] + a[k + 2:]
    a = [x for x in a if not x.startswith("--")]
    if day:   # đếm đẩy thùng: cham_diem.py --day [thư mục / file ...] (mặc định lô mới nhất)
        dirs = [x.rstrip("/") for x in a if not x.startswith("--")] or lo_moi_nhat()
        tong = {"lan": 0, "duoc": 0, "hut": 0, "sau_s": [], "giu_duoc": []}
        for x in dirs:
            f = x if os.path.isfile(x) else os.path.join(x, "quyet_dinh.txt")
            if not os.path.exists(f): continue
            d = day_thong_ke(f)
            if d is None: continue
            print(os.path.basename(os.path.dirname(f)), day_tom_tat(d))
            for k in ("lan", "duoc", "hut"): tong[k] += d[k]
            tong["sau_s"] += d["sau_s"]; tong["giu_duoc"] += d["giu_duoc"]
            for tt, h, th, kqua in d["ds"]: print(f"   {tt:6.1f}s thùng {th} hướng {h}: {kqua}")
        print("TỔNG", tong["lan"], "lần, được", tong["duoc"], "hụt", tong["hut"], "| giây giữ tới khi dịch:", sorted(x for x in tong["sau_s"] if x is not None))
        sys.exit(0)
    if nguon:   # bảng đếm NGUỒN lần trúng đầu (cột trung_dau) + lý do theo bản: cham_diem.py --nguon [thư mục ...] (mặc định mọi trận)
        dirs = [x.rstrip("/") for x in a if not x.startswith("--")] or sorted(glob.glob(os.path.join(GHI, "*")))
        C, N, LD, VI = {}, {}, {}, {}
        for x in dirs:
            f = os.path.join(x, "quyet_dinh.txt")
            kq = cham(f) if os.path.exists(f) else None
            if not kq or "_nguon" not in kq or kq.get("nham"): continue
            b = kq["ban"]; N[b] = N.get(b, 0) + 1
            C.setdefault(b, {}); C[b][kq["_nguon"]] = C[b].get(kq["_nguon"], 0) + 1
            for w in kq["ly_do"].split(", "): LD.setdefault(b, {}); LD[b][w] = LD[b].get(w, 0) + 1
            VI.setdefault(b, {}); n_ = kq["dang_lam"].split()[0]; VI[b][n_] = VI[b].get(n_, 0) + 1
        print("| bản | lượt | nguồn trúng đầu | việc lúc đó | kẹt / né muộn / trượt |\n|---|---|---|---|---|")
        for b in sorted(N): print(f"| {b} | {N[b]} | {C[b]} | {VI[b]} | {LD.get(b, {})} |")
        sys.exit(0)
    if tom:
        dirs = [x.rstrip("/") for x in a] or lo_moi_nhat()
        ds = []
        for x in dirs:
            f = os.path.join(x, "quyet_dinh.txt") if os.path.isdir(x) else x
            kq = cham(f)
            if kq: ds.append((os.path.basename(os.path.dirname(f) if not os.path.isdir(x) else x), kq))
        if not ds: print("không có dữ liệu"); sys.exit(1)
        gio = sorted(set(g[:15] for g in ghep_luot([t for t, _ in ds]).values()))
        ra = ra or os.path.join(os.path.dirname(BANG_DIEM), "tom_tat", f"{gio[0]}_{gio[-1]}" + (f"_{nick_ra}" if nick_ra else "") + ".md")
        print(viet_tom_tat(ds, ra)); sys.exit(0)
    if a:
        ds = []
        for x in a:
            f = os.path.join(x, "quyet_dinh.txt") if os.path.isdir(x) else x
            kq = cham(f)
            if kq: ds.append((os.path.basename(x.rstrip("/")), kq))
            else: print(f"{x}: không có dữ liệu")
        print(bang(ds)); sys.exit(0)
    ds = []
    for thu in sorted(glob.glob(os.path.join(GHI, "*"))):
        f = os.path.join(thu, "quyet_dinh.txt")
        kq = cham(f) if os.path.exists(f) else None
        if kq: ds.append((os.path.basename(thu), kq))
    tb = {}
    for _, kq in ds: tb.setdefault(kq["ban"], []).append(kq)
    s = "# Bảng điểm né (tự sinh bởi cham_diem.py – đừng sửa tay)\n\nCột: xem đầu cham_diem.py. Điểm = % thời gian sống − 2/khiên.\n\n"
    moi = DIEM_DOI and any(isinstance(kq.get("diem_moi"), (int, float)) for _, kq in ds)
    if moi: s += f"Các cột từ `diem_moi` trở sang phải là ĐIỂM MỚI chấm song song (công thức `{CT_DIEM}`): `diem_moi` = 100 × giây sạch / T, dừng ở lần trúng đầu (kể cả được cứu); ca nghi chưa tính.\n\n"
    s += "## Trung bình theo bản code\n\n| bản | số trận | điểm | sống (s) | kẹt (s) | đứng (s) | yên (s) | khiên | bóng đặt | đồ nhặt | chết bóng mình |" + (" điểm mới (chắc) | trúng |" if moi else "") + "\n|---|---|---|---|---|---|---|---|---|---|---|" + ("---|---|" if moi else "") + "\n"
    for b, l in tb.items():
        l = [x for x in l if not x.get("nham")] or l   # nghi gục nhầm: không tính vào trung bình (hết thì giữ để khỏi chia 0)
        n = len(l); f = lambda k: round(sum(x[k] for x in l) / n, 1)
        s += f"| {b} | {n} | {f('diem')} | {f('song')} | {f('ket')} | {f('dung')} | {f('yen')} | {f('khien')} | {f('dat')} | {f('nhat')} | {f('tu')} |"
        if moi:
            lm = [x for x in l if isinstance(x.get("diem_moi"), (int, float))]
            s += (f" {round(sum(x['diem_moi'] for x in lm) / len(lm), 1)} | {round(sum(x['trung'] for x in lm) / len(lm), 1)} |" if lm else " NA | NA |")
        s += "\n"
    if moi:   # 17/12 luật 45: bảng xếp theo bản CHỈ các lượt mốc mới (game 3.0.0 / Xứ Kẹo, `cuu.moc_moi`), cao -> thấp theo điểm dính
        from nhan_dien.cuu import moc_moi
        t45 = {}
        for ten, kq in ds:
            if moc_moi(ten) and _so(kq.get("diem_dinh")): t45.setdefault(kq["ban"], []).append(kq)
        if t45:
            s += ("\n## LUẬT 45 theo bản (MỐC MỚI từ tu18: Cực khó, game 3.0.0, HLM36 tc15 / BLUEE xk6; DÙNG bảng này để so bản)\n\n"
                  "`điểm dính` = 100 / (1 + dính/phút); dính = khiên + pet + Kim + rơi thú + gục (chắc). Xếp cao -> thấp.\n\n"
                  "| bản | lượt | điểm dính | dính/phút | dính | trúng đầu (s) | THUA / HOA / THANG |\n|---|---|---|---|---|---|---|\n")
            f2 = lambda l, k: round(sum(x[k] for x in l) / len(l), 2)
            for b, l in sorted(t45.items(), key=lambda x: -f2(x[1], "diem_dinh")):
                s += f"| {b} | {len(l)} | {f2(l, 'diem_dinh')} | {f2(l, 'dinh_phut')} | {f2(l, 'dinh')} | {f2(l, 'trung_dau_s')} | " + " / ".join(str(sum(1 for x in l if x['ket_qua'] == r)) for r in ("THUA", "HOA", "THANG")) + " |\n"
    s += "\n## Từng trận (quyet_dinh.txt thật)\n\n" + bang(ds)
    open(BANG_DIEM, "w").write(s)
    print(s)
