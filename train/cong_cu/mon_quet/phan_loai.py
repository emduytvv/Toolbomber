"""(cong_cu/mon_quet) Gop cac nhom tu dong (nhom.pkl, so nhom = thu tu trong cum.py, giam dan theo so lan) thanh LOAI do dat ten
tay (nhin anh 16/12/2026). Chay SAU cum.py (cung nguong 0.85, cung cache_mon): neu cache doi thi so nhom doi -> phai nhin lai bang MAP.
Ra du_lieu/mon_chua_ro/loai/<ten>/{mau_goc.png, mau_phong_to.png, danh_sach.md} + du_lieu/mon_chua_ro/danh_sach.md.
Chi dat ten khi chac (khop mo ta DO_ROI.md / mau do_*.png); con lai 'chua_ro_*'. Khong phai mon -> 'khong_phai_mon_*'."""
import os, pickle, shutil
import cv2, numpy as np
from quet import fg

D = os.path.expanduser("~/BomberTool/train/du_lieu/")
OUT = D + "mon_chua_ro/loai"

# So nhom da doi sang lan cum 16/12/2026 (9834 ung vien, 283 luot; tu lan 9768 bang khop thanh vien). Doi cache -> doi so: dich bang cach khop thanh vien (run, tb, o).
# (ten, tinh_trang, mo ta, [nhom])  tinh_trang: co_mau | ten_chac | ten_doan | chua_ro | khong_phai_mon
MAP = [
    ("bong", "co_mau", "Bóng (cầu xanh dương có mắt) = train/mau/do_bom.png. Gồm cả ảnh bị lệch / che một phần.",
     [2, 20, 49, 56, 50, 59, 73, 89, 102, 136, 153, 155, 167, 4, 46, 48, 53, 81, 83, 88, 94, 145, 195, 212, 175, 217]),
    ("nuoc", "co_mau", "Nước (bình xanh nút nâu) = do_nuoc.png.", [6, 43, 67, 79, 92, 96, 107, 131, 170, 210, 127, 129, 172]),
    ("giay", "co_mau", "Giày (đỏ cam, cổ trắng, có bánh) = do_giay.png. Nhiều nhóm là ảnh bị lệch / che.",
     [9, 38, 40, 70, 86, 7, 55, 51, 75, 95, 99, 106, 84, 122, 124, 135, 176, 143, 154, 609, 157, 158, 171, 174, 144, 186, 193, 288, 113]),
    ("gang_do", "ten_chac", "Găng đỏ, cổ trắng (DO_ROI: Găng / Glove, PC: ném bóng đi xa).", [14, 160, 189, 190, 125, 132]),
    ("phi_tieu_do", "ten_chac", "Phi tiêu đỏ (cặp mũi nhọn, đuôi đỏ vàng) theo DO_ROI.", [63, 183]),
    ("mat_quy_tim", "ten_chac", "Mặt quỷ tím có sừng (DO_ROI: Mặt quỷ tím, hại).", [12, 13, 123, 151, 214]),
    ("mat_quy_xanh_la", "ten_chac", "Mặt quỷ xanh lá mắt đỏ (DO_ROI: Mặt quỷ xanh lá, hại).", [62, 90]),
    ("mat_quy_do", "ten_doan", "Mặt quỷ đỏ, mắt tím. DO_ROI chỉ có 'Quỷ đỏ' (nhóm B, PC: chạy tối đa + đá bóng): chưa chắc là món này.", [45]),
    ("nhim_tim_dau_lau", "ten_chac", "Nhím tím gai, sọ trắng (DO_ROI: Nhím tím đầu lâu / Ultra Balloon?). Bản cắt lệch cũng nằm ở đây.", [11, 17, 112, 134, 163, 164, 179, 200, 202]),
    ("ma_trang", "ten_chac", "Ma trắng (áo choàng trắng, mặt đen) theo DO_ROI.", [21]),
    ("dong_xu_bac", "ten_chac", "Đồng xu bạc (đĩa tròn bạc) theo DO_ROI.", [211]),
    ("tui_xanh", "ten_chac", "Túi xanh ngọc, dây cam theo DO_ROI.", [18, 26, 68, 72, 149, 206]),
    ("tui_tim", "ten_chac", "Túi đỏ tím, dây trắng theo DO_ROI.", [30, 47]),
    ("tui_do", "ten_doan", "Túi đỏ tươi, dây vàng: DO_ROI CHƯA có (túi thứ 3 mới thấy 16/12/2026).", [39]),
    ("coc_cam", "ten_chac", "Cọc cam (dáng nón nghiêng, đầu đỏ, thân vàng cam, chữ 8) theo DO_ROI.", [35, 148]),
    ("quat_xanh", "ten_chac", "Quạt xanh (chổi lông xanh, cán nhọn) theo DO_ROI.", [31, 85, 178]),
    ("rua", "ten_chac", "Rùa xanh lá, bụng vàng (DO_ROI: thú cưỡi Rùa).", [24, 28, 52, 58, 133]),
    ("dia_bay", "ten_chac", "Đĩa bay (đĩa bạc, vòm xanh, đèn đỏ) theo DO_ROI.", [16, 22, 71]),
    ("xe_xanh_trang", "chua_ro", "Phương tiện trắng-xanh lam có cửa kính xanh (khác Đĩa bay): có thể là thú cưỡi / phương tiện khác, DO_ROI chưa có.", [15, 29, 215, 120, 199, 213]),
    ("chua_ro_tro_xich", "chua_ro", "Quả đen quấn xích / vòng trắng (nhóm 3, 10: ô chứa vật; nhiều ảnh cắt khác thấy dải trắng ở mép trên = vật cố định hàng trên). Chưa rõ là món hay vật cản bản đồ.", [3, 10, 146]),
    ("chua_ro_bom_den_dau_lau", "chua_ro", "Bóng đen đầu lâu hồng / thân tối: có thể là nhân vật (bot) hoặc món; chưa chắc.", [66, 82, 105, 140, 208, 117, 169]),
    # khong phai mon
    ("khong_phai_mon_trong", "khong_phai_mon", "Ô trống / sàn / nền nhiễu (không có vật).", [64, 101, 111, 194, 205]),
    ("khong_phai_mon_bong_dat_xanh_nhat", "khong_phai_mon", "Bóng nước ĐÃ ĐẶT (cầu xanh nhạt trong, to) hoặc tia nước.", [1, 5, 8, 37, 60, 93, 97, 100, 109, 115, 137, 161, 203, 209, 219, 142, 181, 182, 32, 36, 168]),
    ("khong_phai_mon_bong_do_lon", "khong_phai_mon", "Quả đỏ to (bóng đặt của máy / nhân vật nền đỏ).", [27, 44, 87, 147, 139, 130, 19, 218]),
    ("khong_phai_mon_lego", "khong_phai_mon", "Bóng LEGO đã đặt (mẫu bong_lego_*).", [33, 41, 108]),
    ("khong_phai_mon_khoi_bang", "khong_phai_mon", "Khối băng (nhốt).", [91, 138]),
    ("khong_phai_mon_mui_ten_do", "khong_phai_mon", "Mũi tên đỏ chỉ vị trí người chơi.", [98, 116]),
    ("khong_phai_mon_nhan_vat", "khong_phai_mon", "Nhân vật / bot / boss / hiệu ứng (đen-tím, xanh vàng 'Zom Kang', đỏ lửa, sao đen, MxD, xHyo...).",
     [23, 34, 65, 69, 76, 114, 118, 196, 198, 201, 220, 162, 165, 166, 57, 74, 78, 119, 104, 121, 128, 150, 156, 180, 188, 192, 204, 42, 126, 54, 61, 152, 177, 262, 216, 103, 80, 173, 207, 25, 77, 110, 184, 185, 187, 191, 84, 141, 197]),
]


def goc(u):
    return u["img"]


def tot_nhat(ung, g):
    """mau sach nhat: vat khong dinh mep, dien tich lon."""
    best, bs = g[0], -1
    for i in g[:60]:
        m = fg(ung[i]["img"])
        if m[:, :3].sum() + m[:, -3:].sum() + m[:3].sum() + m[-3:].sum() > 0: sc = m.sum() * 0.2
        else: sc = m.sum()
        if sc > bs: best, bs = i, sc
    return best


def main():
    d = pickle.load(open(D + "mon_trich/nhom.pkl", "rb"))
    ung, G = d["ung"], d["nhom"]
    used = set(); rows = []
    shutil.rmtree(OUT, ignore_errors=True); os.makedirs(OUT)
    for ten, tt, mt, ns in MAP:
        gs = [G[n - 1] for n in ns]
        used |= set(ns)
        dd = f"{OUT}/{ten}"; os.makedirs(dd)
        allm = [i for g in gs for i in g]
        # mau goc: tu nhom lon nhat; ban phong to: toi da 8 mau tu cac nhom
        gl = max(gs, key=len)
        b = tot_nhat(ung, gl)
        cv2.imwrite(f"{dd}/mau_goc.png", ung[b]["img"])
        pick = [tot_nhat(ung, g) for g in gs][:8]
        ims = [cv2.resize(ung[i]["img"], None, fx=3, fy=3, interpolation=cv2.INTER_NEAREST) for i in pick]
        while len(ims) % 4 or not ims: ims.append(np.zeros_like(ung[b]["img"]) if False else np.zeros_like(ims[0]))
        cv2.imwrite(f"{dd}/mau_phong_to.png", np.vstack([np.hstack(ims[i:i + 4]) for i in range(0, len(ims), 4)]))
        runs = len({ung[i]["run"] for i in allm})
        vd = "\n".join(f"- {ung[i]['run']} / vỡ {ung[i]['tb']:.2f} s (ảnh {ung[i]['t2']:.2f} s) / ô {ung[i]['o']}" for i in [g[0] for g in gs][:6])
        open(f"{dd}/danh_sach.md", "w").write(
            f"# {ten}\n\nTình trạng: **{tt}**. {mt}\n\nNhóm tự động gộp: {ns} (`../../nhom_tho/nhom_N/`). Số lần: {len(allm)} trong {runs} lượt.\n"
            f"`mau_goc.png` = ảnh cắt 56x68 sạch nhất (ô + 28 px phía trên, đo ở 800x632: x 20+40c-8, y 70+40r-28); `mau_phong_to.png` = tối đa 8 mẫu phóng 3x.\n\nVí dụ:\n{vd}\n")
        rows.append((ten, tt, len(allm), runs, mt))
    le = [n for n in range(1, len(G) + 1) if n not in used and len(G[n - 1]) >= 3]
    nle = sum(len(G[n - 1]) for n in le)
    top = ["# Món rơi từ thùng: kết quả quét kho ảnh (16/12/2026)", "",
           f"Nguồn: {len(ung)} ứng viên (ô thùng vừa vỡ, vật nằm yên 0,9 s và 2,0 s sau) từ cache_mon, gom {len(G)} nhóm (tương quan >= {d['th']}), "
           f"{sum(len(g) >= 3 for g in G)} nhóm >= 3 lần. Mỗi loại có thư mục `loai/<tên>/` (mau_goc.png dùng làm mẫu, danh_sach.md); nhóm thô: `nhom_tho/`.",
           "Tình trạng: `co_mau` = đã có mẫu trong train/mau/; `ten_chac` = hình khớp mô tả DO_ROI.md (tên CHƯA được người dùng xác nhận); `ten_doan`; `chua_ro`; `khong_phai_mon`.", "",
           "| loại | tình trạng | số lần | số lượt | ghi chú |", "|---|---|---|---|---|"]
    top += [f"| {a} | {b} | {c} | {r} | {e} |" for a, b, c, r, e in rows]
    top += ["", f"Nhóm >= 3 lần CHƯA gán loại: {len(le)} nhóm ({nle} lần): {le}. Ca lẻ (nhóm 1-2 lần): {sum(len(g) for g in G if len(g) < 3)}.", "",
            "Không thấy trong quét này (không có nhóm >= 3): Kính soi, Kim, Nhẫn, Đinh, Radar, Phi tiêu xanh.", ""]
    open(D + "mon_chua_ro/danh_sach.md", "w").write("\n".join(top))
    print("loai", len(rows), "nhom chua gan", len(le), nle)
    for a, b, c, r, e in rows: print(a, b, c, r)


if __name__ == "__main__":
    main()
