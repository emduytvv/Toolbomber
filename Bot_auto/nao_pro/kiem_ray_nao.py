"""Ca RAY cua goi noi ray vao nao: python nao_pro/kiem_pro.py --ray. RAY-T1: khoa tat / bat chon dung lop. RAY-T2: than trong ban co va vat (do/va_vat.py) di dung bon ca cat, truot, mien bom."""
import os, subprocess, sys
D = os.path.dirname(os.path.abspath(__file__))
if os.path.join(D, "do") not in sys.path: sys.path.append(os.path.join(D, "do"))
import va_vat
COT, HANG = 15, 13; KHUNG = 1 / 120.0


def _luoi(tuong=(), thung=()):
    l = ["0"] * (COT * HANG)
    for c, r in tuong: l[r * COT + c] = "1"
    for c, r in thung: l[r * COT + c] = "2"
    return "".join(l)


def _chay(x, y, h, luoi, bom, den, v=333.0, toi_da=200):
    """giu phim h tung khung 1/120 s toi khi den(x, y) -> (vet, giay noi suy toi dung cho dat dieu kien). Moi khung tinh lai q; diem dung o do phan giai 0,25 px"""
    vet = [(x, y)]; n = 0
    while n < toi_da * 12:
        x, y = va_vat.di(x, y, h, v * KHUNG / 12, luoi, bom); vet.append((x, y)); n += 1
        if den(x, y): return vet, n * KHUNG / 12
    return vet, None


def bon_ca_cat(s=1, vat="tuong", v=333.0):
    """[(ca, px ngoai duong, giay cho troi them so voi chay thang, diem doi huong, P o ngoai Q lau nhat px, so phim)] cho s = +1 / -1; Q = (7, 6)"""
    c, r = 7, 6; cx, cy = c * 40 + 20, r * 40 + 20; ra = []; huong_s, huong_ng = (0, 1) if s > 0 else (1, 0)
    for ca, xp, h1, het1, h2, chan in (
            (1, (cx + 17 * s, cy - 15), 2, lambda x, y: y >= cy + 8.5, huong_ng, (c + s, r + 1)),
            (2, (cx + 17 * s, cy + 8.5), 3, lambda x, y: y <= cy - 31.5, huong_ng, (c + s, r - 1)),
            (3, (cx - 15 * s, cy + 8.5), huong_s, lambda x, y: (x - cx) * s >= 17, 3, (c + s, r + 1)),
            (4, (cx - 15 * s, cy - 31.5), huong_s, lambda x, y: (x - cx) * s >= 17, 2, (c + s, r - 1))):
        luoi = _luoi(**({vat: [chan]} if vat != "bom" else {})); bom = {chan[1] * COT + chan[0]} if vat == "bom" else set()
        vet, t1 = _chay(*xp, h1, luoi, bom, het1, v); vao = next(k for k, (a, b) in enumerate(vet) if (abs(b - cy) if ca < 3 else abs(a - cx)) < 0.3)
        px = sum(abs(a[0] - b[0]) + abs(a[1] - b[1]) for a, b in zip(vet[vao:], vet[vao + 1:])); qua = min(abs(a - cx) + abs(b - cy) for a, b in vet)
        sai = 0.0
        for a, b in vet[vao:]:                               # P = (x, y + 4) phai o trong Q; ca 2, 4 duoc them 7,5 px o o tren
            ex, ey = abs(a - cx) - 20, (b + 4 - cy); sai = max(sai, ex, ey - 20, -20 - ey - (7.5 if ca in (2, 4) else 0.0))
        x2, y2 = vet[-1]; v2, t2 = _chay(x2, y2, h2, luoi, bom, lambda x, y: abs(x - x2) + abs(y - y2) >= 30, v); vuong = max(abs((b - y2) if h2 < 2 else (a - x2)) for a, b in v2)
        ra.append(dict(ca=ca, px=round(px, 2), giay=round(px / v, 4), qua_tam=round(qua, 2), P_ngoai=round(max(sai, 0.0), 2), re_tiep=t2 is not None and vuong < 0.01, tiep_px=round(vuong, 2)))
    return ra


def truot(h, le, v=333.0, giay=0.1):
    """ep phim h vao o bi chan luc lech `le` (ngang: + xuong; doc: + phai) -> px truot theo truc kia"""
    c, r = 7, 6; cx, cy = c * 40 + 20, r * 40 + 20; dc, dr = va_vat.VEC[h]; x, y = (cx, cy + le) if h < 2 else (cx + le, cy); a, b = va_vat.di(x, y, h, v * giay, _luoi(tuong=[(c + dc, r + dr)]), set())
    return round((b - y) if h < 2 else (a - x), 2)


def mien():
    """bom hien duoi khung: than o duong phai cua (7, 6) (khung de ca (8, 6)) -> ket qua tung huong, roi thu quay lai sau khi roi han"""
    c, r = 7, 6; cx, cy = c * 40 + 20, r * 40 + 20; L = _luoi(); kq = {}; i = lambda a, b: b * COT + a
    for ten, bom in (("bom o minh", i(c, r)), ("bom o ben (may)", i(c + 1, r))):
        for h in range(4):
            x, y = va_vat.di(cx + 17, cy, h, 60, L, {bom}); kq[ten, h] = (round(x - cx - 17, 1), round(y - cy, 1))
    x, y = va_vat.di(cx + 17, cy, 1, 60, L, {i(c + 1, r)}); kq["vao lai"] = round(va_vat.di(x, y, 0, 100, L, {i(c + 1, r)})[0] - cx, 1)      # da roi han o (8, 6): chay lai chi toi giua o (7, 6)
    kq["bom nam san"] = round(va_vat.di(cx, cy, 0, 60, L, {i(c + 1, r)})[0] - cx, 1); return kq


def kiem():
    ok = True
    def xem(ten, dung, *ct): nonlocal ok; ok &= bool(dung); print("ĐẠT " if dung else "SAI ", ten, *ct)
    # ---- RAY-T1
    ma = ("import sys; sys.path[:0] = [%r, %r]\nfrom vong_pro import VongPro, doc_tsp\nfrom giu_phim import DieuKhien\nk = lambda t: VongPro(DieuKhien(None), None, 'k', None, xem=True, tsp=t).nao\n"
          "t = doc_tsp(); nap = lambda: [m for m in ('ray', 'lai_ray', 'ray_nao') if m in sys.modules]\n"
          "a = k({**t, 'nua_o': {**t['nua_o'], 'ray': {'bat': False, 'viec': ['cho'], 'cua': True, 'noi': True, 'mon': True}}}); n1 = nap()\n"
          "u = {**t, 'nua_o': {x: y for x, y in t['nua_o'].items() if x != 'ray'}}; b = k(u); n2 = nap()\n"
          "c = k({**t, 'nua_o': {**t['nua_o'], 'ray': {'bat': True}}})\n"
          "print(type(a).__name__, type(a.cua).__name__, n1, type(b).__name__, n2, type(c).__name__, type(c.cua).__name__, nap(), t['nua_o']['ray']['bat'])") % (D, os.path.join(D, "..", "nao"))
    r = subprocess.run([sys.executable, "-c", ma], capture_output=True, text=True); s = r.stdout.strip()
    xem("RAY-T1 khoá tắt hoặc thiếu: não là NaoPro, module ray chưa nạp dù khoá con bật; khoá bật: NaoRay + CuaRay", s.startswith("NaoPro CuaPro [] NaoPro [] NaoRay CuaRay ['ray', 'lai_ray', 'ray_nao']"), s or r.stderr[-400:])
    # ---- RAY-T2
    chuan = {1: 25.5, 2: 48.5, 3: 25.5, 4: 48.5}
    for vat in ("tuong", "thung", "bom"):
        for s_ in (1, -1):
            K = bon_ca_cat(s_, vat)
            xem(f"RAY-T2 bốn ca cắt, ô chéo là {vat}, phía {'phải' if s_ > 0 else 'trái'}: giữ một phím, qua đúng tâm Q, dài 25,5 / 48,5 px (±0,6), P không ra khỏi Q, đổi phím một lần là lên đường mới",
                all(abs(k["px"] - chuan[k["ca"]]) <= 0.6 and k["qua_tam"] <= 0.3 and k["P_ngoai"] <= 0.3 and k["re_tiep"] for k in K), [(k["ca"], k["px"], f"{1e3 * k['giay']:.0f} ms") for k in K])
    T = {(h, le): truot(h, le) for h in range(4) for le in (-17, -14, -5, -0.5, 0, 0.5, 1.5, 5, 6.5, 8.5, 17)}
    ngang = all((T[h, le] > 0) == (le >= 1) and (T[h, le] < 0) == (le <= -16) for h in (0, 1) for le in (-17, -14, -5, -0.5, 0, 0.5, 1.5, 5, 6.5, 8.5, 17)); doc = all((T[h, le] != 0) == (abs(le) >= 6) and T[h, le] * le >= 0 for h in (2, 3) for le in (-17, -14, -5, -0.5, 0, 0.5, 1.5, 5, 6.5, 8.5, 17))
    xem("RAY-T2 trượt: ngang lệch xuống >= 1 px trượt, lệch lên 14 px đứng, 17 px trượt; dọc < 6 px đứng, >= 6 px trượt cả hai bên", ngang and doc, {k: v for k, v in T.items() if k[0] in (0, 2)})
    M = mien(); di4 = lambda ten: all(abs(M[ten, h][0]) + abs(M[ten, h][1]) >= 59.9 for h in range(4)) and all(M[ten, h][1] == 0 for h in (0, 1)) and all(M[ten, h][0] == 0 for h in (2, 3))
    xem("RAY-T2 bom hiện dưới khung (ô mình, ô bên): đi đủ 60 px cả bốn hướng, không bị kéo; rời hẳn rồi thì không vào lại; bom nằm sẵn thì chặn ở giữa ô", di4("bom o minh") and di4("bom o ben (may)") and M["vao lai"] <= 0.01 and M["bom nam san"] == 0, M)
    return ok


if __name__ == "__main__": sys.exit(0 if kiem() else 1)
