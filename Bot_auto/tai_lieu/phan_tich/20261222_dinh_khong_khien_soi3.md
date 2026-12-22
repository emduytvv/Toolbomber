# HLM36 · Soi cuối 6f152de → 60d0a1d · 23/12/2026
1. #2, #3 ĐẠT lưới trống | mon/don_no.py:240–245,275–284 và nao_pro/kiem_luot.py:18–38 | 900 ca, 16/16 hết quá hạn. j674 Space 107,39 → 358,62 ms, hết dính. 795 an toàn, 104 bỏ, 1 hao cũ. Lưới 3.600 và lưới nổ 35 ms (1.800 ca) đều 0 dính, hao lần lượt 0 và 2.
2. NẶNG, chặn lô | nao_pro/nao_pro.py:206–211,289–297 và nao_pro/mon_danh.py:426–443 | Cửa cho chạy thẳng nên bỏ qua kiểm nguy 0,45 s. Lùi bị bác thì nhả phím, vẫn giữ đòn, bỏ né.
Bàn dựng ô 97, lệch xuống 13,5 px, tốc 333 px/s, lướt phải. Máy (7,2) kẹt ngõ cụt và máy (6,7). Bom 142 tuổi 2,45 s tầm 5. Bấm Đinh 8 ms, hiện 93 ms. Hai nhịp 24 ms tới +15,98 px rồi lùi. Bom 111 hiện ở 149 ms. Sân báo nguy sau 225 ms. Nhả 26 nhịp ở +13,32 px dù sân duyệt chạy tới x=340.
Bom 142 nổ ở 525 ms. Lan 10 ms/ô, nhịp sau lùi 8 rồi 16 ms, tại 549 ms chồng 340,2 >316 px² trước khi né (nao/nguy.py:20–33). Khi bác lùi phải duyệt cả đứng chờ. Nguy thì bỏ đòn ngay.
Chọn 112 đoạn nhịp 122046 có thể lùi về +13,1 đến +14,8 px. 19 bỏ trước bấm. Lan 10 ms/ô có 39/93 dính trước cứu, 54 gọi khiên cứu. Lan 33 ms/ô, 93/93 gọi khiên cứu. Thêm ca này vào nao_pro/kiem_pro.py:3349–3362.
3. NẶNG | nao_pro/mon_danh.py:426–437 và mon/don_no.py:194–202,258 | Qua cửa pro, 17/17 ca cũ an toàn. Lướt phải từ 80, chỉ thêm tường hoặc thùng ở ô 94 chéo sau thì 17/17 quá hạn mỗi loại. Thử tường trên 140 ca có lệnh lùi sau khi thấy Đinh, hao 17 → 130. Duyệt đoạn thân thật đi và trớn còn lại. Đừng đòi đi hết đường ngược.
4. VỪA | nao_pro/nao_pro.py:290–297 và nao_pro/mon_danh.py:432–437 | Lô 21–24, giả sử cần lùi lúc bấm thì 9/14 bị bác. Giữ quỹ đạo cũ, 3/14 bị chặn lùi khi căn trước bấm. Lần bác đầu do canh máy ở 2 cú, do duyệt lùi ở 1 cú. 122709 vốn xịt, 125856 vốn sót, 085603 từng nổ. Không thấy bác lùi sau bấm.
085603 ô 46 giây 33,775 lệch (+13,7,+4) px. Trễ phím 1 nhịp, bản cũ bấm ở 33,967 s. Bản mới nhả 16 nhịp rồi bỏ ở 33,983 s. Tách căn trước bấm khỏi lùi sau khi lỡ Space. Duyệt tới đúng làn dọc 13,5 px trước khi giả nổ.
5. Giờ từ mở đến Space | mon/don_no.py:243,275–284 | 779 cặp cùng Space, trung bình 200,08 → 193,20 ms, sớm 6,88 ms. 628 giữ nguyên, 49 sớm, 102 chậm trung bình 81,08 ms, tối đa 396,01 ms. Lưới 3.600 sớm 8,55 ms.
6. GỢI Ý | nao_pro/mon_danh.py:139–142 | Ghép 102 độ trễ tăng với 12 cú đã nổ, tính từ lúc bấm Đinh. Điểm P trung bình 0,942 → 0,933. 16/1.224 lần tụt dưới ngưỡng ở 3 cú. Có thể để máy thoát thêm. Đếm hụt theo độ trễ ở lô.
7. #5, #12 ĐẠT | nao_pro/nao_pro.py:263–284 và nao_pro/kiem_pro.py:3426–3451 | Dùng P kíp do não tính ở 98. Trễ 110 ms, quá hạn 1,31 s và hai kiểu ngắt đều chặn lúc 0,52/0,59 s, mở 0,61 s. Đột biến khoá riêng sau bấm và thấy sàn làm ca 9 SAI.
8. #7a, #8 ĐẠT | nao_pro/mon_danh.py:499–512 và nao_pro/nao_pro.py:268–271,287 | Trễ 1,10/1,49 s vẫn mở dọn, 1,51 s loại. Tia tới sau 0,80 s thì đợi. Đang dọn mất Đinh sau 8 ms thì huỷ. Hiện lại sau 80 ms, thêm 1,32 s vẫn không nhận nhầm.
9. #9, #11 ĐẠT | nao_pro/kiem_pro.py:3364–3378,3409–3424 | 12/12 có bẫy phía chạy không Space, 4/4 thông vẫn Space. Bỏ xét lại hướng chính thì ca 5 và 7 SAI. Bộ chọn và mở chỉ nhận 1,86 trong 1,84/1,85/1,86 s. Hạ riêng từng nơi xuống 1,1 s đều làm ca 8 SAI. Bàn tay pro 337 ĐẠT, 0 SAI.
## GẠT RA NGOÀI
- Không đánh game theo luật. Chưa đo số thoát, dính và Đinh sót thật. P chỉ là dự báo.
- Dựng 14 lần mở với phím trễ 0–2 nhịp. Mô hình chuyển động chỉ tái tạo 7/42 lần bấm ở 6f152de, 6/42 ở 60d0a1d. Chưa thể khẳng định mất một cú thật.
## KẾT LUẬN (B) · Giữ nhưng phải sửa thêm
**CÓ lỗi NẶNG chặn lô 3–4 trận.** Sửa mục 2 (đứng chịu tia), 3 (hao Đinh). VỪA mục 4 (căn trước bấm).
<!-- DU -->

## Phán quyết Claude chính (23/12 ~00:47)
- 2, 3 ĐÚNG hướng (đọc đoạn "Nếu bị bác thì nhả phím" trong báo cáo sửa 2: nhả phím mà vẫn giữ đòn, bỏ cứu). 4 nhận. Chưa tự dựng lại số 39/93 và 17 → 130.
- HẾT TRẦN 3 VÒNG, còn NẶNG → KHÔNG gộp 60d0a1d. Giữ ở nhánh `dinh-luot-lui-chua-dat`. Lô 23/12 dùng `aceb000` (không bật khiên + khoá riêng Đinh, cách lướt = bản gốc, đợi nhịp TẮT).
- Rủi ro chấp nhận ở aceb000: lướt tự dính 9/900 ca (có sẵn ở não hiện tại; 13 cú lướt thật lô 21–24: 0 dính).
- Hướng làm lại sau: lùi bị bác thì bỏ đòn (chưa bấm) hoặc về né bình thường (đã bấm), không đứng chờ; chỉ duyệt đoạn thân thật sự đi. Làm thành việc mới có số nền.
