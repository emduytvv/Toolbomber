# Lô 28 · e98663b → 1b89389 · đường dẫn mặc định từ nao_pro/ · thứ tự 020128 / 020441 (thắng 148,29 s) / 020722
## 1. An toàn
60. ray.py:1655–1688, lai_ray.py:208,236 | NẶNG | #51 hết lỗi vòng lặp. Không lùi được thì trả h, mép gốc. LaiRay tách tai_cho và kiểm đường về. Ca 675 giảm 29 → 0 khung dính. CÒN nhớ sai trong 30 ms. Phát lại kiểm 695 lượt dùng lại. 2 lượt cùng giây 111,568 trận 020128 tính mép mới ra None.
Dựng tuyến xuống qua (277 / 228,5), đợi tới 0,9 s. Sau 10 ms thêm tia 81–82 từ 0,26 s. Tại (277 / 211,5), có nhớ vẫn mép 16, lùi 154 px, bấm lên. Xóa lui_cu thì mép 0, lùi 0, bấm xuống. Cả hai qua Mang.kiem. Đổi tuyến xuống thành lên cùng nút sau 10 ms cũng kéo lại h=2 thay vì 3. Xóa nhớ khi đổi hướng, mép, giờ rời, vị trí hoặc lịch tia.
61. ray.py:862–864,904–924,1111,1189–1195,1296–1301, ray_loi.c:446 | NẶNG | Hai lõi dùng chung bộ lọc nút đầu nhưng lọt góc rẽ trước nút đó. 1 / 4 / 3 tuyến THOÁT ảo trong phép 2. Kiểm lại mới báo “chan”.
020441 giây 47,375. Bom 11 tâm (460 / 20). Từ (485,8 / 39,2) ray rẽ qua x=483 rồi xuống y=60. Bị chặn ở x=485. Dư 0 vẫn có tuyến. Phát lại cũng có lối ảo bậc 1 lúc 47,391. ray_nao.py:142 chỉ loại dư <30 ms ở bậc 2. Lọc cả đoạn xuất phát trước khi xếp hàng. Tìm tiếp khi kiểm trượt.
62. ray.py:635,765–767, ray_nao.py:55–58,70–75,81,546–549 | NẶNG | Lõi dùng <25 trên cả hai trục. Cửa cấm từ 24,5 và lệch ngang <25,2. Cấm oan khi còn trong lõi hoặc chạy sát cạnh. Biên 0,5 không bao được sai số 3–4 px. Vệt còn chặn ở 24,999. Thử cả hai biên vị trí. Đừng loại hướng thoát duy nhất.
Dựng hành lang 76–82, bom 81 miễn, x=284,6 y=220, ô 82 cháy sau 120 ms. Còn trong lõi. Não chọn đứng, chồng 309. Bỏ riêng cấm thì đi trái, 0 px².
Phản chứng qua cả não, kiem_ray_nao.py:104–146. Mở 67, 76–82, 91–97, máy ở 194. Bom 81 tuổi 0,5 s, tầm 1. Thân (290 / 245,1) giữ trái. Tia 82 và 97 từ 0,10 tới 0,95 s. San1.chay 120 Hz, trễ 17 ms. Cấm oan lúc lệch ngang 25,1 khiến đảo phải, chồng 390. Đặt RAY_BO=loi25 thì trái, 170,9 px². Trễ 25 ms còn 181,4 và 56,2. Đây là lịch tia dựng. Chấm muộn 116 ms thì cả hai 0.
ray.py:878–883,1442–1447, ray_nao.py:394–405,634–642 | R25 cả hai kiểu giữ phím đều lên giữa làn trước. Giữ thoát chỉ gạt nối và chạm. Có 19 / 5 / 4 nhịp ghi nhận. X42 hết báo cụt tại 139,437. Chưa thấy cơ chế này chặn khiên hay Kim. #37 hết thật. Cảnh 192420 từ giây 50,5, ba nhịp từ 50,63 đã quay trái về 136. e98663b đi phải rồi hết lúc 50,758.
## 2. C và Python
63. ray.py:968–979,1178–1196,1823–1831, ray_loi.py:16–32, ray_nao.py:197 | VỪA | Tự dựng sân từ mẫu có miễn, dùng hướng của quyết định gần nhất, lịch tia thật 3,4 s sau mẫu, 320 px/s. Hai mạng độc lập. Khác 0/4.472 về trạng thái, điểm, giờ đến/rời, số nút và dư. CÓ 4.217, HẾT 255. Thử riêng từng mẫu lái có miễn bằng lịch của não khi phát lại. Khác 0/3.823, không lần nào C trả về Python. CÓ 3.547, HẾT 268, DỞ 8. Lặp lại lỗi xuyên lõi 1 / 2 / 3 lần. Chưa thấy thân xuyên lõi thật.
Cùng đích ghi, khởi động lại từng mẫu. Giảm ngân sách 12/16 xuống 4/10 làm đổi phím 43 / 26 / 20 lần. 020128 giây 42,376 đích 67, C trái, Python phải, trả ngân sách cũ lại trái. Phát lại 020128 tới giây 50 bằng đồng hồ giả. Khác 68/1.268 quyết định hướng từ giây 40,684. Cả ba trận thật ghi C. Thử tắt và giấu cc đều về Python 4/10, có lý do. Tách điểm theo lõi.
## 3. Ba trận
cham/do_ray.py:148–188,622–650, ray_nao.py:194–197 | Tự cộng cặp mẫu còn ≤14 thùng, thân tự do. Vạch có ô kề mở, dọc 14,5–20 px hoặc ngang 6,2–10,8 px. Cùng trục dịch ±40 ms, đứng tính cả hai. Đạt 71,88 / 61,28 / 70,95 %. Chung 261,714/381,020 s = 68,69 %.
Từ ray_bat, biên mỗi trục ≤1 px trong ±40 ms, mỗi khoảng tối đa 60 ms. Đứng 3,041 / 3,545 / 2,447 s = 2,126 / 3,446 / 1,811 %. Tổng 9,033/381,025 s. Cổng đứng chưa đạt.
64. ray_nao.py:201–204,210–224 | VỪA | 7 / 5 / 10 sự kiện ray_loi_bom, bộ đếm ghi 10 / 23 / 37 nhịp. Dòng 56 đánh dấu trước khi biết có hết lối. 216 / 120 / 124 nhịp “kẹt” không chứng minh 3,8 s. Có nhịp dài ngắn khác nhau, cuối trận chưa chốt bộ đếm. Ghi kết quả sau thử lại và thời gian từng nhịp.
Ghép chủ ray và không giữ mũi tên với các khoảng đứng thật được 4,940 s. Phát lại nhả vì kẹt 3,015 s, trùng đứng thật 2,322 s. Riêng 48,31 chỉ 1/71 nhịp phát lại mang nhãn kẹt. Không quy cả 3,8 s cho lỗi ray.
65. lai_ray.py:224–245, ray_nao.py:259–284 | NẶNG | Năm đợt nhả phím khi chủ ghi là ray. Ở bốn đợt trên vạch dọc, hai hàm đều ưu tiên trục đó. Một đầu vướng vật, đầu kia sát tia. Thử đoạn ngắn tới giao điểm rồi tuần ngang trước khi kết luận kẹt.
020128 giây 48,31 (0,726 s) nhặt ô 14, tường 28. Giây 139,78 (0,357 s) từ chờ 56 sang múa 86, cùng ô 43. Giây 87,64 (0,333 s) múa 168 rồi đổi đích, bom 140. Cả ba còn đường.
020722 giây 45,05 (0,757 s) vừa đặt ở 3, hàng dưới cháy. Đợi thoát có lý, đứng oan. Cả bốn ca đang trên vạch. Thử xuống 6,25 px rồi ngang 22 px và quay lại, lần lượt phải, trái, phải, phải. Đủ 56,5 px trên vạch mỗi ca theo hình học. Đỉnh 296 px² khi thử cả lệch ±4 px.
66. ray_nao.py:198–207, lai_ray.py:229–240 | NẶNG | 020441 giây 139,95 (1,325 s) log ghi bộ lái cũ. Tường 178, bom 164 và 192 nhốt thật. Đè phải ở x=580 tới 141,25. Xuống 40 px rồi lên 37 px được, chồng 0. Đổi phím khi sát biên, thử đi qua lại quanh 194 trước giờ nổ.
Giây 141,33 (0,958 s) ray kẹt thật khi 194 cháy. Phát lại 88/88 nhịp kẹt. Trước tia còn xuống 6 rồi lên 6 px được. Xuống 40 thì chồng 480. Phải tính đường về theo giờ tia. Không đợt đứng nào trong lô chạm ranh 25 ±0,2 px của bom miễn.
67. lai_ray.py:59–60,90–96,205, ray.py:1472–1479,1649–1654 | NẶNG | #52 hết hai ca kiểm. #54 CÒN ở cảnh gốc. Đếm ba lượt thân cùng trục đảo hai lần, mỗi lượt ≥2 px và ≤0,5 s, nghỉ ≤60 ms, cả ba trong khung 20 px. Gộp phần trùng.
Lắc 36 / 34 / 45 đợt, 9,13 / 6,04 / 6,46 s. Ghép phát lại thấy đợi tia 0,96 / 2,74 / 0,96 s, quanh đích 0,18 / 0,55 / 0,48 s. Còn lại không có nhãn đợi. Khi lắc, việc ghi nhiều nhất lần lượt farm 2,83 s, múa 2,55 s, chờ 2,24 s.
Đợi trong ±6 px quanh tâm dù tới vạch được trong 40 px và còn chạy dọc vạch 6 px, thử chồng <316 với sai lệch ±4 px trong 0,3 s. Ước tính từ nhãn đợi khi phát lại được 7 / 43 / 17 đợt, 0,258 / 1,552 / 0,358 s. Ví dụ 020441 giây 58,85. Tìm vạch cả khi đợi ngắn hoặc đợi tại nút.
212222 từ giây 59, đoạn 60,39–60,94 vẫn 67/67 nhịp giữa ô. y=460,43, x=416,5–424,55, đổi 21 lần. 45 nhịp ray_bit, chỉ 1 nhãn đợi. Từ giây 60, len_vach đổi 17 lần. Muốn đi phải, vệt 351 → 310 px² sau 26 ms làm chọn trái rồi lại phải. Theo tiếp vạch đã chọn nếu còn an toàn. Duyệt lại mỗi nhịp.
68. nao_pro.py:1112–1145, ray_nao.py:634–662, cham/bang_diem.py:72–87 | NẶNG về thước | Có 4 báo hết, đều ở trận thắng 020441. Đếm từ 5 ms trước mốc ghi tròn tới 1,2 s sau. Đỉnh hình/máy chủ theo tia sống, đơn vị px².
47,73 ô 27, bom 11 và 25, ray HẾT rồi múa dư 0,44 s, đỉnh 0/0. 99,60 ô 126 sát bom 112, dư 0,09 s rồi cứu, khiên hiện 99,656, đỉnh 42/42. Chỉ tái hiện 255 lúc 99,74 khi tính cả tia còn ≤0,25 s. Ngay cả 255 cũng dưới 256.
141,27 ô 179 kẹt, nhảy rồi chờ, đỉnh 42/42. 147,09 ô 85 ray DỞ rồi nhặt dư 1,02 s, đỉnh 9/47. Tách DỞ và HẾT. Dùng tia_song khi chấm.
Bảy đợt khác ≥256 không khiên trong pha đánh, cách >50 ms tính đợt mới. Giây 43,23 và 51,41 / 54,05 và 62,22 / 54,75 và 62,52 và 84,84. Đỉnh 306 / 288 / 306. Cả trận có 65 / 17 / 1 mẫu ≥316 ở hình hoặc máy chủ. Đều đã bấm khiên tay, hiện từ 52,859 / 99,656 / 171,799. Không thấy dính lọt.
## 4. Bàn va vật
69. do/va_vat.py:16–36, ray.py:633–637 | VỪA | Đặt đúng điểm dừng của bảng đo thì chặn 17/17. Dựng lại từ khoảng đầu bấm, giữ nguyên lệch ngang, chỉ 13/17 dừng đúng 25. Bước 1 px bỏ phần lẻ. 25,9 đứng ngay thay vì tiến 0,9. Cắt bước tại ranh.
Bàn còn coi 39,2 px là hết miễn vì đòi đè >1 px. Vệt ray đi 12 px, bàn 0. Đồng bộ mốc 40. Từ khoảng đầu, 6/6 ngoại lệ vẫn bị chặn, gồm 3 bom mới và 3 ca đúng ranh. Chưa đủ chứng cứ thêm luật tuổi bom.
001646 giữ 32 px từ mẫu gần 113,45 / 148,45 / 152,02 / 157,04 / 119,15. Bật luật đứng đúng y=315 / x=205 / y=235 / x=445 / x=445. Tắt luật đi thêm 32 px cả 5. Ca đầu miễn cả 106 và 121.
## 5. Ca kiểm
kiem_pro.py:3338–3341, kiem_ray_nao.py:566–595 | --ray đạt 64, sai 0. --ray --ban-tay đạt 344, sai 67 cả khi đặt và bỏ RAY_BAT=1. Bản 2b114d0 đạt 339, sai 68. Khớp cả 67 đầu tên ca sai cũ. Riêng kiem_canh.py:4 ca 232433 giây 165,13 qua 25 lượt, dính 2 → 0, hết đường 10 → 0.
70. kiem_ray_nao.py:466–501,556–583 | VỪA | X39 có sẵn, đạt 2/2 ở cả hai bản, bắt đúng 2/2 lỗi cửa trên e98663b. X42 bắt thật 060749 giây 139,437. RAY-52 sáu cảnh, lắc dài nhất 1,10 → 0,33 s, dính 0 cả hai. X37 đạt 2 mức dư, X38 đạt vòng quét 1.200 lượt. X40 thiếu ca 24,6. X41 giả lập giờ đợi. Thêm ca #61–62. RAY-09 dòng 275 cho đứng lúc đợi 60 ms dù lần chạy này nhả 0 nhịp.
do_dac/thu_nua_o/di_ray/kiem_api.py:403–471 | 2b114d0 → 1b89389. R22 bản cũ thiếu tai_cho. Chỉ thêm mặc định lúc đọc kết quả thì sai cả 2 trục, mép 16 → 0. R22b thiếu ve_kip. R22c cảnh 675 bắt thật. R23 sai 232 → 0/675. R23b x=250 → 285. R23c đứng 100 → 0 %.
R24 tự xin tuyến 0 → 1 trong 14 nhịp. R24b trung vị giữa ô 100 → 0 %. R25 phải → lên cả hai, bản mới KHÔNG TỚI vẫn đạt. Nên thử tới lúc tia nổ. Trễ 0–4 khung, đỉnh 236 px². Quét 450 biến thể R25 ở x=494 và 498, y=24, 28, 31. Chấm sau lịch 116 ms như kiem_ray.py:14 thì ≥316 giảm 26 → 0. Biên 56 ms giảm 53 → 8. Bỏ biên giảm 187 → 54. Không thêm ca vượt ngưỡng.
Cây thiếu kiem_ray.py mà kiem_api.py:8 cần. Lấy đúng tệp đó từ 1f123b9. API 59 đạt, 1 sai R16 lâu nhất 0,17 s. kiem_ray 28 đạt, 2 sai 2b và 2c lần lượt 3 và 8/40 hạt, đỉnh 211 px².
## 6. Lỗi khác và ưu tiên
71. ray_nao.py:660, nao/doc.py:91–94 | NẶNG về phát lại | 020722 giây 132,58 và 132,59 ghi phim dạng số. Bộ đọc lấy phần tử của số nên văng. Đổi tên trường, đọc sự kiện trước phím. Đã chạy hết bằng bản chép đổi đúng 2 khóa.
72. ray_nao.py:638–642, ray.py:419–422,970,1443,1788–1790 | VỪA | Nợ cũ #11 còn. Sân gấp hạ bậc xuống ≤1, nên nhánh gọi khiên ở bậc 2 không bảo vệ được. Phát lại 435/435 lượt NoiRay.phim trả bậc 2 có du=None. Tính dư thật trên đúng sân trước khi so 30 ms.
73. ray_nao.py:441–447 | GỢI Ý | Chỉ xét 4 đích gần và phải bớt >0,3 s. Với 47 lần it_doi khi phát lại, thử hết đích đủ điều kiện trong 6 bước. Không thấy đích nào giảm thêm >0,1 s chờ. Ghi đúng phạm vi tìm.
## GẠT RA NGOÀI
Không chấm nối trên ray, món mới hoặc hiệu quả hạ máy vì ngoài cổng lô 28.
Không xác định được chủ thật từng nhịp. #36 còn. Dựng chạm ô 80 cùng chọn lên, ray_nao.py:198 ghi ray và giữ tuyến. Đồng hồ giả cho phím khác, thời gian theo nguyên nhân chỉ ước tính.
Không chạy game theo luật soi. Đường thay thế ở mục 3 dùng sân ghi sẵn, 320 px/s, không trễ. Chưa chứng minh bấm được đúng từng phần px hoặc máy sẽ giữ nguyên hành động.
Không suy luật miễn riêng từ 6 ngoại lệ. Mẫu ít và điểm đầu làm tròn.
Chưa kết luận riêng từng ca trong 67 ca sai cũ. Nhiều ca đòi cách lái nửa ô trước khi có ray.
## KẾT LUẬN
(B) Giữ 1b89389, phải sửa trước khi dạy nối. Ưu tiên #62, #61, #60 để giữ lối sống. Sửa #65–67 để hết đứng và lắc. Sửa thước và phát lại #68, #71. Thêm ca #70 rồi đo lại ba trận. Đạt tỷ lệ đường và dính 0, chưa đạt yêu cầu không đứng yên.
Sau đó xử lý #69, #11, #53, #64, #36, #63, #73. Với #53 giữ phép thử bịt ở ray_nao.py:531–549. Cảnh 212222 từ giây 49 còn 4 nhịp ray_bit gần 49,83 nhưng đã hết dính giây 50,034. Ghi nơi chốt phím cho #36.
## Phán quyết Claude chính (24/12/2026 ~03:15)

Bản được soi: `1b89389` (đã đánh lô 28). Người dùng chốt sau lô 28 DỪNG đánh, chờ họ xem: các lỗi ĐÚNG dưới đây chỉ được CHUẨN BỊ bản sửa trên nhánh riêng ("SAU LO 28, CHUA GHEP"), không ghép vào bản lô 28, không đánh trận, tới khi người dùng duyệt. Người sửa vẫn là hai agent đang viết các hàm đó (lệch quy trình "sửa = phiên Codex khác", đã ghi từ vòng 1).

- 60. ĐÚNG. Đã mở `ray.py:1680–1687`: khoá nhớ `lui_cu` chỉ gồm (p.x, p.y, trục) + 30 ms, không gồm lịch tia / hướng / giờ rời. Số của Codex: 2 / 695 lượt dùng lại cho kết quả khác tính mới (020128 giây 111,568). Giao người sửa ray.
- 61. CHƯA TỰ KIỂM, nhận theo ca dựng của Codex (020441 giây 47,375: tuyến thoát rẽ qua x = 483 trong lõi bom 11, kiểm lại mới báo "chan"; 1 / 4 / 3 tuyến ảo). Giao người sửa ray dựng lại; đúng thì lọc cả đoạn xuất phát.
- 62. ĐÚNG. Đã mở `ray_nao.py:68–77` (`_de_bom`): trong lõi tính tới 24,5 (thật 25); lệch ngang < 25,2 và cách 24,5…99 px là cấm, tức cấm cả lúc còn cách vạch lõi 15 px (người sửa ray cũng báo: 3 nhịp "báo động giả" còn cách 9–12 px). Ca phản chứng của Codex: cấm oan → đứng, chồng 309 px². Giao người dựng: dùng `m.dam_loi(x, y, h)` của ray, thử cả hai biên vị trí, không loại hướng thoát duy nhất.
- 63. ĐÚNG (lõi C = Python: khác 0 / 4.472 và 0 / 3.823; về Python thì ngân sách 4/10 làm đổi phím). Ba trận lô 28 đều lõi C. Ghi nợ: ghi lõi vào bảng điểm.
- 64. ĐÚNG. Số "ray báo kẹt 3,8 s" của bản mổ không chứng minh được hết là lỗi ray (ghép lại: nhả phím lúc chủ là ray trùng đứng thật 4,94 s; phát lại gắn nhãn kẹt 3,0 s, trùng đứng thật 2,3 s). Slide chỉ nói "phần lớn nhất là lúc ray lái mà nhả phím", không quy hết cho một lỗi.
- 65. ĐÚNG về hiện tượng (bốn đợt đứng trên vạch dọc). Hai cách hết đứng: người sửa ray (băng qua giữa ô, đi qua lại theo lối giữa hàng: `KET_QUA_LAN`, đang TẮT) và Codex (xuống 6 px rồi đi ngang trên vạch dưới, đỉnh chồng 296 px² khi lệch ±4 px: dưới ngưỡng dính 316 nhưng trên mức an toàn 256 của ray). Đụng điều đã chốt ("không vào giữa ô" / an toàn trước) → HỎI NGƯỜI DÙNG (slide câu 3), không tự chọn.
- 66. ĐÚNG. Ngõ cụt 020441 giây 139,95: bộ lái cũ đè phím vào mép sân 1,3 s. Giao người dựng chuẩn bị (ray nhận lái ca này: người sửa ray thử 333 / 376 lần hỏi có phím, không dính).
- 67. ĐÚNG, và là điều phải báo người dùng: LẮC tại chỗ 9,13 / 6,04 / 6,46 s (36 / 34 / 45 đợt) trong ba trận, lớn hơn đứng yên (3,0 / 3,5 / 2,4 s). #52 hết ở hai ca kiểm; #54 còn ở cảnh gốc (212222 giây 60,39–60,94). Người dùng: "lắc cũng giống đứng yên". Claude chính đo lại bằng thước riêng cho cả lô 26, 27 để so rồi đưa lên slide. Giao người sửa ray chuẩn bị.
- 68. ĐÚNG. Bốn lần "hết đường" đỉnh chồng 0 / 42 / 42 / 9–47 px²: "suýt dính" ở 99,6 là dư 0,09 s rồi bật khiên, không phải chồng 255. Và: có 65 / 17 / 1 mẫu thân chồng tia ≥ 316 px² lúc đang có KHIÊN TAY (bật ở 52,86 / 99,66 / 171,80): "dính 0" của bảng điểm đúng theo định nghĩa (mất khiên tự động / bị nhốt), nhưng slide phải nói rõ có những lần nhờ Khiên. Nợ thước: tách DỞ và HẾT, dùng tia sống khi chấm.
- 69. ĐÚNG, mức VỪA (bàn `va_vat.py` bước 1 px bỏ phần lẻ: 13 / 17 dừng đúng 25; mốc hết miễn 39,2 so với 40). Giao người dựng.
- 70. ĐÚNG (thêm ca cho #61, #62; X40 thiếu ca 24,6; RAY-09 cho đứng 60 ms). Giao cùng các sửa.
- 71. ĐÚNG (khoá `phim` trùng tên ở `ray_nao.py:660`). Giao người dựng đổi tên trường.
- 72. ĐÚNG (#11 còn: nhánh gọi khiên bậc 2 không bao giờ chạy). Ghi nợ, sau các mục trên.
- 73. GỢI Ý: liệt kê.
- Gạt ra ngoài: nối, món, hạ máy: giữ ngoài (ngoài cổng lô 28; giá nếu sai: không có, sẽ soi khi làm bước nối). Chủ thật từng nhịp (#36): giữ ngoài tới khi sửa log (giá: bảng "ai lái" lệch vài %). Đường thay thế ở mục 3 chưa chứng minh bấm được: nhận, vì vậy #65 hỏi người dùng. 67 ca bàn tay sai cũ: giữ ngoài (ca nền đòi cách lái trước ray).
- Kết luận Codex (B): NHẬN. Bản `1b89389` đạt % trên đường và dính 0; CHƯA đạt "không đứng yên" (đứng 2,4 % + lắc); còn 3 lỗi an toàn (#60, #61, #62) chưa gây dính trong lô nhưng phải sửa trước khi làm tiếp.

## Bổ sung #62 ca thứ hai

1. Script gốc và lệnh chạy trên bản xuất `1b89389`. #62 dùng vòng `edge True 245.1 0.017` trong `$T/v3strong2.py`, không gọi hàm `go`. Script gốc tự đổi `ray_nao.BO` trong cùng tiến trình. Hai lệnh cuối dùng script đo riêng, mỗi lần một tiến trình.

```sh
export T=/private/tmp/soi28v3.F8586Y U=/private/tmp/hlm36_bs62.VWCz1i
export B="$HOME/BomberTool/Bot_auto" PY="$HOME/SacNuocAutoClick/.venv/bin/python"
export R="$B/do_dac/ban_ghi" VA_VAT=1 RAY_BAT=1
unset RAY_BO RAY_LOI_C VA_LOI RAY_VIEC RAY_CUA RAY_MON RAY_XA RAY_NOI
cd "$T/Bot_auto/nao_pro" || exit
# #61, 020441 giây 47,375. Đã có dữ liệu tạm z020128, z020441, z020722.
test -f "$T/z020441" || ../do_dac/nang.sh "$PY" -I -B -u "$T/v3data.py" >/dev/null
../do_dac/nang.sh "$PY" -I -B -u "$T/v3compare.py" | grep '^020441 '
# #62, ca thứ hai
../do_dac/nang.sh "$PY" -I -B -u "$T/v3strong2.py" | grep -F 'edge True 245.1 0.017 '
../do_dac/nang.sh "$PY" -I -B -u "$U/hlm36_bs62.py"
RAY_BO=loi25 ../do_dac/nang.sh "$PY" -I -B -u "$U/hlm36_bs62.py"
```

2. Cấu hình #62. Sân 15 × 13, ô = 15 × hàng + cột, đếm từ 0. Mở 67, 76–82, 91–97 và 194. Còn lại 179 tường cứng, 0 thùng. Một máy đứng ở 194 (580 / 500), tốc 6.
Thân (290 / 245,1), tốc 10, đi 333,8 px/s, sức 8, còn 0 bóng, giữ trái (1). Dựng đúng `s=ka.San1(290.,245.1,{82:[(.1,.95)],97:[(.1,.95)]},H=H,bong=[(6,5,.5,1)],viec=ka.HET_VIEC,cua=True)`. Ray bật cho `cho,mua,don,nhat,farm`. Không truyền `mon` hay `noi`.
`ban_tay` chạy sẵn 5 mẫu giữ `None` ở 100 / 102,69 / 102,70 / 103,19 / 103,20 s. Mốc t₀ = 103,20 s. Chỉ một bom, ID 1, ô 81 (260 / 220), đứng yên, tầm 1, đang miễn. Chủ `khong_ro`, `minh_dung=0`. Đặt ở t₀ − 0,50 s (vắng 102,69, hiện 102,70). Không ấn định giờ nổ. Bàn dự báo 105,56–105,83 s. Bom còn suốt phép đo.
Tia dựng riêng ở cả 82 và 97 từ t₀ + 0,10 đến t₀ + 0,95 s. Gọi ngay `s.chay(.4,1,.017,1/120)`, không thêm `buoc`. Chạy 48 nhịp ở 120 Hz, trễ đổi phím 17 ms. Mỗi nhịp đi 4 bước nhỏ rồi mới hỏi não.
Nhịp 1 (+8,333 ms), thân đã tới (287,218333 / 245,1). `_de_bom` tính a = 260 − x = −27,218333 và b = 220 − y = −25,1. `ray_nao.py:55` cấm trái, não đảo phải. Nhịp 5, 6, 7 lại cấm trái với a lần lượt −25,8275 / −28,609167 / −31,390833, b vẫn −25,1. Riêng nhịp 5 trúng cả cửa dòng 546. Nhịp 2–4 và 14–24 trả tập cấm lên nhưng phím xét không trùng.

3. Đo lại bằng `max(z[5] for z in Z)` trên lịch tia dựng, không cộng 116 ms. Có cấm, phím đầu phải (0), đỉnh **390,0 px²**. Với `RAY_BO=loi25`, phím đầu trái (1), đỉnh **170,9 px²**. Cả hai đạt đỉnh lần đầu ở nhịp 12 (+100 ms). Script gốc và hai tiến trình riêng cho cùng số.
<!-- DU -->
