"""BỘ KIỂM của noi_bom.py.   python kiem_noi.py                          # bàn dựng tay
    python kiem_noi.py --ban-ghi FILE ...    # mọi bom thường của MÌNH trong bản ghi: xác suất tính lúc thả so với chuyện thật (cột "đoán" phải gần cột "thật")"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kiem_mon import O, boss, luoi, tt_, xem, HONG
from nen_mon import kip, p_an, p_vao, vung
from noi_bom import TRE_HIEN, cho_dich, don, gio_no


def ban_tay():
    t = tt_(bong={O(5, 8): (100.5, 4, True)}); no, g = gio_no(t, O(5, 6), 100.0); xem("nối: thả vào tia gốc thì nổ theo gốc", g == O(5, 8) and abs(no - 100.533) < 1e-6, no, g)
    xem("nối: ngoài tia gốc thì nằm đủ giờ", abs(gio_no(t, O(9, 9), 100.0)[0] - 103.058) < 1e-6 and gio_no(t, O(9, 9), 100.0)[1] is None)
    xem("nối: gốc sắp nổ trước khi quả mới kịp hiện thì không nối được", gio_no(tt_(bong={O(5, 8): (100.05, 4, True)}), O(5, 6), 100.0)[1] is None)
    t = tt_(bong={O(5, 8): (101.5, 4, True), O(2, 8): (100.6, 4, True)}); xem("nối: gốc bị quả khác kéo nổ sớm thì tính giờ sớm", abs(gio_no(t, O(5, 6), 100.0)[0] - (100.6 + 0.066 + 0.033)) < 1e-6, gio_no(t, O(5, 6), 100.0))
    p = []
    for g in (100.25, 100.45, 100.8): d = don(tt_(bong={O(5, 8): (g, 4, True)}, suc=3, dich=[boss(7, 6)]), O(5, 6), 100.0); p.append(d.tong if d else 0.0)
    xem("nối: gốc càng sát giờ nổ thì càng ăn", p[0] > 0.4 > p[1] > p[2], p)
    t = tt_(bong={O(5, 8): (100.3, 6, True)}, suc=3, dich=[boss(5, 7)]); xem("nối: địch đã kẹt sẵn vì gốc thì không tính công cho quả mới", (don(t, O(5, 6), 100.0) or don(t, O(5, 6), 100.0, them=False))._asdict()["p"]["b"] < 0.3 or don(t, O(5, 6), 100.0) is None, don(t, O(5, 6), 100.0))
    xem("đi tiếp: dừng trước vật cản", cho_dich(tt_(luoi=luoi((8, 5, "1"))), boss(6, 5, h=0), 0.6).o == O(7, 5) and cho_dich(tt_(), boss(6, 5, h=0), 0.3).x == 6 * 40 + 20 + 265 * 0.3)
    v = vung(tt_(), O(5, 5), 2, 100)[0]; a = [p_vao(tt_(), boss(6, 6, mat=m, loai=l), v) for l in ("boss", "may_cuc_kho") for m in (3, 0)]; xem("tự bước vào: boss quay mặt vào tia thì cao, máy thì không khác; chỉ là tham số", a == [0.28, 0.11, 0.09, 0.083], a)
    xem("địch đang khiên lúc nổ thì không tính", don(tt_(bong={O(5, 8): (100.3, 4, True)}, dich=[boss(7, 6, mien=101.0)]), O(5, 6), 100.0) is None)


def ban_ghi(fs):
    from do_mon import PHE, don as that, nap
    from tinh_the import DocTinhThe
    K = {}
    for f in fs:
        may = f.endswith("_pro.jsonl.gz"); dt = DocTinhThe(PHE, loai="may_cuc_kho" if may else "boss"); cu = set(); pw = {}
        try: L, _ = nap(f)
        except Exception as e: print("bỏ", f, e); continue
        cuoi = {}
        for k, s in enumerate(L):
            for i in s["bong"]: cuoi[i] = k
        for k, s in enumerate(L):
            pw.update({i: p for i, p in s["pw"].items() if p > 0}); tt = dt.nhip(s["t"], s["luoi"], s["ng"], s["bong"], s["tia"], s["bay"], s["tui"], pw, s["xa"], s["keo"], gio=s["gio"]); moi = [i for i in s["bong"] if i not in cu]; cu = set(s["bong"])
            if tt is None or s["gio"] < 1: continue
            m = next(n for n in s["ng"] if n["minh"])
            for i in moi:
                o = s["bong"][i]; io = O(*o); cua_minh = (abs(m["x"] - o[0] * 40 - 20) < 26 and abs(m["y"] - o[1] * 40 - 20) < 26 and not any(abs(n["x2"] - o[0] * 40 - 20) < 30 and abs(n["y2"] - o[1] * 40 - 20) < 30 for n in s["ng"] if not n["minh"])) if may else s["kieu"][i].endswith("Bomb271")
                if i in s["xa"] or not cua_minh or pw.get(i, 0) <= 0 or cuoi[i] + 1 >= len(L) or s["bay"].get(o) == "pin": continue
                tt.bong = {a: b for a, b in tt.bong.items() if a != io}; d = don(tt, io, tt.now - TRE_HIEN, pw[i], them=False); z = that(L, k, cuoi[i] + 1, o, "", i)
                if not z["no"]: continue
                for x in z["dich"]:
                    if x["che"]: continue
                    p = d.p.get(x["id"], 0.0) if d else 0.0; loai = "may " if may else "boss"; w = "nối < 0,6" if z["nam"] < .6 else "nối 0,6-2,7" if z["nam"] < 2.7 else "đủ giờ"
                    for khoa in ((loai, "theo điểm", "0" if p <= 0 else "0-0,1" if p < .1 else "0,1-0,2" if p < .2 else "0,2-0,4" if p < .4 else "> 0,4"), (loai, "theo loại", w)): a = K.setdefault(khoa, [0, 0.0, 0]); a[0] += 1; a[1] += p; a[2] += bool(x["trung"] or x["khien_bat"] or x["mat_thu"])
    for k in sorted(K): n, p, t = K[k]; print(f"  {k[0]} {k[1]} {k[2]:12} {n:5} lượt | đoán {100 * p / n:5.1f} % | thật {100 * t / n:5.1f} % ({t})")


if __name__ == "__main__":
    if "--ban-ghi" in sys.argv: ban_ghi([a for a in sys.argv if a.endswith(".gz")])
    else: ban_tay(); print(f"{'HỎNG ' + str(len(HONG)) if HONG else 'TẤT CẢ ĐÚNG'}"); sys.exit(bool(HONG))
