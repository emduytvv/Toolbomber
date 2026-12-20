# Sửa công cụ đo nửa ô · Vòng 2 · 21/12/2026

Chỉ thử giả. Chưa chạy game, chưa tạo hoặc duyệt mẫu thật. Không sửa não.

## 1 · Lấy mẫu và kiểm cấp máy
- `do_dac/do_dinh_luot.py` thêm `--lay-mau-cap` trong lệnh, `--help` và `kho`. Đã cập nhật mục 14 của `tai_lieu/ban_giao/hlm36.md`.
- Từ `~/BomberTool/Bot_auto`, thay `<PID>` bằng PID của HLM36 ở sảnh Tự do · Kênh 6.
  `~/SacNuocAutoClick/.venv/bin/python do_dac/do_dinh_luot.py <PID> --lay-mau-cap`
- `nao_pro/vong_pro.py` · `choi_that` dùng cùng cổng, canh người, dựng phòng khoá hai máy và dọn về sảnh. Bỏ vòng trận. `gac_phim` chặn riêng F5.
- `nao_pro/dieu_phong.py` · `_theo_cap_may`, `_luu_cap`, `_bang_cap` lưu 6 cặp PNG trong `do_dac/ban_ghi/mau_cap/YYYYMMDD_HHMMSS/`. In ma trận điểm 6×6.
- Xem chữ vàng ở `*_cua_so.png` chụp trước dời con trỏ. Tên mốc chỉ là dự kiến. Đối chiếu cả hai ô, chỉ chép ảnh `*_bieu_tuong.png` 20×20 tương ứng sau khi duyệt.
- Ba đích là `nao_pro/mau/level_thuong.png`, `nao_pro/mau/level_de.png`, `nao_pro/mau/level_rat_de.png`.
- `_doc_mau_cap`, `kiem_anh` kiểm từng ô khi dựng, trước trận và mỗi F5. Thiếu mẫu thì báo lấy mẫu, dừng và dọn qua cổng.
- `nao_pro/nguong_cap_may.json` tạm đặt điểm Rất dễ ≥ 0,93, hơn từng mẫu kia ≥ 0,05. Vẫn kiểm máy mới, hai lần hạ và loại hai cấp khó nhất. Nhánh Cực khó giữ nguyên.
- Chưa biết chữ vàng có hiện rõ sau 0,1 s hay không. Cần đối chiếu điểm thật trước khi đo.

## 2 · Lối rút sau Space thứ hai
- `do_dac/do_dinh_luot.py` · `_nhip_moi`, `_canh_rut_noi`, `_o_may`, `_di_ra` kiểm đường mỗi nhịp, theo cả hai vị trí thân và tính thêm tia bom mới.
- Bom chặn (9,6) sau 8,3 ms. Mốc 0,25 s đi vòng qua dưới và thoát. Mốc 0,15 s trả phím ngay cho não. Game giả không có não né tiếp, chưa chứng minh tránh dính sau bàn giao.

## 3 · Kế hoạch và 4 · Khoá
- `do_dac/ke_hoach_do_nua_o.json` bỏ ba đối chứng đợt 2. Còn 11 cú ném, tối thiểu 4 trận. `cho_ke_tay` cảnh báo và đòi `--bo-bac` với dkl hoặc noi dưới 0,20 s ngoài --dot.
- `choi_that` tắt canh sau dọn. Khoá giữ tới hết hai lệnh mổ, nhả trong finally kể cả khi mổ lỗi.

## Kiểm ngoại tuyến
- `--tu-thu` đạt 3.824/3.824. `--kho` đủ 41 + 19 + 44 lượt. `nao_pro/kiem_ha_tang.py` đạt 79/79, gồm ca lệch 1 px, đủ và thiếu mẫu, lấy mẫu, thứ tự nhả khoá, R344 và R156.
- `nao_pro/kiem_pro.py --ban-tay` đạt 91/91. Thử thêm 240 ca chặn lối giả ở hai hướng và hai tốc độ. 132 ca thoát, 108 ca trả quyền, không kẹt phím.
<!-- DU -->
