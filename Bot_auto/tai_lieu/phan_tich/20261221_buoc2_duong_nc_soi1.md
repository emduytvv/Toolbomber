# HLM36 · Bước 2 mở lại · Vòng 1 · c09abc6 → 7525d45 → 4f72369
## 1. Thả chen · dòng theo 4f72369, mặc định trong nao_pro/
**1 · nao_pro.py:1307,1321,1327,1353–1374 | ĐẠT cảnh gốc.** Cả ba nhánh đòn lẻ, farm, múa hỏi sau cửa cũ. 192205 phát lại 153,14 chen 102 bỏ vòng 104, 153,15 nhắm 115. Mẫu cũ vẫn sang 103 nên 153,38 vẫn bí. Bàn dựng đi theo não thoát qua 117→116→115.
**2 · nao_pro.py:854–876 | NẶNG.** Ca máy giả ở 116 (kiem_pro.py:851–856) vốn chọn 85. Ép đề xuất 70 có trong cây, dư 76 ms dưới mốc đổi 98 ms. Nhánh cũ 867 trả lối 115 dư 251 ms qua 116 trước khi thử máy thả. Đưa nhánh dư thấp xuống cùng phép thử máy như dòng 871. Chưa thấy dính.
**3 · nao_pro.py:1354–1372, cua_pro.py:309 | VỪA.** Ba trận phát lại c09abc6→7525d45, đếm pro_don farm 191→191, múa 264→264, bí 3→3. 184 chen, giữ vòng 152, bỏ 32, giữ lối 13, bác 0. Bật việc 1, 0/186 lệch trạng thái cửa sau thử (sân, cây, ô kề, ranh, trễ, giảm).
4f72369 chỉ thử lối ra từ ô nối giả định. So cây cùng điểm trước/sau thêm bom theo vong_noi.py:189, 18/152 lần giữ trễ, 15 vốn trễ. Ba lần mới trễ dưới đây ghi thời gian tới trước→sau và hạn, tính bằng giây.
191851 112,06 ô 162→101 (1,11→4,36, hạn 1,63), 192205 32,85 ô 129→82 (1,09→4,46, hạn 1,56), 192520 108,65 ô 104→149 (1,34→1,62, hạn 1,57). Xét cả đường tới, kể cả nhánh rơi ô kề (9/152 lần có thu_ke). Chưa quy thành mất 3 quả.
## 2. An toàn
**4 · duong_nc.py:77–102,112–120,134–135, cua_pro.py:231–248 | ĐẠT phần lịch.** Gom cả tia đang cháy, cắt ngang, lệch giờ và nổ lây đã biết tới hết quãng +0,6 s (đứng 1 s). Cộng các ô, có thể bác dư. Hàng dưới có lịch là bỏ. Có ca hai cột, thiếu hai hàng lệch giờ, cắt giữa bước và lây.
**5 · duong_nc.py:100–101,119, nao_pro.py:1186–1209 | NẶNG.** So thước ở đích làn. Dựng tốc 10, ô 97→112→127→142, tia 98 còn 530 ms, phím cũ phải. +10,8 đi phải, 16,7 ms sau +16,14 mới xuống. Cả hai qua duyet_di. Tắt sat_tia thì về trái ngay.
Dựng riêng tia ngang hàng mình. Lệch xuống +9,61 giữ làn 11,5 dù thước tại thân bác (xấu nhất 329 px²). Duyệt từ thân hiện tại qua cả quãng trôi, không chỉ dải đích.
**6 · nao_pro.py:1167–1177,1187–1192, mon/di_dung.py:29–47 | VỪA.** Đứng 97 lệch (+17,−1), bom 82, vẫn giữ lên. truot báo trượt phải, diem_toi sang 98, cửa cho vì 98 sạch. SO_DO.md:46–49 đo ép dọc ≥6 px trượt 2/2, ép ngang lệch xuống 82/83.
Nhánh thoát dọc chỉ đòi 2 ô bên mở, chặn 113 thì bỏ, chặn 128 vẫn xuống. Xét cả trượt và quãng phanh khi lắc, khi đi ngang gặp ô mới bịt và khi thoát. Tắt dung nếu chưa xét được.
**7 · duong_nc.py:72–74,95–96,112, nao_pro.py:1202–1203,1487 | VỪA.** Chặn bom đã thấy và Space chờ hiện ở làn bên. Máy vừa đặt chưa thấy còn hở. Chốt tốc 0,3 s chỉ ngang, mẫu >30 ms chỉ lúc vào ngang. Thiếu ca đổi tốc, hiện bom giữa bước. Chặn vào làn cả hai trục khi chưa ổn.
**8 · nao/viec.py:204–214, nao/cua.py:74–89, nao_pro.py:188–214,1146 | VỪA.** Hướng thường qua chống kẹt rồi duyet_di ở nửa/cuối bước, có lúc bỏ qua nua_o tại px thật. Thoát dùng San.doan, nhịp nhẹ không chọn lại làn, Đinh lướt và món lệch đi riêng, giữ mặt có thể ghi đè. Kiểm hướng cuối.
## 3. Ô bom
**9 · cua_pro.py:85–144, nao_pro.py:1107,1171,1198,1209 | VỪA.** Ô hình ⌊x/40⌋,⌊(y+4)/40⌋ đúng 11.536/11.563. Tiến ngang 15–<18 đổi cột 3/11 (SO_DO.md:211–213). Dựng chạy dọc +15,5/+17 qua cả 2 cửa, dự báo 97, vừa từ phải rẽ xuống hoặc +18,5 bị bác. Nới sat_ranh vẫn đòi bom_chac và xét lối.
Ba trận bật, 6 Space có cờ và qua nhờ thước, 17 nhịp có cờ vẫn báo sat_ranh. Chưa kết luận bác oan. Chạy ngang không gán cờ, nhịp nhẹ có thể dùng cờ cũ. Chạy phải lệch xuống 8,5/11,5, dx=0 chắc 97, dx=8 được duyệt cả khi phải thử 98, dx=15,5 bị bác. Sống ở cả hai ô chưa chắc đúng ô. Đặt lại cờ đầu nhịp, đòi chắc ô cho quả cần đúng đích.
**10 · mon_danh.py:501,535,910–914, lap_don.py:98, cua_pro.py:309–317,392–416 | VỪA.** Kíp và bom trên Đinh cần ≤15 px, đặt Đinh ≤12. 17 px chưa bấm được. Đinh lướt xét đường riêng. Nối dự tính tâm dịch 9 px, tới nơi duyệt lại (vong_noi.py:189,224–240).
nao_pro.py:335,526–537,676–686 vẫn ước từ tâm ô trước hoặc theo số bước. Sai 17 px tương đương 53 ms ở 320 px/s. Thử đổi trục trước món, đưa lệch thật vào ước lượng. Chưa xác nhận ô rơi trong game.
**4. Tắt công tắc · Đạt mẫu 192205.** **11 · duong_nc.py:55, nao_pro.py:1107,1130 | GỢI Ý.** Hạt 23107, đồng hồ não cố định. 14.707 bộ (hướng, Space, việc, đích, bác) của 7525d45 và bản mới tắt trùng đầu SHA256 b994fc021f5a8993. Bật aa4b8b65ddfe4bb8. Giữ mẫu này để kiểm hồi quy.
## 5. Farm và nhặt
**12 · duong_nc.py:81–84,118, nao_pro.py:1181,1207,1461–1471 | VỪA.** Cho tốn thêm 2 px theo cả quãng, không chờ căn riêng. Dựng farm 97→100 rồi xuống 115, lệch xuống 4–6 px thì chen phím xuống thay vì phải. 192205 trước 37 s đổi hướng 455→453, cả trận farm 69→69, 1 nhịp giữ chỗ sau Space trả hướng rỗng (tối đa 30 ms, trái ý giữ phím, có từ trước). So mốc 14 thùng với 37/42/41 s.
**13 · nao/duong.py:88–92, duong_nc.py:74, nao_pro.py:1181 | VỪA.** Có món cần phía trước thì về nhánh cũ, chưa ép về tâm (dựng +8,5 vẫn đi ngang). 13 MA_CAM cấm qua san.di lúc thường, kể cả ô vắt. Thiếu bán kính nhặt (bo_nho/TOAN_BO.md:257,266,293). Đo nhặt ở ±17 và ô kề trước khi tin.
## 6. Sức phân biệt của bộ kiểm
**14 · kiem_pro.py:809–876,898–961 | VỪA.** Chen 6/6, gốc 0/6. Chỉ ca 1 phân biệt bằng đường đi trên gốc. Ca 2 ép dư 0,5 s, 3 giả máy kiểm đích 10 nhịp đầu, 4–5 thử cửa riêng, 6 hốc giả trùng ô. Thêm ca phát hiện #2 với bom máy hiện trong mô phỏng và kiểm cả ô kề.
Đường 14/14. Vô hiệu riêng _huong_nc vẫn đạt 7/14 (ca 2, 3, 5, 8, 11, 13, 14). Ca tắt chỉ đối chiếu số gộp và việc gọi hàm, ca ngang và 3 ca tránh tia không buộc dùng làn, ca cuối tự bật cờ. Chạy bước 8,3 ms không va chạm, thiếu đồng hồ tia và cửa đi. Thêm #4–9 với phím cũ, thời điểm bom hiện và kiểm ô cuối.
## 7. Hai công tắc
**15 · nao_pro.py:1159–1160, kiem_pro.py:139–161,214–221 | VỪA.** Không tái hiện 4 lỗi ở 4f72369. co_vong=true vẫn 14/14 nửa ô, chỉ hỏng ca 4 đường vốn đòi tắt. Ba ca dùng chung một vết, ca 17 ms chỉ gán dt_mau. 8,3 ms cả hai nối ô 112 trước 321 ms.
Đổi bước mô phỏng sang 16,7 ms, tắt→bật bấm trước 373→490 ms, giả hiện sau 80 ms thành 293→410 ms, mất sát. 12,3 ms lại 489→317 ms. 0/10 lượt dính. Giữ false vì quỹ đạo trước việc nối làm đổi giờ tới dù nhánh nối không đổi.
**16 · nua_o.py:74–92, duong_nc.py:30–36 | NẶNG, cùng #5.** +17 ổn định chồng 195, trôi 3 thành 240. Lô 19 tốc 10, 942 lần ngang→dọc, trôi theo phím cũ sau 70 ms p50/p95 2,7/9,1 px. Ca #5 thêm 9,1 chồng 318,6 ≥316. Đây là thử biên, 0/942 bắt đầu ở +15,3…18,6. Trễ mạng 45 ms không phải trôi phím. Tắt sat_tia tới khi kiểm được.
## 8. Nhịp và log
**17 · nao_pro.py:1224–1244, do_dac/ghi.py:66–68,129 | GỢI Ý.** 192205 tắt→bật p50/p99 quyet 3,906/8,694→3,932/8,650 ms (+0,026/−0,044). Chưa thấy chậm rõ. 769/774/716 dòng bác. 192205 cả vào/ra 918 dòng, khoảng 102 KB trước nén. Ghi gzip có khoá, đo thêm p99 mẫu→phím.
**18 · nao_pro.py:1228,1240–1244 | VỪA.** Cùng làn nhưng ra khỏi dải vẫn giữ mốc vào, ghi trước cửa đi. Không cộng giây này làm thành tích. Đếm lại từ px thật theo cham/do_buoc2.py.
## GẠT RA NGOÀI
Không chạy game. Phát lại giữ quỹ đạo cũ, không đo được tăng thời gian trên đường, dính thật hay trễ ghi tới phím.
Chưa xác nhận nhặt ±17, trượt khi lắc dọc mới và ô chốt sau phím mới vì thiếu mẫu thật.
## KẾT LUẬN
**(B) Giữ nhưng phải sửa trước khi đánh.** Chặn #5/#16 (tạm tắt sat_tia), sửa #2 để luôn thử máy bịt lối sau chen, kiểm #6 với mô phỏng trượt hoặc tắt dnc.dung. Giữ co_vong=false.
<!-- DU -->

## Phán quyết Claude chính (22/12 ~00:55, đã mở code từng chỗ)
1. ĐÚNG (đạt), không phải lỗi.
2. ĐÚNG. nao_pro.py:861–864 trả về trước phần thử "máy thả bom ngay"; nhánh này có từ bản cũ, nhưng quả chen làm nó chạy nhiều hơn. Sửa: đi tiếp xuống phần thử máy như nhánh dưới.
3. ĐÚNG về cách kiểm (nhánh giữ vòng chỉ hỏi cửa từ ô nối, không hỏi đường từ chỗ thân đang đứng). 3 / 152 lần, chưa thấy hại: chưa sửa, ghi nợ cùng lỗi "vòng chết vẫn đuổi".
4. ĐÚNG (đạt). Thêm ca hai hàng lệch giờ.
5. ĐÚNG. lan_doc chỉ thử thước ở x đích, lan_ngang chỉ ở y đích, không thử chỗ thân đang ở và quãng trôi. Sửa ở đây.
6. ĐÚNG, và nặng hơn mức VỪA: diem_dung không hỏi ô TRÊN; dải lắc nằm ở nửa trên của ô nên ô trên bị chặn là ép vào vật cản lúc lệch 17 px, đúng tư thế bị trượt làn. Sửa.
7. ĐÚNG. toc_on chỉ có ở nhánh ngang. Sửa cho cả dọc.
8. ĐÚNG về mô tả; không phải đường tắt mới, trừ hướng cuối sau chống kẹt. Chỉ thêm kiểm cho hướng căn làn, không đổi nao/.
9. ĐÚNG một phần: nhịp nhẹ có thể dùng cờ tren_duong cũ. Sửa: xoá cờ đầu mỗi nhịp.
10. ĐÚNG: ở lệch 17 px thì kíp (<= 15) và Đinh (<= 12) không bấm được. Không sửa trong vòng này; ĐO ở lô (số cú món) vì đụng thẳng ý "đứng trên đường dễ dame hơn". Là việc đầu của gói gộp bước 2 + 3.
11. Gợi ý, nhận: giữ mẫu mã băm làm bài kiểm hồi quy.
12. ĐÚNG, nhẹ. Đo bằng mốc 14 thùng ở lô.
13. ĐÚNG: chưa có số nhặt ở lệch 17 px. Đo từ bản ghi có sẵn trước.
14. ĐÚNG. Siết ca, thêm ca cho 2, 5, 6, 7.
15. Nhận: 4 ca thả lệch không tái hiện lỗi; vướng là ca kiểm và giờ tới. co_vong giữ false vòng này, bàn với người dùng sau lô.
16. ĐÚNG về số, KHÔNG nhận cách sửa "tắt sat_tia": tắt là hễ cột bên sắp nổ thì bỏ đường, mất đúng cái lợi người dùng muốn ("C1 nổ hay C2 nổ cũng không ăn dame"). Sửa gốc theo 5; chỉ tắt nếu sửa xong vẫn không chứng minh được.
17–18. Gợi ý / ĐÚNG, không dùng số giây tự khai để chấm; cham/do_buoc2.py tính lại từ px thật.
Gạt ra ngoài: nhặt ±17, trượt khi lắc, ô chốt sau phím: giữ ngoài, vì chỉ trận thật mới đo được; giá nếu sai: hụt món hoặc rơi bom lệch ô, thấy được ngay ở lô.
Phát hiện thêm của Claude chính: ở lệch 17 px thân còn 285 px² trên cột MÌNH, thước bác từ 256, nên hễ cột mình sắp nổ là bot rời đường. Tức hiện mới né được cột bên, chưa né được cột mình như người dùng tả. Muốn né cả hai phải nhích tới 20 px (240 / 240) sau khi bom đã rơi. Bàn sau lô đầu.
