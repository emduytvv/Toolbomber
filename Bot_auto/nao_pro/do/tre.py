"""BÀN CẢNH CÓ MẠNG TRỄ (review lô 6, mục 4: offline đạt mà đánh thật hỏng vì bàn cũ không có trễ, không có pha farm). Không đụng game, chỉ đọc bản ghi.

Hồ sơ trễ lấy từ MỘT trận thật mạng xấu (mặc định 091251): từng lúc trễ khứ hồi (s["tre_mang"] + 45 ms), lúc nào có gói về, lúc vị trí báo về đứng im dù hình đang chạy (máy chủ không nhận lệnh),
lúc máy chủ sửa vị trí. Mô hình (khung giờ của máy mình, canh.py `tre=`): máy chủ thấy mình ở chỗ hình đã đứng `rtt` giây trước và chấm trúng tia ở ĐÓ; bóng mình hiện muộn `rtt`;
thế giới chỉ mới lại khi có gói; lúc máy chủ sửa vị trí thì hình bật về chỗ máy chủ thấy. Máy + bom máy + thùng + chỉ số của mình đi theo bản ghi (máy không phản ứng), tắt mọi đồ cứu.

    python tre.py ca                         các ca của 091251: 5,96 (#4) · 21,33 (#40, phát lại mở) · 44,38 · 51,95        (so bản cũ: NAO_CU=thư mục bản đóng băng)
    python tre.py tran 060434 [--khong-tre] [--giay 180]      chạy CẢ TRẬN từ giây 0 (có pha farm), chèn hồ sơ trễ của 091251 lặp lại; đếm dính, hết đường, nối / đòn lúc dữ liệu cũ
    python tre.py khoa                       6 ca máy khoá thật của lô 5, bóng máy lệch ±2 nhịp: dính / hết đường / số lần huỷ vòng
    python tre.py mo 091251 [--tu 20 --den 23]                PHÁT LẠI MỞ: đúng mẫu + hướng game nhận + lệnh Space thật của bản ghi, in quả nối não muốn bấm (không đổi vệt)
"""
import argparse, bisect, glob, gzip, json, os, sys
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
from canh import Canh, GOC, DH, Phim, vong_pro
from doc import NguonPhatLai, mau_tu_s
from duong import VEC, o_, o_cua
BG = os.path.join(GOC, "do_dac", "ban_ghi")


def file_(t): return sorted(glob.glob(os.path.join(BG, f"2026*_{t}_pro.jsonl.gz")))[-1]


class HoSo:
    """hồ sơ trễ theo giây trận của 1 bản ghi mạng xấu. lap = True: hết hồ sơ thì lặp lại từ đầu (chèn vào trận dài hơn)"""
    def __init__(self, f, lap=False):
        ng = NguonPhatLai(f, 0); self.G = []; self.R = []; self.P = []; self.S = []; self.Dg = []; goi = None; sv = None; e_cu = None; t_e = None; di = 0.0; xy = None; mo = None
        while True:
            m = ng.lay()
            if m is None:
                if ng.het: break
                continue
            s = ng.s
            if s["man"] != 4 or s.get("xong") or s["gio"] < 0.05: continue
            me = next((x for x in s["nguoi"] if x["minh"]), None)
            if me is None or me["guc"]: continue
            g = s["gio"]; self.G.append(g); self.R.append((s.get("tre_mang") or 0.04) + 0.045); self.P.append(s.get("goi") != goi); goi = s.get("goi")
            z = (s.get("sua_vt") or [0, 0])[1]; self.S.append(sv is not None and z > sv); sv = z
            e = (me["x2"], me["y2"]); self.Dg.append(False)
            if e != e_cu or me["nhot"]:                                    # vị trí báo về vừa đổi: khép đoạn đứng im (nếu đủ dài + hình đã chạy xa)
                if mo is not None and g - t_e > 0.3 and di > 40:
                    for k in range(mo, len(self.G) - 1): self.Dg[k] = True
                e_cu = e; t_e = g; di = 0.0; mo = len(self.G) - 1
            elif xy is not None: di += abs(me["x"] - xy[0]) + abs(me["y"] - xy[1])
            xy = (me["x"], me["y"])
        self.dai = self.G[-1] - self.G[0]; self.lap = lap

    def _k(self, g):
        if self.lap: g = self.G[0] + (g - self.G[0]) % self.dai
        return min(max(bisect.bisect_right(self.G, g) - 1, 0), len(self.G) - 1)
    def rtt(self, g): return self.R[self._k(g)]
    def dong(self, g): return self.Dg[self._k(g)]
    def _co(self, ds, g1, g2):
        a, b = self._k(g1), self._k(g2); return any(ds[a + 1:b + 1]) if b >= a else any(ds[a + 1:]) or any(ds[:b + 1])
    def goi(self, g1, g2): return self._co(self.P, g1, g2)
    def sua(self, g1, g2): return self._co(self.S, g1, g2)


def tom(r):
    return {"dinh": [(d[0], d[1], d[3]) for d in r.ds_dinh], "het_duong": r.het_duong, "qua": len(r.bong), "noi_luc_cu": r.noi_cu, "nhip_cu_pt": round(100 * r.cu[0] / max(r.cu[1], 1), 1)}


def ca():
    """các ca của 091251: bản đang chạy (hoặc NAO_CU) có dính không. no_that + nap_lenh; 44,38 và 51,95 thêm hồ sơ trễ của chính trận đó"""
    f = file_("091251"); c = Canh(f); hs = HoSo(f); ban = os.environ.get("NAO_CU", "bản đang sửa")
    print(f"=== {ban} · trận 091251, tắt đồ cứu")
    for ten, moc, dai, tre in (("5,96 s: farm #4 hiện trễ 349 ms, nổ sớm hơn lịch (chưa bật mô hình trễ: lỗi là LỊCH NỔ)", (4.0, 5.0, 5.5, 5.8), 2.6, None), ("5,96 s: như trên + mô hình trễ", (4.0, 5.0, 5.5, 5.8), 2.6, hs),
                                ("9,06 s: farm #8 nổ lúc khiên vừa hết, vị trí báo về lệch ~85 px (review: chưa chốt ô trúng)", (8.3, 8.6, 8.8), 1.8, hs),
                                ("44,38 s: farm #92 thấy muộn 2,8 s; máy chủ còn thấy mình ở (0,4)", (43.2, 43.3, 43.48, 43.6), 2.2, hs), ("51,95 s: #112 / #113 + #114 nổ, máy chủ còn thấy mình ở (5,6) rồi (4,6). Từ 50,3 (vừa thoát nhốt, còn bất tử)", (50.3, 50.45, 50.6, 50.75, 50.95, 51.05, 51.25), 2.0, hs)):      # ca 49,31 (tia Đinh): KHÔNG dựng lại ở đây (bàn tắt món nên không có Đinh; #111 trong bản ghi nổ theo Đinh). Sửa ở chỗ khác: dữ liệu cũ thì không mở Đinh lướt, Space trên Đinh được giữ tới khi Đinh mất (kiem_pro.kiem_cu)
        n = d = 0; ct = []
        for g in moc:
            r = c.chay(g, dai, no_that=True, nap_lenh=True, tre=tre, ca_bat_tu=True)
            if r is None: ct.append((g, "bỏ: cảnh bắt đầu lúc đang che / trong tia")); continue
            n += 1; d += bool(r.ds_dinh); ct.append((g, "DÍNH" if r.ds_dinh else "thoát", [(x[0], x[1]) for x in r.ds_dinh], "hết đường", r.het_duong, "nối lúc cũ", len(r.noi_cu)))
        print(f"{ten}: {n} cảnh, dính {d}"); [print("     từ giây", *z) for z in ct]
    sys.stdout.flush()


def tran(ten, co_tre=True, giay=180.0, tu=0.6):
    c = Canh(file_(ten)); hs = HoSo(file_("091251"), lap=True) if co_tre else None
    r = c.chay(tu, giay, tre=hs, tiep=True, chi_so_ghi=True)
    z = tom(r); ds = sorted(c.v.tinh) if False else None; lenh = [k for _, a, k in r.sk if a == "pro_don"]; vt = [k for _, a, k in r.sk if a == "pro_vong_tha"]
    print(f"{ten} từ giây {tu}, {'CHÈN TRỄ 091251' if co_tre else 'không trễ'} [{os.environ.get('NAO_CU', 'bản đang sửa')}]: dính {len(z['dinh'])} {z['dinh']}, hết đường {len(z['het_duong'])} {z['het_duong'][:12]}, quả {z['qua']} "
          f"(farm {sum(k['kieu'] == 'farm' for k in lenh)}, múa {sum(k['kieu'] == 'mua' for k in lenh)}, nối theo vòng {len(vt)}, đòn lẻ {sum(k['kieu'] not in ('farm', 'mua') and not k['kieu'].startswith('vong') for k in lenh)}), "
          f"nhịp não coi là dữ liệu cũ {z['nhip_cu_pt']} %, NỐI / ĐÒN lúc dữ liệu cũ hoặc trễ >= 0,2 s: {len(z['noi_luc_cu'])} {z['noi_luc_cu'][:8]}, sự kiện pro_mang {sum(a == 'pro_mang' for _, a, _ in r.sk)}, bóng hiện trễ {sum(a == 'pro_bong_tre' for _, a, _ in r.sk)}, bật vị trí {sum(x[1] == 'bật vị trí' for x in r.su)}", flush=True)
    return r


KHOA = (("060434", 40.33, 85), ("060434", 40.87, 89), ("060434", 71.15, 148), ("060434", 117.42, 231), ("060749", 65.90, 135), ("060434", 120.58, 237))      # 6 ca máy khoá thật của lô 5 (review lô 5): giây rút, bóng máy


def khoa():
    """6 ca khoá thật của lô 5: chạy lại từ 1,2 / 0,9 s trước lúc rút, bóng máy hiện sớm / đúng / muộn 2 nhịp, tắt đồ cứu: phải không dính; đếm lần huỷ vòng theo từng kiểu (mã máy = đã kiểm, re:mã = nhánh rẽ)"""
    C = {}; tong = [0, 0, 0]
    for f, g, id_ in KHOA:
        c = C.get(f) or C.setdefault(f, Canh(file_(f))); n = d = hd = 0; huy = []
        for g0 in (g - 1.2, g - 0.9):
            for l in (-0.0167, -0.0083, 0.0, 0.0083, 0.0167):
                r = c.chay(round(g0, 2), 2.4, them={id_: l})
                if r is None: continue
                n += 1; d += bool(r.ds_dinh); hd += bool(r.het_duong); huy += [str(k["huy"])[:3] for _, a, k in r.sk if a == "pro_rut_chac" and k.get("huy")]
        tong[0] += n; tong[1] += d; tong[2] += hd; print(f"{f} giây {g} #{id_}: {n} lượt, dính {d}, hết đường {hd}, huỷ vòng vì máy khoá {len(huy)} (nhánh rẽ {sum(h == 're:' for h in huy)})", flush=True)
    print(f"TỔNG 6 ca khoá lô 5: {tong[0]} lượt, dính {tong[1]}, hết đường {tong[2]}")


def mo(ten, tu=0.0, den=999.0, ke=("pro_vong_tha", "pro_vong", "pro_het_duong", "pro_mang", "pro_bong_tre", "pro_rut_chac", "pro_lo_xo", "pro_lo_xo_xong", "pro_thoat", "pro_cua_trai_y", "pro_luot_mo", "pro_mon")):
    """PHÁT LẠI MỞ (cách của người soi lô 6): não chạy trên đúng mẫu của bản ghi, giữ hướng game đã nhận, Space của não KHÔNG tính, lệnh Space thật của bản ghi mới nạp vào cửa. Đồng hồ ngân sách giả (tất định)"""
    f = file_(ten); ng = NguonPhatLai(f, 0); sk = []; dk = Phim(); v = vong_pro.VongPro(dk, None, "mở", lambda a, **k: sk.append((v.ban.mau.gio if v.ban.mau else 0.0, a, k)), xem=True, tsp=vong_pro.doc_tsp())
    lenh = [(d["t"], d["o"]) for d in (json.loads(l) for l in gzip.open(f, "rt") if '"sk":"dat"' in l[:60])]; kl = 0; tui = {}; o_do = ()
    for l in gzip.open(f, "rt"):
        if '"sk":"vao_tran"' in l[:60]: d = json.loads(l); o_do = d.get("o_do") or (); break
    while True:
        m = ng.lay()
        if m is None:
            if ng.het: break
            continue
        s = ng.s
        if s["man"] != 4 or not s.get("luoi"): continue
        if s["gio"] > den: break
        hn = s.get("huong_nhan"); dk.giu = dk.phim = next((h for h, a in enumerate(VEC) if hn and tuple(hn) == a), None); DH.n = 0
        while kl < len(lenh) and lenh[kl][0] <= s["t"]:
            if v.ban.minh is not None: v.nao.cua.da_bam_space(lenh[kl][1], lenh[kl][0], max(v.ban.minh.suc, 1))
            kl += 1
        v.xu_ly(s, ng.kieu_bong, o_do, m)
    for g, a, k in sk:
        if a in ke and tu <= g <= den: print(f"  [{g:6.2f}] {a}", {x: y for x, y in k.items() if x not in ("t",)})
    return sk


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); ap.add_argument("viec", choices=("ca", "tran", "mo", "khoa")); ap.add_argument("tran", nargs="*"); ap.add_argument("--khong-tre", action="store_true"); ap.add_argument("--giay", type=float, default=180.0); ap.add_argument("--tu", type=float, default=None); ap.add_argument("--den", type=float, default=999.0); a = ap.parse_args()
    if a.viec == "ca": ca()
    elif a.viec == "khoa": khoa()
    elif a.viec == "tran": [tran(t, not a.khong_tre, a.giay, 0.6 if a.tu is None else a.tu) for t in a.tran]
    else: [mo(t, a.tu or 0.0, a.den) for t in a.tran]
