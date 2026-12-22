# HLM36 · Soi d54584d → 01abf5a · 22/12/2026
Dòng mã tính từ Bot_auto ở 01abf5a. Đối chiếu CHOT.md:163,166–168,181–186 và do_dac/SO_DO.md:211–220.
## 1. Khiên chủ động và cứu mạng
1. ĐẠT | nao_pro/mon_danh.py:60–65,711–719,1056–1083 và nao_pro/lap_don.py:242 | Chỉ 2 chỗ hỏi du_khien. Bật cờ thì cả hai chỉ nhận khiên sẵn cho đòn đứng. Không có lệnh nối khiên giữa đòn.
2. ĐẠT | nao_pro/mon_danh.py:333–335,659–675,1173–1178 và nao_pro/nao_pro.py:206–211,1091–1102 | Kíp kẹt >2 s có thể bật khiên để kích bóng riêng. Lao chạm và cứu khi hết đường còn nguyên. Khi lướt trả lệnh thì chưa qua cứu. Khi bỏ đòn, tia sắp tới <0,5 s vẫn có thể tốn khiên cứu, kể cả tia mình. Thử tia tới sau 0,20 s vẫn bấm shield.
2a. NẶNG | tai_lieu/ban_giao/dinh_khong_khien_ban_giao.md:67 và nao_pro/mon_danh.py:663–666 | Thước “thiếu lao và cứu” sẽ đếm nhầm khiên kíp thành khiên Đinh. Bàn kíp báo kẹt ở 1,25 s, bấm khiên ở 2,05 s dù cửa bác kích. Không kèm lao/cứu. Ghi lý do tại lệnh khiên. Lô cũ có 29 lần bấm, 4 lao, 1 cứu, 23 đi với Đinh, 1 mở rồi bỏ.
## 2. Khiên sẵn
3. ĐẠT | nao_pro/cua_pro.py:64–67,268–273,441–449 và nao_pro/mon_danh.py:1065–1082 | >1,85 s chỉ để mở. Đã trừ 0,12 s. Bấm Đinh cần >1,60 s. Chờ thấy Đinh cần ≥1,45 s. Space cần ≥1 s và đường sống. Thiếu thì bỏ, không gia hạn.
4. VỪA | nao_pro/mon_danh.py:1059,1069–1078 và nao/so_do.json:7 | 35 cú nổ lô 21–24, Space → mất Đinh tối đa 0,123 s. Cộng tia an toàn 0,85 s còn dư 27 ms ở ngưỡng thả. Không bảo đảm mọi độ trễ.
Bàn tay ô 97 mở 1,86 s, bấm sau 240 ms. Hiện sau 90 ms thì thả khi còn 1,52 s. Hiện sau 175 ms còn 1,445 s thì bỏ dù vượt ngưỡng thả. Thử bỏ ở 180 ms rồi nhận ở 420 ms, không ghi dọn. Nên giữ ô chờ xác nhận và duyệt lại theo ngưỡng thả khi đã hiện.
## 3. Đợi nhịp
5. VỪA | mon/don_no.py:212,223–235 và nao_pro/nao_pro.py:265–270 | Chỉ đếm lúc còn thô và được duyệt. Thử 26 ms rồi 14 × 5 ms, bác 13 nhịp giữa. Vẫn bấm ở 96 ms, đã đợi 70 ms, bộ đếm vẫn 1. Kiểm cả hai hạn mỗi nhịp trước bấm. Giữ hạn chung 0,9 s.
6. VỪA | mon/don_no.py:192–205,224–235 và nao_pro/mon_danh.py:105,433–451 | Mở lại đặt đúng 0 và None. Lệch ngang 10 px vẫn trong cửa 11 px nhưng bị ra lệnh đi ngược vì quá 9 px. Lệch 0 thì nhả. Có kiểm lại ô, tư thế, suất, đường và địch. Cần chờ hết trớn ngang.
6a. NẶNG | nao_pro/mon_danh.py:421–425,438–451 và mon/don_no.py:178–188 | Sau 26 + 5 ms, thử riêng Keo ở ô 97 dưới chân, Keo ở 98 bên phải hoặc Bẫy chuột ở 113. Cả 3 vẫn bấm khi máy ở ngõ cụt (7,2), dù xet_luot bác hướng phải. Chỉ gọi lại xet_luot cho hướng dự phòng. Phải xét lại cả hướng chính trước bấm, tránh xịt hoặc mắc bẫy.
7. ĐẠT | nao_boss_moi/nao_boss.py:42,113 và mon/don_no.py:129–132,195,231 | Boss tạo Dinh riêng. Không đặt doi_nhip. L4 bỏ ngay ở 30 ms. Chạy nao_boss_moi/kiem_boss.py:194–417 được 59 ĐẠT, 0 SAI.
8. NẶNG | mon/don_no.py:210,239–242 và nao_pro/kiem_luot.py:22–38 | 900 ca dùng khoảng thời gian giữa các mẫu `nguoi` trận thắng 122046. Tắt → bật đợi, nổ an toàn 786 → 854, dính 9 → 10, hao 1 → 1. Ca mới từ mẫu thứ 8384 (107,143 s), v=319,68, lệch (8,0), trễ phím 1 nhịp, nổ 39 ms.
Dựng thêm máy ở ngõ cụt (5,2), mình ở (5,5) chạy phải. Qua cả canh địch và cửa pro. Tắt thì bỏ. Bật thì bấm Đinh ở 380 ms, Space ở 543 ms. Đã quay trái từ +18,22 về +10,26 px nhưng lần đi phải cách 24,9 ms vẫn lọt cửa 25 ms. Chồng 363,35 >316 px² mà kết quả vẫn “an”. Xoá t_x khi quay đầu. Chỉ Space nếu mẫu mới đang đi ra và đã hết trớn ngược.
## 4. Khoá riêng
9. ĐẠT | nao_pro/nao_pro.py:270–276, mon/don_no.py:87–90,234–237 và nao_pro/mon_danh.py:338–353,478 | Cùng đòn, đã xếp phím thì giữ t_pin qua cả lúc bỏ. Chỉ xoá khi xếp thất bại. Dọn cũng đặt t_pin. Thử hiện sau 144 ms, túi vẫn 3, bỏ sau 1,3 s vẫn khoá chung. Lô cũ hiện trễ nhất 144 ms, trừ túi trễ nhất 332 ms.
9a. VỪA | mon/don_no.py:89,192,225–242 và nao_pro/nao_pro.py:267–276 | Đinh hiện giữa lúc đợi mà chưa tự bấm đòn này thì t_pin vẫn None. Thử ô 97, ép bác đường sau 15 ms. Không ghi sót, chỉ khoá Đinh 0,6 s. Sau 150 ms ô 98 đã bấm kíp, có thể làm chậm dọn. Tách cờ đã thấy sàn khỏi giờ bấm. Không tự nhận Đinh lạ là của mình.
10. VỪA | nao_pro/nao_pro.py:262–274 và nao_pro/mon_danh.py:54,680,695 | Khoá chung cũ không đủ 0,6 s nếu có khiên. Ghi t_danh lùi 2,4 s nhưng chỉ đòi 0,45 s. R4 thêm khiên 2 s thì kíp bấm được sau 0,1 s, bỏ khiên thì bị chặn. Ô có Đinh đã thấy vẫn chặn kíp. Đặt hạn tuyệt đối sau bấm, kể cả nhánh ngắt. Tách cứu mạng.
## 5. Đinh sót và trận thắng
11. GỢI Ý | cham/bang_diem.py:333–338,553–593,723 và tai_lieu/ban_giao/dinh_khong_khien_ban_giao.md:62,87–93 | Đếm lại 12 trận. 37 phím, 36 trừ túi, 35 nổ. Lướt sót 1/14 phím (1/13 đã tiêu), bật khiên 0/23. Giả sử đổi 23 cú sang lướt và giữ tỉ lệ cũ, số Đinh lướt đã tiêu tăng từ 13 lên 36 (×2,77), kỳ vọng thêm 1,77 cái/12 trận. Không suy được mức tăng thật từ 1 ca.
Thắng 4/12. Trận 122709 bấm 4, tiêu 3, lần 41,40 s không lên. Trận 122046 thắng giây 172,91 mà bỏ 6/7 lần mở lướt, 4 do nhịp thô. Trận 130210 thắng giây 160,54 vẫn hụt Đinh kèm khiên ở 29,266. Kiểu khiên trúng 21/23, lướt 10/13. Cần chấm cả thời gian thắng và món phí.
Đếm lại 10 cặp diễn tập nhịp 122046 của bàn giao. Bật chung đợi và khoá riêng, bỏ do nhịp 19 → 3, Đinh xong 24 → 25, kíp 20 → 24, Phi tiêu 0 → 0. Không thấy sót. nao_pro/dien_tap.py:83–94 cố định trễ nổ 65 ms, không thử được ca 8.
12. VỪA | nao_pro/mon_danh.py:398–407,462–479,546–552,673–678,710 | 125856 có 3 lần mở thật. Đinh ô 169 hiện 56,834 s, sót 123,28 s. Dựng lại với tho.bay, lúc 56,792 s có bom chặn trái, cửa đổi phải được. Từ 58 s, 36/36 mẫu trên ô mở dọn được khi thử riêng, không có lịch nối. Lần cuối 104,601 s.
Dọn phụ thuộc đi ngang, còn địch và không bận. Một Đinh bất kỳ vẫn chặn mọi lần mở lướt mới. Bỏ trước khi thấy rồi nhận trễ 1,1 s thì mất dấu dọn. Giữ ô chờ tới khi đối chiếu túi và sàn. Ưu tiên quay lại khi có lối an toàn.
## 6. Đột biến trong bộ nhớ
13. VỪA | nao_pro/kiem_pro.py:2972–3004,3115–3117 | Chạy lại 317 ĐẠT, 0 SAI. Cho bật khiên lại thì K1/K6 SAI. K1 vấp kq=None khi có buoc. K2/K4/K5 bắt mất khiên sẵn, mất lướt, mất kíp. Hạ ngưỡng mở xuống 1,1 s hoặc chặn cứu vẫn lọt. Thêm bàn có kq quanh 1,85 s, sau bấm và cứu.
14. NẶNG | nao_pro/kiem_pro.py:3019–3048 | Bỏ đợi thì L1–L3 SAI. L4 bắt mất mặc định. L1 chỉ lặp 5 khoảng, trễ phím 1 nhịp, 234 → 300 nổ đúng. Ngắt cờ pro, bỏ hạn giây, bỏ đặt lại, chỉ chờ 1 nhịp hoặc bỏ kiểm chot đều lọt. L3 dùng 30 → 5 ms, dt còn 24 ms vẫn thô nên tự chặn. Dùng 26 → 5 ms, thêm ca 8 và mở lại trên cùng đối tượng.
15. VỪA | nao_pro/kiem_pro.py:3061–3085 | Khoá chung hết thì R1/R2 SAI. Ép bật thì R3 SAI. Luôn khoá riêng thì R4 SAI. R4 gọi bo trước khi vào hàm, sàn trống. Sửa 0,6 thành 0,12 s hoặc phân loại sai lúc Đinh hiện đều lọt. Thử 0,59/0,61 s với Đinh đến trễ và khiên sẵn.
## GẠT RA NGOÀI
- Không đánh game theo luật chỉ đọc. Chưa đo tỉ lệ sót, số khiên và giờ thắng thật ở 01abf5a.
- Mẫu 122046 chỉ cấp nhịp. Ca 4 và 10 giả định P đạt. Ca 6a, 8, 9a đã thử thêm với P do não tính. Không quy ca 8 thành lần dính thật.
- 125856 giữ quỹ đạo cũ. Không biết máy phản ứng ra sao sau khi đổi hướng hoặc dọn.
- Không tách ảnh hưởng hai cờ lên số món. Diễn tập cũ bật chung và máy đi giả lập. Chỉ đối chiếu kết quả đã ghi.
## KẾT LUẬN
**B. Giữ nhưng phải sửa thêm.** NẶNG 2a, 6a, 8, 14. Tách số khiên kíp. Xét lại lối chính, chặn Space khi đảo chiều và thêm ca bắt tự dính trước khi bật đợi. VỪA 4, 5, 6, 9a, 10, 12, 13, 15. Sửa chờ, khoá, theo dõi sàn và kiểm thử. Giữ cấm chủ động bật khiên.
<!-- DU -->

## Phán quyết Claude chính (22/12 ~23:55)
- 2a. ĐÚNG: ghi lý do ở mỗi lệnh khiên để đếm được. Giữ nhánh kíp kẹt (0/29 lần ở lô cũ).
- 4. ĐÚNG nhưng hiếm, chưa sửa (khiên sẵn: 0 cú trong 12 trận).
- 5, 6, 14. ĐÚNG, thuộc `luot_doi_nhip`: TẮT công tắc (lợi 24 → 25 cú, không đáng rủi ro), không vá. L1–L4 giữ, dựng với công tắc bật.
- 6a. ĐÚNG (đọc mon_danh.py `canh_luot` / `_loi_chac`: chỉ gọi xet_luot cho hướng dự phòng). Sửa cho cả khi tắt đợi nhịp.
- 8. ĐÚNG (đọc don_no.py `_nhip_luot`: t_x không xoá khi đảo chiều, cửa 25 ms chụp qua lúc quay đầu). Có sẵn từ bản gốc. Sửa, não boss giữ hành vi cũ.
- 9a. ĐÚNG, sửa. 10. ĐÚNG nhưng là nếp cũ, có khiên sẵn mới gặp: để sau.
- 12. ĐÚNG, sửa phần nhận trễ mất dấu dọn; phần ưu tiên quay lại dọn: để sau, xem số Đinh sót ở lô thật.
- 11. GỢI Ý: đưa vào bảng lô. 13, 15. ĐÚNG: thêm ca.
- Gạt ra ngoài: chưa đo ở trận thật. Phán: giữ ngoài, lô tới đo (số cú Đinh, sót, khiên bấm vì gì).
