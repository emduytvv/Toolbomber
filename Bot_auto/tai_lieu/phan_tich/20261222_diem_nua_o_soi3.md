# HLM36 · Đi nửa ô vòng 3 · 445d98e → dc6d06b
## 1. An toàn
- Soi2 #1–2 hết ở hai ca cũ. duong_nc.py:273–300,325–330 và nao_pro.py:1273–1295. Tốc 10. Bịt 82 khi đi lên từ (317,260) thì bẻ trái, chồng 331,66 → 271,72 px² (trôi 28,5 ms). Bịt 98 khi đi phải từ (311,5,268) thì bẻ lên, 327,38 → 293,66 (cũ 25 ms, sửa thử 28,5 ms). Đã thử cả đổi tốc và mẫu 36 ms.
- Soi2 #4 hết trên lưới cũ. nao_pro.py:1327–1341. Chờ 1 s ô 97, 3 nhịp × 14 độ trễ cố định, vượt ranh 21 → 0/42. Nhặt và farm 0/84. Bỏ nhịp nhẹ khi đang căn làn, có bom mới hoặc chờ ở ô có lịch nổ (217,323–329).
1. duong_nc.py:282,295–298 | NẶNG | Cửa lấy tia cả nhịp nhưng chỉ trượt 28,5 ms sau tâm. Dựng ô 97 (310,260), giữ xuống đi 157, tia 83/98/113. Bom bịt 112 sau 2 ms, mẫu sau 25 ms mới bẻ trái. Chồng 200,29 rồi 336,95 px² trước khi phím ăn. Bẻ ngay chỉ 217,07. Duyệt cả phần nhịp còn lại sau bịt cộng trôi. Đây là hướng dự phòng, tắt điểm vẫn lọt.
- mon/di_dung.py:29–46, nao_pro.py:1285–1295. Quét 77 vị trí x = 308,8–316,4 bước 0,1. Bịt sau 2 / 8,33 / 12,5 ms, có 13 / 5 / 0 vị trí vượt 316 ở ít nhất một nhịp thử 12,5–28,5 ms. Lô 20 có 2.758/36.747 khoảng mẫu 25–30 ms, chưa biết bao lần trùng lúc bịt.
- Đối chứng #1 trong bộ nhớ. Dùng quãng trượt v × (nhip_dai + tre_p95) − q sau tâm, phím đổi từ xuống sang trái ngay ở (310,260). Cả hai hướng qua duyet_di. Cần giữ quãng nhả phím cũ nếu đang rẽ.
- Tắt diem_nua_o bỏ chốt (nao_pro.py:1148–1159,1273). Trận 012959 trùng 94bdb85 cả 7.746 quyết định kèm món, SHA-256 7803fbdc1cfb2a72…, hạt 20261222, đồng hồ 100.
## 2. Bản gộp
- thong_so_pro.json:59, duong_nc.py:211 đúng cấu hình. luon, tru bật, co_vong tắt, đứng lệch chỉ việc cho. Git xác nhận b868251 đã chứa cd53e51.
- nao_pro.py:1148–1168,1505–1525. Đúng nút trú trả thẳng _huong_tru, bỏ qua _huong_diem và _diem_chot_huong. Còn gỡ kẹt và cửa đi nao/viec.py:207–213. Chỉ xét lại het_duong_lui tới đúng điểm trú.
- Soi1 #9 hết. nao_pro.py:782,843–851,1464–1484. Rút nút trước chấm việc 136 lần, 0 khoá sót. Bật/tắt trú trên 36.750 nhịp lô 20 cùng 437 Space, 42 rút, 24 vòng xong. Qua đủ bốn quả 012959 giây 58,77 / 65,63 / 71,73 / 92,50.
- Soi1 #10 hết ở ca cũ. nao_pro.py:1433–1457,1501–1503. Lái nhầm nút từ 28/103 xuống 0/26. Tia đang cháy khi lệch xuống 12 px và giữ lên và tia tới sau 40 ms từ tâm đều loại điểm trú. Hàm vẫn so ô và giờ, nên so luôn khoá.
## 3. Chỗ trú
- nao_pro.py:1493–1499,1512–1525. Bản gộp ghi 6 lần bắt đầu trú trên 3 trận, so với 4 lần người làm báo, cả 6 đi xuống. 012645 giây 125,92. 012959 giây 58,78 / 65,69. 013149 giây 39,94 / 150,66 / 158,66. Chưa thấy nâng dư cửa thả.
2. nao/viec.py:189–194, nao_pro.py:782,1491 | GỢI Ý | Bơm cùng lịch tia vào sân chính và sân gấp. Quét 315 ca mỗi nhóm, nhịp 12,5 ms, trễ 28,5 ms. Máy tiến gần / ở xa có 189 / 245 ca chọn trú trước tia. Bật cứu 20 / 27, làm dính thêm 0 / 0, cả hai dính 23 / 26.
- Ví dụ ô 95 (+7,−8) giữ phải, tia 91–99 tới 85 ms. Đích 117 → trú 94 ở 25,2 ms → sân gấp ở 50,2 ms. Chồng 367,44 px², tắt trú 480. Cần thử tiếp hướng xuống khi mất nút. Chỉ bơm tia sân chính như kiem_pro.py:1351–1358 tạo đường thoát giả.
3. nao/viec.py:189–194, nao_pro.py:782–783,1435–1441 | VỪA | Máy từ 121 tới 116 px vẫn cho trú 95 một nhịp vì đọc danh sách cũ trước _nhin_dich. Đọc vị trí mẫu hiện tại trước ngưỡng 120 px.
## 4. Rẽ và nối
- nao_pro.py:1304,1359–1365,1384,1399. co_vong tắt thì tre_re không tác động. Khi bật chỉ ngăn căn ngược qua tâm làm trễ ô đầu. 232433 từ 92 s qua 5 s sạch cả hai chế độ. 060749 từ 62 và 152 s sạch ở cấu hình lô 21.
4. nao_pro.py:1273–1295,1330–1339 | VỪA | Bốn trận giả hạt 7/11. Trên đường / bom / vòng xong từ 30,6% / 125 / 12 xuống 25,7% / 118 / 9. Không chọn trú. Bỏ riêng đổi hướng của chốt được 30,3% / 127 / 12. Bỏ riêng phanh được 29,3% / 119 / 10. Không cộng hai hiệu ứng.
- Chốt đổi 122 hướng. Hạt 11 có khối, 5,163 s ô 124 đổi phải thành lên, 5,246 s ô 125 bị sat_ranh. Hạt 7 trống, 4,490 s phanh ở 36, mất Space lúc 4,540. Giữ chốt an toàn, tính lại giờ đến ô thả sau bẻ.
5. nao_pro.py:1079–1090 | VỪA | Lọc 0752 sạch 187 cảnh, 40 lượt giả 0 dính nhưng bí 2. Hạt 1018 bí cả bản cũ. Hạt 1004 mới bí 44,67 s sau Space ô 69 lúc 44,60, thoát qua 54. Không trú. Bỏ chốt hoặc phanh đều đổi quỹ đạo từ trước. Ghim đoạn này khi kiểm đường lui sau thả.
## 5. Ca bàn tay
6. kiem_pro.py:1245–1327 | GỢI Ý | 34 ca đi và 6 ca trú đều qua. Bỏ riêng kiểm trượt trong làn ngang và đứng vẫn qua 40/40 vì chốt cuối đỡ. Bỏ chốt rớt 26/27/29. Mẫu 36 ms vẫn bịt ở 12,5 ms. 33/34 bắt được bỏ tre_re nhưng chỉ xét hướng. Giữ ca +17 có đồng hồ ở 1285–1311. Thêm giờ đến thật cho 33/34 và ca #1.
7. kiem_pro.py:1331–1409 | VỪA | (a) có 0 mẫu còn ở 95 lúc cháy, (e) chỉ 2 mẫu ở đó. Bỏ từng kiểm rút nút, máy gần, duyệt lại đường trú hoặc chỉ so số ô vẫn qua 40/40. (b–c) bắt được thu vùng và bỏ trôi. (d) chỉ kiểm sân thả. Ép giữ trú qua tia, kiểm khoá, đổi đích và ca #2.
## GẠT RA NGOÀI
- Chưa có lô 21 thật. Ca #1 dùng trượt mô phỏng. Ca #2 bơm lịch không biên, đo tới 20 ms sau tia tới. Không suy tần suất dính thật.
- Phát lại giữ nguyên thân và đối thủ nên không đo được lợi né thật. Không quy lần bí hạt 1004 cho riêng chốt hay phanh.
## KẾT LUẬN
**(B) Giữ bản gộp. Trước lô 21 sửa #1, kiểm lại ca bịt giữa hai mẫu và chạy lại bộ lọc.** Ưu tiên tiếp #3 rồi #4–5.
**dno.tru bật** cho lô 21 sau khi sửa #1. Không mất vòng trên lô 20, cứu thêm 47 ca dựng, 0 ca dính thêm. Giữ co_vong tắt.
<!-- DU -->

## Phán quyết Claude chính (22/12/2026 ~08:20)

1. ĐÚNG. Thước trượt chỉ xét 28,5 ms sau tâm, không xét phần nhịp còn lại sau lúc bịt (duong_nc.py:282,295–298). Ca dựng chồng 336,95 > 316. NẶNG, sửa trước lô 21.
2. ĐÚNG (GỢI Ý). Nhận: lô 21 bật tru. Không sửa gì thêm.
3. ĐÚNG. Máy 116 px vẫn cho trú vì đọc danh sách máy cũ. Sửa: đọc vị trí mẫu hiện tại trước ngưỡng 120 px.
4. ĐÚNG. Chốt hướng (_diem_chot_huong) + phanh làm tụt trên đường 30,6 → 25,7 %, vòng xong 12 → 9 trên trận giả. Sửa: giữ chốt an toàn, tính lại giờ tới ô thả sau khi bẻ; phanh không ăn mất nhịp Space.
5. ĐÚNG. Claude chính đo thêm: bàn diễn tập hạt 1004 và 1018 bí khi bật diem_nua_o + co_vong TẮT (dc6d06b, 78aba09, tắt tru: 1/1 mỗi hạt); bật co_vong (78aba09) hoặc tắt diem_nua_o: 0. 445d98e tắt co_vong: 1004 sạch, 1018 bí. Cả hai lần bí ngay sau khi vòng thả (0,06–0,13 s), việc "cho". Sửa: đường lui sau thả khi co_vong tắt.
6. ĐÚNG (GỢI Ý). Nhận: thêm giờ đến thật cho ca 33/34 và ca #1.
7. ĐÚNG. Ca trú (a) (e) gần như không có mẫu ở điểm trú; bỏ kiểm vẫn qua. Sửa ca: ép giữ trú qua tia, kiểm khoá, đổi đích, ca #2.

Gạt ra ngoài:
- Tần suất dính thật: Phán: giữ ngoài — đo ở lô 21 — giá nếu sai: lô 21 có thể dính, bảng điểm bắt.
- Lợi né thật của trú: Phán: giữ ngoài — phát lại không đo được — giá nếu sai: chỉ biết qua lô thật.

Vòng sửa 3 là vòng sửa CUỐI (trần 3 vòng). Sau sửa 3: bộ lọc + soi kiểm; còn NẶNG thì dừng, báo người dùng.
