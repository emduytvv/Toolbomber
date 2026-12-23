# Soi code `ray.py` + `lai_ray.py` vòng 2 · bản `9d1adb8` (so `27ff8c1`) · 23/12/2026 · agent Opus high (người soi vòng 1)

**KẾT LUẬN: (B) giữ, sửa thêm 5 NẶNG rồi mới đánh trận thật.** Cổng "dính lúc ray báo SỐNG = 0 ở 56 và 116 ms" ĐẠT trên bàn thử của tôi. Nhưng **tổng số ca dính ở 56 ms không giảm (8 → 9)**: ca dính nay nằm ở cột "bí". Đa số do bom / tia mới hiện, có 1 ca là lỗi tránh được (N1). Còn 8 VỪA, 2 GỢI Ý.

Script: `/private/tmp/claude-501/s/072625228524/scratchpad/soi2/s/` (`fz2` bàn thử gốc, `fz3` thêm khựng khi bấm lại, `fz4` thêm thùng vỡ, `u2`–`u11` ca mới). Bản chép code: `soi2/Bot_auto`.

## Bàn thử (dính lúc báo SỐNG / dính lúc đã báo bí)
| Lịch báo sớm | Cảnh | Trước | Sau | Sau, bấm lại từ đứng yên khựng ~45 ms (`fz3`) |
|---|---|---|---|---|
| 116 ms | 0–700 | 1 / 4 | **0 / 3** | 0 / 7 |
| 56 ms | 0–700 | 3 / 5 | **0 / 9** | 0 / 8 |
| 116 ms, trễ tới 4 khung | 700–1400 | 4 / 4 | **0 / 4** | 0 / 4 |
| 116 ms, tốc não 0,96 | 1400–2000 | 1 / 1 | **0 / 2** | 0 / 4 |
| 0 ms (không phải cổng) | 0–700 | 30 / 16 | 2 / 6 | 3 / 5 |

- Cảnh mới 6000–6700 chạy bằng bàn của người viết, có hẹn giờ phím, 56 ms: 0 / 5.
- Thùng vỡ khi trúng tia (`fz4`), 1.000 cảnh: 116 ms 0 / 5; 56 ms: 0 / 8.
- Xem từng nhịp 8 cảnh dính ở 56 ms (9 đợt): 5 cảnh có bom mới hiện đúng lúc bắt đầu bí (18, 143, 167, 426, 469); 2 cảnh có tia mới hiện trong lịch lúc đó (19, 371); **cảnh 395 là lỗi N1**.

## NẶNG
**N1. Trễ phím và khựng bị hiểu thành ĐỢI, nên bot đứng yên thêm.** `ray.py:1051–1057` + `:347`; `lai_ray.py:202–206`. Điểm đầu của tuyến ghi `den` không có trễ nhưng `roi` có cộng 45 ms khựng (`:812`), nên `doi` = đúng, và LaiRay trả None. Ca trên **sân trống trơn**: thân (277,235), không phím, đích bên phải: phím = None, "đợi" từ 19 tới 64 ms. Cảnh 395: đứng 100 ms giữa hai hàng sắp cháy rồi dính 403 px². 116 chuyến trên sân trống: vá thử `den` thì nhịp None 60 → 15; 19 chuyến đang bị chậm hơn 40 ms, nặng nhất 0,7 s. Sửa: điểm đầu lấy `den` = giờ tới đã tính trễ (cách vá ở `u10.py`). Cùng vá ấy trên bàn 700 cảnh ở 56 ms: dính **9 → 4**, báo SỐNG vẫn 0 (một lượt chạy, chưa chắc hết phần may rủi).
**N2. "HẾT LỐI" do phím bị nơi gọi bác vẫn dùng tiếp ở nhịp sau.** `ray.py:1393`, `:1409`. `self.het` ghi cả khi có `tru`; nhịp sau không còn `tru` vẫn chạy tuyến CỨU tới 30 ms. Thử: 20 lần HẾT vì `tru`, **17 lần nhịp sau vẫn "het" trong khi hỏi mới thì có tuyến sống**. Tối ưu "bí thì 30 ms" chỉ đúng khi HẾT thật. Sửa: có `tru` thì không ghi `self.het`, và bỏ tuyến cứu ấy ở nhịp sau; `tt` cần giá trị riêng cho "hết phím được phép".
**N3. Thùng sắp vỡ không được tính (phần còn lại của #3).** `ray.py:406`, `:513`. `_de_vo` đòi ô thùng có lịch tia, mà lịch của não không ghi ô thùng (tia dừng trước thùng): trận 100307, 191 lượt thùng có ô kề sắp cháy, chỉ 10 lượt có lịch. Trận thật: ô thùng thành trống giữa 6–14 ms sau khi tia kề hiện. Ca: thân (277,260), trên là tường, thùng ở (7,5), cột 7 sắp cháy: `nhich_duoc`, `phim_song` = True, `vet_chong` = 195; thùng vỡ thì trượt thành 405 px². `vet_chong` là thước chung cho cả phím của bài cũ (đẩy thùng, khoan, ném) nên phải đúng. Bàn `fz4` chưa bắt được ca nào vì ray ít khi ép phím vào vật. Sửa: thùng có ô kề sắp cháy thì vào `_de_vo` theo giờ của ô kề; bàn thử phải cho thùng vỡ.
**N4. "Đợi ngay tại chỗ" khi đang chạy: không tính quãng trôi lúc dừng (phần còn lại của #5).** `ray.py:803`, `:872`, `:1066`, `:1077`. Ca: chạy xuống ở (277,228), hàng 6 đang cháy: `tim` trả tuyến "đợi tới 0,9 s", `kiem(giu=2)` = sống, trong khi nhả phím thì trôi thành 480 px². Thử `thoat` 5.793 lần báo CÓ: 57 lần mọi phím đều ≥ 316 px²; 42 lần bảo đợi trong lúc đang chạy, 30 lần trong đó nhả phím là trôi vào tia. Thân lúc ấy thường đã hết cách; cái hại là `tt` = "co" nên não không mở khiên / cứu, và cửa đặt tưởng còn lối. Sửa: cho quãng trôi theo `giu` vào phép xét chỗ đợi ở cả ba nơi.
**N5. Giờ tính vẫn vượt hạn, trần nút không phải trần của cả lần hỏi.** Ba trận, giờ CPU, chạy `nice` lúc máy bận nên bi quan:

| | p99 / lớn nhất (ms) | Hạn |
|---|---|---|
| R1 dựng `Mang` | 0,08 / 0,43 | 0,2 / 0,5 đạt |
| R2 `TheoRay.nhip` | 6,5 / 14,0 | 2 / 5 |
| R4 `thoat` | 7,9 / 11,6 | 1,5 / 3 |
| R6 `toi` | 9,0 / 12,1 | 1 / 3 |
| R7 `phim_song` | 4,7 / 8,6 | 0,5 / 1,5 |

`tran` áp cho TỪNG lần tìm: `thoat` có thể tìm 3 lần (`:968–977`) rồi `du` gọi `kiem` tới 7 lần. Sửa: một trần chung cho cả lần hỏi; nơi gọi chỉ hỏi `du` khi cần. Phải đo lại trên máy rảnh trước khi kết luận mức vượt.

## VỪA
- **V1** `ray.py:967`: `sach` ≤ 12 ô mà ô ấy đang cháy, sắp tắt thì trả None (= HẾT chắc chắn) dù có tuyến. Ca: ô (8,5) tắt sau 0,1 s: None; tìm thẳng thì có.
- **V2** `:744–750`: `tru` đủ 4 hướng, thân ngay trên nút giữa ô, chỗ đứng cháy sau 0,12 s: `tt` vẫn "co" (hướng đầu của tuyến là None nên lọt lọc).
- **V3** `:1288`: tuyến cứu nay đã qua `kiem` (sống) vẫn báo "het" vì xét `t.cuu`. Não sẽ phí khiên / lò xo.
- **V4** `:894–895`, `:937`: đoạn thoát lồng bên trong trả DỞ thì bị bỏ qua, cuối cùng ra None = "đã tìm hết" → "khong_toi". Đọc code; 300 sân chưa dựng được ca.
- **V5** `:983`: `du` thử 0,5 và 0,25 s trước, đều sống thì trả 0,5 dù trễ ít hơn lại hỏng. 1 / 2.395 lần (báo 0,5 trong khi tuyến hỏng ngay ở mức 0).
- **V6** `:752–760` (chạy thẳng khi sát giờ): không tính game kéo khi thân lệch làn mà ô bên / chéo bị chặn: 270 / 4.861 lần tới trễ, nhiều nhất 36 ms. Chưa thấy ca dính.
- **V7** `lai_ray.py:205`: hết đợi còn sớm 12 ms (trước 24).
- **V8** `:513–525`: `the_gioi` cho mọi vật sắp nổ mất CÙNG lúc hoặc không vật nào; hai quả nổ lệch giờ trong cùng khoảng xét thì thiếu cảnh. 29.355 + 43.750 phép so chưa bắt được ca nào.

## GỢI Ý
- **G1** "Lối sẵn 8 nhịp một lần" (`:1186–1190`): 300 cảnh dùng 0 lần. Có thể bỏ để đỡ giờ. **G2** Cổng nên đếm thêm "bí mà tránh được": chỉ đếm "báo SỐNG" thì N1 lọt.

## Trả lời câu hỏi
1. **Phát hiện vòng 1.**

| Vòng 1 | Nay | Bằng chứng |
|---|---|---|
| 1 kéo qua giữa ô | HẾT | tuyến không còn dừng ở đó; 0 ca trong bàn thử |
| 2 khung 12 px | HẾT | `t8`: cả hai mức y đều False |
| 3 vật sắp mất | HẾT với bom, **CÒN với thùng** | `t4b` False; N3 |
| 4 đứng mà báo sống | HẾT | `t9`: (False, 'lech') |
| 5 trôi phím cũ | HẾT khi rẽ / quay, **CÒN khi đợi tại chỗ** | N4 |
| 6 DỞ thành HẾT | HẾT | 40 lần `cuu`, 0 lần tìm đủ mà có lối (vòng 1: 29 / 48); lỗi mới N2, V4 |
| 7 cắt hai lần | HẾT | `tim_dan(cat=1)`: 0 / 1.563; `tim()` không có tham số `cat`, nơi gọi phải dùng `tim_dan` / `thoat` |
| 8 `cam_qua`, món hại | HẾT | `t9`, `t2` mục D |
| 10 hết đợi sớm | CÒN một nửa | V7 |
| 11, 12, 13, 15, 16, 17, 18 | HẾT | `t2` mục C, E; đọc `:830`, `:409`, `:513`, `:1214`, `:1118` |
| 14 trần nút | HẾT phần lồng, còn nhân số lần tìm | N5 |

2. **Tối ưu giờ tính.** Lối sẵn cũ được `kiem` lại trên sân và chỗ đứng hiện tại trước khi dùng (`:1183`), nên sân đổi không mở lỗ. "Bí 30 ms": thân chạy tiếp tuyến cứu, có bỏ khi sân đổi; an toàn khi HẾT thật, sai khi có `tru` (N2).
3. **API.** `phim_song` 5.554 lần True: 0 lần thân thật ≥ 316 px² trong 4 khung. `vet_chong`: 0 lần bỏ sót trong 29.355 phép so, cộng 43.750 phép có bom dưới chân (không tính thùng vỡ). `thoat` báo HẾT 78 lần: 0 lần sai. Trôi phím: `troi=0` tắt đúng mọi chỗ của cú bấm đầu, không thấy tính hai lần trong an toàn; nhưng trễ đầu tuyến lại sinh "đợi" giả (N1). Sai nghĩa: V1–V5, N2, N4.
4. **Chạy thẳng sát giờ và `co_hen`.** Không thấy ca ≥ 316 px² mà `kiem` báo sống. Còn V6. Phím hẹn không qua `vet_chong` ở giờ sẽ bấm, chỉ qua `kiem` / `nhich_duoc` lúc đặt hẹn.
5. **Bàn giả.** Kéo, trượt, miễn bom vẫn đúng luật đo (`Than` không đổi luật). Thiếu: thùng vỡ (bàn ngẫu nhiên); trượt khi lệch lên ≥ 15 px bị tắt; ngưỡng miễn lấy chung hàm `o_khung` với ray nên bàn không kiểm được ngưỡng đó.
6. **Lỗi mới do các commit này:** N1, N2, V1–V3, V5, V6.
- Ca tay: `kiem_api` 20 đạt; `kiem_ray` 31 đạt, **2 sai (2b: 3 / 40, 2c: 6 / 40, cho phép 2)**: rời đường, không phải dính (chồng lớn nhất 211).

## Phải làm trước khi đánh trận thật
N1 (vá nhỏ, lợi ngay), N2, N4, N3, rồi đo lại giờ tính trên máy rảnh (N5). V1–V3 sửa cùng lượt vì là nghĩa của API mà não đang dựa vào.

## GẠT RA NGOÀI
- Ba trận lô 27 bằng `mo_phong.py`: người sửa đang chạy bảng cổng, tôi không chạy lại. Ca tay 11, 12 cũng chưa chạy.
- `hen_phim.py`: đọc và chạy ca R9; chưa thử với luồng đọc thật.
- % sát đường, bám vạch, cách nhích dài: không chấm.
- 2 ca "báo SỐNG" ở lịch 0 ms (346, 590) và 3 ca của `fz3`: chưa xem từng nhịp. Các ca bí ở dòng 116 ms cũng chưa xem.
- Bom lăn: chỉ kiểm ô bị chặn, không có luật đo để thử chuyển động.
<!-- DU -->

## Phán quyết Claude chính (23/12 ~18:50)
Đã chạy lại trên bản chép `9d1adb8` của người soi: `u10.py` (N1: sân trống, không tia, thân (324,1; 435,2) không phím → phím None, đang "đợi"), `u11.py` (N2: 20 lần báo HẾT vì `tru`, nhịp sau 17 lần vẫn HẾT trong khi hỏi mới thì CÓ), `u1.py` (N4: `kiem` giữ phím = (True, ''), nhả phím thì `vet_chong` = 480). Ra đúng như báo cáo. N3 và N5 nhận theo báo cáo (N5 đo lúc máy bận: phải đo lại lúc rảnh). Script người soi chép về `do_dac/thu_nua_o/di_ray/soi2/`.

| # | Phán | Xử lý |
|---|---|---|
| N1 | ĐÚNG | trễ phím / khựng 45 ms không được biến thành ĐỢI; sân trống thì phải ra phím ngay. Sửa trước tiên (ảnh hưởng cả số "% trên đường" lẫn dính) |
| N2 | ĐÚNG | HẾT LỐI do `tru` chỉ có hiệu lực trong đúng nhịp đó; nhịp sau hỏi lại, không chạy tuyến cứu |
| N3 | ĐÚNG | vật sắp mất gồm cả THÙNG trong tầm tia sắp nổ: xét cả hai sân như đã làm với bom. Người dựng não phải đưa danh sách thùng sắp vỡ vào `tu_san` nếu lịch của não không có |
| N4 | ĐÚNG | "đợi tại chỗ" lúc đang chạy phải tính quãng trôi khi nhả phím; `tt` không được là "co" nếu nhả phím là vào tia |
| N5 | ĐÚNG về cách tính trần; số phải đo lại | trần nút tính cho CẢ lần gọi API (không nhân theo số lần tìm bên trong); đo lại R2, R4, R6, R7 lúc máy rảnh |
| V1–V3 | ĐÚNG | sửa cùng lượt (là nghĩa API não dựa vào) |
| V4–V8, gợi ý | nhận | sửa nếu nhỏ; còn lại ghi nợ trong bàn giao |

**Cổng thêm:** bàn thử ngẫu nhiên phải báo thêm cột "bí mà tránh được" (tìm đủ thì có lối) = 0 ở lịch sớm 56 và 116 ms; có thùng vỡ trong bàn thử.
**Trận thật:** người soi đề nghị sửa xong 5 NẶNG rồi mới đánh. Claude chính quyết: LÔ 28 phải đợi sửa + soi lại. Riêng TRẬN TẬP 4 máy Cực khó bật ray (phòng khoá, không tính điểm) vẫn chạy ngay khi bước 1 nối não đóng được, để lộ sớm lỗi ghép mà bàn lọc không thấy; số của trận tập đó ghi rõ "ray còn N1–N5".
