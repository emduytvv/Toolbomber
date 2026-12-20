# Soi lần cuối công cụ đo nửa ô · 21/12/2026
So d393f9b → c2cf160. HEAD 91894c8 trùng phần soi. Chỉ dùng ảnh, log và thử giả trong RAM qua do_dac/nang.sh. Máy từ chối hạ ưu tiên nice. Không nối game.
D = do_dac/do_dinh_luot.py, K = do_dac/ke_hoach_do_nua_o.json. Trong nao_pro/, P = dieu_phong.py, V = vong_pro.py, N = nguong_cap_may.json.

## 1. ĐẠT với rat_de · Không tái hiện lọt cấp
- P:470–517,562–570,604,644–666, N:2–7. Ba ảnh mỗi ô R252 khớp đúng mẫu đã duyệt. Nắp xám cần sáng ≥ 90 và chênh ≤ 25. Điểm Rất dễ ≥ 0,96 và hơn hai mẫu kia ≥ 0,04.
- Thử hai ô 75, 181 với ảnh gốc và tám hướng lệch 1 px. Cả xác minh phòng và cổng F5 giả (P:307–316,611–625) cho qua Rất dễ 18/18. Dễ, Thường, Siêu khó, Cực khó lọt 0/72. Không có mẫu Khó riêng để thử.
- Nuốt lần hạ hai ở từng ô, ảnh lặp bị chặn. Dịch mốc giữa ±1 px vẫn bị chặn bởi nắp cam. Ảnh toàn cửa sổ R252 ô 181 lúc 05:24:35 đạt Dễ 0,9988, Rất dễ 0,9131, bị chặn. 05:24:37 qua đúng (lay_mau_cap_2.log:16–17).

## 2. CHƯA theo dõi đủ lối rút · ĐẠT nhả phím
- D:234–252,523–525,663–724. Giả bom (9,6) sau Space hai 8,3 ms. Với noi:0.25 đi vòng tới (10,7), không dính. Với noi:0.15 trả ngay cho não, nhả cả 49 và 124 cùng nhịp. Không suy ra não sẽ né kịp.
- **Ngừng canh quá sớm.** Giả noi:0.30, gốc (7,6), quả hai (8,6). Sau Space hai 241,7 ms đã đặt thoat_tia nhưng vẫn giữ quyền. Bom (9,6) hiện ở +250 ms. Đứng tại (9,7), mất khiên ở +383,3 ms, tới +1,35 s mới trả quyền. Cho kiểm lại đúng nhịp đó thì trả ngay.
- **Bỏ quả hai cũng mất canh.** D:523,742–759,785–787. Giả noi:0.25, bom (8,7) lúc +2,675 s từ đầu lượt khiến khong_tha, rút ngang. Bom (9,6) tới sau 8,3 ms. Vẫn giữ phải tới +3,242 s và dính một lần.

## 3. ĐẠT kế hoạch · CHƯA an toàn khi gõ thiếu tham số
- K:20–28 bỏ đủ nemn:0, nemd:10, nemd:0. Còn 19 lượt, 11 cú ném. D:81–85,1299–1312 chặn kế hoạch tay có dkl hoặc noi:0.199 thiếu --bo-bac. Đúng 0,20 s được qua. Cờ này không bỏ bậc của --dot.
- **P0** D:1280–1296. Giả có PID, --dot 1 rồi --da thiếu giá trị ngay trước --kho. Hàm lay lấy luôn --kho làm mẫu tên. Bộ đọc đi tới dòng 1313 với 41 lượt thật. Tôi dừng trước khi nạp vòng chơi.
- D:1298,1315, P:623,636–667. Cấp rat_de dư một dấu cách bỏ qua cả hai nhánh kiểm. Ảnh Dễ qua F5 giả với lời “chưa kiểm cấp”. Đường mặc định rat_de không mắc lỗi này.

## 4. ĐẠT đường chuẩn, lấy mẫu và khoá
- D:1285–1291, V:378–399, P:307–308. Chế độ lấy mẫu đặt số trận bằng 0. Ép số trận giả lên 2 vẫn không vào trận. Gọi riêng cổng F5 giả bị chặn.
- V:393–444. Giả dọn → tắt canh → mổ hai lần mỗi trận → nhả khoá. Lỗi dựng, trận, dọn, tắt canh hoặc từng lệnh mổ đều đóng khoá. Cổng khoá thì cố ý không bấm dọn. Lệnh mổ không có hạn chờ, nếu treo sẽ giữ khoá. Đo tắt mổ.
- V:397–411, P:315,636–643. Ba máy Cực khó vẫn cần bốn người. Giả hai trận tốt trả 0, trận đầu lag trả 6, gục hai trận liền trả 3. Chỉ đổi thời điểm nhả khoá sau mổ.

## 5. CHƯA CHẠY THẬT theo cả ba đợt
1. Trước trận thử, sửa D:1280–1298 để cờ chạy khô không thể bị nuốt. Từ chối thiếu giá trị, cấp lạ và buộc --dot dùng rat_de.
2. Trước đợt 3, sửa D:523,672–679,742–759 để kiểm lại khi nguy cơ đổi kể cả sau thoat_tia và khong_tha. Không còn lối đã kiểm thì trả quyền ngay.
<!-- DU -->
