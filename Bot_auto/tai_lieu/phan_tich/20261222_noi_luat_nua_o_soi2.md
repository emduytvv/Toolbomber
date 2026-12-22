# HLM36 · Nới luật nửa ô, vòng 2 · Dòng theo 42370f0, mục 5 theo 6e999b3
## 1. Quét sau phanh · Đã chặn đúng ca gốc của soi1 #1
Số 353,32 px² vòng 1 tính cả ô 98 chưa cháy. Dựng lại kiem_pro.py:1667–1695, ô 97 (307,255), đang xuống, nhịp 25 ms, trôi 28,5 ms, 333,8 px/s. Chỉ tia 112 chạm thân. Trước 343,89 → sau 101,89 px², dưới 316.
1. duong_nc.py:401–410, nao_pro.py:1391,1503–1507 | NẶNG | Cùng cảnh, phím cũ PHẢI. Quét chỉ nối hướng xuống từ cuối 28,5 ms trôi phải. Báo 296,99, cho xuống. Nhả phải ngay, xuống 25 ms rồi trôi 28,5 ms thì chồng 343,89. Ngay tốc não 319,68 vẫn 321,98.
Nhịp 29 ms, nhả phải sau 3 ms vẫn 341,36. Thử trong bộ nhớ quét từ 0, ¼, ½, ¾ và hết trôi, ca 25 ms đổi sang trái, đỉnh 228,05. Cần quét từ mọi mốc phím cũ, kể cả khi có trượt.
Thử hai tốc cố định, nhịp 24 ms, 319,68 → 333,8 px/s làm đỉnh 312,71 → 334,21. Quét theo tốc cao nhất. Còn hở ngoài mot_cot (nao_pro.py:1362–1392). Cùng lịch, x=308,5, y=255, đang xuống. Nhịp trước 12,5 ms, nhịp sau 25 / 31 ms cho 326,10 / 381,18 px². Làn thường bỏ qua quét sau phanh. 69a8198 cũng dính. Cần kiểm chung phím cuối khi gần tia.
mon/di_dung.py:29–48 tính trượt với vật cản đã thấy. duong_nc.py:414–442 thử bịt trước mặt nhưng tách khỏi quét, chưa bao mọi thời điểm bom mới. Xem #6.
## 2. Giữ mặt sau ném
Soi1 #2 hết ở hạt 1012 (nao_pro.py:229–233). Cả hai ném ở +5,395 s, quay xuống +5,403. Trước ép phải lại +5,412 rồi bí +5,445. Sau đi trái rồi xuống, bí 1 → 0, dính 0 → 0 trong 9 s.
Tắt ca_duong, vong_mem, mot_cot ở 42370f0, phát lại 012959 với hạt 20261222 và đồng hồ cố định. 7.746 nhịp, 114 Space, 7 vòng xong. SHA-256 a4e275d66e667464… trùng 69a8198. Muốn tắt cả thay đổi giữ mặt phải đặt thêm mon.giu_mat_bo=false.
Tắt/bật riêng giu_mat_bo, 1012 đều trúng sau 249 ms. Mô phỏng chốt hướng ngay khi ném (dien_tap.py:97–102). Lô 21/22/23 mỗi lô 1 pro_nem_kq, 3/3 trúng, đổi hướng sau 58,6/55,3/52,4 ms. Chưa thấy mất cú hoặc bí mới do bỏ giữ mặt.
## 3. Nối và kích, số đếm thật lô 21 → 22
2. nao_pro.py:183,217,318–335,1741–1760, cua_pro.py:120 | VỪA | Nhịp đủ hoãn, nhịp nhẹ mất cờ đường cột, sat_ranh chặn. pro_don múa 241 → 181, farm 150 → 109. Theo bàn giao, thời gian múa ở |dx| ≥ 15 tăng 35,5 → 63,9 s. Cả hai lô đều 0 quả tại đó.
Ép hoãn ở 122353, tắt → bật tren_nhe trên 6e999b3. Nhịp sat_ranh 662 → 430, múa 67 → 84, farm 33 → 38, Space 122 → 145, bí 0 → 0. Lô 21 → 22 có 505 → 389 lệnh dat, trừ 9 kích mỗi bên còn 496 → 380.
vong_noi.py:92–99,188,277. Vòng đôi bắt đầu 56 → 43, xong 30 → 17. Bỏ sau quả đầu 26 → 26 (46% → 60%). Lô 22 có 10 thiếu chỗ trú, 8 cửa bác quả kế, 3 dừng khác, 5 rút, 0 lo_qua_sau. Thiếu gốc làm ít vòng, chưa giải thích hết tỉ lệ nối.
cham/bang_diem.py:636–672. Gốc múa nối 64/239 → 39/181. Trong đó cụm có quả vòng đôi 49 → 27, chỉ vòng đơn 7 → 9, ngoài vòng 8 → 3. Mất 22/25 ở nhóm đôi. Quả nối chỉ vào gốc máy tăng 14/92 → 29/76 lệnh thả.
3. nao_pro.py:1338,1427–1435,1493–1501 | VỪA | Có thể trễ. Dựng giữ đích, nhịp 12,5 ms, tốc 10, mọi lần đổi phím đều trôi 28,5 ms. Ô 67 → 158, hẹn 1,036 s. Tắt ba cờ, cửa duyet_don mở ở 0,800 s. Bật cả ba tới ô 1,1625 s, mở 1,175 s, quá hạn 39 ms kể cả tre_nhat 100 ms.
Đổi hướng 4 → 29 lần. Chỉ bật ca_duong + vong_mem mở ở 1,225 s. Còn 0,4 s lại về cách cũ. Nên tính trôi khi rẽ tới hộp bấm. Lô 22 có 98/90/109 noi_giua, nhưng lo_gio chỉ tăng 21 → 23 cả lô.
3b. nao_pro.py:1517–1528 | VỪA | pro_duong_px đo tới mép ô so với tâm, 180/193 chuyến múa lô 22 báo âm. So cùng mốc trước khi kết luận đi nhanh.
nao_pro.py:2065–2074, mon_danh.py:917–918. Vào thả lệch 3 → 10, xong 0 → 5, cả 5 đúng ô và nổ cùng gốc (122709 giây 82,416 ô 19). Kíp 9/9 nổ mỗi lô, 0 bấm lại. Lô 22 đặt tới kích 132–212 ms.
## 4. Phép thử
4. kiem_pro.py:940–982,1014–1036,1110–1143,1291 | VỪA | Trong 12 ca đổi, chưa thấy ca cũ trực tiếp cho lọt dính. 1a nới +1 lên +8, chạy lại 115 so với 109 nhịp, chậm 49,8 ms. 1b cho chọn phía sạch hợp lý. Ca 98 và 127 chỉ chấm phím và cờ. Thêm trôi biến thiên và chấm chồng tia thực.
kiem_pro.py:339–350,782–792. Bỏ dòng xóa nhe, hai ca rủ Phi tiêu trượt cả khi đồng hồ cố định (20 → 18 đạt). Chỉ chứng minh nhịp đủ.
Chạy riêng gói C đạt 18/18. So kíp lệch 149 ms với cách cũ 191 ms đổi cả hai cờ. Cùng bật ca_duong, kíp thường 141 ms, cả hai không dính. Tách kiểm tốc độ khỏi an toàn. Ép dt_tinh=14 ms tái hiện ca :391 bỏ góc vì nhip_dai thay vì may_tha, vẫn bỏ.
5. kiem_pro.py:1592–1606,1635–1661,1693 | VỪA | 13/13 vẫn đạt khi lần lượt bỏ kiểm bên trong mot_lan, đặt mot_e=0 hoặc noi_du=0 trong bộ nhớ. Ca 1635 đứng đồng hồ. Ca hai tia chỉ kiểm tra không ghi sự kiện. Ca phanh chỉ thử phím cũ xuống. Thêm ca #1 và kiểm hạn bấm thật.
## 5. Cờ tren_nhe và lô 23 (dòng theo 6e999b3)
6. nao_pro.py:183,217,324–336,2087–2095 | VỪA | Cùng ô vẫn có thể lệch khác. 8/63 cú pro_go_ranh đặt thường có |dx| < 15. Ví dụ 125856 giây 58,284 ô 155, lệch 17,3 → 14,6 px. Log không chỉ rõ nhịp nhẹ. Tính lại cờ, bỏ khi quá 30 ms hoặc đổi tốc.
cua_pro.py:120–130 vẫn xét bom_chac theo thân và phím hiện tại. Đúng ô 15/15, 25/25, 23/23, gồm 55 quả việc múa. Không lần nào đổi hướng lúc bấm. Khoảng mẫu lớn nhất của 63 cú là 29,84 ms.
Dựng nhịp nhẹ, lệch 17 → 14 vẫn cho đặt 97. Ở (317,260), giữ xuống, hoãn 12 hay 80 ms đều cho. Lệch 19 px hoặc biết vật cản 112 thì bác. Nếu 112 vừa bị bịt sau mẫu, mô hình trượt 15 ms tới x=321,8, ô 98. Thử thêm nhánh bịt khi có máy sát. Đây là nguy cơ giả lập.
7. nao_pro.py:1081–1092, nao/viec.py:241–258, nao/giu_phim.py:54–57 | NẶNG | 125856 thả nối đơn ô 188 giây 145,58, dư 52 ms. Bí 146,15 ở 175. Cứu nguy nhắm (420 / 468,5), không giữ được độ lệch dọc khi tới.
146,252 ở y=468,3, chồng 234 px², đang lên. toi_diem dự phóng lên 12 ms rồi trả xuống. 146,276 phím xuống, y=471, chồng ô 190 tới 320 px². Có 12 mẫu ≥316. Khiên bật 146,367. Giữ nguyên x ghi được, cố định y=468,3 tới 146,418 thì đỉnh chỉ 234. Duyệt cả trôi trước khi đảo dọc. Thử lắc ngang nếu sạch.
Ép hoãn phát lại 125856, tắt/bật tren_nhe đều bí 3, cùng đảo xuống. Quả sát ranh cuối trước dính ở 141,984 ô 101. Chưa có bằng chứng cờ cũ gây dính.
Ba lần bí khác, 125542 giây 116,32 bật Lò xo, 125856 giây 58,14 và 108,14. Trong −120 tới +270 ms quanh mỗi lần, đỉnh chồng đều 0.
## GẠT RA NGOÀI
Chưa đo tần suất ca #1 hoặc đổi tốc giữa nhịp. Chỉ thử các tốc cố định.
Chưa xác định lúc chốt mặt khi rẽ sớm. Ba cú thật đều rẽ sau 50 ms.
Phát lại ép hoãn giữ quỹ đạo cũ. Không suy số bom hoặc số lần dính của trận mới từ đó.
## KẾT LUẬN
(B) Giữ tren_nhe có điều kiện. Trước lô tiếp, sửa #1 quét đủ sau phanh và #7 giữ điểm cứu nguy. Siết #6 khi mẫu cũ hoặc lối sắp bị bịt. Lô 23 đã đánh.
<!-- DU -->

## Phán quyết Claude chính (22/12/2026 ~14:05)
1. ĐÚNG, NẶNG. quet_phim chỉ nối hướng mới từ CUỐI quãng trôi phím cũ; nhả sớm (mọi mốc trong trôi) cho 343,89 > 316; tốc phải lấy tốc cao nhất. Làn thường (ngoài mot_cot) cũng hở, 69a8198 cũng dính → sửa chung "phím cuối khi gần tia". Sửa trước lô 24.
2. ĐÚNG (xác nhận tren_nhe đúng gốc mất bom). Giữ.
3. ĐÚNG, VỪA. vong_mem + ca_duong có thể trễ hộp bấm (ca dựng quá hạn 39 ms; đổi hướng 4 → 29 lần). Khớp lô 22–23: vòng đôi 30 → 15–17, quả cuối ≤ 0,35 s 53 → 40 %. Sửa: tính trôi khi rẽ tới hộp bấm vào giờ tới; không kịp thì giữa ô.
3b. ĐÚNG. pro_duong_px đo khác mốc: sửa cách ghi.
4. ĐÚNG, VỪA (ca thử): thêm trôi biến thiên + chấm chồng tia thật cho ca 98 / 127 / 1a; tách kiểm tốc khỏi an toàn.
5. ĐÚNG, VỪA (ca thử): 13 ca nới luật không bắt khi bỏ kiểm bên trong → thêm ca #1 và kiểm hạn bấm thật.
6. ĐÚNG, VỪA. tren_nhe: tính lại cờ (hoặc bỏ) khi mẫu cũ > 30 ms / đổi tốc / lệch đã rời dải đường.
7. ĐÚNG, NẶNG (cơ chế CŨ, cùng chuỗi Đinh nằm sàn ở NOI_TIEP). Cứu nguy (NaoPro._cuu_nguy / toi_diem) không giữ độ lệch dọc khi tới điểm, đảo xuống vào tia thật. Sửa phía nao_pro.py (không sửa nao/): duyệt cả trôi trước khi đảo dọc, giữ điểm khi đã tới.
Gạt ra ngoài: tần suất ca #1 / đổi tốc giữa nhịp: Phán: giữ ngoài — lô thật đo — giá: lô 24 có thể dính; lúc chốt mặt khi rẽ sớm: giữ ngoài — 3/3 cú thật rẽ sau 50 ms — giá: mất cú Phi tiêu hiếm.
