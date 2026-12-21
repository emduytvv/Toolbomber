# HLM36 · Soi trước lô 21 · 94bdb85 và 967476d · Dòng trong nao_pro/ trừ khi ghi khác
## 1. Space kích
1. cua_pro.py:331–364, mon_danh.py:553–563 | GỢI Ý | #3 hết trên 6 vết. Nạp lại byte 0x5c, so 94bdb85 với b0b6c33. 17/18 kíp kích đúng nhịp, chỉ 191851 #22 chậm 127→161 ms. Số kíp chưa kích khi ID mất giảm từ 8 ở e403f2a về 0. Giữ cửa riêng.
- 013149 #87 kích 29,76 (215 ms sau đặt). Ngay mẫu 29,833 có #88, bỏ lịch kích, vẫn thấy kíp #87 và giờ nổ #88, ra 61→76→75→90 dư 0,790 s. Đã cứu ca gốc. Bản mới không bấm lại ở 30,58, chưa biết khi nào #87 nổ nếu đổi đường thật.
2. mon_danh.py:423–462,896–900 | GỢI Ý | #4 đã chặn lệnh kề lẫn trùng, đếm số lệnh theo ID trước khi xoá. Mơ hồ bỏ ghép, giữ lịch kích và bom thật. 5/5 ca tranh ID đúng (kiem_pro.py:2029–2052), kể cả hai lần bấm, hai bom, lệnh kề trễ 480 ms. Giữ.
3. cua_pro.py:73,321–329,358–376 | VỪA | #5 giảm lượt xét 269→147 (nền 131). Trong các đoạn phát lại, 190/190 lần hỏi sân đều dựng mới. Bộ nhớ chỉ giúp khi hỏi trùng trong nhịp. Vẫn tìm đường lại cho từng khả năng.
- Sau lọc, cùng 476 nhịp p50/p99 nền 3,35/7,63 → mới 3,39/10,82 ms. Chấp nhận cho lô tập. Mốc 11,5 ms người sửa đo sát 12 ms. Khi lọc chạy song song có 62→74 nhịp >12 ms, hết lọc 0→0. Qua ranh tìm tim2 hai vị trí mỗi sân, mỗi tim2 có thể tìm hai lượt (nao/duong.py:148–152). Tối ưu tìm đủ một lối đạt dư rồi dừng.
## 2. An toàn khi đi
4. duong_nc.py:223–235, nao_pro.py:1321–1330,1148–1151 | GỢI Ý | Vật cản cố định. Chạy từ 97 lệch +17, chặn hai bên ô thứ tư. Thử lên/xuống, nhịp 8,33–16,67 ms, trễ 0–2 nhịp. Cả 18/18 về ≤9,01 px ở ô thứ ba, không ép trượt. Mẫu 12,5 ms trễ một nhịp, vào 112 thì bỏ làn, sau 50 ms còn +5,01. Không bảo đảm đúng tâm. Giữ kiểm 3 ô khi làn sạch (kiem_pro.py:1113–1118).
- Ngang khác dọc. Bịt 115 dưới 100, đi 97→102 từ +8. Từ 98 bỏ làn nhưng vẫn +8 tới 100 vì nao/giu_phim.py:16–23 cho lệch 6+4 px. do_dac/SO_DO.md:43 ghi kéo về tâm 25–78 ms khi làn bên chặn. Cần kiểm riêng chậm tới tia cắt ngang, chưa thấy dính.
5. duong_nc.py:111–123,223–235, nao_pro.py:1278–1282,1334–1339 | NẶNG | Có thêm đường vào ca trượt cũ. Chặn 143 cạnh ô thứ tư 142, tia 98 còn 490 ms, từ (317,256) ô 97 đi 112→127→142→157, việc cho. 94bdb85 trả trái, bản mới xuống. Cả hai qua duyet_di.
- Sau 12,5 ms ở y=260, bom mới bịt 112, tìm lại bằng tim2. Giữ đích thì qua 96, đổi lên 52 thì qua 82. Cửa đều cho. Phím xuống cũ trượt phải theo mon/di_dung.py:41–46. 25 ms chồng 314,88, biên trôi 28,5 ms tới x=326,11 chồng 331,66 ≥316. Bàn dựng. Khi cột bên cháy và máy có thể bịt bước tới, thử trượt phím cũ trước khi chọn làn. Chưa có ca kiểm bịt giữa bước.
- Trên 3 vết lô 20, 13/848 lượt chọn dọc trong dải có lịch tia ngay bên trong 40 ms, 4 có máy cách ≤80 px. Cả 13 đều cùng hướng với lớp cũ. Nguy cơ mới chỉ chứng minh trên bàn dựng.
6. duong_nc.py:248–263,108–128 | GỢI Ý | Hàng dưới xét chung từ giờ tới hết quãng +0,6 s, không tách giờ qua từng ô. 97→100, tốc 319,68, tia 114 tới sau 0/0,5 s đều bác, 1,2/2,5 s đều nhận +8. Tĩnh 224, nới sai số 348,58 px². Có trôi dọc phím cũ 9,11 px và phanh khi căn, không bao trượt vuông góc.
- nao_pro.py:1347–1353 dùng dải giữ 6,6–8,9, thước lại miễn phanh trong 6,1–9,9. Đồng bộ hai dải. Kiểm thêm tia tới lúc phanh, hai hàng và cắt ngang. kiem_pro.py:1108–1112 chỉ thử tia xa.
## 3. Chờ, nhặt, farm
7. duong_nc.py:267–283, nao_pro.py:1285–1301 | VỪA | Ô 97 lệch (+17,−1), lần lượt bịt 82/83/98/112/113. Cả 15/15 tổ hợp ba việc về trái, không ép trượt. Chỗ trống +17 lắc dọc 39 lần đổi hướng/80 nhịp 12,5 ms khi ăn ngay, 19 khi trễ một nhịp. Đây là lắc chủ động.
- nao/viec.py:203–204 bỏ qua căn khi farm đã tới đích còn suất. Đường 33→97, 15 thùng, 7/9 cặp tới đích cùng nhịp. Hai cặp còn lại cùng vượt sang 36. Giữ số ≤14 thùng 37/42/41 và 34/40/31 s làm mốc, chưa đo được giờ phá mới.
- Từ tâm 97, ban đầu xuống, thử 42 cặp nhịp và trễ mỗi việc trong 1 s. Nhặt và farm mỗi việc tăng từ 0 lên 14/42 ca sang ô kề, chờ vẫn 21/42. Nhịp 12,5 ms trễ 25 ms, nhặt sang ô kề 14/80 nhịp. Tính cả trễ phím và nhịp sau khi phanh.
- 6 đoạn tới ≤14 thùng, 17.207 nhịp, Space khi farm 175→175, mọi Space 366→367. 65 lần nhánh chờ trả hướng, không ép trượt. Chưa thấy giảm farm trên vết cũ.
## 4. Tắt điểm
8. duong_nc.py:213–216, nao_pro.py:149–150,1144–1149 | GỢI Ý | Đạt trên 012959. Hạt 20261222, đồng hồ logic 100, giữ hướng ghi thật, khôi phục byte kíp. 94bdb85 và 967476d tắt diem_nua_o trùng SHA-256 7803fbdc1cfb2a72… của 7.746 quyết định đủ trường kèm món. Cùng 114 Space, 6 vòng xong. Giữ làm ca chuẩn.
## 5. Hai công tắc tắt
9. nao_pro.py:33–42,1358–1391, vong_noi.py:182–192 | VỪA | tru thêm đích vào cả cây thử thả, thử bịt. 012959 tắt→bật có 6→2 vòng xong, 11→16 rút, 114→112 Space. Trong bộ nhớ chỉ cho thêm ở sân chính thì đủ 6 vòng, đúng cả ô và giờ. Chỉ thêm ở sân chính khi hết lối thì trùng cả mã băm bản tắt.
- nao/cua.py:99–102, cua_pro.py:305–309, vong_noi.py:247–258 lấy dư lớn nhất sau thả. 012959 tại 58,775 ô 84 / 65,633 ô 57 / 71,733 ô 133, thêm trú nâng dư 57,4→119,5 / 69,1→130,5 / 53,4→83,7 ms, qua ngưỡng 75. Cả ba đổi bấm thành doi_sat rồi rút ở 58,88 / 65,77 / 71,83.
- Chỉ loại điểm trú trong duyet_dat đã khôi phục 6/6 vòng, kể cả 92,501 ô 103 (bật thì chọn chờ 74). Không cho điểm trú nâng dư để chờ nối. Ưu tiên thử riêng khi sân chính hết lối.
10. nao_pro.py:1144,1374–1398, nao/duong.py:119–145 | NẶNG nếu bật tru | Có kiểm ô dưới trống, sạch và chữ L bước ≤4 px. Nhưng 28/103 lần gọi _huong_tru trên 012959 dùng đích mà khoá cuối khác nút trú. Phải gắn điểm vào đúng cây và nút. Không lái chỉ theo số ô.
- Ô 95 đang cháy, 110 sạch, đang +12, giữ lên. Coi như tới ngay, dư 10¹⁸ nhưng sach_diem=False, nhịp sau vẫn tìm đường né. Ra lệnh xuống qua duyet_di, trôi lên 20 ms đã chồng 332,6. Từ tâm, tia tới 40 ms, đường chữ L báo tới sau 37,5 ms nhưng trôi lên 12 ms rồi xuống vẫn chồng 348,3 theo giờ giả định. Kiểm cả quãng trôi, lắc, đổi hướng và giữ điểm tới hết tia.
11. nao_pro.py:1271–1273,1333–1339, vong_noi.py:189–198,223 | VỪA | co_vong mở cả lúc chờ và múa khi có kế hoạch. Ô 35 rẽ xuống trong đường 33→97, nhịp 12,5 ms trễ 25 ms. Bật thì căn ngang lại, tới sau 85 thay vì 77 mẫu (+100 ms), giờ hẹn thả không lùi.
- Hai bàn giả của bàn giao × hạt 7 và 13, mỗi lượt 30 s. So tắt → bật → chỉ bật với việc noi và đường còn >2 phần tử. Vòng xong 11→4→13, bom 129→113→132, nhịp nối bị sat_ranh 2→39→26. Khi bật có 1.844 nhịp chờ và 798 nhịp múa nhớ làn trong vòng, nối chỉ 99. Thử giới hạn này với thêm hạt.
## 6. Bàn tay
12. kiem_pro.py:1082–1137 | VỪA | 14/14 đạt nhưng thay _huong_diem bằng _huong_nc vẫn đạt 11. Bỏ kiểm trượt, bỏ đứng lệch hoặc tắt đường lúc farm riêng từng lần vẫn 14/14. Ca farm chỉ đếm nhịp trên đường sẵn, không đòi tới đích hay đặt bom. Dòng 1129 so 5 tổng, không so vết.
- kiem_pro.py:1131 dựng khi co_vong tắt. Xoá riêng chốt ô nối vẫn 14/14. Bật cờ khi thử. Dòng 1156 kiểm ô kề bị từ chối, thiếu ca tới được và quay đầu có trễ.
13. kiem_pro.py:2009–2017,2029–2066 | VỪA | Kích 9/9. Ca 46 cho phép cả bác và kích, không bắt buộc kiểm nhận trong nhánh bác. Bỏ ô phụ vẫn 9/9 vì y+4 đã ở 78. Thêm ca chỉ ô phụ làm bí, bắt buộc khớp từng lần kích lại.
## GẠT RA NGOÀI
- Phát lại cố định thân và máy. Không suy ra giờ farm mới, phản ứng địch hay giờ tự nổ của #87.
- Ca trượt và chờ dùng mô hình, không đo game. 28,5 ms là biên trôi dùng trong code, chưa có p95 riêng cho trượt.
- Trận giả không va chạm, máy đứng yên. Hạt 7 và 13 dùng để tách công tắc, chưa quy hết chênh lệch của bàn giao.
- Chỉ soi hai commit được giao. Thay đổi khác trong cây làm việc không thuộc kết luận.
## KẾT LUẬN
**(B) Giữ cửa kích 94bdb85. Sửa điểm nửa ô trước lô 21.** #5 Khi làn bên có tia trong thời gian quét và bị chặn xa, xét cả quãng như cũ. #7 Tạm đặt nua_o.dno.dung_viec=["cho"].
- Thử hai thay đổi trong bộ nhớ. Ca #5 trả trái 3/3, nhặt và farm vượt ranh 0/84, chờ vẫn 21/42. Đạt 9+14+25 ca. Tắt rộng cả dnc.sat_tia và dnc.dung hết vượt ranh nhưng sai 4/48 ca đòi đi lệch.
**Không bật dno.tru hoặc dno.co_vong.** Trú chưa bảo đảm phanh và làm đợi quá giờ bấm. Đi lệch trong vòng còn gây mất nhịp, mới có kết quả giới hạn trên bàn giả.
<!-- DU -->

## Phán quyết Claude chính (22/12 ~06:50)
Lưu ý: soi trên 967476d; sau đó agent đã nộp vòng 2 `cd53e51` (dno.luon cho chờ + nhặt, co_vong BẬT kèm ve_noi 0,4 s). Phán theo cả hai.
1–3. Nhận: phần Space kích (94bdb85) GIỮ; p99 10,8 ms ở nhịp có kíp chấp nhận cho lô tập, tối ưu sau.
4. Nhận (gợi ý), giữ nhìn 3 ô.
5. ĐÚNG, giao sửa: khi làn bên có lịch tia trong quãng quét và bị chặn xa, xét cả quãng như lớp cũ; thêm ca "bom mới bịt ô giữa bước khi cột bên cháy" (đúng ca soi2 #4 còn nợ).
6. ĐÚNG, giao sửa: đồng bộ dải giữ 6,6–8,9 với dải miễn phanh của thước; thêm ca tia tới lúc phanh.
7. ĐÚNG, giao sửa: nhặt / farm đứng chờ ở điểm nửa ô làm thân vượt sang ô kề 14 / 42 → `dno.dung_viec` chỉ còn ["cho"] (agent vòng 2 cho cả nhặt vào `luon_viec`: cũng bỏ nhặt khỏi phần ĐỨNG, giữ phần ĐI).
8. Nhận: ca chuẩn mã băm.
9, 10. ĐÚNG: `tru` giữ TẮT. Sửa sau (không cho điểm trú nâng dư để chờ nối; gắn điểm vào đúng nút; tính phanh).
11. ĐÚNG về cơ chế; agent vòng 2 đã thu `co_vong` lại (về tư thế cũ khi còn < 0,4 s; luon chỉ cho chờ + nhặt): trận giả vòng xong 12 so với 10 khi tắt. Giữ BẬT cho lô 21 và đo vòng nối thật; nếu vòng xong / quả cuối sát tụt rõ thì tắt.
12, 13. Nhận: siết ca ở vòng sau.
