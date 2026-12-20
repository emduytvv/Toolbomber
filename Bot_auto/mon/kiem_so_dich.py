"""BỘ KIỂM sổ địch (mon/so_dich.py). Chỉ đọc file bản ghi của HLM36, không đụng game, không gửi phím.

    python kiem_so_dich.py                        # bàn giả + 4 bản ghi lô 4, 5 -> bảng "SỐ PHẢI ĐẠT"
    python kiem_so_dich.py 20261220_091251 ...    # thêm bản ghi (tên hoặc đường dẫn; --chi: CHỈ chạy các bản ghi nêu ra)
    --bang     in sổ từng người lúc hết trận          --luu      cộng hồ sơ phản xạ vào nao_pro/ho_so/<ten>.json
    --su-kien  in mọi sự kiện sổ bắt được             --khong-gia  bỏ phần bàn giả
    python kiem_so_dich.py --doi-chieu BAN_GHI_A BAN_GHI_B [--che-do rank]     # 2 bot đấu nhau: sổ của A viết về B so với túi + log bấm của chính B (và ngược lại). CHƯA có bản ghi nào để chạy thật
Sự thật để đối chiếu lấy ĐỘC LẬP với sổ: byte thô của người (+0xa1 nhốt, +0xa6 bất tử, +0xa7 khiên, +0xdc ms khiên, +0xb4 tốc, +0x8c nhảy), túi món của mình (0x7bcb30, khoá "tui"),
log bấm món (sk pro_bam), sổ tay của não (sk pro_cham: da_cuu, da_khien), tầm thật từng quả (pw lúc có Radar), và các lần Codex đã đếm ở review lô 4, 5 (bảng CODEX dưới đây).
Chạy qua do_dac/nang.sh, từng cái một."""
import os, struct, sys, time
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D); sys.path.insert(0, os.path.join(D, "..", "do_dac"))
from so_dich import SoDich, HoSo, phat_lai, tom_tat, DO_CUU, DO_DANH, TEN_MON
from ghi import doc_ban_ghi

BG = os.path.join(D, "..", "do_dac", "ban_ghi")
MAC_DINH = ["20261219_232433", "20261219_232748", "20261220_060434", "20261220_060749"]
TUI = {"kim": ("needle",), "khien": ("shield", "shieldplus"), "khien_doi": ("tshield",), "khien_tu_dong": ("autoshield", "cautoshield"), "lo_xo": ("spring",), "dinh": ("pin",), "phi_tieu": ("dart",),
       "bong_dk": ("remote",), "bay_chuot": ("trap",), "keo": ("glue",), "vo_chuoi": ("banana",), "tang_hinh": ("hbomb",), "khoan": ("drill",), "sam": ("ginseng",), "radar": ("radar",)}
BAT_BUOC = ("kim", "khien", "khien_doi", "lo_xo")          # 4 món đề bài đòi đúng 100 %
# Codex đã đếm (tai_lieu/phan_tich/20261219_pro_lo4.md mục "Chốt mạng", 20261220_pro_lo5.md mục 2, 3). Giây trận.
CODEX = {
    "20261219_232433": {"tu": 16.38, "nhot": 14, "chet": [("Kong Kong", 38.509), ("Go Ril", 148.351)], "ban_cuu": [("Ghost", 64.376), ("Zom Kang", 160.417)]},
    "20261219_232748": {"tu": 25.94, "nhot": 15, "chet": [("Go Ril", 44.811), ("Ghost", 116.858), ("Zom Kang", 142.792), ("Kong Kong", 165.217)], "ban_cuu": []},
    "20261220_060434": {"khien": [("Zom Kang", 102.47 + 0.122), ("Go Ril", 102.47 + 0.159)], "chet": [("Zom Kang", 147.351), ("Go Ril", 147.511), ("Kong Kong", 162.685)], "ban_cuu": [("Ghost", 45.802)],
                        "kim": [("Ghost", 57.553 + 0.325)], "nhot_rieng": {"Ghost": 2}},
}
CODEX_LO4 = {"thoat": 23, "bat_tu": 21, "ban_cuu": 2, "chet": 6}        # "6/29 ... 23 thoát gồm 21 bật bất tử ..., 2 có bạn sát"
HONG = []; BANG = {}


def xem(ten, dung, *them): print(("  ĐÚNG " if dung else "  HỎNG ") + ten, *(() if dung else them)); HONG.append(ten) if not dung else None


def pv(ds, q):
    ds = sorted(ds)
    return ds[min(int(len(ds) * q), len(ds) - 1)] if ds else float("nan")


# ---------------------------------------------------------------------------------------------------- sự thật từ bản ghi (độc lập với so_dich)
def su_that(file):
    """-> dict: khien [(tên, giờ bật theo ms đếm ngược, gio, ms)], nhot [(tên, t vào, t ra, gio ra, bất tử lúc ra / 3 mẫu sau, sống)], tui (dùng, nhặt), bam, cham, toc [(t, tên, tốc)], nhay, ten, het"""
    ra = {"khien": [], "nhot": [], "bam": {}, "cham": [], "toc": [], "nhay": [], "so_nhot": {}, "gio_cuoi": 0.0, "t_gio": [], "doi_o_nhat": []}
    tn_cu = None; tui_cu = None; ten = {}; cu = {}; dang = {}; cho_bt = []; tui0 = None; tui = None; dung = {}; nhat = {}; minh = None
    for s, ev in doc_ban_ghi(file):
        if ev is not None:
            k = ev.get("sk")
            if k == "vao_tran": tui0 = dict(ev.get("tui") or {}); tui = dict(tui0); dung = {}; nhat = {}
            elif k == "pro_bam": ra["bam"][ev["mon"]] = ra["bam"].get(ev["mon"], 0) + 1
            elif k == "pro_cham": ra["cham"].append(ev)
            continue
        if s["man"] != 4 or not s["nguoi"]: continue
        t = s["t"]; gio = s["gio"]; ra["gio_cuoi"] = gio
        if not ra["t_gio"] or t - ra["t_gio"][-1][0] > 0.25: ra["t_gio"].append((t, gio))
        for i, n in enumerate(s["nguoi"]):
            ten[i] = n["ten"]
            if n["minh"]: minh = n["ten"]
        z = s.get("tui")
        if tui is not None and z and z is not tui_cu:
            tui_cu = z; tang = [k for k, v in z.items() if v is not None and tui.get(k) is not None and v > tui[k]]
            for k, v in z.items():
                c = tui.get(k)
                if gio <= 0.0: pass                                              # đang đếm ngược: chưa dùng được món nào, túi đổi là do số cũ của trận trước được nạp lại
                elif c is not None and v is not None and v != c:
                    if v > c: nhat[k] = nhat.get(k, 0) + v - c
                    elif tang and k in ("needle", "scanner", "dart", "spring", "shield", "pin", "remote", "hbomb", "trap", "banana", "drill", "radar"): ra["doi_o_nhat"].append((round(gio, 2), k, tang))
                    else: dung[k] = dung.get(k, 0) + c - v       # dòng trên: món này giảm ĐÚNG LÚC món khác tăng = nhặt món mới đè lên món nhặt trước (ô nhặt chỉ giữ 1 món), không phải dùng
                if v is not None: tui[k] = v
        if s.get("so_nhot"): ra["so_nhot"] = {i: v for i, v in s["so_nhot"].items()}
        tn = s.get("tho_nguoi")
        if tn is not None and tn is not tn_cu:
            tn_cu = tn
            for i, h in tn.items():
                i = int(i); b = bytes.fromhex(h); c = cu.get(i); nhot, song, bt, kh = b[0xa1], b[0xa2], b[0xa6], b[0xa7]; ms = struct.unpack_from("<i", b, 0xdc)[0]; toc = struct.unpack_from("<i", b, 0xb4)[0]
                tg = struct.unpack_from("<f", b, 0x8c)[0]
                if c is not None and i in ten:
                    if kh and not c[3]: day = 4967 if ms > 3200 else 2967; ra["khien"].append((ten[i], t - max(day - ms, 0) / 1000.0, gio, ms))
                    if nhot and not c[0]: dang[i] = t
                    if c[0] and not nhot:
                        e = [ten[i], dang.pop(i, t), t, gio, bool(bt), bool(song)]; ra["nhot"].append(e)
                        if not bt and song: cho_bt.append((i, e, 3))
                    if tg > 0 and c[5] <= 0: ra["nhay"].append((ten[i], t, gio, round(tg, 2)))
                    if toc != c[4]: ra["toc"].append((t, ten[i], toc))
                elif i in ten: ra["toc"].append((t, ten[i], toc))
                cu[i] = (nhot, song, bt, kh, toc, tg)
            con = []
            for i, e, k in cho_bt:                                           # "bật bất tử lúc nhả hoặc trong ba mẫu sau" (cách Codex đếm ở lô 4)
                b = cu.get(i)
                if b and b[2]: e[4] = True
                elif k > 1: con.append((i, e, k - 1))
            cho_bt = con
    ra["tui_dung"], ra["tui_nhat"], ra["tui0"], ra["minh"] = dung, nhat, tui0 or {}, minh
    return ra


# ---------------------------------------------------------------------------------------------------- chạy sổ trên 1 bản ghi
def song_moi(s):
    """chép s thành đối tượng MỚI như lúc đọc thẳng từ game (để đo giờ đường chậm nhất)"""
    z = dict(s); z["nguoi"] = [dict(n) for n in s["nguoi"]]; z["bong"] = [tuple(b) for b in s["bong"] or ()]; z["tia"] = [tuple(b) for b in s["tia"] or ()]; z["do"] = [tuple(b) for b in s["do"] or ()]
    z["hieu_ung"] = [tuple(b) for b in s.get("hieu_ung") or ()]; th = s["tho"]
    z["tho"] = {"nguoi": [b[:1] + b[1:] if b else b for b in th["nguoi"]], "bong": [b[:1] + b[1:] if b else b for b in th["bong"]], "bay": [b[:1] + b[1:] for b in th["bay"]]}
    return z


def che_pw(s):
    """coi như KHÔNG bật Radar: bóng không có hình riêng (của máy) thì pw = 0 (SO_DO mục A)"""
    z = dict(s); z["bong"] = [b if b[6] else b[:5] + [0] + b[6:] for b in s["bong"] or ()]
    return z


def chay(file, in_sk=False):
    sd = SoDich("may", ghi_kiem=True); sd2 = SoDich("may", ghi_kiem=True); sd3 = SoDich("may")
    gio1 = []; gio3 = []; toc_sai = 0; toc_n = 0; cham = []; ns = time.perf_counter_ns; nhip = 0; toc_do = {}; vt = {}; bong_cu = None; s2b = None; do_minh = [0, 0]; vls_cu = None
    for s, ev in phat_lai(file):
        if ev is not None:
            if ev.get("sk") == "pro_cham": cham.append(ev)
            continue
        if s["man"] != 4 or not s["nguoi"]: sd.nhip(s); sd2.nhip(s); sd3.nhip(s); continue
        a = ns(); sd.nhip(s); b = ns(); gio1.append(b - a); nhip += 1
        if s["bong"] is not bong_cu: bong_cu = s["bong"]; s2b = che_pw(s)["bong"]
        z = dict(s); z["bong"] = s2b; sd2.nhip(z)
        z = song_moi(s); a = ns(); sd3.nhip(z); b = ns(); gio3.append(b - a)
        goi = s.get("goi") or 0
        for n in s["nguoi"]:                                                  # tốc đo bằng quãng đi thật giữa 2 gói server (kiểm ngoài: ô nhớ tốc có đúng là tốc không)
            so = sd.so[n["id"]]; toc_n += 1; toc_sai += so.toc != n["toc"]
            if n["minh"] and len(so.v_ls) >= 9 and goi != vls_cu:              # tốc ĐO của sổ so với ô nhớ tốc của MÌNH (ô này đúng từng nấc), mỗi gói 1 lần
                vls_cu = goi; vd = sd.toc_do(so); do_minh[0] += 1; do_minh[1] += abs(vd / 33.3 - n["toc"]) <= 0.6
            w = vt.get(n["id"])
            if w is not None and w[2] != goi and (n["x2"] != w[0] or n["y2"] != w[1]):
                dt = goi - w[2]; d = abs(n["x2"] - w[0]) + abs(n["y2"] - w[1])
                if 25 <= dt <= 45 and d < 30 and (n["x2"] == w[0] or n["y2"] == w[1]) and not n["thu"] and not so.keo and not n["nhot"] and w[3] == n["toc"]: toc_do.setdefault((n["ten"], n["toc"]), []).append(d / dt * 1000.0)
            if w is None or w[2] != goi: vt[n["id"]] = (n["x2"], n["y2"], goi, n["toc"])
    if in_sk:
        for t, g, ten, ai, kw in sd.nk: print("    g%7.2f %-16s %-10s %s" % (g, ten, ai or "", kw))
    return sd, sd2, sd3, {"gio1": gio1, "gio3": gio3, "toc_sai": toc_sai, "toc_n": toc_n, "cham": cham, "toc_do": toc_do, "do_minh": do_minh}


def cong(k, dat, tong=1, **them):
    z = BANG.setdefault(k, {"dat": 0, "tong": 0}); z["dat"] += dat; z["tong"] += tong
    for a, b in them.items(): z.setdefault(a, []).extend(b if isinstance(b, list) else [b])


def kiem_tran(ten, file, o):
    print(f"\n================ {ten} ================")
    st = su_that(file); sd, sd2, sd3, them = chay(file, o["su_kien"]); minh = st["minh"]; may = [so for so in sd.thu_tu if so.may]
    gio_cua = lambda t: min(st["t_gio"], key=lambda z: abs(z[0] - t))[1] + (t - min(st["t_gio"], key=lambda z: abs(z[0] - t))[0]) if st["t_gio"] else 0.0
    if o["bang"]: print(sd.bang())
    # ---- 1. khiên của máy
    that = [z for z in st["khien"] if z[0] != minh]; so_kh = [(ai, t, g, kw) for t, g, k, ai, kw in sd.nk if k == "khien" and ai != minh]; da = set(); lech = []; sot = []
    for ai, t0, g, ms in that:
        uv = [(abs(t - t0), j) for j, (a, t, _, _) in enumerate(so_kh) if a == ai and j not in da and abs(t - t0) < 0.5]
        if uv: d, j = min(uv); da.add(j); lech.append(d)
        else: sot.append((ai, round(g, 2)))
    nham = [(a, round(g, 2)) for j, (a, t, g, _) in enumerate(so_kh) if j not in da]
    print(f"1. KHIÊN MÁY: byte thô +0xa7 có {len(that)} lần bật; sổ bắt {len(da)}, sót {sot}, báo nhầm {nham}; lệch giờ lớn nhất {max(lech, default=0):.3f} s, trung vị {pv(lech, .5):.3f} s"
          f"; mỗi máy: " + ", ".join(f"{so.ten} {so.da['khien_tu_dong']}" for so in may))
    cong("khien_may", len(da), len(that), lech=lech, nham=[len(nham)], bao=[len(so_kh)])
    c = CODEX.get(ten, {})
    for ai, g in c.get("khien", ()):
        gan = min((abs(x[2] - g) for x in so_kh if x[0] == ai), default=9.0); ok = gan <= 0.10; cong("codex", ok); print(f"   Codex: {ai} bật khiên giây {g:.3f} → sổ lệch {gan:.3f} s {'ĐÚNG' if ok else 'SAI'}")
    for e in them["cham"]:                                                      # sổ tay của não lúc nó ghi pro_cham: số khiên đã bật, số lần tự thoát (tính tới đúng giờ đó)
        kh = sum(1 for a, t, _, _ in so_kh if a == e["ai"] and t <= e["t"] + 0.005); cuu = sum(1 for t, g, k, a, kw in sd.nk if k == "thoat" and a == e["ai"] and kw["nho"] in ("kim", "pet") and t <= e["t"] + 0.01)
        ok = e.get("da_khien") in (None, kh); cong("nao_khien", ok)
        if not ok: print(f"   !! não ghi {e['ai']} da_khien {e.get('da_khien')} lúc t {e['t']:.2f}, sổ {kh}")
        ok = e.get("da_cuu") in (None, cuu); cong("nao_cuu", ok)
        if not ok: print(f"   !! não ghi {e['ai']} da_cuu {e.get('da_cuu')} lúc t {e['t']:.2f}, sổ {cuu}")
    # ---- 2. thoát nhốt của máy
    so_th = [(ai, t, g, kw) for t, g, k, ai, kw in sd.nk if k == "thoat" and ai != minh]; so_ch = [(ai, t, g) for t, g, k, ai, kw in sd.nk if k == "chet" and ai != minh]
    that = [z for z in st["nhot"] if z[0] != minh]; loai = {}; lech_x = 0; khac = 0; n_that = {"kim": 0, "ban_cuu": 0, "chet": 0}
    for ai, t_vao, t_ra, g, bt, song in that:
        dung_ = "chet" if not song else "kim" if bt else "ban_cuu"; n_that[dung_] += 1
        if dung_ == "chet": co = any(a == ai and abs(t - t_ra) < 0.3 for a, t, _ in so_ch); thay = "chet" if co else None
        else: uv = [kw["nho"] for a, t, _, kw in so_th if a == ai and abs(kw["nhot_s"] - (t_ra - t_vao)) < 0.02 and -0.02 <= t - t_ra <= 0.3]; thay = uv[0] if uv else None
        loai[thay] = loai.get(thay, 0) + 1; lech_x += thay != dung_; khac += thay == "khac"
    print(f"2. THOÁT NHỐT MÁY: byte thô có {len(that)} lần nhốt = Kim (có bất tử) {n_that['kim']} + bạn cứu (không bất tử) {n_that['ban_cuu']} + chết {n_that['chet']}; sổ xếp {loai}, lệch {lech_x}, 'khac' {khac}")
    cong("thoat_xep", len(that) - lech_x, len(that), khac=[khac])
    for so in may:
        kim = so.da["kim"]; nhat = so.nhat.get("kim", 0); nghi = so.nghi.get("kim", 0); tran = so.td["kim"] + nhat; x = sd.xem(so); game = st["so_nhot"].get(so.id)
        ds = [(t, g) for a, t, g, kw in so_th if a == so.ten and kw["nho"] == "kim"]; luc = None; dung_luc = None
        if kim >= tran and tran > 0:
            ra_that = sorted(z[2] for z in that if z[0] == so.ten and z[4] and z[5])[tran - 1] if sum(1 for z in that if z[0] == so.ten and z[4] and z[5]) >= tran else None
            luc = so.t_het_kim; dung_luc = luc is not None and ra_that is not None and -0.01 <= luc - ra_that <= 0.15 if not nghi else None
        ok_tran = kim <= tran; ok_co = (x["het_kim"] == (kim >= tran and not nghi))
        print(f"   {so.ten:<10} nhốt {so.lan_nhot} (game đếm {game}) · Kim {kim} / trần {so.td['kim']}" + (f" + nhặt {nhat}" if nhat else "") + (f" + nghi {nghi} (món lạ)" if nghi else "") + f" · bạn cứu {so.ban_cuu} · khác {so.khac}"
              f" · {'CHẾT' if so.chet else 'sống'} · hết Kim: {x['het_kim']}" + (f", bật sau lần Kim cuối {luc - ra_that:+.3f} s" if dung_luc is not None and luc is not None and ra_that is not None else "")
              + ("" if ok_tran else "  !! VƯỢT TRẦN") + ("" if ok_co else "  !! CỜ SAI") + ("" if dung_luc in (None, True) else "  !! CỜ TRỄ"))
        cong("kim_tran", ok_tran, 1, vuot3=[int(kim > 3)]); cong("kim_co", ok_co and dung_luc in (None, True)); cong("nhot_dem", game is None or game == so.lan_nhot)
        if kim >= tran and tran > 0 and not nghi: cong("het_kim_luc", bool(dung_luc))
    if c:
        if "tu" in c:
            g0 = c["tu"]; n = sum(1 for z in that if gio_cua(z[1]) >= g0 - 0.05); ok = n == c["nhot"]; cong("codex", ok); print(f"   Codex: từ giây {g0} có {c['nhot']} lần nhốt → byte thô {n} {'ĐÚNG' if ok else 'SAI'}")
        for ai, g in c.get("chet", ()):
            ok = any(a == ai and abs(gg - g) < 0.1 for a, _, gg in so_ch); cong("codex", ok); print(f"   Codex: {ai} chết giây {g:.3f} → sổ {'ĐÚNG' if ok else 'SAI'}")
        for ai, g in c.get("ban_cuu", ()):
            ok = any(a == ai and kw["nho"] == "ban_cuu" and abs(kw["gio"] - g) < 0.25 for a, _, _, kw in so_th); cong("codex", ok); print(f"   Codex: {ai} được bạn chạm cứu giây {g:.3f} → sổ {'ĐÚNG' if ok else 'SAI'}")
        for ai, g in c.get("kim", ()):
            ok = any(a == ai and kw["nho"] == "kim" and abs(kw["gio"] - g) < 0.1 for a, _, _, kw in so_th); cong("codex", ok); print(f"   Codex: {ai} tự thoát (bất tử) giây {g:.3f} → sổ {'ĐÚNG' if ok else 'SAI'}")
        for ai, n in c.get("nhot_rieng", {}).items():
            so = next(x for x in may if x.ten == ai); ok = so.lan_nhot == n; cong("codex", ok); print(f"   Codex: {ai} bị nhốt {n} lần → sổ {so.lan_nhot} {'ĐÚNG' if ok else 'SAI'}")
        if "tu" in c:
            g0 = c["tu"] - 0.05
            for k, v in (("thoat", sum(1 for z in that if gio_cua(z[1]) >= g0 and z[5])), ("bat_tu", sum(1 for a, _, _, kw in so_th if kw["nho"] == "kim" and kw["gio"] - kw["nhot_s"] >= g0)),
                         ("ban_cuu", sum(1 for a, _, _, kw in so_th if kw["nho"] == "ban_cuu" and kw["gio"] - kw["nhot_s"] - 0.13 >= g0)), ("chet", sum(1 for z in that if gio_cua(z[1]) >= g0 and not z[5]))):
                BANG.setdefault("lo4", {}).setdefault(k, 0); BANG["lo4"][k] += v
    # ---- 3. sổ của chính mình so với túi
    m = sd.minh; dong = []; sai4 = []
    for k in DO_CUU + DO_DANH:
        tui = sum(st["tui_dung"].get(a, 0) for a in TUI[k]); so_dem = m.nghi_dung.get(k, 0) if k == "phi_tieu" else m.da[k]; bam = sum(st["bam"].get(a, 0) for a in TUI[k]); ok = so_dem == tui
        if tui or so_dem or bam: dong.append(f"{TEN_MON[k]} sổ {so_dem} / túi {tui} / bấm {bam}{'' if ok else ' ✗'}")
        cong("minh_" + ("4mon" if k in BAT_BUOC else "phi_tieu" if k == "phi_tieu" else "khac"), ok)
        if k in BAT_BUOC and not ok: sai4.append(k)
    nhat_tui = {k: v for k, v in st["tui_nhat"].items() if v}; print(f"3. SỔ CỦA MÌNH ({minh}) so với TÚI thật (số món túi giảm) và log bấm: " + " · ".join(dong) + f". Túi tăng do nhặt {nhat_tui}, sổ thấy nhặt {dict(m.nhat)}"
                                                                     + (f". Nhặt món mới đè món nhặt cũ (không tính là dùng): {st['doi_o_nhat']}" if st["doi_o_nhat"] else ""))
    cong("minh_tran", not sai4); cong("pet_cuu", 1, 1, cuu=[m.pet_da], nhot=[m.lan_nhot]); cong("minh_nhat_kim", m.nhat.get("kim", 0) + m.nghi.get("kim", 0) >= st["tui_nhat"].get("needle", 0) >= m.nhat.get("kim", 0) - len(st["doi_o_nhat"]))
    x = sd.xem(m); print(f"   pet: sổ ghi '{x['pet']['ten']}' [{x['pet']['chac']}], mã pet trong bản ghi: KHÔNG CÓ; mình bị nhốt {m.lan_nhot} lần, pet cứu {m.pet_da}, Kim {m.da['kim']}")
    # ---- 4. tốc, tầm
    sai = []
    for (ai, toc), v in sorted(them["toc_do"].items()):
        if len(v) >= 40: tv = pv(v, .5); sai.append((ai, toc, round(tv / 33.3, 2), len(v)))
    lech_toc = [z for z in sai if abs(z[2] - z[1]) >= 0.5]; dm = them["do_minh"]
    print(f"4. TỐC: sổ khác ô nhớ +0xb4 ở {them['toc_sai']} / {them['toc_n']} mẫu. Kiểm ngoài bằng quãng đi thật giữa 2 gói (px/s ÷ 33,3) theo nhóm (người, ô nhớ tốc): {len(sai)} nhóm, lệch ≥ 0,5 nấc: "
          + (", ".join(f"{a} ô nhớ {t} mà chạy {v} ({n} gói)" for a, t, v, n in lech_toc) or "không") + f". Tốc ĐO của sổ so với ô nhớ của mình: trong 0,6 nấc ở {dm[1]} / {dm[0]} nhịp ({100 * dm[1] / max(dm[0], 1):.1f} %)"
          + "; cuối trận: " + ", ".join(f"{x['ten']} ô nhớ {x['chi_so']['toc']['gia_tri']} / đo {x['chi_so']['toc']['do_nac']}" for x in sd.tat_ca()))
    cong("toc", them["toc_n"] - them["toc_sai"], them["toc_n"], lech=[len([z for z in lech_toc if z[0] != minh])], nhom=[len(sai)], dm0=[dm[0]], dm1=[dm[1]])
    pw = {z["id"]: z["pw"] for z in sd.nk_tam if z["pw"] > 0}
    for nhan, x_sd in (("có Radar (pw đọc thẳng)", sd), ("CHE pw (như không Radar: luật Nước + học từ tia)", sd2)):
        lech = []; dau = {}; chi_tiet = {}; ngo = []
        for z in sorted(x_sd.nk_tam, key=lambda z: z["t"]):
            chu = z["chu"]
            if chu is None or chu.minh: continue
            that_ = pw.get(z["id"]) or z.get("tam_that")
            if chu.id not in dau: dau[chu.id] = z["t_mat"]
            if that_ is None or z["t"] < dau[chu.id]: continue            # chỉ chấm quả đặt SAU lần nổ đầu của người đó
            e = z["tam_uoc"] - that_
            if not z["chac"]: ngo.append(e); continue                     # sổ đã tự đánh dấu "chưa chắc chủ" (2 máy đứng sát, cùng số đếm): chấm riêng
            lech.append(e); chi_tiet.setdefault(chu.ten, []).append((round(z["t"] - x_sd.t_dau, 1), e))
        qua1 = sum(1 for e in lech if abs(e) > 1)
        print(f"   TẦM, {nhan}: {len(lech)} quả máy (chắc chủ) đặt sau lần nổ đầu có tầm thật; ước lúc đặt sai > 1 ô: {qua1}; sai đúng 1 ô: {sum(1 for e in lech if abs(e) == 1)}; đúng: {sum(1 for e in lech if e == 0)}"
              + (f"; quả sai > 1 (giây đặt, lệch): {[(a, [x for x in v if abs(x[1]) > 1]) for a, v in chi_tiet.items() if any(abs(x[1]) > 1 for x in v)]}" if qua1 else "") + f"; thêm {len(ngo)} quả chưa chắc chủ, sai > 1 ô: {sum(1 for e in ngo if abs(e) > 1)}")
        cong("tam_radar" if x_sd is sd else "tam_che", len(lech) - qua1, len(lech), dung=[sum(1 for e in lech if e == 0)], ngo=[len(ngo)], ngo_sai=[sum(1 for e in ngo if abs(e) > 1)])
    print("   bom nhiều nhất cùng lúc: " + ", ".join(f"{so.ten} {so.bom_max}" for so in may) + f"; bóng không rõ chủ {sd.dem_la['bom_khong_chu']}; cưỡi thú cuối trận: " + (", ".join(f"{so.ten} {so.thu}" for so in sd.thu_tu if so.thu) or "không ai"))
    # ---- 5. Lò xo của máy (byte thô +0x8c)
    nh = [z for z in st["nhay"] if z[0] != minh]; so_nh = sum(so.lan_nhay for so in may); cong("nhay_may", min(so_nh, len(nh)), max(len(nh), so_nh))
    print(f"5. LÒ XO MÁY: byte thô {len(nh)} lần nhảy {[(a, g and round(g, 1), tg) for a, _, g, tg in nh]}, sổ {so_nh} lần ({sum(so.da['lo_xo'] for so in may)} cái theo giây bay)")
    # ---- 6. giờ tính
    for nhan, ds, k in (("phát lại (đối tượng cũ dùng lại)", them["gio1"], "gio_phat_lai"), ("như chơi thật (mỗi nhịp đối tượng mới)", them["gio3"], "gio_song")):
        tb = sum(ds) / len(ds) / 1e6; p99 = pv(ds, .99) / 1e6; print(f"6. GIỜ mỗi nhịp, {nhan}: {len(ds)} nhịp, trung bình {tb * 1000:.1f} µs, p50 {pv(ds, .5) / 1e3:.1f} µs, p99 {p99 * 1000:.1f} µs, lớn nhất {max(ds) / 1e6:.2f} ms")
        cong(k, tb <= 0.2 and p99 <= 1.0, 1, tb=[tb], p99=[p99], lon=[max(ds) / 1e6])
    khop = all(sd.xem(a) == sd3.xem(b, sd.now) for a, b in zip(sd.thu_tu, sd3.thu_tu)); cong("song_khop", khop)
    if not khop: print("   !! sổ chạy kiểu chơi thật ra KHÁC sổ phát lại")
    print(f"   việc lạ: {sd.dem_la}, khe đứt mẫu dài nhất {sd.dut_lon:.2f} s; hiệu ứng chưa biết tên: { {so.ten: sorted(so.hu_la) for so in sd.thu_tu if so.hu_la} }")
    return sd


def phan_xa(ds_sd, luu):
    print("\n================ HỒ SƠ PHẢN XẠ / THÓI QUEN (máy: chỉ để kiểm cách đo, KHÔNG dùng cho người) ================")
    gop = {}
    for ten, sd in ds_sd:
        for ai, z in sd.mau_ho_so().items(): gop.setdefault(ai, {})[ten] = z
        if luu: HoSo().cong_tran(sd, ten)
    du = 0
    for ai, tran in gop.items():
        x = tom_tat(tran); p = x["phan_xa"]; a = p["tat_ca"]; rv = x["roi_vung"]; k = x["khien"]; th = x["thoat_nhot"]; du += a["n"] >= 20
        print(f"{ai}: {x['so_tran']} trận, {p['so_mau_tho']} mẫu thô → {a['n']} mẫu hợp lệ: đổi hướng có ích sau p20 {a['p20']} / p25 {a['p25']} / trung vị {a['tv']} / p75 {a['p75']} s; rời vùng nổ trung vị {rv['tv']} s (p25 {rv['p25']}, p75 {rv['p75']}, n {rv['n']}); riêng bom của mình trung vị {x['roi_vung_bom_minh']['tv']} s (n {x['roi_vung_bom_minh']['n']}; số đo tay cũ 0,23 s)")
        print("    theo tình huống: " + " · ".join(f"{kk} n {v['n']} tv {v['tv']}" for kk, v in p.items() if isinstance(v, dict) and "/" in kk) + f"; hướng né {x['huong_ne']}; bị ép (≤ 2 lối): xa mình {x['bi_ep']['xa_minh']} / về phía mình {x['bi_ep']['ve_phia_minh']}")
        print(f"    khiên {k['n']} lần: bật trước tia trung vị {k['bat_truoc_tia']['tv']} s (n {k['bat_truoc_tia']['n']}), bật thừa {k['bat_thua']}, ngay sau khi thoát {k['ngay_sau_thoat']}; thoát nhốt {th['loai']}: Kim sau trung vị {th['kim_sau_s']['tv']} s, "
              f"lúc mình sát < 80 px {th['kim_khi_minh_sat_duoi_80px']['tv']} s (n {th['kim_khi_minh_sat_duoi_80px']['n']}), mình xa {th['kim_khi_minh_xa']['tv']} s (n {th['kim_khi_minh_xa']['n']}); 1 s sau thoát: lại gần {th['sau_1s']['lai_gan']} / ra xa {th['sau_1s']['ra_xa']}; "
              f"Lò xo {x['lo_xo']}; rơi thú đứng yên {x['roi_thu_dung_yen']}; còn trong vùng lúc nổ {x['con_trong_vung_luc_no']}")
    cong("phan_xa", du, max(len(gop), 1))
    if luu: print("đã cộng vào", os.path.normpath(HoSo().d))


# ---------------------------------------------------------------------------------------------------- bàn giả: lô-gic cho ĐỐI THỦ LÀ NGƯỜI (dấu thật chưa có bản ghi để kiểm)
def _nguoi(i, ten, ma, x, y, minh=False, **kw):
    n = {"minh": minh, "ten": ten, "ma": ma, "huong": "Down", "thu": "", "x": x, "y": y, "x2": x, "y2": y, "di": 0, "nhot": 0, "song": 1, "guc": 0, "bat_tu": 0, "khien": 0, "bong": 0, "suc": 0, "toc": 8, "hu": 0, "toi_da": 0,
         "radar": 0, "khien_ms": 0, "nguyen": "", "id": i}
    n.update(kw); return n


def _tho(nhay=(0.0, 0.0), doi=0, khoan=0, sam=0):
    b = bytearray(0x158); struct.pack_into("<2f", b, 0x88, *nhay); struct.pack_into("<i", b, 0xa8, doi); struct.pack_into("<i", b, 0xf0, khoan); b[0xd5] = sam; return bytes(b)


class Ban:
    """bàn giả 2 người: mình (A) và đối thủ B. b = thay đổi trường của B ở nhịp này"""
    def __init__(self, che_do="rank", **kw):
        self.sd = SoDich(che_do, **kw); self.t = 100.0; self.goi = 5000; self.b = {}; self.tho_b = {}; self.tia = []; self.hu = []; self.bong = []; self.tb = []; self.do = []; self.bay = []; self.sk = []
        self.nhip(0.0)

    def nhip(self, dt=0.02, **doi):
        self.t += dt; self.goi += int(dt * 1000); self.b.update(doi)
        s = {"t": self.t, "gio": self.t - 100.0, "con": 100, "man": 4, "xong": 0, "luoi": "0" * 195, "goi": self.goi, "nguoi": [_nguoi("pA", "Minh", "C18", 100, 100, True), _nguoi("pB", "DoiThu", "C20", 300, 100, **self.b)],
             "bong": list(self.bong), "tia": list(self.tia), "do": list(self.do), "soi": [], "hieu_ung": list(self.hu), "so_nhot": {}, "tho": {"nguoi": [_tho(), _tho(doi=1, **self.tho_b)], "bong": list(self.tb), "bay": list(self.bay)}}
        e = self.sd.nhip(s); self.sk += e; return e

    def chay(self, giay, **doi):
        self.nhip(0.02, **doi)
        for _ in range(int(giay / 0.02)): self.nhip()

    def xem(self): return self.sd.xem("pB")


def ban_gia():
    print("================ BÀN GIẢ (lô-gic đối thủ là NGƯỜI; dấu thật của người khác CHƯA có bản ghi để kiểm) ================")
    b = Ban(); b.chay(0.1); b.chay(0.5, khien=1, khien_ms=2967); x = b.xem()
    xem("rank: địch bật khiên 3 s → Khiên dùng 1, còn 1, đồng hồ khiên ~2,4 s", x["do_cuu"]["khien"]["da"] == 1 and x["do_cuu"]["khien"]["con"] == 1 and 2.3 < x["dong_ho"]["khien"] < 2.97, x["do_cuu"]["khien"], x["dong_ho"])
    b.chay(0.1, khien=0, khien_ms=0); b.chay(0.2, khien=1, khien_ms=4967); x = b.xem()
    xem("rank: khiên > 3,2 s → Khiên đội dùng 1, còn 0", x["do_cuu"]["khien_doi"]["da"] == 1 and x["do_cuu"]["khien_doi"]["con"] == 0, x["do_cuu"]["khien_doi"])
    b.chay(0.1, khien=0, khien_ms=0); b.tia = [(7, 2, 0.6, 1, 0)]; b.chay(0.1, khien=1, khien_ms=2967); x = b.xem(); b.tia = []
    xem("rank: khiên bật lúc thân đang chồng tia vẫn là khiên BẤM TAY (rank không có khiên tự động) → Khiên hết", x["do_cuu"]["khien"]["da"] == 2 and x["do_cuu"]["khien_tu_dong"]["da"] == 0 and x["het_khien"], x["do_cuu"])
    b.chay(0.1, khien=0, khien_ms=0); xem("rank: chưa bị nhốt lần nào → chưa hết Kim, chưa hết hẳn đồ cứu", not b.xem()["het_kim"] and not b.xem()["het_han"])
    b.chay(0.5, nhot=1); b.chay(0.3, nhot=0, bat_tu=1); x = b.xem()
    xem("rank: bị nhốt rồi thoát có bất tử, không hiệu ứng pet → Kim dùng 1, HẾT KIM, pet còn ≤ 2 nên chưa 'hết hẳn'", x["do_cuu"]["kim"]["da"] == 1 and x["het_kim"] and not x["het_han"] and x["pet"]["con_toi_da"] == 2, x["do_cuu"]["kim"], x["pet"])
    b.chay(0.1, bat_tu=0); b.chay(0.1, nhot=1); x1 = b.xem(); b.chay(0.3); x2 = b.xem()
    xem("rank: hết Kim, đang bị nhốt 0,1 s → chưa chắc (pet còn có thể cứu); quá 0,3 s không có hiệu ứng pet → HẾT HẲN ĐỒ CỨU", not x1["het_han"] and x2["het_han"], x1["het_han"], x2["het_han"])
    b.hu = [("pB", "V/Pet/Pet_EffectSave", 1, 4)]; b.chay(0.3, nhot=0, bat_tu=1); x = b.xem(); b.hu = []
    xem("rank: thoát có hiệu ứng Pet_EffectSave → pet cứu 1 (không trừ Kim), nhận ra là pet cứu, còn ≤ 1 lượt", x["pet"]["da_cuu"] == 1 and x["do_cuu"]["kim"]["da"] == 1 and x["pet"]["con_toi_da"] == 1 and x["pet"]["chac"] == "dem_duoc", x["pet"])
    b = Ban(pet={"pB": "PET:Pet051@3"}); xem("truyền mã pet Pet051 → nhận ra Thủy Long [doc_thang], 2 lượt", b.xem()["pet"]["ten"] == "Thủy Long" and b.xem()["pet"]["chac"] == "doc_thang" and b.xem()["pet"]["con_toi_da"] == 2, b.xem()["pet"])
    b = Ban(pet={"DoiThu": "Pet054"}); b.chay(0.1); b.chay(0.3, nhot=1); b.chay(0.2, nhot=0, bat_tu=1); b.chay(0.1, bat_tu=0); b.chay(0.05, nhot=1)
    xem("pet hút vàng (0 lượt cứu): hết Kim là HẾT HẲN ngay lúc vừa bị nhốt", b.xem()["het_han"] and b.xem()["pet"]["con_toi_da"] == 0, b.xem()["pet"])
    b = Ban(); b.chay(0.1); b.tho_b = {"nhay": (0.33, 0.33)}; b.chay(0.3); b.tho_b = {}; b.chay(0.1); b.tho_b = {"nhay": (0.57, 0.57)}; b.chay(0.5); b.tho_b = {}; b.chay(0.1); x = b.xem()
    xem("địch nhảy Lò xo 0,33 s rồi 0,57 s → dùng 1 + 2 = 3 cái, còn 0", x["do_danh"]["lo_xo"]["da"] == 3 and x["do_danh"]["lo_xo"]["con"] == 0, x["do_danh"]["lo_xo"])
    b = Ban(); b.chay(0.1); b.do = [(7, 2, 41, 0)]; b.chay(0.1); b.do = []; b.chay(0.3); x = b.xem()
    xem("Kim trên sàn biến mất ngay chỗ địch đứng (không có vụ nổ) → địch còn tối đa 2 Kim", x["do_cuu"]["kim"]["con_toi_da"] == 2 and x["nhat"].get("kim") == 1, x["do_cuu"]["kim"], x["nhat"])
    b.chay(0.3, nhot=1); b.chay(0.2, nhot=0, bat_tu=1); xem("... dùng 1 Kim thì chưa bật cờ hết Kim", not b.xem()["het_kim"] and b.xem()["do_cuu"]["kim"]["con"] == 1)
    b = Ban(); b.chay(0.1); b.do = [(7, 2, 42, 0)]; b.chay(0.1); b.do = []; b.chay(0.3); b.chay(0.3, nhot=1); b.chay(0.2, nhot=0, bat_tu=1); x = b.xem()
    xem("địch nhặt món LẠ (mã 42) rồi dùng 1 Kim → vẫn coi như có thể còn Kim (chưa chắc thì coi là còn)", not x["het_kim"] and x["do_cuu"]["kim"]["con"] == 0 and x["do_cuu"]["kim"]["con_toi_da"] == 1, x["do_cuu"]["kim"])
    def bay(c, r, loai, chu): z = bytearray(0x50); struct.pack_into("<2i", z, 0, c, r); z[8:8 + len(loai)] = loai.encode(); z[8 + 23] = len(loai); z[0x20:0x20 + len(chu)] = chu.encode(); z[0x20 + 23] = len(chu); return bytes(z)
    b = Ban(); b.chay(0.1); b.bay = [bay(7, 2, "pin", "pB")]; b.chay(0.1); b.bay = []; b.chay(0.1); b.bay = [bay(7, 3, "net", "pB"), bay(6, 3, "glue", "pA")]; b.chay(0.1); x = b.xem()
    xem("danh sách bẫy có Đinh rồi Bẫy chuột mang id địch → Đinh 1, Bẫy chuột 1; Keo của mình không tính cho địch", x["do_danh"]["dinh"]["da"] == 1 and x["do_danh"]["bay_chuot"]["da"] == 1 and x["do_danh"]["keo"]["da"] == 0, x["do_danh"])
    b = Ban("may"); b.chay(0.1); b.tia = [(7, 2, 0.6, 1, 0)]; b.chay(0.1, khien=1, khien_ms=2967); x = b.xem()
    xem("chế độ may: NGƯỜI bật khiên đúng lúc thân chồng tia ≥ 316 px² → Khiên tự động 1, Khiên bấm tay 0", x["do_cuu"]["khien_tu_dong"]["da"] == 1 and x["do_cuu"]["khien"]["da"] == 0, x["do_cuu"])
    b = Ban(toi_da_rieng={"DoiThu": {"kim": 0, "pet_luot": 0, "khien": 0, "khien_doi": 0}}); x = b.xem()
    xem("biết túi thật của địch (toi_da_rieng: không Kim, không pet, không khiên) → hết hẳn đồ cứu ngay, hết sạch, lớp đỡ 0", x["het_han"] and x["het_sach"] and x["lop_do"] == 0 and x["do_cuu"]["kim"]["chac_con"] == "dem_duoc", x["lop_do"])
    b = Ban(); b.chay(0.1); b.chay(0.2, khien=1, khien_ms=2967, bat_tu=1); dh = b.sd.dong_ho()
    xem("bảng đồng hồ chung: có khiên (~2,7 s) và bất tử (~0,8 s) của địch, xếp theo giây còn", [z[2] for z in dh] == ["bat_tu", "khien"] and 0.6 < dh[0][3] < 1.0 and 2.5 < dh[1][3] < 2.97, dh)
    b = Ban(); b.chay(0.1); b.chay(0.1, khien=1, khien_ms=2967); s = {"t": b.t + 0.01, "gio": 3.0, "man": 4, "nguoi": []}; b.sd.nhip(s); b.sd.nhip({"t": b.t + 0.02, "gio": 0.0, "man": 3, "nguoi": []}); b.chay(0.1)
    xem("1 mẫu đọc lỗi (vector người rỗng) hoặc 1 mẫu ngoài trận KHÔNG xoá sổ", b.xem()["do_cuu"]["khien"]["da"] == 1, b.xem()["do_cuu"]["khien"])
    b.chay(1.5); b.t = 100.0; b.chay(0.1); xem("trận mới (giờ trận lùi về 0): sổ đếm lại từ 0", b.xem()["do_cuu"]["khien"]["da"] == 0, b.xem()["do_cuu"]["khien"])
    b = Ban("may"); b.chay(0.1); b.chay(0.1, khien=1, khien_ms=2967); b.chay(0.1, khien_ms=400); b.chay(0.1, khien_ms=2700); x = b.xem()
    xem("chế độ may: khiên nối liền khiên trước (đứt mẫu, không thấy lúc bật) → không trừ chắc cái nào, ghi 'có thể đã dùng' cho cả Khiên lẫn Khiên tự động",
        x["do_cuu"]["khien"]["da"] == 1 and x["do_cuu"]["khien"]["nghi_dung"] == 1 and x["do_cuu"]["khien_tu_dong"]["nghi_dung"] == 1 and x["do_cuu"]["khien"]["con"] == 0 and x["do_cuu"]["khien"]["con_toi_da"] == 1, x["do_cuu"])


def doi_chieu(fa, fb, che_do):
    """A và B cùng 1 trận, mỗi bên 1 bản ghi: sổ A nhìn B so với sự thật B tự ghi (túi giảm + log bấm); rồi đổi vai"""
    for f1, f2 in ((fa, fb), (fb, fa)):
        st = su_that(f2); ai = st["minh"]; sd = SoDich(che_do, ghi_kiem=True)
        for s, ev in phat_lai(f1):
            if ev is None: sd.nhip(s)
        so = next((x for x in sd.thu_tu if x.ten == ai), None)
        print(f"\n== sổ trong {os.path.basename(f1)} viết về {ai} (sự thật: {os.path.basename(f2)})")
        if so is None: print("   không thấy người này trong bản ghi"); HONG.append("doi_chieu " + str(ai)); continue
        sai = 0
        for k in DO_CUU + DO_DANH:
            tui = sum(st["tui_dung"].get(a, 0) for a in TUI[k]); dem = so.nghi_dung.get(k, 0) if k == "phi_tieu" else so.da[k]; bam = sum(st["bam"].get(a, 0) for a in TUI[k])
            if tui or dem or bam: sai += dem != tui; print(f"   {TEN_MON[k]:<16} sổ {dem} · túi thật giảm {tui} · bấm {bam} {'' if dem == tui else '✗'}")
        x = sd.xem(so); nh = [z for z in st["nhot"] if z[0] == ai]
        print(f"   bị nhốt: sổ {so.lan_nhot}, byte thô của chính họ {len(nh)}; pet cứu sổ {so.pet_da}; pet '{x['pet']['ten']}' [{x['pet']['chac']}]; tốc ô nhớ {so.toc} / đo {x['chi_so']['toc']['do_nac']}; tầm {x['chi_so']['tam']}; số món lệch {sai}")
        if sai: HONG.append(f"doi_chieu {ai}: lệch {sai} món")


def bang_cuoi(n_tran):
    print(f"\n================ SỐ PHẢI ĐẠT ({n_tran} trận) ================")
    B = BANG; g = lambda k, f, md=0: B.get(k, {}).get(f, md); ra = []
    kh = B.get("khien_may", {"dat": 0, "tong": 0}); lech = kh.get("lech", []); nham = sum(kh.get("nham", [])); bao = sum(kh.get("bao", []))
    ti_le = kh["dat"] / kh["tong"] if kh["tong"] else 0; ok = ti_le >= .95 and max(lech, default=0) <= .10 and (nham / bao if bao else 0) <= .05
    ra.append(("Khiên của máy", f"bắt {kh['dat']} / {kh['tong']} ({ti_le * 100:.0f} %), lệch giờ lớn nhất {max(lech, default=0):.3f} s, báo nhầm {nham} / {bao}; khớp sổ tay của não {g('nao_khien', 'dat')} / {g('nao_khien', 'tong')}", ok))
    th = B.get("thoat_xep", {"dat": 0, "tong": 0}); vuot = sum(g("kim_tran", "vuot3", [])); ok = th["dat"] == th["tong"] and sum(th.get("khac", [])) == 0 and g("kim_tran", "dat") == g("kim_tran", "tong") and g("kim_co", "dat") == g("kim_co", "tong") and g("het_kim_luc", "dat") == g("het_kim_luc", "tong")
    ra.append(("Thoát nhốt của máy", f"xếp loại {th['dat']} / {th['tong']} lần (loại 'khac' {sum(th.get('khac', []))}); Kim ≤ trần (3 + số Kim nhặt trên sàn) ở {g('kim_tran', 'dat')} / {g('kim_tran', 'tong')} lượt máy, trong đó {vuot} lượt đếm 4 Kim (đều có nhặt Kim trước đó); "
               f"cờ hết Kim đúng {g('kim_co', 'dat')} / {g('kim_co', 'tong')}, bật trong 0,15 s sau lần Kim cuối {g('het_kim_luc', 'dat')} / {g('het_kim_luc', 'tong')}; số lần nhốt khớp game đếm {g('nhot_dem', 'dat')} / {g('nhot_dem', 'tong')}; khớp não (da_cuu) {g('nao_cuu', 'dat')} / {g('nao_cuu', 'tong')}", ok))
    ok = g("minh_tran", "dat") == g("minh_tran", "tong")
    ra.append(("Sổ của chính mình", f"Kim, Khiên, Khiên đội, Lò xo đúng cả 4 ở {g('minh_tran', 'dat')} / {g('minh_tran', 'tong')} trận ({g('minh_4mon', 'dat')} / {g('minh_4mon', 'tong')} ô); 10 món khác đọc được {g('minh_khac', 'dat')} / {g('minh_khac', 'tong')} ô; "
               f"Phi tiêu (đoán từ bom nổ sớm) {g('minh_phi_tieu', 'dat')} / {g('minh_phi_tieu', 'tong')} trận; Kim nhặt khớp túi {g('minh_nhat_kim', 'dat')} / {g('minh_nhat_kim', 'tong')}", ok))
    tc = B.get("toc", {"dat": 0, "tong": 1}); tr = B.get("tam_radar", {"dat": 0, "tong": 0}); tch = B.get("tam_che", {"dat": 0, "tong": 0}); ok = tc["dat"] == tc["tong"] and tr["dat"] == tr["tong"] and tch["dat"] == tch["tong"]
    ra.append(("Tốc, tầm bom", f"tốc khớp ô nhớ {tc['dat']} / {tc['tong']} mẫu; NHƯNG ô nhớ tốc của máy lệch tốc chạy thật ≥ 0,5 nấc ở {sum(tc.get('lech', [0]))} / {sum(tc.get('nhom', [0]))} nhóm (máy nhặt 1 Giày: chạy tốc 7, ô nhớ vẫn 6) → sổ thêm 'tốc đo' "
               f"(so với ô nhớ của mình: trong 0,6 nấc {sum(tc.get('dm1', [0]))} / {sum(tc.get('dm0', [0]))} nhịp); tầm sau lần nổ đầu sai ≤ 1 ô: có Radar {tr['dat']} / {tr['tong']} quả (đúng hẳn {sum(tr.get('dung', []))}), "
               f"che pw {tch['dat']} / {tch['tong']} quả (đúng hẳn {sum(tch.get('dung', []))}); ngoài ra {sum(tr.get('ngo', []))} quả sổ tự ghi 'chưa chắc chủ' (không dùng để học tầm), trong đó sai > 1 ô: {sum(tr.get('ngo_sai', []))}", ok))
    pc = B.get("pet_cuu", {}); ra.append(("Pet", f"loại pet: KHÔNG nhận ra được từ bản ghi (bản ghi pro không ghi map pet 0x7bd040) → sổ để 'chưa rõ, coi như Thủy Long'; số lần pet cứu: sổ {sum(pc.get('cuu', []))}, mình bị nhốt {sum(pc.get('nhot', []))} lần trong các trận này", None))
    px = B.get("phan_xa", {"dat": 0, "tong": 0}); ra.append(("Hồ sơ phản xạ", f"ra phân bố (≥ 20 mẫu hợp lệ) cho {px['dat']} / {px['tong']} máy", px["dat"] == px["tong"] and px["tong"] > 0))
    for k, nhan in (("gio_phat_lai", "Thời gian (phát lại)"), ("gio_song", "Thời gian (như chơi thật)")):
        z = B.get(k, {"dat": 0, "tong": 0}); ra.append((nhan, f"trung bình {max(z.get('tb', [0])) * 1000:.1f} µs (trận chậm nhất), p99 {max(z.get('p99', [0])) * 1000:.1f} µs, nhịp lâu nhất {max(z.get('lon', [0])):.2f} ms; sổ 2 đường ra giống nhau {g('song_khop', 'dat')} / {g('song_khop', 'tong')}",
                                         z["dat"] == z["tong"] and z["tong"] > 0))
    cx = B.get("codex", {"dat": 0, "tong": 0}); l4 = B.get("lo4")
    ra.append(("Khớp các lần Codex đã đếm", f"{cx['dat']} / {cx['tong']} mốc" + (f"; lô 4 cộng 2 trận: sổ {l4} so với Codex {CODEX_LO4}" if l4 else ""), cx["dat"] == cx["tong"] and (not l4 or l4 == CODEX_LO4)))
    for ten, so, ok in ra: print(f"{'ĐẠT       ' if ok else 'CHƯA KIỂM ' if ok is None else 'KHÔNG ĐẠT '}| {ten}: {so}")
    return ra


def main(a):
    o = {"bang": "--bang" in a, "luu": "--luu" in a, "su_kien": "--su-kien" in a}; che_do = "may"
    if "--che-do" in a: i = a.index("--che-do"); che_do = a[i + 1]; a = a[:i] + a[i + 2:]
    them = [x for x in a if not x.startswith("--")]
    if "--doi-chieu" in a:
        f = [x if os.path.exists(x) else os.path.join(BG, x + "_pro.jsonl.gz") for x in them[:2]]; doi_chieu(f[0], f[1], che_do); return 1 if HONG else 0
    if "--khong-gia" not in a: ban_gia()
    ds = ([] if "--chi" in a else list(MAC_DINH)) + [x for x in them if x not in MAC_DINH]; ket = []
    for ten in ds:
        f = ten if os.path.exists(ten) else os.path.join(BG, ten + "_pro.jsonl.gz")
        if not os.path.exists(f): print("không có bản ghi", f); continue
        ten = os.path.basename(f)[:15]; ket.append((ten, kiem_tran(ten, f, o)))
    if ket: phan_xa(ket, o["luu"]); bang_cuoi(len(ket))
    if HONG: print("\nHỎNG:", HONG)
    return 1 if HONG else 0


if __name__ == "__main__": sys.exit(main(sys.argv[1:]))
