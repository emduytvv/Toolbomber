# HLM36 · Soi 3B vòng cuối · ec89586 → e6ca429 · 21/12/2026
|Mỗi lô 3 trận · cham/bang_diem.py|17d|18|19|
|---|---:|---:|---:|
|Dính / bí / thắng / máy chết / nhốt do mình / bào do mình|0/2/0/5/22/9|0/0/0/4/15/7|0/3/0/4/19/6|
|Gốc nối · cuối ≤350 ms · chạm chết/nhắm|49/231 · 30/56 · 5/12|50/236 · 16/47 · 4/12|75/244 · 30/58 · 4/14|
|Dùng/trúng/gặp khiên/hụt · Đinh · tiêu · điều khiển|9/8/0/1 · 4/0/1/3 · 9/2/5/2|9/3/0/6 · 1/0/1/0 · 9/2/0/7|9/7/0/2 · 1/1/0/0 · 9/3/6/0|
|**Bước 3 · đo lại riêng 18–19**|**Trạng thái**|**18**|**19**|
|1. P Đinh/tiêu đạt khi dùng · kíp đặt P ghi tròn ≥0,70|Một phần|10/10 · 3/9|10/10 · 6/9|
|2. Máy đang chạy đổi hướng trước nổ · 3. Kíp đoán đúng ô sau 200 ms từ hộp hiện|Một phần|12/13 · 2/9|8/8 · 4/9|
|4. Trúng máy có P cách bom ≤160 / >160 px · 5. Máy yên 250 ms|4 một phần, 5 chưa săn|4/18 · 3/16 · 1/3|9/25 · 6/11 · 5/10|
|6. Nổ ≥2 tâm, cố ý kéo · 7. Trung vị hộp→nổ · 8. Xen bom ngoài farm|6 tắt, 7 đạt, 8 một phần|12/19, 0 · 308 ms · 10/16|16/19, 0 · 258 ms · 9/16|
## 1. Bỏ giữ và lọc chủ bom · mã não trong nao_pro/
**1 · lap_don.py:59–63,125–136,191–197 và mon_danh.py:503–515 | ĐẠT việc #7 vòng 2.** 9/9 giữ 0 ms, 0 `pro_cum_giu`, 9/9 tâm mình đã sang ô khác khi kích. Trung vị 159 ms, lâu nhất 182 ms (lô 18 là 681 ms). 5 cú theo luật cụm đếm 8 bom mình, 0 địch. Cả 5 vẫn lây bom địch, trúng 1/5. Ba cú lẻ trúng 2/3.
Giây kích / ms đặt→kích, vẫn qua cửa an toàn và sàn 120 ms. C là đặt theo luật cụm, kèm ô bom được đếm. 191851 · 13,77/132 nhánh cũ có cụm · 37,07/164 C142 · 51,00/182 lẻ. 192205 · 7,08/159 C11 · 13,70/133 C102+133 · 34,94/178 C41+70+86. 192520 · 31,14/133 lẻ · 51,06/172 lẻ · 61,99/159 C140.
**2 · kiem_pro.py:1165–1170,1552–1590 | GỢI Ý.** Nhóm `kiem_cum` đạt 37/37. Bỏ ghim trong bộ nhớ còn 32/37, đúng 5 ca đòi giữ hoặc dùng cụm cũ. Cả 5 ca mới vẫn đạt khi lấy mặc định thật. Ghim cả hàm vượt yêu cầu chỉ thêm ca, chưa thấy che lỗi mới. Nên ghim riêng 5 ca cũ, thêm ca dùng cửa thật vì hàm dựng đang giả lập cửa.
## 2. Ba lần hết đường · dựng lại từng mẫu, bỏ riêng từng bom trong bộ nhớ
**3 · nao_pro.py:1224–1229,1259–1265 và vong_noi.py:152–157 | VỪA.** 191851 124,12 rút rồi 124,45 nối 73 vào 43, dư 225 ms. N01 ở ô 134 cách 183 px ngoài tầm thử 170. 124,88 bom #234 ở 134 phủ 89 và 104. Bỏ #234 thì 0→188 đích sạch. Đợt 125,00 không quét 89, chồng 0. 125,06 ra 104.
192520 48,73 nối 129 vào 126, bỏ quả 128 vì cửa bác. N02 ô 110 cách 195 px. 49,15 bom #113 ở 110 phủ 113, bỏ nó 0→187 đích sạch. Đứng qua đợt 49,21, chồng tối đa 128/316 px². 49,23 tìm lại được đường qua 114. Cả hai còn chỗ chờ thật, bom máy sau gần 3 s mới nổ. Máy phủ từ xa, không đứng trên ba ô đầu. Chưa thấy lỗi cắt 3 ô hay quên lối rút. Thử cả tia quét chỗ trú, tách bí ngay với thiếu đích sạch dài hạn (nao/viec.py:189–193, nao/duong.py:141–154).
**4 · nao_pro.py:789,819–823,869–880,1185–1198 | VỪA, ưu tiên an toàn.** 192205 153,16 đang nối 104 lại thả thêm ở 102 sát 101. Cửa có lối 117→116→115 nhưng bot vẫn đuổi 104, đảo hướng ở 103. Không có bom máy mới. Lối gấp qua 118 còn dư 86→12 ms lúc 153,23→153,34, hết lúc 153,37.
Bỏ #275 ở 102 của mình có 188 đích sạch, bỏ #274 ở 162 vẫn 0. Khiên bấm 153,41, có hiệu lực 153,48, che 480 px² ở 117 lúc 153,84. 118 tới 155,57 mới cháy. Sau đòn chen phải xét lại vòng và giữ lối ra dù `_rut_chac` không thấy máy gần. Cả ba không có kíp chờ, chưa thấy sửa 2 gây trực tiếp.
**Câu 3. Khiên · #5 · cham/bang_diem.py:524–538 và mon_danh.py:107–120,540–547 | GỢI Ý.** Mốc 0 là mẫu hộp hiện. 191851 13,77 N03 0 ms, 37,07 N03 +94. 192205 7,08 N04 +101, 13,70 N04 0 và N01 −143, 34,94 N01 +31. 192520 31,14 N01 +198. 191851 51,00 và 192520 51,06 / 61,99 trúng, không gặp khiên.
Sáu lượt mục tiêu chính chưa có khiên hay bất tử lúc đặt. Hai lần bật cùng mẫu hộp, bốn lần bật sau. Riêng N01 phụ ở 13,70 đã bất tử từ −194 ms, lúc đặt còn khiên 2,90 s, bất tử quan sát còn 0,88 s. P đã loại N01, vẫn nhắm N04 0,92. Kích dưới ngưỡng trúng 3/7, đạt trúng 0/2. Chưa thấy bỏ sót cờ. Đo nguy cơ bật khiên trước khi đặt, giữ kích ngay.
**Câu 4. Đinh · #6 · mon_danh.py:346,376,908–916 và tinh_trung.py:110–130 | VỪA.** 191851 32,02 N04 ô 26 chồng 480 px², bật bất tử cùng mẫu nổ 32,083, hết 33,601. 192205 29,10 N01/N04 từ 72 sang 73 rồi rẽ lên, chồng tối đa 208/132 dưới 316. P đặt→Space lần lượt 0,92→0,92 và 0,78→0,99.
Cả ba lô có P đặt trung bình 0,921, trúng 18/27, Brier 0,277. Theo P đặt đã làm tròn, dưới 0,90 trúng 5/8, 0,90–<0,95 chỉ 2/6, ≥0,95 được 11/13. P Space trung bình 0,901, Brier 0,266. Sai nhất ở P Space 0,92, chỉ trúng 3/9. Tách hai mốc và cờ miễn khi hiệu chỉnh, chưa nâng ngưỡng.
## 5. Bom mình 0 gục/19 nhốt · nao_pro.py:378–396,693–720,748–757
**7 · VỪA.** 191851 có 5, 192205 có 6, 192520 có 8. Không thấy nhắm 16 lần, cả 16 xa hơn 100 px. 14/19 thoát có bất tử, 5 không bất tử có bạn cách 11–33 px. Bốn gục thuộc nguồn mồi 1, chung 1, máy 2.
|Lý do chính, không cộng trùng|Số|Bằng chứng|
|---|---:|---|
|Xa, không nhắm, nghi tự thoát|13|107–490 px. Sáu ca tia phủ thân máy ≥316 px² suốt lúc nhốt và mình không khiên. 192205 108,38 cách 107 px nhưng tới tâm sạch cần 3,94 s, máy thoát 0,48 s.|
|Không nhắm, nghi bạn cứu|3|191851 63,07 N02 · 192205 64,26 N01 · 192520 63,58 N02. Đường đến tâm 4,31/4,12/1,19 s, chỉ có 0,99/0,71/0,51 s.|
|Nhắm, tia chắn, nghi tự thoát|1|192520 51,22 N04 cách 17 px, chồng ≥410, thoát 32 ms. Điểm chạm an toàn tính cả trễ cần 90 ms.|
|Nhắm rồi bỏ ngang|1|192520 77,23 N04 cách 307 px. 77,69 chuyển múa, nghi bạn cứu sau 0,83 s. Đường tâm cần 1,61 s.|
|Lao muộn|1|191851 98,41 N04 cách 238 px. 98,71 múa, 99,15 mới thấy lệnh lao. 99,65 còn lệch 20 px, ngoài tầm dọc 12. Thoát 99,67.|
**Một thay đổi** · nao_pro.py:409–422. Với máy đã tự thoát 3 lần, chọn chỗ rút ngay trước nổ theo thời gian tới điểm chạm an toàn so với bạn cứu. Ba ca đáng thử 98,41/64,26/77,23. Sát nhất là 98,41. Chỉ giữ đích sau nhốt không bù được đường xa.
## GẠT RA NGOÀI
- Không thấy phím máy. Kim, bạn cứu và thứ tự bật khiên cùng mẫu chỉ suy từ cờ và khoảng cách. Quyết định ghi thưa, chưa biết chính xác lúc bắt đầu lao.
- Phát lại giữ bàn, không suy được số mạng chắc lấy lại. Dựng lại đặt→kích lệch 0–27 ms. Ba trận/lô, p95 63–67→41–47 ms, bỏ vòng do dữ liệu cũ 30→0, không tách riêng tác động lên nối.
- Số bước 3 là đối chiếu, không chấm đạt cả bước. Đổi hướng gồm dừng, chưa chứng minh né. Lô 17d dùng bảng nền đã có và tính lại 9 Đinh. Dừng đo thêm 8 dòng cho 17d khi khóa báo đang đấu.
## KẾT LUẬN · (A) Giữ e6ca429 làm nền quay lại bước 2. Không có lỗi mới chặn. Kiểm đường rút sau đòn chen ở 192205 trước khi nới cửa.
<!-- DU -->

## Phán quyết Claude chính (21/12 ~20:00) · CHỐT giữ `e6ca429`, khép gói 3B
1. NHẬN: 9/9 cú giữ 0 ms, cụm không đếm bom địch (đối chiếu `dat_kich` trong bản ghi: khớp).
2. NHẬN (gợi ý): ghim cấu hình cũ riêng từng ca thay vì cả hàm. Làm khi sửa `kiem_pro.py` lần tới.
3. ĐÚNG, để bước 2 / 4: máy phủ từ xa ngoài 170 px. Không dính, còn chỗ chờ thật.
4. ĐÚNG, ưu tiên khi quay lại bước 2: 192205 giây 153, đang nối 104 lại thả chen ở 102, mất lối của chính mình, phải bật khiên cứu. Bước 2 đụng đúng chỗ này (thả lệch, nối sát) nên phải sửa trước khi nới cửa nối.
5. GỢI Ý: máy bật khiên lúc hộp hiện hoặc sau 31–198 ms, lúc đặt chưa có dấu báo trước. Không giao.
6. ĐÚNG, để sau: P Đinh nhóm 0,90–0,95 chỉ trúng 2/6. Cần thêm mẫu.
7. ĐÚNG, để bước 4: 0/19 lần nhốt do bom mình thành gục, 16/19 xa hơn 100 px. Đề xuất: máy đã tự thoát 3 lần thì chọn chỗ rút trước nổ theo thời gian tới điểm chạm. Đã hỏi, người dùng ~20:05: KHÔNG làm, máy chỉ để train.
Gạt ra ngoài: giữ ngoài cả 3 dòng.

