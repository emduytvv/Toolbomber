"""kiem_soi.py: kiểm đợt 1C (Kính soi + nhớ món + khai cuộc) trên ảnh ghi, KHÔNG bấm, KHÔNG cần game.

    .venv/bin/python train/kiem_tra/kiem_soi.py [thư_mục_ghi] [giây_dùng_Kính]
        mặc định: du_lieu/ghi/20261215_214805_bluee_tap_boss (B48), Kính dùng lúc 3,75 s (quyet_dinh.txt "kinh_soi dung")

Phát lại từng ảnh (NaoNe chỉ để lấy bóng đang đếm; Kính của nao tắt vì ảnh cũ đã có Kính): `KinhSoi.nhin()` đọc hình món + nhớ,
`KinhSoi.che()` xoá hình món rồi `ke_dich`, `khai_cuoc.de_xuat()` đề xuất A + lối rút (thùng lấy từ bố cục đầu trận, xem khai_cuoc.BO_CUC_DAU).
In: món nhớ được sau khi Kính tắt, số khung máy giả (ô (3,11) ở B48) trước / sau khi che hình món, khung đầu tiên có đề xuất, A + lối rút.
Tiêu chí B48 (TU_DUY_CHOI.md bảng đợt 1C): nhớ đủ 3 ô {(3,10) giay, (3,12) bom, (0,11) la} sau 17,35 s; 0 máy giả do Giày trên 61 ảnh Kính;
đề xuất A + lối rút trước 17,65 s. Thoát mã 1 nếu một tiêu chí hỏng (chỉ khi chạy đúng B48)."""
import sys, os, glob
K = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(K))   # gốc train/
import cv2
from chung import hang_so  # noqa: thêm ../cap vào sys.path
from chung.hang_so import GHI, NO_SAU
from nao.nao import NaoNe
from nao.kinh_soi import KinhSoi
from nao.khai_cuoc import de_xuat, thung_dau_tran
from nhan_dien.nhin_ban import ke_dich, toi_o, cac_mu

B48 = "20261215_214805_bluee_tap_boss"
MAY_GIA_B48 = (3, 11)   # máy giả do hình Giày (3,10) nhận nhầm (ke_dich): 61/61 ảnh Kính trước khi che
DAP_AN_B48 = {(3, 10): "giay", (3, 12): "bom", (0, 11): "la"}


def chay(thu, t_dung, t_ra=19.0, tuan=0.22, im=False):
    fs = sorted(glob.glob(os.path.join(thu, "*.jpg")) + glob.glob(os.path.join(thu, "*.png")), key=lambda x: os.path.basename(x)[:-4])
    nao = NaoNe(os.path.basename(thu.rstrip("/")), False); nao.ks = None
    ks = KinhSoi(); ks.tt = "xong"; ks.t_dung = t_dung
    hop = thung_dau_tran()
    kq = {"khung_soi": 0, "may_gia_truoc": 0, "may_gia_sau": 0, "dau_de_xuat": None, "so_de_xuat": 0, "mau": None, "nho_17": None}
    for f in fs:
        t = float(os.path.basename(f)[:-4])
        if t > t_ra: break
        a = cv2.imread(f); nao.buoc(a, t)
        if t < t_dung: continue
        p = toi_o(a)
        raw = ke_dich(a, p)
        mu = [(int(q[0]), int(q[1])) for q in cac_mu(a) if not (p and abs(q[0] - p[0]) + abs(q[1] - p[1]) < 1.5)]   # mũ bạn (mũ mình thì bỏ)
        ks.nhin(a, t, hop, set(nao.ban.thay), list(raw) + mu)                  # nhin TRƯỚC che
        sach = ke_dich(ks.che(a, t), p)
        if 4.4 <= t <= 17.2: kq["khung_soi"] += 1; kq["may_gia_truoc"] += MAY_GIA_B48 in raw; kq["may_gia_sau"] += MAY_GIA_B48 in sach
        if kq["nho_17"] is None and t >= 17.35: kq["nho_17"] = ks.nho.nho()
        if p is None: continue
        ngoai = [(b, t0 + NO_SAU, 4) for b, t0 in nao.ban.thay.items()]
        de = de_xuat(hop, p, t, mon=ks.nho.nho(), cam=ks.nho.o_cam(), may=sach, ngoai=ngoai, tam=2, buoc=tuan)
        if de["ok"]:
            kq["so_de_xuat"] += 1
            if kq["dau_de_xuat"] is None: kq["dau_de_xuat"] = t; kq["mau"] = de
    kq["nho_cuoi"] = ks.nho.nho()
    return kq


if __name__ == "__main__":
    a = sys.argv[1:]
    thu = a[0] if a else os.path.join(GHI, B48)
    if not os.path.isdir(thu): thu = os.path.join(GHI, thu)
    t_dung = float(a[1]) if len(a) > 1 else 3.75
    r = chay(thu, t_dung)
    print(f"thư mục {os.path.basename(thu.rstrip('/'))}, Kính dùng {t_dung} s")
    print(f"món nhớ sau khi Kính tắt (>= 17,35 s): {r['nho_17']}")
    print(f"khung Kính hiện (4,4–17,2 s): {r['khung_soi']}; máy giả (3,11): trước che {r['may_gia_truoc']}, sau che {r['may_gia_sau']}")
    d = r["mau"]
    if d: print(f"đề xuất đầu tiên lúc {r['dau_de_xuat']:.2f} s: A {d['a']['o']} ({d['a']['thung']}), lối rút {d['loi_rut']} -> {d['an_toan']}, dư giờ {d['du_gio']} s, B {d['b'] and d['b']['o']}; "
                f"{r['so_de_xuat']} khung có đề xuất")
    else: print("KHÔNG có đề xuất nào")
    if os.path.basename(thu.rstrip("/")) == B48:
        loi = []
        if r["nho_17"] != DAP_AN_B48: loi.append(f"nhớ {r['nho_17']} != {DAP_AN_B48}")
        if r["may_gia_sau"] != 0: loi.append(f"còn {r['may_gia_sau']} khung máy giả")
        if r["dau_de_xuat"] is None or r["dau_de_xuat"] >= 17.65: loi.append("chưa có đề xuất trước 17,65 s")
        print("KẾT QUẢ B48:", "ĐẠT cả 3 tiêu chí" if not loi else "HỎNG: " + "; ".join(loi))
        sys.exit(1 if loi else 0)
