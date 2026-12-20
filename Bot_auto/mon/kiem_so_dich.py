"""BỘ KIỂM sổ địch (mon/so_dich.py). Chỉ đọc file bản ghi của HLM36, không đụng game, không gửi phím.

    python kiem_so_dich.py                        # bàn giả + 4 bản ghi lô 4, 5 -> bảng "SỐ PHẢI ĐẠT"
    python kiem_so_dich.py 20261220_091251 ...    # thêm bản ghi (tên hoặc đường dẫn; --chi: CHỈ chạy các bản ghi nêu ra)
    --bang     in sổ từng người lúc hết trận          --luu      cộng hồ sơ phản xạ theo ID và chế độ vào nao_pro/ho_so/
    --su-kien  in mọi sự kiện sổ bắt được             --khong-gia  bỏ phần bàn giả
    python kiem_so_dich.py --doi-chieu BAN_GHI_A BAN_GHI_B [--che-do rank]     # 2 bot đấu nhau: sổ của A viết về B so với túi + log bấm của chính B (và ngược lại). CHƯA có bản ghi nào để chạy thật
Dấu đối chiếu (cờ dùng chung chỉ kiểm bắt sự kiện): byte thô của người (+0xa1 nhốt, +0xa6 bất tử, +0xa7 khiên, +0xdc ms khiên, +0xb4 tốc, +0x8c nhảy), túi món của mình (0x7bcb30, khoá "tui"),
log bấm món (sk pro_bam), sổ tay của não (sk pro_cham: da_cuu, da_khien), tầm thật từng quả (pw lúc có Radar), và các lần Codex đã đếm ở review lô 4, 5 (bảng CODEX dưới đây).
Chạy qua do_dac/nang.sh, từng cái một."""
import argparse, os, struct, sys, time, zlib
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D); sys.path.insert(0, os.path.join(D, "..", "do_dac"))
from so_dich import TS, SoDich, HoSo, phat_lai, tom_tat, DO_CUU, DO_DANH, TEN_MON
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
K = TS["kiem"]


def thieu(ly_do):
    print("THIẾU MẪU", ly_do)
    HONG.append(ly_do)



def xem(ten, dung, *them): print(("  ĐẠT " if dung else "  KHÔNG ") + ten, *(() if dung else them)); HONG.append(ten) if not dung else None


def pv(ds, q):
    ds = sorted(ds)
    return ds[min(int(len(ds) * q), len(ds) - 1)] if ds else float("nan")


# ---------------------------------------------------------------------------------------------------- sự thật từ bản ghi (độc lập với so_dich)
def su_that(file):
    """-> dict: khien [(tên, giờ bật theo ms đếm ngược, gio, ms)], nhot [(tên, t vào, t ra, gio ra, bất tử lúc ra / 3 mẫu sau, sống)], tui (dùng, nhặt), bam, cham, toc [(t, tên, tốc)], nhay, ten, het"""
    ra = {"khien": [], "nhot": [], "bam": {}, "cham": [], "toc": [], "nhay": [], "so_nhot": {}, "gio_cuoi": 0.0, "t_gio": [], "doi_o_nhat": []}
    ra.update(bam_tieu=[], giam_tieu=[], pet={}, cuu=set(), id={}, mau_tui=0, tho=set(), hu=False,
              dem_tang={}, bat_tu={}, co_do=False)
    lan = {}
    tn_cu = None; tui_cu = None; ten = {}; cu = {}; dang = {}; cho_bt = []; tui0 = None; tui = None; dung = {}; nhat = {}; minh = None
    for s, ev in doc_ban_ghi(file):
        if ev is not None:
            k = ev.get("sk")
            if k == "vao_tran": tui0 = dict(ev.get("tui") or {}); tui = dict(tui0); dung = {}; nhat = {}
            elif k == "o_them": ra["pet"].update(ev.get("pet", {}))
            elif k == "o_them_loi": thieu("lỗi đọc o_them")
            elif k == "pro_bam":
                ra["bam"][ev["mon"]] = ra["bam"].get(ev["mon"], 0) + 1
                if ev["mon"] == "dart": ra["bam_tieu"].append(ev["t"])
            elif k == "pro_cham": ra["cham"].append(ev)
            continue
        if s["man"] != 4 or not s["nguoi"]: continue
        t = s["t"]; gio = s["gio"]; ra["gio_cuoi"] = gio
        if s.get("do") is not None: ra["co_do"] = True
        if not ra["t_gio"] or t - ra["t_gio"][-1][0] > 0.25: ra["t_gio"].append((t, gio))
        for i, n in enumerate(s["nguoi"]):
            ten[i] = n["ten"]
            ra["id"][i] = n["id"]
            if n["minh"]:
                minh = n["ten"]
                ra["id_minh"] = n["id"]
        if s.get("hieu_ung") is not None:
            ra["hu"] = True
            for ai, hinh, tg, _ in s["hieu_ung"]:
                if hinh and "Pet_EffectSave" in hinh: ra["cuu"].add((ai, tg))
        z = s.get("tui")
        if tui is not None and z and z is not tui_cu:
            ra["mau_tui"] += 1
            tui_cu = z; tang = [k for k, v in z.items() if v is not None and tui.get(k) is not None and v > tui[k]]
            for k, v in z.items():
                c = tui.get(k)
                if gio <= 0.0: pass                                              # đang đếm ngược: chưa dùng được món nào, túi đổi là do số cũ của trận trước được nạp lại
                elif c is not None and v is not None and v != c:
                    if v > c: nhat[k] = nhat.get(k, 0) + v - c
                    elif tang and k in ("needle", "scanner", "dart", "spring", "shield", "pin", "remote", "hbomb", "trap", "banana", "drill", "radar"): ra["doi_o_nhat"].append((round(gio, 2), k, tang))
                    else:
                        if k == "dart": ra["giam_tieu"].extend([t] * (c - v))
                        dung[k] = dung.get(k, 0) + c - v       # dòng trên: món này giảm ĐÚNG LÚC món khác tăng = nhặt món mới đè lên món nhặt trước (ô nhặt chỉ giữ 1 món), không phải dùng
                if v is not None: tui[k] = v
        if s.get("so_nhot"):
            for i, v in s["so_nhot"].items():
                if v > ra["so_nhot"].get(i, 0):
                    ra["dem_tang"][i, v] = (t, gio)
                ra["so_nhot"][i] = v
        tn = s.get("tho_nguoi")
        if tn is not None and tn is not tn_cu:
            tn_cu = tn
            for i, h in tn.items():
                i = int(i)
                b = bytes.fromhex(h)
                if len(b) < 0x158: raise ValueError(f"tho_nguoi cụt ở {gio} s, người {i}")
                ra["tho"].add(i)
                c = cu.get(i); nhot, song, bt, kh = b[0xa1], b[0xa2], b[0xa6], b[0xa7]; ms = struct.unpack_from("<i", b, 0xdc)[0]; toc = struct.unpack_from("<i", b, 0xb4)[0]
                tg = struct.unpack_from("<f", b, 0x8c)[0]
                if c is not None and i in ten:
                    if bt and not c[2]: ra["bat_tu"].setdefault(ra["id"][i], []).append(t)
                    if kh and not c[3]: day = 4967 if ms > 3200 else 2967; ra["khien"].append((ten[i], t - max(day - ms, 0) / 1000.0, gio, ms, ra["id"][i]))
                    if nhot and not c[0]:
                        dang[i] = t
                        lan[i] = lan.get(i, 0) + 1
                    if c[0] and not nhot:
                        e = [ten[i], dang.pop(i, t), t, gio, bool(bt), bool(song), ra["id"][i], lan.get(i, 0)]; ra["nhot"].append(e)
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
    if not minh or not ra["t_gio"]: raise ValueError("thiếu mẫu trong trận hoặc thiếu mình")
    if not tui0 or ra["mau_tui"] < 2: raise ValueError("thiếu mẫu túi trước / sau")
    for k in BAT_BUOC:
        if any(tui0.get(a) is None or tui.get(a) is None for a in TUI[k]):
            raise ValueError("thiếu số tồn trong túi " + k)
    if not ra["hu"]: thieu("không có khoá hieu_ung")
    if not ra["co_do"]: thieu("không có nguồn đồ trên sàn")
    if not ra["tho"] or set(ten) - ra["tho"]: raise ValueError("thiếu tho_nguoi")
    ra["tui_dung"], ra["tui_nhat"], ra["tui0"], ra["minh"] = dung, nhat, tui0 or {}, minh
    return ra


# ---------------------------------------------------------------------------------------------------- chạy sổ trên 1 bản ghi
def song_moi(s):
    """chép s thành đối tượng MỚI như lúc đọc thẳng từ game (để đo giờ đường chậm nhất)"""
    z = dict(s); z["nguoi"] = [dict(n) for n in s["nguoi"]]; z["bong"] = [tuple(b) for b in s["bong"] or ()]; z["tia"] = [tuple(b) for b in s["tia"] or ()]; z["do"] = [tuple(b) for b in s["do"] or ()]
    if s.get("do") is None: z["do"] = None
    if s.get("hieu_ung") is not None: z["hieu_ung"] = [tuple(b) for b in s["hieu_ung"]]
    th = s["tho"]
    z["tho"] = {"nguoi": [b[:1] + b[1:] if b else b for b in th["nguoi"]], "bong": [b[:1] + b[1:] if b else b for b in th["bong"]], "bay": [b[:1] + b[1:] for b in th["bay"]]}
    return z


def che_pw(s):
    """coi như KHÔNG bật Radar: bóng không có hình riêng (của máy) thì pw = 0 (SO_DO mục A)"""
    z = dict(s); z["bong"] = [b if b[6] else b[:5] + [0] + b[6:] for b in s["bong"] or ()]
    return z


def chay(file, in_sk=False, st=None):
    ten = os.path.basename(file)[:15]
    co = {}
    moc = {}
    luot = {}
    for e in (st or {}).get("nhot", []):
        if e[4] and e[5]: moc.setdefault(e[6], []).append(e[2])
        luot.setdefault(e[6], []).append(e)
    vet = {}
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
            so = sd.so[n["id"]]
            if so.may and st is not None:
                # Đối chứng từ byte nhả + bất tử. Không lấy trần, số dùng hoặc nhặt từ sổ.
                ds = co.setdefault(so.id, dict(n=0, sai=0, sai_nhat=0, som=None, dung=0, lan=0))
                while ds["dung"] < len(moc.get(so.id, ())) and moc[so.id][ds["dung"]] <= s["t"]:
                    ds["dung"] += 1
                nhat = sum(g <= s["gio"] for g in K["kim_soi"].get(ten, {}).get(so.ten, ()))
                bat = sd.het_kim(so)
                hang = luot.get(so.id, ())
                if ds["lan"] < len(hang):
                    e = hang[ds["lan"]]
                    if s["t"] >= e[1]:
                        # Cờ lúc nhả có thể vừa bật do tiêu Kim ở chính nhịp đó.
                        # Chỉ xét trước nhả cho tự thoát, kiểm bạn cứu cả lúc nhả.
                        v = vet.setdefault((so.id, e[7]), dict(tung=set(), cuoi={}, kip_ra=None))
                        co_nay = sd.co_cuu(so)
                        if co_nay["het_kim"] != bat: raise ValueError("hai đường đọc cờ Kim lệch")
                        if s["t"] < e[2]:
                            v["cuoi"] = co_nay
                            v["tung"].update(k for k, dung in co_nay.items() if dung)
                        else:
                            v["kip_ra"] = co_nay["dong_doi_kip_cuu"]
                            ds["lan"] += 1
                ds["n"] += 1
                ds["sai"] += bat != (ds["dung"] >= K["kim_de"])
                ds["sai_nhat"] += bat != (ds["dung"] >= K["kim_de"] + nhat)
                if bat and ds["dung"] < K["kim_de"] + nhat and ds["som"] is None: ds["som"] = s["gio"]
            toc_n += 1; toc_sai += so.toc != n["toc"]
            if n["minh"] and len(so.v_ls) >= 9 and goi != vls_cu:              # tốc ĐO của sổ so với ô nhớ tốc của MÌNH (ô này đúng từng nấc), mỗi gói 1 lần
                vls_cu = goi; vd = sd.toc_do(so); do_minh[0] += 1; do_minh[1] += abs(vd / 33.3 - n["toc"]) <= 0.6
            w = vt.get(n["id"])
            if w is not None and w[2] != goi and (n["x2"] != w[0] or n["y2"] != w[1]):
                dt = goi - w[2]; d = abs(n["x2"] - w[0]) + abs(n["y2"] - w[1])
                if 25 <= dt <= 45 and d < 30 and (n["x2"] == w[0] or n["y2"] == w[1]) and not n["thu"] and not so.keo and not n["nhot"] and w[3] == n["toc"]: toc_do.setdefault((n["ten"], n["toc"]), []).append(d / dt * 1000.0)
            if w is None or w[2] != goi: vt[n["id"]] = (n["x2"], n["y2"], goi, n["toc"])
    if in_sk:
        for t, g, ten, ai, kw in sd.nk: print("    g%7.2f %-16s %-10s %s" % (g, ten, ai or "", kw))
    return sd, sd2, sd3, {"co": co, "vet": vet, "gio1": gio1, "gio3": gio3, "toc_sai": toc_sai, "toc_n": toc_n, "cham": cham, "toc_do": toc_do, "do_minh": do_minh}


def cong(k, dat, tong=1, **them):
    z = BANG.setdefault(k, {"dat": 0, "tong": 0}); z["dat"] += dat; z["tong"] += tong
    for a, b in them.items(): z.setdefault(a, []).extend(b if isinstance(b, list) else [b])


def cham_tieu(st, sd):
    """Mỗi bấm và mỗi lần giảm túi chỉ ghép một lần. Không có dấu nổ vẫn giữ mẫu."""
    giam = list(st["giam_tieu"])
    may = sd.minh.id
    phat = [(kw["luc"], "nghi nổ") for t, g, k, a, kw in sd.nk if k == "phi_tieu_nghi" and kw["id"] == may]
    phat.extend((e["t"], "chưa rõ" if e["trung"] is None else "nghi trúng" if e["trung"] else "không thấy nổ")
                for e in sd.phat_tieu if e["ung_vien"] == [may])
    for t in st["bam_tieu"]:
        doi = next((x for x in giam if 0 <= x - t <= K["ghep_tui"]), None)
        if doi is not None: giam.remove(doi)
        uv = [(u - t, i) for i, (u, _) in enumerate(phat) if 0 <= u - t <= K["ghep_tieu"]]
        nhan = phat.pop(min(uv)[1])[1] if uv else "không thấy dấu, có thể hụt"
        print(f"   Tiêu bấm t={t:.3f}, túi {'giảm' if doi is not None else 'chưa rõ'}, {nhan}")
        if doi is not None: cong("tieu_phat", bool(uv))
    for t in giam: cong("tieu_phat", False)
    cong("tieu_du", len(phat), 1)
    if phat or giam: print("   Tiêu dư dấu", phat, "giảm túi chưa ghép", giam)


def kiem_tran(ten, file, o):
    print(f"\n================ {ten} ================")
    st = su_that(file); sd, sd2, sd3, them = chay(file, o["su_kien"], st); minh = st["minh"]; may = [so for so in sd.thu_tu if so.may]
    if not them["gio1"] or not sd.minh: raise ValueError("thiếu mẫu phát lại")
    if len(may) != K["so_may"]: thieu(f"{ten} có {len(may)} máy")
    if any(so.thieu - {"kim"} for so in sd.thu_tu): thieu(f"{ten} thiếu byte thô")
    gio_cua = lambda t: min(st["t_gio"], key=lambda z: abs(z[0] - t))[1] + (t - min(st["t_gio"], key=lambda z: abs(z[0] - t))[0]) if st["t_gio"] else 0.0
    if o["bang"]: print(sd.bang())
    for z in sd2.nk_tam:
        if (ten == "20261219_232748" and z["id"] == 35) or (ten == "20261220_060434" and abs(z["gio_no"] - 26.34) < K["khop_s"]):
            duoi, that_ = z.get("tam_duoi"), z.get("tam_that")
            pw = next((q["pw"] for q in sd.nk_tam if q["id"] == z["id"]), None)
            print(f"   A5 #{z['id']} nổ {z['gio_no']:.3f}, pw {pw}, dưới {duoi}, đúng hẳn {that_}")
            xem("A5 bỏ cánh mâu thuẫn", bool(pw) and (that_ is None or that_ == pw) and
                (duoi or 0) <= pw and (ten != "20261219_232748" or duoi == 3))
    # ---- 1. khiên của máy
    ids = {x.id for x in may}
    that = [z for z in st["khien"] if z[4] in ids]; so_kh = [(ai, t, g, kw) for t, g, k, ai, kw in sd.nk if k == "khien" and kw["id"] in ids]; da = set(); lech = []; sot = []
    for ai, t0, g, ms, id_ in that:
        uv = [(abs(t - t0), j) for j, (a, t, _, kw) in enumerate(so_kh) if kw["id"] == id_ and j not in da and abs(t - t0) < 0.5]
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
        kh = sum(1 for a, t, _, _ in so_kh if a == e["ai"] and t <= e["t"] + 0.005)
        nhan = [w["nho"] for so in may if so.ten == e["ai"] for w in so.mau["kim"]
                if w["t"] <= e["t"] + K["lech_nao"]]
        cuu = nhan.count("kim") + nhan.count("pet")
        ca_nghi = cuu + nhan.count("nghi_kim")
        if e.get("da_khien") is None or e.get("da_cuu") is None:
            thieu("pro_cham thiếu bộ đếm")
            continue
        ok = e["da_khien"] == kh; cong("nao_khien", ok)
        if not ok: print(f"   !! não ghi {e['ai']} da_khien {e.get('da_khien')} lúc t {e['t']:.2f}, sổ {kh}")
        ok = e["da_cuu"] == cuu; cong("nao_cuu", ok)
        cong("nao_ca_nghi", e["da_cuu"] == ca_nghi)
        if not ok: print(f"   !! não ghi {e['ai']} da_cuu {e.get('da_cuu')} lúc t {e['t']:.2f}, sổ {cuu}")
    # ---- 2. thoát nhốt của máy
    so_th = [(ai, t, g, kw) for t, g, k, ai, kw in sd.nk if k == "thoat" and ai != minh]; so_ch = [(ai, t, g) for t, g, k, ai, kw in sd.nk if k == "chet" and ai != minh]
    that = [z for z in st["nhot"] if z[6] in ids]; loai = {}; lech_x = 0; khac = 0; n_that = {"kim": 0, "ban_cuu": 0, "chet": 0}
    con = [(so.id, e) for so in may for e in so.mau["kim"]]
    for ai, t_vao, t_ra, g, bt, song, i, lan in that:
        dung_ = "chet" if not song else "kim" if bt else "ban_cuu"
        n_that[dung_] += 1
        uv = [(abs(e["t"] - t_ra), j) for j, (id_, e) in enumerate(con)
              if id_ == i and e["lan"] == lan and abs(e["s"] - (t_ra - t_vao)) <= K["khop_s"]
              and abs(e["t"] - t_ra) <= K["khop_s"]]
        mau = con.pop(min(uv)[1])[1] if uv else {}
        thay = mau.get("nho")
        cong("dau_thoat", mau.get("tu_thoat") == bool(song and bt))
        v = them["vet"].get((i, lan))
        if not v or not v["cuoi"]:
            thieu(f"{ten} {ai} lượt {lan} thiếu cờ trước nhả")
        else:
            for k in ("het_kim", "het_han_c1", "het_han"):
                bat = k in v["tung"]
                cong(k, bat, 1, tu=int(bat and song and bt), ban=int(bat and song and not bt),
                     cuoi=int(v["cuoi"][k] and song and not bt), kip=int(bat and song and not bt and v["kip_ra"] is True))
                if bat and song and bt: xem(f"{ten} {ai} tự thoát sau {k} lúc {g}", False)
            if song and not bt and "het_kim" in v["tung"]:
                print(f"   Sau cờ {ai} nhả {g:.3f} không bất tử, hết hẳn từng bật {'het_han' in v['tung']}, "
                      f"trước nhả {v['cuoi']['het_han']}, đồng đội kịp lúc nhả {v['kip_ra']}")
        if thay == "nghi_kim": print(f"   Giữ nghi Kim {ai} lượt {lan}, nhả {g:.3f}")
        loai[thay] = loai.get(thay, 0) + 1; lech_x += thay != dung_; khac += thay == "khac"
    print(f"2. THOÁT NHỐT MÁY: byte thô có {len(that)} lần nhốt = Kim (có bất tử) {n_that['kim']} + bạn cứu (không bất tử) {n_that['ban_cuu']} + chết {n_that['chet']}; sổ xếp {loai}, lệch {lech_x}, 'khac' {khac}")
    cong("thoat_xep", len(that) - lech_x, len(that) + len(con), khac=[khac])
    cong("kim_chac", loai.get("kim", 0), n_that["kim"], nghi=loai.get("nghi_kim", 0))
    if con: print("   Dư lượt", [(i, e["lan"]) for i, e in con])
    for so in may:
        game = st["so_nhot"].get(so.id)
        if game is None: thieu(f"{ten} thiếu so_nhot của {so.ten}")
        else:
            cong("nhot_dem", game == so.lan_nhot)
            cong("nhot_bu", game == so.lan_nhot + so.sot)
        for lot in so.lot:
            tg = st["dem_tang"].get((so.id, lot["lan_game"]))
            bt = any(abs(t - lot["t_dem"]) <= K["khop_s"] for t in st["bat_tu"].get(so.id, ()))
            dung = tg is not None and abs(tg[0] - lot["t_dem"]) <= K["khop_s"]
            print(f"   Lọt mẫu {so.ten} lượt game {lot['lan_game']} tại {lot['gio']:.3f}, "
                  f"bộ đếm khớp {dung}, bất tử gần đó {bt}, chưa biết cách thoát")
            cong("lot_mau", dung, bt=int(bt))
            if not dung: thieu("không thấy bước tăng bộ đếm trong file")
        d = them["co"][so.id]
        cong("nhat_them", so.nhat.get("kim", 0), 1, nghi=so.nghi.get("kim", 0))
        cong("kim_de", max(d["dung"], so.da["kim"]) <= K["kim_de"])
        cong("kim_co", not d["sai"], 1, sai=d["sai"], n=d["n"])
        if ten in MAC_DINH:
            nhat = K["kim_soi"].get(ten, {}).get(so.ten, ())
            cong("kim_nhat", max(d["dung"], so.da["kim"]) <= K["kim_de"] + len(nhat))
            cong("co_nhat", not d["sai_nhat"], 1, sai=d["sai_nhat"], n=d["n"])
        print(f"   {so.ten} nhốt {so.lan_nhot} (game {game}), Kim {so.da['kim']}, lệch cờ theo đề {d['sai']}/{d['n']} nhịp, bật sớm lần đầu {d['som']}")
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
            cong("lo4_dem", 1)
            g0 = c["tu"] - 0.05
            for k, v in (("thoat", sum(1 for z in that if gio_cua(z[1]) >= g0 and z[5])), ("bat_tu", sum(1 for a, _, _, kw in so_th if kw["nho"] == "kim" and kw["gio"] - kw["nhot_s"] >= g0)),
                         ("ban_cuu", sum(1 for a, _, _, kw in so_th if kw["nho"] == "ban_cuu" and kw["gio"] - kw["nhot_s"] >= g0)), ("chet", sum(1 for z in that if gio_cua(z[1]) >= g0 and not z[5]))):
                BANG.setdefault("lo4", {}).setdefault(k, 0); BANG["lo4"][k] += v
    # ---- 3. sổ của chính mình so với túi
    m = sd.minh; dong = []; sai4 = []
    for k in DO_CUU + DO_DANH:
        tui = sum(st["tui_dung"].get(a, 0) for a in TUI[k]); so_dem = m.nghi_dung.get(k, 0) if k == "phi_tieu" else m.da[k]; bam = sum(st["bam"].get(a, 0) for a in TUI[k]); ok = so_dem == tui
        if k == "kim":
            nghi = sum(w["nho"] == "nghi_kim" for w in m.mau["kim"])
            cong("minh_kim_nghi", tui == so_dem + nghi, chac=so_dem, nghi=nghi, tui=tui)
        if tui or so_dem or bam: dong.append(f"{TEN_MON[k]} sổ {so_dem} / túi {tui} / bấm {bam}{'' if ok else ' ✗'}")
        cong("minh_" + ("4mon" if k in BAT_BUOC else "phi_tieu" if k == "phi_tieu" else "khac"), ok)
        if k in BAT_BUOC and not ok: sai4.append(k)
    nhat_tui = {k: v for k, v in st["tui_nhat"].items() if v}; print(f"3. SỔ CỦA MÌNH ({minh}) so với TÚI thật (số món túi giảm) và log bấm: " + " · ".join(dong) + f". Túi tăng do nhặt {nhat_tui}, sổ thấy nhặt {dict(m.nhat)}"
                                                                     + (f". Nhặt món mới đè món nhặt cũ (không tính là dùng): {st['doi_o_nhat']}" if st["doi_o_nhat"] else ""))
    cham_tieu(st, sd)
    ma = st["pet"].get(m.id)
    cong("pet_ma", bool(ma and "Pet051" in ma and sd.xem(m)["pet"]["ten"] == "Thủy Long"))
    cong("minh_tran", not sai4); cong("pet_cuu", st["hu"] and m.pet_da == sum(i == m.id for i, _ in st["cuu"]), 1, cuu=[m.pet_da], nhot=[m.lan_nhot]); cong("minh_nhat_kim", m.nhat.get("kim", 0) + m.nghi.get("kim", 0) >= st["tui_nhat"].get("needle", 0) >= m.nhat.get("kim", 0) - len(st["doi_o_nhat"]))
    x = sd.xem(m); print(f"   pet: sổ ghi '{x['pet']['ten']}' [{x['pet']['chac']}], mã pet trong bản ghi {ma}; mình bị nhốt {m.lan_nhot} lần, pet cứu {m.pet_da}, Kim {m.da['kim']}")
    # ---- 4. tốc, tầm
    sai = []
    for (ai, toc), v in sorted(them["toc_do"].items()):
        if len(v) >= K["toc_mau"]: tv = pv(v, .5); sai.append((ai, toc, round(tv / 33.3, 2), len(v)))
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
            if chu is None:
                if z["ung_vien"] and z["id"] in pw: ngo.append(z["tam_uoc"] - pw[z["id"]])
                continue
            if chu.minh: continue
            that_ = pw.get(z["id"])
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
        cong(k, tb <= K["tb_ms"] and p99 <= K["p99_ms"], 1, tb=[tb], p99=[p99], lon=[max(ds) / 1e6])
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
        x = tom_tat(tran); p = x["phan_xa"]; a = p["tat_ca"]; rv = x["roi_vung"]; k = x["khien"]; th = x["thoat_nhot"]; du += a["n"] >= K["mau_phan_xa"]
        print(f"{next(iter(tran.values()))['ten']} {ai}: {x['so_tran']} trận, {p['so_mau_tho']} mẫu thô → {a['n']} mẫu hợp lệ, thời gian quan sát chưa trừ mạng, đổi hướng có ích sau p20 {a['p20']} / p25 {a['p25']} / trung vị {a['tv']} / p75 {a['p75']} s; rời vùng nổ trung vị {rv['tv']} s (p25 {rv['p25']}, p75 {rv['p75']}, n {rv['n']}); riêng bom của mình trung vị {x['roi_vung_bom_minh']['tv']} s (n {x['roi_vung_bom_minh']['n']}; số đo tay cũ 0,23 s)")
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
    def __init__(self, che_do="rank", ma="C20", **kw):
        self.ma = ma
        self.sd = SoDich(che_do, **kw); self.t = 100.0; self.goi = 5000; self.a = {}; self.b = {}; self.tho_b = {}; self.tia = []; self.hu = []; self.bong = []; self.tb = []; self.do = []; self.bay = []; self.sk = []
        self.nhip(0.0)

    def nhip(self, dt=0.02, **doi):
        self.t += dt; self.goi += int(dt * 1000); self.b.update(doi)
        s = {"t": self.t, "gio": self.t - 100.0, "con": 100, "man": 4, "xong": 0, "luoi": "0" * 195, "goi": self.goi, "nguoi": [dict(_nguoi("pA", "Minh", "C18", 100, 100, True), **self.a), dict(_nguoi("pB", "DoiThu", self.ma, 300, 100), **self.b)],
             "bong": list(self.bong), "tia": list(self.tia), "do": list(self.do), "soi": [], "hieu_ung": list(self.hu or ()), "so_nhot": {}, "tho": {"nguoi": [_tho(), _tho(doi=1, **self.tho_b)], "bong": list(self.tb), "bay": list(self.bay)}}
        if self.hu is None: s.pop("hieu_ung")
        s.update(getattr(self, "them", {}))
        if getattr(self, "dao", False):
            s["nguoi"].reverse()
            s["tho"]["nguoi"].reverse()
        e = self.sd.nhip(s); self.sk += e; return e

    def chay(self, giay, **doi):
        self.nhip(0.02, **doi)
        for _ in range(int(giay / 0.02)): self.nhip()

    def xem(self): return self.sd.xem("pB")


def thu_pet():
    for tre in (0, .12, .18, .4):
        b = Ban()
        b.chay(.1, nhot=1)
        if tre: b.nhip(nhot=0, bat_tu=1)
        gio = b.goi
        som = False
        for _ in range(max(0, round(tre / .02) - 1)):
            b.nhip()
            som |= b.xem()["het_kim"]
        b.hu = [("pB", "Pet_EffectSave", gio, 1)]
        b.chay(.34, nhot=0, bat_tu=1)
        b.chay(.36, nhot=1, bat_tu=0)
        x = b.xem()
        xem(f"A1 pet trễ {tre} s", not som and x["pet"]["da_cuu"] == 1 and not x["het_han"] and
            x["do_cuu"]["kim"]["con_toi_da"] == 1 and b.sd.so["pB"].mau["kim"][0]["nho"] == "pet")
    for mat in ("mất khoá", "đứt mẫu"):
        b = Ban()
        b.chay(.1, nhot=1)
        if mat == "mất khoá": b.hu = None
        b.nhip(.18 if mat == "đứt mẫu" else .02, nhot=0, bat_tu=1)
        b.hu = []
        b.chay(TS["thoat"]["sua_muon"])
        xem("A1 " + mat, b.xem()["do_cuu"]["kim"]["con_toi_da"] == 1
            and b.sd.so["pB"].mau["kim"][0]["nho"] == "nghi_kim")
    b = Ban()
    b.nhip(nhot=1)
    b.nhip(nhot=0, bat_tu=1)
    gio = b.goi
    b.nhip(nhot=1, bat_tu=0)
    b.nhip(nhot=0, bat_tu=1)
    b.hu = [("pB", "Pet_EffectSave", gio, 1)]
    b.chay(TS["thoat"]["sua_muon"])
    xem("A1 hai lượt sát nhau", sorted((e["lan"], e["nho"]) for e in b.sd.so["pB"].mau["kim"]) == [(1, "pet"), (2, "kim")])
    b = Ban()
    b.nhip(nhot=1)
    b.nhip(nhot=0, bat_tu=1)
    b.chay(TS["thoat"]["sua_muon"] - .06)
    b.them = {"nguoi": [_nguoi("pA", "Minh", "C18", 100, 100, True)]}
    b.chay(.1)
    xem("A1 thiếu riêng người chờ pet lúc chốt", b.xem()["do_cuu"]["kim"]["con_toi_da"] == 1
        and b.sd.so["pB"].mau["kim"][0]["nho"] == "nghi_kim")


def thu_vong_hai():
    b = Ban("may", ma="N01", toi_da_rieng={"pB": {"kim": 1}})
    b.do = [(7, 2, 41, 0)]
    b.nhip(nhot=1)
    b.do = []
    sk = b.nhip(nhot=0, bat_tu=1)
    xem("V2 nhả cùng nhịp mất 41, nhật ký không báo hết sớm",
        not b.xem()["het_kim"] and [d["het_kim"] for k, _, d in sk if k == "thoat"] == [False])
    b = Ban("may", ma="N01")
    b.nhip(bat_tu=1)
    b.them = {"so_nhot": {"pB": 1}}
    b.chay(.4)
    x = b.xem()["nhot"]
    xem("V2 bộ đếm tăng sau bất tử, thiếu sườn nhốt", x.get("tong") == 1 and x["lan"] == 0
        and x["lot_mau"][0]["bat_tu"] and x["kim"] == 0 and not b.xem()["het_han"])
    b = Ban("may", ma="N01")
    b.them = {"so_nhot": {"pB": 1}}
    b.nhip()
    b.chay(.35, nhot=1)
    xem("V2 bộ đếm đến trước sườn nhốt không đếm đôi", b.xem()["nhot"]["sot"] == 0)
    b = Ban(toi_da_rieng={"pB": {"kim": 0, "pet_luot": 0, "khien": 0, "khien_doi": 0}})
    ban = _nguoi("pC", "Ban", "C01", 326, 100)
    b.them = {"nguoi": [_nguoi("pA", "Minh", "C18", 100, 100, True),
                         _nguoi("pB", "DoiThu", "C20", 300, 100, nhot=1), ban],
              "tho": {"nguoi": [_tho(), _tho(doi=1), _tho(doi=1)], "bong": [], "bay": []}}
    for thay, kip in (({}, True), ({"nhot": 1}, False), ({"nhot": 0, "song": 0}, False),
                       ({"song": 1, "x2": 580}, False), ({"x2": 326}, True)):
        ban.update(thay)
        b.nhip()
        x = b.xem()
        xem(f"V2 đồng đội {thay} kịp cứu {kip}", x.get("dong_doi_kip_cuu") is kip and x.get("het_han_c1")
            and x["het_kim"] and x["het_han"] != kip and x["het_sach"] != kip)
    b = Ban("may", ma="N01")
    b.nhip(nhot=1)
    b.hu = [("?", "", b.goi, 1)]
    b.nhip()
    b.hu = [("pA", "ShieldFlash", b.hu[0][2], 1)]
    b.nhip(nhot=0, bat_tu=1)
    xem("V2 dòng trống khớp ShieldFlash gần kề", b.xem()["do_cuu"]["kim"]["da"] == 1)
    b = Ban("may", ma="N01")
    b.nhip(nhot=1)
    b.hu = [("?", "", b.goi, 1)]
    b.nhip()
    b.hu = [("pA", "ShieldFlash", b.hu[0][2], 2)]
    b.nhip(nhot=0, bat_tu=1)
    xem("V2 trùng giờ khác dấu không tự gỡ nghi", not b.xem()["do_cuu"]["kim"]["da"])
    b = Ban("may", ma="N01")
    b.nhip(nhot=1)
    b.nhip(nhot=0, bat_tu=1)
    b.chay(.66)
    b.hu = [("pB", "V/Item/ShieldFlash", b.goi, 2), ("pA", "V/Item/GinsengEffectOff", b.goi + 1, 2),
            ("?", "", b.goi, 2), ("?", "", b.goi + 1, 2)]
    b.nhip()
    xem("V2 dòng trống lặp khiên và hết Sâm sau nhả", b.xem()["do_cuu"]["kim"]["da"] == 1)
    b = Ban()
    b.nhip(nhot=1)
    b.nhip(nhot=0, bat_tu=1)
    b.hu = [("pA", "ShieldFlash", b.goi, 2), ("?", "", b.goi, 2)]
    b.nhip()
    b.hu = []
    b.chay(TS["thoat"]["sua_muon"])
    x = b.xem()
    xem("V2 người có thể mang pet, trùng khiên vẫn giữ Kim",
        x["nhot"].get("tu_thoat") == 1 and x["nhot"]["kim"] == 0 and not x["het_kim"])
    for ai, hinh in (("?", "Pet_EffectSave"), ("pB", ""), ("?", "")):
        b = Ban(pet={"pB": "Pet051"})
        b.chay(.1, nhot=1)
        b.nhip(nhot=0, bat_tu=1)
        gio = b.goi
        b.chay(.14)
        b.hu = [(ai, hinh, gio, 4)]
        b.nhip()
        b.hu = []
        b.chay(TS["thoat"]["sua_muon"])
        b.chay(.36, nhot=1, bat_tu=0)
        x = b.xem()
        xem(f"V2 pet lúc +0,18 s, ID {ai}, hình {hinh or 'trống'}", not x["het_kim"] and not x["het_han"]
            and x["do_cuu"]["kim"]["con_toi_da"] == 1 and x["pet"]["da_cuu"] == 0
            and b.sd.so["pB"].mau["kim"][0]["nho"] == "nghi_kim")
    for mat in (None, []):
        b = Ban()
        b.do = [(7, 2, 41, 0)]
        b.nhip()
        b.them = {"do": mat}
        b.nhip()
        b.them.clear()
        b.chay(.3)
        xem(f"V2 41 hiện lại sau do={mat}", not b.xem()["nhat"] and not b.xem()["nghi"])
    b = Ban(toi_da_rieng={"pB": {"kim": 0, "pet_luot": 0}})
    b.them = {"do": None}
    b.chay(.4, nhot=1)
    xem("V2 thiếu nguồn đồ không kết luận hết", not any(b.xem()[k] for k in ("du_mau", "het_kim", "het_han", "het_sach")))
    b = Ban()
    b.do = [(7, 2, 41, 0)]
    b.nhip()
    b.do = []
    b.nhip()
    b.nhip(song=0, guc=1)
    b.nhip(song=1, guc=0)
    b.chay(.25)
    xem("V2 huỷ hẹn nhặt qua hồi sinh", not b.xem()["nhat"] and not b.xem()["nghi"])
    b = Ban(ma="N01")
    b.nhip(khien=1, khien_ms=2967)
    x = b.xem()
    xem("V2 rank N có khiên nhưng trần tay bằng 0", x["do_cuu"]["khien"]["da"] == 0
        and x["do_cuu"]["khien"]["con_toi_da"] == 0 and x["dong_ho"]["khien"] > 0)


def thu_nhat():
    for dx in (0, 27, 40):
        b = Ban(toi_da_rieng={"pA": {"kim": 0}, "pB": {"kim": 0}})
        b.a.update(x2=300 + dx)
        b.do = [(7, 2, 41, 0)]
        b.chay(.1)
        b.do = []
        b.nhip()
        tat = all(not x["het_kim"] for x in b.sd.tat_ca())
        b.chay(.2)
        xem(f"A2 cách {dx} px, tắt ngay cả hai", tat and (dx == 40 or all(x["nghi"].get("kim") == 1 for x in b.sd.tat_ca())))
    for ma in (2, 4):
        b = Ban()
        b.a.update(x2=300)
        b.do = [(7, 2, ma, 0)]
        b.chay(.1)
        b.do = []
        b.chay(.2)
        xem(f"A2 đồng ô mã {ma} không cộng đôi", all(not s.nuoc and s.ultra < 0 for s in b.sd.thu_tu))
    b = Ban(toi_da_rieng={"pB": {"kim": 0}})
    b.do = [(8, 2, 41, 0)]
    b.chay(.1)
    b.do = []
    b.nhip()
    xem("A2 ứng viên duy nhất cách 40 px", not b.xem()["het_kim"])
    for tia in (True, False):
        b = Ban()
        b.do = [(7, 2, 41, 0)]
        b.bong = [(1, 1, 2, 0, 0, 0, "")]
        b.chay(.1)
        b.do = []
        b.nhip()
        b.bong = []
        if tia: b.tia = [(7, 2, .6, 2, 2)]
        b.nhip(.04)
        b.chay(.2)
        xem("A2 " + ("tia trễ một gói" if tia else "thiếu pw không quét 10 ô"),
            b.xem()["nghi" if tia else "nhat"].get("kim") == 1)


def thu_doi():
    b = Ban()
    b.sd = SoDich("rank")
    b.nhip(12, nhot=1)
    x = b.xem()
    b.nhip(.645, nhot=0, bat_tu=1)
    b.chay(.4)
    xem("A3 vào giữa nhốt, hở 0,645 s", x["nhot"]["da_s"] == 0 and not x["het_han"]
        and b.xem()["pet"]["da_cuu"] == 0 and not b.xem()["het_kim"])
    b.nhip(nhot=1)
    b.nhip(nhot=0, song=0, guc=1)
    chet = not b.xem()["song"]
    b.nhip(song=1, guc=0, bat_tu=0)
    song = b.xem()["song"] and not b.xem()["dong_ho"]
    b.nhip(nhot=1)
    b.nhip(nhot=0, song=0, guc=1)
    b.chay(.4)
    xem("A3 sống lại, bắt lần chết sau", chet and song and not b.xem()["song"] and sum(e[0] == "chet" for e in b.sk) == 2)


def thu_rank():
    for ma in ("N01", "C20"):
        b = Ban(ma=ma, toi_da_rieng={"pB": {"khien_tu_dong": 3}})
        b.tia = [(7, 2, .6, 1, 0)]
        b.nhip(khien=1, khien_ms=2967)
        x = b.xem()["do_cuu"]
        xem("A4 rank khoá khiên tự động " + ma, x["khien_tu_dong"]["toi_da"] == x["khien_tu_dong"]["da"] == 0 and x["khien"]["da"] == int(ma == "C20"))
    b = Ban(toi_da_rieng={"pB": {"kim": 0}})
    b.nhip(nhot=1)
    b.nhip(.645)
    xem("A4 hở mẫu không bật C1", not b.xem()["het_han"])
    b = Ban(toi_da_rieng={"pB": {"kim": 0, "pet_luot": 0}})
    b.nhip(song=0, guc=1)
    xem("A4 chết không bật C1", not b.xem()["het_han"])
    b = Ban()
    b.chay(.4, nhot=1)
    xem("A4 nhốt kể cả Bẫy chuột, còn Kim", not b.xem()["het_han"])


def thu_dem():
    ds = []
    for dao in (False, True):
        b = Ban()
        b.dao = dao
        b.a.update(x2=300, x=300)
        tho = bytearray(0x90)
        tho[0x88] = tho[0x5c] = 1
        b.tb = [bytes(tho)]
        b.bong = [(8, 7, 2, 0, 0, 0, "")]
        b.nhip()
        ds.append((b.sd.bom[8]["ung_vien"], sorted((x.id, x.da["bong_dk"], x.nghi_dung.get("bong_dk"), x.dem_bst, x.bom_max) for x in b.sd.thu_tu)))
    xem("A5 cùng ô cùng bst, đảo người", ds[0] == ds[1] == (["pA", "pB"], [(i, 0, 1, 0, 0) for i in ("pA", "pB")]))
    b = Ban()
    b.them = {"phi_tieu": [(7, 2, 11, 2, 200)]}
    b.nhip()
    b.them["phi_tieu"] = [(7, 2, 11, 2, 100)]
    b.nhip()
    b.them["phi_tieu"] = []
    b.chay(.9)
    xem("A5 một tiêu hụt, ms thay đổi", len(b.sd.phat_tieu) == 1 and b.sd.phat_tieu[0]["trung"] is False)
    b = Ban("may", toi_da_rieng={"pB": {"kim": 1}})
    x = b.xem()["do_cuu"]
    xem("A5 Plus, khai riêng Kim", x["khien"]["con"] == 0 and x["khien"]["con_toi_da"] == 5 and
        x["khien"]["chac_con"] == "gia_dinh" and x["kim"]["con"] == 1)
    for tho in (None, {}, {"nguoi": [b"abc", b"abc"], "bong": [b"abc"], "bay": [b"abc"]}):
        b = Ban()
        b.them = {"tho": tho}
        b.bong = [(1, 7, 2, 0, 0, 0, "")]
        b.nhip(khien=1, khien_ms=2967, bat_tu=1)
        x = b.xem()
        xem(f"A5 thiếu byte {tho}", x["do_danh"]["lo_xo"]["chac"] == "khong_doc_duoc" and
            x["chac_dong_ho"] == {"khien": "doc_thang", "bat_tu": "gia_dinh"})


def thu_lay():
    b = Ban()
    b.bong = [(1, 1, 1, 0, 0, 2, "")]
    b.chay(2.9)
    b.bong += [(2, 7, 5, 0, 0, 2, ""), (3, 7, 6, 0, 0, 2, "")]
    b.chay(.2)
    b.bong = []
    b.tia = [(1, 1, .6, 0, 0), (7, 5, .6, 0, 0), (7, 6, .6, 0, 0)]
    b.chay(.1)
    xem("A5 nổ xa cùng nhịp không che cụm 2 quả lây", [z[2]["so_qua"] for z in b.sk if z[0] == "phi_tieu_nghi"] == [2])


def thu_phan_xa():
    thu_lay()
    b = Ban()
    b.sd.bay[(2, 2, "pin", "pA")] = 1
    b.bong = [(1, 2, 2, 1, 0, 7, "")]
    b.nhip()
    xem("A7 quả vừa đặt trên Đinh tạo nguy cơ mới", [k["l"] for k in b.sd.so["pB"].kt] == ["dinh"])
    b = Ban()
    tho = bytearray(0x90)
    tho[0x5c] = tho[0x88] = 1
    b.tb = [bytes(tho), bytes(tho)]
    b.bong = [(1, 2, 2, 1, 0, 6, ""), (2, 3, 2, 0, 0, 5, "")]
    b.nhip()
    so = b.sd.so["pB"]
    xem("A7 chỉ một mốc khi hai hộp cùng hiện", len(so.kt) == 1 and so.kt[0]["l"] == "dk")
    b.nhip(.04)
    b.nhip(.04, y2=96)
    b.nhip(.04, y2=79)
    xem("A7 thân còn chồng dù đổi ô", so.kt and so.kt[0]["rv"] is None)
    b.bong = []
    b.nhip(.04, y2=60)
    b.chay(1.)
    ds = so.mau["px"]
    xem("A7 giờ quan sát, chưa có trễ Đ1, ra cùng nhịp nổ không tính", len(ds) == 1 and ds[0]["rv"] is None and
        ds[0]["quan_sat"] == .08 and ds[0]["phan_xa"] is None and ds[0]["khoang"] is not None)
    b = Ban()
    b.bong = [(5, 2, 2, 1, 0, 7, "")]
    b.tb = [bytes(tho)]
    b.nhip()
    # Đi sang trái vẫn bị chặn bởi hộp. Rẽ lên sau đó mới hữu ích.
    b.nhip(.04, x2=296)
    b.nhip(.04, y2=96)
    ds = b.sd.so["pB"].kt
    xem("A7 bỏ rẽ vô ích, giữ lần có ích kế", len(ds) == 1 and ds[0]["hm"] == 2 and ds[0]["tre"] == .08)
    xem("A7 cùng tên tách theo ID, chế độ, nguồn", len(set(b.sd.mau_ho_so()) | set(Ban("may").sd.mau_ho_so()) |
        set(b.sd.mau_ho_so({"pB": "bot"}))) == 3)


def ban_gia():
    print("Các phép mới chưa thẩm định")
    thu_vong_hai()
    thu_phan_xa()
    b = Ban("may", ma="N01", toi_da_rieng={"pB": {"kim": 1}})
    lich = [(1, 0, False), (0, 1, True), (0, 0, True)]
    dung = True
    for nhot, bt, het in lich:
        b.nhip(nhot=nhot, bat_tu=bt)
        dung &= b.xem()["het_kim"] == het
    b.do = [(7, 2, 41, 0)]
    b.nhip()
    dung &= b.xem()["het_kim"]
    b.do = []
    for _ in range(12):
        b.nhip()
        dung &= not b.xem()["het_kim"]
    xem("A6 từng nhịp, biết tồn 1 rồi nhặt sau khi hết", dung)
    thu_dem()
    thu_rank()
    thu_doi()
    thu_pet()
    thu_nhat()
    print("================ BÀN GIẢ (lô-gic đối thủ là NGƯỜI; dấu thật của người khác CHƯA có bản ghi để kiểm) ================")
    b = Ban(); b.chay(0.1); b.chay(0.5, khien=1, khien_ms=2967); x = b.xem()
    xem("rank: địch bật khiên 3 s → Khiên dùng 1, còn 1, đồng hồ khiên ~2,4 s", x["do_cuu"]["khien"]["da"] == 1 and x["do_cuu"]["khien"]["con_toi_da"] == 1 and 2.3 < x["dong_ho"]["khien"] < 2.97, x["do_cuu"]["khien"], x["dong_ho"])
    b.chay(0.1, khien=0, khien_ms=0); b.chay(0.2, khien=1, khien_ms=4967); x = b.xem()
    xem("rank: khiên > 3,2 s → Khiên đội dùng 1, còn 0", x["do_cuu"]["khien_doi"]["da"] == 1 and x["do_cuu"]["khien_doi"]["con"] == 0, x["do_cuu"]["khien_doi"])
    b.chay(0.1, khien=0, khien_ms=0); b.tia = [(7, 2, 0.6, 1, 0)]; b.chay(0.1, khien=1, khien_ms=2967); x = b.xem(); b.tia = []
    xem("rank: khiên bật lúc thân đang chồng tia vẫn là khiên BẤM TAY (rank không có khiên tự động) → Khiên hết", x["do_cuu"]["khien"]["da"] == 2 and x["do_cuu"]["khien_tu_dong"]["da"] == 0 and x["het_khien"], x["do_cuu"])
    b.chay(0.1, khien=0, khien_ms=0); xem("rank: chưa bị nhốt lần nào → chưa hết Kim, chưa hết hẳn đồ cứu", not b.xem()["het_kim"] and not b.xem()["het_han"])
    b.chay(0.5, nhot=1); b.chay(TS["thoat"]["sua_muon"] + .02, nhot=0, bat_tu=1); x = b.xem()
    xem("rank: bị nhốt rồi thoát có bất tử, không hiệu ứng pet → Kim dùng 1, HẾT KIM, pet còn ≤ 2 nên chưa 'hết hẳn'", x["do_cuu"]["kim"]["da"] == 1 and x["het_kim"] and not x["het_han"] and x["pet"]["con_toi_da"] == 2, x["do_cuu"]["kim"], x["pet"])
    b.chay(0.1, bat_tu=0); b.chay(0.1, nhot=1); x1 = b.xem(); b.chay(0.3); x2 = b.xem()
    xem("rank: hết Kim, đang bị nhốt 0,1 s → chưa chắc (pet còn có thể cứu); quá 0,3 s không có hiệu ứng pet → HẾT HẲN ĐỒ CỨU", not x1["het_han"] and x2["het_han"], x1["het_han"], x2["het_han"])
    b.hu = [("pB", "V/Pet/Pet_EffectSave", b.goi, 4)]; b.chay(0.34, nhot=0, bat_tu=1); x = b.xem(); b.hu = []
    xem("rank: thoát có hiệu ứng Pet_EffectSave → pet cứu 1 (không trừ Kim), nhận ra là pet cứu, còn ≤ 1 lượt", x["pet"]["da_cuu"] == 1 and x["do_cuu"]["kim"]["da"] == 1 and x["pet"]["con_toi_da"] == 1 and x["pet"]["chac"] == "dem_duoc", x["pet"])
    b = Ban(pet={"pB": "PET:Pet051@3"}); xem("truyền mã pet Pet051 → nhận ra Thủy Long [doc_thang], 2 lượt", b.xem()["pet"]["ten"] == "Thủy Long" and b.xem()["pet"]["chac"] == "doc_thang" and b.xem()["pet"]["con_toi_da"] == 2, b.xem()["pet"])
    b = Ban(pet={"DoiThu": "Pet054"}); b.chay(0.1); b.chay(0.3, nhot=1); b.chay(0.34, nhot=0, bat_tu=1); b.chay(0.1, bat_tu=0); b.chay(0.05, nhot=1)
    xem("pet hút vàng (0 lượt cứu): hết Kim là HẾT HẲN ngay lúc vừa bị nhốt", b.xem()["het_han"] and b.xem()["pet"]["con_toi_da"] == 0, b.xem()["pet"])
    b = Ban(); b.chay(0.1); b.tho_b = {"nhay": (0.33, 0.33)}; b.chay(0.3); b.tho_b = {}; b.chay(0.1); b.tho_b = {"nhay": (0.57, 0.57)}; b.chay(0.5); b.tho_b = {}; b.chay(0.1); x = b.xem()
    xem("địch nhảy Lò xo 0,33 s rồi 0,57 s → dùng 1 + 2 = 3 cái, còn 0", x["do_danh"]["lo_xo"]["da"] == 3 and x["do_danh"]["lo_xo"]["con"] == 0, x["do_danh"]["lo_xo"])
    b = Ban(); b.chay(0.1); b.do = [(7, 2, 41, 0)]; b.chay(0.1); b.do = []; b.chay(0.3); x = b.xem()
    xem("Kim trên sàn biến mất ngay chỗ địch đứng (không có vụ nổ) → địch còn tối đa 2 Kim", x["do_cuu"]["kim"]["con_toi_da"] == 2 and x["nhat"].get("kim") == 1, x["do_cuu"]["kim"], x["nhat"])
    b.chay(0.3, nhot=1); b.chay(TS["thoat"]["sua_muon"] + .02, nhot=0, bat_tu=1); xem("... dùng 1 Kim thì chưa bật cờ hết Kim", not b.xem()["het_kim"] and b.xem()["do_cuu"]["kim"]["con_toi_da"] == 1)
    b = Ban(); b.chay(0.1); b.do = [(7, 2, 42, 0)]; b.chay(0.1); b.do = []; b.chay(0.3); b.chay(0.3, nhot=1); b.chay(TS["thoat"]["sua_muon"] + .02, nhot=0, bat_tu=1); x = b.xem()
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
        x["do_cuu"]["khien"]["da"] == 1 and x["do_cuu"]["khien"]["nghi_dung"] == 1 and x["do_cuu"]["khien_tu_dong"]["nghi_dung"] == 1 and x["do_cuu"]["khien"]["con"] == 0 and x["do_cuu"]["khien"]["con_toi_da"] == 4, x["do_cuu"])


def doi_chieu(fa, fb, che_do):
    """A và B cùng 1 trận, mỗi bên 1 bản ghi: sổ A nhìn B so với sự thật B tự ghi (túi giảm + log bấm); rồi đổi vai"""
    for f1, f2 in ((fa, fb), (fb, fa)):
        st = su_that(f2); ai = st["minh"]; sd = SoDich(che_do, ghi_kiem=True)
        for s, ev in phat_lai(f1):
            if ev is None: sd.nhip(s)
        so = sd.so.get(st["id_minh"])
        if so is sd.minh: so = None
        print(f"\n== sổ trong {os.path.basename(f1)} viết về {ai} (sự thật: {os.path.basename(f2)})")
        if so is None: print("   không thấy người này trong bản ghi"); HONG.append("doi_chieu " + str(ai)); continue
        sai = 0
        for k in DO_CUU + DO_DANH:
            tui = sum(st["tui_dung"].get(a, 0) for a in TUI[k]); dem = so.nghi_dung.get(k, 0) if k == "phi_tieu" else so.da[k]; bam = sum(st["bam"].get(a, 0) for a in TUI[k])
            if tui or dem or bam: sai += dem != tui; print(f"   {TEN_MON[k]:<16} sổ {dem} · túi thật giảm {tui} · bấm {bam} {'' if dem == tui else '✗'}")
        x = sd.xem(so); nh = [z for z in st["nhot"] if z[6] == so.id]
        if so.lan_nhot != len(nh) or so.pet_da != sum(i == so.id for i, _ in st["cuu"]):
            HONG.append("doi_chieu lệch lượt nhốt / pet " + ai)
        print(f"   bị nhốt: sổ {so.lan_nhot}, byte thô của chính họ {len(nh)}; pet cứu sổ {so.pet_da}; pet '{x['pet']['ten']}' [{x['pet']['chac']}]; tốc ô nhớ {so.toc} / đo {x['chi_so']['toc']['do_nac']}; tầm {x['chi_so']['tam']}; số món lệch {sai}")
        if sai: HONG.append(f"doi_chieu {ai}: lệch {sai} món")


def bang_cuoi(n_tran):
    print(f"\n================ SỐ PHẢI ĐẠT ({n_tran} trận) ================")
    B = BANG; g = lambda k, f, md=0: B.get(k, {}).get(f, md); ra = []
    kh = B.get("khien_may", {"dat": 0, "tong": 0}); lech = kh.get("lech", []); nham = sum(kh.get("nham", [])); bao = sum(kh.get("bao", []))
    ti_le = kh["dat"] / kh["tong"] if kh["tong"] else 0; ok = ti_le >= .95 and max(lech, default=0) <= .10 and (nham / bao if bao else 0) <= .05
    ra.append(("Khiên của máy", f"bắt {kh['dat']} / {kh['tong']} ({ti_le * 100:.0f} %), lệch giờ lớn nhất {max(lech, default=0):.3f} s, báo nhầm {nham} / {bao}; khớp sổ tay của não {g('nao_khien', 'dat')} / {g('nao_khien', 'tong')}", ok))
    def dem(k): return f"{g(k, 'dat')} / {g(k, 'tong')}"
    def du(k): return 0 < g(k, "tong") == g(k, "dat")
    def tong(k, truong): return sum(g(k, truong, []))
    print("Vòng 2, chưa thẩm định. Cờ tự thoát khớp trên tất cả lượt", dem("dau_thoat"),
          "| Kim chắc", dem("kim_chac"), "nghi", tong("kim_chac", "nghi"),
          "| nhặt thêm chắc", g("nhat_them", "dat"), "nghi kể cả món lạ", tong("nhat_them", "nghi"))
    print("So da_cuu của não, chắc", dem("nao_cuu"), "gồm nghi", dem("nao_ca_nghi"), "(cùng dấu, không tính điểm)")
    print("Kim mình chắc / nghi / túi", *(tong("minh_kim_nghi", k) for k in ("chac", "nghi", "tui")),
          "| khớp cả nghi", dem("minh_kim_nghi"), "trận")
    print("Lượt lọt mẫu", dem("lot_mau"), "có bất tử gần đó", tong("lot_mau", "bt"),
          "| cộng bộ đếm", dem("nhot_bu"), "(vòng tròn, không tính điểm)")
    for k in ("het_kim", "het_han_c1", "het_han"):
        print(k, "từng bật khi nhốt", dem(k), "| sau đó tự thoát", tong(k, "tu"),
              "| nhả sống không bất tử", tong(k, "ban"), "| đồng đội kịp lúc nhả", tong(k, "kip"),
              "| còn bật ngay trước nhả sống không bất tử", tong(k, "cuoi"))
    ra.append(("Thoát nhốt theo dấu", f"xếp loại {dem('thoat_xep')}, số lượt thấy đủ sườn khớp game {dem('nhot_dem')}", du("thoat_xep") and du("nhot_dem") and du("dau_thoat")))
    ra.append(("Kim theo đề", f"≤ 3 ở {dem('kim_de')} lượt máy, cờ khớp mọi nhịp {dem('kim_co')}, lệch {sum(g('kim_co','sai',[]))}/{sum(g('kim_co','n',[]))} nhịp. Chưa thấy túi máy", du("kim_de") and du("kim_co")))
    if g("kim_nhat", "tong"):
        print(f"GIẢ THUYẾT 3 + nhặt (4 trận gốc, chưa thẩm định, không tính điểm) | trần {dem('kim_nhat')}, cờ {dem('co_nhat')}, lệch {sum(g('co_nhat','sai',[]))} nhịp")
    print(f"Phi tiêu từng phát (chưa thẩm định) | ghép bấm + túi với dấu {dem('tieu_phat')}, dư {g('tieu_du','dat')} dấu")
    ok = du("minh_tran") and g("minh_tran", "tong") == n_tran
    ra.append(("Sổ của chính mình", f"Kim, Khiên, Khiên đội, Lò xo đúng cả 4 ở {g('minh_tran', 'dat')} / {g('minh_tran', 'tong')} trận ({g('minh_4mon', 'dat')} / {g('minh_4mon', 'tong')} ô); 10 món khác đọc được {g('minh_khac', 'dat')} / {g('minh_khac', 'tong')} ô; "
               f"Phi tiêu (so tổng) {g('minh_phi_tieu', 'dat')} / {g('minh_phi_tieu', 'tong')} trận; Kim nhặt khớp túi {g('minh_nhat_kim', 'dat')} / {g('minh_nhat_kim', 'tong')}", ok))
    tc = B.get("toc", {"dat": 0, "tong": 1}); tr = B.get("tam_radar", {"dat": 0, "tong": 0}); tch = B.get("tam_che", {"dat": 0, "tong": 0}); ok = du("tam_radar") and du("tam_che")
    print(f"Tốc chép lại ô nhớ {dem('toc')} (vòng tròn, không tính điểm). Đo dịch chuyển, tốc mình lệch ≤ 0,6 nấc ở {sum(tc.get('dm1', []))}/{sum(tc.get('dm0', []))} gói.")
    ra.append(("Tầm sai ≤ 1 so với pw", f"Radar {dem('tam_radar')} (pw tham gia chọn chủ), che pw {dem('tam_che')}, bỏ {sum(tch.get('ngo', []))} chưa chắc chủ", ok))
    pc = B.get("pet_cuu", {})
    ra.append(("Pet", f"nhận Thủy Long {dem('pet_ma')}, khớp dấu cứu {dem('pet_cuu')}, thấy {sum(pc.get('cuu', []))} lần cứu, thiếu mã hoặc không có ca dương thì chưa kiểm đủ", du("pet_ma") and du("pet_cuu") and sum(pc.get("cuu", [])) > 0))
    px = B.get("phan_xa", {"dat": 0, "tong": 0}); ra.append(("Hồ sơ phản xạ", f"đủ ≥ {K['mau_phan_xa']} mẫu theo ID cho {px['dat']} / {px['tong']} máy", px["dat"] == px["tong"] and px["tong"] > 0))
    for k, nhan in (("gio_phat_lai", "Thời gian (phát lại)"), ("gio_song", "Thời gian (như chơi thật)")):
        z = B.get(k, {"dat": 0, "tong": 0}); ra.append((nhan, f"trung bình {max(z.get('tb', [0])) * 1000:.1f} µs (trận chậm nhất), p99 {max(z.get('p99', [0])) * 1000:.1f} µs, nhịp lâu nhất {max(z.get('lon', [0])):.2f} ms; sổ 2 đường ra giống nhau {g('song_khop', 'dat')} / {g('song_khop', 'tong')}",
                                         z["dat"] == z["tong"] == n_tran and du("song_khop")))
    cx = B.get("codex", {"dat": 0, "tong": 0}); l4 = B.get("lo4")
    if g("lo4_dem", "dat") != 2: l4 = None
    if cx["tong"]: ra.append(("Khớp các lần Codex đã đếm", f"{cx['dat']} / {cx['tong']} mốc" + (f"; lô 4 cộng 2 trận: sổ {l4} so với Codex {CODEX_LO4}" if l4 else ""), cx["dat"] == cx["tong"] and (not l4 or l4 == CODEX_LO4)))
    for ten, so, ok in ra: print(f"{'ĐẠT       ' if ok else 'CHƯA KIỂM ' if ok is None else 'KHÔNG ĐẠT '}| {ten}: {so}")
    return ra


def main(a):
    HONG.clear()
    BANG.clear()
    ap = argparse.ArgumentParser(description=__doc__)
    for k in ("bang", "luu", "su-kien", "khong-gia", "chi", "doi-chieu"):
        ap.add_argument("--" + k, action="store_true")
    ap.add_argument("--che-do", choices=("may", "rank"), default="may")
    ap.add_argument("tran", nargs="*")
    args = ap.parse_args(a)
    def duong(x):
        if os.path.isfile(x): return x
        return os.path.join(BG, x if x.endswith(".gz") else x + "_pro.jsonl.gz")
    loi = (ValueError, OSError, EOFError, zlib.error, KeyError, IndexError, struct.error, TypeError)
    if args.doi_chieu:
        if len(args.tran) != 2: ap.error("--doi-chieu cần hai bản ghi")
        try: doi_chieu(*map(duong, args.tran), args.che_do)
        except loi as e: thieu(str(e))
        return int(bool(HONG))
    if not args.khong_gia: ban_gia()
    ds = args.tran if args.chi else MAC_DINH + [x for x in args.tran if x not in MAC_DINH]
    if not ds: thieu("--chi cần tên bản ghi")
    ket = []
    for x in ds:
        f = duong(x)
        ten = os.path.basename(f)[:15]
        if not os.path.isfile(f):
            thieu("không có bản ghi " + f)
            continue
        try: ket.append((ten, kiem_tran(ten, f, vars(args))))
        except loi as e: thieu(f"{x} cụt, thiếu hoặc lỗi dữ liệu {e}")
    if ket:
        phan_xa(ket, args.luu)
        ra = bang_cuoi(len(ket))
        HONG.extend(ten for ten, _, ok in ra if not ok)
    if len({os.path.realpath(duong(x)) for x in ds if os.path.isfile(duong(x))}) < K["so_tran"] or len(ket) < K["so_tran"]:
        thieu(f"đề gốc yêu cầu {K['so_tran']} trận riêng biệt, đã chạy {len(ket)}")
    if HONG: print("KHÔNG ĐẠT hoặc thiếu dữ liệu", HONG)
    return int(bool(HONG))


if __name__ == "__main__": sys.exit(main(sys.argv[1:]))
