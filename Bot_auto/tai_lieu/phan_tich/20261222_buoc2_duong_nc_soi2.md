# HLM36 · Đường nâng cao · Soi vòng 2 · 4f72369 → 7423c3f · Dòng trong nao_pro/, ô từ 0
## 1. Trôi, phanh, dải giữ · #5 và #16
**1 · duong_nc.py:88–128,131–151 | GỢI Ý.** So `_o_quet` và `_moc` với cực đại chồng trên hình chữ nhật và vùng nới sai số. 3.000 mẫu, 1.439 phải bác, 0 lệch. Thêm kiểm đúng lúc tia bật/tắt.
**2 · duong_nc.py:167–170,188–191,208–209 | GỢI Ý.** Chạy lại 060749 từ 62 và 152 s, mỗi cảnh 603 nhịp, dính 0, bí 0, chồng lớn nhất 160,63 và 127,09 px². Bản trước dính cả hai. Giữ hai cảnh. Đường đi đổi trước khi gặp tia cuối nên chưa suy ra an toàn mọi quỹ đạo.
**3 · duong_nc.py:108–128,166–170,189, nao_pro.py:1128–1134 | VỪA.** Dựng lại tốc 10, ô 97→112→127→142, 98 đang cháy còn 530 ms. Phím cũ phải, ở +10,8 và +16,14 đều trả trái, trước là phải và xuống. Đang dọc +17 vẫn xuống. Hết lỗi căn vào tia ở ca gốc.
Tia ngang, lệch xuống +9,61 với đích +11,5. Thước bác đúng (xấu nhất 329,06 px²). Nhưng hướng thường vẫn phải và qua duyet_di. Chồng tĩnh 204,48. Kiểm thêm hướng cuối khi trả về cách cũ.
**4 · duong_nc.py:111–123,134–143, nao_pro.py:1163–1169, mon/di_dung.py:41–46 | NẶNG.** Còn hở khi phím cũ bị kéo lệch. `_vet_lan` và `thoat_doc` tính phím cũ đi thẳng. `truot(h)` chỉ hỏi hướng mới có trượt tiếp. Dựng tốc 319,68 px/s, ô 97, x=317, y=256, tia 98 đang cháy. Cây cho đi xuống 112→127→142.
Sau 12,5 ms ở y=260, bom bịt 112. Thử đích 52, cây mới lên 82→67→52. Cờ vẫn bật và cửa cho. Theo diem_truot, phím xuống còn ăn 28,5 ms kéo x tới 326,11. Chồng 195→331,66 px². 25 ms chỉ 314,88. Đây là nguy cơ mô phỏng.
Cùng đích 142, cây mới vòng trái qua 96, cửa vẫn cho, quãng trượt cũ y hệt. Lô 19 có 29 quả mới ở ô trước, 17 khi giữ phím dọc, 0/17 ở dải 15,3–18,6 px. Đưa cả đoạn trượt của phím cũ vào vùng quét và cửa thoát. Khi máy có thể bịt ô ngay trước mặt, thử trước khi đi sát tia.
## 2. Ô bị chặn · #6
**5 · duong_nc.py:160–164,202–205, nao_pro.py:1175–1189,1216–1219 | GỢI Ý.** Đạt 5/5 ca đứng 97 (+17,−1), lần lượt chặn 82/83/112/113/98 đều về trái. Bịt 112, 113, 127 hoặc 128 lúc đi dọc cũng bỏ làn. Giữ các ca này, thêm tình huống #4.
**6 · nao_pro.py:1196–1207,1128–1134, nao/duong.py:169,187–201 | VỪA.** Ép 896 tổ hợp lệch và vật cản với đường cũ, 628 lần lớp làn trả None, hướng cuối rỗng 0, trượt theo hướng mới 0, ngược hướng tiến 20 (ví dụ lệch −17,−10, bịt 98 và 112, đang phải trả trái). Đếm tới `_huong`.
Cố giữ đường qua 98 bị bịt, +8,5 xuống, bước 12 ms, lắc lên xuống, vẫn ở 97 sau 45 nhịp (0,54 s). Tính lại đường mỗi nhịp thì rời 97 sau 3 nhịp, chặn 112 rời sau 1. Chưa thấy kẹt với cây mới. Thử cả đổi đích và trôi khi đổi phím.
## 3. Rút dư thấp · #2
**7 · nao_pro.py:866–883,887–900 | GỢI Ý.** Hết lỗi trả sớm. Ca đề xuất 70 dư 76 ms, máy 116, đổi ngay 115→85 (kiem_pro.py:870). Thử máy với lối giữ khi giờ nổ ô mình còn 0–1,3 s và chưa đủ khiên. Còn bộ nhớ 40 ms, ưu tiên cùng bước 0,3 s. Tắt đường, hạt 20261221, đồng hồ 100, tái hiện 60/14.707 nhịp khác (9559f47504022e → b44b2e155c3869).
192205 nhịp 7851, giây 97,400 từ 127, đổi đích 185→114, dư 44,9→114,7 ms. Giữ 114 bốn nhịp rồi tới 153. Nhịp 12850, 158,392 từ 145, đích 192→159, dư 1,5→120,6 ms. Cùng sân giả có bom 147/148, đích 192 vẫn chỉ dư 1,5 ms.
Trong 60 nhịp, dư tăng 17, bằng 36, giảm 7. Thấp nhất 1,5→42,6 ms. Đổi hướng so nhịp liền trước 7→12 nhưng không đảo lối mỗi nhịp. Một phần lắc khi đã đổi sang múa 153 (97,693–97,734). Cùng sân giả lúc 97,400 cho 185 dư 55,8 ms, vẫn kém 114. Giữ hai đoạn để thử.
## 4. Tốc, khoảng mẫu, cờ · #7 và #9
**8 · nao_pro.py:1172–1181,1211–1223,1232–1243,1272–1276 | VỪA.** Chốt vào cột đạt ở 20 ms sau đổi tốc và mẫu 31 ms. +17 đang dọc được giữ. Còn lỗi cũ ở hàng. Vừa nhắm +8,5, mốc vào vẫn None. Mẫu sau dài 35 ms, thân mới +3, vẫn đi xuống vì nhớ đích. Xoá nhớ thì đi lên. Chỉ miễn khi trong dải và đang chạy ngang.
**9 · nao_pro.py:166,199,1104,1189,1220,1229 | GỢI Ý.** #9 hết lỗi lưu cờ từ nhịp trước. Xoá ngay đầu quyet trước các nhánh sớm. Cờ chỉ cho đường cột, kể cả lắc và thoát. Giữ ca nhịp nhẹ và thêm kiểm bằng cửa đặt thật.
## 5. Bác làn · phát lại 43.722 nhịp, cùng hạt và đồng hồ
**10 · nao_pro.py:1256–1276, duong_nc.py:160–170,181–191 | VỪA.** Đếm sự kiện pro_duong_khong đã lọc lặp. Cột cuối là số lần ghi vào làn.
| Trận | lich_no | hai_tia | het_lan | Vào |
|---|---:|---:|---:|---:|
|191851|165→195|39→68|167→198|78→55|
|192205|188→224|31→46|177→202|66→60|
|192520|164→181|38→50|130→149|64→58|
|Tổng|517→600|108→164|474→549|208→173|
Hai lượt chạy độc lập, chọn làn kể cả đang căn 3.504→2.071. Cách bom ≤2 ô Manhattan 1.685→1.056. So hai hàm trên cùng 10.834 lượt xét gần bom của bản mới (loại nhánh ngoài phạm vi và co_vong), 1.374→1.056 (12,7→9,7%). Trong 318 lượt mất, het_lan 140, lich_no 63, hai_tia 59. Vẫn chọn gần bom. Đo lúc ô mở lại trước khi nới.
## 6. Mười hai ca mới và kiểm chéo
**11 · kiem_pro.py:857–873,981–1062 | VỪA.** Chen và đường 20/32→32/32. 12 ca mới đều bắt khác biệt. Thử bỏ riêng từng phép trong bộ nhớ, 25/25 ca đường vẫn đạt khi bỏ kiểm trượt hướng mới, chỉ xét hai đầu thay _moc, bỏ bù đảo dọc hoặc xét từng ô riêng.
Dòng 1044 tự cộng diện tích bên ngoài. Riêng tia 113 đã đủ bác dọc quãng nên chưa chứng minh cộng hai hàng. Ca 1004 cho tia bắt đầu sau 530 ms. Ca 1050 dừng ở _huong_nc. Ca 1062 giả nhịp nhẹ. Thêm ca chỉ tổng mới vượt 316, tia đang cháy, trượt phím cũ và kiểm cả hướng sau cửa.
**12 · do/canh.py:116–120,131,145–146 | VỪA.** Cảnh 62 và 152 đều qua ở phim_tre=2. Với 3, cảnh 62 dính giây 65,921 tại 42 (480 px²), tắt doc hoặc sat_tia thì qua. Rẽ khác từ 62,719 nhưng khi dính đang nhặt. Bàn giả chỉ ghìm ở vật cản, không dựng trượt.
Bom máy 131 ô 87, pw=0 bị gán tầm 8, nổ 65,854. Bản ghi gốc mất bom khoảng 63,575, 33 mẫu tia ở 57 và 0 ở 42 trong cửa −150…+450 ms. Não ước tầm 2. Thử tầm 2 trong bộ nhớ, không đổi hướng trước mốc dính, qua 603 nhịp. Đánh dấu ca lệch tầm để kiểm riêng.
## GẠT RA NGOÀI
Ca #12 chưa quy cho làn vì bàn giả thay cả giờ nổ và tầm. Thân phát lại cố định nên chưa quy số lượt chọn thành số giây.
Chưa đo trượt khi bị chặn trong game. 28,5 ms là ngưỡng cấu hình, chưa có p95 riêng cho trượt.
## KẾT LUẬN
**(B) Giữ, phải sửa phát hiện 4 ở vòng này trước khi đánh.** Xét trượt phím cũ khi máy có thể bịt ô tới, thêm ca kiểm 331,66 px². Giữ sửa rút sau chen.
<!-- DU -->

## Phán quyết Claude chính (22/12 ~01:30)
1, 2, 5, 7, 9. Nhận: #2, #5, #6, #7 (cột), #9, #16 của vòng 1 đã hết ở ca gốc. Bộ lọc `kiem_nhanh/20261222_0113` mã 0: 187 cảnh dính 0, hết đường 0; bàn tay 213 / 0.
3. ĐÚNG, VỪA: trả về cách cũ thì hướng cuối không qua thước; chồng tĩnh 204 px², chưa dính. Hoãn sang vòng sau.
4. ĐÚNG về code (`_vet_lan`, `thoat_doc` coi phím cũ đi thẳng, không hỏi `diem_truot`), nhưng HẠ xuống VỪA, không chặn lô tập: cần cùng lúc (a) bom mới hiện ở ô ngay trước, (b) thân đang ở dải 15,3–18,6 px, (c) cột bên ĐANG cháy. Lô 19 có 17 quả hiện trước mặt lúc giữ phím dọc, 0 / 17 ở dải đó. Lô 20 ở phòng khoá, dính một lần chỉ mất một trận tập. Giá nếu sai: 1 lần dính, nhận ra ngay bằng `bang_diem` + dấu `pro_duong_*`. Sửa ở vòng kế, cùng ca kiểm 331,66 px². Đi rank thì PHẢI sửa trước.
6. ĐÚNG, VỪA: hoãn.
8. ĐÚNG, VỪA: đường hàng nhớ đích dù chưa vào dải. Sửa ở vòng kế.
10. ĐÚNG, đáng chú ý: sửa vòng 1 làm số lần vào làn 208 → 173, chọn gần bom 12,7 → 9,7 %. Xem số thật ở lô 20 rồi mới nới.
11, 12. Nhận, siết ca ở vòng kế.
**Quyết: đánh lô 20 với `7423c3f` (3 trận, phòng khoá, 4 máy Cực khó), rồi bàn với người dùng.**
