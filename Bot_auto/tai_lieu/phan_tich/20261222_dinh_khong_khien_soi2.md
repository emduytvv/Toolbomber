# HLM36 · Soi vòng 2 · aceb000 → 6f152de · 23/12/2026
## 1. Lưới 900 ca và Đinh sót
1. #8 ĐẠT phần đảo chiều | mon/don_no.py:218–225,253–257 và nao_pro/kiem_luot.py:18–38 | Lặp ca gốc j83 theo nhịp 122046, bật đợi. Space 543 → 659 ms, hết dính. Lưới tắt đợi dùng 13.548 mẫu người. Dính 9 → 1, cả 8 chuyển sang an toàn. Nổ an toàn 786 → 778. Cùng bỏ 104.
2. NẶNG, lỗi mới | mon/don_no.py:209–213,238,255–257 | Hao 1 → 17. Cả 16 ca mới đã tiêu Đinh, chưa Space, qua_lau sau 1,301–1,324 s. Lúc bản cũ thả, 14 ca đang lùi, 2 ca vừa chạy ra lại 6,0–6,4 ms, chưa đủ 20 ms. Đổi lệnh 31–70 lần. Sửa theo mục 3.
Cùng lỗi 2 | nao_pro/mon_danh.py:478–495,709–714,746 | Thêm cửa pro và máy kẹt (5,2). Cả 16 còn Đinh ngay dưới chân lúc bỏ. Cho dọn ngay một lần trên bàn yên, 16 mở, 10 nổ an toàn, 6 vẫn sót sau 2,60–2,64 s (j368,399,400,554,571,757). Còn Đinh thì không mở lướt mới.
3. NẶNG, còn dính | mon/don_no.py:211–213,223–224,255 | j674 trễ phím 2 nhịp. Nhả ở 80,4 ms. Space ở 107,4 ms khi lệch +6,76 px. Đến 124,7 ms vẫn đứng đó. Chồng 345,98 >316 px². Thử giữ lùi tới lệch ≤5 px rồi chạy ra, cần đúng phím 2 mẫu liền, giữ cửa 20 ms.
Thử cách 3 trong bộ nhớ được 795 an toàn, 104 bỏ, 1 hao cũ, 0 dính. Thêm 3.600 ca hai hướng lấy nhịp 8 trận khác, hao 81 → 0, dính 1 → 0. Riêng 1.800 ca nổ 35 ms, hao 6 → 2, dính 1 → 0. Cần duyệt an toàn cả đoạn lùi.
4. ĐẠT trên mẫu cũ | nao_pro/nao_pro.py:283–288 và mon/don_no.py:223–224 | 12 trận lô 21–24 có 14 lệnh lướt bấm Đinh. 12/12 lần Space cũ vẫn qua kiểm ngang mới, đi ra 1,4–8,1 px, đúng phím cả 2 mẫu. 122709 hụt 1. Chỉ 125856 sót ô 169 suốt 123,28 s.
## 2. Nhận trễ và khoá
5. #9a VỪA, còn sót nhánh | nao_pro/nao_pro.py:265–281 | Đinh lạ rồi mất thì bỏ. Cả khi tự bấm rồi thấy Đinh, khoá chung chặn ở 0,59 s, mở ở 0,61 s. Nhưng nếu sàn báo Đinh cùng nhịp trễ mạng 110 ms, thoát trước khi ghi thấy sàn. Kíp ô 98 bấm được sau 0,52 s. Gom các nhánh thoát về cùng chỗ khoá.
6. #12 ĐẠT từng lệnh | nao_pro/mon_danh.py:541–563,1095–1099 | Lướt nhận sàn sau bỏ 1,10 và 1,49 s, loại 1,51 s. Đảo thứ tự túi và sàn cũng đúng. Kiểu khiên nhận ở 0,24 s sau bỏ.
7. NẶNG, lỗi mới | nao_pro/mon_danh.py:358–362,551–562 | Hai lệnh lệch 1,078 s ở ô 97 rồi 98. Lệnh sau xoá lệnh trước chưa trừ túi. Cho túi 3 → 2 và Đinh 97 tới sau 20 ms, Đinh lạ 98 sau 80 ms. Bỏ đòn chỉ nhận 98, mất 97. Giữ cả hai lệnh, hoãn dọn khi chưa phân biệt được.
7a. NẶNG | nao_pro/mon_danh.py:494,543–549 và nao_pro/nao_pro.py:273–275 | Đang dọn, ô 97 mất Đinh ở 8 ms, hiện lại ở 88 ms. Vẫn Space ở 118 ms dù có Keo ô 98. Nếu đứng im tới quá hạn thì nhận lại 97 là của mình. Tách giờ mở dọn khỏi giờ bấm. Huỷ dọn khi Đinh mất.
8. VỪA | mon/don_no.py:181,251 và nao_pro/mon_danh.py:483–495,709–714 | Không tự chạy đi dọn. Đang trên ô, tia tới sau 0,80 s thì không mở. Khi an toàn, Đinh trễ 1,10 s đã nhận vẫn bị o_vua_hut chặn ở 3,90 s, 4,01 s mới mở. Gỡ cấm riêng cho ô đã xác nhận.
## 3. Bàn tay pro · 328 ca ĐẠT, 0 SAI · Đột biến trên 14 ca cũ và 12 ca mới ở nao_pro/kiem_pro.py:2963–3270
9. #6a NẶNG, chưa kín | nao_pro/mon_danh.py:412–418 và nao_pro/nao_pro.py:267–275 | Đúng 5/5 bàn thường. Lặp 26 + 5 ms có đợi, 3/3 bẫy gốc đều chặn hướng sai. Nhưng bỏ qua xet_luot hướng chính khi đã thấy sàn hoặc đã bấm. Keo 98 hoặc Bẫy chuột 113 vẫn lọt 4/4. Space lúc 38 ms với Đinh lạ, 123 ms với Đinh tự bấm. Duyệt lại bẫy trước Space.
10. #2a ĐẠT | nao_pro/mon_danh.py:355–357,700 và nao_pro/kiem_pro.py:3241–3269 | Đúng 5 lý do. Kíp kẹt 2,05 s gọi hai lần chỉ ghi một lệnh. Đột biến gán nhầm sang Đinh bị bắt. Đếm lệnh riêng với số túi trừ.
11. #13 VỪA | nao_pro/kiem_pro.py:3226–3248 và nao_pro/lap_don.py:242 | 1,84/1,85/1,86 s chỉ mở ở 1,86 s. Đột biến hạ ngưỡng mở xuống 1,1 s và tắt cứu đều SAI. Hạ riêng ở bộ chọn món vẫn lọt 26/26. Thử cùng ba mốc ở cả hai nơi.
12. #15 VỪA | nao_pro/kiem_pro.py:3165–3178,3216–3224 | Rút khoá riêng xuống 0,12 s hoặc bỏ kiểm thấy sàn đều SAI. Đổi sang khoá riêng khi đã bấm và đã thấy sàn vẫn lọt 26/26. Thêm ca bỏ sau 1,3 s rồi thử kíp lúc 0,59/0,61 s. Ca hiện có trả khiên về 0 trước khi hỏi khoá chung.
## GẠT RA NGOÀI
- Không đánh game theo luật. Chưa biết số sót thật của 6f152de. Lưới chỉ mượn nhịp. Lô cũ giữ nguyên quỹ đạo.
- Sàn không ghi chủ Đinh. Ca 7 giả định túi trừ cho lệnh trước sau 1,098 s, lô cũ tối đa 0,332 s. Ca 7a giả định có Đinh thay thế, chưa có trận xác nhận.
## KẾT LUẬN
**B. Giữ nhưng phải sửa thêm.** NẶNG 2, 3, 7, 7a, 9. VỪA 5, 8, 11, 12. Giữ chặn đảo chiều, thử cách 3 trước khi đánh lô.
<!-- DU -->

## Phán quyết Claude chính (23/12 ~00:17)
- 2, 3. ĐÚNG. Nhận cách 3 (giữ lùi tới lệch ≤ 5 px rồi chạy ra, đúng phím 2 mẫu liền, giữ cửa 20 ms; duyệt an toàn cả đoạn lùi).
- 5, 7a, 8, 9, 11, 12. ĐÚNG, sửa.
- 7. Giữ ngoài, không sửa: cần túi trừ trễ ~1,1 s, lô cũ trễ nhất 0,332 s. Giá nếu sai: sót 1 Đinh, hiếm.
- 1, 4, 6, 10 ĐẠT.
- Gạt ra ngoài: số sót thật → đếm ở lô.
