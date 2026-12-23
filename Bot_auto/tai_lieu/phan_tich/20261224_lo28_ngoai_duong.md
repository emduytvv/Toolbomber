# Lô 28 (bản `1b89389`): 117 giây ngoài đường nâng cao đi đâu · 24/12/2026 · agent Opus high (chỉ đọc, không sửa code)
- **Trận thật:** 020128, 020441, 020722; 381,0 s pha đánh. Tính lại từng mẫu bằng chính các hàm của `cham/do_ray.py`; tổng ngoài đường 116,66 s, khớp thước.
- **Phát lại:** để biết ray đang chạy đoạn tuyến loại nào, tôi chạy não `1b89389` trên bàn cảnh, 91 cảnh dài 4 s, 324 s ray lái. Phát lại KHÔNG đi đúng từng bước như trận thật, chỉ dùng để tìm nguyên nhân.
- Ray lái 334,8 s, ở trên đường 77 % (theo phần của thước). Bộ lái cũ lái 46,2 s, riêng lúc nối 32,6 s chỉ 14 %.

## 1. BẢNG GIÂY NGOÀI ĐƯỜNG THEO NGUYÊN NHÂN
| Nhóm | Khúc | Giây | % của 381 s | Đánh giá |
|---|---|---|---|---|
| **A. Được phép** | | **19,60** | **5,1** | |
| hai bên bị chặn + chân vào / ra + đường cụt | 60 | 12,28 | 3,2 | hợp quy tắc |
| cắt đúng một ô | 18 | 1,82 | 0,5 | hợp quy tắc |
| nhặt món, chạm / Đinh | 16 | 2,95 | 0,8 | hợp quy tắc |
| Bóng điều khiển, việc cần giữa ô, Đinh xịt | 15 | 2,55 | 0,7 | hợp quy tắc; Đinh xịt 0,57 s là uổng |
| **B. Bộ lái cũ lái** | 141 | **31,14** | **8,2** | |
| nối bom | 117 | 26,14 | 6,9 | chờ người dùng dạy |
| chạm máy, ngoài quãng được phép | 9 | 4,03 | 1,1 | bộ lái cũ chạy tới máy không theo vạch |
| Đinh, ném, đẩy, khác | 10 | 0,97 | 0,3 | bộ lái cũ |
| **C. Ray lái** | | **65,92** | **17,3** | |
| C1. Đã ở trong dải, thước chờ chạy đủ quãng mới đóng khúc | 354 | 6,46 | 1,7 | không phải lỗi đi |
| C2. Lệch dưới 6 px, trong 30 ms quanh chỗ rẽ / nhích | 442 | 17,54 | 4,6 | cái giá của mỗi lần rẽ |
| C3. Lệch dưới 6 px, không phải chỗ rẽ | 69 | 6,69 | 1,8 | một phần VÔ LÝ, xem mục 3 |
| C4. Ô đang đứng cháy trong 0,4 s | 30 | 2,24 | 0,6 | hợp quy tắc (chạy thoát) |
| C5a. Đứng / lắc giữa ô, có vạch nối liền cùng hướng | 76 | 6,33 | 1,7 | **VÔ LÝ** |
| C5b. Đứng / lắc giữa ô, vạch cụt một đầu | 43 | 3,16 | 0,8 | vô lý nếu chỉ đứng đợi |
| C5c. Đứng / lắc, không có vạch cùng hướng | 15 | 4,62 | 1,2 | đa số là hành lang sát mép bản đồ, hợp quy tắc; dở ở chỗ chọn vào đó đợi |
| C6. Cắt một ô ở giao điểm thiếu ô, thước không công nhận | 19 | 1,36 | 0,4 | hợp quy tắc, cắt chưa gọn |
| C7. Vừa nhận lái dưới 0,25 s | 97 | 3,55 | 0,9 | phải có một ít; do nối để thân ở giữa ô |
| C8. Vừa thả bom dưới 0,25 s | 27 | 1,73 | 0,5 | đang lên vạch |
| C9a. Chạy giữa ô, có vạch nối liền cùng hướng | 86 | 6,72 | 1,8 | **VÔ LÝ** |
| C9b. Chạy giữa ô, vạch cụt | 55 | 4,48 | 1,2 | được phép nếu là đường cụt thật |
| C9c. Chạy giữa ô, không có vạch cùng hướng | 26 | 1,03 | 0,3 | hợp quy tắc |
| **Tổng** | | **116,66** | **30,6** | |

Một khúc có thể góp vào nhiều hàng nên cột "Khúc" không cộng được. "Cắt dài quá" và "sang ô thứ hai" của thước (3,4 s) đã chia vào các hàng C theo việc bot làm ở từng lúc. "Vạch nối liền" = hai giao điểm hai đầu đều đủ 4 ô; gồm cả vạch dưới của hàng trên (phải vòng ~31 px), loại này chiếm 2,1 s ở C5a và 1,7 s ở C9a.

## 2. CÁC NHÓM VÔ LÝ, XẾP THEO GIÂY
Số "tăng tối đa" = coi như toàn bộ giây của nhóm chuyển lên vạch; thực tế sẽ ít hơn.

80. **Mỗi lần rẽ mất ~11 ms ngoài dải (C2, 17,5 s)**
   - Ray đổi trục khoảng 2.000 lần trong 335 s, ~6 lần mỗi giây. Lúc vào đường ngang, ~40 % lần rơi lệch từ 3 px trở lên; vào đường dọc ~29 %.
   - Theo code, `lai_ray.py` `_re_luc_nay` / `_doi_luc_nay` đã chọn lúc bấm theo xác suất trễ phím, nên phần lệch này nhiều khả năng do trễ phím chứ không do ngắm sai (chưa đo riêng).
   - **Sửa:** không vá tay lái. Bớt số lần rẽ (81, 82, đích đổi qua lại). Bớt được 1/3 thì tăng ~1,5 điểm.
81. **Lệnh "lên vạch" tự cãi nhau, thân lắc giữa ô (C5a, 6,3 s)** | ray.py:1472–1480, 1650; lai_ray.py:205
   - Ví dụ 1: 020441 giây 121,8–122,9, ô (13,8), lắc ngang 0,9 s. Lẽ ra lên vạch phải (cách 6–14 px) hoặc vạch trái.
   - Ví dụ 2: 020441 giây 58,5, ô (10,8), 1,0 s, đang farm. Lẽ ra đợi ở vạch dưới của ô (cách 8,5 px).
   - Ví dụ 3: 020722 giây 125,7, ô (10,4), 0,8 s. Lẽ ra đợi ở vạch dưới của hàng 3, hoặc vạch trái / phải của ô (hai ô bên đều trống).
   - **Nguyên nhân, đã dựng lại đúng ở ví dụ 1:** `_len_vach` chọn lại vạch ở mỗi nhịp. Ở lệch +3 px nó bảo sang phải (`vet_chong` 277). Tới +6 px thì cũng phím đó bị bác (317 px², ngưỡng 316) nên nó đổi sang trái; về +3 px lại đổi sang phải. Lặp tới hết giờ đợi. Vạch phải vẫn yên: `vet_chong` tính giữ phím ~58 ms nên coi như chạy lố qua vạch.
   - Ví dụ 2 và 3 chưa dựng lại đúng được (phát lại đi hướng khác), nên chưa chắc cùng nguyên nhân.
   - **Sửa:** chọn một vạch cho cả lượt đợi, giữ tới khi lên tới nơi. Khi hỏi `vet_chong` cho lệnh lên vạch thì chỉ tính tới chỗ dừng ở vạch. Tăng tối đa 1,7 điểm.
82. **Tuyến tính lại lúc thân đang ở giữa ô rồi chạy tiếp ở giữa ô (C9a, 6,7 s; dính cả C7, C8)** | ray.py `_bat_dau` (từ dòng 894), `_khan` 872, 1442
   - Ví dụ 1: 020128 giây 87,2, ô (4,10), 0,5 s, đang múa. Lẽ ra chạy vạch trái (giữa cột 3 và 4).
   - Ví dụ 2: 020722 giây 47,6, chạy ngang từ ô (9,2) tới (11,2). Lẽ ra chạy vạch dưới của hàng 1 (phải vòng ~31 px).
   - Ví dụ 3: 020441 giây 54,7, từ ô (6,10) sang (5,10). Lẽ ra chạy vạch dưới của hàng 10.
   - **Nguyên nhân (phát lại):** ~16 s trong 73 s ngoài đường là "đoạn đầu tuyến", 13 s ở bậc 0 tức KHÔNG gấp. Ở ví dụ 1, việc nhảy múa ↔ chờ và đích là chính ô đang đứng, nên tuyến bị tính lại liên tục ngay giữa ô.
   - `_khan` (chạy thẳng sang ô kề rồi mới lên vạch) sinh ra cho lúc sát giờ, nhưng dòng 1442 cho dùng cả ở bậc 0: ~1,2 s.
   - **Sửa:** đang ở giữa ô và không gấp thì đoạn đầu phải lên vạch GẦN NHẤT của ô mình rồi mới theo đích; đang lên thì không đổi vạch vì đích đổi. `_khan` chỉ mở khi bậc 0 không có tuyến nào khác. Tăng tối đa 1,8 điểm, thêm ~0,7 từ C7 / C8.
83. **Lệch vạch mà không kéo về lúc đang đợi (C3, phần thật ~4 s)** | lai_ray.py:199–222
   - Ví dụ: 020722 giây 92,3 (lệch xuống 12,0 px qua 4 ô, 0,7 s); 020722 giây 142,2, ô (9,10), lệch 13 px, 0,5 s. Vạch đúng là 8,5 px.
   - Phát lại: nhiều nhịp đang đợi không hỏi tới `_bam_vach`; trong code, `_tuan` và nhịp bắt đầu lùi trả phím thẳng. Ray cũng coi lệch tới 3,5 px so với đường ngang là "đang trên vạch" (`_truc_duong`), rộng hơn dải 2,3 px.
   - **Sửa:** trong lúc đợi còn dư giờ thì kéo về vạch trước. Tăng ~0,5–1 điểm.
84. **Cắt ở giao điểm thiếu ô: ray đúng luật, thước chỉ nhận 1,8 s**
   - Phát lại có ~12 s ray chạy "khúc cắt", luôn ở giao điểm mà `phai_cat` nói không rẽ được. Trận thật tôi chỉ tìm thêm được 1,4 s (C6) là cắt gọn một ô.
   - Phần còn lại dính liền với đoạn khác (cắt xong đổi đích, cắt ngay sau khi lên vạch) nên thước gọi là "bỏ đường đi giữa ô". Chưa tách được bao nhiêu giây là oan.
85. **Vào lại đúng đoạn cũ (41 khúc)** Khúc dài nhất là 020128 giây 37,8–40,8, 3,0 s: bot đợi trong hành lang ô (12,0) sát mép trên. Hợp quy tắc rời đường, nhưng không nên chọn chỗ đó để đợi.
86. **Bộ lái cũ lúc nối: 26,1 s (6,9 điểm).** Chờ người dùng dạy. Lúc chạm máy cũng mất thêm 4,0 s vì không đi theo vạch.

## 3. "LỆCH SONG SONG 0–6 PX" (38 s)
- Ray 30,2 s, bộ lái cũ 7,8 s. Phần của ray: chạy ngang lệch lên phía giữa ô 13,9 s, ngang lệch xuống quá vạch 8,8 s, dọc lệch vào giữa ô 5,8 s, đứng 1,7 s.
- 22,3 s trong 30,2 s nằm trong 30 ms quanh một lần đổi trục; chỉ 3,8 s cách chỗ rẽ hơn 120 ms. Tức đa số là lúc rẽ, KHÔNG phải ray chạy lệch đều.
- **Vạch của ray và dải của thước khớp nhau:** ray 17 ± 2,5 và 8,5 ± 2,3; thước 14,5–20 và 6,2–10,8. Không phải lệch định nghĩa.
- 87. **NHƯNG THƯỚC CÓ LỖI SỐ THỰC Ở MÉP (việc của Claude chính)** | `cham/do_ray.py` `vach`, `lech_song`, `duong_cua`. Thân đứng đúng mép 6,2 px thì máy tính ra 6,199999999999989 nên bị tính là ngoài. Mép dọc 20 đã có cộng 0,01, mép 6,2 / 10,8 / 14,5 thì chưa.
   - Lô 28 mất oan 3,72 s: số đúng là **69,7 %, không phải 68,7 %**. Sửa thì phải đo lại số nền lô 26, 27.

## 4. LỖI PHỤ GẶP TRÊN ĐƯỜNG
88. `nao/doc.py:92` coi mọi dòng có khoá "phim" là phím bấm, nhưng sự kiện `ray_qua_cua` cũng có khoá đó (số nguyên). Trận 020722 không phát lại được (TypeError). Sửa: thêm điều kiện dòng không có khoá "sk".

## 5. CHƯA CHẮC
- Phát lại chỉ dựng đúng ví dụ 1 của mục 81. Các ví dụ khác lấy vị trí từ trận thật, nguyên nhân suy từ nhóm phát lại.
- Các mức tăng không cộng thẳng với nhau được. Ước chừng sửa 81, 82, 83 và thước: từ 68,7 lên khoảng 72–74 %, chưa kể nối.

## TÓM TẮT 5 Ý CHO NGƯỜI CHƠI
1. Lô 28 ở trên đường nâng cao 68,7 % (đúng ra 69,7 %, thước đếm thiếu 1 điểm ở mép).
2. Chỗ mất nhiều nhất là lúc nối bom: 26 giây, vì nối vẫn do cách lái cũ, đợi bạn dạy.
3. Vô lý rõ nhất: bot đứng lắc giữa ô dù vạch ngay bên cạnh an toàn, vì mỗi lần sắp lên vạch nó lại đổi ý. Đã dựng lại được lỗi này ở một chỗ, các chỗ khác còn phải kiểm.
4. Vô lý thứ hai: đang ở giữa ô mà đổi ý định thì chạy luôn giữa ô, không lên vạch gần nhất trước.
5. Phần còn lại chủ yếu là lúc rẽ: mỗi lần rẽ lệch vạch một chút, bot lại rẽ ~6 lần mỗi giây. Bớt rẽ thừa thì số này tự giảm.
