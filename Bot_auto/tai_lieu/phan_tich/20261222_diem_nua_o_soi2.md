# HLM36 · Đi nửa ô vòng 2 · 967476d → cd53e51 → 445d98e (mã não ở HEAD)
## 1. Giữ mạng · #5 hết ở ca dọc, còn hai nhánh hở. #6 hết lỗi dải giữ.
1. duong_nc.py:244–267,289–295,305–314 | NẶNG | 97→157, tia 98, nguy cơ bom bịt 112, đã trả trái cả có và không chặn 143. Chỉ nhánh dọc thử bom mới. Hai ca dựng dưới đều qua duyet_di trên sân cũ (nao/cua.py:74–85).
- Chờ 97 tại (317, 260), tia 98 còn 490 ms, giữ lên. Sau 12,5 ms bom bịt 82, não đổi trái. Phím lên còn trôi 28,5 ms ở 319,68 px/s, trượt tới x=326,11. Chồng 195→331,66 px². Trôi 25 ms chỉ 314,88.
- Đi 97→100 tại x=311,5 y=268, tia 112, giữ phải. Bom bịt 98 sau 8,33 ms. Trôi 25 ms trượt xuống, chồng 327,38 px². Cả hai vượt 316 theo mon/di_dung.py:29–46 và nua_o.py:26. Tắt diem_nua_o vẫn gặp.
- Thử bịt theo hướng cuối trước khi cho giữ, kể cả hướng dự phòng nao_pro.py:1145–1151. Đổi sớm một nhịp sang trái / lên đều qua cửa, chồng cuối 211,8 / 235,5 khi trễ 28,5 ms. Chỉ trả None vẫn có thể đi phải.
2. nao_pro.py:215,321–327,1285–1303,1344–1354 | VỪA | Đang căn hoặc thấy bom mới thì tính đủ. Đã giữ cột +17, đặt mốc đổi tốc cách 10 ms hay mẫu dài 36 ms đều còn lắc lên ở ca 1. Phải kiểm cả khi giữ làn. Chưa dựng được hết đường riêng do nhịp nhẹ.
- #6 duong_nc.py:289–292 và nao_pro.py:1349 cùng dải 6,6–8,9 px. Tia 112 tới sau 20 ms, +6,2 bỏ căn, +6,8 đi ngang. Ngoài dải có xét phanh.
## 2. Vòng nối · #11 còn
3. nao_pro.py:1272–1279,1336,1409–1416, vong_noi.py:92,189–193,224 | VỪA | Còn ≥0,4 s vẫn được căn lại. Khi rẽ sớm, hướng cũ còn đẩy ngang. Não sửa qua lại, giờ hẹn giữ nguyên. Cửa đòi đúng ô, trễ tối đa 100 ms.
- Dựng 33→35→95→97, bước 12,5 ms trễ 25 ms, hẹn 940 ms. Bật đổi xuống rồi phải ngay ở 35, vào 97 lúc 1.050 ms, quá hạn 10 ms. Tắt tới 950 ms. Tăng ve_noi lên 0,7 cứu ca này nhưng hẹn 1,1 s lại chậm 125 ms so với tắt.
- Phát lại cố định lô 20, 36.750 mẫu, bật/tắt cùng xong 6+8+9, trùng ô và giờ. pro_vong lỡ giờ 37/37, rút 42/42, chen 28/29, hết mục tiêu 123/122, dừng kéo 17/18. Space 437/436. Hạt 20261222, đồng hồ cố định.
- Trận giả 2 bàn × hạt 7 và 11 × 30 s, 14.460 nhịp mỗi cấu hình. cd53e51→sửa, cùng bật, xong 12→7, bom 113→115, lỡ giờ 15→18, chen 1→5, dừng kéo 5→8, rút 20→18. Không có đối ứng một-một giữa các vòng.
- Chỉ áp #7 xong 11. Thêm #6 vẫn 11. Thêm #5 thành 7, bỏ riêng #6 vẫn 7. Hạt 11 bàn trống, giây 6,358 ở ô 32, #5 đổi xuống thành trái, còn 862 ms tới hẹn ô 51. Giây 7,188 có #5 thì chờ ở 65, bỏ #5 thì thả ở 65. Giữ #5 vì an toàn.
- Bật/tắt trên bản sửa, xong 7/12, lỡ giờ 18/9, bom 115/125, trên đường 43,0% / 30,6%. Hạt 11 bàn có khối chiếm 4 vòng chênh. Ngay 1,685 s đang chờ tại 145, bật căn xuống, tắt đi phải. Đến 2,316 s bật ở 144, tắt đã thả tại 143.
- vong_noi.py:166–170,263–268 | 18/18 lỡ giờ khi bật đã qua ô đích trong 14 mẫu cuối. Lấy lý do thường gặp nhất tại đích mỗi lần, có 11 may_bit_het_cua, 4 sat_ranh, 2 ep_goc, 1 may_ke_sat. Hạt 7 có khối, 21,248 s ô 142 bị sat_ranh 13/14 mẫu.
- Thử trong bộ nhớ tại nao_pro.py:1272. Khi có kh, chỉ cho căn lúc việc noi và len(duong)>2. Xong 15, bom 128, trên đường 30,1%, lỡ giờ 14. Chỉ tăng ve_noi lên 0,85 s được 5 vòng. Các cấu hình đều 0 dính, 0 hết đường.
## 3. Chờ sát ranh · #7 hết ở nhặt và farm
4. nao_pro.py:1288–1303, nao/cua.py:97 | VỪA | Từ tâm 97, 3 chu kỳ 8,33 / 12,5 / 16,67 ms × 14 độ trễ, mỗi ca 1 s. Nhặt 21→0, farm 14→0 trên 42 ca mỗi việc. Chờ vượt sang 96 ở 6+4+11=21/42 ca, xa tâm 97 tối đa 26,64 px.
- cua_pro.py:87–125 | Đã sang 96 thì ô đặt đổi theo chân. Thử cửa trên 440 mẫu bên kia ranh, cả 440 bị sat_ranh. Có nguy cơ lỡ đặt. Chưa chứng minh có bom rơi sai.
- duong_nc.py:73–75,308 tránh món cấm đã biết 2/2 phía. Món mới ở ô kề vẫn có thể nhặt (SO_DO.md:245–247). Cắt phím căn theo quãng trôi trước ranh, thiếu biên thì chờ giữa ô.
## 4. Thử bỏ chốt trong bộ nhớ · 22/22 nguyên bản
5. kiem_pro.py:1087–1100,1135–1147 | GỢI Ý | “Vết y hệt” chỉ so 5 số đếm. Ca 1140 ở tâm tự bác do phí căn. Bỏ chốt đã ở ô nối vẫn đạt 22/22. Đổi sang +17 px tại 35 thì lộ ngay, bản đúng trả None, bản bỏ chốt trả xuống.
- Ca 1142 cố định 250 ms, giờ không tiến. Hạ ve_noi còn 251 ms vẫn đạt 22/22. Thử +17 px trước đích, bản đúng còn 401 ms trả xuống, 399 ms trả None. Thêm đồng hồ, trôi phím và giờ đặt thật.
6. kiem_pro.py:1170–1220 | GỢI Ý | Ca 18 bị chặn xa che mất thử trượt. Bỏ chặn xa chỉ sai 17, bỏ thử bom kế chỉ sai 19, bỏ thử phím cũ chỉ sai 20. Giữ các ca tách riêng.
- Mở lại farm đứng lệch, nới dải trên đến 9,9 hoặc bỏ cả ba kiểm truot(h), từng thay đổi vẫn đạt 22/22. Ca 22 cần farm lệch +17 px (mở sai trả lên), ca 21 cần thử mép trên. Thêm hai ca bịt ở mục 1.
## GẠT RA NGOÀI
- Không xét tru theo phân công.
- Chưa đo được tần suất trượt hay nhặt nhầm trong trận thật vì bản này chưa đánh. Trôi 28,5 ms lấy theo p95 đổi hướng, chưa đo riêng lúc bị bịt.
- Phát lại giữ quỹ đạo cũ. Trận giả không va chạm, máy đứng yên. Chưa suy rộng chênh lệch vòng sang lô thật.
## KẾT LUẬN
**(B) Giữ bản sửa. Trước lô 21 phải chặn trượt khi chờ và chạy ngang ở #1, kể cả khi giữ làn (#2). Kiểm lại hướng cuối sau cửa.**
**Tắt nua_o.dno.co_vong cho lô 21.** Tắt có 12 vòng xong so với 7 khi bật. Với kế hoạch còn 1,2 s ở ca chờ #1, tắt trả trái sớm. Nhánh ngang vẫn hở. Thử lại cách giới hạn ở #3 trước khi bật.
<!-- DU -->

## Phán quyết Claude chính (22/12/2026 ~07:20)

1. ĐÚNG. Chỉ `lan_doc_diem` thử bom mới bịt (duong_nc.py:249–267). `diem_dung` (duong_nc.py:299–315) và `lan_ngang_diem` (duong_nc.py:273–296) không thử. Ca dựng có số chồng 331,66 / 327,38 > 316. NẶNG, phải sửa trước lô 21.
2. ĐÚNG. Cùng gốc với #1: khi giữ làn (`tren`), nhánh chờ / ngang bỏ qua thước trôi. Gộp vào việc sửa #1.
3. ĐÚNG. Số đo nhất quán: bật `co_vong` thì vòng xong 7 so với 12 khi tắt. Lô 21 chạy với `nua_o.dno.co_vong` = false. Đây là công tắc, không sửa code. Luật người dùng "nối vẫn phải bình thường" xếp trên tỉ lệ đi nửa ô. Cách giới hạn (chỉ căn khi việc noi và len(duong) > 2) để vòng sau, sau khi bàn với người dùng.
4. ĐÚNG, mức VỪA. Chờ vượt ranh sang ô 96 ở 21/42 ca. Chưa có bom rơi sai, nhưng cửa đổi ô đặt theo chân. Sửa: cắt phím căn theo quãng trôi trước ranh, thiếu biên thì chờ giữa ô.
5. ĐÚNG (GỢI Ý). Nhận: thêm ca +17 px / đồng hồ chạy vào bàn tay.
6. ĐÚNG (GỢI Ý). Nhận: tách ca 18 và thêm hai ca bịt ở #1, ca farm lệch, ca mép trên.

Gạt ra ngoài:
- `tru`: Phán: giữ ngoài — agent khác đang làm trong worktree — giá nếu sai: soi riêng khi gộp.
- Tần suất trượt trong trận thật: Phán: giữ ngoài — đo ở lô 21 — giá nếu sai: lô 21 có thể có dính, bộ lọc + lô sẽ bắt.
- Phát lại giữ quỹ đạo cũ: Phán: giữ ngoài — số trận giả chỉ là chiều hướng — giá nếu sai: lô thật quyết.
