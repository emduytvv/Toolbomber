# HLM36 · Soi gói 3B so với edcf153 và lô nền 17d
## 1. Hạt 1002 · Gói B làm rẽ trận, lỗi sát giờ nằm ở đường rút cũ
Giờ sân = giờ diễn tập +5 s. Tôi chạy lại tới 38,2 s. Chỉ kíp bí 1, tắt hết 0, đều dính 0. Bốn tổ hợp điều phối đã thử theo thứ tự tắt / tiêu / kíp / cả hai là 0/0/1/1.
Khác đầu tiên lúc 15,084. lap_don.py:120–137 đặt kíp 78 nối 79, P 0,46, cách cũ bỏ. Kích 15,209, giữ 0 ms. Nhánh tắt đặt Đinh ở 108 lúc 15,57.
Mình thả 82/64/110 lúc 34,35/35,18/36,12. Lúc 37,013 từ 92 đi qua 77 trong tầm bom 82 để nối 49. Máy m1 ở 49. 37,121 rút xuống 92, không huỷ vòng. 37,138 lại lên 62, 37,187 xuống, 37,196 lên. Dư 49→16→1 ms.
**1 · nao_pro.py:807–822,865–879 | NẶNG** | Nối được miễn phạt đường ít dư. Chỉ giữ hướng nếu chọn rút lần nữa. 37,245 ở 77, nao/cua.py:74–89 báo hết lối lui, bật khiên, 37,279 sang 62. Giữ lối rút tới ô sạch nếu đảo lại chỉ dư dưới 1 nhịp cộng trễ. Kiểm lại lối mỗi nhịp.
Thử tắt gói B từ 16 s sau khi kíp mất lúc 15,358. Vẫn bí 1. Cùng trạng thái, chỉ ưu tiên 92 khi còn ở 77 và còn đường trong 37,13–37,33 thì bí 0, không cần khiên đến 38,5. Đây là thử giả.
## 2. Trận nền 171132 · Hai nguyên nhân khác 1002
**2 · nao_pro.py:1202–1207,1223 và vong_noi.py:152–157 | VỪA** | 80,009/80,143 nối 99→84, dư 214/75 ms. N04 ở 56 cách 181 px, ngoài 170 px. Phép thử máy thả trả rỗng. Cửa cuối chỉ nhìn 3 ô đầu, đường đã chọn là 69→70→71→56→41.
80,375 tại 70, bom máy #159 hiện ở 41. Dựng lại có 0 đích, bỏ riêng #159 có 188, gần nhất qua 71→56→41. Định đá 55 nhưng bom chưa dịch. Bấm Lò xo 80,401, cụm nổ 80,542, đáp 40 lúc 80,875. Có đường nhảy. Nên thử máy chặn dọc lối đến ô trú đầu tiên.
**3 · cua_pro.py:111–125, nao_pro.py:1413–1429,1445–1460 | NẶNG** | 84,883 muốn nối 25, lệch phải 12,8 px. Thước nghi 26, vẫn bấm. #168 thật ở 26. Lệnh chờ 25 tạo chuỗi giả 22→25→26. Dựng lại 84,968 chỉ tính 26 có 188 đích, qua 11→10→9. Thêm 25 còn 0 cả khi thu biên, báo tia sau 0,251 s.
Khiên bật 85,033. #161 nổ 85,30 chỉ tới 25. #168 tận 86,943 mới nổ. Còn lối, khiên đỡ tia về sau ở ô 10 lúc 86,992 (320 px²). Nếu chỉ một lệnh khớp ID mới của mình ở ô kề, bỏ bóng giả ngay. Nếu ô rơi mơ hồ, duyệt cả hai trước khi thả.
## 3. Diff gói 3B · Chỉ xét kip_cum và tieu_cum
lap_don.py:97–137 thêm đặt khi máy cần ≥2 ô ra và P ≥0,30, vẫn qua 3 cửa cũ. `cum_thay=false` cho phép cách cũ đặt. Bàn tay điều phối đạt 157/157 nhưng ca đặt và giữ giả lập cửa luôn cho (kiem_pro.py:1167,1189).
**4 · lap_don.py:192–208, dich_pro.py:59–70 | VỪA** | Ca dựng kíp 81 tầm 5, bom 36/126 tầm 2. Còn 245/2675 ms thì kích vì sắp nổ. Đổi 245 thành 125 lại GIỮ. Xét vùng ở +200 ms làm rớt quả gần nổ khỏi phép so 450 ms. Lấy giờ sớm nhất trên cụm hiện tại trước khi lọc theo giờ kích.
mon_danh.py:467–478, cua_pro.py:68–79,177–195. Mỗi nhịp đi thường dựng lại lịch. Mỗi lần xét Space hỏi lại `duyet_no`. Giữ chưa ghi `dang_no`, kích mới ghi +60…200 ms. Thử cửa thật ở ô 80 bị bác, ô 65 ngoài tia được kích. Kíp bị lây vẫn theo lịch bom thường.
0,45 s giới hạn chờ P từ lần đầu được kích. Khi cửa bác có thể lâu hơn. Nhịp thử lối hoặc đang bay không xét kích (nao_pro.py:181–184,311–312). Ngoại lệ nền cho kích dù cửa bác sau 1,2 s nếu khiên còn >1,2 s.
**5 · mon_danh.py:108–120,268–279, nao_pro.py:374–386,761 | VỪA** | Tắt 5 công tắc vẫn gọi `hut_chac`, lưu sổ trước cập nhật. Ca dựng máy vừa thoát lần 3 đúng nhịp chốt kết quả, mình còn khiên 1,5 s. Từ 78 ném 81, P 0,653. `edcf153` bấm theo 0,6, bản tắt dùng 0,7 nên bỏ. Tách bộ nhớ đệm khi ghi hoặc xoá `_dd` sau cập nhật.
Phi tiêu xét thêm tối đa 4 chỗ tới trong 0,6 s, kể cả 1 bom địch lẻ. `keo_dich` chỉ ghi, chưa ưu tiên lúc máy vừa thả 2 bom trong 0,5 s. Vẫn xét lại P và duyệt đường trước ném (lap_don.py:287–298, mon_danh.py:526–543,567–579,911–931).
## 4. Lô 17d so với 134115/134737/135408 · Cả hai đều chưa có 3B
cham/bang_diem.py:708–741,765–770. Dính 0→0, thắng 2→0, hạ/nhắm 9/17→5/12. Mọi nguồn 54→44 nhốt, gục 10→5. Bom mình 22→22 trong 8,19→9 phút, gục 6→3. Nguồn khác gục 4→2. Khoảng cách đầu trung vị do bom mình 210,5→236,5 px.
Trong 22 lần, số lần nhốt máy đã tự thoát ≥3 lần giảm 9→5, gục 6/9→3/5. Dưới 3 lần gục 0/13→0/17. Suy từ bất tử hoặc không có bạn sát theo nao_pro.py:382–396. Không thấy phím Kim của máy.
19 lần không gục ghi giây / số máy N / khoảng cách đầu cộng hai trục (px) / thời gian nhốt (ms). T = thoát có bất tử, nghi tự cứu. Nhắm là ứng viên, `qd` ghi thưa 150 ms (nao_pro.py:720,748–756, nao/choi.py:143–146).
|Lý do chính|Số|Trận và từng lần|
|---|---:|---|
|T, >100 px, không thấy nhắm đúng máy|4|170501 · 59,73/02/250/554 · 80,35/01/439/389 · 120,64/03/451/344 · 178,63/04/183/326|
|T, như trên|4|170815 · 16,38/03/254/316 · 52,11/02/275/493 · 69,83/01/502/462 đang chạm N03 · 122,04/01/210/371|
|T, như trên|7|171132 · 23,17/01/132/497 · 29,07/04/363/564 · 36,43/02/151/652 · 37,02/03/170/413 · 88,93/02/223/557 · 124,07/01/123/381 · 167,43/03/669/421|
|Nhắm, tia chắn, thoát ngay|1|170501 · 96,38/02/91/37. T, thân chồng 480 px², N03 cũng sát. Không chắc Kim thứ tư.|
|Nghi bạn cứu, không nhắm|1|170501 · 112,46/03/330/491. N04 lệch 24×15 px, không bất tử.|
|Nhắm rồi đổi việc|1|170501 · 125,03/04/149/4517. T, N03 sát. Gần nhất còn 88 px.|
|Hết trận|1|170501 · 179,68/03/365/318 còn lại. Có lệnh chạm 86, thiếu giờ.|

**6 · nao_pro.py:694–720,779–814 | VỪA** | Cơ hội rõ nhất là giữ chạm an toàn. 170501 N04 còn nhốt tới 129,55. 126,215 nhắm 147, 126,698 đổi chờ, 127,331 thả nối. Dựng lại 126,71 từ 87 qua 102→117→132→147 tới 127,19, dư 0,22 s. Giữ đích khi đường vẫn an toàn.
Trong 15 ca xa, 12 ca dù chạy thẳng 333 px/s trừ 28 px chạm vẫn thiếu giờ. Khi có khiên, thử xét giờ tới thay giới hạn 100 px. 171132 giây 36,43 cần 480 ms so với 652 ms nhốt. 23,17 chỉ dư 9 ms. 124,07 không khiên, tia phủ máy ≥328 px² suốt nhốt.
**7 · tinh_trung.py:111–130, mon_danh.py:535–543 | GỢI Ý** | Phi tiêu nổ 4/4, ích 0. 170501 giây 26,27 P 0,99, N01/02 cùng ở 107, bật khiên trước nổ 92/66 ms. Ba cú phí đều rẽ khác nhánh chính. Đo riêng đổi hướng trước mốc phản xạ.
170501 giây 125,42 P 0,95, đoán N02 đứng 83, thật xuống 98, N01 lên 67, chồng 0/158 px² khi nổ. 170815 giây 133,49 P 0,65, N01 đã tự thoát 3 lần nên qua 0,6, đoán phải 193, thật rẽ lên sau khoảng 160 ms tới 177. 171132 giây 83,71 P 0,71, N04 đoán phải 13, thật xuống 27 còn 72 px².
CHOT.md §8 · 17d không trừ Kim, hai loại khiên tự động, Bẫy chuột, Kính soi. Lò xo dùng 1/3 trận, Vỏ chuối 2/3.
## GẠT RA NGOÀI
Hai lỗi gói A đã giao riêng. Ba nhánh `chon_p`, `keo_kich`, `boi` đang tắt.
Không quy bí 1002 cho giữ kích vì kíp đã mất gần 22 s trước đó.
17d chưa có 3B. Ba trận mỗi bên chưa đủ quy kết tụt hạ do bản sửa A.
## 5. KẾT LUẬN
**B · Giữ nhưng phải sửa trước khi commit để đánh.** Sửa #5 kể cả khi chỉ bật tiêu, rồi #4 trước khi bật kíp. Kiểm lại hai ca dựng, 1002 và bộ lọc. Sau đó thử 3 trận với cả hai bật, so 17d. Tách sửa nền #3, #1 rồi #2 để đo riêng.
<!-- DU -->

## Phán quyết Claude chính (21/12, sau khi mở code)
1. ĐÚNG. `_rut_chac` chỉ giữ hướng cũ khi nhịp sau CŨNG chọn rút; nhịp sau chọn lại "nối" thì đảo hướng, và "noi" được miễn phạt dư mỏng. Giao sửa.
2. ĐÚNG. `_bi_bit_cuoi` cắt `[:3]`, `_may_tai_cho` cắt 170 px. VỪA, có Lò xo đỡ. Để gói sau, cùng #6.
3. ĐÚNG. `_doi_chieu` chỉ xoá lệnh chờ khi bóng hiện ĐÚNG ô `z[0]`; bom rơi ô kề thì bóng giả còn tới `cho_hien_bong`. Giao sửa.
4. ĐÚNG. `giu` lấy `som` từ `vung_no(..., now + 0.2)`, hàm này bỏ quả có `b[3] <= t`, nên quả còn 125 ms biến khỏi phép so 450 ms. Giao sửa.
5. ĐÚNG. `hut_chac` gọi `_doc_dich` trong phần ghi, nhớ `_dd` của nhịp trước khi `_dich()` cập nhật `cuu`. Tắt công tắc mà vẫn đổi quyết định. Giao sửa.
6. ĐÚNG về số (nhắm 126,215, bỏ 126,698 khi đường còn dư 0,22 s). Để gói sau: đụng thứ tự ưu tiên chạm / nối, đo riêng vì đây là chỗ lấy lại nhiều máy chết nhất.
7. GỢI Ý, không giao.
Gạt ra ngoài: giữ ngoài cả 4 dòng (ba nhánh đang tắt; 1002 không do giữ kích; ba trận chưa đủ kết luận).
