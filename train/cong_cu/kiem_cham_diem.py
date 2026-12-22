"""kiem_cham_diem.py: kiểm bộ chấm tự động (đợt 1A) trên 4 lượt nhin7 đã ghi, KHÔNG cần game.
    .venv/bin/python train/cong_cu/kiem_cham_diem.py
Tiêu chí: 4 điểm cũ khớp bảng; 4 Kim; 4 gục; 16 cụm trúng (8 vòng khiên + 8 pet) nhận hoặc đánh dấu NGHI; superman không tính là trúng."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from chung.hang_so import GHI
from cong_cu.cham_diem import cham

CU = {"20261215_214545_bluee_tap_boss": 92.3, "20261215_214545_hlm36_tap_boss": 33.4,
      "20261215_214805_bluee_tap_boss": 62.9, "20261215_214805_hlm36_tap_boss": 91.5}
# 16 cụm tay (Codex 1 §1.4): (t vòng 1, vòng 2, pet 1, pet 2). Dung sai 0,6 s
TAY = {"20261215_214545_bluee_tap_boss": [("khien", 43.83), ("khien", 54.76), ("pet", 81.70), ("pet", 115.36)],
       "20261215_214545_hlm36_tap_boss": [("khien", 8.98), ("khien", 22.10), ("pet", 33.76), ("pet", 40.03)],
       "20261215_214805_bluee_tap_boss": [("khien", 24.96), ("khien", 30.34), ("pet", 37.70), ("pet", 45.79)],
       "20261215_214805_hlm36_tap_boss": [("khien", 56.80), ("khien", 61.41), ("pet", 95.98), ("pet", 100.18)]}
ok = True; kim = guc = nhan = nghi_n = 0
for d, diem in CU.items():
    kq = cham(os.path.join(GHI, d, "quyet_dinh.txt"))
    dung = abs(kq["diem"] - diem) < 0.05; ok &= dung
    kim += kq["cuu_kim"]; guc += kq["guc"]
    thieu = []
    for loai, t in TAY[d]:
        d1 = [x for x in kq["_dot"] if x["loai"] == loai and abs(x["t"] - t) <= 0.6]
        if not d1: thieu.append((loai, t))
        elif d1[0]["nghi"]: nghi_n += 1; nhan += 1
        else: nhan += 1
    print(f"{d[:15]} {d[16:21]}: cu {kq['diem']} ({'OK' if dung else 'LECH'}), moi {kq['khoang']}, Kim {kq['cuu_kim']}, guc {kq['guc']}, thieu cum: {thieu}")
    ok &= not thieu
print(f"Kim {kim}/4, guc {guc}/4, cum nhan {nhan}/16 (trong do nghi {nghi_n})")
ok &= kim == 4 and guc == 4 and nhan == 16
# 16/12: nghi guc nham bi chan dung bac (chet that + tool nhan mu do nick kia): 3 luot nay KHONG duoc la nham.
# 17/12 (bo cham moc moi): 2 luot guc nham that (tu4) nay duoc chan dung THEO NEN giai quyet (guc_sua): 030210 BLUEE song het tran, 031053 HLM36 guc that ~138 s
# -> khong con nham, kiem them song. Bo qua neu thieu du lieu
SONG_MONG = {"20261216_030210_bluee_tap_boss": (185.0, 999.0), "20261216_031053_hlm36_tap_boss": (130.0, 145.0)}
for d, nham_mong in [("20261216_050331_hlm36_tap_boss", False), ("20261216_051048_bluee_tap_boss", False), ("20261216_044351_bluee_tap_boss", False),
                     ("20261216_030210_bluee_tap_boss", False), ("20261216_031053_hlm36_tap_boss", False)]:
    f = os.path.join(GHI, d, "quyet_dinh.txt")
    if not os.path.exists(f): continue
    kq = cham(f); dung = bool(kq["nham"]) == nham_mong
    if d in SONG_MONG: dung = dung and SONG_MONG[d][0] <= kq["song"] <= SONG_MONG[d][1] and bool(kq.get("guc_sua"))
    ok &= dung
    print(f"{d[:15]} {d[16:21]}: nham {kq['nham']} ({'OK' if dung else 'LECH'}), song {kq['song']}/{kq['T']}, moi {kq['khoang']}")

# 17/12 (sua Kim / bot cuoi / khien xanh): CHUAN MOC MOI do Codex doi chieu video (tai_lieu/phan_tich/20261217_tu19_20_tong_hop.md muc 1 + 6): 8 tran tu19+tu20 = 39 dot dinh THAT
# (36 ca + 3 dot bo sung). Moi dot: (loai, giay, dung sai). Bo cham phai ra DUNG loai + dung so (chi tinh dot CHAC; nghi / thu / bot_khong_ro khong vao diem).
M = "20261217_"
THAT = {M + "103626_hlm36_tc15_tap_boss": [("khien", 10.8), ("khien", 24.4), ("pet", 83.6), ("pet", 117.8), ("guc", 123.7)],
        M + "103627_bluee_xk6_tap_boss": [("khien", 45.5), ("khien", 51.8), ("kim", 69.0), ("guc", 82.4)],
        M + "103805_bluee_xk6_tap_boss": [("khien", 39.4), ("khien", 45.0), ("kim", 49.9), ("pet", 58.8), ("guc", 66.2)],
        M + "103845_hlm36_tc15_tap_boss": [("khien", 15.8), ("khien", 37.8), ("kim", 43.0), ("pet", 50.5), ("guc", 62.2)],
        M + "111005_bluee_xk6_tap_boss": [("khien", 23.4), ("khien", 28.3), ("pet", 48.9), ("kim", 50.0), ("guc", 60.6)],
        M + "111007_hlm36_tc15_tap_boss": [("khien", 47.1), ("khien", 75.2), ("kim", 78.0), ("pet", 88.6), ("pet", 99.4), ("guc", 109.2)],
        M + "111123_bluee_xk6_tap_boss": [("khien", 31.2), ("khien", 51.6), ("guc", 54.0)],
        M + "111214_hlm36_tc15_tap_boss": [("khien", 33.2), ("khien", 46.4), ("kim", 59.0), ("pet", 70.9), ("pet", 89.9), ("guc", 112.3)]}
# tu18 (Codex 20261217_tu18_tong_hop.md): bat 16/18, 0 bao chac sai. Day la cac dot CHAC bo cham da bat (dinh = 6 / 2 / 3 / 5: 101017 co them 1 guc ma bot guc xep "bot_khong_ro"); dot chac nao ngoai danh sach = bao SAI
TU18 = {M + "100700_bluee_xk6_tap_boss": ([("khien", 14.9), ("khien", 18.7), ("pet", 22.9), ("pet", 48.8), ("kim", 58.4), ("guc", 65.4)], 6),
        M + "100701_hlm36_tc15_tap_boss": ([("khien", 50.5), ("khien", 101.1)], 2),
        M + "100824_bluee_xk6_tap_boss": ([("khien", 19.4), ("khien", 42.7), ("guc", 47.2)], 3),
        M + "101017_hlm36_tc15_tap_boss": ([("khien", 16.4), ("khien", 25.9), ("kim", 31.6), ("pet", 74.7)], 5)}
def doi_chieu(d, truth, dung_sai=1.2):
    """(so dot khop, so dot chac thua, so dot thieu, dinh) cua thu muc d"""
    f = os.path.join(GHI, d, "quyet_dinh.txt")
    if not os.path.exists(f): return None
    kq = cham(f); chac = [(x["loai"], x["t"]) for x in kq["_dot"] if not x["nghi"] and x["loai"] in ("khien", "pet", "kim", "guc")]
    thieu = []; dung = 0
    for l, t in truth:
        c = [x for x in chac if x[0] == l and abs(x[1] - t) <= dung_sai]
        if c: chac.remove(c[0]); dung += 1
        else: thieu.append((l, t))
    return dung, chac, thieu, kq["dinh"]
tong = dung_tong = 0
for d, truth in THAT.items():
    r = doi_chieu(d, truth)
    if r is None: continue
    dung, thua, thieu, dinh = r; tong += len(truth); dung_tong += dung
    sach = not thua and not thieu and dinh == len(truth); ok &= sach
    print(f"{d[9:20]} {d[16:21]} (chuan 17/12): dung {dung}/{len(truth)}, dinh {dinh} ({'OK' if sach else 'LECH'}), thua {thua}, thieu {thieu}")
if tong: print(f"mac moi tu19+tu20: dung {dung_tong}/{tong} dot dung loai"); ok &= dung_tong == tong
for d, (truth, dinh_mong) in TU18.items():
    r = doi_chieu(d, truth)
    if r is None: continue
    dung, thua, thieu, dinh = r; sach = not thua and not thieu and dinh == dinh_mong; ok &= sach
    print(f"{d[9:20]} {d[16:21]} (tu18): dung {dung}/{len(truth)}, dinh {dinh}/{dinh_mong} ({'OK' if sach else 'LECH'}), bao sai {thua}, thieu {thieu}")
print("DAT" if ok else "CHUA DAT"); sys.exit(0 if ok else 1)
