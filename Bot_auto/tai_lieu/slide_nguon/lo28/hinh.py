"""Ham ve SVG cho slide lo 28. Quy uoc ve: do_dac/SO_DO.md muc L (ve theo diem xep o (x, y + 4); moi o 3 vach: trai, phai cach ke cot 3 px, duoi cach ke hang duoi 7,5 px)."""
BG, O, KE, TUONG, THUNG = "#1A1F2B", "#262C3A", "#3A4458", "#5A6273", "#A97440"
DOC, NGANG, XANH, CAM, VANG, DO = "#4FA3E8", "#D77BE0", "#7AE681", "#FF9F3F", "#FFD54A", "#FF6B5E"
BOM, BOMD, TIA = "#3D7BE0", "#8B46C8", "#D7443C"
def so(v, le=1): return (("%." + str(le) + "f") % v).replace(".", ",")
def chu(x, y, s, co=20, mau="#E8ECF4", dam=600, neo="start", vien=True):
    v = ' paint-order="stroke" stroke="%s" stroke-width="%.1f" stroke-linejoin="round"' % (BG, co * .24) if vien else ""
    return '<text x="%.1f" y="%.1f" font-size="%.1f" font-weight="%d" fill="%s" text-anchor="%s"%s>%s</text>' % (x, y, co, dam, mau, neo, v, s)
class San:
    """khung san: o (c0, r0), n x m o, moi o P px tren hinh"""
    def __init__(s, c0, r0, n, m, P): s.c0, s.r0, s.n, s.m, s.P, s.q = c0, r0, n, m, P, P / 40.; s.L = []; s.X = lambda x: (x - c0 * 40) * s.q; s.Y = lambda y: (y - r0 * 40) * s.q      # y la y CUA DIEM XEP O (da + 4)
    def them(s, *a): s.L += a; return s
    def nen(s, luoi, bom=(), vach=True, day=1.6, mo=.55):
        P = s.P; mo_ = lambda c, r: 0 <= c < 15 and 0 <= r < 13 and luoi[r * 15 + c] == "0" and r * 15 + c not in bom
        s.L.append('<rect width="%d" height="%d" fill="%s"/>' % (s.n * P, s.m * P, O))
        for r in range(s.m + 1): s.L.append('<path d="M0 %.1fH%d" stroke="%s" stroke-width="1"/>' % (r * P, s.n * P, KE))
        for c in range(s.n + 1): s.L.append('<path d="M%.1f 0V%d" stroke="%s" stroke-width="1"/>' % (c * P, s.m * P, KE))
        d1 = d2 = ""
        for r in range(s.r0, s.r0 + s.m):
            for c in range(s.c0, s.c0 + s.n):
                z = luoi[r * 15 + c]; x, y = (c - s.c0) * P, (r - s.r0) * P
                if z != "0": s.L.append('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="4" fill="%s"/>' % (x + 2, y + 2, P - 4, P - 4, TUONG if z == "1" else THUNG))
                if not mo_(c, r): continue
                if mo_(c - 1, r): d1 += "M%.1f %.1fv%.1f" % (x + 3 * s.q, y, P)
                if mo_(c + 1, r): d1 += "M%.1f %.1fv%.1f" % (x + 37 * s.q, y, P)
                if mo_(c, r + 1): d2 += "M%.1f %.1fh%.1f" % (x, y + 32.5 * s.q, P)
        if vach: s.L.append('<path d="%s" stroke="%s" stroke-width="%.1f" opacity="%.2f" fill="none"/><path d="%s" stroke="%s" stroke-width="%.1f" opacity="%.2f" fill="none"/>' % (d1, DOC, day, mo, d2, NGANG, day, mo))
        return s
    def tia(s, ds, mo=.42):
        for o in ds:
            c, r = o % 15 - s.c0, o // 15 - s.r0
            if 0 <= c < s.n and 0 <= r < s.m: s.L.append('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="6" fill="%s" opacity="%.2f"/>' % (c * s.P + 4, r * s.P + 4, s.P - 8, s.P - 8, TIA, mo))
        return s
    def bom(s, c, r, minh, nhan="", R=.3):
        x, y = (c - s.c0 + .5) * s.P, (r - s.r0 + .5) * s.P; s.L.append('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s" stroke="#EAF2FF" stroke-width="%.1f"/>' % (x, y, s.P * R, BOM if minh else BOMD, max(1.5, s.P * .025)))
        if nhan: s.L.append(chu(x, y + s.P * .085, nhan, s.P * .24, "#fff", 700, "middle", False))
        return s
    def may(s, x, y, nhan="máy"):
        X, Y = s.X(x), s.Y(y + 11.5)
        if 0 < X < s.n * s.P and 0 < Y < s.m * s.P: s.L.append('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="#5A2530" stroke="%s" stroke-width="%.1f"/>' % (X, Y, s.P * .27, DO, max(1.5, s.P * .035)) + chu(X, Y + s.P * .06, nhan, s.P * .18, "#FFD9D4", 700, "middle", False))
        return s
    def vet(s, W, day=4., mot=None):
        """W = [(x, Py, co)] ; co = 1 tren duong (xanh), 0 ngoai (cam)"""
        doan = []; cu = None
        for a, b in zip(W, W[1:]):
            if a[:2] == b[:2]: continue
            if abs(a[0] - b[0]) > 13 or abs(a[1] - b[1]) > 13: cu = None; continue
            if cu is None or cu[0] != a[2]: cu = [a[2], [a]]; doan.append(cu)
            cu[1].append(b)
        d = lambda L: "M" + "L".join("%.1f %.1f" % (s.X(p[0]), s.Y(p[1])) for p in L)
        s.L.append('<path d="%s" fill="none" stroke="#12161F" stroke-width="%.1f" stroke-linejoin="round" stroke-linecap="round"/>' % ("".join(d(L) for _, L in doan), day + 3))
        for co in (0, 1):
            t = "".join(d(L) for k, L in doan if k == co)
            if t: s.L.append('<path d="%s" fill="none" stroke="%s" stroke-width="%.1f" stroke-linejoin="round" stroke-linecap="round"/>' % (t, mot or (XANH if co else CAM), day))
        return s
    def than(s, x, y, mau="#fff", dac=.32, cham=True, net=None):
        """khung than: diem xep o = giua mep tren"""
        s.L.append('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="%s" fill-opacity="%.2f" stroke="%s" stroke-width="%.1f"%s/>' % (s.X(x - 16), s.Y(y), 32 * s.q, 15 * s.q, mau, dac, mau, max(2, s.P * .02), ' stroke-dasharray="7 5"' if net else ""))
        if cham: s.L.append('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="#FF3B30" stroke="#fff" stroke-width="2"/>' % (s.X(x), s.Y(y), max(4, s.P * .05)))
        return s
    def svg(s, w=None, them=""):
        W, H = s.n * s.P, s.m * s.P; w = w or W; return '<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d" style="display:block;border-radius:8px;flex:none" font-family="Be Vietnam Pro">%s%s</svg>' % (w, round(w * H / W), W, H, "".join(s.L), them)
