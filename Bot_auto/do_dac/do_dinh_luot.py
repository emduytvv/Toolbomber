"""ĐO "ĐINH LƯỚT" trong trận thật (19/12/2026): đứng ở DẢI GIỮA 2 CỘT / 2 HÀNG lúc cả 2 ô có tia thì có dính không; Đinh + bom lúc đứng ở dải đó có nổ đúng ô, có dính không.
CHỈ ĐỌC bộ nhớ; phím gửi thẳng vào PID. Phòng KHOÁ của HLM36. Khuyên dùng 1 máy Cực khó vì máy yếu tự chết sớm. Não né + farm (nao_pro, danh = false) tự mở chỗ; lúc yên thì công cụ GIỮ PHÍM của não lại (dk.do_luot), tự làm 1 lượt thử rồi trả.

    python do_dac/do_dinh_luot.py PID --lay-mau-cap    chỉ chụp cấp của 2 máy trong phòng khoá, rồi về sảnh, không F5
    python do_dac/do_dinh_luot.py PID [số trận = 1] [số máy = 2] [kế hoạch | -] [level = rat_de | thuong | cuc_kho]
Kế hoạch tay chứa dkl hoặc noi dưới 0,20 s cần --bo-bac để xác nhận bỏ kiểm bậc. Cờ này không bỏ chốt của --dot.
kế hoạch = "kiểu:số[:số],..." (mặc định KE). P = ô đang đứng, N = ô kề cùng hàng. Kiểu:
  goc:DX:DY      bom thường ở P; đứng yên ở GÓC DƯỚI ô P: lệch ngang DX px về phía N (15 <= DX < 20), lệch xuống DY px (6 < DY < 20). Cần khối 2 x 2 trống (P, N, 2 ô dưới)
  gocdinh:DX:DY  Đinh ở P (đặt lúc đứng giữa ô) -> ra góc dưới như trên -> Space (nổ ~0,07 s), đứng yên, KHÔNG khiên
  dat:DX:DY      đứng yên lệch (DX, DY) so với tâm P rồi Space: chỉ xem bom rơi vào Ô NÀO, xong trả phím cho não chạy (không chờ nổ)
  luot:DY[:TOC]  (TOC = chỉ làm khi chỉ số tốc >= TOC) Đinh ở P -> lệch xuống DY px -> CHẠY NGANG qua góc về phía N, tới ngưỡng thì Space, chạy tiếp tới giữa cột N rồi rẽ xuống ô chéo: kiểu "đi 1/2 rồi giẫm ở góc, move nhanh"
  dai:D    bom thường; đứng cách tâm ô P đúng D px về phía ô kề N (cùng hàng, dy = 0). 15 < D < 25 = dải giữa 2 cột; cả P và N đều có tia
  bang:D   bom thường ở P; đứng lệch XUỐNG D px (6 < D < 11 = dải giữa hàng P và hàng dưới, cả 2 ô có tia)
  dinh:D   như dai nhưng D < 20: đứng yên ở dải -> bấm Đinh -> Đinh hiện -> Space (nổ ~0,07 s), KHÔNG khiên
Mỗi lượt chỉ làm khi còn Khiên tự động (sai thì khiên đỡ), không bom / tia / máy gần. Kết quả: sự kiện "do_luot" trong bản ghi do_dac/ban_ghi/<giờ>_luot.jsonl.gz + in ra log.

KIỂU MỚI (21/12/2026, gói A bước 2 "nửa ô"; bảng phép đo N1-N8: tai_lieu/thiet_ke/pro_nen_tang.md mục 3.1). S = ô đứng, cách P 3 ô theo đường thẳng trống. Không kiểu nào bấm khiên tay / Kim / Lò xo:
  hang:D           bom thường ở P -> đi NGANG 3 ô tới S cùng hàng -> lệch XUỐNG D px (0 <= D < 20) -> đứng yên tới khi bom tự nổ: tia NGANG chỉ ở hàng mình (N2 đúng nghĩa). Không tốn món
  cot:D            bom thường ở P -> đi DỌC 3 ô tới S cùng cột -> lệch NGANG D px (0 <= D < 26) về phía cột sạch -> đứng yên tới khi bom tự nổ: tia DỌC chỉ ở cột mình (N1 "một cột")
  nemn:D[:GIU]     N6 ném NGANG: như hang, tới S thì quay mặt về P (nhích 4 px), ném Phi tiêu, ĐỨNG YÊN không rẽ tới khi quả đích nổ xong. Có GIU (giây): giữ mặt GIU giây sau khi bấm rồi rẽ XUỐNG ô dưới
  nemd:D[:GIU]     N6 ném DỌC: như cot (D < 20), quay mặt về P, ném, đứng yên. Có GIU: sau GIU giây rẽ NGANG sang ô bên (cột sạch)
  dk[:CHO]         N7 (i): Bóng điều khiển ở giữa ô P -> đi sang ô kề N rồi xuống ô chéo (ngoài chữ thập) -> chờ CHO giây -> Space; 0,30 s chưa nổ thì Space lại (tối đa 3 lần): phân bố Space -> nổ
  dkl[:DY[:DX[:TOC]]]  N7 (ii): lệch xuống DY (mặc định 13,5) -> chạy NGANG qua góc dưới ô P, tới lệch ngang DX (mặc định 8) thì bấm Bóng điều khiển, chạy tiếp ra ô chéo; bóng vừa HIỆN là Space ngay
  datl[:DY[:DX[:TOC]]] N3 "đang đi": như dkl nhưng bấm Space (bom thường): chỉ xem bom rơi vào ô nào, xong trả phím cho não
  noi:T            N8: bom gốc ở P -> sang giữa ô kề N đứng chờ -> Space sao cho quả hai HIỆN lúc gốc còn T giây (bấm sớm hơn 0,083 s) -> chạy ngang 26 px rồi xuống ô chéo (góc dưới an toàn): quả hai có nổ CÙNG gốc không
Phi tiêu / Bóng điều khiển / Đinh phải nằm ở ô 1-8 (bấm bằng phím số); hết món (mỗi trận mang 3) thì lượt cần món đó bị đẩy lùi, lượt khác làm trước. Mỗi lượt có hạn giờ, quá hạn thì nhả phím, trả quyền cho não.
    python do_dac/do_dinh_luot.py --kho [--dot 1|2|3]          THỬ KHÔNG BẤM: in kế hoạch 3 đợt (do_dac/ke_hoach_do_nua_o.json), điều kiện, phím theo thứ tự + giờ. KHÔNG nối game, KHÔNG nạp não
    python do_dac/do_dinh_luot.py --tu-thu                     tự thử bằng GAME GIẢ + bản ghi _luot cũ (chọn ô, điểm đứng, thứ tự phím, nhả phím ở mọi nhánh). Không nối game
    python do_dac/do_dinh_luot.py PID 4 1 --dot 2 cuc_kho [--lap L] [--da "do_dac/ban_ghi/20261221_*_luot.jsonl.gz"] [--tu K]
                                                               chạy đợt 2: cả kế hoạch lặp L lần, BỎ các lượt đã xong trong những bản ghi khớp --da (nối tiếp phần dở), rồi bỏ K lượt đầu
Đọc kết quả: python do_dac/doc_do_luot.py do_dac/ban_ghi/<giờ>_luot.jsonl.gz ...
"""
import argparse, json, os, struct, sys, time
from collections import Counter
D = os.path.dirname(os.path.abspath(__file__)); PRO = os.path.join(D, "..", "nao_pro"); sys.path.insert(0, PRO)
PHIM_O = {1: 83, 2: 84, 3: 85, 4: 86, 5: 87, 6: 88, 7: 89, 8: 91}      # ô vật phẩm 1-8 = bàn phím số: bản chép của nao/giu_phim.py PHIM_O (lop_vong_do() so lại lúc chạy thật) để --kho / --tu-thu không phải nạp não


def in_log(s): print(f"{time.strftime('%H:%M:%S')} {s}", flush=True)      # như nao/choi.py in_log


PHAI, TRAI, XUONG, LEN, SPACE = 124, 123, 125, 126, 49
KE = [("luot", 13.5), ("goc", 18.6, 14.6), ("luot", 13.5), ("luot", 13.5), ("goc", 19.0, 15.0), ("goc", 17.5, 12.0), ("goc", 18.6, 14.6), ("goc", 18.0, 15.0)]
# Công thức của client (nao/nguy.py dien_tich_chong, mã game 0x1001b69e0): hộp thân [x-16, x+16] x [y+4, y+19] chồng lên MỌI ô tia tổng >= 316 px2 thì dính. Bom ở P nổ chữ thập, đứng ở góc dưới ô P lệch (dx, dy):
# phần hộp nằm trên ô chéo (không tia) = (dx - 4) x (dy - 1), phải > 164. Bom rơi vào ô P chỉ khi dy < 16 (đo 19/12: 15 / 15 lần dy <= 15,2 vào P, 14 / 14 lần dy ~17 rơi xuống ô DƯỚI: ô bom theo (y + 4) // 40)
# -> đứng yên chỉ còn vùng rất hẹp quanh (18,6 / 14,6); kiểu chạy ngang (luot) rộng hơn. goc 17.5:12 = ca ĐỐI CHỨNG, công thức báo dính (331 px2).

# ---- KIỂU MỚI (gói A bước 2) ----
MOI = ("hang", "cot", "nemn", "nemd", "dk", "dkl", "datl", "noi")
MON_CAN = {"dinh": "pin", "gocdinh": "pin", "luot": "pin", "nemn": "dart", "nemd": "dart", "dk": "remote", "dkl": "remote"}      # món phải còn trong túi + nằm ở ô 1-8
NO, TRE_HIEN, NGUONG, BIEN = 2.975, 0.083, 316, 256      # SO_DO: bom nằm tới nổ; Space -> bom hiện; dính khi thân chồng tia >= 316 px2; công cụ chỉ TỰ KÍCH khi chồng < 256
MAT = {PHAI: "Right", TRAI: "Left", XUONG: "Down", LEN: "Up"}      # trường "huong" của người (hướng mặt) trong bộ nhớ
F_KE = os.path.join(D, "ke_hoach_do_nua_o.json")
CHO_CAN_LAN = 1.0      # giây đứng yên, chỉ còn lệch làn
CHO_DIA_HINH = 6.0     # giây thiếu đường trên lưới, không tính bom hay bẫy tạm thời
DIA_HINH = ("khong_du_o_trong", "khong_co_o_ke")
NGOAI = {"co_bom_la", "tia_la", "may_toi_gan", "may_trong_vung", "o_sap_no", "o_co_bom", "bom_hoac_bay_chan"}
CANH_BAO_BOM = "có bom lạ gần (không chạm theo ước tầm)"
TU_HONG = ("khong_quay_mat", "het_gio_nem", "khong_toi_duoc", "lech_truc", "bom_khong_len", "mon_khong_len", "chua_an_toan", "toi_muon", "qua_han", "khong_chay_duoc", "qua_nguong", "bom_bi_day")


def chong(x, y, cac_o):
    """px2 hộp thân [x-16, x+16] x [y+4, y+19] nằm trên các ô `cac_o` (cùng công thức nao/nguy.py dien_tich_chong; --tu-thu so lại)"""
    tong = 0.0
    for c, r in set(cac_o):
        ox = min(x + 16, c * 40 + 40) - max(x - 16, c * 40); oy = min(y + 19, r * 40 + 40) - max(y + 4, r * 40)
        if ox > 0 and oy > 0: tong += ox * oy
    return tong


def chu_thap(o):
    """cả hàng + cả cột của ô o (coi như tia đi hết bàn: dư an toàn)"""
    return {(a, o[1]) for a in range(15)} | {(o[0], b) for b in range(13)}


def bong_dk(s):
    """ô của các Bóng điều khiển đang nằm (byte 0x5c của bóng, như nao_pro/mon_danh.py doc). Cờ này chưa chứng minh chủ bóng"""
    tho = (s.get("tho") or {}).get("bong") or ()
    return {(b[1], b[2]) for b, e in zip(s.get("bong") or (), tho) if len(e) > 0x5c and e[0x5c]}


def doc_ke(a):
    """'kieu:so[:so],...' -> [(kieu, so...)]"""
    return [(x.split(":")[0], *map(float, x.split(":")[1:])) for x in a.split(",") if x]


def cho_ke_tay(ke, bo_bac):
    if not any(k == "dkl" or (k == "noi" and so and so[0] < .20) for k, *so in ke): return True
    in_log("CẢNH BÁO: kế hoạch tay có dkl hoặc noi dưới 0,20 s, chưa kiểm các bậc an toàn hơn. "
           + ("Đã xác nhận --bo-bac." if bo_bac else "Dừng trước khi nối game. Muốn bỏ kiểm bậc phải thêm --bo-bac."))
    return bo_bac


def kiem_ke(ke):
    """kế hoạch có lượt nào không lập được (kiểu lạ, thiếu số, số ngoài khoảng) -> chuỗi báo lỗi, "" nếu ổn. Thử trên bàn trống, tốc 10"""
    for kieu, *so in ke:
        try: kh = lap_luot(kieu, so, (7, 6), lambda a, b: True) if kieu in MOI else cac_buoc(kieu, so, 1)
        except (ValueError, IndexError): kh = "kieu_la_hoac_thieu_so"
        if isinstance(kh, str): return f"{kieu}:{':'.join(f'{x:g}' for x in so)} ({kh})"
    return ""


def dieu_kien_dot(dot):
    return {doc_ke(k)[0]: {doc_ke(v)[0] for v in can} for k, can in dot.get("can_dat", {}).items()}


def dat_bac(e):
    """Bằng chứng mở bậc kế tiếp, chặt hơn tiêu chí đếm lượt đã làm."""
    if e.get("nhieu"): return False
    if e.get("den_noi") is not True or e.get("dinh", True) is not None or e.get("khong_tha"): return False
    if e["kieu"] == "noi": return e.get("cung") is True
    return (e["kieu"] in ("dk", "dkl") and e.get("co_dk") is True and e.get("lan_space")
            and e.get("no_sau_cuoi") is not None and e.get("P") == e.get("o_bom") and bool(e.get("P")))


def da_xong(mau, dat=None):
    """đếm lượt ĐÃ XONG (sự kiện "do_luot" hợp lệ) trong các bản ghi _luot khớp mẫu tên `mau` (glob, CHỈ ĐỌC) -> {(kieu, số...): số lượt}"""
    import glob, gzip
    ra = {}
    for f in sorted(glob.glob(mau)):
        with gzip.open(f, "rt") as g:
            while True:
                try: d = g.readline()
                except (EOFError, OSError): break
                if not d: break
                if '"do_luot"' not in d: continue
                try: e = json.loads(d)
                except ValueError: continue
                if e.get("sk") == "do_luot" and not e.get("nhieu") and e.get("den_noi") is not False and not e.get("khong_tha"):
                    k = (e["kieu"], *map(float, e.get("so") or ()))
                    ra[k] = ra.get(k, 0) + 1
                    if dat is not None and dat_bac(e): dat.add(k)
    return ra


def du_noi(t, v):
    """noi: giây DƯ giữa lúc thân ra khỏi vùng trúng (chạy ngang 26 px + xuống 16 px, cộng 0,03 s trễ phím) và lúc cụm nổ (Space + 0,083 s bom hiện + T). Dưới 0,04 thì không làm"""
    return t + TRE_HIEN - 0.03 - 42.0 / max(v, 1.0)


def lap_luot(kieu, so, P, trong, toc=10):
    """Lượt kiểu MỚI mở ở ô P = (c, r) đang đứng: chọn hướng + ô đứng -> dict(N, vung, hang, cot, suat, moc, ds) hoặc CHUỖI lý do không làm được. Hàm thuần (lượt thật, --tu-thu, --kho dùng chung).
    trong(a, b): ô đi được, không bom / bẫy. vung = mọi ô lượt này đi qua / đứng / rút ra; hang, cot = hàng / cột không được có bom lạ; moc = điểm gốc (px) của các toạ độ lệch ghi ra; N = ô đứng (ô kề với dk / dkl / datl / noi).
    ds = [bước]: ("toi", trục, px, sai số) đi tới rồi đứng yên; ("bom",) Space + chờ hiện; ("mat", phím) quay mặt; ("nem", GIU, phím rẽ, đích rẽ); ("mon",) Bóng điều khiển + chờ hiện; ("kich", CHO); ("chay", DX); ("hien_kich",); ("cho_dat2",);
    ("cho_gio", T); ("cho_no", hạn)"""
    c, r = P; px, py = c * 40 + 20, r * 40 + 20; giua = [("toi", "x", px, 1.5), ("toi", "y", py, 1.0)]
    if kieu in ("hang", "nemn", "cot", "nemd"):
        if not so: return "so_sai"
        d = so[0]; nem = kieu in ("nemn", "nemd"); ngang = kieu in ("hang", "nemn"); giu = so[1] if nem and len(so) > 1 else None; k = int(so[2]) if len(so) > 2 else 3
        if not 0 <= d < (20 if nem or ngang else 26) or not 2 <= k <= 6: return "so_sai"
        for s1 in (1, -1):                                                    # phía đi ra: ngang = phải / trái; dọc = xuống / lên
            duong = [(c + s1 * i, r) if ngang else (c, r + s1 * i) for i in range(1, k + 1)]; S = duong[-1]
            if not all(trong(*o) for o in duong): continue
            for s2 in ((1,) if ngang else (1, -1)):                           # phía lệch: ngang thì luôn lệch XUỐNG; dọc thì lệch sang cột sạch bên phải / trái
                canh = [(S[0], r + 1), (S[0] - s1, r + 1)] if ngang else [(c + s2, S[1]), (c + s2, S[1] - s1)]      # ô lệch sang + ô chéo về phía P: cả 2 làn trống thì nhích về P không bị game kéo lệch
                if not all(trong(*o) for o in canh): continue
                sx, sy = S[0] * 40 + 20, S[1] * 40 + 20
                if ngang:
                    ds = giua + [("bom",), ("toi", "x", sx + (4 * s1 if nem else 0), 1.5)] + ([("toi", "y", sy + d, 1.3)] if d else [])
                    if nem: ds += [("toi", "x", sx, 1.5), ("mat", TRAI if s1 > 0 else PHAI), ("nem", giu, XUONG, ("y", sy + 40))]
                    return dict(N=S, vung={P, *duong, *canh}, hang={r, r + 1}, cot={c} | {o[0] for o in duong}, suat=1, moc=(sx, sy), truc=1, dau=1, ds=ds + [("cho_no", NO + 0.35)])
                ds = giua + [("bom",), ("toi", "y", sy + (4 * s1 if nem else 0), 1.5)] + ([("toi", "x", sx + s2 * d, 1.3)] if d else [])
                if nem: ds += [("toi", "y", sy, 1.5), ("mat", LEN if s1 > 0 else XUONG), ("nem", giu, PHAI if s2 > 0 else TRAI, ("x", sx + s2 * 40))]
                return dict(N=S, vung={P, *duong, *canh}, hang={r} | {o[1] for o in duong}, cot={c, c + s2}, suat=1, moc=(sx, sy), truc=0, dau=s2, ds=ds + [("cho_no", NO + 0.35)])
        return "khong_du_o_trong"
    if kieu in ("dk", "dkl", "datl"):
        for s1 in (1, -1):
            N = (c + s1, r)
            if not all(trong(*o) for o in (N, (c, r + 1), (N[0], r + 1))): continue      # khối 2 x 2: P, ô kề, 2 ô dưới
            chung = dict(N=N, vung={P, N, (c, r + 1), (N[0], r + 1)}, hang={r, r + 1}, cot={c, N[0]}, suat=1, moc=(px, py))
            if kieu == "dk": return dict(chung, ds=giua + [("mon",), ("toi", "x", N[0] * 40 + 20, 1.5), ("toi", "y", py + 40, 1.5), ("kich", so[0] if so else 0.0), ("cho_no", 1.2)])
            dy = so[0] if so else 13.5; dx = so[1] if len(so) > 1 else 8.0
            if not 6 < dy < 16 or not 2 <= dx <= 15: return "so_sai"
            if len(so) > 2 and toc < so[2]: return "toc_con_thap"
            return dict(chung, ds=giua + [("toi", "y", py + dy, 1.6), ("chay", dx)] + ([("hien_kich",), ("cho_no", 1.2)] if kieu == "dkl" else [("cho_dat2",)]))
        return "khong_co_o_ke"
    if kieu == "noi":
        if not so or not 0.05 <= so[0] <= 1.0: return "so_sai"
        if du_noi(so[0], toc * 33.3) < 0.04: return "toc_thap"              # T = 0,15 s cần tốc >= 8
        for s1 in (1, -1):
            N, E, F, G = (c + s1, r), (c + 2 * s1, r), (c + 2 * s1, r + 1), (c + s1, r + 1)      # N: ô quả hai; E -> F: đường rút ra góc dưới phía cột thứ ba; G: làn bên phải trống để rẽ xuống không bị kéo lệch
            if not all(trong(*o) for o in (N, E, F, G)): continue
            return dict(N=N, vung={P, N, E, F, G}, hang={r, r + 1}, cot={c, c + s1, c + 2 * s1}, suat=2, moc=(N[0] * 40 + 20, py), ds=giua + [("bom",), ("toi", "x", N[0] * 40 + 20, 1.5), ("cho_gio", so[0]), ("cho_no", NO + 0.35)])
        return "khong_du_o_trong"
    raise ValueError(kieu)


def bay_cua(s):
    ra = {}
    for b in (s.get("tho") or {}).get("bay") or ():
        if len(b) >= 0x20: c, r = struct.unpack_from("<2i", b, 0); ra[c, r] = b[8:8 + min(b[31], 22)].decode("ascii", "replace")
    return ra


def cac_buoc(kieu, so, sgn):
    """kế hoạch 1 lượt -> [bước]. ("x" | "y", lệch so với tâm P, sai số) = đi tới rồi ĐỨNG YÊN; "pin" = bấm Đinh, chờ hiện; "space"; "cho_bom" = chờ bom hiện; "chay" = chạy ngang qua góc, tới ngưỡng thì Space; "cho_no" = chờ tia"""
    if kieu == "dai": return [("x", sgn * so[0], 1.5), ("space",), ("cho_bom",), ("cho_no", 3.7)]
    if kieu == "bang": return [("y", so[0], 1.3), ("space",), ("cho_bom",), ("cho_no", 3.7)]
    if kieu == "dinh": return [("x", sgn * so[0], 1.5), ("pin",), ("space",), ("cho_no", 0.6)]
    if kieu == "goc": return [("x", sgn * so[0], 1.5), ("y", so[1], 1.5), ("space",), ("cho_bom",), ("cho_no", 3.7)]
    if kieu == "gocdinh": return [("x", 0.0, 1.5), ("pin",), ("x", sgn * so[0], 1.5), ("y", so[1], 1.5), ("space",), ("cho_no", 0.6)]
    if kieu == "dat": return [("x", sgn * so[0], 1.5), ("y", so[1], 1.5), ("space",), ("cho_dat",)]      # chỉ xem bom rơi vào ô nào rồi trả phím cho não chạy
    if kieu == "luot": return [("x", 0.0, 1.5), ("pin",), ("y", so[0], 1.6), ("chay",), ("cho_no", 0.6)]
    raise ValueError(kieu)


class DoLuot:
    can_dat = {}; dat = set()
    ke = list(KE); vt = 0; kq = []                                      # dùng chung cho cả đợt (nhiều trận)
    ten = [""] * len(KE)                                                # tên phép đo (N1, N6...) của từng lượt trong `ke`, "" = không ghi (kế hoạch cũ)

    def __init__(self, v):
        self.v = v; self.tt = None; self.t_xong = -9.0; self.nha = []; self.giu = None; self.ly_do = ""; self.t_ly_do = 0.0; self.so_dinh = 0; self.che_cu = False; self.auto0 = self.tui_cu = None; self.theo = []; self.t_don = -9.0; self.hong = {}; self.sot = {}; self.phim_do = set(); v.dk.do_luot = False
        self.cho_lan = self.cho_dat = None
        self.so_mo = 0
        self.kq_dau = len(self.kq)
        self.dem_cho = Counter()
        self.nhuong_kieu = None

    def tom_tat(self):
        xong = len(self.kq) - self.kq_dau
        cho = ", ".join(f"{k} × {n}" for k, n in self.dem_cho.most_common(3)) or "không"
        return f"[đo] cuối trận mở {self.so_mo} / xong {xong} / bỏ {self.so_mo - xong} | chờ nhiều nhất: {cho}"

    # ---- phím (đi thẳng qua Phim, não đang bị giữ lại) ----
    def _nhan(self):
        # thu là đầu vào chặn não của DieuKhienV. Hai chủ có cờ riêng.
        dk = self.v.dk
        dk.do_luot = dk.thu = True
        dk.phim = dk.giu = None
        dk.p.huong(None)

    def _thu_nguoi(self):
        dk = self.v.dk
        return (getattr(self.v, "t_thu", None) is not None or getattr(dk, "thu_nguoi", False)
                or (dk.thu and not dk.do_luot))

    def _huong(self, ma):
        if ma == self.giu: return
        if ma is not None: self.phim_do.add(ma)
        self.v.dk.p.huong(ma)
        if self.giu is not None: self.phim_do.discard(self.giu)
        self.giu = ma

    def _nhip_phim(self):
        now = time.perf_counter(); con = []
        for t, ma in self.nha:
            if now >= t: self.v.dk.p.len(ma); self.phim_do.discard(ma)
            else: con.append((t, ma))
        self.nha = con

    def _tra(self, now):
        """Nhả cả phím vừa gửi xuống nhưng lỗi ghi trước khi hẹn nhả."""
        self.cho_lan = self.cho_dat = None
        dk = self.v.dk
        if not dk.do_luot and not self.phim_do and self.tt is None: return
        loi = None
        for ma in self.phim_do & dk.p.giu:
            try: dk.p.len(ma)
            except Exception as e: loi = loi or e  # vẫn nhả tiếp các phím khác
        self.phim_do.intersection_update(dk.p.giu)
        self.nha.clear()
        self.giu = self.tt = None
        self.t_xong = now
        if self.phim_do: raise RuntimeError(f"chưa nhả được phím đo {self.phim_do}") from loi
        dk.do_luot = False
        dk.thu = bool(getattr(dk, "thu_nguoi", False) or getattr(self.v, "t_thu", None) is not None)
        if loi: raise loi

    def _ghi_nhieu(self, e):
        tt = self.tt
        e["bom_la_bo_qua"] = len(tt["bom_xa"])
        if tt.get("bom_la_gan"):
            e["bom_la_gan"] = True
            e["canh_bao"] = CANH_BAO_BOM
            e["nhieu"] = bool(e.get("dinh") or tt.get("dinh") or tt.get("da_dinh"))
            in_log(f"  [đo] {tt['kieu']} {tt['so']} {CANH_BAO_BOM}" + (" · NHIỄU" if e["nhieu"] else ""))

    def bo(self, now, vi, **kw):
        self._ghi_nhieu(kw)
        tt = self.tt; in_log(f"  [đo] bỏ lượt {tt['kieu']}:{tt['so']} ở bước {tt['i']} {tt['ds'][tt['i']][0]}: {vi} {kw or ''}"); self.v.sk("do_luot_bo", kieu=tt["kieu"], so=tt["so"], buoc=tt["ds"][tt["i"]][0], vi=vi, **kw); self._tra(now)

        if vi in NGOAI or tt.get("bo_ngoai") or kw.get("ly") in NGOAI:
            self.nhuong_kieu = tt["kieu"]
            self._chuyen(self.vt, len(self.ke) - 1)
            return
        if tt["kieu"] in MOI and tt.get("chot"):                             # kiểu mới, đã bấm món / Space quyết định rồi mới hỏng: lượt này hỏng 2 lần thì bỏ qua, khỏi đốt hết món của các lượt sau
            n = self.hong[DoLuot.vt] = self.hong.get(DoLuot.vt, 0) + 1
            if n >= 2: self.v.sk("do_luot_bo_qua", kieu=tt["kieu"], so=tt["so"], vi=vi); DoLuot.vt += 1
        elif tt["kieu"] in MOI and vi in TU_HONG:                            # hỏng vì chính cách làm (không phải vì máy / bom lạ chen vào): 4 lần trong 1 trận thì bỏ qua lượt này, khỏi kẹt cả kế hoạch
            n = self.hong[DoLuot.vt, vi] = self.hong.get((DoLuot.vt, vi), 0) + 1
            if n >= 4: self.v.sk("do_luot_bo_qua", kieu=tt["kieu"], so=tt["so"], vi=vi); DoLuot.vt += 1

    def _sang(self, now):
        tt = self.tt; tt["i"] += 1; tt["t"] = now; tt["moi"] = True; tt["yen"] = None; tt.pop("t_tha", None)

    # ---- 1 nhịp, gọi sau khi não đã tính xong ----
    def nhip(self, s, q, o_do):
        try:
            self._nhip(s, q, o_do)
        except BaseException:
            self._tra(time.perf_counter())
            raise

    def _nhip(self, s, q, o_do):
        self._nhip_phim()
        now = time.perf_counter()
        if self.tt is None and self.v.dk.do_luot and not self.nha: self._tra(now)
        # BoGhi giữ nguyên đối tượng túi giữa hai lần đọc và khi đọc lỗi.
        # DocGame.tui() trả dict mới mỗi lần thành công (kể cả số món y hệt).
        tui = (s or {}).get("tui")
        tui_moi = tui is not None and tui is not self.tui_cu
        if tui is not None: self.tui_cu = tui
        if self._thu_nguoi() or not s or s.get("man") != 4 or s.get("xong") or not s.get("luoi"):
            return self._tra(now)
        m = next((n for n in s.get("nguoi") or () if n["minh"]), None)
        if m is None or s.get("t") is None or s.get("bong") is None or s.get("tia") is None:
            return self._tra(now)
        if self.tt and max(now, s["t"]) >= self.tt["han"]: return self.bo(now, "qua_han")
        now = s["t"]; x, y = m["x"], m["y"]; B = {(b[1], b[2]) for b in s["bong"]}; T = {(z[0], z[1]) for z in s["tia"]}; tui = s.get("tui") or {}
        che = bool(m["nhot"] or m["khien"])
        if che and not self.che_cu: self.so_dinh += 1                        # túi chỉ trừ Khiên tự động sau 5-20 s (đo 7 / 7 lần) nên tự đếm số lần dính; công cụ này không bao giờ bấm khiên tay
        self.che_cu = che
        con_dk = self._viec_sau(s, m, now, x, y, B, tui, che)                 # kế hoạch cũ: không có gì để theo, luôn False
        if self.tt is None:
            if con_dk or self.vt >= len(self.ke):
                self.cho_lan = self.cho_dat = None
            elif tui_moi or self.cho_lan or self.cho_dat:
                self._mo(s, m, q, o_do, now, x, y, B, T, tui, tui_moi)
            return
        if che: self.tt["da_dinh"] = True
        la = self._bom_la(s, m)
        if la and self.tt["kieu"] != "noi": return self.bo(now, "co_bom_la", bom=la[:3])
        if self.tt.get("can_lan"):
            if la: return self.bo(now, "co_bom_la", bom=la[:3])
            ly = self._kiem_can(s, m, q, o_do, B, T, tui)
            if ly: return self.bo(now, ly)
        if self.tt["kieu"] in MOI: return self._nhip_moi(s, m, o_do, now, x, y, B, T, tui, che, la)
        tt = self.tt; P, N = tt["P"], tt["N"]; cx, cy = P[0] * 40 + 20, P[1] * 40 + 20; v = m["toc"] * 33.3; buoc = tt["ds"][tt["i"]]; ten = buoc[0]; moi = tt["moi"]; tt["moi"] = False
        if m["guc"] or s["gio"] > 176: return self.bo(now, "het_tran")
        if not tt.get("t_no"):
            if che: return self.bo(now, "dinh_truoc_khi_no", nhot=m["nhot"], khien=m["khien"])
            gan = [n["ten"] for n in s["nguoi"] if not n["minh"] and not n["guc"] and abs(n["x2"] - x) + abs(n["y2"] - y) < 70]
            if gan: return self.bo(now, "may_toi_gan", may=gan)
            if T & tt["vung"] and ten != "cho_no": return self.bo(now, "tia_la")
        if ten in ("x", "y"):
            doc = ten == "y"; pos, khac = (y, x) if doc else (x, y)
            if moi: tt["dich"] = (cy if doc else cx) + buoc[1]; tt["sai"] = buoc[2]; tt["phim"] = (LEN, XUONG) if doc else (TRAI, PHAI); tt["khac"] = khac; tt["nhich"] = False
            if abs(khac - tt["khac"]) > 3.5: return self.bo(now, "lech_truc", lech=round(khac - tt["khac"], 1), vt=(round(x - cx, 1), round(y - cy, 1)))
            if now - tt["t"] > 1.8: return self.bo(now, "khong_toi_duoc", vt=(round(x - cx, 1), round(y - cy, 1)))
            if self._toi(pos, v, now): self._sang(now)
            return
        if ten == "pin":
            if moi: self._bam(PHIM_O[list(o_do).index("pin") + 1], 0.06)
            if bay_cua(s).get(P) == "pin": tt["dinh_len"] = round(now - tt["t"], 3); self._sang(now)
            elif now - tt["t"] > 0.5: self.bo(now, "dinh_khong_len", bay=str(bay_cua(s)))
            return
        if ten == "space":
            tt["cho"].update(tt["vung"])
            self._bam(SPACE); tt["bam"] = (round(x - cx, 1), round(y - cy, 1)); tt["t_bam_space"] = now; self._sang(now); return
        if ten == "cho_bom":
            if B & {P, N}: tt["o_bom"] = next(iter(B & {P, N})); tt["bom_len"] = round(now - tt["t"], 3); self._sang(now)
            elif now - tt["t"] > 0.4: self.bo(now, "bom_khong_len")
            return
        if ten == "cho_dat":
            moi_ = [tuple(b[1:3]) for b in s["bong"] if b[0] in tt["id_do"]]
            if moi_:
                e = dict(kieu="dat", so=tt["so"], P=P, toc=m["toc"], bam=tt["bam"], o_bom=moi_[0], lech_o=(moi_[0][0] - P[0], moi_[0][1] - P[1]), bom_len=round(now - tt["t"], 3), gio=round(s["gio"], 2))
                self._ghi_nhieu(e)
                DoLuot.kq.append(e); self.v.sk("do_luot", **e); DoLuot.vt += 1; in_log(f"  [đo] dat:{tt['so']} giây {s['gio']:.1f} P{P} tốc {m['toc']}: bấm ở lệch {tt['bam']} -> bom vào ô lệch {e['lech_o']}"); self._tra(now)
            elif now - tt["t"] > 0.4: self.bo(now, "bom_khong_len")
            return
        if ten == "chay":                                                    # chạy NGANG qua góc dưới ô P (đang lệch xuống): tới ngưỡng thì Space, chạy tiếp
            if moi: tt["y_chay"] = y; self._huong(PHAI if N[0] > P[0] else TRAI); tt["nguong"] = min(17.0, max(3.0, 6.0 + 164.0 / max(y - cy - 1.0, 1.0) - 0.03 * v))      # lúc nổ sớm nhất (0,03 s sau Space) phải có (dx - 4)(dy - 1) > 164, dư 2 px
            if abs(y - tt["y_chay"]) > 3.5: return self.bo(now, "lech_truc", lech=round(y - tt["y_chay"], 1), vt=(round(x - cx, 1), round(y - cy, 1)))
            if abs(x - cx) >= tt["nguong"]:
                if abs(x - cx) > 19.5: return self.bo(now, "qua_nguong", vt=(round(x - cx, 1), round(y - cy, 1)))
                tt["cho"].update(tt["vung"])
                self._bam(SPACE); tt["bam"] = (round(x - cx, 1), round(y - cy, 1)); tt["t_bam_space"] = now; self._sang(now)
            elif now - tt["t"] > 0.4: self.bo(now, "khong_chay_duoc", vt=(round(x - cx, 1), round(y - cy, 1)))
            return
        if tt["kieu"] == "luot": self._ra(x, y, v, N)                          # đang chạy ra: tới giữa cột N thì rẽ xuống ô chéo, tới tâm ô đó thì dừng
        if not tt.get("t_no"):                                               # cho_no
            if T & {P, N}:
                tt["t_no"] = now; tt["no_sau"] = round(now - tt["t_bam_space"], 3); tt["luc_no"] = (round(x - cx, 1), round(y - cy, 1), round(m["x2"] - cx, 1), round(m["y2"] - cy, 1)); tt["tia"] = sorted(T & {P, N, (P[0], P[1] + 1), (P[0], P[1] - 1), (N[0], N[1] + 1)})
                tt["vet"] = [tt["luc_no"][:2]]; tt["dinh"] = None; tt["het_tia"] = None; tt["dinh_con"] = bay_cua(s).get(P) == "pin"
            elif now - tt["t"] > buoc[1]: self.bo(now, "khong_no", bay=str(bay_cua(s).get(P)), bom=sorted(B & {P, N}))
            return
        # ---- đang có tia: ghi vết, xem có dính không ----
        vt = (round(x - cx, 1), round(y - cy, 1))
        if vt != tt["vet"][-1] and len(tt["vet"]) < 60: tt["vet"].append(vt)
        if che and tt["dinh"] is None: tt["dinh"] = dict(sau=round(now - tt["t_no"], 3), nhot=m["nhot"], khien=m["khien"], vt=vt)
        quanh = any(abs(a - x / 40 + 0.5) < 2.2 and abs(b - y / 40 + 0.5) < 2.2 for a, b in T)
        if not quanh: tt["het_tia"] = tt["het_tia"] or now
        if (tt["het_tia"] and now - tt["het_tia"] > 0.2) or now - tt["t_no"] > 1.6:
            e = dict(kieu=tt["kieu"], so=tt["so"], P=P, N=N, toc=m["toc"], bam=tt.get("bam"), luc_no=tt["luc_no"], no_sau=tt["no_sau"], tia=tt["tia"], o_bom=tt.get("o_bom", P), dinh=tt["dinh"], dinh_len=tt.get("dinh_len"), dinh_con=tt["dinh_con"], vet=tt["vet"], gio=round(s["gio"], 2), mat=round(tt["t_no"] - tt["t0"], 3))
            self._ghi_nhieu(e)
            DoLuot.kq.append(e); self.v.sk("do_luot", **e); DoLuot.vt += 1
            in_log(f"  [đo] {tt['kieu']}:{tt['so']} giây {s['gio']:.1f} P{P} N{N} tốc {m['toc']}: bấm ở {tt.get('bam')}, lúc nổ lệch {tt['luc_no'][:2]} (server {tt['luc_no'][2:]}), nổ sau {tt['no_sau']} s, tia {tt['tia']} -> " + ("DÍNH " + str(tt["dinh"]) if tt["dinh"] else "KHÔNG dính"))
            self._tra(now)

    def _ra(self, x, y, v, N):
        tt = self.tt; nx, ny = N[0] * 40 + 20, (N[1] + 1) * 40 + 20
        if tt.get("ra") is None: tt["ra"] = "ngang"
        if tt["ra"] == "ngang" and abs(x - nx) <= v / 120 + 1.0: self._huong(XUONG); tt["ra"] = "xuong"
        elif tt["ra"] == "xuong" and y >= ny - v / 120 - 0.5: self._huong(None); tt["ra"] = "dung"

    def _toi(self, pos, v, now):
        """đưa toạ độ `pos` (trục đang chỉnh) tới tt["dich"] trong sai số; True khi đã ĐỨNG YÊN đúng chỗ >= 0,06 s. Giữ phím tới khi còn ~1 khung hình thì nhả; lệch ít thì nhích từng khung (nhả ngay khi thấy nhúc nhích)"""
        tt = self.tt; e = tt["dich"] - pos; ph = tt["phim"][e > 0]; sai = max(tt["sai"], v / 240 + 0.25)
        if abs(e) <= sai:
            self._huong(None)
            if tt.get("yen") is None or abs(pos - tt["yen"][1]) > 0.05: tt["yen"] = (now, pos)
            return now - tt["yen"][0] >= 0.06
        tt["yen"] = None
        if self.giu is not None:
            if self.giu != ph or abs(e) <= v / 120 + 0.3 or (tt["nhich"] and abs(pos - tt["p_bam"]) > 0.3) or now - tt["t_bam"] > 0.5: self._huong(None); tt["t_tha"] = now
        elif now - tt.get("t_tha", -9.0) >= 0.05: self._huong(ph); tt["t_bam"] = now; tt["p_bam"] = pos; tt["nhich"] = abs(e) <= v / 50
        return False

    def _du_bac(self, k):
        return self.can_dat.get(k, self.can_dat.get(k[:1], set())) <= self.dat

    def _day_len(self, k):
        self._chuyen(k, self.vt)

    def _chuyen(self, k, dich):
        """Đổi chỗ sau khi đã chọn. Giữ tên phép đo và số lần hỏng đi cùng lượt."""
        if k == dich: return
        self.ke.insert(dich, self.ke.pop(k))
        if len(self.ten) == len(self.ke): self.ten.insert(dich, self.ten.pop(k))
        def doi(i):
            if not isinstance(i, int): return i
            if i == k: return dich
            if dich <= i < k: return i + 1
            if k < i <= dich: return i - 1
            return i
        self.hong = {(doi(i[0]), i[1]) if isinstance(i, tuple) else doi(i): n for i, n in self.hong.items()}
        self.cho_lan = self.cho_dat = None

    @staticmethod
    def _ngay_lan(kieu, P, x, y):
        dx, dy = abs(x - (40*P[0]+20)), abs(y - (40*P[1]+20))
        if kieu in MOI: return max(dx, dy) <= 13 and min(dx, dy) <= 1
        return (dx <= 1 and dy <= 13) if kieu == "bang" else (dx <= 13 and dy <= 1)

    @staticmethod
    def _duong(kieu, so, P, trong, toc):
        if kieu in MOI: return lap_luot(kieu, so, P, trong, toc)
        c, r = P
        if kieu == "bang":
            ung = [(c, r + 1)] if trong(c, r + 1) else []
        else:
            vuong = kieu in ("goc", "gocdinh", "luot", "dat")
            ung = [(a, r) for a in (c + 1, c - 1) if trong(a, r) and
                   (not vuong or trong(c, r + 1) and trong(a, r + 1))]
        if not ung: return "khong_co_o_ke"
        N = ung[0]
        sgn = 1 if N[0] > c or kieu == "bang" else -1
        return dict(N=N, ds=cac_buoc(kieu, so, sgn), hang={r, r+1}, cot={c, N[0]},
                    suat=1, vung={P, N, (c, r+1), (N[0], r+1)})

    def _kiem_mo(self, luot, s, m, q, o_do, B, T, tui, bay):
        """Kiểm một ứng viên, chưa đổi hàng, chưa nhận quyền. Dùng lại khi căn làn."""
        kieu, *so = luot
        v = self.v
        x, y = m["x"], m["y"]
        P = int(x // 40), int(y // 40)
        con = tui.get("autoshield")
        if type(con) is not int or con < 1 or self.auto0 is None or self.so_dinh >= self.auto0: return "het_khien_tu_dong"
        if self._thu_nguoi() or (self.tt is None and v.dk.do_luot) or getattr(v.dk, "t_len", ()) or v.dk.p.giu - MAT.keys():
            return "ban_phim"
        if m["nhot"] or m["khien"] or m["bat_tu"] or m["guc"] or m["thu"]: return "dang_che"
        if q is None or q.muc or q.viec in ("nhot", "ngoai", "cuu_nguy"): return "nao_dang_gap"
        if q.suat <= 0: return "het_suat"
        if time.perf_counter() - getattr(v.dk, "t_space", -9.0) < 0.3 or v.bm.ban or v.dk.khoa: return "vua_space"
        if T: return "co_tia"
        if any(not n["minh"] and not n["guc"] and abs(n["x2"] - x) + abs(n["y2"] - y) < (150 if kieu in ("luot", "gocdinh", "dinh") else 190) for n in s["nguoi"]): return "may_gan"
        if P in B or P in bay: return "o_co_bom"
        if not self._co_mon(kieu, tui, o_do): return "khong_co_mon"
        if kieu == "luot" and len(so) > 1 and m["toc"] < so[1]: return "toc_con_thap"
        def rong(a, b):
            return 0 <= a < 15 and 0 <= b < 13 and s["luoi"][b * 15 + a] == "0"
        kh = self._duong(kieu, so, P, lambda a,b: rong(a,b) and (a,b) not in B and (a,b) not in bay, m["toc"])
        if isinstance(kh, str):
            if kh in DIA_HINH and (B or bay) and isinstance(self._duong(kieu, so, P, rong, m["toc"]), dict):
                return "bom_hoac_bay_chan"
            return kh
        if q.suat < kh["suat"]: return "het_suat"
        if B:
            nguy, _, gan = self._vung_bom_la(s, m, kh)
            if nguy: return "co_bom_la"
            kh["bom_la_gan"] = bool(gan)
        san = v.nao.san
        if san is None or any(san.khoang[b * 15 + a] for a, b in kh["vung"]): return "o_sap_no"
        if kieu in MOI and any(not n["minh"] and not n["guc"] and (int(n["x2"] // 40), int(n["y2"] // 40)) in kh["vung"] for n in s["nguoi"]): return "may_trong_vung"
        return kh

    def _vung_bom_la(self, s, m, kh, id_do=()):
        """Trả các ID chạm vùng, vùng phủ và các bom cùng hàng/cột đã lọt qua kiểm tầm."""
        if "duong" not in sys.modules and os.path.join(D, "..", "nao") not in sys.path:
            sys.path.append(os.path.join(D, "..", "nao"))
        from duong import phu_nho
        than = {(int(m[x] // 40), int(m[y] // 40)) for x,y in (("x","y"), ("x2","y2"))}
        can_giu = kh["vung"] | than
        vi_tri, phu = {}, {}
        gan, nguy = set(), set()
        for b in s["bong"]:
            i, a, r = b[:3]
            if i in id_do:
                can_giu.add((a, r))
                continue
            tb = self.v.tam.tam_cua(i)
            uoc = getattr(tb, "tam_uoc", None)
            ne = getattr(tb, "tam_ne", None)
            if hasattr(self.v.tam, "tam_ne"): ne = self.v.tam.tam_ne(i)[0]
            du = min(14, max(ne, uoc) + 1) if all(type(t) is int and t > 0 for t in (ne, uoc)) else 14
            vi_tri[i] = {(a, r)}
            if b[4] and len(b) >= 9 and b[7] is not None and b[8] is not None:
                vi_tri[i].add((int(b[7] // 40), int(b[8] // 40)))
            phu[i] = set()
            for c, h in vi_tri[i]:
                if not (0 <= c < 15 and 0 <= h < 13):
                    nguy.add(i)
                    continue
                if any(abs(c-x) <= 1 and abs(h-y) <= 1 for x,y in than): nguy.add(i)
                if any(c == x or h == y for x,y in can_giu): gan.add(i)
                # Không sửa tập ô dùng chung trong bộ nhớ đệm của não.
                phu[i].update((j % 15, j // 15) for j in phu_nho(s["luoi"], h*15+c, du)[0])
        if not phu: return set(), set(), set()

        # Lịch của não còn xét bom lăn và thùng có thể vỡ trước khi tia tới.
        lich = getattr(getattr(self.v.nao, "cua", None), "lich", None)
        if lich is not None:
            cung_xet = can_giu.union(*vi_tri.values())
            if kh.get("ra2"): cung_xet.update(getattr(lich, "o", ()))  # kể cả lối rút vòng
            for o in cung_xet:
                for k in lich.khoang(o):
                    if k.nguon in id_do or k.nguon == -1 or k.muon < s["t"]: continue
                    if k.nguon in phu: phu[k.nguon].add(o)
                    elif o in can_giu: nguy.update(phu)
        else:
            san = self.v.nao.san
            if san is None or any(san.khoang[y*15+x] for x,y in can_giu): nguy.update(phu)

        # Mỗi quả bị kéo nổ góp toàn bộ vùng của nó, kể cả dây chuyền nhiều nấc.
        # Truy ngược từ các quả chạm đường đo để biết cả ID kích nổ.
        nguy.update(i for i, vung in phu.items() if vung & can_giu)
        cho = list(nguy)
        while cho:
            j = cho.pop()
            for i, vung in phu.items():
                if i not in nguy and vung & vi_tri[j]:
                    nguy.add(i)
                    cho.append(i)
        return nguy, set().union(*phu.values()), gan - nguy

    def _bom_la(self, s, m):
        """Một quả chỉ tính một lần theo ID, nhưng xét lại nguy cơ ở mọi nhịp."""
        tt = self.tt
        ds = s["bong"]
        tt["phu_la"] = set()
        if not ds: return []
        if tt["cho"]:
            # Chỉ nhận một quả có kiểu bóng của mình ở vùng chờ sau lệnh đặt.
            ung = [b[0] for b in ds if tuple(b[1:3]) in tt["cho"] and b[6] in self.v.kieu_minh
                   and b[0] not in tt["id_do"] and b[0] not in tt["bom_xa"]]
            if len(ung) == 1:
                tt["id_do"].add(ung[0])
                tt["cho"].clear()
        la = {b[0]: tuple(b[1:3]) for b in ds if b[0] not in tt["id_do"]}
        if not la: return []
        nguy, tt["phu_la"], gan = self._vung_bom_la(s, m, tt, tt["id_do"])
        if gan: tt["bom_la_gan"] = True
        tt["bom_xa"].update(la.keys() - nguy)
        tt["bom_xa"].difference_update(nguy)
        return sorted(la[i] for i in nguy)

    def _kiem_can(self, s, m, q, o_do, B, T, tui):
        tt = self.tt
        kieu, P = tt["kieu"], tt["P"]
        if not self.v.dk.do_luot or not self.v.dk.thu: return "mat_quyen"
        if s["gio"] >= 166: return "het_tran"
        if T: return "tia_la"
        if m["nhot"] or m["khien"]: return "dinh_truoc_khi_no"
        vi_tri = ((m["x"], m["y"]), (m["x2"], m["y2"]))
        if any((x // 40, y // 40) != P for x, y in vi_tri): return "lech_o_can"
        if s["luoi"][P[1]*15 + P[0]] != "0": return "duong_da_doi"
        kh = self._kiem_mo((kieu, *tt["so"]), s, m, q, o_do, B, T, tui, bay_cua(s))
        if isinstance(kh, str): return "may_toi_gan" if kh == "may_gan" else kh
        if kh["N"] != tt["N"] or kh["vung"] != tt["vung"]: return "duong_da_doi"
        if tt["i"] >= 2:
            if not all(self._ngay_lan(kieu, P, x, y) for x, y in vi_tri): return "chua_ngay_lan"
            tt["can_lan"] = False

    def _mo(self, s, m, q, o_do, now, x, y, B, T, tui, tui_moi):
        gio, P = s["gio"], (int(x // 40), int(y // 40))
        def vi(k):
            if not tui_moi: return
            if k != self.ly_do or now - self.t_ly_do > 5:
                self.ly_do, self.t_ly_do = k, now
                self.dem_cho[k] += 1
                self.v.sk("do_luot_cho", kieu=self.ke[self.vt][0], vi=k, gio=round(gio, 1))

        if not 14 < gio < 166 or now - self.t_xong < 2.0:
            self.cho_lan = self.cho_dat = None
            return
        if self.can_dat and not self._du_bac(self.ke[self.vt]):
            k = next((i for i in range(self.vt+1, len(self.ke)) if self._du_bac(self.ke[i])
                      and self._co_mon(self.ke[i][0], tui, o_do)), None)
            if k is None:
                self.cho_lan = self.cho_dat = None
                if self.ly_do != "thieu_bac":
                    in_log(f"  [đo] chưa đủ kết quả đạt để mở {self.ke[self.vt]}")
                return vi("thieu_bac")
            self._day_len(k)
        if not self._co_mon(self.ke[self.vt][0], tui, o_do):                  # hết Đinh / Phi tiêu / Bóng điều khiển (hoặc món không ở ô 1-8): đẩy lượt làm được lên trước
            k = next((k for k in range(self.vt, len(self.ke)) if self._du_bac(self.ke[k]) and self._co_mon(self.ke[k][0], tui, o_do)), None); mon = MON_CAN[self.ke[self.vt][0]]
            if mon != "pin" and ("mon", mon) not in self.hong:                  # ghi rõ 1 lần mỗi trận (Đinh: giữ im như bản cũ)
                self.hong["mon", mon] = 1; self.v.sk("do_luot_het_mon", mon=mon, kieu=self.ke[self.vt][0], con=tui.get(mon, 0), o_1_8=mon in list(o_do)[:8], gio=round(s["gio"], 1)); in_log(f"  [đo] hết {mon} (còn {tui.get(mon, 0)}, ở ô 1-8: {mon in list(o_do)[:8]}): bỏ các lượt {self.ke[self.vt][0]} trong trận này")
            if k is None:
                self.cho_lan = self.cho_dat = None
                return vi("khong_co_mon")
            self._day_len(k)
        bay = bay_cua(s)
        con = tui.get("autoshield")
        if self.auto0 is None and type(con) is int and con >= 1: self.auto0 = con
        def kiem(i):
            return self._kiem_mo(self.ke[i], s, m, q, o_do, B, T, tui, bay)

        k = self.vt
        kh = kiem(k)
        if self.nhuong_kieu and tui_moi:
            # Không chờ thêm sáu giây. Ưu tiên lượt ngắn đã đủ mọi điều kiện.
            da_thu = set()
            for i in sorted(range(k, len(self.ke)), key=lambda j: self.ke[j][0] not in ("dat", "datl")):
                luot = self.ke[i]
                if luot in da_thu or luot[0] == self.nhuong_kieu or not self._du_bac(luot): continue
                da_thu.add(luot)
                if not self._ngay_lan(luot[0], P, x, y) or not self._co_mon(luot[0], tui, o_do): continue
                ung = kiem(i)
                if not isinstance(ung, str):
                    k, kh = i, ung
                    break
        if isinstance(kh, str) and kh in DIA_HINH:
            khoa = (k, self.ke[k], P)
            if not self.cho_dat or self.cho_dat[0] != khoa: self.cho_dat = (khoa, now)
            if now - self.cho_dat[1] >= CHO_DIA_HINH and (tui_moi or self.cho_lan):
                # Chỉ đổi khi tìm được lượt khác đủ cả bậc, món và các chốt mở.
                can_sau = None
                for i in range(k + 1, len(self.ke)):
                    luot = self.ke[i]
                    if luot[0] == self.ke[k][0] or not self._du_bac(luot): continue
                    ngay = self._ngay_lan(luot[0], P, x, y)
                    if not ngay and can_sau is not None: continue
                    if not self._co_mon(luot[0], tui, o_do): continue
                    ung = kiem(i)
                    if isinstance(ung, str): continue
                    if ngay:
                        k, kh = i, ung
                        break
                    can_sau = i, ung
                else:
                    if can_sau is not None: k, kh = can_sau
        else:
            self.cho_dat = None
        if isinstance(kh, str):
            self.cho_lan = None
            return vi(kh)

        kieu, *so = self.ke[k]
        can = not self._ngay_lan(kieu, P, x, y)
        if can:
            # Đợi đứng yên thật, không giành hướng khi não đang đi qua một ô.
            khoa = (k, self.ke[k], x, y, m["x2"], m["y2"])
            if not self.cho_lan or self.cho_lan[0] != khoa: self.cho_lan = (khoa, now)
            if (now - self.cho_lan[1] < CHO_CAN_LAN or (m["x2"] // 40, m["y2"] // 40) != P
                    or s["luoi"][P[1]*15 + P[0]] != "0"):
                return vi("chua_ngay_lan")
        else:
            self.cho_lan = None
        if not tui_moi: return  # túi đọc thưa, chỉ nhận quyền đúng nhịp vừa đọc được
        if k != self.vt:
            in_log(f"  [đo] đổi lượt ở {P}, làm {self.ke[k]} trước, giữ lại {self.ke[self.vt]}")
            self._day_len(k)
        self.nhuong_kieu = None
        self.cho_lan = self.cho_dat = None
        # Kiểu mới đã có hai bước về tâm. Kiểu cũ chỉ thêm hai bước khi cần căn.
        if can and kieu not in MOI: kh["ds"] = [("x", 0., 1.), ("y", 0., 1.)] + kh["ds"]
        self.tt = dict(kh, kieu=kieu, so=so, P=P, i=0, t=now, t0=now, moi=True, yen=None,
                       B0=set(B), han=now + 9., can_lan=can, cho=set(), id_do=set(), bom_xa={b[0] for b in s["bong"]}, **self._ten())
        if kieu in MOI:
            self.tt.update(R0=bong_dk(s), cua=set(), no_o=P, truc=kh.get("truc"), dau=kh.get("dau", 1))
        self._nhan()
        self.so_mo += 1
        self.v.sk("do_luot_mo", kieu=kieu, so=so, P=P, N=kh["N"], gio=round(gio, 2), toc=m["toc"], can_lan=can, **self._ten())

    # ================= KIỂU MỚI: gói A bước 2 "nửa ô" (hang / cot bom thường, N6 Phi tiêu, N7 Bóng điều khiển, N8 quả nối trễ) =================
    def _ten(self):
        t = DoLuot.ten[DoLuot.vt] if DoLuot.vt < len(DoLuot.ten) else ""; return {"phep": t} if t else {}

    def _bam(self, ma, giu=0.05):
        """Trả giờ gửi (perf_counter, cùng đồng hồ với mẫu)."""
        self.phim_do.add(ma)  # đăng ký trước khi ghi có thể lỗi
        t = self.v.dk.p.xuong(ma); self.nha.append((time.perf_counter() + giu, ma)); return t or time.perf_counter()

    def _co_mon(self, kieu, tui, o_do):
        mon = MON_CAN.get(kieu)
        if mon is None or (not tui and mon != "pin"): return True               # túi chưa đọc được: chưa kết luận (riêng Đinh giữ cách xét của bản cũ)
        return tui.get(mon, 0) >= 1 and mon in list(o_do)[:8]

    def _viec_sau(self, s, m, now, x, y, B, tui, che):
        """mỗi nhịp: (1) việc theo dõi SAU lượt: túi trừ món trễ mấy giây, quả nối không nổ cùng thì nổ riêng lúc nào; (2) Bóng điều khiển của mình còn nằm lại (lượt bị bỏ dở, bóng rơi sai ô): lúc không trong lượt và
        thân đã ngoài chữ thập của nó thì Space cho nổ (để lại thì lệnh thả bom farm của não thành lệnh kích lúc nó không ngờ). Trả True = còn Bóng điều khiển trên sân -> chưa mở lượt mới"""
        for k in list(self.theo):
            if k["viec"] == "tui":
                con = tui.get(k["mon"]) if tui else None
                if (con is not None and con < k["truoc"]) or now > k["het"]: self.theo.remove(k); self.v.sk("do_luot_sau", viec="tui", mon=k["mon"], truoc=k["truoc"], con=con, sau=round(now - k["t"], 2), **k["ai"])
            elif k["o"] not in B or now > k["het"]: self.theo.remove(k); self.v.sk("do_luot_sau", viec="qua_noi", o=k["o"], con=k["o"] in B, no_rieng_sau=round(now - k["t_no"], 3), **k["ai"])
        R = bong_dk(s)
        self.sot = {o: i for o, i in self.sot.items() if o in R and any(tuple(b[:3]) == (i, *o) for b in s["bong"])}
        if not R: return False
        if (self.tt is None and not self.v.dk.do_luot and not che and not m["guc"]
                and now - self.t_don > .35 and len(R) == 1):
            o = next(iter(R))
            xa = all(abs(a - o[0]*40 - 20) >= 60 and abs(b - o[1]*40 - 20) >= 60
                     for a, b in ((x, y), (m["x2"], m["y2"])))
            if xa and self._chong_kich(s, m, o) < BIEN:
                self._nhan()
                self.t_don = now
                self._bam(SPACE)
                self.v.sk("do_luot_don_dk", o=sorted(R), gio=round(s["gio"], 2))
        return True

    def _bong_cua_minh(self, s, o):
        """Một bóng đứng yên, có cờ điều khiển, đúng kiểu đã nhận của mình."""
        bs = s["bong"]
        if len(bs) != len((s.get("tho") or {}).get("bong") or ()) or bong_dk(s) != {o}: return None
        tai_o = [b for b in bs if tuple(b[1:3]) == o]
        if len(tai_o) != 1: return None
        b = tai_o[0]
        if b[4] or not b[6] or b[6] not in self.v.kieu_minh: return None
        chu = self.v.tam.tam_cua(b[0])
        if chu is None or not chu.minh: return None
        return b[0]

    def _chong_kich(self, s, m, o):
        """Không đủ bằng chứng hoặc não đang bận thì cấm Space như khi đứng trong tia."""
        dk = self.v.dk
        if (time.perf_counter() - s["t"] > .05 or o not in self.sot or self._bong_cua_minh(s, o) != self.sot[o] or self._thu_nguoi()
                or self.v.bm.ban or dk.khoa or getattr(dk, "t_len", ())
                or getattr(dk, "phim", None) is not None or getattr(dk, "giu", None) is not None
                or dk.p.giu - {self.giu} or time.perf_counter() - dk.t_space < .15):
            return 480
        # Xét cả hướng đang nhận lẫn lệnh mới đổi, suốt 150 ms tới lúc nổ.
        vec = {"Right": (1, 0), "Left": (-1, 0), "Up": (0, -1), "Down": (0, 1)}
        huong = {tuple(s.get("huong_nhan") or (0, 0))}
        if self.giu in MAT: huong.add(vec[MAT[self.giu]])
        if m.get("di", True):
            if m.get("huong") not in vec: return 480
            huong.add(vec[m["huong"]])
        tia = chu_thap(o)
        xa = m["toc"] * 33.3 * .15
        lon = 0
        for x, y in ((m["x"], m["y"]), (m["x2"], m["y2"])):
            for dx, dy in huong:
                if abs(dx) + abs(dy) > 1: return 480
                # Trên một trục, chồng lớn nhất khi tâm thân gần trục tia nhất.
                di = min(xa, max(0, (o[0]*40 + 20 - x)*dx + (o[1]*40 + 20 - y - 11.5)*dy))
                lon = max(lon, chong(x + dx*di, y + dy*di, tia))
        return lon

    def _nhip_moi(self, s, m, o_do, now, x, y, B, T, tui, che, la):
        tt = self.tt; kieu = tt["kieu"]; P, N = tt["P"], tt["N"]; px, py = P[0] * 40 + 20, P[1] * 40 + 20; mx, my = tt["moc"]; v = m["toc"] * 33.3; buoc = tt["ds"][tt["i"]]; ten = buoc[0]; moi = tt["moi"]; tt["moi"] = False
        vt = (round(x - mx, 1), round(y - my, 1)); pc = time.perf_counter()
        if m["guc"] or s["gio"] > 176: return self.bo(now, "het_tran")
        if kieu == "noi" and tt.get("ra2") and not tt.get("khong_tha") and "t_q" not in tt and N in B: tt["t_q"] = now; tt["cua"].add(N); tt["q_hien"] = round(now - tt["t_mon"], 3)      # quả hai vừa hiện
        if kieu == "noi" and tt.get("ra2"):
            # Nếu đã bấm, vẫn phải rút trước khi trả quyền. Không chấm lượt bị phá.
            if la: tt["bo_ngoai"] = "co_bom_la"
            if not self._canh_rut_noi(s, m, B, T):
                return self.bo(now, "het_duong_rut", ly=tt.get("khong_tha") or "sau_space_hai")
            if tt.get("bo_ngoai") and tt.get("thoat_tia"):
                return self.bo(now, tt["bo_ngoai"])
        if not tt.get("t_no"):
            if kieu == "noi" and "t_hien" in tt and not tt.get("ra2"):
                # Từ lúc chốt vẫn phải kiểm đường rút. Gốc mất / nổ sớm cũng rút ngay.
                if P in T or P not in B or (ten == "cho_gio" and self._con_noi(s) <= .6 + buoc[1] + TRE_HIEN):
                    tt["chot"] = True
                    loi, trong = self._duong_noi(s, m, B, T)
                    if la and not loi: loi = "co_bom_la"
                    if loi:
                        if la: tt["bo_ngoai"] = "co_bom_la"
                        elif loi == "may_toi_gan" or T & (tt["vung"] - {P}):
                            tt["bo_ngoai"] = "may_toi_gan" if loi == "may_toi_gan" else "tia_la"
                        self._rut_noi(now, x, loi, trong)
                        if self.tt is None or P not in T: return
            if tt["no_o"] in tt["cua"] and tt["no_o"] not in B and tt["no_o"] not in T:      # quả đích rời ô mà ô đó không có tia: mẫu tia tới trễ 1 nhịp, hoặc bom bị ĐÁ lăn đi (Quỷ đỏ, SO_DO mục K) -> quá 0,1 s thì bỏ lượt
                tt.setdefault("t_mat", now)
                if now - tt["t_mat"] > 0.1: return self.bo(now, "bom_bi_day", o=tt["no_o"])
            if tt["no_o"] in tt["cua"] and tt["no_o"] in T:                    # quả đích vừa nổ (có tia ngay tại ô của nó)
                now_ = now; now = tt.get("t_mat", now); tt["t_no"] = now; tt["luc_no"] = (*vt, round(m["x2"] - mx, 1), round(m["y2"] - my, 1)); tt["tia"] = sorted(T & (tt["vung"] | {P})); tt["vet"] = [vt]; tt["dinh"] = None; tt["het_tia"] = None; tt["chong"] = tt["chong_sv"] = 0.0
                tt["tuoi_no"] = round(now - tt["t_hien"], 3); tt["den_noi"] = ten == "cho_no"; tt["no_sau"] = round(now - tt["t_mon"], 3) if "t_mon" in tt else None; now = now_
            elif che: return self.bo(now, "dinh_truoc_khi_no", nhot=m["nhot"], khien=m["khien"])
            elif not tt.get("chot"):                                         # chưa bấm món / Space quyết định: có gì lạ là bỏ lượt, trả phím cho não
                gan = [n["ten"] for n in s["nguoi"] if not n["minh"] and not n["guc"] and (abs(n["x2"] - x) + abs(n["y2"] - y) < 70 or (int(n["x2"] // 40), int(n["y2"] // 40)) in tt["vung"])]
                if la or gan: return self.bo(now, "co_bom_la" if la else "may_toi_gan", bom=la[:3], may=gan)
                if T & tt["vung"]: return self.bo(now, "tia_la")
        if tt.get("t_no"):                                                   # ---- đang có tia: đi nốt đường rút, ghi vết, diện tích chồng lớn nhất, có dính không ----
            self._di_ra(x, y, v)
            if vt != tt["vet"][-1] and len(tt["vet"]) < 60: tt["vet"].append(vt)
            tt["chong"] = max(tt["chong"], chong(x, y, T)); tt["chong_sv"] = max(tt["chong_sv"], chong(m["x2"], m["y2"], T))
            if che and tt["dinh"] is None: tt["dinh"] = dict(sau=round(now - tt["t_no"], 3), nhot=m["nhot"], khien=m["khien"], vt=vt)
            if "t_q" in tt and "t_q_mat" not in tt and N not in B: tt["t_q_mat"] = now
            if kieu == "noi" and (N[0], N[1] + 1) in T: tt["tia_q"] = True         # tia DỌC ở cột quả hai (ô dưới N): chỉ có khi chính quả hai nổ (gốc chỉ cho tia ngang qua N)
            if not any(abs(a - x / 40 + 0.5) < 2.2 and abs(b - y / 40 + 0.5) < 2.2 for a, b in T): tt["het_tia"] = tt["het_tia"] or now
            if (tt["het_tia"] and now - tt["het_tia"] > 0.2) or now - tt["t_no"] > 1.6: self._ket(s, m, now, B, tui)
            return
        if ten == "toi":                                                     # đi theo 1 trục tới px cho trước rồi ĐỨNG YÊN (như bước "x" / "y" cũ, đích tính sẵn)
            doc = buoc[1] == "y"; pos, khac = (y, x) if doc else (x, y)
            if moi: tt["dich"] = buoc[2]; tt["sai"] = buoc[3]; tt["phim"] = (LEN, XUONG) if doc else (TRAI, PHAI); tt["khac"] = khac; tt["nhich"] = False
            if abs(khac - tt["khac"]) > 3.5: return self.bo(now, "lech_truc", lech=round(khac - tt["khac"], 1), vt=vt)
            if now - tt["t"] > 1.8: return self.bo(now, "khong_toi_duoc", vt=vt)
            if self._toi(pos, v, now): self._sang(now)
            return
        if ten == "bom":                                                     # Space ở ô đang đứng, chờ bom hiện
            if moi: tt["bam_goc"] = self._bam(SPACE); tt["o_tha"] = (int(x // 40), int(y // 40)); tt["cho"].add(tt["o_tha"])
            if tt["o_tha"] in B:
                tt["gio_hien"] = s["gio"]
                tt["id_goc"] = next(b[0] for b in s["bong"] if tuple(b[1:3]) == tt["o_tha"])
                tt["cua"].add(tt["o_tha"]); tt["t_hien"] = now; tt["bom_len"] = round(now - tt["t"], 3); self._sang(now)
            elif now - tt["t"] > 0.4: self.bo(now, "bom_khong_len")
            return
        if ten == "mat":                                                     # quay mặt về quả đích: nhấn phím hướng 1 khung rồi nhả, tới khi game báo đúng hướng mặt (tối đa 3 lần)
            if now - tt["t_hien"] > 2.3: return self.bo(now, "het_gio_nem", tuoi=round(now - tt["t_hien"], 2))      # bom sắp tự nổ: ném cũng không biết nổ vì ai; còn ~0,67 s cho não rút
            if moi: tt["go"] = 0; tt["t_go"] = None; tt["p_go"] = (x, y)
            if self.giu is not None:                                         # lần 1 nhả ngay khi thấy nhúc nhích; lần 2, 3 đi thêm 3 / 6 px (phòng khi 1 khung chưa đủ để game đổi hướng mặt)
                if abs(x - tt["p_go"][0]) + abs(y - tt["p_go"][1]) > 0.3 + 3.0 * (tt["go"] - 1) or now - tt["t_go"] > 0.06 + 0.02 * (tt["go"] - 1): self._huong(None); tt["t_go"] = now
                return
            if tt["t_go"] is not None and now - tt["t_go"] < 0.06: return       # chờ hết trớn
            if m["huong"] == MAT[buoc[1]]: return self._sang(now)
            if tt["go"] >= 3: return self.bo(now, "khong_quay_mat", mat=m["huong"], can=MAT[buoc[1]])
            tt["go"] += 1; tt["p_go"] = (x, y); tt["t_go"] = now; self._huong(buoc[1]); return
        if ten == "nem":                                                     # ném Phi tiêu: không giữ phím hướng nào, đứng yên (có GIU thì _di_ra rẽ sau GIU giây)
            tt["tui_truoc"] = tui.get("dart"); tt["t_mon"] = self._bam(PHIM_O[list(o_do).index("dart") + 1], 0.06); tt["bam"] = vt; tt["mat_truoc"] = m["huong"]; tt["tuoi_bam"] = round(now - tt["t_hien"], 3)
            tt["o_dung"] = (int(x // 40), int(y // 40)); tt["o_dung_sv"] = (int(m["x2"] // 40), int(m["y2"] // 40)); tt["chot"] = True
            if buoc[1] is not None: tt["re"] = buoc[1:]; tt["re_tt"] = "cho"
            self.theo.append(dict(viec="tui", mon="dart", truoc=tt["tui_truoc"] or 0, t=now, het=now + 25, ai=dict(kieu=kieu, so=tt["so"], gio=round(s["gio"], 2))))
            return self._sang(now)
        if ten == "mon":                                                     # dk: Bóng điều khiển lúc ĐỨNG YÊN giữa ô P, chờ hiện
            if moi: tt["cho"].add(P); self._bam_dk(s, now, o_do, tui, vt)
            if self._cho_dk(s, now, vt): return self._sang(now) if tt["o_bom"] == P else self._ket(s, m, now, B, tui, sai_o=True)
            return
        if ten == "kich":                                                    # dk: đang đứng yên ở ô chéo (ngoài chữ thập của bóng): chờ CHO giây rồi Space
            if moi: tt["t_toi"] = now
            if now - tt["t_toi"] < buoc[1]: return
            if self._chong_kich(s, m, tt["no_o"]) >= BIEN: return self.bo(now, "chua_an_toan", vt=vt)
            tt["t_space"] = [self._bam(SPACE)]; tt["t_mon"] = tt["t_space"][0]; tt["tuoi_kich"] = round(now - tt["t_hien"], 3); tt["bam_kich"] = vt; tt["chot"] = True; return self._sang(now)
        if ten == "chay":                                                    # dkl / datl: chạy NGANG qua góc dưới ô P (đang lệch xuống), tới lệch ngang DX thì bấm Bóng điều khiển / Space, chạy tiếp ra ô chéo (_ra)
            if moi: tt["y_chay"] = y; self._huong(PHAI if N[0] > P[0] else TRAI)
            if abs(y - tt["y_chay"]) > 3.5: return self.bo(now, "lech_truc", lech=round(y - tt["y_chay"], 1), vt=vt)
            if abs(x - px) >= buoc[1]:
                if abs(x - px) > 15.5: return self.bo(now, "qua_nguong", vt=vt)      # sát ranh ô: bom dễ rơi sang ô bên (SO_DO: cách ranh >= 5 px mới chắc ô)
                tt["cho"].update(tt["vung"])
                if kieu == "dkl": self._bam_dk(s, now, o_do, tui, vt)
                else: tt["t_mon"] = self._bam(SPACE); tt["bam"] = vt
                tt["chot"] = tt["chay_ra"] = True; self._sang(now)
            elif now - tt["t"] > 0.4: self.bo(now, "khong_chay_duoc", vt=vt)
            return
        self._di_ra(x, y, v)
        if ten == "hien_kich":                                               # dkl: bóng vừa HIỆN là Space ngay, miễn thân đã ra ngoài vùng trúng của chữ thập quả đó (chồng < 256 px2)
            if "o_bom" not in tt:
                if not self._cho_dk(s, now, vt): return
                if tt["o_bom"] != P: return self._ket(s, m, now, B, tui, sai_o=True)      # rơi sai ô: KHÔNG kích (đường rút tính cho ô P), trả phím; _viec_sau kích bỏ sau khi não đã ra khỏi chữ thập
            c1 = self._chong_kich(s, m, P)
            if c1 < BIEN: tt["t_space"] = [self._bam(SPACE)]; tt["t_mon"] = tt["t_space"][0]; tt["cho_kich"] = round(tt["t_mon"] - tt["t_hien"], 3); tt["bam_kich"] = vt; tt["chong_kich"] = round(c1); self._sang(now)
            elif now - tt["t_hien"] > 0.6: self.bo(now, "chua_an_toan", vt=vt)
            return
        if ten == "cho_dat2":                                                # datl: chỉ xem bom rơi vào ô nào rồi trả phím cho não chạy
            moi_ = [tuple(b[1:3]) for b in s["bong"] if b[0] in tt["id_do"]]
            if moi_: self._ket(s, m, now, B, tui, o_bom=moi_[0], lech_o=(moi_[0][0] - P[0], moi_[0][1] - P[1]), bom_len=round(now - tt["t_mon"], 3))
            elif now - tt["t"] > 0.4: self.bo(now, "bom_khong_len")
            return
        if ten == "cho_gio":                                                 # noi: đứng giữa ô N chờ tới giờ bấm để quả hai HIỆN lúc gốc còn T giây
            t_bam = tt["t_hien"] + NO - buoc[1] - TRE_HIEN
            if moi and now > t_bam - 0.25 and not tt.get("chot"): return self.bo(now, "toi_muon")
            if du_noi(buoc[1], v) < .04:
                if not tt.get("chot"): return self.bo(now, "toc_thap", toc=m["toc"])
                return self._rut_noi(now, x, "toc_thap_sat_gio", trong)
            if tt.get("chot"):
                # Ngay cả khi giờ mẫu chưa tới mốc bấm, lúc xử lý có thể đã quá muộn.
                tre = max(.03, (s.get("tre_mang") or 0) / 2)
                if self._con_noi(s) < tre + 42. / max(v, 1.) + .04:
                    return self._rut_noi(now, x, "khong_kip_rut", trong)
                if now < t_bam - .004: return
                if time.perf_counter() - now > .05:
                    return self._rut_noi(now, x, "mau_tre", trong)
                tt["t_mon"] = self._bam(SPACE)
                tt["cho"].add(N)
                tt["bam"] = vt; tt["con_tinh"] = round(self._con_noi(s, tt["t_mon"]), 3)
                tt["ra2"] = "ngang"
                self._huong(PHAI if N[0] > P[0] else TRAI)
                self._sang(now)
            return
        if ten == "cho_no":
            if kieu in ("nemn", "nemd") and "tieu" not in tt and s.get("phi_tieu"): tt["tieu"] = [round(z, 2) for z in s["phi_tieu"][0]]; tt["tieu_sau"] = round(now - tt["t_mon"], 3)      # Phi tiêu đang bay (0x7bd448)
            if kieu in ("dk", "dkl"):
                if pc - tt["t_space"][0] > 1.2: return self.bo(now, "khong_no", lan_space=len(tt["t_space"]), hien=tt.get("hien"))
                if len(tt["t_space"]) < 3 and pc - tt["t_space"][-1] > 0.30 and self._chong_kich(s, m, tt["no_o"]) < BIEN: tt["t_space"].append(self._bam(SPACE))      # Space trước không kích: bấm lại
            elif kieu in ("nemn", "nemd") and pc - tt["t_mon"] > 1.0: return self._ket(s, m, now, B, tui, hut=True)      # ném 1 s rồi đích chưa nổ = tiêu HỤT: ghi kết quả, trả phím cho não rút trước khi bom tự nổ
            elif now - tt["t_hien"] > buoc[1]: return self.bo(now, "khong_no", bom=sorted(B & tt["cua"]))
            return

    def _con_noi(self, s, luc=None):
        """Lấy hạn sớm nhất theo giờ gửi gốc, giờ thấy gốc và tuổi trong game."""
        tt = self.tt
        luc = time.perf_counter() if luc is None else luc
        hien = min(tt["t_hien"], tt["bam_goc"] + TRE_HIEN)
        tuoi = max(s["t"] - hien, s["gio"] - tt["gio_hien"])
        return NO - tuoi - max(0., luc - s["t"])

    @staticmethod
    def _o_may(s):
        return {(int(n[a] // 40), int(n[b] // 40)) for n in s["nguoi"] if not n["minh"] and not n["guc"]
                for a, b in (("x", "y"), ("x2", "y2"))}

    def _canh_rut_noi(self, s, m, B, T):
        """Kiểm lại cả lúc đứng chờ. Chỉ tính tia dọc giả định tại N nếu đã bấm Space hai."""
        tt = self.tt
        P, N = tt["P"], tt["N"]
        a, b = N
        dau = a - P[0]
        x0, y0 = tt["moc"]
        dx, dy = dau * (m["x"] - x0), m["y"] - y0
        ngang = PHAI if dau > 0 else TRAI
        bo_qua_hai = bool(tt.get("khong_tha"))
        chan = (B if bo_qua_hai else B - {N}) | T | self._o_may(s) | set(bay_cua(s))
        tia = chu_thap(P)
        if not bo_qua_hai: tia.update(chu_thap(N))
        # Lối vòng có thể ra ngoài vùng đã kiểm lúc mở lượt.
        tia.update(tt["phu_la"])
        tia.update(T)
        chong_max = max(chong(m["x"], m["y"], tia), chong(m["x2"], m["y2"], tia))
        if chong_max == 0 and self.giu is None:
            tt["thoat_tia"] = True
            return True
        # Tia vừa chạm nơi đã dừng thì không còn thời gian chuyển lối.
        # Khi đang rút, phần đuôi thân có thể còn chồng nhẹ tia gốc (< BIEN).
        if tt.pop("thoat_tia", False) and (chong(m["x"], m["y"], T) or chong(m["x2"], m["y2"], T)):
            return False

        def trong(i, j):
            c, r = a + dau*i, b + j
            return (0 <= c < 15 and 0 <= r < 13 and (c,r) not in chan
                    and s["luoi"][r*15+c] == "0")

        def dich_sach(i, j):
            return (a + dau*i, b + j) not in tia

        v = m["toc"] * 33.3
        con = self._con_noi(s)
        if v <= 0 or (con <= 0 and chong_max >= BIEN): return False
        if bo_qua_hai:
            # Không có quả ở N, có thể xuống thẳng. Nếu rút ngang, phải còn
            # lối rẽ sạch ở cột kế. Không đi vòng xuyên cột bom mới.
            tre = max(.03, (s.get("tre_mang") or 0)/2)
            if abs(dx) <= 12 and trong(0, 1) and dich_sach(0, 1):
                if chong_max >= BIEN and con < tre + max(0., 16 - dy)/v: return False
                h = XUONG if dy < 40 - v / 120 - .5 else None
            else:
                if abs(dy) < 20 and not trong(1, 0): return False
                for j in (1, -1):
                    if dy*j < -4 or not trong(1, j) or not dich_sach(1, j): continue
                    can = max(0., 26 - dx) + max(0., (16 if j == 1 else 39) - dy*j)
                    if chong_max >= BIEN and con < tre + can/v: continue
                    if dx < 26: h = ngang
                    elif dy*j < 40 - v / 120 - .5: h = XUONG if j == 1 else LEN
                    else: h = None
                    break
                else: return False
            self._huong(h)
            return True
        # Lối gốc đi ngang 26 px rồi xuống. Đi nốt tới tâm ô chéo để cả hai vị trí hết chồng.
        if ("vong" not in tt and (dy >= 20 or trong(1, 0)) and (dx >= 20 or trong(0, 1))
                and trong(1, 1) and dich_sach(1, 1)):
            if dx < 26: h = ngang
            elif dy < 26: h = XUONG
            elif dx < 37: h = ngang
            elif dy < 38: h = XUONG
            else: h = None
        else:
            # Vòng dọc trước, rồi đi ngang ra ngoài cột N, hoặc qua cả cột E nếu E có bom.
            # Tới lệch ngang 21 px so với cột tia cuối, thân còn chồng tối đa 225 px².
            cu = tt.get("vong")
            for j in (1, -1):
                if dy*j < -4: continue
                if dx < 20 and not trong(0, j): continue
                if dx < 60 and not trong(1, j): continue
                if dx >= 20 and dy*j < 20 and not trong(1, 0): continue
                i = 1 if dich_sach(1, j) else 2
                if cu and cu[1] == j: i = max(i, cu[0])
                if i == 2 and not (trong(2, j) and dich_sach(2, j)): continue
                doc = 22 if j == 1 else 40
                con_doc = max(0., doc - j*dy)
                can = con_doc + max(0., 40*(i-1) + 21 - dx)
                tre = max(.03, (s.get("tre_mang") or 0)/2) + .04 if cu != (i,j) else .03
                if chong_max >= BIEN and con < tre + can/v: continue
                tt["vong"] = (i,j)
                if con_doc: h = XUONG if j == 1 else LEN
                elif dx < 40*i - 2: h = ngang
                else: h = None
                break
            else: return False
        self._huong(h)
        return True

    def _duong_noi(self, s, m, B, T):
        tt = self.tt
        P = tt["P"]
        may = self._o_may(s)
        chan = B | T | may | set(bay_cua(s))
        trong = {(a, b) for a, b in tt["vung"] if (a, b) not in chan and s["luoi"][b*15+a] == "0"}
        if P in T or not any(b[0] == tt["id_goc"] and tuple(b[1:3]) == P and not b[4] for b in s["bong"]):
            return "goc_mat_hoac_no", trong
        if P in may or tt["vung"] - {P} - trong: return "duong_rut_bi_chan", trong
        if any(not n["minh"] and not n["guc"] and abs(n[a]-m[a]) + abs(n[b]-m[b]) < 70
               for n in s["nguoi"] for a, b in (("x","y"), ("x2","y2"))): return "may_toi_gan", trong
        if any(abs(m[a] - tam) > 4 for a, tam in zip(("x","y","x2","y2"), tt["moc"] * 2)):
            return "lech_o_noi", trong
        return None, trong

    def _rut_noi(self, now, x, ly, trong):
        """Chưa thả quả hai nên có thể đi thẳng xuống dưới N, tránh E bị chặn."""
        tt = self.tt
        a, b = tt["N"]
        huong = 1 if a > tt["P"][0] else -1
        tt["khong_tha"] = ly
        if abs(x - tt["moc"][0]) <= 12 and (a, b+1) in trong:
            tt["ra2"] = "xuong"
            self._huong(XUONG)
        elif (a+huong, b) in trong and (a+huong, b+1) in trong:
            tt["ra2"] = "ngang"
            self._huong(PHAI if huong > 0 else TRAI)
        else:
            return self.bo(now, "het_duong_rut", ly=ly)
        tt["i"] = len(tt["ds"]) - 1
        tt["t"] = now
        tt["moi"] = True
        self.v.sk("do_luot_rut", vi=ly, huong=tt["ra2"])

    def _bam_dk(self, s, now, o_do, tui, vt):
        tt = self.tt; tt["tui_truoc"] = tui.get("remote"); tt["t_mon"] = tt["t_dk"] = self._bam(PHIM_O[list(o_do).index("remote") + 1], 0.06); tt["bam"] = vt
        self.theo.append(dict(viec="tui", mon="remote", truoc=tt["tui_truoc"] or 0, t=now, het=now + 25, ai=dict(kieu=tt["kieu"], so=tt["so"], gio=round(s["gio"], 2))))

    def _cho_dk(self, s, now, vt):
        """chờ Bóng điều khiển vừa bấm hiện ra: True khi đã hiện (ô nó nằm = tt["o_bom"]); quá 0,5 s thì bỏ lượt"""
        tt = self.tt
        moi = (bong_dk(s) - tt["R0"] - tt["B0"]) & tt["vung"]
        if len(moi) == 1:
            o = next(iter(moi))
            i = self._bong_cua_minh(s, o)
            if i is not None:
                self.sot[o] = i
                tt["no_o"] = tt["o_bom"] = o
                tt["cua"].add(o)
                tt.update(t_hien=now, hien=round(now - tt["t_dk"], 3), vt_hien=vt, co_dk=True)
                return True
        if now - tt["t_dk"] > 0.5: self.bo(now, "mon_khong_len", vt=vt)
        return False

    def _di_ra(self, x, y, v):
        """dkl / datl ra ô chéo, nem có GIU thì tới giờ mới rẽ. Riêng noi do _canh_rut_noi điều khiển."""
        tt = self.tt; k = tt["kieu"]
        if tt.get("chay_ra"): self._ra(x, y, v, tt["N"])
        elif tt.get("re"):
            giu, phim, (truc, dich) = tt["re"]; pos = y if truc == "y" else x
            if tt["re_tt"] == "cho" and time.perf_counter() - tt["t_mon"] >= giu: self._huong(phim); tt["giu_that"] = round(time.perf_counter() - tt["t_mon"], 4); tt["re_tt"] = "di"
            elif tt["re_tt"] == "di" and abs(dich - pos) <= v / 120 + 0.5: self._huong(None); tt["re_tt"] = "dung"

    def _ket(self, s, m, now, B, tui, **them):
        """ghi kết quả 1 lượt kiểu mới (sự kiện "do_luot"), sang lượt kế, trả phím cho não"""
        if self.tt.get("bo_ngoai"): return self.bo(now, self.tt["bo_ngoai"])
        tt = self.tt; kieu = tt["kieu"]; P, N = tt["P"], tt["N"]; ln = tt.get("luc_no")
        e = dict(kieu=kieu, so=tt["so"], P=P, N=N, toc=m["toc"], gio=round(s["gio"], 2), bam=tt.get("bam"), luc_no=ln, no_sau=tt.get("no_sau"), tuoi_no=tt.get("tuoi_no"), den_noi=tt.get("den_noi"), tia=tt.get("tia"), dinh=tt.get("dinh"), vet=tt.get("vet"),
                 chong=round(tt.get("chong", 0)), chong_sv=round(tt.get("chong_sv", 0)), mat=round((tt.get("t_no") or now) - tt["t0"], 3), **({"phep": tt["phep"]} if tt.get("phep") else {}), **them)
        if kieu in ("hang", "cot", "nemn", "nemd") and ln: e["lech"] = round(ln[tt["truc"]] * tt["dau"], 1); e["lech_sv"] = round(ln[2 + tt["truc"]] * tt["dau"], 1)      # độ lệch THẬT lúc nổ trên trục đang đo (hình / vị trí báo về)

        if kieu in ("nemn", "nemd"):
            e.update(lech_bam=round(tt["bam"][tt["truc"]] * tt["dau"], 1), mat_truoc=tt["mat_truoc"], tuoi_bam=tt["tuoi_bam"], o_dung=tt["o_dung"], o_dung_sv=tt["o_dung_sv"], tieu=tt.get("tieu"), tieu_sau=tt.get("tieu_sau"), trung=bool(tt.get("tuoi_no") and tt["tuoi_no"] < 2.85),
                     giu=tt["re"][0] if tt.get("re") else None, giu_that=tt.get("giu_that"), tui_truoc=tt["tui_truoc"], tui_sau=tui.get("dart"))      # trung: đích nổ SỚM hơn tuổi tự nổ (2,975 s) = nổ vì tiêu
        if kieu in ("dk", "dkl"):
            ts = tt.get("t_space") or []
            e.update(co_dk=tt.get("co_dk"), hien=tt.get("hien"), o_bom=tt.get("o_bom"), lech_o=(tt["o_bom"][0] - P[0], tt["o_bom"][1] - P[1]) if tt.get("o_bom") else None, vt_hien=tt.get("vt_hien"), lan_space=len(ts), space=[round(t - ts[0], 3) for t in ts],
                     no_sau_cuoi=round(tt["t_no"] - ts[-1], 3) if ts and tt.get("t_no") else None, hien_no=round(tt["t_no"] - tt["t_hien"], 3) if tt.get("t_no") else None, tuoi_kich=tt.get("tuoi_kich"), cho_kich=tt.get("cho_kich"),
                     bam_kich=tt.get("bam_kich"), chong_kich=tt.get("chong_kich"), tui_truoc=tt.get("tui_truoc"), tui_sau=tui.get("remote"))
        if kieu == "noi":
            cung = "t_q" in tt and "t_q_mat" in tt and tt["t_q_mat"] - tt["t_no"] < 0.1 and bool(tt.get("tia_q"))
            e.update(tia_q=bool(tt.get("tia_q")), moc=tt["so"][0], con_tinh=tt.get("con_tinh"), q_hien=tt.get("q_hien"), hien_truoc=round(tt["t_no"] - tt["t_q"], 3) if "t_q" in tt else None, cung=cung, q_con=N in B, khong_tha=tt.get("khong_tha"))
            if "t_q" in tt and not cung and N in B: self.theo.append(dict(viec="qua_noi", o=N, t_no=tt["t_no"], het=now + 4.0, ai=dict(kieu=kieu, so=tt["so"], gio=e["gio"])))
        self._ghi_nhieu(e)
        DoLuot.kq.append(e); self.v.sk("do_luot", **e); DoLuot.vt += 1
        if self.can_dat and dat_bac(e): self.dat.add((kieu, *tt["so"]))
        in_log(f"  [đo] {kieu}:{tt['so']} {e.get('phep', '')} giây {s['gio']:.1f} P{P} N{N} tốc {m['toc']}: " + ", ".join(f"{k} {e[k]}" for k in ("bam", "lech", "luc_no", "no_sau", "tuoi_no", "chong", "trung", "tieu", "giu_that", "hien", "o_bom", "lech_o", "lan_space", "space", "cho_kich", "hien_no", "hien_truoc", "cung", "sai_o") if e.get(k) is not None)
               + (" -> " + ("DÍNH " + str(e["dinh"]) if e["dinh"] else "KHÔNG dính") if ln else ""))
        self._tra(now)


def lop_vong_do():
    """lớp vòng chơi của công cụ đo = não né + farm (danh = false) + DoLuot. Nạp vong_pro (kéo cả não) CHỈ ở đây: --kho / --tu-thu không cần, không chạm"""
    import vong_pro, giu_phim
    assert giu_phim.PHIM_O == PHIM_O, "nao/giu_phim.py đổi PHIM_O: sửa bản chép ở đầu file này"

    class VongDo(vong_pro.VongPro):
        def __init__(self, dk, cs=None, ten_nguon="", su_kien=None, xem=False, tsp=None):
            tsp = tsp or vong_pro.doc_tsp(); tsp["danh"] = False; super().__init__(dk, cs, ten_nguon, su_kien, xem, tsp); self.do = DoLuot(self)

            # Vòng ngoài gọi nha_het cả khi mất mẫu và khi kết thúc trước xu_ly.
            nha = dk.nha_het
            def nha_het():
                try: self.do._tra(time.perf_counter())
                finally: nha()
            dk.nha_het = nha_het
            # nha_het còn chạy khi mất mẫu. Chỉ tổng kết lúc đóng điều khiển của trận.
            dong = dk.dong
            def dong_do():
                try: return dong()
                finally: in_log(self.do.tom_tat())
            dk.dong = dong_do

        def xu_ly(self, s, kieu_bong=None, o_do=(), mau=None):
            try:
                tiep = super().xu_ly(s, kieu_bong, o_do, mau)
                if not tiep:
                    self.do._tra(time.perf_counter())
                    return False
                try: self.do.nhip(s, self.q, o_do)
                except Exception as e:
                    if self.do.phim_do: raise
                    in_log(f"  [đo] LỖI {e!r}: trả phím cho não"); self.sk("do_luot_loi", loi=repr(e))
                return True
            except BaseException:
                self.do._tra(time.perf_counter())
                raise
    return vong_pro, VongDo


def __getattr__(ten):
    if ten == "VongDo": return lop_vong_do()[1]                               # tên cũ: nạp khi có người hỏi tới
    raise AttributeError(ten)


# ================= THỬ KHÔNG BẤM: game giả, --tu-thu, --kho (không nối game, không nạp não) =================
TEN_PHIM = {PHAI: "→", TRAI: "←", XUONG: "↓", LEN: "↑", SPACE: "Space"}


class GiaGame:
    """GAME GIẢ: 1 người trên bàn 15 x 13, 120 khung / giây, luật theo SO_DO: bom hiện sau Space 0,083 s, nằm 2,975 s, tia 0,76 s tầm 8, nổ lây cùng khung; Đinh hiện 0,09 s, bom lên Đinh nổ sau 0,06 s;
    Bóng điều khiển hiện 0,07 s, Space -> nổ 0,15 s; Phi tiêu bay theo hướng MẶT lúc game nhận món (0,012 s sau bấm), đích cách >= 2 ô nổ sau 0,08 + 0,042 s / ô; dính khi thân chồng tia >= 316 px2 (khiên tự động 3 s).
    Chỉ để lọc lỗi thứ tự phím / nhả phím / chọn ô: KHÔNG phải số đo. space_xit: số lần Space kích đầu bị nuốt; lay_tuoi: bom non hơn chừng này giây thì không nổ lây; dung: người không nhúc nhích (thử nhánh quá hạn)"""
    def __init__(self, x=300.0, y=260.0, toc=10, tui=None, luoi=None, space_xit=0, lay_tuoi=0.0, dung=False):
        self.t = 100.0; self.gio = 20.0; self.x, self.y = x, y; self.toc = toc; self.mat = "Down"; self.luoi = list(luoi or "0" * 195); self.tui = dict(autoshield=2, dart=3, remote=3, pin=3); self.tui.update(tui or {})
        self.o_do = ["spring", "tshield", "shield", "glue", "remote", "pin", "dart", "ginseng"]; self.giu = []; self.bom = {}; self.viec = []; self.tia = {}; self.dinh = set(); self.khien = 0.0; self.cu = [(x, y)] * 6; self.may = []
        self.phim = []; self.id = 0; self.space_xit = space_xit; self.lay_tuoi = lay_tuoi; self.dung = dung; self.so_dinh = 0; self.tieu = None; self.t_tieu = 0.0

    def o(self): return int(self.x // 40), int(self.y // 40)

    def phim_(self, ma, xuong):
        self.phim.append((round(self.t, 4), ma, xuong))
        if ma in MAT:
            if ma in self.giu: self.giu.remove(ma)
            if xuong: self.giu.append(ma); self.mat = MAT[ma]
        elif xuong and ma == SPACE:
            dk = [i for i, b in self.bom.items() if b["dk"]]
            if dk and self.space_xit > 0: self.space_xit -= 1
            elif dk: self.viec.append((self.t + 0.15, lambda: [self.no(i) for i in dk if i in self.bom]))
            else: o = self.o(); self.viec.append((self.t + TRE_HIEN, lambda: self.dat(o, False)))
        elif xuong and ma in PHIM_O.values():
            mon = self.o_do[next(k for k, q in PHIM_O.items() if q == ma) - 1]; o = self.o()
            if self.tui.get(mon, 0) < 1: return self.t
            self.tui[mon] -= 1
            if mon == "pin": self.viec.append((self.t + 0.09, lambda: self.dinh.add(o)))
            if mon == "remote": self.viec.append((self.t + 0.07, lambda: self.dat(o, True)))
            if mon == "dart": self.viec.append((self.t + 0.012, self.nem))
        return self.t

    def dat(self, o, dk):
        if any(b["o"] == o for b in self.bom.values()): return
        self.id += 1; self.bom[self.id] = dict(o=o, dk=dk, t0=self.t, t_no=None if dk else self.t + NO)
        if o in self.dinh: self.dinh.discard(o); self.bom[self.id]["t_no"] = self.t + 0.06

    def nem(self):
        c, r = self.o(); dc, dr = {"Right": (1, 0), "Left": (-1, 0), "Down": (0, 1), "Up": (0, -1)}[self.mat]
        for d in range(1, 15):
            a, b = c + dc * d, r + dr * d
            if not (0 <= a < 15 and 0 <= b < 13) or self.luoi[b * 15 + a] != "0": break
            i = next((i for i, q in self.bom.items() if q["o"] == (a, b)), None)
            if i is not None:
                self.tieu = ((c, r, a, b, int(42 * d)),); self.t_tieu = self.t + 0.1
                if d >= 2: self.bom[i]["t_no"] = min(self.bom[i]["t_no"] or 1e9, self.t + 0.068 + 0.042 * d)
                break

    def no(self, i):
        o = self.bom.pop(i)["o"]; vung = [o]
        for dc, dr in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            for d in range(1, 9):
                a, b = o[0] + dc * d, o[1] + dr * d
                if not (0 <= a < 15 and 0 <= b < 13) or self.luoi[b * 15 + a] != "0": break
                vung.append((a, b))
        for q in vung: self.tia[q] = self.t + 0.76
        for j in [j for j, q in self.bom.items() if q["o"] in vung and self.t - q["t0"] >= self.lay_tuoi]:
            if j in self.bom: self.no(j)

    def buoc(self, dt=1 / 120):
        self.t += dt; self.gio += dt
        for z in sorted((z for z in self.viec if z[0] <= self.t), key=lambda z: z[0]): self.viec.remove(z); z[1]()
        for i in [i for i, b in self.bom.items() if b["t_no"] is not None and b["t_no"] <= self.t]:
            if i in self.bom: self.no(i)
        self.tia = {o: t for o, t in self.tia.items() if t > self.t}
        if self.giu and not self.dung:
            dc, dr = {PHAI: (1, 0), TRAI: (-1, 0), XUONG: (0, 1), LEN: (0, -1)}[self.giu[-1]]; nx, ny = self.x + dc * self.toc * 33.3 * dt, self.y + dr * self.toc * 33.3 * dt; o = (int(nx // 40), int(ny // 40))
            if 0 <= o[0] < 15 and 0 <= o[1] < 13 and (o == self.o() or (self.luoi[o[1] * 15 + o[0]] == "0" and not any(b["o"] == o for b in self.bom.values()))): self.x, self.y = nx, ny
        self.cu = self.cu[1:] + [(self.x, self.y)]
        if self.t > self.khien and chong(self.x, self.y, self.tia) >= NGUONG: self.khien = self.t + 3.0; self.so_dinh += 1; self.tui["autoshield"] = max(self.tui["autoshield"] - 1, 0)

    def mau(self):
        nguoi = [dict(minh=True, ten="xHyo", x=self.x, y=self.y, x2=self.cu[0][0], y2=self.cu[0][1], toc=self.toc, suc=8, nhot=0, khien=int(self.t < self.khien), bat_tu=0, guc=0, thu=None, huong=self.mat, di=bool(self.giu))]
        nguoi += [dict(minh=False, ten=q["ten"], x=q["x"], y=q["y"], x2=q["x"], y2=q["y"], toc=5, suc=1, nhot=0, khien=0, bat_tu=0, guc=0, thu=None, huong="Down") for q in self.may]
        bay = [struct.pack("<2i", *o) + b"pin" + bytes(20) + bytes([3]) for o in sorted(self.dinh)]
        return {"t": self.t, "gio": self.gio, "man": 4, "luoi": "".join(self.luoi), "nguoi": nguoi, "bong": [(i, b["o"][0], b["o"][1], 1, 0, 2, "BombGia") for i, b in self.bom.items()], "tia": [(o[0], o[1], t - self.t, 1, 0) for o, t in self.tia.items()],
                "tui": dict(self.tui), "tho": {"bay": bay, "bong": [bytes(0x5c) + bytes([int(b["dk"]), 0, 0, 0]) for b in self.bom.values()]}, "phi_tieu": self.tieu if self.t < self.t_tieu else ()}


class PhimGia:
    """thay do_dac/phim.py Phim trong game giả: cùng giao diện xuong / len / huong / nha_het, không gửi đi đâu"""
    def __init__(self, g): self.g = g; self.giu = set()
    def xuong(self, ma): self.giu.add(ma); return self.g.phim_(ma, 1)
    def len(self, ma): self.giu.discard(ma); return self.g.phim_(ma, 0)
    def huong(self, ma):
        cu = [k for k in self.giu if k in MAT and k != ma]; t = None
        if ma is not None and ma not in self.giu: t = self.xuong(ma)
        for k in cu: x = self.len(k); t = t or x
        return t
    def nha_het(self):
        for k in list(self.giu): self.len(k)


def chay_gia(ke, giay=8.0, moi_nhip=None, suat=3, lop=None, **kw):
    """chạy kế hoạch `ke` trong game giả `giay` giây -> (game, DoLuot, [sự kiện]). moi_nhip(g, d): chọc vào giữa chừng (thả máy, chặn người...). lop: lớp DoLuot khác (so bản cũ)"""
    import types
    L = lop or DoLuot; g = GiaGame(**kw); sk = []; p = PhimGia(g)
    v = types.SimpleNamespace(kieu_minh={"BombGia"}, tam=types.SimpleNamespace(tam_cua=lambda i: types.SimpleNamespace(minh=True)), dk=types.SimpleNamespace(p=p, thu=False, khoa=False, t_space=-9.0), sk=lambda ten, **k: sk.append((round(g.t - 100, 3), ten, k)), bm=types.SimpleNamespace(ban=False), nao=types.SimpleNamespace(san=types.SimpleNamespace(khoang=[()] * 195)))
    L.ke = list(ke); L.vt = 0; L.kq = []
    if L is DoLuot: DoLuot.ten = [""] * len(ke)
    d = L(v); q = types.SimpleNamespace(muc=0, viec="farm", suat=suat); that = time.perf_counter; time.perf_counter = lambda: g.t      # đồng hồ giả: công cụ đo dùng perf_counter cho giờ nhả phím
    try:
        while g.t < 100 + giay:
            g.buoc()
            if moi_nhip: moi_nhip(g, d)
            d.nhip(g.mau(), q, g.o_do)
    finally: time.perf_counter = that
    return g, d, sk


def chuoi_phim(g, tu=0.0):
    """các lần NHẤN phím của game giả -> 'giây tên, ...' (giờ tính từ lúc mở lượt)"""
    return ", ".join(f"{t - 100 - tu:+.2f} {TEN_PHIM.get(ma) or 'ô ' + str(next(k for k, q in PHIM_O.items() if q == ma)) + ' ' + g.o_do[next(k for k, q in PHIM_O.items() if q == ma) - 1]}" for t, ma, x in g.phim if x)


def tu_thu():
    """PHÉP TỰ THỬ (không nối game): hình học, chọn ô trên bản ghi cũ, từng kiểu mới đi hết 1 lượt trong game giả, thứ tự phím, nhả hết phím ở mọi nhánh (xong / bỏ lượt / quá hạn / hết món)"""
    import glob, io, contextlib, unittest.mock
    from types import SimpleNamespace
    loi = []; n = [0]
    def kt(dk, ten):
        n[0] += 1
        if not dk: loi.append(ten); print("   SAI:", ten, flush=True)
    def sach(g, d, ten): kt(not g.giu and not d.v.dk.p.giu and d.v.dk.thu is False and not d.v.dk.do_luot and not d.nha and d.tt is None, f"{ten}: còn phím giữ {sorted(d.v.dk.p.giu)} / chưa trả quyền")
    def chay(ke, **kw):
        with contextlib.redirect_stdout(io.StringIO()): return chay_gia(ke, **kw)
    def kq_(sk, ten="do_luot"): return [k for _, t, k in sk if t == ten]
    def nhan(g): return [ma for _, ma, x in g.phim if x]
    # Chỉ thử bộ đọc lệnh. Chặn cả cửa nạp vòng chơi và hai hàm ngoại tuyến.
    with unittest.mock.patch.dict(globals(), lop_vong_do=unittest.mock.Mock(side_effect=AssertionError("nạp game")),
                                  kho=unittest.mock.Mock(), tu_thu=unittest.mock.Mock(return_value=0)):
        def thu_lenh(av):
            with contextlib.redirect_stderr(io.StringIO()) as err:
                try: ma = main(av)
                except SystemExit as e: ma = e.code
            return ma != 0 and bool(err.getvalue())
        kt(thu_lenh(["123", "--dot", "1", "--da", "--kho"]) and kho.call_count == 1,
           "--da không được nuốt --kho, vẫn báo sai cú pháp")
        thu_lenh(["123", "--lay-mau-cap", "--la", "--tu-thu"])
        kt(tu_thu.call_count == 1 and not lop_vong_do.called, "--tu-thu thắng cả cờ lạ và lấy mẫu")
        for co in ("--da", "--tu", "--lap", "--dot"):
            for duoi in ([], ["--bo-bac"]):
                kt(thu_lenh(["123", co, *duoi]), f"thiếu giá trị {co} trước {duoi}")
        for av in (["abc"], ["123", "--la"], ["123", "--do", "1"], ["123", "1", "2", "-", "de"],
                   ["123", "1", "2", "-", "thuong", "thừa"], ["123", "--dot", "1", "1", "2", "-", "thuong"],
                   ["123", "4", "1", "--dot", "1", "thuong"], ["123", "--dot", "1", "thuong"]):
            kt(thu_lenh(av), f"phải chặn {av}")
        for cap in ("rat_de", "thuong", "cuc_kho"):
            a = doc_lenh(["123", "1", "2", "-", cap + " "])
            kt(a.level == cap, f"cắt khoảng trắng cấp {cap}")
        a = doc_lenh(["123", "--dot", "1", "2", "2", "-", "rat_de ", "--da", "*.gz", "--tu", "0", "--lap", "2"])
        kt((a.level, a.dot, a.so, a.may, a.lap) == ("rat_de", "1", 2, 2, 2), "lệnh nối đợt hợp lệ")
        a = doc_lenh(["123", "4", "1", "--dot", "1", "cuc_kho", "--da", "*.gz"])
        kt((a.level, a.dot, a.so, a.may, a.da) == ("cuc_kho", "1", 4, 1, "*.gz"), "đợt Cực khó một máy, nối bản ghi tay")
        kt(doc_lenh(["123", "--dot", "2"]).level == "rat_de", "giữ mặc định Rất dễ")
    # 1. diện tích chồng: bảng A1 của pro_nen_tang.md + so với nao/nguy.py nếu nạp được
    cx, cy = 300, 260; hang = {(a, 6) for a in range(15)}; cot = {(7, b) for b in range(13)}
    for d, mong in ((0, 480), (6, 320), (7, 288), (8, 256), (12, 128), (15, 32), (17, 0)): kt(abs(chong(cx, cy + d, hang) - mong) < 1e-6, f"chồng tia ngang lệch xuống {d}: {chong(cx, cy + d, hang)} khác {mong}")
    for d, mong in ((0, 480), (10, 390), (15, 315), (17, 285), (19, 255), (24, 180)): kt(abs(chong(cx + d, cy, cot) - mong) < 1e-6, f"chồng tia dọc lệch ngang {d}: {chong(cx + d, cy, cot)} khác {mong}")
    kt(abs(chong(cx + 18.6, cy + 14.6, hang | cot) - (480 - 14.6 * 13.6)) < 1e-6, "chồng góc dưới (18,6 ; 14,6)")
    try:
        sys.path.append(os.path.join(D, "..", "nao")); import nguy
        kt(all(abs(chong(x, y, [o]) - nguy.dien_tich_chong(x, y, o)) < 1e-9 for x in (281.5, 300, 318.6) for y in (247, 260, 274.6) for o in ((7, 6), (8, 6), (7, 7), (6, 5))), "chong() khác nao/nguy.py dien_tich_chong")
    except ImportError: print("   (không nạp được nao/nguy.py: bỏ phép so công thức)")
    # 2. chọn ô: bàn trống, sát mép, bị chặn
    trong0 = lambda a, b: 0 <= a < 15 and 0 <= b < 13
    for kieu, so in (("hang", (12,)), ("cot", (17,)), ("nemn", (12,)), ("nemd", (17, 0.1)), ("dk", ()), ("dkl", (13.5, 8)), ("datl", ()), ("noi", (0.2,))):
        kh = lap_luot(kieu, so, (7, 6), trong0); kt(isinstance(kh, dict) and all(trong0(*o) for o in kh["vung"]) and (7, 6) in kh["vung"], f"lap_luot {kieu} bàn trống")
        kt(isinstance(lap_luot(kieu, so, (7, 6), lambda a, b: False), str), f"lap_luot {kieu} bị chặn hết phải trả lý do")
        kh = lap_luot(kieu, so, (14, 12), trong0); kt(isinstance(kh, str) or all(trong0(*o) for o in kh["vung"]), f"lap_luot {kieu} ở góc bàn ra ô ngoài bàn")
    kt(lap_luot("nemn", (12,), (7, 6), trong0)["N"] == (10, 6) and lap_luot("nemn", (12,), (13, 6), trong0)["N"] == (10, 6), "nemn: S cách P 3 ô, sát mép phải thì đi sang trái")
    kt(lap_luot("noi", (0.15,), (7, 6), trong0, 6) == "toc_thap" and isinstance(lap_luot("noi", (0.15,), (7, 6), trong0, 8), dict), "noi 0,15 s: tốc 6 phải từ chối, tốc 8 được")
    kt(lap_luot("nemn", (25,), (7, 6), trong0) == "so_sai" and lap_luot("noi", (), (7, 6), trong0) == "so_sai", "số sai phải từ chối")
    # 3. từng kiểu mới đi hết 1 lượt trong game giả
    g, d, sk = chay([("hang", 12.0)]); e = kq_(sk); kt(len(e) == 1 and not e[0]["dinh"] and e[0]["den_noi"] and abs(e[0]["lech"] - 12) < 2 and 60 < e[0]["chong"] < 200 and 2.9 < e[0]["tuoi_no"] < 3.05, f"hang:12 {e}"); sach(g, d, "hang:12"); kt(nhan(g)[0] == SPACE and nhan(g).count(SPACE) == 1 and XUONG in nhan(g), "hang:12 thứ tự phím")
    g, d, sk = chay([("hang", 0.0)]); e = kq_(sk); kt(len(e) == 1 and e[0]["dinh"] and e[0]["chong"] == 480, f"hang:0 (đối chứng phải dính) {e}"); sach(g, d, "hang:0")
    g, d, sk = chay([("cot", 17.0)]); e = kq_(sk); kt(len(e) == 1 and not e[0]["dinh"] and abs(e[0]["lech"] - 17) < 2 and e[0]["chong"] < NGUONG, f"cot:17 {e}"); sach(g, d, "cot:17")
    g, d, sk = chay([("cot", 10.0)]); e = kq_(sk); kt(len(e) == 1 and e[0]["dinh"], f"cot:10 (đối chứng phải dính) {e}"); sach(g, d, "cot:10")
    g, d, sk = chay([("nemn", 12.0)]); e = kq_(sk); ph = nhan(g); kt(len(e) == 1 and e[0]["trung"] and not e[0]["dinh"] and e[0]["mat_truoc"] == "Left" and e[0]["tieu"] and 0.15 < e[0]["no_sau"] < 0.3 and e[0]["o_dung"] == (10, 6), f"nemn:12 {e}"); sach(g, d, "nemn:12")
    kt(ph[0] == SPACE and ph.count(PHIM_O[7]) == 1 and ph[-1] == PHIM_O[7] and ph[ph.index(PHIM_O[7]) - 1] == TRAI and g.tui["dart"] == 2, f"nemn:12 thứ tự phím {ph}"); kt(kq_(sk, "do_luot_sau") and kq_(sk, "do_luot_sau")[0]["con"] == 2, "nemn:12 theo dõi túi")
    g, d, sk = chay([("nemd", 17.0)]); e = kq_(sk); kt(len(e) == 1 and e[0]["trung"] and not e[0]["dinh"] and e[0]["mat_truoc"] == "Up" and e[0]["o_dung"] == (7, 9), f"nemd:17 {e}"); sach(g, d, "nemd:17")
    g, d, sk = chay([("nemn", 12.0, 0.1)]); e = kq_(sk); ph = nhan(g); kt(len(e) == 1 and e[0]["trung"] and 0.1 <= e[0]["giu_that"] < 0.13 and ph[-1] == XUONG and ph[-2] == PHIM_O[7], f"nemn:12:0.1 {e} {ph}"); sach(g, d, "nemn:12:0.1")
    g, d, sk = chay([("nemn", 12.0, 0.0)]); e = kq_(sk); kt(len(e) == 1 and not e[0]["trung"] and e[0].get("hut") and nhan(g).count(PHIM_O[7]) == 1, f"nemn:12:0 (đổi hướng ngay: game giả cho hụt) {e}"); sach(g, d, "nemn:12:0")
    g, d, sk = chay([("dk",)]); e = kq_(sk); ph = nhan(g); kt(len(e) == 1 and not e[0]["dinh"] and e[0]["lan_space"] == 1 and 0.13 < e[0]["no_sau"] < 0.18 and e[0]["o_bom"] == (7, 6) and e[0]["chong"] == 0 and 0.05 < e[0]["hien"] < 0.1, f"dk {e}"); sach(g, d, "dk")
    kt(ph[0] == PHIM_O[5] and ph[-1] == SPACE and ph.count(SPACE) == 1 and not g.bom, f"dk thứ tự phím {ph}")
    g, d, sk = chay([("dk",)], space_xit=1); e = kq_(sk); kt(len(e) == 1 and e[0]["lan_space"] == 2 and e[0]["no_sau"] > 0.4 and 0.13 < e[0]["no_sau_cuoi"] < 0.18, f"dk, Space đầu không kích {e}"); sach(g, d, "dk space_xit")
    def di_xa(g, d):                                                         # thay não: lượt bỏ rồi thì đi ra xa quả Bóng điều khiển còn nằm
        if d.tt is None and g.bom and g.t > 101.5: g.x, g.y = 500.0, 420.0; g.space_xit = 0
    g, d, sk = chay([("dk",)], space_xit=3, moi_nhip=di_xa); kt(not g.bom, "dk không nổ: sau khi ra xa phải kích bỏ được quả còn nằm")
    g, d, sk = chay([("dk",)], space_xit=9); kt(not kq_(sk, "do_luot_don_dk"), "dk không nổ, còn đứng gần (ô chéo): KHÔNG được tự kích bỏ")
    g, d, sk = chay([("dk",)], space_xit=3, moi_nhip=di_xa); kt(kq_(sk, "do_luot_bo")[0]["vi"] == "khong_no" and nhan(g).count(SPACE) >= 3 and kq_(sk, "do_luot_don_dk"), f"dk không bao giờ nổ: phải bỏ lượt rồi dọn {kq_(sk, 'do_luot_bo')}"); sach(g, d, "dk không nổ")
    g, d, sk = chay([("dkl", 13.5, 8.0)]); e = kq_(sk); ph = nhan(g); kt(len(e) == 1 and not e[0]["dinh"] and e[0]["o_bom"] == (7, 6) and e[0]["chong"] < BIEN and e[0]["hien_no"] is not None and e[0]["hien_no"] < 0.25 and 8 <= abs(e[0]["bam"][0]) <= 15.5, f"dkl {e}"); sach(g, d, "dkl")
    kt(ph.index(PHIM_O[5]) < ph.index(SPACE) and ph.count(SPACE) == 1 and not g.bom, f"dkl thứ tự phím {ph}")
    g, d, sk = chay([("datl", 13.5, 8.0)], giay=3.0); e = kq_(sk); kt(len(e) == 1 and e[0]["lech_o"] == (0, 0) and e[0]["kieu"] == "datl", f"datl {e}"); sach(g, d, "datl")
    g, d, sk = chay([("noi", 0.2)]); e = kq_(sk); ph = nhan(g); kt(len(e) == 1 and e[0]["cung"] and not e[0]["dinh"] and 0.17 < e[0]["hien_truoc"] < 0.23 and e[0]["chong"] < BIEN, f"noi:0.2 {e}"); sach(g, d, "noi:0.2"); kt(ph.count(SPACE) == 2 and ph[-1] == XUONG, f"noi thứ tự phím {ph}")
    g, d, sk = chay([("noi", 0.15)]); e = kq_(sk); kt(len(e) == 1 and e[0]["cung"] and not e[0]["dinh"] and 0.12 < e[0]["hien_truoc"] < 0.18, f"noi:0.15 {e}"); sach(g, d, "noi:0.15")
    g, d, sk = chay([("noi", 0.2)], lay_tuoi=0.3, giay=12.0); e = kq_(sk); s2 = kq_(sk, "do_luot_sau"); kt(len(e) >= 1 and not e[0]["cung"] and e[0]["q_con"] and s2 and s2[0]["viec"] == "qua_noi" and 2.6 < s2[0]["no_rieng_sau"] < 2.9, f"noi, quả hai KHÔNG nổ cùng {e[:1]} {s2}"); sach(g, d, "noi không lây")
    # 4. nhánh bỏ lượt / quá hạn / hết món: phím phải nhả hết, quyền trả cho não
    def tha_may(g, d):
        if d.tt and d.tt["i"] >= 3 and not g.may: g.may.append(dict(ten="may_gia", x=g.x + 20, y=g.y))
    g, d, sk = chay([("nemn", 12.0)], moi_nhip=tha_may, giay=2.0); b = kq_(sk, "do_luot_bo"); kt(b and b[0]["vi"] == "may_toi_gan" and PHIM_O[7] not in nhan(g), f"máy tới gần giữa lượt: phải bỏ, chưa ném {b}"); sach(g, d, "bỏ lượt vì máy")
    def bom_la(g, d):
        if d.tt and d.tt["i"] >= 4 and len(g.bom) == 1: g.dat((3, 6), False)
    g, d, sk = chay([("noi", 0.2)], moi_nhip=bom_la, giay=2.0); b = kq_(sk, "do_luot_bo"); kt(b and b[0]["vi"] == "co_bom_la", f"bom lạ cùng hàng giữa lượt: phải bỏ {b}"); sach(g, d, "bỏ lượt vì bom lạ")
    # P (7,6), S (7,9), cột lệch 8. Thử riêng cả hai vị trí thân.
    for vi, o in (("xa", (0,0)), ("hàng S", (0,9)), ("cột P", (7,0)),
                  ("chéo", (6,5)), ("chéo báo về", (5,5)), ("lịch", (0,0)), ("lăn", (0,0))):
        def chen_bom(g, d):
            if not d.tt: return
            if not hasattr(g, "luc_la"):
                g.luc_la = g.t
                g.dat(o, False)
                if vi == "chéo báo về": g.cu[0] = (260.,260.)
                if vi == "lịch": d.v.nao.san.khoang[7*15+7] = [(g.t+.4, g.t+1)]
            elif vi == "lăn" and g.t - g.luc_la > .05:
                g.bom[1]["o"] = (0,8)
        g, d, sk = chay([("cot",17)], giay=5.2 if vi == "xa" else .5, moi_nhip=chen_bom)
        if vi == "xa":
            kt(len(kq_(sk)) == 1 and kq_(sk)[0]["bom_la_bo_qua"] == 1 and not g.so_dinh,
               "bom xa khác hàng cột chỉ đếm một lần, cot xong")
        else:
            bo = kq_(sk, "do_luot_bo")
            kt(bo and bo[0]["vi"] == "co_bom_la" and SPACE not in nhan(g), f"chặn bom lạ {vi}")
        sach(g, d, "bom lạ " + vi)

    def xa_khi_can(g, d):
        if d.tt and d.tt["can_lan"] and not g.bom: g.dat((0,0), False)
    for ke in ("cot:17", "dat:13:12", "datl:13.5:8"):
        g, d, sk = chay(doc_ke(ke), y=246.2, giay=5.8 if ke.startswith("cot") else 2.8, moi_nhip=xa_khi_can)
        e = kq_(sk)
        kt(e and e[0]["bom_la_bo_qua"] == 1 and e[0].get("o_bom", (7,6)) == (7,6),
           f"{ke} không bỏ khi đang căn và không nhận bom xa làm bom đo")
        sach(g, d, ke + " có nhiễu xa")

    def lich_co_nguon(g, d):
        if not d.tt or not d.tt.get("id_goc") or hasattr(g, "da_chen"): return
        g.da_chen = True
        g.dat((0,0), False)
        nguon = g.id if la else d.tt["id_goc"]
        lich = SimpleNamespace(khoang=lambda o: [SimpleNamespace(nguon=nguon, muon=g.t+.5)] if o == (7,9) else [])
        d.v.nao.cua = SimpleNamespace(lich=lich)
    for la in (False, True):
        g, d, sk = chay([("cot",17)], giay=1 if la else 5.2, moi_nhip=lich_co_nguon)
        kt(kq_(sk, "do_luot_bo") if la else kq_(sk), f"phân biệt nguồn lịch, bom lạ={la}")
        sach(g, d, "lịch có nguồn")

    # 060913, giây 92,72. S (7,7), đứng lệch sang ô (8,7) khi chờ nổ.
    def cot_061049(g, d):
        if d.tt and d.tt["ds"][d.tt["i"]][0] == "cho_no" and g.gio >= 23.068 and not hasattr(g, "da_chen"):
            g.da_chen = True
            g.x, g.y = 322.4, 301.
            g.cu = [(g.x,g.y)] * 6
            g.dat((8,12), False)
    g, d, sk = chay([("cot",24)], x=300., y=420., giay=3.5, moi_nhip=cot_061049)
    bo = kq_(sk, "do_luot_bo")
    kt(bo and bo[0]["vi"] == "co_bom_la" and bo[0]["bom"] == [(8,12)] and
       kq_(sk, "do_luot_mo")[0]["N"] == (7,7), "060913 cot:24 vẫn chặn đúng cột lệch 8")
    sach(g, d, "060913 cot:24")
    tay = os.path.join(D, "ban_ghi", "20261221_060913_luot.jsonl.gz")
    if os.path.isfile(tay):
        kt(da_xong(tay) == {("cot",17.):1}, "--da nhận đúng lượt xong từ kế hoạch tay Cực khó")
    def dung_lai(g, d):
        if d.tt and d.tt["i"] >= 3: g.dung = True
    g, d, sk = chay([("hang", 12.0)], moi_nhip=dung_lai, giay=3.0); b = kq_(sk, "do_luot_bo"); kt(b and b[0]["vi"] == "khong_toi_duoc", f"không tới được chỗ đứng: phải bỏ {b}"); sach(g, d, "quá hạn 1 bước")
    def han_ngan(g, d):
        if d.tt and d.tt["i"] == 0 and d.tt["han"] > g.t + 1: d.tt["han"] = g.t + 0.2; g.dung = True
    g, d, sk = chay([("cot", 17.0)], moi_nhip=han_ngan, giay=2.0); b = kq_(sk, "do_luot_bo"); kt(b and b[0]["vi"] == "qua_han", f"quá hạn cả lượt: phải bỏ {b}"); sach(g, d, "quá hạn cả lượt")
    g, d, sk = chay([("nemn", 12.0), ("hang", 12.0)], tui={"dart": 0}); e = kq_(sk); kt(len(e) == 1 and e[0]["kieu"] == "hang" and kq_(sk, "do_luot_het_mon") and PHIM_O[7] not in nhan(g) and d.ke[1][0] == "nemn", f"hết Phi tiêu: bỏ nemn, làm hang {e}"); sach(g, d, "hết món")
    g, d, sk = chay([("dk",)], tui={"autoshield": 0}); kt(not nhan(g) and not kq_(sk, "do_luot_mo"), "hết Khiên tự động: không được mở lượt nào")
    def nao_gia(g, d):                                                       # thay não: lúc không trong lượt thì về giữa ô (lượt mới chỉ mở khi đứng ngay làn)
        if d.tt is None: g.x, g.y = g.o()[0] * 40 + 20.0, g.o()[1] * 40 + 20.0
    g, d, sk = chay([("hang", 12.0), ("cot", 17.0), ("dkl",), ("noi", 0.25)], giay=30.0, moi_nhip=nao_gia); e = kq_(sk); kt([z["kieu"] for z in e] == ["hang", "cot", "dkl", "noi"] and g.so_dinh == 0, f"4 lượt liền: {[z['kieu'] for z in e]}, dính {g.so_dinh}"); sach(g, d, "4 lượt liền")
    # An toàn: nhìn ngay sau nhịp trả quyền, không cho nhịp sau chữa kẹt phím.
    def sat_phim(g, d):
        if d.v.dk.p.giu and not g.may: g.may.append(dict(ten="may", x=g.x, y=g.y))
    g, d, sk = chay([("hang", 8)], giay=.18, moi_nhip=sat_phim)
    kt(SPACE in nhan(g) and kq_(sk, "do_luot_bo") and not d.nha, "bỏ ngay sau Space")
    sach(g, d, "nhả Space trước khi trả quyền")
    g, d, sk = chay([("dk",)], giay=.18, moi_nhip=sat_phim)
    kt(PHIM_O[5] in nhan(g) and not d.nha, "bỏ ngay sau phím món")
    sach(g, d, "nhả món trước khi trả quyền")
    g, d, _ = chay([("hang", 8)], giay=.1)
    def loi_ghi(ma):
        PhimGia.xuong(d.v.dk.p, ma)
        raise OSError("ghi sau lệnh xuống")
    d.v.dk.p.xuong = loi_ghi
    with unittest.mock.patch.object(time, "perf_counter", lambda: g.t):
        try:
            for _ in range(20): g.buoc(); d.nhip(g.mau(), None, g.o_do)
        except OSError: pass
    kt(SPACE in nhan(g) and not d.nha, "tái hiện lỗi ghi")
    sach(g, d, "lỗi ghi sau Space xuống")
    for mat in ("nguoi", "xong", "luoi"):
        g, d, _ = chay([("hang", 8)], giay=.35)
        kt(PHAI in g.giu, "đang giữ phải trước khi mất mẫu")
        g.buoc(9.5)
        d.nhip({**g.mau(), mat: True if mat == "xong" else None}, None, g.o_do)
        sach(g, d, "mất mẫu hoặc hết trận " + mat)
    def thu_nguoi(g, d):
        d.v.t_thu = 100.; d.v.dk.thu = True
    g, d, sk = chay([("hang", 8)], giay=.39, moi_nhip=thu_nguoi)
    kt(not nhan(g) and not kq_(sk, "do_luot_mo"), "không đo trong lúc thử phím người")
    def mat_khien(g, d):
        if g.t < 100.1: g.may = [dict(ten="may", x=g.x, y=g.y)]
        else:
            g.may = []
            if con is None: g.tui.pop("autoshield", None)
            else: g.tui["autoshield"] = con
    for con in (0, None):
        g, d, sk = chay([("hang", 8)], giay=.4, moi_nhip=mat_khien)
        kt(not kq_(sk, "do_luot_mo"), f"khiên từ 2 về {con}")
    # BoGhi có thể vẫn trả đúng dict cũ sau lần đọc lỗi.
    g, d, _ = chay([("hang", 8)], giay=0)
    q = SimpleNamespace(muc=0, viec="farm", suat=3)
    with contextlib.redirect_stdout(io.StringIO()), unittest.mock.patch.object(time, "perf_counter", lambda: g.t):
        s = g.mau()
        d.nhip(s, None, g.o_do)
        d.nhip(s, q, g.o_do)
        kt(d.tt is None, "không dùng lại túi cũ còn khiên")
        d.nhip(g.mau(), q, g.o_do)
        kt(d.tt is not None, "túi mới vẫn đủ khiên")
        d._tra(g.t)
    # Thử người chen vào và cổng dừng ngay khi phím đang giữ.
    for ly in ("thử người", "TERM"):
        g, d, _ = chay([("hang", 8)], giay=.35)
        if ly == "thử người":
            d.v.dk.thu_nguoi = True
            d.nhip(g.mau(), q, g.o_do)
            kt(d.v.dk.thu and d.v.dk.thu_nguoi, "trả quyền đo không xoá phép thử người")
        else:
            def dung_gia():
                raise SystemExit(143)
            with unittest.mock.patch.object(d, "_nhip_phim", dung_gia):
                try: d.nhip(g.mau(), q, g.o_do)
                except SystemExit as e: kt(e.code == 143, "truyền mã TERM")
                else: kt(False, "không nuốt TERM")
        kt(not d.v.dk.do_luot and not d.v.dk.p.giu and not g.giu and d.tt is None, ly + " giữa lượt")
    def doi_bom(g, d):
        if not g.bom: g.dat((3, 2), False); d.sot[3, 2] = g.t
    g, d, _ = chay([], giay=.3, moi_nhip=doi_bom)
    kt(not nhan(g) and len(g.bom) == 1, "ô nhớ đã thành bom thường")
    for ly in ("não giữ", "vừa Space", "lao vào tia", "đổi ID", "mất cờ"):
        def don_gia(g, d):
            if d.tt or not d.sot: return
            dk = d.v.dk
            g.x, g.y = 360., 320.
            if ly == "não giữ": dk.p.giu.add(TRAI)
            if ly == "vừa Space": dk.t_space = g.t - 1/120
            if ly == "lao vào tia": g.mat = "Left"; g.giu = [TRAI]; g.cu = [(360., 320.)] * 6
            if ly == "đổi ID" and 1 in g.bom: g.bom[2] = g.bom.pop(1)
            if ly == "mất cờ" and g.bom: next(iter(g.bom.values()))["dk"] = False
        g, d, sk = chay([("dk",)], giay=2.6, space_xit=3, moi_nhip=don_gia)
        kt(d.t_xong > 100 and nhan(g).count(SPACE) == 3 and not kq_(sk, "do_luot_don_dk"), "dọn khi " + ly)
    def khong_ro_chu(g, d):
        d.v.tam.tam_cua = lambda i: None
    g, d, _ = chay([("dk",)], giay=1., moi_nhip=khong_ro_chu)
    kt(SPACE not in nhan(g), "đúng cờ nhưng chưa rõ chủ bóng")
    def mat_co(g, d):
        if g.bom: next(iter(g.bom.values()))["dk"] = False
    g, d, _ = chay([("dk",)], giay=1., moi_nhip=mat_co)
    kt(SPACE not in nhan(g), "không lấy bom mới thiếu cờ làm Bóng điều khiển")
    g, d, sk = chay([("dkl", 13.5, 5)])
    e = kq_(sk)[0]
    kt(e["chong_kich"] < BIEN and e["cho_kich"] > 0, "dkl 13,5:5 chờ cả vị trí báo về")
    for ly in ("bom", "trễ", "nổ sớm", "máy", "tia", "bẫy"):
        def sat_gio(g, d):
            tt = d.tt
            if not tt or not tt.get("chot") or tt.get("ra2") or getattr(g, "da_thu", False): return
            con = tt["t_hien"] + NO - g.t
            if con > .24: return
            g.da_thu = True
            if ly == "bom": g.dat((9, 6), False)
            if ly == "trễ": g.buoc(con - .08)
            if ly == "nổ sớm": g.no(1)
            if ly == "máy": g.may = [dict(ten="may", x=380., y=260.)]
            if ly == "tia": g.tia[9, 6] = g.t + .4
            if ly == "bẫy": g.dinh.add((9, 6))
            g.rut = len(g.phim)
        g, d, sk = chay([("noi", .15)], giay=4.8, moi_nhip=sat_gio)
        kt(getattr(g, "da_thu", False) and nhan(g).count(SPACE) == 1 and
           any(x and ma == XUONG for _, ma, x in g.phim[g.rut:]), "noi bỏ thả và rút khi " + ly)
    # Đồng hồ lấy mẫu còn 250 ms, nhịp xử lý đã trễ thêm 170 ms.
    g, d, _ = chay([("noi", .15)], giay=2.93)
    with unittest.mock.patch.object(time, "perf_counter", lambda: g.t):
        han = d.tt["t_hien"] + NO
        g.buoc(han - g.t - .25)
        s = g.mau()
        g.buoc(.17)
        d.nhip(s, q, g.o_do)
        kt(nhan(g).count(SPACE) == 1 and g.giu == [XUONG], "noi còn 80 ms khi xử lý mẫu cũ phải rút ngay")
        d._tra(g.t)
        sach(g, d, "rút khi xử lý muộn")
    # Ô thứ ba bị chặn đúng một khung sau Space thứ hai.
    for moc, vat in ((.25, "bom"), (.15, "bom"), (.25, "máy"), (.25, "tường"), (.25, "kín")):
        def chan_sau_space(g, d):
            if not d.tt or not d.tt.get("ra2") or hasattr(g, "luc_chan"): return
            g.luc_chan = g.t
            if vat == "bom": g.dat((9,6), False)
            if vat == "máy": g.may.append(dict(ten="may", x=380., y=260.))
            if vat in ("tường", "kín"): g.luoi[6*15+9] = "1"
            if vat == "kín": g.luoi[7*15+8] = g.luoi[5*15+8] = "1"
        tra = vat == "kín" or moc == .15
        g, d, sk = chay([("noi", moc)], giay=4.7, moi_nhip=chan_sau_space)
        t2 = [t for t, ma, x in g.phim if ma == SPACE and x][-1]
        kt(nhan(g).count(SPACE) == 2 and abs(g.luc_chan - t2 - 1/120) < .0001, "chặn sau 8,3 ms")
        if tra:
            kt(abs(d.t_xong - g.luc_chan) < .0001 and not kq_(sk), f"noi {moc} {vat} trả ngay cho não")
        else:
            ket = kq_(sk, "do_luot_bo") if vat == "bom" else kq_(sk)
            kt(any(ma == XUONG and x and abs(t-g.luc_chan) < .0001 for t,ma,x in g.phim)
               and not g.so_dinh and ket and (vat != "bom" or (ket[0]["vi"] == "co_bom_la" and not kq_(sk))),
               f"noi {moc} {vat} phải đổi đường ngay và thoát tia, bỏ phép đo nếu có bom chạm")
        sach(g, d, f"noi {moc} {vat} sau Space hai")
    # Còn giữ quyền sau khi thoát tia hoặc bỏ quả hai. Chọc đúng nhịp 120 Hz.
    for moc, vat in ((.30, "bom"), (.30, "tia"), (.25, "bom"), (.25, "tia")):
        def chan_muon(g, d):
            tt = d.tt
            if not tt or hasattr(g, "luc_chan"): return
            if moc == .30:
                if "t_mon" not in tt or round((g.t - tt["t_mon"]) * 120) != 30: return
                g.dung_nhanh = tt.get("thoat_tia") and g.o() == (9, 7)
            else:
                nhip = round((g.t - tt["t0"]) * 120)
                if nhip == 321: g.dat((8, 7), False)  # 2,675 s
                if nhip != 322: return
                g.dung_nhanh = tt.get("khong_tha") and g.giu == [PHAI]
            g.luc_chan = g.t
            if vat == "bom": g.dat((9, 6), False)
            else: g.tia[9, 7 if moc == .30 else 6] = g.t + .4
        g, d, sk = chay([("noi", moc)], giay=3.35, moi_nhip=chan_muon)
        ten = f"noi {moc} {vat} muộn"
        kt(getattr(g, "dung_nhanh", False) and nhan(g).count(SPACE) == (2 if moc == .30 else 1),
           ten + " phải tới đúng nhánh")
        kt(d.t_xong == getattr(g, "luc_chan", None) and kq_(sk, "do_luot_bo"), ten + " trả ngay cùng nhịp")
        sach(g, d, ten)

    # Nếu còn giờ và lối đã kiểm thì đổi hướng, kể cả khi trước đó đã đứng yên.
    for moc, dich in ((.40, (10, 7)), (.25, (9, 5))):
        def con_loi(g, d):
            tt = d.tt
            if not tt or hasattr(g, "luc_chan"): return
            if moc == .40:
                if not tt.get("thoat_tia") or round((g.t - tt["t_mon"]) * 120) != 30: return
                g.dat((9, 6), False)
            else:
                if round((g.t - tt["t0"]) * 120) != 321: return
                g.dat((8, 7), False)
            g.luc_chan = g.t
        g, d, sk = chay([("noi", moc)], giay=4.8, moi_nhip=con_loi)
        bo = kq_(sk, "do_luot_bo")
        kt(hasattr(g, "luc_chan") and g.o() == dich and not g.so_dinh and not kq_(sk)
           and bo and bo[0]["vi"] == "co_bom_la" and d.vt == 0,
           f"noi {moc} còn lối tới {dich} thì rút tiếp, thực tế {g.o()}")
        sach(g, d, f"noi {moc} đổi lối muộn")
    # 5. kiểu CŨ vẫn chạy trong game giả (so từng phím với bản cũ: xem tai_lieu/ban_giao/hlm36.md mục "Đo nửa ô gói A")
    for ke in ([("luot", 13.5)], [("goc", 18.6, 14.6)], [("dat", 13.0, 14.0)], [("gocdinh", 18.6, 14.6)]):
        g, d, sk = chay(ke, giay=5.0); e = kq_(sk); kt(len(e) >= 1 and e[0]["kieu"] == ke[0][0] and "phep" not in e[0], f"kiểu cũ {ke}: {len(e)} kết quả"); kt(not d.v.dk.p.giu - {SPACE} and d.v.dk.thu is False, f"kiểu cũ {ke} còn phím giữ")
    for ke in ([("dai", 20.0)], [("bang", 8.0)], [("dinh", 18.0)]):          # 3 kiểu đứng TRONG tia (chắc dính): game giả báo dính cùng mẫu với tia nên bản cũ ghi "dinh_truoc_khi_no"; chỉ kiểm mở được lượt + nhả phím
        g, d, sk = chay(ke, giay=3.6); b = kq_(sk, "do_luot_bo"); kt(kq_(sk, "do_luot_mo") and g.so_dinh >= 1 and b and b[0]["vi"] == "dinh_truoc_khi_no", f"kiểu cũ {ke} (đối chứng): {b}"); kt(not d.v.dk.p.giu - {SPACE} and d.v.dk.thu is False, f"kiểu cũ {ke} còn phím giữ")
    # 6. kế hoạch json: mọi lượt đọc được, lập được trên bàn trống
    kh = json.load(open(F_KE, encoding="utf-8"))
    dot1 = [k for _, k in kh["dot"]["1"]["luot"]]
    kt(dot1[-2:] == ["cot:15"]*2 and not set(dot1) & {"hang:0","cot:10","bang:8","dai:20"}, "đợt 1 bỏ đối chứng")
    dot2 = kh["dot"]["2"]
    kt(not {"nemn:0","nemd:10","nemd:0"} & {k for _, k in dot2["luot"]}
       and sum(p == "N6" for p, _ in dot2["luot"]) == 11 and dot2["tran"] == 4, "đợt 2 bỏ đối chứng")
    for ke in ("dk,dkl:13.5:8", "hang:12,noi:0.15"):
        with contextlib.redirect_stdout(io.StringIO()) as log:
            dung = not cho_ke_tay(doc_ke(ke), False)
            cho = cho_ke_tay(doc_ke(ke), True)
        kt(dung and cho and log.getvalue().count("CẢNH BÁO") == 2, f"kế hoạch tay {ke} cần --bo-bac")
    kt(cho_ke_tay(doc_ke("dk,noi:0.20"), False), "noi đúng 0,20 không cần bỏ bậc")
    with unittest.mock.patch.object(DoLuot, "can_dat", dieu_kien_dot(kh["dot"]["3"])), unittest.mock.patch.object(DoLuot, "dat", set()):
        for k in ("dkl:13.5:8", "noi:0.15"):
            g, d, sk = chay(doc_ke(k), giay=.5)
            kt(not kq_(sk, "do_luot_mo"), f"{k}: thiếu bậc trước")
        g, d, sk = chay(doc_ke("dk,dkl:13.5:8"), giay=6, moi_nhip=nao_gia)
        kt([e["kieu"] for e in kq_(sk)] == ["dk", "dkl"], "dk đạt mở dkl")
        kt(not d._du_bac(("dkl", 13.5, 5)), "chưa đủ mức để mở dkl 5")
        g, d, sk = chay(doc_ke("noi:0.30,noi:0.25,noi:0.20,noi:0.15"), giay=26, moi_nhip=nao_gia)
        kt(len(kq_(sk)) == 4 and all(dat_bac(e) for e in kq_(sk)), "noi đạt đủ ba mức mới mở 0,15")
        kt(not dat_bac(dict(kq_(sk)[0], dinh={"nhot": 1})), "dính không tính đạt")
    for ten, dot in kh["dot"].items(): kt(len(dot["luot"]) > 0 and all(len(z) == 2 for z in dot["luot"]) and not kiem_ke([doc_ke(a)[0] for _, a in dot["luot"]]), f"kế hoạch đợt {ten}: {kiem_ke([doc_ke(a)[0] for _, a in dot['luot']])}")
    kt(kiem_ke(doc_ke("goc:18")) and kiem_ke(doc_ke("nemn:25")) and kiem_ke(doc_ke("abc:1")) and not kiem_ke(KE), "kiem_ke phải bắt kế hoạch sai (thiếu số, số ngoài khoảng, kiểu lạ) và cho qua kế hoạch mặc định cũ")
    for toc in (6, 8, 10):                                                   # mọi kiểu mới ở 3 tốc, đứng lệch tâm lúc mở: phải xong, KHÔNG dính, nhả hết phím
        for ke in ("hang:12", "cot:17", "nemn:12", "nemd:17", "nemn:8:0.05", "dk", "dkl:13.5:8", "datl:13.5:11", "noi:0.25", "noi:0.15"):
            if toc < 8 and ke == "noi:0.15": continue
            g, d, sk = chay(doc_ke(ke), toc=toc, x=303.0, y=260.6, giay=7.0 if ke[0] != "d" or ke[:3] == "dk:" else 2.5); e = kq_(sk)
            kt(len(e) >= 1 and not e[0]["dinh"] and e[0].get("den_noi") is not False and (ke[:3] != "nem" or e[0]["trung"]) and (ke[:3] != "noi" or e[0]["cung"]), f"tốc {toc} {ke}: {e[:1]} {kq_(sk, 'do_luot_bo')[:1]}"); sach(g, d, f"tốc {toc} {ke}")
    def da_bom(g, d):                                                        # quả đích bị đá sang ô khác sau khi đã ném: không được ghi là "nổ"
        if d.tt and d.tt.get("chot") and g.bom:
            b = next(iter(g.bom.values())); b["o"] = (7, 1); b["t_no"] = g.t + 5
    g, d, sk = chay([("nemn", 12.0)], moi_nhip=da_bom, giay=2.0); b = kq_(sk, "do_luot_bo"); kt(b and b[0]["vi"] == "bom_bi_day" and not kq_(sk), f"quả đích bị đá đi: phải bỏ lượt, không ghi kết quả {b}"); sach(g, d, "bom bị đá")
    def het_tran(g, d):
        if d.tt and d.tt["i"] >= 3: g.gio = 177.0
    g, d, sk = chay([("noi", 0.2)], moi_nhip=het_tran, giay=2.0); b = kq_(sk, "do_luot_bo"); kt(b and b[0]["vi"] == "het_tran", f"hết trận giữa lượt: phải bỏ {b}"); sach(g, d, "hết trận")
    dx = da_xong(os.path.join(D, "ban_ghi", "20261219_22*_luot.jsonl.gz")); kt(sum(dx.values()) == 9 and all(k[0] == "luot" for k in dx), f"da_xong trên 4 bản ghi 22 giờ ngày 19/12 phải ra 9 lượt luot: {dx}")
    # 054445: cột 10 trống về phía trên, thùng bên trái, não giữ trái mà đứng im.
    luoi = list("0" * 195)
    for a, b in ((9, 6), (9, 7), (10, 8), (10, 9)): luoi[15*b+a] = "2"
    tu_the = dict(x=420., y=246.2, toc=10, luoi=luoi)
    def giu_trai(g, d):
        if not hasattr(g, "toa_do_bam"):
            g.toa_do_bam = []
            phim, mau = g.phim_, g.mau
            def bam(ma, xuong):
                if ma == SPACE and xuong: g.toa_do_bam.append((g.x, g.y, *g.cu[0], d.giu))
                return phim(ma, xuong)
            def doc_thua():
                s = mau()
                if not hasattr(g, "t_doc") or g.t - g.t_doc > .30:
                    g.t_doc, g.tui_doc = g.t, s["tui"]
                s["tui"] = g.tui_doc
                return s
            g.phim_, g.mau = bam, doc_thua
            d.v.dk.p.huong(TRAI)
        g.dung = not d.so_mo
    g, d, sk = chay([("cot", 17)], giay=20, moi_nhip=giu_trai, **tu_the)
    mo = [t for t, ten, e in sk if ten == "do_luot_mo" and e["can_lan"]]
    kt(len(mo) == 1 and CHO_CAN_LAN <= mo[0] <= 2 and kq_(sk) and not g.so_dinh,
       f"054445 mở cot sau 1–2 s và xong an toàn, mở ở {mo}")
    kt(len(g.toa_do_bam) == 1 and nhan(g).index(XUONG) < nhan(g).index(SPACE)
       and all(abs(x-420) <= 1 and abs(y-260) <= 1 and abs(u-420) <= 1 and abs(v-260) <= 1
               and h is None for x,y,u,v,h in g.toa_do_bam), f"054445 chỉ Space sau căn làn: {g.toa_do_bam}")
    kt("mở 1 / xong 1 / bỏ 0" in d.tom_tat() and "chua_ngay_lan" in d.tom_tat(), "tổng kết trận đã căn làn")
    sach(g, d, "054445")
    for ke in ("dat:13:12", "datl:13.5:8"):
        g, d, sk = chay(doc_ke(ke), giay=2.8, **tu_the)
        kt(kq_(sk) and kq_(sk, "do_luot_mo")[0]["can_lan"], f"{ke} căn làn rồi đo")
        sach(g, d, ke + " sau căn")
    for vat in ("bom", "máy", "tia", "dính", "quá hạn", "mất khiên"):
        def chen_luc_can(g, d):
            if not d.tt or not d.tt.get("can_lan") or d.giu != XUONG or hasattr(g, "t_chen"): return
            g.t_chen = g.t
            if vat == "bom": g.dat((10, 6), False)
            if vat == "máy": g.may.append(dict(ten="máy", x=420., y=300.))
            if vat == "tia": g.tia[10, 5] = g.t + .1
            if vat == "dính": g.khien = g.t + 1
            if vat == "quá hạn": d.tt["han"] = g.t
            if vat == "mất khiên": g.tui["autoshield"] = 0
        g, d, sk = chay([("cot", 17)], giay=1.8, moi_nhip=chen_luc_can, **tu_the)
        kt(getattr(g, "t_chen", None) == d.t_xong and SPACE not in nhan(g) and kq_(sk, "do_luot_bo")
           and "mở 1 / xong 0 / bỏ 1" in d.tom_tat(), f"đang căn gặp {vat} trả ngay")
        sach(g, d, "đang căn gặp " + vat)
    def may_thoang_qua(g, d):
        g.may = [dict(ten="máy", x=420., y=300.)] if 100.7 < g.t < 100.8 else []
        giu_trai(g, d)
    g, d, sk = chay([("cot", 17)], giay=1.7, moi_nhip=may_thoang_qua, **tu_the)
    kt(not d.so_mo, "máy chen giữa hai lần đọc túi phải đợi lệch làn lại từ đầu")
    # Hai lối dọc đều cụt. Không nhảy sang cot khác, giữ hàng cũ và tên N1.
    cut = list("0"*195)
    for b in (4, 8): cut[b*15+7] = "1"
    def gan_ten(g, d):
        if not hasattr(g, "ten_cu"):
            g.ten_cu = True
            d.ten[:] = ["N1", "N1", "N3"]
            d.hong[0] = 1
    ke_cut = doc_ke("cot:17,cot:24,dat:13:12")
    g, d, sk = chay(ke_cut, luoi=cut, giay=CHO_DIA_HINH+1.2, moi_nhip=gan_ten)
    mo = [(t,e["kieu"],e.get("phep")) for t,k,e in sk if k == "do_luot_mo"]
    kt(len(mo) == 1 and CHO_DIA_HINH <= mo[0][0] < CHO_DIA_HINH+.05 and mo[0][1:] == ("dat","N3"),
       f"kẹt đường dọc mới chuyển sang dat: {mo}")
    kt(d.ke[d.vt:] == ke_cut[:2] and d.ten[d.vt:] == ["N1","N1"] and d.hong.get(1) == 1, "giữ cả hai cot và số lần hỏng")
    sach(g, d, "đổi lượt theo địa hình")
    g, d, sk = chay(doc_ke("cot:17,dat:13:12,datl:13.5:8"), luoi=cut, y=264., giay=CHO_DIA_HINH+1.2)
    kt([e["kieu"] for e in kq_(sk, "do_luot_mo")] == ["datl"], "ưu tiên datl ngay làn trước dat phải căn")
    sach(g, d, "đổi sang lượt ngay làn")
    with unittest.mock.patch.object(DoLuot, "can_dat", dieu_kien_dot(kh["dot"]["3"])), unittest.mock.patch.object(DoLuot, "dat", set()):
        g, d, sk = chay(doc_ke("cot:17,dkl:13.5:8,noi:0.15,dk"), luoi=cut, giay=CHO_DIA_HINH+2.8)
        kt([e["kieu"] for e in kq_(sk, "do_luot_mo")] == ["dk"], "đổi địa hình không bỏ bậc dkl / noi")
        sach(g, d, "đổi lượt giữ bậc")
    g, d, sk = chay(ke_cut, luoi=cut, giay=CHO_DIA_HINH+1., tui={"autoshield": 0})
    kt(not d.so_mo and d.ke == ke_cut, "hết khiên không đổi hàng và không nhận quyền")
    g, d, sk = chay(ke_cut, luoi=cut, giay=CHO_DIA_HINH+1., moi_nhip=lambda g,d: g.dinh.update({(6, 7), (8, 7)}))
    kt(not d.so_mo and d.ke == ke_cut, "lượt sau bị bẫy cũng phải kiểm trước khi đổi")

    # Điều khiển giả: nhả nhiều lần trong một trận, chỉ in tổng kết khi đóng.
    class VongGia:
        def __init__(self, dk, *args): self.dk = dk
    dk_gia = SimpleNamespace(nha_het=unittest.mock.Mock(), dong=unittest.mock.Mock())
    with unittest.mock.patch.dict(sys.modules, vong_pro=SimpleNamespace(VongPro=VongGia),
                                  giu_phim=SimpleNamespace(PHIM_O=PHIM_O)):
        _, lop = lop_vong_do()
        vong = lop(dk_gia, tsp={"danh": False})
        vong.do.dem_cho.update(dict(may_gan=3, co_tia=5, vua_space=1, chua_ngay_lan=2))
        with contextlib.redirect_stdout(io.StringIO()) as out:
            dk_gia.nha_het()
            dk_gia.nha_het()
            dk_gia.dong()
        dong = out.getvalue().splitlines()
        kt(len(dong) == 1 and "mở 0 / xong 0 / bỏ 0" in dong[0] and
           dong[0].endswith("co_tia × 5, may_gan × 3, chua_ngay_lan × 2"), "một dòng cuối trận, đúng ba lý do chờ")
    # 7. Kiểm vùng phủ, nhiễu và thứ tự sau khi bị phá.
    sys.path.insert(0, D); from ghi import doc_ban_ghi
    import doc_do_luot
    # P (7,6), S (7,9). Cùng cột từ trên, thử cả trước mở và lúc đang đo.
    for ten, r, ne, uoc, chan, qua in (
            ("tường", 2, 14, None, "1", True), ("thùng", 2, 14, None, "2", True),
            ("ngoài tầm dư", 1, 3, 2, "0", True), ("trong tầm", 3, 3, 2, "0", False),
            ("đúng tầm né + 1", 2, 3, 1, "0", False), ("đúng tầm ước + 1", 2, 1, 3, "0", False),
            ("thiếu ước", 0, 1, None, "0", False), ("dính có nhiễu", 1, 3, 2, "0", True)):
        for truoc in (True, False):
            def cung_cot(g, d):
                if not g.id and (truoc or d.tt):
                    g.luoi[4*15+7] = chan
                    g.dat((7,r), False)
                    g.bom[1]["t_no"] = None
                    d.v.tam.tam_cua = lambda i: SimpleNamespace(tam_ne=ne, tam_uoc=uoc)
                if ten == "dính có nhiễu" and d.tt and d.tt.get("t_no"): g.khien = g.t + .2
            g, d, sk = chay([("cot",17)], moi_nhip=cung_cot, giay=5 if qua else .6)
            kq, bo = kq_(sk), kq_(sk,"do_luot_bo")
            nhan_xet = f"{ten}, {'trước mở' if truoc else 'giữa lượt'}"
            if qua:
                kt(len(kq) == 1 and kq[0].get("bom_la_gan") and kq[0]["bom_la_bo_qua"] == 1, nhan_xet)
                if ten == "dính có nhiễu":
                    kt(kq and kq[0].get("nhieu") and kq[0]["dinh"] and not dat_bac(kq[0]), "đánh dấu NHIỄU")
                    with contextlib.redirect_stdout(io.StringIO()) as out:
                        doc_do_luot.bang("N1", "cot", kq, [], False)
                    kt("NHIỄU" in out.getvalue() and "chưa có lượt hợp lệ" in out.getvalue(), "loại nhiễu khỏi bảng")
                else:
                    kt(kq and not kq[0].get("nhieu"), "không dính thì vẫn tính")
            elif truoc:
                kt(not d.so_mo and not g.phim, nhan_xet)
            else:
                kt(bo and bo[0]["vi"] == "co_bom_la" and not kq, nhan_xet)
            sach(g, d, nhan_xet)

    def day_chuyen(g, d):
        if not d.tt or g.id: return
        d.v.tam.tam_cua = lambda i: SimpleNamespace(tam_ne=3, tam_uoc=3)
        for o in ((1,2), (4,2), (7,2)): g.dat(o, False)
    g,d,sk = chay([("cot",17)], moi_nhip=day_chuyen, giay=.5)
    bo = kq_(sk, "do_luot_bo")
    kt(bo and bo[0]["bom"] == [(1,2), (4,2), (7,2)], "cả ba quả dây chuyền chạm P")
    sach(g, d, "dây chuyền")

    for vat in ("bom", "tia", "máy"):
        def pha_luot(g, d):
            if not hasattr(g, "pha"):
                g.pha = False
                d.ten[:] = ["N1", "N1", "N2", "N3"]
                d.hong[0,"lech_truc"] = 3
                d.hong[0] = 1
            if g.pha:
                if d.so_mo == 1: g.bom.clear(); g.tia.clear(); g.may.clear()
                return
            if not d.tt: return
            g.pha = True
            if vat == "bom": g.dat((7, 3), False)
            if vat == "tia": g.tia[7, 9] = g.t+.5
            if vat == "máy": g.may.append(dict(ten="gần", x=g.x+10, y=g.y))
        g,d,sk = chay(doc_ke("cot:24,cot:17,hang:12,dat:13:12"), moi_nhip=pha_luot, giay=3.5)
        kt([e["kieu"] for e in kq_(sk,"do_luot_mo")] == ["cot","dat"] and d.vt == 1,
           f"{vat} phá cot, ưu tiên dat trước hang và cot")
        kt(d.ke[-1] == ("cot",24) and d.ten[-1] == "N1" and d.hong.get((3,"lech_truc")) == 3
           and d.hong.get(3) == 1 and d.ten[0] == "N3", "xoay giữ tên, số lần hỏng và lượt bị bỏ")
        sach(g,d,"xoay sau " + vat)
    with unittest.mock.patch.object(DoLuot, "can_dat", dieu_kien_dot(kh["dot"]["3"])), unittest.mock.patch.object(DoLuot, "dat", set()):
        g,d,sk = chay(doc_ke("cot:24,dkl:13.5:8,noi:0.15,dk"), moi_nhip=pha_luot, giay=4.5)
        kt([e["kieu"] for e in kq_(sk,"do_luot_mo")] == ["cot","dk"], "xoay sau máy không vượt bậc dkl / noi")
        sach(g,d,"xoay giữ bậc")
    def pha_roi_thu_lai(g, d):
        if d.so_mo == 1 and d.tt: g.dat((7,3), False)
        if d.tt is None and d.so_mo in (1, 2):
            # Giả não đã xử lý quả dat và trở về tâm ô trống.
            g.bom.clear()
            g.x, g.y = 300., 260.
    g,d,sk = chay(doc_ke("cot:24,datl:13.5:8"), moi_nhip=pha_roi_thu_lai, giay=11)
    kt([e["kieu"] for e in kq_(sk, "do_luot_mo")] == ["cot","datl","cot"]
       and [e["kieu"] for e in kq_(sk)] == ["datl","cot"], "thử lại cot:24 sau lượt ngắn")
    sach(g,d,"sau thử lại")

    # 8. Bản ghi cũ giữ phép đếm theo điều kiện cũ để đối chiếu.
    for f in sorted(glob.glob(os.path.join(D, "ban_ghi", "20261219_22*_luot.jsonl.gz")))[-3:]:
        dem = {}; t_cu = -9; n_mau = 0
        for s, ev in doc_ban_ghi(f):
            if ev is not None or s.get("man") != 4 or not s.get("nguoi") or not s.get("luoi") or not 14 < s["gio"] < 166 or s["t"] - t_cu < 0.5: continue
            m = next((z for z in s["nguoi"] if z["minh"]), None)
            if m is None: continue
            t_cu = s["t"]; n_mau += 1; B = {(b[1], b[2]) for b in s["bong"] or ()}; L = s["luoi"]; P = (int(m["x"] // 40), int(m["y"] // 40))
            tr = lambda a, b: 0 <= a < 15 and 0 <= b < 13 and L[b * 15 + a] == "0" and (a, b) not in B
            for kieu, so in (("hang", (12,)), ("cot", (17,)), ("dk", ()), ("noi", (0.2,))):
                kh_ = lap_luot(kieu, so, P, tr, max(m["toc"], 8)); ok = isinstance(kh_, dict)
                n[0] += 1
                if ok and not any(b[1] in kh_["hang"] or b[0] in kh_["cot"] for b in B) and not s["tia"]: dem[kieu] = dem.get(kieu, 0) + 1
                if ok and not all(tr(*o) for o in kh_["vung"] - {P}): loi.append(f"{os.path.basename(f)} giây {s['gio']:.1f}: {kieu} chọn ô không trống")
        print(f"   {os.path.basename(f)}: {n_mau} mốc (0,5 s / mốc), số mốc ĐỦ Ô + không bom cùng hàng cột + không tia: " + ", ".join(f"{k} {v_}" for k, v_ in dem.items()) + "  (hang ~ nemn, cot ~ nemd, dk ~ dkl / datl)", flush=True)
    print(f"TỰ THỬ: {n[0]} phép, SAI {len(loi)}" + ("" if not loi else ":\n  " + "\n  ".join(loi)), flush=True)
    return 1 if loi else 0


DIEU_KIEN = {
    "hang": "4 ô liền cùng hàng trống (P + 3 ô), ô dưới S và ô chéo về phía P trống; 1 suất bom", "cot": "4 ô liền cùng cột trống, ô bên S (cột sạch) và ô chéo về phía P trống; 1 suất bom",
    "nemn": "như hang + còn Phi tiêu ở ô 1-8; ném trước khi bom được 2,3 s tuổi", "nemd": "như cot + còn Phi tiêu ở ô 1-8",
    "dk": "khối 2 x 2 trống (P, ô kề, 2 ô dưới); còn Bóng điều khiển ở ô 1-8; 1 suất bom", "dkl": "như dk", "datl": "khối 2 x 2 trống; 1 suất bom",
    "noi": "P, ô kề N, ô thứ ba E cùng hàng và 2 ô dưới N, E trống; 2 suất bom; tốc đủ để rút kịp (du_noi >= 0,04 s: T = 0,15 cần tốc >= 8, T >= 0,20 thì tốc 6 cũng được)",
    "goc": "khối 2 x 2 trống", "gocdinh": "khối 2 x 2 trống; còn Đinh", "dat": "khối 2 x 2 trống", "luot": "khối 2 x 2 trống; còn Đinh", "dai": "ô kề cùng hàng trống", "bang": "ô dưới trống", "dinh": "ô kề trống; còn Đinh"}
CHUNG = "Mọi lượt: giây 14-166 của trận; còn Khiên tự động; mình không bị nhốt / khiên / thú; não không gấp, còn suất bom; không tia trên sân; máy cách > 190 px (kiểu Đinh 150); ô đứng và các ô của lượt không bom, không bẫy,\n" \
        "  không sắp nổ theo lịch của não, không bom sát thân hay phủ vùng đo (tầm lớn hơn giữa né và ước + 1, thiếu ước dùng 14). Giữa lượt có bom lạ đe doạ / máy tới < 70 px / tia lạ / dính thì BỎ lượt, nhả phím, trả quyền cho não. Lượt kiểu mới quá 9 s thì bỏ."


def kho(dot=None, tu=0):
    """--kho: in kế hoạch + điều kiện + phím theo thứ tự và giờ (lấy từ 1 lượt chạy trong GAME GIẢ tốc 10). Không nối game, không gửi phím, không nạp não"""
    import io, contextlib
    kh = json.load(open(F_KE, encoding="utf-8")); da = set()
    print("THỬ KHÔNG BẤM (--kho): không nối game, không gửi phím. Giờ phím là của game giả tốc 10 (ước lượng), tính từ lúc mở lượt.\n" + CHUNG)
    print(f"Nếu chỉ lệch làn và đứng yên ≥ {CHO_CAN_LAN:g} s, tự căn trước khi đo. Thiếu đường ≥ {CHO_DIA_HINH:g} s thì thử kiểu khác đủ điều kiện, giữ lượt cũ.")
    print("Bị bom, tia hoặc máy phá thì xếp lại cuối hàng, ưu tiên kiểu khác đủ điều kiện, nhất là dat và datl.")
    print("Lấy mẫu riêng bằng python do_dac/do_dinh_luot.py <PID> --lay-mau-cap (hai máy, không F5, dọn về sảnh).")
    print("Kế hoạch tay có dkl hoặc noi dưới 0,20 s cần --bo-bac. Đo Rất dễ cần đủ 3 mẫu đã duyệt trong nao_pro/mau/.")
    print("Khuyên dùng 1 máy Cực khó vì máy yếu tự chết sớm. Ví dụ: PID 4 1 --dot 1 cuc_kho. Bỏ cấp vẫn mặc định rat_de.")
    for ten, d in kh["dot"].items():
        if dot and str(dot) != ten: continue
        print(f"\nĐỢT {ten}: {d['ten']}\n  nên chạy {d['tran']} trận, {d['may']} máy Cực khó; mỗi trận mang 3 Phi tiêu, 3 Bóng điều khiển, 3 Đinh, 2 Khiên tự động. {d.get('ghi_chu', '')}")
        for k, can in d.get("can_dat", {}).items(): print(f"  {k} chỉ sau khi đạt {', '.join(can)}")
        for i, (phep, a) in enumerate(d["luot"]):
            (kieu, *so), = doc_ke(a); print(f"  [{i:2d}] {phep:4s} {a:16s}" + ("  (bỏ qua vì --tu)" if i < tu else ""))
            if kieu in da: continue
            da.add(kieu)
            with contextlib.redirect_stdout(io.StringIO()): g, _, sk = chay_gia([(kieu, *so)], giay=7.0)
            mo = next((t for t, n_, _ in sk if n_ == "do_luot_mo"), 0.0); xong = [(t, k) for t, n_, k in sk if n_ == "do_luot"]; bo = [k["vi"] for _, n_, k in sk if n_ == "do_luot_bo"]
            print(f"         cần: {DIEU_KIEN[kieu]}\n         phím (game giả): {chuoi_phim(g, mo)}" + (f"\n         game giả ra: xong sau {xong[0][0] - mo:.2f} s, " + ("DÍNH" if xong[0][1].get("dinh") else "không dính") if xong else f"\n         game giả: lượt bị bỏ ({', '.join(bo[:1])}: kiểu đối chứng đứng trong tia, game giả báo dính cùng mẫu với tia)"))


def doc_lenh(av, ngoai_tuyen=False):
    """Chỉ nhận cờ nguyên tên. Không nạp vòng chơi hay sửa kế hoạch khi đọc lệnh."""
    def so_duong(s):
        if not s.isascii() or not s.isdecimal() or int(s) <= 0:
            raise argparse.ArgumentTypeError(f"cần số nguyên dương, nhận {s!r}")
        return int(s)

    p = argparse.ArgumentParser(allow_abbrev=False, add_help=False)
    p.add_argument("--dot", choices=("1", "2", "3"))
    p.add_argument("--da")
    p.add_argument("--lap", type=so_duong, default=1)
    p.add_argument("--tu", type=int, default=0)
    p.add_argument("--bo-bac", action="store_true")
    p.add_argument("--lay-mau-cap", action="store_true")
    if ngoai_tuyen:
        p.add_argument("--tu-thu", action="store_true")
        p.add_argument("--kho", action="store_true")
    p.add_argument("pid", nargs="?", type=so_duong)
    if "--dot" in av:
        p.add_argument("tham_so", nargs="*", metavar="số_trận số_máy cấp")
    else:
        p.add_argument("so", nargs="?", type=so_duong, default=1)
        p.add_argument("may", nargs="?", type=so_duong, default=2)
        p.add_argument("ke", nargs="?", default="-")
        p.add_argument("level", nargs="?", type=str.strip, default="rat_de", choices=("rat_de", "thuong", "cuc_kho"))
    co = set()
    for x in av:
        if x.startswith("--"):
            if x == "--" or "=" in x or x in co: p.error(f"cờ sai hoặc lặp: {x}")
            co.add(x)
    a = p.parse_intermixed_args(av)
    if a.dot:
        # Cấp nằm cuối các tham số vị trí. Vẫn nhận dấu "-" sau số trận và số máy.
        ts = a.tham_so
        a.ke, a.level = "-", "rat_de"
        if ts and ts[-1].strip() in ("rat_de", "cuc_kho", "thuong"): a.level = ts.pop().strip()
        if len(ts) == 3 and ts[-1] == "-": ts.pop()
        if len(ts) > 2: p.error("--dot chỉ nhận số trận, số máy và cấp rat_de hoặc cuc_kho")
        try:
            a.so = so_duong(ts[0]) if ts else 1
            a.may = so_duong(ts[1]) if len(ts) == 2 else 2
        except argparse.ArgumentTypeError as e: p.error(str(e))
    if not ngoai_tuyen and a.pid is None: p.error("thiếu PID")
    if a.lay_mau_cap and not ngoai_tuyen and len(av) != 2: p.error("chỉ nhận <PID> --lay-mau-cap")
    if a.da is not None and not a.da.strip(): p.error("--da thiếu mẫu tên")
    if a.tu < 0: p.error("--tu phải từ 0 trở lên")
    if a.dot and a.level not in ("rat_de", "cuc_kho"): p.error("--dot chỉ nhận rat_de hoặc cuc_kho")
    if not a.dot and co & {"--da", "--lap", "--tu"} and not ngoai_tuyen: p.error("--da, --lap, --tu cần --dot")
    return a


def main(av):
    # Chốt chế độ trước khi đọc bất kỳ giá trị nào, kể cả khi dòng lệnh sai.
    thu = "--tu-thu" in av
    if thu or "--kho" in av:
        try:
            a = doc_lenh(av, ngoai_tuyen=True)
        except SystemExit as loi:
            # Vẫn chạy ngoại tuyến theo yêu cầu, nhưng giữ mã lỗi cú pháp.
            if thu: tu_thu()
            else: kho()
            return loi.code
        if thu: return tu_thu()
        kho(a.dot, a.tu)
        return 0
    if av in (["--help"], ["-h"]): print(__doc__); return 0
    a = doc_lenh(av)
    if a.lay_mau_cap:
        vong_pro, VongDo = lop_vong_do()
        a = argparse.Namespace(choi=a.pid, so=0, lay_mau_cap=True)
        return vong_pro.choi_that(a, lop=VongDo, so_may=2, level="rat_de", duoi="_luot", mo_xe=False)
    pid, so, may, level = a.pid, a.so, a.may, a.level
    dot, tu, lap, da, bo_bac = a.dot, a.tu, a.lap, a.da, a.bo_bac
    if a.ke != "-":
        try: ke = doc_ke(a.ke)
        except ValueError: ke = []
        if not ke: in_log("[đo] kế hoạch tay trống hoặc sai số"); return 2
        DoLuot.ke = ke
        DoLuot.ten = [""] * len(ke)
    if dot:                                                                  # kế hoạch đo nửa ô: 1 đợt của ke_hoach_do_nua_o.json
        d_ = json.load(open(F_KE, encoding="utf-8"))["dot"][dot]; luot = (d_["luot"] * lap)[tu:]
        DoLuot.can_dat = dieu_kien_dot(d_)
        if da:                                                               # nối tiếp: bỏ những lượt ĐÃ XONG trong các bản ghi trước (hết món thì thứ tự làm khác thứ tự kế hoạch nên --tu không đủ)
            xong = da_xong(da, DoLuot.dat); con = []
            for p, a in luot:
                k = doc_ke(a)[0]
                if xong.get(k, 0) > 0: xong[k] -= 1
                else: con.append([p, a])
            in_log(f"[đo] --da {da}: bỏ {len(luot) - len(con)} lượt đã xong"); luot = con
        DoLuot.ke = [doc_ke(a)[0] for _, a in luot]; DoLuot.ten = [p for p, _ in luot]; in_log(f"[đo] đợt {dot}: {d_['ten']}; {len(luot)} lượt từ lượt {tu}: " + ",".join(a for _, a in luot))
    loi = kiem_ke(DoLuot.ke)                                                 # kế hoạch sai thì dừng TRƯỚC khi chạm game (1 lượt sai số sẽ chặn cả hàng lượt sau)
    if loi: in_log(f"[đo] kế hoạch sai: {loi}. Không chạy."); return 2
    if not dot and not cho_ke_tay(DoLuot.ke, bo_bac): return 2
    vong_pro, VongDo = lop_vong_do()
    a = argparse.Namespace(choi=pid, so=so, giu_phong=False, cua_so=False, dung_khi_bam=False, nhan_vat="sieu_lucy,sieu_thien_su")
    try: ma = vong_pro.choi_that(a, lop=VongDo, so_may=may, level=level, duoi="_luot", mo_xe=False)
    finally:
        in_log(f"[đo] xong {DoLuot.vt} / {len(DoLuot.ke)} lượt")
        for e in DoLuot.kq: print("   ", e["kieu"], e["so"], "toc", e["toc"], "bam", e.get("bam"), *(("bom vao o lech", e.get("lech_o")) if e["kieu"] in ("dat", "datl") else ("luc_no", e.get("luc_no"), "no_sau", e.get("no_sau"), "DINH" if e.get("dinh") else "khong", e.get("dinh") or "")), flush=True)
    return ma


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
