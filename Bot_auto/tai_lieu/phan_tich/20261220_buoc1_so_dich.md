# Soi độc lập bước 1 · Sổ địch · 20/12/2026
**KHÔNG ĐẠT.** Giữ làm công cụ phân tích ngoại tuyến. Chưa dùng cờ hết đồ để lao chạm, chưa thay 0,15 s. Bàn giả cho thấy sổ có thể báo hết Kim dù pet vừa cứu thay Kim.
Đối chiếu `de_bai_buoc1.md:14–33,36–52`, `ke_hoach_pro_v2.md:20–29`, `thao_luan_slide_20261220.md:55–66`. Dưới đây S = `mon/so_dich.py`, K = `mon/kiem_so_dich.py`, J = `mon/thong_so_so_dich.json`, B = `tai_lieu/ban_giao/so_dich.md`. Giây theo `gio`, ô từ 0. Mốc sáu chữ số là phần giờ của tên bản ghi.
Trong `Bot_auto`, `git status` trước khi soi (loại thư mục cấm) cho thấy 8 file sổ chưa theo dõi, đúng danh sách. `git diff HEAD` còn có `CHOT.md`, `TIEN_DO.md`, `tai_lieu/ban_giao/hlm36.md` khác HEAD. Không có thay đổi mã nguồn cũ trong phạm vi này, không thấy nơi gọi ngoài S/K. Không thể quy tác giả ba sửa đổi tài liệu từ Git hiện tại.

## Tám yêu cầu
|Mục|Đánh giá|
|---|---|
|1. Pet|Một phần. Nhận Thủy Long nếu truyền Pet051, đếm số lần cứu và lượt còn. Không nạp từ bản ghi (S:165–170,715–741).|
|2. Đồ cứu|Có bốn bộ đếm và cờ. Chưa an toàn khi mất dấu, xem P0.|
|3. Đánh, chạy|Có Lò xo, Đinh, Bẫy, Bóng điều khiển. Phi tiêu chỉ nghi, không trừ mức trên (S:325–334,551,609–630,704–713,759).|
|4. Chỉ số|Có tốc, tầm, thú, đỉnh bom. `xem` ưu tiên chỉ số sức chứa, che đỉnh quan sát khi +0xac dương. Xuất riêng hai số (S:535–536,776–779).|
|5. Đồng hồ|Có cả mình. Khiên dùng ms. Bất tử, Sâm, Superman dùng thời lượng giả định, phụ thuộc thấy lúc bật (S:222–244,339–343,784–787).|
|6. Hồ sơ|Có theo tên, hướng rẽ, bị ép, khiên, Kim. Thiếu kích thích tia mới và phân tách nguồn. Chưa dùng để đánh.|
|7. Độ chắc|Thiếu cho đồng hồ. Gắn cố định `doc_thang` cho cả số Lò xo suy từ giây bay và chủ Bóng điều khiển đoán. `con` lấy trần trừ hao nên không bảo đảm “ít nhất” như B:21 (S:26–27,756–758).|
|8. JSON|Có chế độ, trần, nhiều ngưỡng. Còn gán cứng ngắt mẫu 0,1 s, khiên 150 ms, ghép đội 0,12 s, trọng số chủ bom (S:189,464,473,518–528).|

Ngoài đề có bàn giả, đối chiếu hai log, đo tốc, cờ `het_sach` và đếm lớp đỡ. Việc thay trần chấm Kim cần duyệt riêng.

## Số chạy lại và tính độc lập
Chạy K mặc định với `--bang` qua `do_dac/nang.sh`, Python `-B`, không lưu. Bốn trận chính theo thứ tự 20261219_232433, 232748, 20261220_060434, 060749. Lô 6 chỉ có 091251. Chưa đủ 6 trận yêu cầu. Sandbox từ chối `nice 19`, vẫn chạy tuần tự qua `nang.sh`.
|Phép kiểm|Tái hiện|Giá trị chứng minh|
|---|---|---|
|Khiên máy|9 + 8 + 7 + 8 = 32/32, nhầm 0, lệch tối đa 0,012 s|Đạt về bắt cờ. Cùng +0xa7, +0xdc, giờ chuẩn suy từ 2967/4967 ms. Không chứng minh tự động hay giờ bấm thật (K:74–77,149–160, S:457–465, `do_dac/doc_game.py:42–48`).|
|Mốc cũ|18/18, chỉ 2 mốc khiên. 060434 Zom 102,602 và Go Ril 102,636 lệch 10 và 7 ms|Khớp `20261220_pro_lo5.md:57`. Lô 4 khớp 21 bất tử + 2 bạn cứu + 6 chết (`20261219_pro_lo4.md:65`). Hai mục `pro_cham` đều 28/28 nhưng não cũng đọc cùng cờ (`nao_pro/nao_pro.py:265–268,635`).|
|Nhốt máy|17 + 17 + 15 + 16 = 65. Đọc riêng được 48 nhả có bất tử, 4 nhả không bất tử, 13 chết|Khớp 65/65 nhãn theo quy ước. Bất tử ⇒ Kim ở cả hai bên (K:78–90,169–176, S:439–446). K gán mọi ca sống không bất tử cho bạn cứu. Chưa biết có thực sự mất Kim.|
|Hết Kim|Số nhốt khớp bộ đếm game 16/16. Trần gốc chỉ đạt 14/16. Cờ cuối 16/16, bật cùng nhịp 14/14|Vòng tròn. K:178–188 lấy đã dùng, nhặt, nghi và trần từ sổ. Chỉ so giờ nếu đã đếm đủ trần cuối. Không phát hiện cờ bật sớm rồi tắt.|
|HLM36 (xHyo)|16/16 ô. Kim 0, Khiên 5, đội 4, Lò xo 1. Chỉ 8 ô có dùng. 10 món khác 40/40|Túi độc lập, đọc cách khoảng 0,3 s (`ghi.py:77–84`). K:59–68,206–214 chấm tổng giảm, chỉ in số bấm. Bốn món này cũng khớp tổng bấm từng trận. Đổi ô có thể che một lần dùng thật.|
|Tốc|278.140/278.140|S:260–261 chép `n["toc"]`, K:125 so lại chính nó. Đạt truyền số. K:129–132 đo dịch chuyển mới là kiểm ngoài.|
|Tầm sai ≤1|564/564, đúng hẳn 560, loại 4 chưa chắc chủ. Che `pw` được 558/558, đúng hẳn 541, loại 10|K:225–240 dùng 562 và 556 giá trị `pw` tương ứng. Mỗi bên còn 2 lấy `tam_that` từ S. Có Radar, `pw` có thể tham gia chọn chủ trước khi chốt ước lượng (S:523–543).|
|Pet|Không đạt nhận loại. Bốn trận HLM36 không bị nhốt|121015 27,892–27,993 có bấm Kim nhưng túi không giảm, có Pet_EffectSave. Sổ đếm đúng 1 pet, 0 Kim. Chưa suy được loại từ hiệu ứng.|
|Hồ sơ|16/16 phần mẫu lưu khớp phát lại. Zom, Go Ril, Kong Kong, Ghost lần lượt 58, 65, 64, 95 mẫu|Trung vị đổi hướng 0,133 / 0,148 / 0,134 / 0,152 s. Ra khỏi chữ thập bom mình 0,185 / 0,223 / 0,233 / 0,225 s. Đạt xuất phân bố.|
|Thời gian|Trung bình cao nhất 13,6 / 14,4 µs, p99 75,4 / 72,8 µs cho phát lại / tạo đối tượng mới|Đạt ngưỡng 200 / 1.000 µs. Đỉnh 6,72 ms. K:119–122,246–249 chỉ đo `nhip`, không gồm dựng mẫu hay xuất sổ.|
|Trung thực|B:43–49,71,83–91 có nêu giới hạn|Chưa đủ. B:67 gọi chung là độc lập. K:369–380 tự đổi chuẩn, không đòi đủ trận. K:397–404 dùng `--chi` với tên mặc định sẽ bỏ chính trận đó, không chạy vẫn có thể trả 0.|

## Kiểm chéo trên bản ghi
- Mã 41 rất có cơ sở là Kim. 232433 ô (10,3) mất 10,892, túi mình 1→2 lúc 10,909. 232748 ô (5,11) mất 2,009, túi tăng 2,283.
- **232433** ô (11,12) mất 10,934. Zom cách tâm 20,6 px theo trục xa hơn, người kế 200 px. Nhả có bất tử 10,800 / 19,017 / 46,368 / 147,868. Nhặt sau lần một.
- **232748** ô (11,10) mất 18,534. Zom 18,0 px, người kế 119,1 px. Nhả có bất tử 28,675 / 36,852 / 48,093 / 72,729. Chết 142,792.
- Cả hai ô không có tia trong ±0,36 s. Quả #32 ở (11,6) nổ 18,275 chỉ tầm 2. Khả năng nhặt cao. Phát lại riêng S trên 42 bản HLM36 khác cho thêm 9/9 ca thứ tư sau dấu nhặt. **3 + nhặt** hợp làm trần tạm, chưa biết tồn đầu, chưa chứng minh mọi ca bất tử là Kim. Giữ nguyên tiêu chí gốc khi chấm.
- Bốn ca bạn cứu đều có đồng đội cách 8–24,6 px theo trục xa hơn. 232433 Ghost 64,376 và Zom 160,417. 060434 Ghost 45,802 và Zom 116,853. Mã 42 sát Ghost 232433 lúc 22,968 vẫn chỉ là nghi.
- **091251** Kim túi 1→2 lúc 11,908, không tăng khi món 41 mất 18,950. Tám lần bấm, hai lần thoát 46,300 / 50,209, túi về 0. Sổ vẫn cho tối đa 1 lúc 50,334. J:51, S:697–701 chỉ đánh dấu lần nhặt thứ hai là nghi. Chưa chứng minh người cầm tối đa 2.
- **Tốc** đo riêng đoạn thẳng qua gói cách 25–45 ms, cửa sổ 4 s mỗi phía, bỏ sát mốc 0,15 s. 060434 Zom gần Giày 19,577, trung vị 200→230,3 px/s (18/22 mẫu), ô vẫn 6. Lần hai 28,410 lên 263,6 và ô 8. 232433 Kong Kong 16,643 cũng 202,9→229,9. Đủ cho hiện tượng trên máy, chưa suy rộng sang người. Có 6 nhóm lệch ≥0,5 nấc. Mẫu số 31 của K:218–224 gồm cả mình.
- **Bẫy +0x20** trong 46 bản, 86 pin, 77 glue, 16 banana, 3 net đều mang ID mình khi mới thấy. 121015 bấm 26,359, net hiện (12,10) 26,701. Mạnh với bẫy mình đặt. Thiếu đối chứng chủ khác và web (`bo_nho/TOAN_BO.md:317`).
- **Bóng +0x60** rỗng cả 1.213 quả mới của bốn trận. Mở rộng có 264/264 chuỗi ngắn khác rỗng khớp ID mình, không cưỡi, trong 7 trận. 111312 túi hbomb giảm 26,142, #56 hiện 26,250. Ủng hộ ID chủ bóng ẩn hơn nghĩa thú ở `TOAN_BO.md:308`. Cần đổi người đặt và thử có thú. S:552 đếm từ quả đầu, có thể gộp lượt. 42 bản ngoài nhóm chính cho 20 lượt so với 19 lần giảm túi theo quy tắc K.
- **Tầm kiểm riêng** che toàn bộ pw máy, lấy ước lượng trước nhịp đặt, chỉ một ứng viên trong 48 px và đã thấy bom trước của người đó nổ. Khớp ±1 với pw 369/369. Ghép riêng tâm và cánh mới trong 0,52 s, chỉ lấy đầu tia rõ, không ngắn hơn cánh dài nhất quan sát được. Đạt 158/158, đúng hẳn 154. 232748 #35 nổ 19,133, cánh dưới 1 nhưng trái và trên 3. Cánh ngắn không đại diện cho tầm.

## Việc phải sửa theo mức nặng
**P0 · Không kết luận hết đồ từ dữ liệu thiếu**
1. S:418–449,722–726,763–771. Bàn giả nhả có bất tử, pet tới sau 0,18 s. Sổ đã trừ Kim sau 0,12 s, ghi pet nhưng không hoàn Kim. Lần nhốt kế quá 0,3 s bật sai `het_han`. Nhốt lại trước hạn còn ghi đè lượt chờ. Tách theo số lượt, cho sửa nhãn muộn. Thiếu hiệu ứng hoặc đứt mẫu thì giữ Kim tối đa. Thử trễ 0 / 0,12 / 0,18 s, mất khoá và hai lượt sát nhau.
2. S:565–575,664–701. Bàn giả đã hết Kim, món 41 biến mất cách 40 px. Cờ vẫn bật trong 0,15 s chờ phân loại. Một người ≤26 px lại được cộng chắc ngay dù nổ đến trễ. Hai người cùng sát đều nghi, nhưng Nước/Ultra vẫn cộng cả hai. Không `pw` còn quét giả 10 ô. Dự phòng ngay cho mọi ứng viên, phân xử sau bằng tia và quỹ đạo. Thử đồng ô, người thứ hai cách 27 px, nổ lệch một gói.
3. S:127–134,189,237–239,422–444. Vào giữa lúc nhốt, hai mốc −10⁹ làm sổ báo nhốt hơn tỷ giây rồi tự gán pet. Chết → sống vẫn `song=False`, bỏ lần chết sau. Dùng trạng thái chưa biết, khởi tạo từ mẫu đầu, đặt lại cờ và hẹn giờ khi sống lại. Thử mất mẫu như 060749 tới 157,312 (0,645 s).
4. **Rank** đúng với người mặc định. J:16–17 và S:166–167,460–465 vẫn cho mã N ba khiên tự động, bàn giả dùng được một. Khoá luật sau mọi ghi đè. Hoà khi hết giờ chỉ có chú thích J:5, sổ không xử kết quả. C1 (`pro_nen_tang.md:183–184`) đúng công thức Kim tối đa = 0 VÀ (pet hết HOẶC đang nhốt quá 0,3 s không có hiệu ứng). Không ngoại lệ Bẫy. Khi dùng phải kiểm thêm đang sống, đang nhốt và đủ mẫu.

**P1 · Sửa cách đếm và cách chấm**
- S:506–552. Hai người cùng ô, cùng bst, bàn giả cho `chac=False` vẫn trừ Bóng điều khiển của người đứng đầu, đổi bộ đếm và đỉnh bom. Chỉ ghi nghi, giữ các chủ khả dĩ. Đảo thứ tự người phải cho cùng kết quả. Kiểm bằng log thả phía kia.
- S:587–630. Gom theo 60 ms bất kể khoảng cách. Một quả đủ tuổi loại cả cụm, có hộp thì quy kích, đường tiêu chỉ xét lưới. Bốn trận khớp tổng 8 lượt. Trong 42 bản khác chỉ khớp 25, gồm 15 cùng 0. Đoán 44, túi giảm 57. 120700 đoán 6 thay vì 3. 091251 nghi bắn 44,267 dù không bấm. Tách cụm theo đường lây, chấm từng phát kể cả hụt.
- S:632–661. Lấy ảnh sau 0,36 s, không bắt buộc có tâm nổ hoặc `that ≥ duoi`. Khe dài có thể mất tia, tia khác có thể làm ngắn cánh. Tích luỹ theo thời gian, bỏ cánh mâu thuẫn, giữ cận dưới. Thử #35 ở trên và 060434 26,34.
- S:457–481. Ngưỡng 316 px² chưa kiểm cho người khác. Chỉ chấm độc lập bằng túi hai phía và log bấm. 091251 9,267 khiên nối 64→2.770 ms được ghi nghi hợp lý. Mẫu ngay trước ở 9,250, không chứng minh đứt ghi 0,18 s như J:34. Khi thấy muộn cũng có thể nhầm đội thành tay.
- J:10–12, S:756–758. 111312 dùng 2 Khiên và 2 Plus, sau 41,175 sổ gộp đã đếm 2/2 dù túi còn. Tính cả Plus khi được mang ở chế độ máy. Chỉ đánh dấu biết tồn cho từng món có khai báo. Kiểm lại khi chỉ truyền riêng trần Kim.
- S:94–113,194,264–266,289,325–326. Thiếu trọn `tho` vẫn có thể báo Lò xo 0 đọc thẳng. Bàn giả thiếu `tho.bay` gây KeyError, 3 byte gây struct.error. Kiểm độ dài, hạ độ chắc, báo file cụt. K:163–165,187 đang tính thiếu dữ liệu đối chiếu là đúng. Phải tách ra.
- K:171–188,345–360,397–404. Sửa `--chi` để giữ nguyên danh sách yêu cầu. Giữ riêng điểm theo đề và giả thuyết mới. Ghép 1–1 theo người, giờ, lần nhốt. Kiểm từng nhịp cờ với tồn biết trước, kể cả nhặt sau khi hết. Khi có trận người, đối chiếu hai log HLM36–xyztt cùng trận bằng túi, bấm và hiệu ứng. Với máy chưa thấy túi, ghi chưa xác minh. Thiếu trận hoặc mẫu phải báo rõ và trả mã lỗi nếu bộ kiểm thất bại.

**P1 · Phản xạ trước khi dùng cho người**
- S:360–414,553,577–580,833–849. Đo lần đổi đầu tiên rồi lọc có ích. Một lần rẽ được gán nhiều bom, bỏ lần rẽ tốt kế tiếp. Không kiểm đường an toàn trước đó. 282/590 mẫu vào thống kê, gồm 215 gốc, 60 nối, 7 hộp. Ra ngoài tính theo ô bằng giờ máy, có thể sau nổ. 232433 Go Ril 94,09 ghi ra sau 0,322 s dù lúc nổ vẫn trong vùng và kết quả dính.
- Gói trung vị 33 ms, 091251 là 42 ms. `goi` là giờ nhận, chịu trễ và mất gói (`do_dac/ghi.py:12`). Tách thời gian quan sát khỏi phản xạ. Đo trễ hai phía, giữ khoảng sai số theo gói. Tách người rank, bot tập, máy theo ID và chế độ. S:886–899 hiện ghi đè loại rồi gộp theo tên. Thử một tên ở cả hai chế độ.
- Theo `pro_tan_cong.md:212–216`, ghép lần đầu đường đang an toàn thành nguy hiểm với lần đổi có ích đầu tiên. Thêm tia, cầu, tiêu, Đinh. Với Bóng điều khiển, giữ mốc lúc hộp hiện. Giữ ca không kịp, xét thân thật. Chỉ xét thay 0,15 s theo p25 từng tình huống khi ≥30 mẫu từ ≥5 người, lệch >0,02 s, đổi ≤0,03 s/lần.

## Năm khoá đề nghị ghi (`bo_nho/TOAN_BO.md:102–104,111,145,148`)
|Ưu tiên|Khoá và giới hạn|
|---|---|
|Cần ngay|`pet` 0x7bd040 theo ID lúc vào trận, thử lại nếu rỗng. Ghép hiệu ứng để đếm cứu.|
|Cao|`thoat` 0x7bd220 + 0x7bd208 kiểm giờ và chết, không xác định Kim.|
|Cao|`phi_tieu` 0x7bd448 thử bắt cả cú hụt, chưa có ID người ném và chưa bắt được mẫu theo `SO_DO.md:181`.|
|Nên thêm|`khien_doi` 0x7bd1f0 xác nhận ai được che và khi nào. Chưa biết ai bấm.|
|Hoãn|`ma_nv` 0x7bb480 chỉ thêm nếu khác hoặc bù thiếu `nguoi.ma` đã ghi (`do_dac/ghi.py:20`).|
<!-- DU -->
