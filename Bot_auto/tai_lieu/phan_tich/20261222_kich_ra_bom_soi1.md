# Soi Space kích ra bom thường · b0b6c33 → faf3078 (nao_pro y hệt fe67776)
## 1. Cửa kích
1. cua_pro.py:319–351, mon_danh.py:534–546,853–866 | GỢI Ý | Đúng ca lô 20. Tại 013149 29,758 (65,5 / 152,1) cửa cũ cho kích #87, cửa mới bác khong_o_tru. Giữ phép thử ô chân theo (x,y+4), ô kề có thể rơi và nổ lây riêng từng khả năng.
- Ép riêng lần bấm cũ. Tại mẫu #88 hiện sau 65,4 ms, nhận đúng ID, bỏ dự báo kích #87. Lịch vẫn có #88, #87 còn là kíp và có thể nổ lây sau 1,281 s. Tìm lại lối tới 90 dư 0,79 s (cua_pro.py:231–245).
2. cua_pro.py:334–364,210, mon_danh.py:541–546, nao/viec.py:207–219 | NẶNG | all() chỉ hỏi có đường trên từng sân. Không buộc hướng đang chạy theo lối ấy. Khi chờ ID, não chỉ giữ lịch kích. Dựng lại được hết đường ngay cả khi mọi sân đều cho.
- Bàn giả còn sàn 63, 78–81, 94. Kíp 63, mình (236,220) ở 80, tốc 9, tầm 4, giữ phải. Cửa dự đoán x=239,60 sau 12 ms. Thử đúng cả 80/81. Cả hai sân gộp có lối trái 79→94 dư ≥2,57 s, nhưng quyết định là phải tới 81 kèm Space.
- Theo hướng não mỗi 11 ms, sau 66 ms x=242,6. Cho bom thường hiện tại 80 thì nhận ID đúng vẫn pro_het_duong, 0 ô trú. Đổi sang 81 thì 5 ô trú.
- Quét 35 cặp nhịp 8,33–16,67 ms và trễ hiện 50–100 ms trên cùng bàn. 0 ô trú ở 16/35 ca bom 80, 0/35 ca bom 81. Duyệt và giữ cùng một đoạn thoát thật tới khi phân biệt được kết quả, kể cả qua ranh.
## 2. Kích nhanh
3. cua_pro.py:337–350, mon_danh.py:538–541 | NẶNG | Phát lại 6 trận, khôi phục byte 0x5c. Thử cửa tại mẫu sát phím thật, giữ hướng đang chạy. Cũ qua 19/19 Space của 18 kíp. Mới qua ngay 8, bác 11. 18/18 kíp thật đều đã bấm và nổ, không thấy tự hết giờ hay bị bỏ. Từ hiện đến mất 0,182–1,165 s. Không lần nào đụng ngoại lệ 1,2 s.
- 012645 47,38 mở lại sau 49 ms, 192520 61,99 sau 35 ms. Còn 9 phím trên 8 kíp không thấy mở lại trước lúc kíp biến mất trên vết cũ. Chưa thể coi là 8 kíp bị bỏ.
- Phát lại cả quyết định, giữ vị trí đã ghi. 8/18 kíp kích như cũ, 2/18 chậm 36 và 48 ms, 8/18 chưa bấm khi ID mất. Độ trễ tính từ nhịp quyết định nên lệch 1 ms so với phím thật. Phần chậm quan sát được do cửa mới, không do bỏ ngoại lệ.
- Bị bác đến cuối vết kíp gồm 191851 13,77 / 37,07, 192205 34,94, 012645 63,51, 012959 thắng 29,58, 013149 11,62 / 24,96 / 29,76 / 30,58. Bỏ #88 khỏi phát lại 013149 vẫn chưa mở lại cho tới #87 biến mất.
- 9/11 phím bị bác vẫn qua từng sân riêng, chỉ trượt khi gộp. Gộp tới hết tia thay vì tới lúc biết kết quả. nao/duong.py:148–156,198–201 chỉ cho đợi 50 ms. Thử cho tìm chờ tới 9 s mở thêm 3 cửa (013149 11,62 / 24,96 và 012645 63,51), dư 1,41 / 1,59 / 2,03 s. Không mở lại riêng ca 29,76.
- mon_danh.py:537–541,997–1005 | Bàn giả sàn 63–65,79,80. Kíp 79, mình 63 ép trái vào tường. Bản cũ kích nhịp 2, mới 400 nhịp (5 s) không kích, có Khiên thì đòi bấm nhịp 162. Hai nhánh riêng có lối, gộp cần chờ tại 63 khoảng 0,98 s. Thử cho tìm chờ tới 1,5 s thì kích nhịp 2.
- Không khôi phục ngoại lệ kích bất chấp cửa. Chỉ buộc đi chung khi chưa phân biệt được kết quả, sau đó kiểm riêng. Nếu cửa bác lặp thì đổi chỗ kích trước khi phí khiên.
## 3. Nhận nhầm
4. mon_danh.py:422–446,463–465, cua_pro.py:73–75,159–171 | VỪA | 19 phím có nạp lệnh thường thật chỉ ghi #88. Bom máy đã biết chủ không lọt (nao/ban.py:113–131). Còn hở lệnh mình cũ rơi lệch ô.
- Dựng ngay mẫu #88, thêm lệnh thường trễ 480 ms ở 61, có nhảy trễ. Bộ nhận kích lấy #88 ở 46 và xóa giờ kích #87. Bộ ghép thường cũng nhận #88 ở ô kề. Nếu là bom cũ thì mất cảnh báo nổ thật. Ghép một ID cho đúng một lệnh trước khi xoá lịch. Mơ hồ giữ cả hai khả năng.
- Lệnh chờ đúng ô thì không nhận. Dựng cùng mẫu với lệnh tại 46, dự báo kích giữ nguyên, 0 ô trú. Cần ghi sự kiện mơ hồ và xét lại sớm. mon_danh.py:426–442 chỉ nhớ một lần kích, ghi đè khi bấm lại (cho_kich 350 ms, chờ trễ tới 4 s).
## 4. Chi phí
5. nao_pro.py:165–220, mon_danh.py:536–541, cua_pro.py:319–350 | VỪA | Đo cả quyet trên cùng 476 nhịp có kíp ở 6 trận, đảo thứ tự hai bản, cố định đồng hồ logic. p50/p99 từ 3,491/7,821 lên 4,576/12,682 ms (+1,085/+4,861). Quá 12 ms từ 1 lên 8 nhịp. Lượt khác tăng 1,160/5,148 ms.
- Số lượt xét kích tăng 131→269. Riêng p99 mỗi lượt từ 2,828 lên 9,044 ms. Dùng lại phần dựng sân trùng trong cùng nhịp, vẫn xét lại lối khi đầu vào đổi.
## 5. Ba ca bàn tay
6. kiem_pro.py:1880–1950 | VỪA | 3/3 có giá trị. Bỏ gộp lịch, ca 1 sai. Trả riêng cửa lệch cũ, ca 2 sai kể cả chạy độc lập. Bỏ lọc chủ, ca 3 nhận nhầm máy #89. Bỏ xoá lịch, ca 3 cũng sai.
- Bỏ toàn bộ ô phụ, cả 3 vẫn đạt. Ca 2 y+4 rơi ngay vào 78, không chứng minh trôi qua ranh. Cửa chỉ kích vốn cho qua nên chưa cô lập ngoại lệ khiên. Bỏ chốt trùng lệnh cùng ô, ca 3 vẫn đạt. Thêm ca #2–4, đo liên tiếp tới lúc thấy ID.
## GẠT RA NGOÀI
- Vết cũ kết thúc khi kíp nổ. Không biết máy sẽ phản ứng ra sao hay lúc nào kíp chưa bấm sẽ tự nổ. Không có mẫu thật giữ quá 1,2 s để tách riêng ngoại lệ khiên.
- Ca qua ranh, kẹt 5 s và lệnh trễ chồng nhau là bàn dựng. 16/35 chỉ mô tả độ nhạy theo nhịp trên một bàn, không phải tỉ lệ chết thật.
- Chỉ thử ba ca mới và biến thể liên quan. Không chạy lại toàn bộ bộ lọc vì phạm vi là cửa kích. Số ms phụ thuộc tải máy.
## KẾT LUẬN
**(B) Giữ nhưng phải sửa trước khi đánh.** Ưu tiên #2 giữ hướng thoát chung tới khi rõ kết quả, rồi #3 giải lại theo từng nhánh và đổi chỗ nếu kẹt. Bổ sung kiểm #6 cho cả hai. Tiếp theo xử lý trùng ID #4 và chi phí #5.
<!-- DU -->

## Phán quyết Claude chính (22/12 ~06:15)
1. Nhận: ca 013149 được chặn; phần NHẬN #88 đúng ID và bỏ dự báo kích là phần cứu được ca này (bỏ lịch sai thì có lối 61→76→75→90 dư 0,79 s, theo chính báo cáo lô 20 #1).
2. ĐÚNG về cơ chế, HẠ xuống VỪA: chỉ chạm khi Space ra bom thường (10 / 237 = 4 %) VÀ hướng đang chạy rời lối chung. Không chặn lô; để vòng sau.
3. ĐÚNG, NẶNG, và là lỗi CHÍNH của bản sửa: 8 / 18 kíp không được kích trên phát lại, trái luật người dùng "Bóng điều khiển đặt là nổ nhanh, không để dành". Nguyên nhân: gộp hai sân tới hết tia. Sửa: KHÔNG gộp; mỗi khả năng (kích được / ra bom thường ở chân hoặc ô có thể rơi) phải có lối RIÊNG (9 / 11 cú bị bác sẽ qua). Không khôi phục ngoại lệ "kích bất chấp cửa".
4. ĐÚNG, VỪA: nhận nhầm khi có lệnh thường của mình rơi lệch ô cùng lúc. Sửa: chỉ nhận khi đúng MỘT ứng viên; mơ hồ thì giữ cả hai khả năng và ghi sự kiện.
5. ĐÚNG, VỪA: +1,1 / +4,9 ms p50 / p99 ở nhịp có kíp. Sửa cùng #3 (bớt dựng sân trùng trong một nhịp).
6. Nhận: thêm ca cho #3 (kíp không bị kẹt khi từng khả năng riêng còn lối) và #4.
Quyết: giao phiên SỬA vòng 2 làm #3, #4, #5, #6. #2 để sau.
