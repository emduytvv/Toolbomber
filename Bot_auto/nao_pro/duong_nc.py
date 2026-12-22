"""ĐƯỜNG MOVE NÂNG CAO (bước 2 mở lại, 21/12/2026; đề bài tai_lieu/thiet_ke/de_bai_buoc2_duong_nang_cao.md; tên do người dùng đặt). Không đọc game, không bấm.
Chọn LÀN cho một quãng đi thẳng của đường đã tìm theo ô (nao/duong.py): đi giữa làn như cũ, hay đi trên đường nâng cao. Thước px: nua_o.py (không có thước thứ hai ở đây).

  đường CỘT  : chạy DỌC ở lệch ngang dx (17 px) về phía s so với giữa cột -> thân vắt sang cột bên 13 px (195 px²), còn 19 px ở cột mình (285 px²): tia dọc của RIÊNG một cột không đủ 316
  đường HÀNG : chạy NGANG ở lệch XUỐNG dy so với giữa hàng (8,5: né cả hàng mình lẫn hàng dưới khi từng hàng nổ riêng; 11,5: chỉ né hàng mình) -> thân vắt xuống hàng dưới
  Cần ô bên (cột) / ô dưới (hàng) của MỌI ô trên quãng chạy đi được, không bom, không món hại: thiếu một ô thì cả quãng đi giữa làn (không để game kéo về tâm làn giữa chừng).

Luật chọn (một cách chung cho mọi việc, không cấm lẻ từng ca):
  1. LÀN TRỐNG suốt quãng (trên).
  2. THƯỚC + LỊCH NỔ: mọi ô thân sẽ vắt lên trong quãng mà có đợt tia tới trước lúc chạy xong + `xa` giây -> nua_o.dinh ở từng điểm mẫu trên làn phải báo KHÔNG dính
     (đủ biên sai số theo tốc). Hai cột / hai hàng kề cùng có tia, hoặc chính cột / hàng mình có tia (285 >= 256) thì thước bác -> giữa làn như cũ, các cửa cũ lo phần còn lại.
  3. KHÔNG ĐI VÒNG: quãng lệch ngang phải đi thêm so với cách cũ (về giữa làn rồi rẽ) không quá `tra` px. Rẽ về phía nào sau quãng thì đường phía đó không tốn thêm px nào
     (tổng quãng ngang không đổi); đang thong thả (việc "cho", sân thoáng, đứng chỗ sạch) thì cho tốn tới `tra_thong_tha` px.
Mọi cửa an toàn cũ (duyet_di, duyet_dat, tìm đường theo px thật) vẫn chạy sau đó trên hướng trả về; hàm ở đây chỉ chọn LÀN, không cho phép gì thêm.
Số đo nền: tai_lieu/phan_tich/20261221_so_nua_o_tu_ban_ghi.md, do_dac/SO_DO.md mục 7 và L, pro_nen_tang.md A1-A3, A6. Chạy song song với ranh thì game giữ nguyên độ lệch (161 quãng ngang: trôi giữa 0 px)."""
from duong import tam_px, VEC, BEN, o_cua      # nạp ĐẦU file: khi chơi thật choi.nap_phong gỡ nao/ khỏi sys.path, nạp trong hàm sẽ hỏng (lô 21 22/12 trận 1)
from kieu import COT, HANG, O_PX
from types import SimpleNamespace
from nap_mon import nap_mon                    # nao_pro/nap_mon.py (nạp mon/ theo tên); đầu file như duong
import nua_o

N = COT * HANG
MAC_DINH = {
    "doc": True,                      # (i) chạy DỌC trên đường cột
    "ngang": True,                    # (ii) chạy NGANG trên đường hàng
    "dung": True,                     # (iii) đứng chờ / rình trên đường cột (lắc DỌC, lệch ngang giữ nguyên)
    "farm": True,                     # (iv) pha farm (còn hơn farm_thung thùng): chỉ vào đường khi không tốn px nào (tra); false = pha farm đi giữa làn như cũ
    "co_vong": False,                 # false: đang có vòng nối (NaoPro.kh) thì không đổi làn, đi như cũ cho tới khi vòng xong / bỏ (giờ tới ô nối + thả lệch tính theo cách đi cũ); true: chỉ riêng việc "noi" đi như cũ
    "sat_tia": True,                 # true: có đợt tia sắp tới trên ô thân sẽ vắt lên thì THƯỚC nua_o quyết (một cột / hàng bên riêng lẻ 195-240 px² < 256 là được đi); false: hễ có đợt tia nào như vậy là đi giữa làn như cũ
    "thoat": True,                    # đang trên đường cột mà phải chạy dọc thoát: đi thẳng theo đường (nhanh hơn về giữa làn rồi mới chạy) nếu San.doan báo đoạn đó không chạm tia
    "farm_thung": 14,                 # cùng mốc với thước cham/do_buoc2.py
    "dx": 17.0,                       # px lệch ngang mục tiêu của đường cột (vùng game không dính tia riêng cột mình: > 14,93; thước bom chắc ô: <= 18; đổi ô ở 20)
    "tre": 0.0085,                    # s: từ lúc đổi phím tới lúc thân thôi đi theo phím cũ. ĐO 21/12 từ 6 bản ghi lô 17d + 19 (scratchpad do_troi.py, 1.710 lần đổi dọc -> ngang ở tốc 10, không đổi phím lại trong 70 ms):
                                      # thân trôi thêm theo hướng cũ giữa 2,7 px (1 khung), p10 0,0, p90 7,3; chỉ ~60 % nằm trong ±2,3 px quanh số giữa -> vào dải hẹp một phát chỉ trúng ~6 / 10, phần còn lại sửa bằng nhịp bấm một khung (`sua`)
    "tre_p95": 0.0285,                # s để thử an toàn khi đổi hướng. Lô 19, 942 lần ngang sang dọc, p95 trôi 9,1 px ở 320 px/s
    "ra_bot": 1.5,                    # px: đang chạy RA phía ranh ô để vào đường cột thì nhắm gần hơn chừng này (trôi quá tay p90 +4,6 px mà nhắm 17 là lọt sang ô bên)
    "dx_vao": 1.4,                    # px: lệch còn cách mục tiêu không quá mức này thì thôi căn, chạy dọc (1 khung ở tốc 10 = 2,8 px)
    "dx_giu": [15.3, 18.6],           # px: đang chạy dọc mà lệch còn trong khoảng này thì giữ, không căn lại
    "dy": [8.5, 11.5],                # px lệch xuống mục tiêu của đường hàng, thử lần lượt: 8,5 = giữa dải né cả hai hàng (6,2-10,8); 11,5 = chỉ né hàng mình (dùng khi chỉ hàng mình sắp có tia)
    "dy_vao": 1.4, "dy_giu": 1.9,     # px: như dx_vao; đang chạy ngang mà lệch còn cách mục tiêu không quá dy_giu thì giữ
    "dy_bom": 14.0,                   # px: lệch xuống quá mức này bom không còn chắc rơi ô mình (ranh 16 - biên 2)
    "tra": 2.0,                       # px lệch ngang được phép đi THÊM so với cách cũ
    "tra_thong_tha": 18.0,            # như trên khi đang thong thả (việc trong `thong_tha`, sân thoáng, đứng chỗ sạch, quãng >= 2 ô)
    "thong_tha": ["cho"],             # việc coi là thong thả. Thêm "mua" thì lúc đi thả gốc múa cũng chịu tốn px để vào đường (chưa đo: mỗi chuyến chậm tới ~50 ms)
    "sua": 4.5,                       # px: đang chạy dọc theo quãng mà lệch còn cách mục tiêu không quá mức này thì được bấm sửa một khung; xa hơn thì không chen phím vuông góc vào giữa quãng
                                      # (vào làn là ở chỗ rẽ hoặc lúc đang đứng; chen giữa quãng làm đường theo ô đổi qua lại, hai phím đảo nhau từng nhịp: mô phỏng cả não 21/12)
    "xa": 0.6,                        # s nhìn thêm sau lúc chạy xong quãng khi gom đợt tia cho thước
    "dung_xa": 1.0,                   # s nhìn trước khi đứng trên đường (pro_nen_tang A2: mọi đợt nổ có thể tới trong 1 s)
    "dung_y": [-13.0, -2.0],          # px (so với giữa ô): khoảng lắc DỌC khi đứng trên đường cột; nửa trên của ô để thân không vắt xuống hàng dưới (ép xuống ô chặn lúc lệch ngang là bị trượt làn)
    "toc_on": 0.3,                    # s sau khi tốc thay đổi, chưa vào làn mới
    "nhip_dai": 0.030,                # s giữa hai mẫu, dài hơn thì không vào làn mới (A6)
    "ghi_cach": 1.0,                  # s: mỗi lý do "muốn mà không đi được" mỗi ô ghi tối đa 1 lần trong ngần này giây (đề bài cho tới 0,5 s; phát lại ra ~1.400 dòng mỗi trận nên nới ra)
}


def thong_so(nl):
    """nl = khối nua_o đã gộp (nua_o.thong_so). Công tắc chung: nl["duong_nang_cao"]; số: nl["dnc"] đè lên MAC_DINH -> dict | None (tắt)"""
    if not nl.get("duong_nang_cao"): return None
    return {**MAC_DINH, **{k: v for k, v in (nl.get("dnc") or {}).items() if not k.startswith("_")}}


def chay(duong, i0):
    """đường [(ô, giờ tới, giờ rời)] -> quãng đi THẲNG đầu tiên tính từ ô đang đứng: (trục 0 ngang | 1 dọc, bước ô, [ô của quãng, ô đầu = i0], ô rẽ sau quãng | None) | None"""
    o = [p[0] for p in duong]
    if not o: return None
    if o[0] != i0: o = [i0] + o
    if len(o) < 2: return None
    d = o[1] - o[0]
    if d not in (1, -1, COT, -COT) or (abs(d) == 1 and o[1] // COT != o[0] // COT): return None
    k = 1
    while k < len(o) and o[k] - o[k - 1] == d and (abs(d) != 1 or o[k] // COT == o[0] // COT): k += 1
    return (1 if abs(d) == COT else 0), d, o[:k], (o[k] if k < len(o) else None)


def mo(san, cho, j):
    """ô j cho thân vắt sang được: trong bàn, sàn trống, không bom (kể cả lệnh Space chưa hiện), không món hại"""
    return 0 <= j < N and san.di[j] and san.luoi[j] == "0" and j not in san.bong and j not in cho


def _tia(san, cac_o, now, den):
    return [q for q in cac_o if 0 <= q < N and any(b > now and a < den for a, b in san.khoang[q])]


def them_px(e, dich, re, lech):
    """px lệch ngang phải đi THÊM nếu chạy quãng này ở lệch `dich` (so với tâm làn) thay vì về giữa làn (±lech) như cũ. e = lệch hiện tại; re = -1 / +1: sau quãng rẽ về phía đó, 0: quãng kết thúc ở đích"""
    b = max(-lech, min(lech, e)); cu = abs(e - b) + (abs(re * 40.0 - b) if re else 0.0)
    return abs(e - dich) + (abs(re * 40.0 - dich) if re else 0.0) - cu


def _moc(a, b, mep, e):
    """Giữa hai lần mép thân cắt ranh, diện tích trên từng ô tuyến tính theo trục này.
    Thử hai đầu và mọi chỗ đổi độ dốc, kể cả mép nằm ngay ngoài đoạn trong sai số."""
    moc = {a, b}
    for i in range(int(a // 40), int(b // 40) + 2):
        for d in mep:
            z = 40 * i - d
            if a <= z <= b: moc.add(z)
            elif a - e <= z < a: moc.add(min(b, z + e))
            elif b < z <= b + e: moc.add(max(a, z - e))
    return moc


def _o_quet(x0, x1, y0, y1, e):
    """Ô mà thân có thể chạm trong hình chữ nhật quét từ chỗ thật, kể cả sai số."""
    cot = range(max(0, int((x0 - 16 - e) // 40)), min(COT, int((x1 + 16 + e) // 40) + 1))
    hang = range(max(0, int((y0 + 4 - e) // 40)), min(HANG, int((y1 + 19 + e) // 40) + 1))
    return (r * COT + j for r in hang for j in cot)


def _vet_lan(san, c, nl, x, y, v, giu, doc, dich, dau, cuoi, tren, now, den):
    """Bao cả quãng căn và chạy dọc làn, kể cả khi phím mới ăn sớm hoặc muộn.
    Giữ cách gom tia cũ (có thể bác dư khi hai đợt cách nhau). Trả tập tia và cờ bác."""
    dc, dr = VEC[giu] if giu is not None else (0, 0)
    troi = v * c["tre_p95"]
    a, b = (x, y) if doc else (y, x)
    da, db = (dc, dr) if doc else (dr, dc)
    # Phím cũ còn đẩy từ chỗ thật. Nếu phải căn, còn phải phanh khi tới đích.
    ngang = [a, a + da * troi, dich]
    if not tren and a != dich:
        ngang.append(dich + (troi if dich > a else -troi))
    doc_lan = [b, b + db * troi, dau, cuoi]
    xs, ys = (ngang, doc_lan) if doc else (doc_lan, ngang)
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    e = nua_o.sai_so(v, nl)
    tia = _tia(san, _o_quet(x0, x1, y0, y1, e), now, den)
    if not tia: return tia, False
    if not c["sat_tia"] or nua_o.dinh(x, y, tia, v, nl): return tia, True
    mx = _moc(x0, x1, (-16, 16), e)
    my = _moc(y0, y1, (4, 19), e)
    return tia, any(nua_o.dinh(px, py, tia, v, nl) for px in mx for py in my)


def _cung_luc(san, A, B, now, den):
    """VÒNG 3: có lúc nào trong [now, den] một ô của A và một ô của B CÙNG đang có tia (hai khoảng giờ chồng nhau) -> bool"""
    ka = [(max(a, now), min(b, den)) for q in A if 0 <= q < N for a, b in san.khoang[q] if b > now and a < den]
    if not ka: return False
    return any(max(a, a2) < min(b, b2) for q in B if 0 <= q < N for a2, b2 in san.khoang[q] if b2 > now and a2 < den for a, b in ka)


def _vet_gio(san, c, nl, x, y, v, giu, doc, dich, dau, cuoi, tren, now, den, chay=True, mc_gan=False, hep=False):
    """VÒNG 3 (dno.tia_that, 22/12/2026; người dùng: "một cột có tia vẫn an toàn"): như _vet_lan nhưng CẮT cửa sổ [now, den] theo giờ bắt đầu / tắt của từng đợt tia.
    Mỗi khúc chỉ xét chỗ thân CÓ THỂ ở trong khúc đó, với các tia CÓ MẶT trong khúc: hai đợt tia không cùng lúc thì không cộng chồng; tia tới lúc thân đã qua thì không tính.
      - trục lệch (ngang của đường cột / dọc của đường hàng): cả quãng căn + trôi phím cũ + phanh (như _vet_lan), mọi khúc.
      - trục chạy (chay=True): từ dau về phía cuoi. Xa nhất = tốc cao (max(1,05 v, v + 10)) x thời gian + trôi, không quá cuoi (bao cả cửa sổ = bao của _vet_lan); gần nhất = dau (thân có thể còn đứng ở chỗ cũ).
        (mc_gan: gần nhất = 0,9 v x (thời gian - trễ S), S = tre_p95 + nhip_dai + thời gian căn ngang: bỏ chỗ thân chắc đã qua. Mặc định TẮT: làm SAI 4 ca bàn tay cũ, vd hai hàng kề 98 / 113
        nổ lệch 220 ms có lúc cùng cháy; ca mot_cot 64 / 79 đòi nhích ra có biên.)
      - chay=False (đứng lắc trong [dau, cuoi]): cả dải mọi khúc (chỉ bỏ phần cộng chồng hai đợt không cùng lúc).
      - hep (GÓI 1, dno.gio_than): sau lúc CHẮC đã căn xong (trễ nhả phím + một nhịp dài + giờ căn ở 0,9 tốc + phanh) thì trục lệch chỉ còn quanh đích (đã trên làn: chỗ thật), không tính lại quãng căn.
    Thước KHÔNG đổi: nua_o.dinh (256 ở điểm, 316 trong sai số theo tốc) ở mọi mốc đổi dốc của khúc. -> (tập tia cả cửa sổ, cờ bác)"""
    dc, dr = VEC[giu] if giu is not None else (0, 0)
    troi = v * c["tre_p95"]
    a, b = (x, y) if doc else (y, x)
    da, db = (dc, dr) if doc else (dr, dc)
    ngang = [a, a + da * troi, dich]
    if not tren and a != dich:
        ngang.append(dich + (troi if dich > a else -troi))
    l0, l1 = min(ngang), max(ngang)
    doc_lan = [b, b + db * troi, dau, cuoi]
    xs, ys = ((l0, l1), (min(doc_lan), max(doc_lan))) if doc else ((min(doc_lan), max(doc_lan)), (l0, l1))
    e = nua_o.sai_so(v, nl)
    tia = _tia(san, _o_quet(xs[0], xs[1], ys[0], ys[1], e), now, den)
    if not tia: return tia, False
    if not c["sat_tia"]: return tia, True
    moc = sorted({now, den} | {t for q in tia for ks in san.khoang[q] for t in ks if now < t < den})
    vh = max(1.05 * v, v + 10.0); vl = 0.9 * max(v, 0.0)
    S = c["tre_p95"] + c["nhip_dai"] + (0.0 if tren else abs(a - dich) / max(v, 60.0))
    huong = 1.0 if cuoi > b else -1.0 if cuoi < b else 0.0; L = abs(cuoi - b)
    t_can = c["tre_p95"] * 2 + c["nhip_dai"] + (0.0 if tren else (abs(a - dich) + abs(da) * troi) / max(vl, 60.0))
    if hep and now + t_can < den: moc = sorted({*moc, now + t_can})
    for t0, t1 in zip(moc, moc[1:]):
        ds = _tia(san, tia, t0, t1)
        if not ds: continue
        if chay and huong:
            u0, u1 = t0 - now, t1 - now
            far = vh * u1 + troi; near = min(L, max(0.0, vl * (u0 - S))) if mc_gan else 0.0      # mc_gan (dno.tia_gan, mặc định TẮT): bỏ chỗ thân chắc đã qua; tắt = thân có thể còn ở bất kỳ đâu từ chỗ đứng (bàn tay: ca 98 / 113, mot_cot 64 / 79)
            far = min(far, L)                                                # không trôi quá cuoi: giữ đúng bao của _vet_lan (thêm trôi làm hai_tia TĂNG trên phát lại lô 23)
            p = [b + huong * near, b + huong * far]
            if u0 <= c["tre_p95"] + c["nhip_dai"]: p += [b, b + db * troi]
            d0, d1 = min(p), max(p)
        else:
            d0, d1 = min(doc_lan), max(doc_lan)
        e0, e1 = (l0, l1) if not hep or t0 - now < t_can - 1e-9 else (min(a, a + da * troi), max(a, a + da * troi)) if tren else (dich, dich)
        x0, x1, y0, y1 = (e0, e1, d0, d1) if doc else (d0, d1, e0, e1)      # trục lệch: cả quãng căn + trôi + phanh ở MỌI khúc (thu hẹp sau lúc căn xong làm SAI ca bàn tay "hai hàng kề 98 / 113")
        if any(nua_o.dinh(px, py, ds, v, nl) for px in _moc(x0, x1, (-16, 16), e) for py in _moc(y0, y1, (4, 19), e)): return tia, True
    return tia, False


def thoat_doc(san, c, nl, x, y, o, v, giu, hy, now):
    """Chạy thoát khác với đứng chịu tia. Chỉ xét tia có thể tới khi thân đi qua.
    Nếu đảo phím dọc, xét cả quãng trôi và thời gian phải chạy bù."""
    troi = v * c["tre_p95"] if giu != hy else 0.0
    y0 = y + VEC[giu][1] * troi
    y1 = tam_px(o[-1])[1]
    if not san.doan([(x, y), (x, tam_px(o[1])[1])], now)[0]: return False
    if not san.doan([(x, y), (x, y0), (x, y1)], now)[0]: return False
    # Cắt đoạn ở từng giờ bắt đầu / tắt tia. Tới cùng một điểm có thể
    # chậm 2 * troi / v vì phải đi ngược lại quãng vừa trôi.
    e = nua_o.sai_so(v, nl)
    den = now + (abs(y1 - y) + 2 * troi) / v
    o_tia = _tia(san, _o_quet(x, x, min(y0, y1), max(y0, y1), e), now, den)
    moc = sorted({now, den} | {t for j in o_tia for ks in san.khoang[j] for t in ks if now < t < den})
    for a, b in zip(moc, moc[1:]):
        tia = _tia(san, o_tia, a, b)
        if not tia: continue
        p = y + VEC[hy][1] * max(-troi, (a - now) * v - 2 * troi)
        q = y + VEC[hy][1] * min(abs(y1 - y), (b - now) * v)
        if any(nua_o.dinh(x, py, tia, v, nl) for py in _moc(min(p, q), max(p, q), (4, 19), e)): return False
    return True


def lan_doc(san, c, nl, x, y, v, o, sau, now, cho=(), tra=None, s_cu=None, lech=6.0, giu=None):
    """quãng chạy DỌC qua các ô o (cùng cột, o[0] = ô đang đứng; sau = ô rẽ sau quãng | None) -> (x mục tiêu, phía s, "") | (None, 0, lý do không đi được).
    Hai phía cùng qua được thì lấy: phía đang đi (khỏi đổi qua lại) > phía cột bên KHÔNG có đợt tia nào > phía gần chỗ đang đứng"""
    i0 = o[0]; cx, cy = tam_px(i0); ex, ey = x - cx, y - cy; cot = i0 % COT; D = c["dx"]; tra = c["tra"] if tra is None else tra
    re = 0 if sau is None else max(-1, min(1, sau % COT - o[-1] % COT)); ly = "cho_hep"; ung = []
    y1 = tam_px(o[-1])[1]
    if not all(mo(san, cho, q) for q in o[1:]): return None, 0, "het_lan"
    for s in (-1, 1):
        if not 0 <= cot + s < COT: continue
        ben = [q + s for q in o] + ([i0 + COT + s] if ey > 1.0 and i0 + COT < N else [])
        if not all(mo(san, cho, q) for q in ben): ly = "het_lan" if ly == "cho_hep" else ly; continue
        if them_px(ex, s * D, re, lech) > tra + 1e-6 and not (s == s_cu and c["dx_giu"][0] <= ex * s <= c["dx_giu"][1]): ly = "di_vong"; continue
        tren = c["dx_giu"][0] <= ex * s <= c["dx_giu"][1]
        den = now + (abs(y1 - y) + abs(ex - s * D)) / max(v, 60.0) + c["xa"]
        tia, bac = _vet_lan(san, c, nl, x, y, v, giu, True, cx + s * D, y, y1, tren, now, den)
        if bac:
            ly = "hai_tia" if any(q % COT == cot for q in tia) and any(q % COT != cot for q in tia) else "lich_no"; continue
        # Tia ở phía đang rời vẫn phải qua thước, nhưng không tính là tia bên đích.
        ung.append((s != s_cu, any(q % COT == cot + s for q in tia), abs(ex - s * D), s))
    if not ung: return None, 0, ly
    s = min(ung)[3]; return cx + s * D, s, ""


def lan_ngang(san, c, nl, x, y, v, o, sau, now, cho=(), tra=None, dy_cu=None, lech=6.0, giu=None):
    """quãng chạy NGANG qua các ô o (cùng hàng) -> (y mục tiêu, dy, "") | (None, 0, lý do). Chỉ có đường lệch XUỐNG (lệch lên phải ~30 px, bom đã sang hàng trên)"""
    i0 = o[0]; cx, cy = tam_px(i0); ex, ey = x - cx, y - cy; hang = i0 // COT; tra = c["tra"] if tra is None else tra
    if hang + 1 >= HANG: return None, 0, "cho_hep"
    if not all(mo(san, cho, q) for q in o[1:]): return None, 0, "het_lan"
    if not all(mo(san, cho, q + COT) for q in o): return None, 0, "het_lan"
    if any(san.sach_tu[q + COT] >= now for q in o): return None, 0, "lich_no"      # lệch xuống quá 9 px là sân coi mình chịu tia của hàng DƯỚI (San.o_trung): hàng dưới còn đợt tia nào, dù xa, thì cửa duyet_di sẽ bác bước hạ xuống -> khỏi thử
    re = 0 if sau is None else max(-1, min(1, sau // COT - o[-1] // COT)); ly = "di_vong"
    x1 = tam_px(o[-1])[0]
    for d in sorted(c["dy"], key=lambda d: d != dy_cu):
        if them_px(ey, d, re, lech) > tra + 1e-6 and not (d == dy_cu and abs(ey - d) <= c["dy_giu"]): continue
        den = now + (abs(x1 - x) + abs(ey - d)) / max(v, 60.0) + c["xa"]
        tia, bac = _vet_lan(san, c, nl, x, y, v, giu, False, cy + d, x, x1, abs(ey - d) <= c["dy_giu"], now, den)
        if bac:
            ly = "hai_tia" if any(q // COT == hang for q in tia) and any(q // COT != hang for q in tia) else "lich_no"; continue
        return cy + d, d, ""
    return None, 0, ly


# ---------------------------------------------------------------- ĐIỂM NỬA Ô (người dùng 22/12/2026 ~06:10, CHOT mục 4 "CÁCH ĐI NỬA Ô ĐƠN GIẢN")
# "đi nửa ô chỉ khác điểm đứng của ô thôi mà vẫn ở ô đó, vẫn move kiểu bình thường". Đường theo ô (San.tim2), việc, đích giữ nguyên; chỉ đổi ĐIỂM NHẮM trong ô.
# Não: NaoPro._huong_diem (thay _huong_nc khi bật). Công tắc: thong_so_pro.json nua_o.diem_nua_o (cần duong_nang_cao bật: dùng chung số dnc); số riêng: nua_o.dno đè DNO.
DNO = {
    "co_vong": False,                 # true: đi TỚI ô nối (vòng nối đang chạy) cũng nhắm điểm nửa ô; canh bấm trong ô nối, thả lệch thì vẫn như cũ. False = có vòng là đi như cũ.
                                      # Vòng 1 để false (trận giả: vòng xong 7 so với 16). Vòng 2 (thong_so_pro.json) BẬT cùng ve_noi + luon_viec: vòng xong 12 so với 10 khi tắt (bàn giao mục Vòng 2)
    "thong_tha": ["cho"],             # việc được tốn tới dnc.tra_thong_tha px (kể cả bấm căn giữa quãng) để vào điểm nửa ô, khi đứng chỗ sạch, ngoài pha farm. Việc khác: dnc.tra = 2 px,
                                      # tức chỉ chọn phía / điểm KHÔNG làm đường dài thêm ("vẫn move kiểu bình thường"; bàn tay 1a: tốn 18 px cho việc múa thì chậm 6 nhịp)
    "luon": True,                     # VÒNG 2 (người dùng 22/12 ~06:40: muốn > 90 %, "chỉ khác điểm đứng của ô"): ngoài pha farm, đứng chỗ sạch thì LUÔN nhắm điểm nửa ô (tốn tới tra_luon px,
                                      # được bấm căn giữa quãng). Chỉ áp khi đi. Đứng chờ luôn theo dung_viec.
    "luon_viec": ["cho", "nhat"],     # việc được tốn tra_luon px (việc khác: 2 px, chỉ chọn phía không làm đường dài thêm); None = mọi việc.
                                      # Trận giả 22/12 (4 lượt): mọi việc -> trên đường ~50 %, bom 108, vòng xong 5; chỉ cho + nhặt -> ~44 %, bom 113, vòng xong 12; bản vòng 1: 27 %, 133, 16
    "tra_luon": 40.0,                # px được đi thêm khi luon (40 = không giới hạn thực tế: lệch tối đa 17 + 17)
    "ve_noi": 0.4,                    # s: đang có vòng nối (co_vong) mà còn ít hơn ngần này tới giờ bấm quả kế thì về cách đi cũ (giờ tới / giờ bấm của vòng tính theo cách cũ)
    "nhin": 3,                        # số ô nhìn trước dọc quãng (kể cả ô đang đứng) phải có làn bên / làn dưới trống; xa hơn thì tới gần mới xét (cũ: cả quãng, thiếu 1 ô là bỏ)
    "dung_viec": ["cho"],             # việc mà lúc ĐỨNG CHỜ trong ô thì đứng ở điểm nửa ô (đường cột, lắc dọc). Nhặt và farm đứng như cũ.
    "dy_san": 8.0,                    # px lệch xuống khi hàng dưới còn đợt tia ở XA (ngoài cửa sổ giờ): San.o_trung vẫn coi thân ở ô mình / kẽ (< 9), cửa duyet_di không coi là bước vào hàng dưới
    "dy_san_giu": [6.6, 8.9],         # px: lệch xuống trong khoảng này coi như đã trên đường (trường hợp dy_san)
    "tru": False,                     # CHỖ TRÚ nửa ô khi né (NaoPro / SanDiem): ô có tia mà điểm lệch xuống / lệch ngang qua thước thì coi là chỗ trú
    "tru_dy": 12.0, "tru_dx": 17.0,   # px: điểm trú lệch xuống (tia ngang chỉ hàng mình) / lệch ngang (tia dọc chỉ cột mình: thước 256 thường bác)
    # ---- NỚI LUẬT sau lô 21 (người dùng 22/12/2026 ~09:15 + bàn tiếp ~10:35 chọn (A), CHOT mục 4; đề bài tai_lieu/de_bai/agent_noi_luat_nua_o.md). Tắt cả ba = y hệt 69a8198
    "ca_duong": True,                 # ĐIỀU 1 (A): chọn làn theo CẢ ĐƯỜNG (px_ca_duong: px đi thêm của cả đường so với đi giữa ô cả đường, làn các quãng sau chọn tốt nhất) thay them_px từng quãng;
                                      # ưu tiên phương án không tốn, còn tốn thì ngoài pha farm vẫn đi (bỏ giới hạn); đứng chờ trên làn với mọi việc (trừ dung_khong) ngoài pha farm. Pha farm: chỉ khi không tốn
    "px_du": 0.3,                     # s: ô đang đứng CHƯA sạch thì px được đi thêm = (kq.du(đích) - px_du) x tốc (giữ dư của đường né); ô sạch: tra_luon
    "dung_khong": ["nhat", "farm"],   # việc vẫn đứng như cũ khi ca_duong bật (nhặt: lệch ngang 15-21 px mới 2 mẫu nhặt; farm: như cũ)
    "vong_mem": True,                 # ĐIỀU 2: có vòng nối vẫn nhắm nửa ô (như co_vong) nhưng MỀM: chỉ tốn thêm px khi vẫn tới ô nối trước giờ bấm (kh.tha) noi_du giây;
                                      # không kịp thì đi giữa ô như cũ (ghi "noi_giua"). Ở ô nối / còn < ve_noi giây: như cũ (ghi "co_vong")
    "noi_du": 0.1,                    # s: giờ tới ô nối theo đường + px đi thêm / tốc phải sớm hơn giờ bấm ít nhất ngần này
    "mot_cot": True,                  # ĐIỀU 3: chỉ CỘT MÌNH có tia (không tia nào ở cột khác): giữ đường cột ở lệch mot_dx (xa tia hơn 17), không về giữa (ghi pro_duong_mot_cot)
    "mot_dx": 19.5, "mot_tol": 0.5,   # px: điểm giữ + biên phía trong (19,0: thân trên cột mình 255 px² < 256; xê 4 px còn 315 < 316). Ra phía ngoài (trôi) chỉ bớt chồng
    "mot_e": 1.0,                     # px (SỬA ĐIỀU 3, người dùng ~10:45: "vẫn coi là an toàn và được move ở đường đó"): trên đường phía sạch, trục lệch không đổi khi chạy song song,
                                      # nên chỉ xê mot_e px về phía tia rồi so chuẩn dính 316 (không 256 ở điểm, không sai số 3-4 px theo tốc). 17 px: 285 + 15 = 300 < 316; đi ngang sát hơn 16 px là bác
    "tre_viec": ["mua", "noi"],       # (lượt 3) ca_duong, KHÔNG có vòng nối: chỉ các việc có hẹn giờ này mới chặn căn qua tâm làm trễ ô đầu (tre_re; có vòng: mọi việc như cũ).
                                      # Lượt 2 chặn mọi việc: phát lại lô 21 tụt nhịp muốn đi nửa ô 35-41 % -> 26-33 %. Cảnh 232433 giây 94,94 (hết đường) là việc múa: vẫn chặn
    # ---- VÒNG 2 (sau lô 22)
    "quet_chung": True,               # SỬA SAU SOI 2 #1: quét phím cuối gần tia ở MỌI làn (NaoPro._diem_chot_huong + nhịp nhẹ); false = chỉ mot_cot / mot_hang như trước
    "giu_diem_cuu": True,             # SỬA SAU SOI 2 #7: cứu nguy tới điểm rồi thì giữ, duyệt trôi trước khi đảo (NaoPro._giu_diem_cuu); đọc cả khi tắt diem_nua_o (nua_o.dno của thong_so_pro.json)
    "re_lan": 2,                      # SỬA SAU SOI 2 #3 (vong_mem): số lần đổi trục tính thêm cho vào + ra làn khi ước giờ tới hộp bấm (mỗi lần 2 x tre_p95). Số ước, chưa đo
    "toc_quet": 333.8,                # px/s (SỬA SAU SOI 2 #1): tốc cao nhất đo được ở tốc 10 (sân dùng 319,68); chỉ để quét phím cuối gần tia (quet_phim), không đổi tốc đi
    "tren_nhe": True,                 # nhịp NHẸ duyệt quả hoãn (hoan_nhip_sau) giữ cờ cua.tren_duong của nhịp hoãn (cùng ô): cửa đặt dùng thước bom_chac như nhịp đủ.
                                      # false = như cũ: trận thật (nhịp đủ > tran_dat 2,4 ms nên quả múa / farm gần như luôn qua nhịp nhẹ) không bao giờ bấm được trên đường cột
    # ---- VÒNG 3 (22/12/2026, đề tai_lieu/de_bai/agent_noi_luat_vong3.md; mục người dùng > 75 %). Mỗi khoá false = như 3e840e1
    "tia_that": True,                 # việc 3: lịch nổ của làn xét THEO GIỜ (_vet_gio): chỉ cộng chồng các đợt tia CÙNG LÚC, ở chỗ thân có thể ở lúc đó (tính trôi);
                                      # bỏ luật cửa sổ "cột mình + cột bên cùng có tia trong dung_xa" (hai_tia). Thước nua_o.dinh (256 / 316) không đổi
    "tia_gan": False,                 # việc 3 phần 2 (cần tia_that): bỏ chỗ thân CHẮC đã đi qua (gần nhất = 0,9 v x (t - tre_p95 - nhip_dai - giờ căn)). Mặc định TẮT: trái 3 ca bàn tay cũ
                                      # ("hai hàng kề 98 / 113", "chạy phải về 98", mot_cot 64 / 79: đồng hồ bàn tay đứng yên, ca đòi bác theo cả cửa sổ). Bật phải Claude chính duyệt đổi ca
    "het_gan": None,                  # việc 4: làn bên / hàng dưới chỉ đòi trống ở ô đang đứng + ô kế (nhìn 2 thay nhin 3): đi nửa ô tới ô trước chỗ hẹp rồi mới về giữa. None = tắt với luật cũ, bật với gio_than; false = tắt cả hai.
                                      # Mặc định TẮT: trái 3 ca bàn tay cũ (1c, "ô chéo thứ ba bị bịt", "thùng chặn hai làn bên ở hàng 7") vốn đòi về giữa trước 1 ô; muốn bật phải Claude chính duyệt đổi ca
    # ---- GÓI 1 TƯ DUY NỬA Ô (22/12/2026 tối, người dùng duyệt ~22:20; tai_lieu/thiet_ke/tu_duy_nua_o_di_ne.md mục 4 + 11; đề tai_lieu/de_bai/agent_nua_o_goi1.md).
    # Chỉ ngoài pha farm. Cả bốn công tắc false = y hệt d54584d (não 201a5d6). gio_than cần ca_duong + tia_that, hen_khi_noi cần vong_mem: tắt công tắc nền thì luật mới cũng thôi
    "cham_thoat": False,              # việc "cham": ô mình sắp nổ thì theo đường ra (thong_so_pro.json BẬT; NaoPro._huong0). Cần du_vao
    "gio_than": False,                # LUẬT 2 + 3 + 4: khe tính theo GIỜ THÂN CÓ MẶT (_vet_gio cắt đúng mốc bật / tắt tia, chỉ xét chỗ thân có thể ở lúc đó), bỏ cửa sổ dài xa 0,6 / dung_xa 1,0 s.
                                      # Biên px KHÔNG bỏ (soi Codex 22/12 mục 1.1, 1.2): < 256 tại điểm, < 316 khi xê 3-4 px hai trục, quét cả trôi + phanh. Khe chỉ đòi trống ở ô đang đứng + ô kế.
                                      # Chọn khe và bấm phím hỏi CÙNG một thước phím (NaoPro._phim_duoc)
    "sau_gio": 0.2,                   # s nhìn thêm sau lúc thân chạy xong quãng (rẽ ra + biên giờ nổ)
    "dung_gio": 0.6,                  # s nhìn trước khi ĐỨNG chờ ở khe (kịp căn + 0,3 s dư + trễ phím)
    "du_vao": 0.3,                    # s, LUẬT 3 + 6: ô đang đứng chưa sạch mà phải VÀO khe mới (hay đổi đường) thì dư của đường tới đích phải >= giờ vào khe + ngần này; đang ở trên khe thì không đòi
    "hen_khi_noi": False,             # LUẬT 5 (sửa theo soi 5.1: _dat_vong bấm quả nối với MỌI việc): hẹn nối lái thân khi việc là "noi" / đích là ô nối, HOẶC đã bấm quả 1, HOẶC sắp đến hạn
                                      # (giờ tới hộp bấm gồm rẽ + trôi: đi khe còn dư < hen_du mà đi giữa ô thì kịp). Hẹn xa hơn, hay đi giữa ô cũng không kịp, thì không lái (đi khe như không có hẹn)
    "hen_du": 0.15,                   # s: = vào khe + ra khe ở tốc 10 (2 x 17 px) + ~40 ms
    "khe_hang_11": False,             # khe HÀNG thấp dy_khe px (giữa dải chịu được tia hàng mình 6,2-16) thay 8,5 / 11,5. Hàng dưới phải sạch lúc thân ở đó (thước như trên)
    "dy_khe": 11.0,
    "duong_co_khe": False,            # LUẬT 6: trong các đường CÙNG SỐ BƯỚC tới cùng đích, lấy đường ít bước không có khe nhất (duong_co_khe); đích, số bước, giờ tới giữ nguyên
    "duong_toi_da": 12,               # số bước: đường dài hơn thì không xét
}


def quang_duong(duong, i0):
    """đường theo ô -> [(trục 0 ngang | 1 dọc, [ô của quãng, ô đầu = ô rẽ / ô đang đứng])] các quãng thẳng nối tiếp (bỏ ô lặp = chờ tại chỗ; dừng ở bước không liền kề)"""
    o = [i0] + [p[0] for p in duong]; o = [o[0]] + [b for a, b in zip(o, o[1:]) if b != a]; ra = []; k = 0
    while k < len(o) - 1:
        d = o[k + 1] - o[k]
        if d not in (1, -1, COT, -COT) or (abs(d) == 1 and o[k + 1] // COT != o[k] // COT): break
        j = k + 1
        while j + 1 < len(o) and o[j + 1] - o[j] == d and (abs(d) != 1 or o[j + 1] // COT == o[k] // COT): j += 1
        ra.append((1 if abs(d) == COT else 0, o[k:j + 1])); k = j
    return ra


def _chuoi(dau, ds, cuoi):
    """tổng |Δ| nhỏ nhất trên một trục: từ toạ độ dau, lần lượt qua một làn của mỗi quãng (ds = [các toạ độ được]), rồi tới cuoi (None = dừng ở làn cuối)"""
    tot = {dau: 0.0}
    for lan in ds: tot = {L: min(v + abs(L - p) for p, v in tot.items()) for L in lan}
    return min(v + (abs(p - cuoi) if cuoi is not None else 0.0) for p, v in tot.items())


def px_ca_duong(san, cho, c, duong, i0, x, y, lan0=None, dy=(8.5,)):
    """ĐIỀU 1 (A, người dùng 22/12 ~10:35: "chỉ đơn giản là về thuật toán tìm đường chứ vốn dĩ nó cũng không tốn hơn move giữa ô gì cả hoặc ít"): quãng đầu chạy ở làn lan0
    (x của đường cột / y của đường hàng; None = quãng đầu cũng chọn tốt nhất), các quãng sau chọn làn tốt nhất (cột: giữa / ±dx nếu làn bên trống cả quãng; hàng: giữa / lệch xuống dy nếu hàng dưới trống)
    -> (px đi CẢ ĐƯỜNG theo làn, px đi cả đường giữa ô). Hai trục tách nhau: x chỉ đổi ở quãng dọc, y ở quãng ngang. Đích: toạ độ giữa ô theo trục còn lại."""
    giua, f = bang_px(san, cho, c, duong, i0, x, y, dy)
    return f(lan0), giua


def bang_px(san, cho, c, duong, i0, x, y, dy=(8.5,), toi_da=6):
    """như px_ca_duong nhưng dựng bảng làn MỘT lần cho cả nhịp (não gọi cho nhiều làn ứng viên) -> (px đi giữa ô cả đường, hàm(làn quãng đầu | None) -> px cả đường).
    Chỉ xét toi_da quãng đầu (đường dài hơn: phần sau như đi giữa ô ở cả hai cách, không đổi hiệu)."""
    qs = quang_duong(duong, i0)[:toi_da]
    if not qs:
        def f0(lan0=None, _=None): return 0.0
        return 0.0, f0
    xs, ys, gx, gy = [], [], [], []; dau = qs[0][0]
    for k, (truc, o) in enumerate(qs):
        cx, cy = tam_px(o[0])
        if truc:
            xs.append([cx] + [cx + s * c["dx"] for s in (-1, 1) if 0 <= o[0] % COT + s < COT and all(mo(san, cho, q + s) for q in o)]); gx.append([cx])
        else:
            ys.append([cy] + ([cy + d for d in dy] if o[0] // COT + 1 < HANG and all(mo(san, cho, q + COT) for q in o) else [])); gy.append([cy])
    ex, ey = tam_px(qs[-1][1][-1]); cx_, cy_ = (None, ey) if qs[-1][0] == 1 else (ex, None)
    giua = _chuoi(x, gx, cx_) + _chuoi(y, gy, cy_)
    co_y = _chuoi(y, ys, cy_) if dau else None; co_x = _chuoi(x, xs, cx_) if not dau else None      # trục KHÔNG chứa quãng đầu: không phụ thuộc làn đang xét
    def f(lan0=None, _=None):
        if lan0 is None: return _chuoi(x, xs, cx_) + _chuoi(y, ys, cy_)
        if dau: return _chuoi(x, [[lan0]] + xs[1:], cx_) + co_y
        return co_x + _chuoi(y, [[lan0]] + ys[1:], cy_)
    return giua, f


def thong_so_diem(nl):
    """khối nua_o đã gộp -> dict số điểm nửa ô | None (tắt). Cần cả duong_nang_cao (số dnc dùng chung)"""
    if not nl.get("diem_nua_o") or not nl.get("duong_nang_cao"): return None
    return {**DNO, **{k: v for k, v in (nl.get("dno") or {}).items() if not k.startswith("_")}}


def lan_doc_diem(san, c, nl, x, y, v, o, sau, now, cho=(), tra=None, s_cu=None, lech=6.0, giu=None, nhin=3, mot=None, px_f=None, tg=None, gt=None, thu=None):
    """Làn bên sạch chỉ cần trống ở `nhin` ô đầu. Nếu có tia trong quãng quét, đòi trống
    suốt quãng như lan_doc và thử trượt khi bom mới bịt bước tới.
    px_f (ĐIỀU 1 A) = hàm(x làn) -> px đi thêm của CẢ ĐƯỜNG (px_ca_duong) thay them_px từng quãng; chọn phía: không tốn (<= dnc.tra) trước, rồi ít px hơn, rồi như cũ.
    mot (ĐIỀU 3) = số dno | None: thước bác vì tia CHỈ ở cột mình thì thử giữ đường ở lệch mot_dx (mot_cot) -> (x, s, "mot_cot").
    tg (VÒNG 3, dno.tia_that) = số dno | None: lịch nổ xét theo GIỜ (_vet_gio: chỉ tia cùng lúc, chỗ thân có thể ở lúc đó), bỏ luật cửa sổ "cột mình và cột bên cùng có tia trong dung_xa".
    gt (GÓI 1 LUẬT 2, dno.gio_than) = số dno | None: cửa sổ nhìn chỉ tới lúc thân chạy xong quãng + sau_gio (không còn xa / dung_xa), bỏ chỗ thân chắc đã qua; thước px giữ nguyên.
    thu(X, s, trên, đã ở khe) (LUẬT 3 + 4) = thước PHÍM của chỗ bấm; "đã ở khe" = chỉ nhích ra xa tia, không phải vào khe mới nên luật 3 không cấm: chỗ chọn chỉ nhận làn mà chỗ bấm cũng cho (lý do phim_chay)."""
    i0 = o[0]; cx, cy = tam_px(i0); ex, ey = x - cx, y - cy; cot = i0 % COT; D = c["dx"]; tra = c["tra"] if tra is None else tra
    vet = _vet_gio if tg is not None else _vet_lan
    gan = o[:max(2, nhin)]
    if len(gan) < len(o) and not all(mo(san, cho, q + s) for q in o for s in (-1, 1) if 0 <= q % COT + s < COT): sau = None      # quãng còn ô bị chặn phía xa: tới đó phải về giữa, không tính rẽ
    re = 0 if sau is None else max(-1, min(1, sau % COT - o[-1] % COT)); ly = "cho_hep"; ung = []; ung_mot = []
    y1 = tam_px(o[-1])[1]
    if not all(mo(san, cho, q) for q in o[1:]): return None, 0, "het_lan"
    for s in (-1, 1):
        if not 0 <= cot + s < COT: continue
        ben = [q + s for q in gan] + ([i0 + COT + s] if ey > 1.0 and i0 + COT < N else [])
        if not all(mo(san, cho, q) for q in ben): ly = "het_lan" if ly == "cho_hep" else ly; continue
        tp = them_px(ex, s * D, re, lech) if px_f is None else px_f(cx + s * D)
        if tp > tra + 1e-6 and not (s == s_cu and c["dx_giu"][0] <= ex * s <= c["dx_giu"][1]): ly = "di_vong"; continue
        tren = c["dx_giu"][0] <= ex * s <= c["dx_giu"][1]
        # ĐIỀU 1 (A): phía phải tốn thêm px (bỏ giới hạn) thì nhìn lịch nổ xa hơn (dung_xa thay xa): không chịu tốn px để chen vào giữa hai cột sắp nổ (ca 1b)
        den = now + (abs(y1 - y) + abs(ex - s * D)) / max(v, 60.0) + (gt["sau_gio"] if gt else c["dung_xa"] if px_f is not None and tp > c["tra"] + 1e-6 else c["xa"])
        if px_f is not None:                                                  # ĐIỀU 1 (A): cột mình VÀ cột bên phía s cùng có tia trong dung_xa giây thì không vào đường giữa hai cột đó (dù tia tới sau lúc chạy xong)
            d2 = den if gt else now + (abs(y1 - y) + abs(ex - s * D)) / max(v, 60.0) + c["dung_xa"]
            if tg is None:
                if _tia(san, o, now, d2) and _tia(san, [q + s for q in o], now, d2): ly = "hai_tia"; continue
            elif not gt and _cung_luc(san, o, [q + s for q in o], now, d2): ly = "hai_tia"; continue      # VÒNG 3 (tia_that): chỉ khi hai cột CÙNG LÚC cháy (hai khoảng giờ chồng nhau) trong cửa sổ
        tia, bac = vet(san, c, nl, x, y, v, giu, True, cx + s * D, y, y1, tren, now, den, **({"mc_gan": bool(tg.get("tia_gan") or gt), "hep": bool(gt)} if tg is not None else {}))
        X = cx + s * D
        if bac:
            Xm = None
            if mot is not None and tia and all(q % COT == cot for q in tia) and all(mo(san, cho, q + s) for q in o):
                Xm = mot_cot(san, c, nl, mot, x, y, v, giu, s, i0, [y, y + (VEC[giu][1] * v * c["tre_p95"] if giu is not None else 0.0), y1], now, den)
            if Xm is None:
                ly = "hai_tia" if any(q % COT == cot for q in tia) and any(q % COT != cot for q in tia) else "lich_no"; continue
            X = Xm; tren = mot["mot_dx"] - mot["mot_tol"] <= ex * s < O_PX / 2
            tia = _tia(san, _o_quet(min(x, X), max(x, X), min(y, y1), max(y, y1), nua_o.sai_so(v, nl)), now, den)
        tia_ben = any(q % COT == cot + s for q in tia)
        if tia_ben and not all(mo(san, cho, q + s) for q in o[len(gan):]):
            ly = "het_lan"; continue
        # Chỉ giả lập bom mới trong bước kế và phần trôi của phím cũ.
        # Tia muộn hơn vẫn qua _vet_lan và kiểm chỗ bịt xa ở trên.
        tia_truot = _tia(san, tia, now, now + c["nhip_dai"] + c["tre_p95"]) if tia else ()
        if tia_truot:
            di_dung, = nap_mon("di_dung")
            troi = v * c["tre_p95"]
            # ĐIỀU 3 (mot_cot): trên đường phía sạch là an toàn theo chuẩn dính 316 (xê mot_e px về phía tia), không theo 256 ở điểm
            dinh = (lambda px, py, ds: nua_o.dinh(px, py, ds, v, nl)) if X == cx + s * D else (lambda px, py, ds: nua_o.chong(px - s * mot["mot_e"], py, ds) >= nl["dt_dinh"])
            # Phím còn giữ có thể ép vào bom vừa hiện, kể cả khi đường đã tìm lại.
            if giu is not None and dinh(*di_dung.diem_truot(san, x, y, giu, troi, now), tia_truot):
                return None, 0, "het_lan"
            if tia_ben or X != cx + s * D:
                # Sang nhịp sau, phím dọc này đã là phím cũ. Thử ở vị trí gần
                # tâm nhất có thể tới trước mẫu kế, không sửa sân thật.
                bit = SimpleNamespace(luoi=san.luoi, khoang=san.khoang, bong=san.bong | {o[1]})
                hy = 2 if y1 > y else 3
                dr = VEC[hy][1]
                q = min(v * c["nhip_dai"], max(0, dr * (cy - y)))
                p = di_dung.diem_truot(bit, x if tren else X, y + dr * q,
                                       hy, v * c["nhip_dai"] - q + troi, now)
                if dinh(*p, tia_truot):
                    ly = "het_lan"; continue
        if X != cx + s * D: ung_mot.append((s != s_cu, abs(ex - s * mot["mot_dx"]), s, X)); continue
        if gt:                                                               # cột bên có tia trong cửa sổ cũ (chưa tới lúc thân ở đó) thì phía sạch được ưu tiên: bom nổ lây sớm hơn lịch vẫn không thành hai cột cùng cháy
            ung.append((not tren and bool(_tia(san, [q + s for q in o], now, den - gt["sau_gio"] + c["xa"])), tp > c["tra"] + 1e-6, round(tp / 4.0), s != s_cu, tia_ben, abs(ex - s * D), s)); continue
        ung.append(((s != s_cu, tia_ben) if px_f is None else (tp > c["tra"] + 1e-6, round(tp / 4.0), s != s_cu, tia_ben)) + (abs(ex - s * D), s))
    if not ung:
        for z in sorted(ung_mot):
            if thu is None or thu(z[3], z[2], mot["mot_dx"] - mot["mot_tol"] <= ex * z[2], c["dx_giu"][0] <= ex * z[2]): return z[3], z[2], "mot_cot"
            ly = "phim_chay"
        return None, 0, ly
    for *_, s in sorted(ung):
        if thu is None or thu(cx + s * D, s, c["dx_giu"][0] <= ex * s < O_PX / 2): return cx + s * D, s, ""
    return None, 0, "phim_chay"


def mot_cot(san, c, nl, mc, x, y, v, giu, s, i0, ys, now, den):
    """ĐIỀU 3, đường CỘT: chỉ CỘT MÌNH có tia -> x mục tiêu (lệch mot_dx về phía s) | None. Xem mot_lan"""
    return mot_lan(san, c, nl, mc, x, y, v, giu, True, s, i0, ys, now, den, mc["mot_dx"])


def mot_lan(san, c, nl, mc, x, y, v, giu, doc, s, i0, dai, now, den, muc):
    """ĐIỀU 3 (người dùng 22/12/2026 ~09:15 + SỬA ~10:45, nguyên văn: "không phải đứng yên và vẫn coi là an toàn và được move ở đường đó"):
    chỉ đường của MÌNH có tia trong cửa sổ [now, den] (doc: cột của i0, lệch ngang về phía s; không doc: hàng của i0, lệch xuống, s = +1), không ô nào của cột / hàng khác có tia
    (cột bên, nhánh ngang của bom trong cột mình: hai đường, trả None) -> toạ độ mục tiêu trên trục lệch (lệch `muc` về phía sạch) | None.
    Thân ở đường phía sạch thì AN TOÀN: được đứng hoặc đi dọc tiếp trên đường (trục lệch không đổi), không về tâm. Chuẩn dính 316 (nua_o dt_dinh) KHÔNG hạ:
      an_toan(q) = ở lệch q - mot_e (xê thêm mot_e px về phía tia; trục lệch không đổi khi chạy song song nên không dùng sai số theo tốc 3-4 px của thước) thân chồng tia < dt_dinh
      ở mọi mốc dọc đường. Lệch trong cùng thân có thể tới = chỗ thật và chỗ sau quãng trôi của phím đang giữ (v x dnc.tre_p95: đổi phím dọc <-> ngang). Phía ngoài chỉ bớt chồng.
      (1) lệch trong cùng an toàn với MỌI tia của cửa sổ: trả mục tiêu (nhích ra `muc` khi đang ở trong hơn: có biên; không bao giờ căn về phía tia);
      (2) không thì: mép trong (muc - mot_tol) phải an toàn với mọi tia, và quãng vào (căn + tre_p95 + nhip_dai) phải xong trước tia: tia cháy trong quãng đó thì lệch trong cùng phải an toàn."""
    cx, cy = tam_px(i0); cot, hang = i0 % COT, i0 // COT; troi = v * c["tre_p95"]; e = nua_o.sai_so(v, nl); e1 = mc["mot_e"]
    a0 = cx if doc else cy; ex = ((x if doc else y) - a0) * s
    if ex >= O_PX / 2 or (doc and not 0 <= cot + s < COT) or (not doc and hang + 1 >= HANG): return None
    lo = muc - mc["mot_tol"]; T = a0 + s * muc
    dg = (VEC[giu][0] if doc else VEC[giu][1]) * troi * s if giu is not None else 0.0
    q_in = min(ex, ex + dg); q_out = max(ex, ex + dg, muc) + troi
    la, lb = a0 + s * min(q_in, lo), a0 + s * q_out; l0, l1 = min(la, lb), max(la, lb); d0, d1 = min(dai), max(dai)
    x0, x1, y0, y1 = (l0, l1, d0, d1) if doc else (d0, d1, l0, l1)
    tia = _tia(san, _o_quet(x0, x1, y0, y1, e), now, den)
    if not tia or any((q % COT != cot) if doc else (q // COT != hang) for q in tia): return None
    moc = _moc(d0, d1, (4, 19) if doc else (-16, 16), e)
    def an_toan(q, ds):
        L = a0 + s * (q - e1)
        return all(nua_o.chong(L, p, ds) < nl["dt_dinh"] if doc else nua_o.chong(p, L, ds) < nl["dt_dinh"] for p in moc)
    if an_toan(q_in, tia): return T
    if not an_toan(lo, tia): return None
    t1 = now + (0.0 if lo <= ex else (muc - ex) / max(v, 60.0)) + c["tre_p95"] + c["nhip_dai"]
    tia_vao = _tia(san, tia, now, t1)
    if tia_vao and not an_toan(q_in, tia_vao): return None
    return T


def _moc_nha(di, san, x, y, giu, troi, now):
    """(lấy lại từ patch dở của Codex, 22/12) Các điểm NHẢ phím cũ dọc quãng trôi của nó (0 -> troi px, có trượt): hai đầu, mọi ranh ô, tâm ô, ngưỡng trượt
    (hai phía mỗi mốc). Giữa hai mốc liền nhau, điểm cuối vết phím mới tuyến tính theo điểm nhả -> bao các mốc là bao cả họ vết."""
    yield x, y
    if giu is None or troi <= 0: return
    a, b = di.diem_truot(san, x, y, giu, troi, now)
    goc = (a, y) if giu < 2 else (x, b)
    nguong = di.T["truot"]
    for u, w in (goc, (a, b)):
        if (x, y) == (u, w): continue
        ngang = x != u
        lo, hi = sorted((x, u) if ngang else (y, w))
        lech = (-nguong["doc"], nguong["doc"]) if ngang else (-nguong["ngang_len"], nguong["ngang_xuong"])      # phím mới có thể bị chặn / đổi hướng trượt ngay ở ngưỡng
        for i in range(int(lo // O_PX), int(hi // O_PX) + 1):
            for e in (-O_PX / 2, 0, *lech):
                m = (i + 0.5) * O_PX + e
                for p in (m - 1e-7, m, m + 1e-7):
                    if lo <= p <= hi: yield (p, y) if ngang else (x, p)
        yield u, w
        x, y = u, w


def _doan_h(di, san, a, b, h, p0, p1, now):
    """các điểm bao đoạn phím h đi từ p0 tới p1 px tính từ (a, b), có trượt (di_dung.diem_truot gãy khúc 1 lần ở chỗ hết đường thẳng)"""
    if h is None: return [(a, b)]
    i = o_cua(a, b); cx, cy = tam_px(i); dc, dr = VEC[h]; k = max(0.0, -((a - cx) * dc + (b - cy) * dr))
    return [di.diem_truot(san, a, b, h, p, now) for p in {p0, p1} | ({k} if p0 < k < p1 else set())]


def quet_phim(san, c, nl, mc, x, y, v, giu, h, now, nhip, tia=None):
    """PHÍM CUỐI gần tia (SỬA SAU SOI 2 #1 NẶNG, 22/12/2026; trước: chỉ mot_cot / mot_hang, chỉ nối hướng mới từ CUỐI quãng trôi phím cũ).
    Phím cũ `giu` (khác h) được nhả ở BẤT KỲ lúc nào 0 -> tre_p95 (trôi 0 -> v x tre_p95, có trượt), phím h ăn sau đó (chậm tối đa tre_p95), giữ tới hết nhịp
    (nhip = max(dt_mau, nhip_dai) do nơi gọi) rồi trôi thêm tối đa tre_p95 khi nhả. Tốc lấy tốc cao nhất (mc.toc_quet 333,8 px/s, soi 2) cho quãng xa nhất,
    tốc não cho quãng gần nhất. Cắt cửa sổ [now, now + nhip + trôi] theo giờ bắt đầu / tắt của từng đợt tia: mỗi khúc chỉ xét chỗ thân có thể ở TRONG khúc đó
    (bao chữ nhật, xê thêm mot_e px mọi phía) với các tia có mặt trong khúc. Chồng lấy max ở các mốc đổi dốc (_moc): đúng max trên cả chữ nhật.
    tia = [ô] cho sẵn (cứu nguy) thì coi như có mặt suốt cửa sổ. -> (an toàn: chồng < dt_dinh 316, KHÔNG hạ; px² lớn nhất)."""
    tre = c["tre_p95"]; vh = max(v, mc.get("toc_quet", v)); vl = max(0.0, v)
    nhip = max(nhip, c["nhip_dai"])
    doi = giu is not None and giu != h
    dt = nhip + tre * (2 if doi else 1)
    e = mc["mot_e"]
    if tia is None:
        o = [q for q in _o_quet(x, x, y, y, vh * dt + e) if 0 <= q < N]
        khuc = {}
        for q in o:
            for a, b in san.khoang[q]:
                if b > now and a < now + dt: khuc.setdefault((max(a, now), min(b, now + dt)), []).append(q)
        if not khuc: return True, 0.0
        moc = sorted({now, now + dt} | {t for ab in khuc for t in ab})
        doan = []
        for t0, t1 in zip(moc, moc[1:]):
            s = sorted({q for (a, b), qs in khuc.items() if a < t1 and b > t0 for q in qs})
            if s: doan.append((t0 - now, t1 - now, s))
    else:
        if not tia: return True, 0.0
        doan = [(0.0, dt, list(tia))]
    di, = nap_mon("di_dung")
    lon = 0.0
    for t0, t1, s in doan:
        g1 = vh * min(t1, tre) if doi else 0.0                              # phím cũ còn trôi tới đâu trong khúc này
        p0 = vl * max(0.0, min(t0, nhip) - tre)                              # phím mới chắc đã đi ít nhất ngần này (ăn chậm tối đa tre_p95)
        p1 = vh * min(t1, nhip + tre)                                        # và không quá ngần này (giữ hết nhịp + trôi khi nhả)
        pts = [(x, y)] if p0 <= 0 or h is None else []                     # p0 > 0: phím mới chắc đã đi, bỏ chỗ xuất phát / quãng trôi phím cũ khỏi bao
        for a, b in _moc_nha(di, san, x, y, giu if doi else None, g1, now):
            pts += _doan_h(di, san, a, b, h, p0, p1, now) + ([(a, b)] if p0 <= 0 else [])
        x0, x1 = min(z[0] for z in pts), max(z[0] for z in pts); y0, y1 = min(z[1] for z in pts), max(z[1] for z in pts)
        xs = _moc(x0 - e, x1 + e, (-16, 16), 0)
        ys = _moc(y0 - e, y1 + e, (4, 19), 0)
        lon = max(lon, max(nua_o.chong(a, b, s) for a in xs for b in ys))
    return lon < nl["dt_dinh"], lon


def truot_vao_tia(san, c, nl, x, y, v, h, now, tia=None, doi=False):
    """Hướng bị trượt nếu ô phía trước bị bịt và phím h còn trôi vào tia.
    Thử ngay và khi tới ngang tâm trong nhịp tới. Không thêm bom vào sân thật."""
    if h is None: return None
    i = o_cua(x, y)
    if tia is None:
        # Lúc rẽ còn thời gian chờ phím cũ nhả, rồi mới tới bước có thể
        # bị bịt và quãng trôi khi nhả phím mới. Xét sớm để khỏi đảo lại.
        dt = c["nhip_dai"] + c["tre_p95"] * (2 if doi else 1)
        tia = _tia(san, _o_quet(x, x, y, y, v * dt + nua_o.sai_so(v, nl)), now, now + dt)
    if not tia: return None
    j = dict(BEN[i]).get(h)
    if j is None: return None
    di_dung, = nap_mon("di_dung")                 # nap_mon / SimpleNamespace nạp ở đầu file (22/12, trước nạp trong hàm)
    bit = SimpleNamespace(luoi=san.luoi, khoang=san.khoang, bong=san.bong | {j})
    g = di_dung.truot(bit, x, y, h, now)
    if g is None: return None
    cx, cy = tam_px(i)
    dx, dy = VEC[h]
    q = min(v * c["nhip_dai"], max(0, (cx - x) * dx + (cy - y) * dy))
    a, b = x + dx * q, y + dy * q
    # Bịt ngay sau mẫu: phím còn ép đến hết nhịp rồi mới trôi khi nhả.
    # q đã dùng để tới tâm. Khi rẽ, chốt hướng thử riêng cả vị trí sau nhả phím cũ.
    p = di_dung.diem_truot(bit, a, b, h, v * (c["nhip_dai"] + c["tre_p95"]) - q, now)
    if p[g // 2] != (a, b)[g // 2] and nua_o.chong(*p, tia) > nua_o.chong(a, b, tia) and nua_o.dinh(*p, tia, v, nl):
        return g
    return None


def lan_ngang_diem(san, c, dm, nl, x, y, v, o, sau, now, cho=(), tra=None, dy_cu=None, lech=6.0, giu=None, px_f=None, mot=None, nhin=None, tg=None, gt=None, thu=None):
    """như lan_ngang, KHÁC hai điểm: (1) hàng dưới còn đợt tia ở xa (ngoài cửa sổ giờ thân chạy) thì KHÔNG bỏ cả quãng (lô 20: 251 / 285 lần bỏ vì vậy) mà chỉ cho lệch tới dy_san
    (San.o_trung còn coi thân ở ô mình, cửa không bác); đợt tia trong cửa sổ thì thước _vet_lan quyết như cũ; (2) làn dưới chỉ phải trống ở dno.nhin ô đầu (như lan_doc_diem).
    gt, thu (GÓI 1): như lan_doc_diem; khe_hang_11 thì không dùng dy_san: hàng dưới chỉ phải sạch lúc thân ở đó.
    -> (y mục tiêu, dy, lý do, xa: hàng dưới còn lịch)"""
    i0 = o[0]; cx, cy = tam_px(i0); ex, ey = x - cx, y - cy; hang = i0 // COT; tra = c["tra"] if tra is None else tra
    gan = o[:max(2, int(dm["nhin"] if nhin is None else nhin))]      # VÒNG 3 (het_gan): nhin do nơi gọi
    vet = _vet_gio if tg is not None else _vet_lan                    # VÒNG 3 (tia_that): lịch nổ theo giờ
    if hang + 1 >= HANG: return None, 0, "cho_hep", False
    if not all(mo(san, cho, q) for q in o[1:]): return None, 0, "het_lan", False
    if not all(mo(san, cho, q + COT) for q in gan): return None, 0, "het_lan", False
    if len(gan) < len(o) and not all(mo(san, cho, q + COT) for q in o): sau = None
    xa = any(san.sach_tu[q + COT] >= now for q in o) and not (gt and gt.get("khe_hang_11"))
    ds = [dm["dy_san"]] if xa else c["dy"]
    re = 0 if sau is None else max(-1, min(1, sau // COT - o[-1] // COT)); ly = "di_vong"
    x1 = tam_px(o[-1])[0]; moh = None
    tps = {d: them_px(ey, d, re, lech) if px_f is None else px_f(cy + d) for d in ds}      # px_f (ĐIỀU 1 A): px đi thêm của cả đường; không tốn trước, rồi ít px hơn
    for d in sorted(ds, key=lambda d: d != dy_cu) if px_f is None else sorted(ds, key=lambda d: (tps[d] > c["tra"] + 1e-6, d != dy_cu, round(tps[d] / 4.0) if tps[d] > c["tra"] + 1e-6 else 0)):      # cùng không tốn: giữ thứ tự cũ (8,5 né cả hai hàng trước 11,5)
        # Như _huong_diem: chỉ miễn phanh khi não thực sự giữ làn.
        tren = dm["dy_san_giu"][0] <= ey <= dm["dy_san_giu"][1] if xa else abs(y - (cy + d)) <= c["dy_giu"]
        if tps[d] > tra + 1e-6 and not (d == dy_cu and tren): continue
        den = now + (abs(x1 - x) + abs(ey - d)) / max(v, 60.0) + (gt["sau_gio"] if gt else c["dung_xa"] if px_f is not None and tps[d] > c["tra"] + 1e-6 else c["xa"])      # như lan_doc_diem
        tia, bac = vet(san, c, nl, x, y, v, giu, False, cy + d, x, x1, tren, now, den, **({"mc_gan": bool(tg.get("tia_gan") or gt), "hep": bool(gt)} if tg is not None else {}))
        if bac:
            if mot is not None and moh is None and tia and all(q // COT == hang for q in tia) and all(mo(san, cho, q + COT) for q in o):      # ĐIỀU 3, đường hàng: chỉ hàng mình có tia
                Ym = mot_lan(san, c, nl, mot, x, y, v, giu, False, 1, i0, [x, x + (VEC[giu][0] * v * c["tre_p95"] if giu is not None else 0.0), x1], now, den, max(c["dy"]))
                moh = (Ym, max(c["dy"]), "mot_hang", xa) if Ym is not None else False
            ly = "hai_tia" if any(q // COT == hang for q in tia) and any(q // COT != hang for q in tia) else "lich_no"; continue
        # Loại làn đang cháy ngay khi giữ ngang. Tia sắp đến được thử theo
        # hướng thực sự chọn sau khi căn hoặc về tâm, ở _diem_chot_huong.
        if tren and giu in (0, 1) and tia:
            chay = [j for j in tia if any(a <= now < b for a, b in san.khoang[j])]
            if truot_vao_tia(san, c, nl, x, y, v, giu, now, chay) is not None:
                return None, 0, "lich_no", xa
        if thu is not None and not thu(cy + d, d, tren): ly = "phim_chay"; continue
        return cy + d, d, "", xa
    return moh if moh and (thu is None or thu(moh[0], moh[1], abs(y - moh[0]) <= c["dy_giu"], ey >= dm["dy_san_giu"][0])) else (None, 0, ly, xa)


def diem_dung(san, c, nl, x, y, i0, now, cho=(), tra=None, s_cu=None, giu=None, thu_bit=False, mot=None, ca=False, tg=None, gt=None):
    """ĐỨNG chờ ở ô i0 trên đường CỘT -> (x mục tiêu, phía s, "") | (None, 0, lý do). Thử cả dải lắc và quãng phanh trong dung_xa giây.
    Thứ tự chọn phía như lan_doc. mot (ĐIỀU 3, như lan_doc_diem): tia chỉ ở cột mình thì đứng ở lệch mot_dx -> (x, s, "mot_cot").
    ca (ĐIỀU 1 A): "phía đang đi" (s_cu) chỉ được ưu tiên khi thân đang ở phía đó; thân đã ở phía kia thì lấy phía gần (ca "phanh tại 36": làn nhớ +1 mà thân ở -9,4)"""
    cx, cy = tam_px(i0); ex, ey = x - cx, y - cy; cot = i0 % COT; D = c["dx"]; tra = c["tra"] if tra is None else tra; ly = "cho_hep"; ung = []; ung_mot = []
    if ca and s_cu is not None and ex * s_cu <= 0: s_cu = None
    if gt: c = {**c, "dung_xa": gt["dung_gio"]}      # GÓI 1 LUẬT 2: chờ thì chỉ nhìn đủ lâu để còn kịp rời (hỏi lại mỗi nhịp)
    v = san.v; troi = v * c["tre_p95"]
    a, b = c["dung_y"]
    if not mo(san, cho, i0 - COT) or not mo(san, cho, i0 + COT): return None, 0, "het_lan"
    for s in (-1, 1):
        if not 0 <= cot + s < COT: continue
        if not all(mo(san, cho, q + s) for q in (i0 - COT, i0, i0 + COT)): ly = "het_lan"; continue
        if abs(ex - s * D) - max(abs(ex) - 6.0, 0.0) > tra + 1e-6 and not (s == s_cu and c["dx_giu"][0] <= ex * s <= c["dx_giu"][1]): ly = "di_vong"; continue
        tren = c["dx_giu"][0] <= ex * s <= c["dx_giu"][1]
        tia, bac = (_vet_gio(san, c, nl, x, y, v, giu, True, cx + s * D, cy + a - troi, cy + b + troi, tren, now, now + c["dung_xa"], chay=False) if tg is not None      # VÒNG 3 (tia_that): chỉ tia cùng lúc
                    else _vet_lan(san, c, nl, x, y, v, giu, True, cx + s * D, cy + a - troi, cy + b + troi, tren, now, now + c["dung_xa"]))
        if bac:
            Xm = None
            if mot is not None and tia and all(q % COT == cot for q in tia):
                Xm = mot_cot(san, c, nl, mot, x, y, v, giu, s, i0, [y, cy + a - troi, cy + b + troi], now, now + c["dung_xa"])
                if Xm is not None and thu_bit and giu in (2, 3) and mot["mot_dx"] - mot["mot_tol"] <= ex * s and truot_vao_tia(san, c, nl, x, y, v, giu, now) is not None: Xm = None
            if Xm is None: ly = "hai_tia" if len({q % COT for q in tia}) > 1 else "lich_no"; continue
            ung_mot.append((s != s_cu, abs(ex - s * mot["mot_dx"]), s, Xm)); continue
        if thu_bit and tren and giu in (2, 3) and tia and truot_vao_tia(san, c, nl, x, y, v, giu, now) is not None:
            ly = "lich_no"; continue
        ung.append((s != s_cu, any(q % COT == cot + s for q in tia), abs(ex - s * D), s))
    if not ung:
        if ung_mot: z = min(ung_mot); return z[3], z[2], "mot_cot"
        return None, 0, ly
    s = min(ung)[3]; return cx + s * D, s, ""


# ---------------------------------------------------------------- GÓI 1 TƯ DUY NỬA Ô (22/12/2026 tối; số + công tắc: DNO gio_than, hen_khi_noi, khe_hang_11, duong_co_khe)
def duong_co_khe(san, cho, duong, i0, giu, now, toi_da=12):
    """LUẬT 6 (người dùng duyệt 3 hình tai_lieu/chon_duong_nua_o_3_vi_du.png): trong các đường CÙNG SỐ BƯỚC tới cùng đích, lấy đường ít bước KHÔNG CÓ KHE nhất; bằng nhau thì ít đổi hướng, giữ hướng đang chạy.
    Bước không có khe: bước dọc mà cả hai cột bên đều bị chặn ở một trong hai ô, bước ngang mà hàng dưới bị chặn. Quy hoạch theo lớp bước trong vùng giữa mình và đích;
    ô mới của lớp k phải sạch từ một bước trước tới một bước + 0,2 s sau giờ tới lớp k của đường cũ (đường mới có thể rẽ nhiều hơn: chậm ~0,1 s). Giờ tới / giờ rời lấy của đường cũ -> (đường mới, số bước hẹp cũ, mới) | None (không đổi)."""
    if any(p[2] - p[1] > 0.03 for p in duong[:-1]): return None               # đường có chỗ phải đứng chờ tia tắt: giữ nguyên
    if duong and duong[0][0] == i0: duong = duong[1:]
    o = [p[0] for p in duong]; L = len(o)
    if not 2 <= L <= toi_da: return None
    nho = {}
    def m(q):
        r = nho.get(q)
        if r is None: r = nho[q] = mo(san, cho, q)
        return r
    def hep(a, b):
        if abs(a - b) == COT: k = a % COT; return not (k > 0 and m(a - 1) and m(b - 1) or k < COT - 1 and m(a + 1) and m(b + 1))
        return not (m(a + COT) and m(b + COT))
    cu = 0
    for a, b in zip([i0] + o, o):
        if abs(b - a) not in (1, COT): return None                            # đường có chỗ đứng chờ (ô lặp): giữ nguyên
        cu += hep(a, b)
    if not cu: return None
    T = O_PX / max(san.v, 60.0); D = o[-1]; dc, dr = D % COT, D // COT; vet = [{i0: (0, 0, giu, None)}]      # ô -> (bước hẹp, lần đổi hướng, hướng tới, ô trước)
    for k in range(L):
        t = duong[k][1]; moi = {}
        for a, z in vet[-1].items():
            for h, b in BEN[a]:
                if abs(b % COT - dc) + abs(b // COT - dr) > L - 1 - k: continue
                if b != o[k] and (not m(b) or any(s < t + T + 0.2 and e > t - T for s, e in san.khoang[b])): continue
                g = (z[0] + hep(a, b), z[1] + (z[2] != h), h, a)
                if b not in moi or g[:2] < moi[b][:2]: moi[b] = g
        if not moi: return None
        vet.append(moi)
    z = vet[-1].get(D)
    if z is None or z[0] >= cu: return None
    r = [D]
    for k in range(L, 1, -1): r.append(vet[k][r[-1]][3])
    return [(q,) + tuple(p[1:]) for q, p in zip(r[::-1], duong)], cu, z[0]
