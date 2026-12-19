"""CỬA SỔ NÃO: tiến trình RIÊNG, chỉ VẼ khung dữ liệu nhận qua stdin (mỗi dòng 1 JSON). Không mở socket game, không gửi phím / chuột.

    tao_khung(...)   (trong tiến trình não) -> dict JSON-được: bàn 13 x 15, bóng + giây còn lại, ô nguy, tia, đồ, mình + máy, giờ trận...
    ve(khung)        vẽ vào NSGraphicsContext hiện hành (AppKit / CoreText: chữ tiếng Việt có dấu)
    ve_ra_png(khung, file)   vẽ ra bitmap (không chụp màn hình)
    python cua_so.py --cua-so [--chup-anh]    chạy cửa sổ, đọc khung từ stdin

Cửa sổ là NSPanel không-kích-hoạt + chính sách Accessory: mở và cập nhật KHÔNG giành tiêu điểm / bàn phím, không hiện ở Dock.
Chỗ chừa cho phần sau: việc đang làm, đường đi, đường lui, phím đang giữ, số lần dính (khung["viec" | "duong" | "duong_lui" | "phim_giu" | "dinh"]).
"""
import json, os, sys, threading
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kieu import COT, HANG, TEN_DO, ten_do, do_cam
import nguy as nguy_mod

O, X0, Y0, RONG_PANEL, TREN = 42, 16, 56, 330, 56
W = X0 + COT * O + 16 + RONG_PANEL + 16
H_BAN = Y0 + HANG * O
H = H_BAN + 16 + 150
TEN_PHIM = {123: "←", 124: "→", 125: "↓", 126: "↑", 49: "Space"}


# ===================== dựng khung (tiến trình não) =====================
def tao_khung(mau, ban, tam, lich, nguon, nhat_ky, dinh=0, nhip_ms=None, viec=None, duong=None, duong_lui=None):
    now = mau.t; nguy = {}; lich_so = tam.so; mn = ban.minh
    trung_minh = bool(mn and mn.song and nguy_mod.trung_nhieu(mn.x, mn.y, [(x.c, x.r) for x in mau.tia], lich_so))
    for o, ks in lich.o.items():
        ks = [k for k in ks if k.muon >= now]
        if not ks: continue
        act = [k for k in ks if k.som <= now]
        k = min(act, key=lambda k: (k.loai != "tia_that", k.som)) if act else min(ks, key=lambda k: k.som)
        nguy[f"{o[0]},{o[1]}"] = [round(k.som - now, 2), round(k.muon - now, 2), bool(k.chac), k.loai]
    ten = {n.id: n.ten for n in ban.nguoi}
    bong = []
    for b in ban.bong_song():
        som, muon, chuyen = lich.du_bao.get(b.id, (now, now, False)); tb = tam.tam_cua(b.id)
        bong.append({"id": b.id, "c": b.c, "r": b.r, "con": round(max((som + muon) / 2 - now, 0.0), 2), "som": round(som - now, 2), "muon": round(muon - now, 2), "chuyen": chuyen,
                     "chu": "/".join(ten.get(u, "?") for u in (tb.ung_vien if tb else ())), "minh": bool(tb and tb.minh), "tam": tb.tam_ne if tb else None,
                     "nguon_tam": tb.nguon if tb else None, "chac": bool(tb and tb.chac), "bay": b.bay})
    nguoi = []
    for n in ban.nguoi:
        h = tam.may.get(n.id); vx, vy = n.vt          # mình: hình vẽ x, y; máy: x2, y2 (server)
        nguoi.append({"ten": n.ten, "minh": n.minh, "x": round(vx / 40, 3), "y": round(vy / 40, 3), "song": n.song, "guc": n.guc, "nhot": n.nhot, "bat_tu": n.bat_tu, "khien": n.khien,
                      "bong": n.bong, "suc": n.suc, "toc": n.toc, "thu": n.thu, "radar": n.radar,
                      "tam_doan": h.tam if h else None, "nuoc": h.nuoc_nhat if h else None, "nuoc_co_the": h.nuoc_co_the if h else None, "ultra": h.ultra_nhat if h else None,
                      "ly_do": h.ly_do if h else None})
    return {"nguon": nguon, "stt": mau.stt, "t": round(now, 3), "gio": round(mau.gio, 1), "con": mau.con, "tran": ban.tran_so, "man": mau.man, "xong": mau.xong,
            "trong_tran": ban.trong_tran, "luoi": ban.luoi, "nguy": nguy, "bong": bong, "nguoi": nguoi,
            "tia": [[x.c, x.r, round(x.con, 2), x.loai, x.huong] for x in mau.tia], "do": [[d.c, d.r, d.ma, ten_do(d.ma), do_cam(d.ma)] for d in mau.do],
            "log": list(nhat_ky)[-10:], "phim_giu": [TEN_PHIM.get(k, str(k)) for k in mau.phim_giu], "viec": viec, "duong": duong, "duong_lui": duong_lui,
            "dinh": dinh, "nhip_ms": nhip_ms, "vung": [lich_so.trung_dx, lich_so.trung_dy_tren, lich_so.trung_dy_duoi], "trung": trung_minh, "cho_do": getattr(tam.so, "cho_do", [])}


# ===================== vẽ (AppKit) =====================
_font = {}


def _ak():
    global NS
    import AppKit as NS
    return NS


def _chu_font(co_chu, dam):
    NS = _ak(); k = (co_chu, dam)
    if k not in _font: _font[k] = NS.NSFont.boldSystemFontOfSize_(co_chu) if dam else NS.NSFont.systemFontOfSize_(co_chu)


def _mau(r, g, b, a=1.0): return _ak().NSColor.colorWithSRGBRed_green_blue_alpha_(r, g, b, a)


def _chu(x, y, s, co=(1, 1, 1, 1), co_chu=11, dam=False, giua=False, rong=None):
    """vẽ chuỗi, (x, y) = góc trên trái (hoặc tâm ngang nếu giua)"""
    NS = _ak(); k = (co_chu, dam); _chu_font(co_chu, dam)
    at = {NS.NSFontAttributeName: _font[k], NS.NSForegroundColorAttributeName: _mau(*co)}
    st = NS.NSString.stringWithString_(s)
    if giua: x -= st.sizeWithAttributes_(at).width / 2
    st.drawAtPoint_withAttributes_((x, y), at)


def _cat(s, rong, co_chu, dam=False):
    """cắt chuỗi cho vừa chiều rộng (thêm …)"""
    NS = _ak(); _chu_font(co_chu, dam); at = {NS.NSFontAttributeName: _font[(co_chu, dam)]}
    if NS.NSString.stringWithString_(s).sizeWithAttributes_(at).width <= rong: return s
    while len(s) > 1 and NS.NSString.stringWithString_(s + "…").sizeWithAttributes_(at).width > rong: s = s[:-1]
    return s + "…"


def _hcn(x, y, w, h, co, vien=None, bo=0, dd=1.0):
    NS = _ak(); p = NS.NSBezierPath.bezierPathWithRoundedRect_xRadius_yRadius_(NS.NSMakeRect(x, y, w, h), bo, bo)
    _mau(*co).setFill(); p.fill()
    if vien: _mau(*vien).setStroke(); p.setLineWidth_(dd); p.stroke()


def _tron(cx, cy, r, co, vien=None, dd=1.5):
    NS = _ak(); p = NS.NSBezierPath.bezierPathWithOvalInRect_(NS.NSMakeRect(cx - r, cy - r, 2 * r, 2 * r))
    _mau(*co).setFill(); p.fill()
    if vien: _mau(*vien).setStroke(); p.setLineWidth_(dd); p.stroke()


def _mau_nguy(dt_som, chac, loai):
    if loai == "tia_that": return (0.78, 0.0, 0.0, 0.88)
    mau = (0.92, 0.12, 0.12) if chac else (1.0, 0.55, 0.05)
    if dt_som <= 0: return (*mau, 0.62)
    return (*mau, 0.14 + 0.42 * max(0.0, 1 - dt_som / 3.0))


def ve(k):
    NS = _ak()
    _hcn(0, 0, W, H, (0.11, 0.12, 0.14))
    # --- tiêu đề ---
    _chu(X0, 12, "NÃO BOT_AUTO · " + ("ĐANG CHƠI" if "ĐANG CHƠI" in k["nguon"] else "chỉ xem, không bấm phím"), (1, 1, 1, 1), 15, True)
    g = f"giờ trận {k['gio']:.1f} s · còn {k['con']} s · trận #{k['tran']}" if k["trong_tran"] else f"ngoài trận (màn {k['man']})"
    _chu(X0, 34, f"{k['nguon']} · mẫu {k['stt']} · {g}" + (" · TRẬN XONG" if k["xong"] else ""), (0.75, 0.85, 1, 1), 12)
    luoi = k.get("luoi")
    nguy, ho = k["nguy"], {}
    # --- bàn ---
    for r in range(HANG):
        for c in range(COT):
            x, y = X0 + c * O, Y0 + r * O; ch = luoi[r * COT + c] if luoi else "?"
            if ch == "1": _hcn(x, y, O, O, (0.22, 0.24, 0.28), (0.12, 0.13, 0.15), 0)
            elif ch == "2":
                _hcn(x, y, O, O, (0.80, 0.82, 0.86) if (c + r) % 2 else (0.76, 0.78, 0.83)); _hcn(x + 4, y + 4, O - 8, O - 8, (0.72, 0.52, 0.28), (0.45, 0.30, 0.12), 4, 2)
            elif ch == "0": _hcn(x, y, O, O, (0.80, 0.86, 0.80) if (c + r) % 2 else (0.74, 0.81, 0.75), (0.65, 0.72, 0.66), 0, 0.5)
            else: _hcn(x, y, O, O, (0.3, 0.3, 0.3))
            n = nguy.get(f"{c},{r}")
            if n: _hcn(x, y, O, O, _mau_nguy(n[0], n[2], n[3]))
    # --- tia ---
    for c, r, con, loai, huong in k["tia"]:
        x, y = X0 + c * O, Y0 + r * O
        _hcn(x + 3, y + 3, O - 6, O - 6, (0.86, 0.10, 0.10, 0.95), (1, 0.9, 0.7, 1), 8, 1.5)
        if loai == 0: _tron(x + O / 2, y + O / 2, 7, (1, 0.95, 0.8, 1))
        if k.get("vung"):                       # vùng thân bị trúng của ô tia (SO_DO.md mục 7): |dx| < dx, -dy_tren < dy < dy_duoi tính từ tâm ô
            vx, vt, vd = [v * O / 40 for v in k["vung"]]
            _hcn(x + O / 2 - vx, y + O / 2 - vt, 2 * vx, vt + vd, (0, 0, 0, 0), (1, 1, 1, 0.55), 0, 0.8)
    # --- đồ ---
    for c, r, ma, ten, cam in k["do"]:
        x, y = X0 + c * O, Y0 + r * O
        _hcn(x + 5, y + O - 18, O - 10, 15, (1.0, 0.86, 0.25, 0.95) if not cam else (0.55, 0.55, 0.58, 0.95), (0.4, 0.3, 0.0, 1), 4, 1)
        _chu(x + O / 2, y + O - 17, ten, (0.1, 0.1, 0.1, 1), 9, True, True)
        if cam: _chu(x + 3, y + 1, "×", (1, 0.15, 0.15, 1), 16, True)
    # --- bóng ---
    for b in k["bong"]:
        x, y = X0 + b["c"] * O, Y0 + b["r"] * O
        _tron(x + O / 2, y + O / 2 - 2, 13, (0.12, 0.35, 0.85, 1) if b["minh"] else (0.45, 0.2, 0.7, 1), (1, 1, 1, 1), 2)
        _chu(x + O / 2, y + O / 2 - 11, f"{b['con']:.1f}" + ("!" if b["chuyen"] else ""), (1, 1, 1, 1), 11, True, True)
        _chu(x + O / 2, y + O - 14, f"tầm {b['tam']}" + ("" if b["chac"] else "?"), (1, 1, 1, 1), 8, True, True)
    # --- người ---
    for i, n in enumerate(k["nguoi"]):
        px, py = X0 + n["x"] * O, Y0 + n["y"] * O
        if not n["song"] and n["guc"]: co = (0.4, 0.4, 0.4, 1)
        else: co = (0.1, 0.65, 0.25, 1) if n["minh"] else [(0.9, 0.35, 0.1, 1), (0.85, 0.2, 0.6, 1), (0.1, 0.6, 0.8, 1), (0.8, 0.7, 0.1, 1)][i % 4]
        _tron(px, py, 9, co, (1, 1, 1, 1), 2)
        _tron(px, py, 1.5, (0, 0, 0, 1))                                                                                          # chân thật (x, y)
        if n["minh"] and k.get("trung"): _tron(px, py, 20, (1, 0, 0, 0.25), (1, 0.1, 0.1, 1), 3)
        if n["nhot"]: _tron(px, py, 14, (0.4, 0.7, 1, 0.35), (0.4, 0.7, 1, 1), 2)
        if n["khien"]: _tron(px, py, 16, (0, 0, 0, 0), (0.2, 1, 0.3, 1), 2)
        tam = f"tầm {n['suc']}" if n["minh"] else (f"tầm {n['tam_doan']}" + ("" if not n["ly_do"] else "?") if n["tam_doan"] is not None else "")
        _chu(px, py - 34, f"{n['ten']} {tam}", (1, 1, 1, 1), 10, True, True)
    # --- chú giải dưới bàn ---
    _chu(X0, H_BAN + 3, "đỏ đậm: tia thật · đỏ nhạt → đậm: sắp nổ (giây tới lúc nguy) · cam: tầm chưa chắc (né bằng tầm dài) · bóng: giây còn lại, ! = nổ lây · × món cấm", (0.7, 0.72, 0.78, 1), 10)
    # --- panel phải ---
    px0 = X0 + COT * O + 16; y = TREN - 28
    def dong(s, co=(0.88, 0.9, 0.95, 1), sz=11, dam=False):
        nonlocal y; _chu(px0, y, _cat(s, RONG_PANEL, sz, dam), co, sz, dam); y += sz + 5
    def muc(s):
        nonlocal y; y += 4; _chu(px0, y, s, (1, 0.85, 0.35, 1), 12, True); y += 19
    minh = next((n for n in k["nguoi"] if n["minh"]), None)
    muc("MÌNH" + ("  ·  ĐANG TRÚNG TIA" if k.get("trung") else ""))
    if minh: dong(f"{minh['ten']}  ô ({int(minh['x'])},{int(minh['y'])})  bóng {minh['bong']}  tầm {minh['suc']}  tốc {minh['toc']}" + ("  · NHỐT" if minh["nhot"] else "") + ("  · khiên" if minh["khien"] else ""))
    else: dong("chưa thấy")
    muc("MÁY (tầm = 2 + Nước nhặt; Ultra: né bằng tầm dài)")
    for n in (n for n in k["nguoi"] if not n["minh"]):
        s = f"{n['ten']}: tầm {n['tam_doan']}  Nước {n['nuoc']}" + (f"(+{n['nuoc_co_the']}?)" if n["nuoc_co_the"] else "") + f"  Ultra {n['ultra']}  tốc {n['toc']}"
        dong(s + ("  · gục" if n["guc"] else ""), (0.88, 0.9, 0.95, 1) if not n["ly_do"] else (1, 0.75, 0.4, 1))
        if n["ly_do"]: dong("   không chắc → né bằng tầm dài: " + n["ly_do"], (1, 0.75, 0.4, 1), 10)
    muc("VIỆC ĐANG LÀM"); dong(k["viec"] or "— (chưa có: đang ở chế độ chỉ xem)", (0.65, 0.68, 0.75, 1))
    muc("ĐƯỜNG ĐI"); dong(str(k["duong"]) if k["duong"] else "— (chưa có)", (0.65, 0.68, 0.75, 1))
    muc("ĐƯỜNG LUI"); dong(str(k["duong_lui"]) if k["duong_lui"] else "— (chưa có)", (0.65, 0.68, 0.75, 1))
    muc("PHÍM ĐANG GIỮ"); dong(" ".join(k["phim_giu"]) if k["phim_giu"] else "không (chế độ chỉ xem; phát lại thì lấy từ bản ghi)", (0.65, 0.68, 0.75, 1))
    muc("SỐ LẦN DÍNH (nhốt mới / khiên bật mới)"); dong(str(k["dinh"]), (1, 0.6, 0.6, 1), 13, True)
    muc("HỆ THỐNG")
    if k.get("nhip_ms"): dong(f"tính mỗi nhịp: trung vị {k['nhip_ms'][0]:.2f} ms · p99 {k['nhip_ms'][1]:.2f} ms")
    if k.get("cho_do"): dong(f"{len(k['cho_do'])} số chưa đo (dùng giá trị an toàn): " + ", ".join(k["cho_do"]), (0.65, 0.68, 0.75, 1), 9)
    # --- nhật ký ---
    _hcn(X0, H_BAN + 24, COT * O, 128, (0.07, 0.08, 0.1), (0.25, 0.27, 0.32), 4)
    for i, s in enumerate(k["log"][-9:]): _chu(X0 + 8, H_BAN + 28 + i * 13.5, s, (0.8, 0.85, 0.9, 1), 10)


def ve_ra_png(k, file, scale=1.0):
    """vẽ khung ra bitmap PNG bằng cùng hàm ve() (không chụp màn hình)"""
    NS = _ak(); import Quartz
    w, h = int(W * scale), int(H * scale)
    cs = Quartz.CGColorSpaceCreateDeviceRGB()
    cg = Quartz.CGBitmapContextCreate(None, w, h, 8, 0, cs, Quartz.kCGImageAlphaPremultipliedLast)
    Quartz.CGContextTranslateCTM(cg, 0, h); Quartz.CGContextScaleCTM(cg, scale, -scale)
    ctx = NS.NSGraphicsContext.graphicsContextWithCGContext_flipped_(cg, True)
    NS.NSGraphicsContext.saveGraphicsState(); NS.NSGraphicsContext.setCurrentContext_(ctx)
    try: ve(k)
    finally: NS.NSGraphicsContext.restoreGraphicsState()
    rep = NS.NSBitmapImageRep.alloc().initWithCGImage_(Quartz.CGBitmapContextCreateImage(cg))
    rep.representationUsingType_properties_(NS.NSBitmapImageFileTypePNG, {}).writeToFile_atomically_(file, True)


# ===================== cửa sổ =====================
def chay_cua_so():
    NS = _ak(); import objc
    from Foundation import NSObject, NSTimer
    st = {"k": None, "moi": False, "het": False}

    def doc_stdin():
        for dong in sys.stdin:
            try: st["k"], st["moi"] = json.loads(dong), True
            except ValueError: pass
        st["het"] = True

    class Vung(NS.NSView):
        def isFlipped(self): return True
        def drawRect_(self, r):
            if st["k"]: ve(st["k"])

    class DS(NSObject):
        def tick_(self, _):
            if st["het"]: NS.NSApp.terminate_(None); return
            if not st["moi"]: return
            st["moi"] = False; k = st["k"]; self.vung.setNeedsDisplay_(True)
            if k.get("chup"):
                self.vung.display(); r = self.vung.bounds(); rep = self.vung.bitmapImageRepForCachingDisplayInRect_(r)
                self.vung.cacheDisplayInRect_toBitmapImageRep_(r, rep)
                rep.representationUsingType_properties_(NS.NSBitmapImageFileTypePNG, {}).writeToFile_atomically_(k["chup"], True)
        def applicationShouldTerminateAfterLastWindowClosed_(self, a): return True

    app = NS.NSApplication.sharedApplication(); app.setActivationPolicy_(NS.NSApplicationActivationPolicyAccessory)   # không Dock, không chiếm tiêu điểm
    ds = DS.alloc().init(); app.setDelegate_(ds)
    kieu = NS.NSWindowStyleMaskTitled | NS.NSWindowStyleMaskClosable | NS.NSWindowStyleMaskMiniaturizable | NS.NSWindowStyleMaskNonactivatingPanel
    w = NS.NSPanel.alloc().initWithContentRect_styleMask_backing_defer_(NS.NSMakeRect(60, 60, W, H), kieu, NS.NSBackingStoreBuffered, False)
    w.setTitle_("Não Bot_auto"); w.setBecomesKeyOnlyIfNeeded_(True); w.setHidesOnDeactivate_(False); w.setReleasedWhenClosed_(False)
    ds.vung = Vung.alloc().initWithFrame_(NS.NSMakeRect(0, 0, W, H)); w.setContentView_(ds.vung)
    w.orderFrontRegardless()                                   # hiện lên mà KHÔNG kích hoạt app / không nhận bàn phím
    threading.Thread(target=doc_stdin, daemon=True).start()
    ds.timer = NSTimer.scheduledTimerWithTimeInterval_target_selector_userInfo_repeats_(0.04, ds, b"tick:", None, True)
    app.run()


if __name__ == "__main__":
    if "--cua-so" in sys.argv: chay_cua_so()
    else: print(__doc__)
