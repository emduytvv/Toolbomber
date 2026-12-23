# Luật va vật thật của game, đo từ bản ghi · 23/12/2026

**Kết luận: giả định "luật lỏng hơn B1" là SAI. Khung va vật là ô vuông 40 × 40 px (đúng 1 ô) quanh (x, y), TO HƠN thân trúng tia 32 × 15.** Khung không được lấn vào ô có tường, thùng, bom nằm sẵn, dù 1 px. Bảng `LUAT_CU` toàn số 0 của `ray.py` là đúng, giữ nguyên.
Chỗ duy nhất đang quá chặt là **bom hiện ra lúc khung đang đè lên ô của nó** (bom mình hay bom máy): chưa rời hẳn thì đi hướng nào cũng được. Sáu ca "chạy ngang trên ô có bom, 0 lần bị kéo" là loại này (4 ca có giờ trong đề bài đã kiểm từng ca).

Hình cho người dùng: `tai_lieu/di_ray/luat_va_vat_1.png` (vệt thật), `luat_va_vat_2.png` (luật).

## Từ dùng trong bài
- **khung 40**: ô vuông [x − 20, x + 20] × [y − 20, y + 20], (x, y) = vị trí hình. **lệch**: khoảng cách từ (x, y) tới tâm hàng / cột gần nhất, vuông góc với hướng chạy.
- **bom nằm sẵn**: lúc bom hiện khung 40 chưa đè ô đó, hoặc đã từng rời hẳn. **bom đè**: hiện lúc khung 40 đang đè, chưa rời hẳn.
- **bị kéo**: đang giữ phím mà game ngừng cho tiến, đẩy thân vuông góc về giữa làn, rồi mới cho tiến.

## Dữ liệu và cách lọc
- 183 bản ghi 19–23/12 (151 trận pro, 20 lượt đo, 12 trận "choi", cùng một map): 2.524.201 mẫu. Riêng game 3.0.2 (33 trận 22–23/12) cho cùng kết quả, 0 lần qua được. Kiểm chéo bằng 412 bản ghi boss (map khác, nick khác, 1,8 triệu mẫu): cùng luật; chưa soi từng ngoại lệ ở đó.
- **Phím: không phải suy.** Bản ghi có ô nhớ `huong_nhan` = hướng game đang nhận ở từng mẫu. Độ tin cao; chỉ mẫu cuối trước khi đổi phím hay lẫn 1 bước (~3 px) của phím mới, đã bỏ mẫu đó ở bảng bom đè.
- Sự kiện = giữ một hướng, (x, y) tới đường giữa ô rồi sắp sang ô kế: 156.726 lần. "Chưa rõ" = bot đổi phím trước khi thấy kết quả, hoặc vật thay đổi giữa chừng. Bỏ lúc bị nhốt, gục, đảo phím, cưỡi thú; bỏ bom từng đổi ô (lăn / bay).
- 70 trận BLUEE của `do_truot.py`: không xác định được là những file nào, không tách riêng.
- Ô tính theo y hay theo P = (x, y + 4): **không đổi kết quả**. Lệch xuống 16–20 px (P đã sang hàng dưới) vẫn bị kéo về làn đang thông phía trước.

## Câu 1. Chạy ngang, ô trước trống, ô chéo trước phía lệch bị chặn (CHẮC)
Mỗi ô: qua thẳng / bị kéo / chưa rõ.

| Lệch | Tường | Thùng | Bom nằm sẵn | Đối chứng: ô ngay bên là bom đè |
|---|---|---|---|---|
| xuống 1–6 | 0 / 889 / 6 | 0 / 506 / 5 | 0 / 1262 / 68 | 581 / 5 / 34 |
| **xuống 6–11 (đường dưới)** | 0 / 453 / 7 | 0 / 235 / 9 | 0 / 713 / 39 | **599 / 3 / 48** |
| xuống 11–20 | 0 / 28 / 7 | 0 / 4 / 1 | 0 / 53 / 9 | 1 / 2 / 7 |
| lên 1–6 | 1 / 927 / 13 | 0 / 407 / 8 | 0 / 1235 / 49 | 505 / 0 / 49 |
| lên 6–11 | 0 / 508 / 4 | 0 / 216 / 0 | 0 / 671 / 43 | 494 / 0 / 55 |
| lên 11–20 | 0 / 33 / 4 | 0 / 6 / 1 | 0 / 63 / 7 | 2 / 2 / 15 |

- Không có ngưỡng lệch: lệch 1 px cũng bị kéo. Bị kéo đúng lúc x tới **giữa ô**, không phải ở đường kẻ.
- Ô **ngay dưới** là vật nằm sẵn mà vẫn đang ở đường dưới: 0 lần. Không vào được chỗ đó, vì đã bị kéo từ giữa ô trước.
- Ví dụ: 014948 giây 81,87 (bom H11C7, x = 220, y từ 387,7 về 380 trong chưa tới 0,07 giây). Ca 100307 giây 42,65 (bom H11C7) cũng là luật này, theo chiều dọc.

## Câu 2. Chạy dọc, cùng cách đếm (CHẮC)

| Lệch | Tường | Thùng | Bom nằm sẵn | Đối chứng: ô ngay bên là bom đè |
|---|---|---|---|---|
| phải 1–4 | 0 / 485 / 2 | 0 / 247 / 2 | 1 / 608 / 20 | 210 / 1 / 23 |
| phải 4–10 | 0 / 804 / 12 | 0 / 324 / 3 | 0 / 606 / 20 | 904 / 4 / 51 |
| phải 10–14 | 0 / 4 / 0 | 0 / 2 / 1 | 0 / 17 / 6 | 1 / 1 / 3 |
| **phải 14–20 (đường phải)** | 0 / 15 / 4 | 0 / 4 / 1 | 0 / 26 / 5 | 6 / 0 / 7 |
| trái 1–4 | 0 / 532 / 6 | 0 / 293 / 2 | 0 / 615 / 15 | 186 / 3 / 17 |
| trái 4–10 | 0 / 770 / 10 | 0 / 330 / 5 | 0 / 673 / 26 | 782 / 2 / 50 |
| trái 10–14 | 0 / 10 / 2 | 0 / 0 / 0 | 0 / 18 / 4 | 3 / 0 / 3 |
| **trái 14–20 (đường trái)** | 0 / 15 / 1 | 0 / 7 / 0 | 0 / 29 / 1 | 1 / 0 / 6 |

- Dọc và ngang cùng một luật. Ví dụ: 013159 giây 21,39 (thùng H8C6, y = 340, x từ 196,7 kéo về trái).
- Dải 14–20 ít mẫu riêng lẻ (96 lần kéo, 0 lần qua), nhưng khớp luật chung của mọi dải khác. Phần lớn bot đổi phím trước khi kéo xong.
- **Ô chéo phía SAU bị chặn** (đã qua giữa ô, chạy ra xa): giữ nguyên đường 2.800 / 2.810 lần. Dọc: bom 115 / 119, tường 26 / 27, thùng 5 / 5 (ít mẫu).

## Câu 3. Khung va vật: 40 × 40 (CHẮC)
Số mẫu mà khung 40 đè lên ô chặn, theo px đè (cạnh ngắn):

| Vật | dưới 2 px | 2–4 | 4–10 | từ 10 | Giải thích phần đè ≥ 2 px |
|---|---|---|---|---|---|
| tường | 46 | 3 | 0 | 0 | 1 lần, lớn nhất 2,0 px |
| thùng | 138 | 179 | 178 | 165 | theo đợt: 280 / 296 là thùng đang bị đẩy hoặc vỡ (ô thành trống trong 0,3 giây); 16 đợt chưa rõ |
| bom nằm sẵn | 214 | 33 | 549 | 199 | 26 lần, 10 lần ở giây ~180 (vừa vào trận); còn lại chưa xem từng ca |
| bom đè | 29.109 | 41.353 | 156.009 | 111.896 | được phép |

- Tường: đè lớn nhất mà vẫn chạy bình thường = 0 px (nhiễu tới 2 px) trong 2,5 triệu mẫu.
- **Bom đè, đi hướng nào cũng bình thường** (quãng ≥ 50 ms, quanh đó không có vật khác): chạy dọc theo cạnh bom 6.611 / 6.708; đâm thẳng vào bom từ ngoài 516 / 531; đang trong ô bom 3.647 / 3.734; đi ra xa 480 / 493. Bom mình và bom máy như nhau (đâm vào bom máy 119 / 124). Phần còn lại chủ yếu là hụt mẫu hoặc 1 bước ~3 px lúc đổi phím.
- **Đã rời hẳn thì không vào lại được: 1.598 / 1.598 lần bị chặn.**

## Câu 4. Rẽ ở giao điểm thiếu ô chéo (CHẮC: không rẽ thẳng trên đường được)
| Đang chạy | Qua thẳng | Bị kéo | Chưa rõ |
|---|---|---|---|
| đường phải, đi xuống / đi lên | 0 / 0 | 22 / 23 | 4 / 6 |
| đường trái, đi xuống / đi lên | 0 / 0 | 22 / 29 | 1 / 1 |
| đường dưới (lệch xuống 6–11), sang phải / sang trái | 0 / 0 | 703 / 698 | 29 / 26 |
| lệch lên 6–11, sang phải / sang trái | 0 / 0 | 702 / 698 | 23 / 24 |

- Kéo ĐỐI XỨNG cả bốn hướng. Thời gian mất = lệch / tốc: 8,5 px ≈ 26 ms, 17 px ≈ 51 ms ở 333 px/s. Đo được lệch khỏi công thức: p5 −17, p50 −1, p95 +8 ms.
- Cái KHÔNG đối xứng của SO_DO là chuyện khác: **ô trước mặt bị chặn, ô chéo trống → trượt sang làn bên**.
  Ép ngang: lệch xuống ≥ 1 px là trượt (550 / 552); lệch lên 1–14 px thì đứng (trượt 10 / 373, cỡ nhiễu); lệch lên ≥ ~17 px lại trượt (4 / 4); 15–17 px CHƯA ĐỦ MẪU.
  Ép dọc: lệch < 6 px đứng, **≥ 6 px trượt** cả hai bên (337 / 338).
  **Lệch với code:** `mon/thong_so_mon.json` `di_dung.truot.ngang_len` = 9,5 px, mà lệch lên 10–14 px chỉ trượt 1 / 113 (90 lần trong đó là của một trận). Số đúng nhiều khả năng ~16; `doc` = 5,5 thì khớp. Chưa sửa.
  Tốc trượt p50 328 px/s (n = 28).

## Câu 5. Bảng luật
Đường trái / phải: chạy dọc, "bên" = ô kề phía đường đó. Đường dưới: chạy ngang, "bên" = ô dưới. Tường, thùng, bom nằm sẵn cùng một dòng vì kết quả như nhau.

| Vật | Đường | Ô bên | Ô chéo trước | Ô chéo sau |
|---|---|---|---|---|
| tường / thùng / bom nằm sẵn | trái, phải | **MẤT** cả ô, và nửa đường kề nó của ô trên / ô dưới | **CÒN tới đúng giữa ô, sau đó MẤT** | **MẤT tới giữa ô, từ giữa ô trở đi CÒN** |
| tường / thùng / bom nằm sẵn | dưới | **MẤT**, và nửa đường kề nó của ô trái / ô phải | như trên | như trên |
| **bom đè** (mình hoặc máy) | cả ba | **CÒN** | **CÒN** | **CÒN** |
| bom đang lăn / bay | cả ba | CHƯA BIẾT | CHƯA BIẾT | CHƯA BIẾT |

Mép sân: như tường. So với thiết kế B1:
1. **Đúng, giữ nguyên:** đường trái / phải / dưới cần ô bên trống; qua G cần đủ 4 ô. `LUAT_CU` không phải đổi (nửa ô còn lại đã có sẵn nhờ nút D / N ở giữa ô).
2. **Quá chặt: phần miễn bom.** B1 chỉ miễn chính quả mình vừa đặt; thật ra bom máy cũng được. `ray.py` tính miễn bằng thân 32 × 15 (`o_than`): đổi thành khung 40. Vì vật nằm sẵn không bao giờ bị khung 40 đè, **"khung 40 đang đè ô bom > 1 px" là đủ để biết bom đó được miễn**, không cần nhớ lịch sử. Dòng "còn dính bom thì chỉ chạy thẳng qua G" cũng bỏ được. Rời hẳn là mất miễn.
3. **Quá lỏng: phần dư khi cắt.** B1 ghi ca 1, 3 dư 1 px; ca 2, 4 dư 4 px và rời đường ở cy − 20. Thật ra **dư 0 px, cả bốn ca đều đổi hướng ở đúng (cx, cy)**. `ray.py` hiện tại đã dùng (cx, cy).
4. **Khúc cắt không cần canh phím.** Giữ nguyên phím đang chạy, game tự kéo: ca 1, 2, 3 kéo về giữa làn; ca 4 (ô trước chặn, đang lệch xuống 8,5) tự trượt xuống hàng dưới, 31,5 px ≈ 95 ms. Không thể trôi lấn vào vật (còn tia thì vẫn phải tính). Thời gian chừa `KEO` = 27 ms có thể hạ còn ~10 ms.

## Câu 6. Cỡ ảnh hưởng tới bot ray gói 1
- 138 lần đi thẳng giữa ô: 106 lần vẫn cần, 1 lần hết cần, 31 lần bắt đầu từ chỗ bất kỳ nên không xét. 116 lần cắt: 115 vẫn cần, 1 lần có thể hết cần. **Đổi luật gần như không giảm được: khoảng 2 / 254.**
- Số này là mức thấp: bàn chạy thử dùng bom đã ghi của trận thật, không thả bom ở chỗ bot ray đứng. Trận thật bot hay chạy cạnh bom mình vừa thả nên bom đè sẽ gặp nhiều hơn; bao nhiêu thì CHƯA ĐO.
- Muốn bớt đi giữa ô thì phải đổi cách chọn tuyến (ưu tiên hành lang rộng 2 ô), không phải đổi luật va vật.

## Câu 7. Còn cần thử trong game thật
Không dòng nào của câu 5 cần thử, trừ bom lăn. Bài thử cắt góc 5 phút định xin người dùng: **không cần để biết luật**, chỉ còn để kiểm tay lái.
1. **Bom lăn.** Đứng đường dưới, cho bom lăn qua ô dưới (cần món đá bóng), giữ phím ngang. Nhìn: y có bị kéo về giữa hàng không.
2. **Trượt lên ở 15–17 px** (không gấp). Đứng cạnh tường bên phải, ô trên và ô chéo trên trống; đứng lệch lên 14, 15, 16, 17 px rồi giữ phải 0,2 giây. Nhìn: từ mấy px thì thân trượt lên.
3. **Tay lái khúc cắt** (kiểm code): ô chéo dưới phải có thùng, chạy xuống trên đường phải, giữ xuống tới khi y = cy + 8,5 rồi bấm trái. Nhìn: tổng thời gian so với (17 + 8,5) / 333 = 77 ms.

## Điều chưa chắc
- Chỉ 2 lần "qua thẳng" trên hơn 14.600 lần kéo: 104934 giây 68,76 (lệch 1,4 px) và 224349 giây 68,54 (lệch 2,4 px, cạnh bom); chưa soi kỹ.
- 16 đợt đè thùng và 16 lần đè bom nằm sẵn giữa trận (bảng câu 3) chưa xem từng ca.
- Câu 6 dùng `ray.py` của cây `di-ray` lúc chạy (~15 giờ); cây đó đang được sửa.

## Script (`do_dac/thu_nua_o/di_ray/`)
`va_rut.py` (rút mẫu) → `va_do.py` (câu 1–4, bảng 3; `--huong`, `--vd`) → `va_bom_de.py` (bom đè, quay lại, trượt sang làn bên) · `va_cheo_sau.py` · `va_anh_huong.py` (câu 6) · `va_ve.py` (2 hình). Dữ liệu trung gian ở `/private/tmp/claude-501/s/072625228524/scratchpad/va/`.
