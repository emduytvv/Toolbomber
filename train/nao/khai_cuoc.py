"""khai_cuoc.py: ĐỀ XUẤT khai cuộc (đợt 1C, 15/12/2026): đặt quả A ở ô nào + LỐI RÚT, có thể thêm quả B (đầu trận có 2 Bóng). CHỈ ĐỀ XUẤT:
thuần, không đụng `Ban` / `NaoNe`, không bấm. Việc đặt nhiều bóng thật làm ở đợt 3 (nao/dat.py, farm.py); đợt 4 nối vào `viec_yen`.

Luật người dùng (TU_DUY_CHOI.md): đục các thùng có 3 món Bóng / Nước / Giày (ngang giá), vừa đục đặt bom vừa nhặt, không cắm mặt chạy theo đồ; món đã
MAX thôi; thùng có món LẠ (thú cưỡi, đĩa bay…) không nên đục (món rơi chắn đường: ô cấm); chọn chỗ trú trước khi đặt, luôn có lối rút qua hết tia.

Mô hình (số đo CO_CHE.md): bóng nổ NO_SAU = 2,85 s sau khi đặt; tia nước ra theo 4 hướng `tam` ô (mặc định 2 = Sức nước khởi đầu), dừng ở trụ,
dừng + phá ở thùng đầu tiên; còn trên ô TIA_LAU s. Bóng nằm trong tia bóng khác nổ cùng giờ (dây chuyền). Người rời mọi ô trong tia trước
te − BIEN_NO (giống nao/nguy_hiem.py `_bfs`), tốc `buoc` s/ô (BUOC_NICK), trễ bấm PHAN_HOI. Lối rút = đường theo thời gian từ ô đặt tới ô NGOÀI mọi tia
(không đi vào ô bóng, không sát máy). Dư giờ: tới ô an toàn trước te − DU_RUT s.

    from nao.khai_cuoc import de_xuat
    kq = de_xuat(hop, p, now, mon=ks.nho.nho(), cam=ks.nho.o_cam(), may=dh, ngoai=[(ô bóng, te, tầm)], tam=2, buoc=0.22)
    kq["ok"], kq["a"]["o"], kq["loi_rut"], kq["b"]  # b None nếu không đủ lối rút cho quả thứ hai

Công tắc: SOI_SOM (cùng công tắc đợt 1C): "0" -> `de_xuat` luôn trả {"ok": False, "ly_do": "SOI_SOM=0"} (nhin7 không có khai cuộc).
Kiểm không cần game: cong_cu / script trong báo cáo đợt 1C (phát lại B48, đề xuất A (1,12) + rút (2,12) -> (2,11) từ 4,5 s)."""
import os
from chung.hang_so import (COT, HANG, HUONG, NO_SAU, TIA_LAU, BIEN_NO, PHAN_HOI, BUOC, TUONG_THUYEN, THAN_TAU, SOI_SOM)
from nhan_dien.mon import con_can, MON_TOT, MON_ULTRA, MON_UU2

DU_RUT = float(os.environ.get("KHAI_DU_RUT", "0.35"))      # s: tới ô an toàn sớm hơn giờ nổ ít nhất chừng này (sau trễ phím)
GIA_TRI = {"bom": 10.0, "nuoc": 10.0, "giay": 10.0, "ultra": 40.0, "kim": 40.0, "quydo": 40.0, "la": -3.0, "thuong": 1.0}   # điểm một thùng bị tia phá (3 món ngang giá; thùng có món lạ trừ điểm)
PHI_BUOC = 0.5                                              # trừ mỗi bước đi tới ô đặt (không cắm mặt đi xa)
K_MAX = 12                                                  # tối đa bước xét


# Bố cục Thuyền chiến 15 đầu trận (gia_lap/THIET_KE.md §3, đo 15/12/2026, đối xứng trái-phải 100%, 21 lượt): V vàng, X thùng, v dưới buồm, B thân tàu,
# T trụ, * xuất phát. CHỈ là gợi ý để lấp ô thiếu của nao.ban.hop lúc đầu trận (hop của nao bỏ ô quanh người, B48 5,03 s thiếu (3,11) (3,12) và còn
# thừa (2,10)); thùng đã vỡ thì bỏ ô đó khỏi hop trước khi gọi `de_xuat`.
BO_CUC_DAU = """V X V V . * . V . * . V V X V
V T V . X X X . X X X . V T V
V V . X . V . X . V . X . V V
V . X . V V V V V V V . X . V
V . X V V V V v V V V V X . V
V * X . V V v v v V V . X * V
V . X V V V B B B V V V X . V
V V . X * V V V V V * X . V V
V V V . X V V V V V X . V V V
V V V V . X . V . X . V V V V
V X . V V . X X X . V V . X V
V T . V V V . . . V V V . T V
V . * V V V V V V V V V * . V""".split("\n")


def thung_dau_tran():
    """tập ô thùng (V / X / v) của bố cục đầu trận Thuyền chiến 15 (138 ô)"""
    return {(c, r) for r, l in enumerate(BO_CUC_DAU) for c, x in enumerate(l.split()) if x in "VXv"}


def _vung(o, tam, chan_tia, hop):
    """(ô trong tia, thùng bị phá) của bóng ở ô o"""
    cells = [o]; thung = []
    for dc, dr in HUONG:
        for k in range(1, tam + 1):
            c, r = o[0] + dc * k, o[1] + dr * k
            if not (0 <= c < COT and 0 <= r < HANG) or (c, r) in chan_tia: break
            cells.append((c, r))
            if (c, r) in hop: thung.append((c, r)); break
    return cells, thung


def _gio_no(bombs, chan_tia, hop):
    """bombs = [(ô, te, tầm)] -> {ô: (te, tầm)} sau dây chuyền (bóng trong tia bóng khác nổ cùng giờ sớm hơn)"""
    no = {b[0]: (b[1], b[2]) for b in bombs}
    for _ in range(8):
        doi = False
        for b, (tb, tam) in list(no.items()):
            for q in _vung(b, tam, chan_tia, hop)[0]:
                if q in no and q != b and no[q][0] > tb: no[q] = (tb, no[q][1]); doi = True
        if not doi: break
    return no


def _nguy(no, chan_tia, hop):
    """{ô: [te, ...]} các giờ nổ của mọi tia phủ ô đó"""
    d = {}
    for b, (te, tam) in no.items():
        for q in _vung(b, tam, chan_tia, hop)[0]: d.setdefault(q, []).append(te)
    return d


def _di_duoc(o, hop, tuong_di, cam, nuoc, bom_o):
    c, r = o
    return 0 <= c < COT and 2 <= r < HANG and o not in hop and o not in tuong_di and o not in cam and o not in nuoc and o not in bom_o


def _chiem_ok(o, a, b, nguy):
    return all(b <= te - BIEN_NO or a >= te + TIA_LAU for te in nguy.get(o, ()))


def _gan_may(o, may, k):
    return any(abs(o[0] - m[0]) + abs(o[1] - m[1]) <= k for m in may)


def _bfs(tu, t0, buoc, nguy, bom_o, hop, tuong_di, cam, nuoc, may, an_toan_khi=None):
    """BFS theo thời gian từ ô tu lúc t0 (bước k bắt đầu lúc t0 + PHAN_HOI + k·buoc; chiếm ô như nao._bfs). Cho đi / chờ. Trả (cha, buoc_toi {ô: k}).
    an_toan_khi: hàm ô -> True nếu ô là ĐÍCH an toàn (ngoài mọi tia); None = không dùng."""
    def tk(k): return t0 + PHAN_HOI + k * buoc
    cha = {(tu, 0): None}; toi = {tu: 0}; tang = [(tu, 0)]
    for k in range(K_MAX):
        moi = []
        for s in tang:
            o = s[0]
            for n in [(o[0] + dc, o[1] + dr) for dc, dr in HUONG] + [o]:
                if n != o:
                    if not _di_duoc(n, hop, tuong_di, cam, nuoc, bom_o) or _gan_may(n, may, 1): continue
                    a, b = tk(k), tk(k + 1) + 0.5 * buoc
                else: a, b = tk(k), tk(k + 1)
                if not _chiem_ok(n, a, b, nguy): continue
                st = (n, k + 1)
                if st in cha: continue
                cha[st] = s; moi.append(st)
                if n not in toi: toi[n] = k + 1
        tang = moi
        if not tang: break
    return cha, toi


def _duong(cha, o, k):
    st = (o, k); d = []
    while cha.get(st) is not None: d.append(st[0]); st = cha[st]
    return d[::-1]


def _rut(o_bom, t_dat, bombs_ngoai, bomb_moi, buoc, hop, tuong_di, tuong_chan, cam, nuoc, may):
    """lối rút sau khi đặt bóng ở o_bom lúc t_dat. bombs_ngoai = [(ô, te, tầm)] đã có; bomb_moi = [(ô, t_đặt, tầm)] gồm cả quả vừa đặt.
    Trả {"duong", "k", "an_toan", "so_o_an_toan", "te_min"} hoặc None."""
    all_b = [(b[0], b[1], b[2]) for b in bombs_ngoai] + [(b[0], b[1] + NO_SAU, b[2]) for b in bomb_moi]
    no = _gio_no(all_b, tuong_chan, hop)
    nguy = _nguy(no, tuong_chan, hop)
    bom_o = set(no)
    cha, toi = _bfs(o_bom, t_dat, buoc, nguy, bom_o, hop, tuong_di, cam, nuoc, may)   # ô bóng là vật cản khi bước vào (đang đứng sẵn thì được rời)
    te_min = min(no[b[0]][0] for b in bomb_moi)   # giờ nổ sớm nhất của bóng MÌNH (sau dây chuyền): phải tới ô an toàn trước đó DU_RUT s; bóng ngoài đã nằm trong `nguy` (cửa sổ chiếm ô)
    ung = sorted((k, o) for o, k in toi.items() if o not in nguy and o not in bom_o and not _gan_may(o, may, 1)
                 and PHAN_HOI + k * buoc <= te_min - t_dat - DU_RUT)
    if not ung: return None
    k, o = ung[0]
    return {"duong": _duong(cha, o, k), "k": k, "an_toan": o, "so_o_an_toan": len(ung), "te_min": te_min,
            "du_gio": round(te_min - t_dat - (PHAN_HOI + k * buoc), 2)}


def _gia(thung, mon, chi_so):
    tong = 0.0; ds = []
    for o in thung:
        l = (mon or {}).get(o)
        if l in MON_TOT + MON_ULTRA + MON_UU2 and con_can(l, chi_so): g = GIA_TRI[l]
        elif l == "la": g = GIA_TRI["la"]
        else: g = GIA_TRI["thuong"]
        tong += g; ds.append((o, l or "thuong", g))
    return tong, ds


def de_xuat(hop, p, now, mon=None, cam=(), may=(), ngoai=(), tam=2, n_bong=2, buoc=BUOC, chi_so=None, nuoc=(), tuong_chan=None, tuong_di=None):
    """đề xuất khai cuộc. hop = ô thùng (nao.ban.hop HỢP ô thùng có món trong `mon`); p = vị trí mình (cột, hàng thực / ô); mon = {ô thùng: bom|nuoc|giay|la}
    (NhoSoi.nho()); cam = ô cấm (NhoSoi.o_cam() + ô khác); may = [(cột, hàng)] máy; ngoai = [(ô, te, tầm)] bóng đang có (te = giây tuyệt đối);
    tam = tầm bóng của mình; n_bong = số bóng đặt được cùng lúc (2). Trả dict:
      {"ok": True, "a": {"o", "thung": [(ô, loại, điểm)], "diem", "tien": [ô tới chỗ đặt], "t_dat"}, "loi_rut": [ô...], "an_toan": ô, "du_gio": s,
       "so_o_an_toan": n, "te_A": giây nổ, "b": None | {"o", "thung", "diem", "loi_rut", "an_toan", "du_gio", "t_dat"}, "ly_do": str}
      hoặc {"ok": False, "ly_do": str}."""
    if not SOI_SOM: return {"ok": False, "ly_do": "SOI_SOM=0"}
    tuong_chan = set(TUONG_THUYEN if tuong_chan is None else tuong_chan)
    tuong_di = set(tuong_chan | THAN_TAU if tuong_di is None else tuong_di)
    hop = set(hop); cam = set(cam); nuoc = set(nuoc); may = list(may); ngoai = list(ngoai)
    mon = dict(mon or {})
    hop |= {o for o in mon}   # ô có món là thùng (hop của nao bỏ ô quanh người nên có thể thiếu)
    tu = (int(p[0]), int(p[1]))
    if tam < 1: return {"ok": False, "ly_do": "tầm < 1"}
    # --- đường tới ô đặt A (theo thời gian, né bóng ngoài) ---
    nguy0 = _nguy(_gio_no(ngoai, tuong_chan, hop), tuong_chan, hop)
    bom0 = {b[0] for b in ngoai}
    cha, toi = _bfs(tu, now, buoc, nguy0, bom0, hop, tuong_di, cam, nuoc, may)
    cands = []; ly = {}
    for o, k in toi.items():
        if k > 8 or _gan_may(o, may, 2): ly["máy gần"] = ly.get("máy gần", 0) + 1; continue
        _, thung = _vung(o, tam, tuong_chan, hop)
        diem, ds = _gia(thung, mon, chi_so)
        if not thung or diem <= 0: ly["không có thùng đáng đục"] = ly.get("không có thùng đáng đục", 0) + 1; continue
        t_dat = now + PHAN_HOI + k * buoc + 0.1
        rut = _rut(o, t_dat, ngoai, [(o, t_dat, tam)], buoc, hop, tuong_di, tuong_chan, cam, nuoc, may)
        if rut is None: ly["không có lối rút"] = ly.get("không có lối rút", 0) + 1; continue
        cands.append((diem - PHI_BUOC * k + (0.3 if rut["so_o_an_toan"] >= 2 else 0), -k, o, k, diem, ds, t_dat, rut))
    if not cands: return {"ok": False, "ly_do": "không có ô đặt đủ điều kiện: " + ", ".join(f"{k} ×{v}" for k, v in sorted(ly.items()))}
    cands.sort(key=lambda c: (c[0], c[1]), reverse=True)
    _, _, o, k, diem, ds, t_dat, rut = cands[0]
    kq = {"ok": True, "a": {"o": o, "thung": ds, "diem": diem, "tien": _duong(cha, o, k) if k else [], "t_dat": round(t_dat, 2)},
          "loi_rut": rut["duong"], "an_toan": rut["an_toan"], "du_gio": rut["du_gio"], "so_o_an_toan": rut["so_o_an_toan"],
          "te_A": round(t_dat + NO_SAU, 2), "b": None, "ly_do": "ok"}
    # --- quả thứ hai B (chỉ đề xuất): đặt dọc đường rút, phải phá thêm thùng chưa bị A phá và còn lối rút qua tia của cả hai ---
    if n_bong >= 2:
        bomA = (o, t_dat, tam)
        _, thungA = _vung(o, tam, tuong_chan, hop)
        no1 = _gio_no([(b[0], b[1], b[2]) for b in ngoai] + [(o, t_dat + NO_SAU, tam)], tuong_chan, hop)
        nguy1 = _nguy(no1, tuong_chan, hop)
        cha1, toi1 = _bfs(o, t_dat, buoc, nguy1, set(no1), hop, tuong_di, cam, nuoc, may)
        hop_sau = hop - set(thungA)   # thùng A đã phá (B nổ sau A, nhưng nếu nổ cùng lúc thì không phá thêm): chỉ tính thùng CHƯA nằm trong tia A
        ly_b = {}; best = None
        for c, kc in toi1.items():
            if c == o: continue
            t_b = t_dat + PHAN_HOI + kc * buoc + 0.1
            _, thungB = _vung(c, tam, tuong_chan, hop)
            moi = [x for x in thungB if x not in thungA]
            diem_b, ds_b = _gia(moi, mon, chi_so)
            if not moi or diem_b <= 0: ly_b["không phá thêm thùng"] = ly_b.get("không phá thêm thùng", 0) + 1; continue
            rb = _rut(c, t_b, ngoai, [bomA, (c, t_b, tam)], buoc, hop, tuong_di, tuong_chan, cam, nuoc, may)
            if rb is None: ly_b["không có lối rút qua 2 tia"] = ly_b.get("không có lối rút qua 2 tia", 0) + 1; continue
            sc = diem_b - PHI_BUOC * kc
            if best is None or sc > best[0]: best = (sc, c, kc, diem_b, ds_b, t_b, rb)
        if best is not None:
            _, c, kc, diem_b, ds_b, t_b, rb = best
            kq["b"] = {"o": c, "thung": ds_b, "diem": diem_b, "tien": _duong(cha1, c, kc), "t_dat": round(t_b, 2), "loi_rut": rb["duong"],
                       "an_toan": rb["an_toan"], "du_gio": rb["du_gio"], "te_B": round(t_b + NO_SAU, 2)}
        else:
            kq["ly_do_b"] = "không đặt B: " + (", ".join(f"{k} ×{v}" for k, v in sorted(ly_b.items())) or "không có ô nào tới được sau A")
    return kq
