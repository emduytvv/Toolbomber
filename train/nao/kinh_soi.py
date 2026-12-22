"""kinh_soi.py: dùng KÍNH SOI trong trận qua BẢNG VẬT PHẨM (phím V), không cần món nằm ở ô 1–6 (người dùng 15/12/2026:
"bật V lên là dùng được full item"). Thuần (không bấm): mỗi khung trả danh sách phím cho nao.py. Hằng số: chung/hang_so.py.

Đo 15/12/2026 (trận thử 18:55, cửa sổ 1200 thu về 800): V mở bảng 5x5 ô (ô ~31 px, bước 34,25 px) cạnh nhân vật, vị trí
đổi theo chỗ đứng; giữa là ô "X"; chú thích "Mũi tên chọn ô · Enter/Alt chọn · Ctrl/Space chọn + dùng". V lần nữa đóng bảng.
Con trỏ = viền vàng quanh 1 ô. Ctrl trái (59) gửi qua key stream dùng được món đang ở khung "VẬT PHẨM Ctrl" (Radar x05 -> x04).
Kính soi: BLUEE có (cụm góc dưới-trái, ô (1,4) của bảng); HLM36 KHÔNG có (bảng chỉ có 8 món ô số + 2 khiên tự động).
Tối đa 1 Kính soi / trận (ITEMS.md).

ĐỢT 1C (15/12/2026, công tắc env SOI_SOM, mặc định bật; "0" = y hệt nhin7: lớp KinhSoiCu bên dưới):
- Soi NGAY đầu trận (không đợi 3,5 s): `KinhSoi.duoc_dung(now, t_dk, yen)` thay điều kiện `now > 3.5 and self.yen` ở nao._kinh_soi_luc_yen.
- Chọn ô Kính: bấm mũi tên tới ô, ĐỌC LẠI con trỏ (viền vàng) đúng ô Kính mới bấm Space (trước: mũi tên + Space một lượt, mù); bảng còn mở
  sau Space mà Kính còn trong bảng = chưa dùng -> thử lại (tối đa 3 lần); nguy hiểm -> đóng bảng.
- ĐỌC KẾT QUẢ: mỗi khung `nhin()` đọc hình món (nhan_dien/mon.py) trong ~13 s Kính hiện, LƯU vào `NhoSoi` (ô thùng -> loại bom / nuoc / giay /
  la), còn nhớ sau khi Kính tắt. `che()` xoá hình món khỏi ảnh trước nhin_ban.ke_dich (Giày đỏ bị nhận nhầm là máy). `muc_tieu()` = ô thùng 3 món
  còn cần (đã MAX thì bỏ), `o_cam()` = ô món lạ / thú cưỡi (tránh hẳn).
Đo 15/12/2026 (5 lượt ghi): hình món hiện ~13 s sau Space (B48: 4,42 -> 17,15 s, mất ở 17,35); cửa sổ soi = 5x5 ô quanh chỗ đứng lúc dùng
(B48 đứng (2,12): thấy (3,10) (3,12) (0,11)); đối chiếu đồ rơi sau đó: Bóng (3,12) rơi 21,29 s, Giày (3,10) 24,42 s (đúng ô)."""
import os
import cv2, numpy as np
from nhan_dien.mon import doc_soi, che_mon, con_can, MON_TOT, MON_ULTRA, MON_UU2
from chung.hang_so import MAU, LEN, XUONG, TRAI, PHAI, BUOC_O, V_PHIM, SPACE_PHIM, SOI_SOM, SOI_DUNG

X_MAU = cv2.imread(os.path.join(MAU, "v_x.png"))            # lõi ô "X" giữa bảng (20x20, góc ô + (6, 6))
KS_MAU = cv2.imread(os.path.join(MAU, "v_kinh_soi.png"))    # biểu tượng Kính soi (phần trên-trái ô, góc ô + (2, 2))


def tim_bang(a):
    """góc trên-trái ô X của bảng V (x, y) hoặc None"""
    if X_MAU is None: return None
    r = cv2.matchTemplate(a[40:600, 10:630], X_MAU, cv2.TM_CCOEFF_NORMED)
    _, s, _, p = cv2.minMaxLoc(r)
    return (p[0] + 10 - 6, p[1] + 40 - 6) if s > 0.85 else None


def o_bang(goc, i, j): return int(round(goc[0] + (i - 2) * BUOC_O)), int(round(goc[1] + (j - 2) * BUOC_O))


def tim_kinh_soi(a, goc):
    """(i, j) ô Kính soi trong bảng hoặc None"""
    if KS_MAU is None: return None
    best = (0.9, None)
    for j in range(5):
        for i in range(5):
            x, y = o_bang(goc, i, j); v = a[y:y + 31, x:x + 31]
            if v.shape[:2] != (31, 31): continue
            s = float(cv2.matchTemplate(v, KS_MAU, cv2.TM_CCOEFF_NORMED).max())
            if s > best[0]: best = (s, (i, j))
    return best[1]


def con_tro(a, goc):
    """(i, j) ô đang có viền vàng (con trỏ) hoặc None"""
    best = (25, None)
    for j in range(5):
        for i in range(5):
            x, y = o_bang(goc, i, j); v = a[max(0, y - 2):y + 33, max(0, x - 2):x + 33].astype(np.int16)
            if v.size == 0: continue
            m = (v[..., 2] > 200) & (v[..., 1] > 160) & (v[..., 0] < 120)
            m[5:-5, 5:-5] = False
            k = int(m.sum())
            if k > best[0]: best = (k, (i, j))
    return best[1]


class KinhSoiCu:
    """máy trạng thái: cho -> mo (đã bấm V) -> dung (đã chọn + Space) -> xong. Không có món: khong_co (thôi hẳn)."""
    def __init__(self):
        self.tt = "cho"; self.t = -9; self.lan = 0; self.t_dung = None

    def dang_mo(self): return self.tt in ("mo", "dung")

    def buoc(self, a, now, an_toan):
        """trả (phím [(mã, giữ)], dòng log hoặc None). an_toan: không có nguy hiểm gần (được phép mở bảng ~1 s)."""
        if self.tt in ("xong", "khong_co"): return [], None
        if self.tt == "cho":
            if not an_toan or now - self.t < 3.0: return [], None
            self.tt, self.t = "mo", now; self.lan += 1
            return [(V_PHIM, 0.08)], f"Kính soi: bấm V mở bảng vật phẩm (lần {self.lan}, {now:.1f}s)"
        goc = tim_bang(a)
        if self.tt == "mo":
            if goc is None:
                if now - self.t > 1.2:   # bảng không mở: thử lại sau (tối đa 3 lần)
                    self.tt = "cho" if self.lan < 3 else "khong_co"; self.t = now
                    return [], f"Kính soi: không thấy bảng V sau 1,2 s ({now:.1f}s)"
                return [], None
            if not an_toan:   # có nguy hiểm: đóng bảng, né trước
                self.tt, self.t = "cho", now
                return [(V_PHIM, 0.08)], f"Kính soi: nguy hiểm -> đóng bảng ({now:.1f}s)"
            ks = tim_kinh_soi(a, goc); ct = con_tro(a, goc) or (2, 2)
            if ks is None:
                self.tt = "khong_co"
                return [(V_PHIM, 0.08)], f"Kính soi: bảng V KHÔNG có Kính soi -> thôi dùng ({now:.1f}s)"
            phim = []
            for _ in range(abs(ks[0] - ct[0])): phim += [(TRAI if ks[0] < ct[0] else PHAI, 0.06), (-1, 0.1)]
            for _ in range(abs(ks[1] - ct[1])): phim += [(LEN if ks[1] < ct[1] else XUONG, 0.06), (-1, 0.1)]
            phim.append((SPACE_PHIM, 0.08))
            self.tt, self.t = "dung", now
            return phim, f"Kính soi: ô {ks}, con trỏ {ct} -> chọn + dùng (Space) ({now:.1f}s)"
        if self.tt == "dung" and now - self.t > 0.5:
            if goc is not None:   # bảng còn mở: đóng lại
                self.tt = "xong"; self.t_dung = self.t
                return [(V_PHIM, 0.08)], f"Kính soi: bảng còn mở sau Space -> bấm V đóng ({now:.1f}s)"
            self.tt = "xong"; self.t_dung = self.t
            return [], f"Kính soi: đã dùng ({self.t:.1f}s), soi 12 s"
        return [], None


# ---------------- đợt 1C: nhớ món qua Kính + máy trạng thái mới ----------------
# SOI_SOM (công tắc trong chung/hang_so.py): soi ngay + đọc con trỏ + đọc / nhớ món; tắt = KinhSoiCu (hành vi nhin7)
SOI_T_MIN = float(os.environ.get("SOI_T_MIN", "0"))              # s kể từ lúc điều khiển được: được mở bảng V. NGƯỜI DÙNG CHỐT 16/12/2026: dùng Kính từ giây 0 (nao.py chỉ đợi thu đủ 15 khung nền Radar ~1 s, để bảng V không lọt vào nền)
SOI_S = float(os.environ.get("SOI_S", "13.5"))                   # s: hình món hiện sau Space (đo B48: 12 s + ~1 s mờ dần)
SOI_DOC_THEM = 1.5                                               # s: còn đọc thêm sau SOI_S (hình cuối còn trên ảnh trễ)
SOI_LA_KHUNG = int(os.environ.get("SOI_LA_KHUNG", "3"))          # món lạ phải thấy >= chừng này khung cùng chỗ mới nhận (mảng giả sống 1–2 khung)
SOI_LOAI_KHUNG = int(os.environ.get("SOI_LOAI_KHUNG", "2"))      # bom / nuoc / giay (khớp mẫu) phải thấy >= chừng này khung mới ghi vào nhớ
SOI_LA_S = float(os.environ.get("SOI_LA_S", "4.0"))              # s sau khi dùng Kính: chỉ trong chừng này mới nhận món LẠ (hình soi hiện ngay từ khung đầu; thú đi theo người / bóng nước hiện sau là giả)
SOI_R = int(os.environ.get("SOI_R", "2"))                        # ô: bán kính vùng soi, khối vuông (2 = 5x5 quanh ô đứng lúc dùng). ĐO 16/12/2026 (94 lượt log "Kính soi: thấy món" + vị trí thân): cách tâm người <= 2 ô theo cả 2 trục (trung vị 2,05; vài ca lệch là mất vị trí). 0 = coi cả bàn (như cũ)
SOI_CUM = os.environ.get("SOI_CUM", "0") != "0"                  # (mặc định TẮT) vùng soi chỉ 5x5: chưa mở bảng V cho tới khi đứng ở chỗ có >= SOI_CUM_N khối trong vùng 5x5 (hoặc quá SOI_CUM_T s kể từ lúc điều khiển được); trong lúc đó vẫn farm
SOI_CUM_N = int(os.environ.get("SOI_CUM_N", "10"))               # số ô khối (thùng X / khối V) tối thiểu trong 5x5 quanh người
SOI_CUM_T = float(os.environ.get("SOI_CUM_T", "8"))              # s: quá chừng này thì dùng Kính ở chỗ đang đứng
SOI_LA_DICH = 4                                                  # px: tâm hình lạ lệch quá chừng này giữa 2 khung = đang di chuyển (thú, hiệu ứng), không phải hình soi: đếm lại từ 1


class NhoSoi:
    """ô thùng -> món (bom / nuoc / giay / la) đọc qua Kính soi, giữ tới khi thùng vỡ. Thuần: nao.py gọi `cap_nhat` mỗi khung có hình."""
    def __init__(self):
        self.d = {}   # ô -> {"loai", "bx", "n", "t0", "t1", "vo"}; "n" = số khung thấy
        self.phieu = {}   # (ô, loại) -> số khung (chọn loại theo số phiếu)
        self.tam_la = {}  # ô -> tâm px hình lạ khung trước
        self.vung = None  # SOI_R: tập ô trong vùng soi (khối vuông quanh ô đứng lúc dùng); None = chưa dùng / coi cả bàn

    def dat_vung(self, o):
        """ô đứng lúc dùng Kính -> vùng soi (SOI_R ô mỗi phía). SOI_R <= 0: không giới hạn"""
        if SOI_R <= 0: return
        self.vung = {(o[0] + dc, o[1] + dr) for dc in range(-SOI_R, SOI_R + 1) for dr in range(-SOI_R, SOI_R + 1)}

    def trong_vung(self, o): return self.vung is None or o in self.vung

    def rong(self, o):
        """thùng o đã soi mà không hiện đồ = RỖNG (chỉ khi o TRONG vùng soi, Kính đã dùng); ngoài vùng = CHƯA BIẾT (False). Món lạ / món thấy rồi: không rỗng"""
        return self.vung is not None and o in self.vung and o not in self.d

    def cap_nhat(self, items, now, bong=(), may=()):
        """items = doc_soi(...). bong = ô bóng đang thấy, may = [(cột, hàng chân)] máy / người: bỏ hình LẠ ở đó (bóng nước, máy lọt qua)."""
        for it in items:
            o, loai = it["o"], it["loai"]
            if loai == "la":
                if o in bong or o[1] < 2: continue   # hàng 0–1: bot không vào (thanh trên che mũi tên), bóng máy / thú ở đó hay lẫn hình soi
                if any(abs(o[0] - c) <= 1 and -2 <= o[1] - r <= 0 for c, r in may): continue
            if loai == "la":   # hình soi đứng yên: tâm lệch > SOI_LA_DICH px giữa 2 khung = thú / hiệu ứng -> đếm lại
                tam = (it["bx"][0] + it["bx"][2] / 2, it["bx"][1] + it["bx"][3] / 2); cu = self.tam_la.get(o)
                if cu is not None and (abs(cu[0] - tam[0]) > SOI_LA_DICH or abs(cu[1] - tam[1]) > SOI_LA_DICH): self.phieu[(o, "la")] = 0
                self.tam_la[o] = tam
            self.phieu[(o, loai)] = self.phieu.get((o, loai), 0) + 1
            # loại thắng = nhiều phiếu nhất ở ô này (hoà: loại khớp mẫu hơn "la")
            thang = max((k for k in self.phieu if k[0] == o), key=lambda k: (self.phieu[k], k[1] != "la"))
            e = self.d.setdefault(o, {"n": 0, "t0": now, "vo": False})
            e.update(loai=thang[1], n=self.phieu[thang], t1=now)
            if it["loai"] == thang[1] or "bx" not in e: e["bx"] = it["bx"]

    def chac(self, o):
        e = self.d.get(o)
        if e is None: return False
        return e["n"] >= (SOI_LA_KHUNG if e["loai"] == "la" else SOI_LOAI_KHUNG)

    def nho(self):
        """{ô: loại} các món đã chắc (thấy đủ khung), kể cả thùng đã vỡ (món rơi xuống sàn)"""
        return {o: e["loai"] for o, e in self.d.items() if self.chac(o)}

    def bx_hien(self, now, het=1.0):
        """khung px các hình món đang hiện (thấy trong `het` s qua) để che_mon: món khớp mẫu che ngay từ khung đầu, món lạ khi đã chắc"""
        return [{"bx": e["bx"]} for o, e in self.d.items() if now - e["t1"] <= het and (e["loai"] != "la" or self.chac(o))]

    def o_cam(self):
        """ô cấm: món lạ chắc (thú cưỡi, đĩa bay, phi tiêu, nhẫn…): không đi vào, không nhặt, kể cả sau khi thùng vỡ"""
        return {o for o, e in self.d.items() if e["loai"] == "la" and self.chac(o)}

    def danh_dau_vo(self, hop):
        """thùng đã vỡ (ô không còn trong hop) -> món thành đồ rơi: đánh dấu 'vo' (nao: do_roi thấy món thì nhặt, không thấy thì bỏ nhớ qua `bo`)"""
        for o, e in self.d.items():
            if o not in hop: e["vo"] = True

    def bo(self, o): self.d.pop(o, None)

    def muc_tieu(self, chi_so=None, p=None):
        """[(loại, ô)] thùng có món 3 loại còn cần (bom / nuoc / giay ngang giá; đã MAX thì bỏ), chưa vỡ; gần p (cột, hàng) trước nếu có p"""
        ds = [(l, o) for o, l in self.nho().items() if l in MON_TOT + MON_ULTRA + MON_UU2 and not self.d[o]["vo"] and con_can(l, chi_so)]
        if p is not None: ds.sort(key=lambda x: abs(x[1][0] - p[0]) + abs(x[1][1] - p[1]))
        return ds


class KinhSoi(KinhSoiCu):
    """máy trạng thái: cho -> mo (đã bấm V) -> chon (đã bấm mũi tên, kiểm con trỏ) -> dung (đã Space) -> xong; khong_co = thôi hẳn.
    SOI_SOM=0: y hệt KinhSoiCu. `nhin()` đọc món + `che()` xoá hình món khỏi ảnh: nao gọi MỖI khung (không phụ thuộc `yen`)."""
    def __init__(self):
        super().__init__()
        self.nho = NhoSoi(); self.t_nhin = -1.0; self.ok = None; self.n_chon = 0; self.n_space = 0; self.ks_o = None; self.t_ok = None; self.t_vao = None

    def dang_mo(self): return self.tt in ("mo", "chon", "dung")

    def nhat_them(self, now):
        """NHAT_KINH_DUONG (luật 49): vừa nhặt 1 Kính rơi -> mở lại máy (cho -> bảng V -> chọn Kính -> Space) nếu máy đã xong / thôi và không còn đang soi. Trả True nếu mở lại."""
        if self.tt not in ("xong", "khong_co") or (self.t_dung is not None and now - self.t_dung <= SOI_S + 1.0): return False
        self.tt, self.t, self.lan, self.n_space, self.n_chon = "cho", now, 0, 0, 0
        self.nho.vung = None; self.ok = None; self.t_ok = None   # vùng soi đặt lại lúc dùng (nao._soi_nhin dat_vung)
        return True

    def dang_soi(self, now):
        """Kính đang hiện hình trên bàn (ước tính theo giờ dùng)"""
        return SOI_SOM and self.t_dung is not None and now - self.t_dung <= SOI_S + 1.0

    def duoc_dung(self, now, t_dk, yen):
        """điều kiện cho nao._kinh_soi_luc_yen (thay `now > 3.5 and self.yen`): đã điều khiển được >= SOI_T_MIN s và đang yên"""
        if not SOI_SOM: return t_dk is not None and now > 3.5 and yen
        return t_dk is not None and now - t_dk >= SOI_T_MIN and yen

    def che(self, a, now):
        """ảnh đã xoá hình món (đưa vào ke_dich); không có hình món thì trả chính a"""
        return che_mon(a, self.nho.bx_hien(now)) if SOI_SOM and self.t_dung is not None else a

    def nhin(self, a, now, hop=None, bong=(), may=()):
        """đọc hình món trong ảnh (chỉ khi Kính đang hiện). Trả danh sách dòng log (nao thêm vào v.log). Mỗi `now` chỉ đọc 1 lần.
        Gọi `nhin` TRƯỚC `che` trong cùng khung (hình mới hiện ở khung đầu được che ngay). may = máy (ke_dich) + mũ đỏ bạn (cac_mu): [(cột, hàng chân)]."""
        if not SOI_SOM or self.t_dung is None or now == self.t_nhin: return []
        if now > self.t_dung + SOI_S + SOI_DOC_THEM: return []
        self.t_nhin = now; ghi = []
        n0 = len(self.nho.d)
        its = doc_soi(a, hop)
        if now - self.t_dung > SOI_LA_S: its = [x for x in its if x["loai"] != "la"]
        self.nho.cap_nhat(its, now, bong, may)
        if hop is not None: self.nho.danh_dau_vo(hop)
        if self.t_ok is None and self.nho.nho():
            self.t_ok = now; self.ok = True
            ghi.append(f"Kính soi: thấy món {sorted(self.nho.nho().items())} ({now:.1f}s)")
        elif self.ok is None and now - self.t_dung > 2.0 and not self.nho.d:
            self.ok = False
            ghi.append(f"Kính soi: bảng đã đóng nhưng KHÔNG thấy hình món nào sau 2 s (cửa sổ soi trống hoặc dùng hụt) ({now:.1f}s)")
        return ghi

    def buoc(self, a, now, an_toan):
        if not SOI_SOM: return super().buoc(a, now, an_toan)
        if self.tt in ("xong", "khong_co"): return [], None
        if self.tt == "cho":
            if not an_toan or now - self.t < 3.0: return [], None
            self.tt, self.t = "mo", now; self.lan += 1; self.n_chon = 0; self.t_vao = now
            return [(V_PHIM, 0.08)], f"Kính soi: bấm V mở bảng vật phẩm (lần {self.lan}, {now:.1f}s)"
        goc = tim_bang(a)
        if self.tt in ("mo", "chon"):
            if goc is None:
                if now - self.t > 1.2:   # bảng không mở / đã đóng: thử lại sau (tối đa 3 lần)
                    self.tt = "cho" if self.lan < 3 else "khong_co"; self.t = now
                    return [], f"Kính soi: không thấy bảng V sau 1,2 s ({now:.1f}s)"
                return [], None
            if not an_toan:   # có nguy hiểm: đóng bảng, né trước
                self.tt, self.t = "cho", now
                return [(V_PHIM, 0.08)], f"Kính soi: nguy hiểm -> đóng bảng ({now:.1f}s)"
            ks = tim_kinh_soi(a, goc); ct = con_tro(a, goc)
            if ks is None and SOI_DUNG and self.ks_o is not None and (ct is not None or self.tt == "chon"):
                # ĐỢT 2a bước 7 (16/12/2026; BLUEE báo "KHÔNG có Kính soi" 5/5 trận tu1 / tu2): con trỏ đã tới ô Kính thì viền vàng + hiệu ứng chọn che hình Kính nên
                # khớp mẫu trả None dù Kính vẫn ở đó (ảnh 015324 2,88 s: tim_kinh_soi None, con_tro (1, 4) = đúng ô Kính thấy ở 2,24 s). Dùng ô Kính nhớ từ lần thấy đầu.
                ks = self.ks_o
            if ks is None:
                self.tt = "khong_co"
                return [(V_PHIM, 0.08)], f"Kính soi: bảng V KHÔNG có Kính soi -> thôi dùng ({now:.1f}s)"
            self.ks_o = ks
            if ct == ks:   # con trỏ ĐÃ đúng ô Kính (đọc từ ảnh) -> Space
                self.tt, self.t = "dung", now
                return [(SPACE_PHIM, 0.08)], f"Kính soi: con trỏ {ct} đúng ô Kính {ks} -> chọn + dùng (Space) ({now:.1f}s)"
            if self.tt == "chon" and ct is None:   # đã bấm mũi tên mà không đọc được con trỏ (viền vàng bị che): coi như tới nơi, Space (như bản cũ), KHÔNG bấm mũi tên lần nữa
                self.tt, self.t = "dung", now
                return [(SPACE_PHIM, 0.08)], f"Kính soi: không đọc được con trỏ sau mũi tên, coi là tới ô Kính {ks} -> Space ({now:.1f}s)"
            if self.tt == "chon" and self.n_chon >= 3:   # 3 lượt mũi tên mà con trỏ vẫn sai: đóng bảng, thử lại sau
                self.tt, self.t = "cho", now
                return [(V_PHIM, 0.08)], f"Kính soi: con trỏ {ct} không tới được ô Kính {ks} sau 3 lượt -> đóng bảng ({now:.1f}s)"
            tu = ct or (2, 2)   # không đọc được con trỏ: giả định ô giữa (như bản cũ)
            phim = []
            for _ in range(abs(ks[0] - tu[0])): phim += [(TRAI if ks[0] < tu[0] else PHAI, 0.06), (-1, 0.1)]
            for _ in range(abs(ks[1] - tu[1])): phim += [(LEN if ks[1] < tu[1] else XUONG, 0.06), (-1, 0.1)]
            self.tt, self.t = "chon", now; self.n_chon += 1
            return phim, f"Kính soi: ô Kính {ks}, con trỏ {ct} -> bấm mũi tên, kiểm lại con trỏ (lượt {self.n_chon}) ({now:.1f}s)"
        if self.tt == "dung" and now - self.t > 0.5:
            if goc is not None:   # bảng còn mở sau Space
                if tim_kinh_soi(a, goc) is not None:   # Kính còn trong bảng = Space chưa ăn: chọn lại
                    self.n_space += 1
                    if self.n_space >= 3: self.tt = "khong_co"; return [(V_PHIM, 0.08)], f"Kính soi: Space không ăn sau 3 lần -> thôi ({now:.1f}s)"
                    self.tt, self.t = "chon", now; self.n_chon = 0
                    return [], f"Kính soi: Space chưa ăn (Kính còn trong bảng), kiểm lại con trỏ ({now:.1f}s)"
                self.tt = "xong"; self.t_dung = self.t
                return [(V_PHIM, 0.08)], f"Kính soi: đã dùng (Kính hết khỏi bảng), bấm V đóng bảng ({now:.1f}s)"
            self.tt = "xong"; self.t_dung = self.t
            return [], f"Kính soi: đã dùng ({self.t:.1f}s), soi ~{SOI_S:.0f} s; bảng mở {self.t - (self.t_vao or self.t):.1f} s"
        return [], None
