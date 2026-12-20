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

## Vòng 2b
- `nao_pro/dieu_phong.py` đọc ngưỡng từ `nao_pro/nguong_cap_may.json`. `_theo_cap_may` yêu cầu điểm với từng mốc trước < 0,95. Dễ → Rất dễ ở R371 đạt 0,9150. Ảnh lặp ≥ 0,97 vẫn bị chặn.
- `_mau_nap` lấy 33 điểm ở x=4–14, y=5–7, tính từ 0. Ba số dưới là trung bình của max(RGB)−min(RGB), đỏ−lam và max(RGB).
- Ô 75 Thường có nắp xanh dương, đo được 101,00 / −100,85 / 231,03.
- Dễ có nắp cam, đo được 105,55 / 103,82 / 228,82.
- Rất dễ có nắp xám, đo được 4,64 / −4,48 / 161,67.
- Độ sáng phải ≥ 90. Xám cần chênh ≤ 25. Cam cần đỏ−lam ≥ 50, xanh dương ≤ −50.
- Khi dựng để đánh và trước mỗi F5, `kiem_anh` đòi nắp xám và điểm Rất dễ ≥ 0,96, hơn cả hai mẫu kia ≥ 0,04. `_khop_cap` so phần trùng khi dịch tối đa 1 px mỗi trục. Thiếu mẫu vẫn chặn và dọn.
- `nao_pro/kiem_ha_tang.py` thử ảnh gốc và 8 hướng lệch 1 px. Rất dễ qua 9/9, Dễ và Thường mỗi cấp bị chặn 9/9. Nuốt lần hạ thứ hai cũng bị chặn.
- Lấy mẫu giả đủ 2 ô, in 6 dòng màu và bảng 6×6, không F5, có dọn. Ô 181 dùng lại ảnh ô 75. Chưa kiểm ô 181 thật, chưa chép mẫu duyệt.
- Thử ngoại tuyến đạt 3.824/3.824 với `--tu-thu`, 83/83 với `kiem_ha_tang.py` và 91/91 với `--ban-tay`.

## Vòng 3
- `do_dac/do_dinh_luot.py` · `main` chốt ngoại tuyến trước khi đọc giá trị. PID giả kèm `--dot 1 --da --kho` vẫn chạy khô, báo thiếu giá trị, trả mã 2. Không nạp vòng chơi.
- `doc_lenh` chặn cờ lạ, thiếu giá trị, tham số thừa và PID sai. Cắt khoảng trắng ở cấp máy, chỉ nhận rat_de, thuong, cuc_kho. Có `--dot` phải dùng rat_de.
- `nao_pro/dieu_phong.py` · `kiem_anh` chặn cấp lạ khi xác minh phòng và trước F5. Thêm ca ở `nao_pro/kiem_ha_tang.py`. Giữ cách kiểm Rất dễ và Cực khó.
- `_nhip_moi` gọi `_canh_rut_noi` mỗi nhịp đến khi trả quyền, kể cả sau thoat_tia và khong_tha. `_di_ra` không ghi đè hướng rút.
- noi:0.30 gặp bom (9,6) sau Space hai 250 ms. noi:0.25 gặp bom (8,7) ở 2,675 s rồi (9,6) sau 8,3 ms. Cả hai nhả hết phím, trả quyền ngay nhịp phát hiện bom chặn cuối.
- Hai ca thay bom cuối bằng tia cũng trả ngay. Hai ca còn đường rút chuyển lối thành công, không mất khiên giả.
- `--tu-thu` đạt 3.860/3.860. `--kho` đủ 41 + 19 + 44 lượt. `kiem_ha_tang.py` đạt 84/84. `kiem_pro.py --ban-tay` đạt 91/91.
- Máy từ chối hạ ưu tiên bằng nice. Các lệnh qua nang.sh đều hoàn tất. Chỉ thử giả, chưa biết não có né kịp sau khi nhận lại quyền.
<!-- DU -->
