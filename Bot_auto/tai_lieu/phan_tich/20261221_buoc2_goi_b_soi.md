# Soi gói B trước lô 11 · HLM36 · 7aa5caf so với 9d87ee7
Dòng tính theo bản mới trong nao_pro/ trừ khi ghi khác. Đo trên phòng giả. Các thử tắt từng nhánh chỉ thay trong bộ nhớ.
## 1. Giữ mạng — CHƯA
- **Đo được** Cảnh 060749 từ 62 s dính 66,055 tại (12,12). Tắt thả lệch vẫn dính. Bỏ luôn giữ sau Space vẫn dính. Không có lần đổi hướng do giữ chỗ ở cảnh này.
- Nới cửa (cua_pro.py:66–76) cho đặt múa (8,7) lệch (+13,6, −5) lúc 62,343 thay vì 62,376. Chỉ bỏ nới trước 63 s là hết cả dính lẫn bí. Chỉ bỏ nới từ 63 tới 64 s vẫn dính.
- _go_ranh đổi hướng chạy phải thành nhả tại (10,9) lúc 64,386 (nao_pro.py:1171–1182). Chặn riêng lần nhích này thì hết dính nhưng bí 66,386. Chặn lần nhích 65,679 vẫn dính. Hai thay đổi phối hợp làm lệch đường.
- **Đo được** Giữ có thể làm đứng lâu hơn tới 36 ms tính từ mẫu. Có duyệt đứng nhưng không thử lại ô khi đứng (nao_pro.py:1184–1192). Hạt 1012 có 2 nhịp bị giữ.
- **Lỗ cũ còn nguyên** Dựng ô (7,6), tốc 10, lệch phải 15 px, giữ phải rồi nhả. bom_chac báo không chắc, duyet_don vẫn cho đặt theo ô cũ. Cửa chỉ hỏi thước khi hộp bác. Dự báo tính trượt nhưng không loại hẳn tư thế trượt (cua_pro.py:71–86,212–224, nao/cua.py:94–102). Chưa thấy sai ô thật ở bản này.
- **Đạt một phần** Dùng hình mình, cộng hợp ô tia (nao/viec.py:185, nua_o.py:73–87). Thử chữ thập tại (+19,+16), tốc 334 px/s, chồng 255, xấu nhất theo thước 315, lệch cả hai trục −4 px thành 359. Thước bỏ góc sai số. Đây là ca dựng cho thước chung.
- Điểm đáp thử ở y giả định +12,5. Lối thật dùng san.doan và ngưỡng sân, chưa xét đủ biên thước tại y thật (nao_pro.py:1226–1227, nua_o.py:116–131).
## 2. Thả lệch — LO
- **Đạt** Quả nhận diện lệch vẫn qua duyet_don, rút, xét khiên, bịt lối và thử máy đặt gần (vong_noi.py:189–192,233–248, nao_pro.py:1122–1137). duyet_no là cửa món, không nằm trên đường nối cũ lẫn mới (mon_danh.py:181,197,226). Chưa bắt buộc có đường dự phòng độc lập với góc.
- **Đo lại** Bàn tay ô 112, bật bấm trước 304 ms, tắt 362 ms. Thiếu ô đáp bấm thường trước 396 ms, tốc 6 trước 445 ms, đổi 10 → 9 trước nổ 800 ms thì bấm thường trước 396 ms (kiem_pro.py:105–161).
- **Lo** Ở mẫu quyết định, quả lệch cần ≥290 ms, đợi tới 300 ms nếu dư. Cửa thường có thể bấm từ 280 ms. Mốc 0,21 cho bấm sớm hơn 10 ms so với w_min 0,20 khi cùng dư. Chưa trừ mẫu → phím nên không bảo đảm ≥290 ms lúc gửi (vong_noi.py:235–243, nua_o.py:31–32).
- _lech_chon chặn thiếu ô, tốc <230 px/s, mới đổi tốc trong 1 s. Nhưng _lech_dau_nhip có thể bật lại lối cũ trước khi xét lại. Nhịp nhẹ trước Space gọi _dat thẳng. Chưa có chốt 12 ms (nao_pro.py:178,251–260,1198–1239).
## 3. Ô chốt sau phím — LO
- Bảng A, 11.563 lần ghép. 27 sai ô ở mẫu trước Space. 23/27 có ô đúng tại ít nhất một mẫu gần các mốc 0, 5, …, 30 ms. Lọc sạch còn 17/10.750, cả 17 khớp ít nhất một mốc. Trong 1.535 lần ngày 21/12 có 2 ca, đều khớp ở +15 ms.
- 4 ca không khớp cửa sổ gồm 091251 trễ 305–686 ms và 232433 giây 150,417 ghép ID đáng ngờ. Chưa đủ bác giả thuyết hoặc xác nhận 30 ms là trần. Chính nua_o.py:11–13 có 1/55 qua ranh nhóm 30–40 ms vẫn đổi ô. kiem_pro.py:140 và do/canh.py:184 chốt ngay lúc bấm, chưa thử trôi sau phím.
## 4. Tác dụng phụ — CHƯA
- **Đo được** Kết quả 0149 → 0815 trên 187 cảnh, số bom 781 → 789, gốc múa nổ 231 → 244, vòng bỏ chưa thả 417 → 425. Chưa suy ra farm tăng. Quả cuối ≤350 ms theo từng trận (do/canh.py:152–153,211).
|232433|060434|232748|060749|Tổng|
|---|---|---|---|---|
|13/20 → 11/24|14/25 → 13/25|13/21 → 9/16|20/28 → 17/26|60/94 → 50/91|

- Tự chạy lại 42 cảnh 060749, đúng 17/26. 44 lần đặt nhờ nới ranh, 50 nhịp chỉnh hướng, 1 nhịp giữ chỗ. Có 13 cảnh thử ra góc, **0 lần thả được ghi là lệch**. Cảnh 41 s, bật ra 374 ms, tắt ra 340. Cảnh 47 s, bật mất cả cụm, tắt còn 315 ms, nền có 315 và 299 ms.
- Cảnh 104 s khác cảnh dính. Bốn gốc múa đều qua nhờ nới. Nhích tại (10,11) lúc 105,200–105,208, đặt 105,214. Bí 107,906 tại (9,11) trên đường lên (9,10). Tắt riêng nới hoặc nhích đều hết. Tắt riêng giữ hoặc thả lệch vẫn bí.
- Hạt 1012, đồng hồ giả 15 µs mỗi lần hỏi giờ, đặt (4,5) lúc 16,127, #17 chặn sau lưng. Báo hết đường 16,24 s tại (4,4), chọn nhảy sang (6,4), không dính (dien_tap.py:42,83–87, nao_pro.py:950–960). Không bấm lệch. Tắt riêng nhích vẫn bí. Tắt riêng nới, giữ hoặc thả lệch đều hết bí. Cả ba làm đổi đường từ trước, chưa quy riêng cho một nhánh.
## 5. Sự kiện — CHƯA
- nao_pro.py:1262–1283 nhận cả bom máy trong 200 ms đầu, lệch tới 100 ms vẫn tính cùng nổ. Thiếu ID bom con và gốc trên log, giờ gửi Space thật, trạng thái chưa rõ khi hết trận. Dính thiếu mất thú. Ghi cả lúc vào, bỏ góc và lý do, kể cả khi cuối cùng đặt thường.
- pro_go_ranh:dat dùng cờ gộp cả nhịp và hướng cũ. Nhích chỉ ghi sau quãng im >1 s, chưa có số nhịp giữ hay kết quả ô thật (cua_pro.py:76, nao_pro.py:1165–1166,1181–1192).
<!-- DU -->
