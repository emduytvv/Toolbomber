# Sửa an toàn công cụ đo nửa ô · 21/12/2026

Chỉ thử giả và đọc bản ghi. Chưa chạy thật. Không đổi lệnh chạy, không sửa não.

## Việc 2 · Đã sửa quyền đo và nhả phím
- `do_dac/do_dinh_luot.py` · `DoLuot._nhan`, `_thu_nguoi`, `_tra`, `nhip`, `lop_vong_do`.
- `do_luot` và `thu_nguoi` giữ quyền riêng. `thu` chỉ báo cho bộ điều khiển chung chặn não.
- Ghi nhận phím trước khi gửi. Nhả hướng, Space và phím món trước trả quyền, cả khi lỗi ghi, thiếu mẫu, quá hạn hoặc hết trận.
- `_cho_dk`, `_bong_cua_minh`, `_chong_kich`, `_viec_sau` kiểm ô, ID, cờ điều khiển, kiểu và chủ bóng. Chặn kích cả khi thử lại nếu não giữ phím hoặc vừa Space dưới 150 ms.

## Việc 3 · Đã sửa điều kiện mở lượt và rút
- `_nhip`, `_mo` chỉ mở khi có túi mới với ít nhất một Khiên tự động. Bộ ghi giữ cùng đối tượng túi nếu đọc lỗi.
- `_nhip_moi`, `_duong_noi`, `_rut_noi` kiểm lại gốc và lối thoát cả 0,6 s cuối. Thiếu giờ hoặc gặp vật cản thì bỏ quả hai và rút. Hết lối đã kiểm thì trả quyền cho não.
- `_con_noi` tính cả thời gian xử lý sau lấy mẫu. Ca giả mẫu còn 250 ms, xử lý trễ 170 ms trước sửa đứng yên, sau sửa rút xuống ngay và không thả quả hai.
- `_chong_kich` lấy mức chồng lớn nhất từ hình và vị trí báo về, xét hướng chạy trong 150 ms tới.
- `do_dac/ke_hoach_do_nua_o.json` bỏ bốn đối chứng đợt 1, để hai lượt cot:15 cuối đợt.
- `_du_bac`, `dat_bac`, `da_xong` kiểm kết quả đạt trong đợt 3 hoặc qua --da trước khi mở dkl và noi:0.15.

## Việc 1 · Đã sửa đường dừng và xác minh cấp
- `nao_pro/vong_pro.py` · `choi_that`, `_phim_la` canh người từ trước dựng đến hết dọn. TERM chỉ đặt cờ. Vòng chơi thoát qua cổng, nhả trước dọn. TERM thứ hai không cắt dọn. Phòng có thể mở thì cảnh báo mã phòng và trả 11.
- `nao_pro/dieu_phong.py` · `gan`, `_theo_cap_may`, `kiem_anh`, `xac_minh` xác minh riêng từng ô máy trong cùng phòng và ghi “Rất dễ”.
- Không có mẫu chuẩn Rất dễ. Theo `../BOTS.md`, máy mới là Thường. Sau khi thấy ô trống rồi thêm máy, kiểm hai lần hạ với ba biểu tượng LEVEL khác nhau. Mỗi mốc cần hai ảnh ổn định.
- Kiểm lại biểu tượng cuối trước trận và mỗi F5, loại ảnh khớp Cực khó hoặc Siêu khó. Thiếu bằng chứng thì chặn. Nhánh Cực khó giữ nguyên.
- Đây là xác minh gián tiếp. Ngưỡng ảnh ổn định ≥ 0,97 và khác cấp < 0,90 mới thử giả. Chưa biết trên ảnh game thật có bị chặn oan. Giờ nổ gốc là ước tính, không bảo đảm tránh được nổ dây chuyền sớm.

## Kiểm ngoại tuyến
- `do_dinh_luot.py --tu-thu` đạt 3.805/3.805. `--kho` in đủ 41 + 22 + 44 lượt.
- `nao_pro/kiem_ha_tang.py` đạt 74/74, gồm 8 ca đo mới và hai lịch R344, R156 đủ 6 lượt mỗi lịch.
- `kiem_pro.py --ban-tay` đạt 91/91. `vong_pro.py --xem` đọc hết `20261221_022028_pro.jsonl.gz`.
<!-- DU -->
