# HLM36 · Kiểm sửa cuối trước lô 21 · a24d414 → 21d5252
## 1. An toàn và đối chứng
- nao_pro.py:1148–1159. Tắt diem_nua_o trùng 94bdb85 trên 7.746 quyết định kèm món trận 012959, hạt 20261222, đồng hồ 100. SHA-256 7803fbdc1cfb2a72… cả hai. Cùng 114 Space và 6 vòng xong.
- duong_nc.py:264–267,296–301. Soi3 #1 hết trên vết cũ. Cộng phần còn lại tới 30 ms và trôi 28,5 ms, trừ quãng tới tâm. nao_pro.py:1303–1309 vẫn thử vị trí sau nhả phím cũ.
- Ô 97 (310,260), bịt 112 sau 2 ms, mẫu 25 ms. Bẻ trái ngay, vào 96 sau 150 ms. Đỉnh 336,95 → 217,07 px². Quét lại 77 giá trị x, bịt sau 2 / 8,33 / 12,5 ms, số vị trí giữ xuống vượt 316 từ 13 / 5 / 0 về 0 / 0 / 0.
- nao_pro.py:1486–1494. Soi3 #3 hết. Lấy x2, y2 của máy sống từ mẫu hiện tại trước ngưỡng 120 px. Từ 121 xuống 116 px bỏ trú 95 ngay, chuyển 79. Đúng 120 vẫn nhận 95.
- Soi3 #5 hết trên hai vết. nao_pro.py:1385–1397. Chỉ thay nhịp 44,6076 s ô 69 (1004, dư 5 ms) hoặc 9,6563 s ô 56 (1018, dư 11,86 ms). Cả hai từ lên đổi phải, bí 1 → 0 mỗi đoạn. Chạy đủ 60 s bản mới đều 0 dính, 0 bí dù đã rẽ khác trước đó.
- Chỉ căn lối lui khi việc là cho, bom vừa đặt chưa hiện, phải rẽ ở ô kế và thiếu dư. Có thử trượt, duyệt đi. Hướng bẻ vì lịch thả vẫn qua cửa (nao_pro.py:1315–1324).
- Lọc 0833 mã 0. Bàn tay 269/269, 40 lượt giả và 187 cảnh đều 0 dính, 0 bí. Tôi thử lại 6 biến thể cảnh 232433 giây 92 và 060749 giây 62 / 152, sạch cả 6. Bàn trễ cũ 51,95 s vẫn ghi 5 lần dính, ngoài 187 cảnh.
1. nao_pro.py:1359–1380 | VỪA | Chờ ô 97, nhặt, farm đều 0/42 vượt ranh với nhịp đều. Dùng 87 đoạn × 80 khoảng mẫu dưới 30 ms của 012959, giữ trễ 28,5 ms, chờ vượt ô theo nao/duong.py:27 ở 65/87 đoạn, cũ 59/87. Riêng vượt cột giảm 46 → 38. Trễ 8,5 ms đều 0/87.
- Phanh lấy nhịp vừa qua để đoán nhịp kế. Có lúc 7,7 → 16,8 ms, lệch lên tới 21,29 px. Ép thử 5 lịch tia kề × 87 đoạn tới lúc rời ô, đỉnh 289 px², 0 ca tới 316. Nên tính cả lệnh chưa ăn. Ép cố định 30 ms hết vượt nhưng mất toàn bộ 30,5% nhịp đứng lệch cột khi trễ 8,5 ms.
## 2. Vì sao mất vòng
2. nao_pro.py:1359–1380 | VỪA | Soi3 #4 hết ở ô 36 hạt 7 trống. Phanh 4,490 s đổi phải thành lên, lấy lại Space 4,540 s. Chưa lấy lại tổng bom và vòng. Bảng ghi bom / vòng xong. Hoàn tác riêng #4 trong bộ nhớ vẫn giữ #1, #3, #5.
| Bàn giả 30 s | a24d414 | 21d5252 bỏ riêng #4 | 21d5252 |
|---|---:|---:|---:|
| 7, 11 × trống và có khối | 118 / 9 | 117 / 8 | 110 / 6 |
| Thêm 5, 13, 17, 19 × hai bàn | 236 / 24 | 227 / 16 | 224 / 15 |
- Bốn bàn đầu trên đường 25,71 → 26,37%. Phanh dọc 99 nhịp. Hạt 7 trống lỡ giờ 2 → 7 vòng. Hạt 11 có khối, 6,001 s ô 108 đổi phải thành xuống. 6,208 s ở 93 thay vì 94, mất Space. Thử giữ phanh cũ khi chưa có đích thả gần.
- duong_nc.py:296–301, nao_pro.py:1310–1324. Bỏ #4 vẫn mất 9 vòng trên 12 bàn. Hạt 7 có khối, 8,649 s ô 133, thước trượt mới bẻ xuống thành phải. Hạt 11 có khối đổi ở 8,159 s ô 157. Dùng lại thước cũ thì trùng quỹ đạo đầu 12 s và 30 s tương ứng. Giữ thước an toàn.
- nao_pro.py:1273–1296,1315–1320. Cả 12 bàn mới 0 dính, 0 bí. Xếp giờ chỉ đổi thứ tự 1/114 lần trên 12 bàn, 0/234 lần phát lại lô 20. Phát lại vẫn 437 Space, 24 vòng xong, 0 bí. Chưa có bằng chứng phép tính giờ làm hỏng nối.
## 3. Bảy ca bàn tay
- kiem_pro.py:1329–1410,1493–1560. Tự chạy hai hàm được 47/47, thay não cũ thì sai cả 7 ca mới. Có hai ca cùng phụ thuộc một lần bịt 112. Giờ đến 159 / 173 là 100 / 62,5 ms cả hai bản.
3. kiem_pro.py:1386–1410 | VỪA | Bỏ xếp hướng theo giờ thả hoặc bỏ thử trượt và duyệt đi trong nhánh căn sau thả vẫn 47/47. Ca 69/56 ép số dư, chỉ xét hướng. Ca 36 hỏi cửa ngay tại chỗ. Thêm ca hai hướng khác hạn và ca hướng căn bị bác. Theo tới lúc đặt trong mô phỏng.
4. kiem_pro.py:1498–1527,1555–1560 | GỢI Ý | Hai ca ép trú 55 / 50 mẫu bắt được khoá sai và đổi đích muộn. Ép lái trú luôn đi xuống vẫn 47/47. Về dính, ca cuối chỉ đòi chồng khi bật ≤ tắt, 367,44 ≤ 480 vẫn đạt. Thêm ca thân chạy theo phím và phải dưới 316.
## GẠT RA NGOÀI
- Chưa đo dính thật. Thử ranh chỉ mượn khoảng mẫu, giữ trễ cố định. Phát lại giữ quỹ đạo cũ.
- Không suy mức tụt trong trận từ 12 bàn giả. Máy đứng yên, không va chạm, phím ăn ngay. Chưa tách được từng vòng sau khi đường đã khác.
## KẾT LUẬN
**(A) Được đánh lô 21** với cấu hình thong_so_pro.json:59, bật điểm, luon và tru, tắt co_vong. Chưa thấy lỗi NẶNG mới. So xen kẽ, theo dõi vượt ô khi chờ, bác sat_ranh và vòng xong trên phút.
<!-- DU -->

## Phán quyết Claude chính (22/12/2026 ~08:55)

Kết luận (A) nhận: đánh lô 21 với HEAD (co_vong false, tru true, luon true).
1. ĐÚNG (VỪA, ghi nợ). Chờ vượt ô trên khoảng mẫu thật 65/87 (cũ 59/87); đỉnh chồng 289 < 316, chưa dính. Lô 21 theo dõi vượt ô khi chờ.
2. ĐÚNG (VỪA, ghi nợ). Bom / vòng xong tụt trên bàn giả (236 / 24 → 224 / 15) do cả thước trượt an toàn (#1) lẫn #4. Không chặn lô; lô 21 đo vòng xong / phút và quả cuối sát trên trận thật, đưa ra bàn với người dùng.
3. ĐÚNG (VỪA, nợ ca bàn tay). 4. ĐÚNG (GỢI Ý, nợ ca bàn tay).
Gạt ra ngoài: Phán: giữ ngoài cả hai dòng — chỉ trận thật trả lời — giá nếu sai: lô 21 cho số.
