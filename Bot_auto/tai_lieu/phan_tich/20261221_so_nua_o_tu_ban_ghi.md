# Nửa ô từ bản ghi HLM36 · 21/12/2026
86 bản ghi đến trận 063748 (66 pro, 20 lượt đo). 154443 đứt ở 56,44 s. Dùng phần đọc được. 1.093.426 mẫu. Tra giây trong trận, đo trễ theo đồng hồ ghi. Bảng thô trong `do_dac/ban_ghi/so_nua_o_tu_ban_ghi.json`. Ô = 15 × hàng + cột. Dương sang phải, xuống dưới.
## A · N3 — Bom thường
12.144 lần nhấn Space. Tách 161 lần kích và 151 lần kèm Đinh (10 nghi Đinh). Ghép 11.563/11.832 lần còn lại theo chủ, thứ tự, thời gian và khoảng cách (ưu tiên ô gần, có thể thiên lệch). 269 chưa ghép, chưa thể coi là bị bác. Bảng thử ô chứa (x, y+4) ở mẫu cuối trước Space.
|Tốc|2|6|7|8|9|10|
|---|---:|---:|---:|---:|---:|---:|
|Đứng · đúng/tổng|—|68/68|44/44|68/68|50/50|452/452|
|Chạy · đúng/tổng|53/53|674/674|677/678|1.503/1.507|917/917|7.030/7.052|

(x, y+4) đúng 11.536, tâm hình 11.518, tâm máy chủ 5.212, tâm thân 10.586. Cộng trước 10 / 15 ms theo tốc còn 11.526 / 11.513. Lấy hình ở mẫu gần +10 ms được 11.544, chưa đủ chốt thời điểm game lấy ô. Trễ hiện bom min / p50 / p90 / max = 35,6 / 69,5 / 89,9 / 1.040,8 ms.
Đứng yên, 664 lần từ −13,4 đến +15,8 px giữ hàng. 18 lần từ +16,2 đến +19,8 xuống hàng. 24 lần |dx| ≥15 tới 19,5 vẫn cùng cột. Mô hình cho biên ngang ±20, dọc −24 và +16 px so tâm ô gốc. Chưa đo trúng biên hoặc đủ phía trên.
Chạy ngang, lệch về trước 12–<15 px đổi cột 0/71, 15–<16 đổi 2/5, 16–<18 đổi 1/6. Lọc chạy thẳng, mẫu sát phím, mạng tốt, đúng 2.987/2.988. Ngoại lệ 063435 giây 76,667, tốc 10 sang phải +15,5 px, ô 175 → 176. Có 6 quả phía sau hướng vừa đi, cả 6 sát lúc đổi hướng, 0/2.988 khi thẳng.
**Kết luận** Tin cao vào (x, y+4) để dự báo ô. Chưa chốt biên động theo tốc. Khi lướt thử chừa 6 px tới mép trái hoặc phải và tránh nhịp đảo chiều. Góc dưới |dx| ≥13 và dy 12–<16 chỉ có 1 lần chạy, sai ô.
## D · N8 — Tuổi khi nối
Trong 4.831 cặp bom mình có A hiện trước hoặc cùng B và B đã nằm trong chữ thập dự báo khi A nổ, 4.803 cặp nổ cùng mẫu. JSON lưu riêng 4.803 cặp có B già hơn A, 4.800 cùng mẫu. Giữ 4.698 cặp đứng yên, thấy tâm A, B thường. Một B có thể gặp nhiều A.
|Tuổi B từ lúc hiện (ms)|<150|150–<175|175–<200|200–<250|250–<300|300–<1.000|≥1.000|
|---|---:|---:|---:|---:|---:|---:|---:|
|Cùng mẫu / cặp|5/24|3/7|12/12|41/41|178/178|1.952/1.952|2.482/2.484|

Cộng dồn dưới 150 / 200 / 300 ms được 5/24, 20/43, 239/262. Mỗi B chỉ tính một lần thì còn 3/14, 13/28, 156/171. Trễ quan sát khi cùng nổ = 0 ms, không xác định thứ tự trong một mẫu.
23 lần không nối dưới 175 ms đều có tia tới B. B nổ sau A 779–2.917 ms. Hai ngoại lệ trên 1 s thiếu xác nhận tia. Cả 5 lần nối được dưới 150 ms đều đã bấm trước 474–530 ms. Tuổi hiện thấp có thể do nhận trễ.
Tính từ Space tới A nổ, dưới 200 ms nối được 0/16, 200–<250 nối được 2/7, 250–<300 nối được 28/28, 300–<350 nối được 86/87, từ 350 nối được 4.547/4.549.
B chưa hiện ở mẫu ngay trước khi A nổ, 0/3 cặp nối được. 104934 giây 14,098 bấm trước 21,8 ms, B hiện sau 62,1 ms. 123628 giây 29,383 B #55 vừa hiện cùng mẫu A #47 và #48 nổ.
**Kết luận** Tin vừa. Nhắm hiện trước 200–250 ms, bấm sớm thêm theo trễ hiện. Không tính chắc quả chưa hiện, vừa hiện hay đang bị đá.
## B · N1/N2 — Thân chồng tia
631.999 mẫu chồng một phần cộng cả hai hệ, tính tới khi tia hết giờ. Gộp cách nhau ≤85 ms. Bảng dính / đợt theo đỉnh 0 < S < 480 px². Ghép dính đến 120 ms sau đợt. Loại bảo vệ có sẵn, khiên tay và khiên máy. Mình tính nhốt, mất thú, khiên tự bật. Máy chỉ tính nhốt.
|Người · tọa độ · tia|<200|200–<280|280–<316|316–350|>350|
|---|---:|---:|---:|---:|---:|
|Mình · hình · tất cả|0/2.901|0/149|1/8|4/4|10/11|
|Mình · máy chủ|0/2.600|0/113|0/17|5/20|9/21|
|Máy · hình|294/2.782|72/686|23/140|61/139|283/489|
|Máy · máy chủ|0/2.390|0/629|0/140|179/256|610/822|
|Mình x,y · ngang đứng|0/26|0/5|0/2|—|—|
|Mình x,y · ngang chạy|0/514|0/34|0/1|—|7/8|
|Mình x,y · dọc đứng|0/80|0/2|0/1|—|—|
|Mình x,y · dọc chạy|0/2.192|0/89|0/1|4/4|3/3|
|Máy x2,y2 · ngang đứng|0/321|0/75|0/26|22/35|117/147|
|Máy x2,y2 · ngang chạy|0/448|0/134|0/43|57/73|168/220|
|Máy x2,y2 · dọc đứng|0/889|0/205|0/11|7/13|36/49|
|Máy x2,y2 · dọc chạy|0/696|0/180|0/42|75/109|225/317|

Tổng gồm tâm và giao tia. Chạy nếu dịch >1 px trong ~50 ms. Kể đỉnh 480, theo hình mình dính 22/23 đợt từ 316. Máy lúc mới nhốt đạt 316 ở 1.092/1.094 theo x2,y2, chỉ 553 theo hình. Có 479 đợt máy đạt ngưỡng mà chưa thấy nhốt.
091251 giây 51,95 bị nhốt ở 293,7 nhưng máy chủ đạt 480 trong 50 ms sau. 121015 giây 27,892 nhốt không thấy tia, ngoài bảng. 163130 giây 165,084 chồng 371,2 không dính, tia còn 184 ms. Chỉ xét tia còn >250 ms và byte 0x31 = 0 thì mình đạt 316 dính 21/21.
N1 chưa có mình đứng đúng giữa hai tia dọc. Máy có 6/16 đoạn bị nhốt khi từng cột <316 nhưng tổng đủ. 153410 giây 27,141 và 35,558 mình bật khiên cả hai lần thân phủ hai ô, mỗi ô <316, tổng 480.
**Kết luận** Tin cao khi chọn hình cho mình và x2,y2 cho máy. Giữ 316 px², cộng trên các ô có tia, mỗi ô một lần. Tia đơn, biên hình học xuống >6,125 hoặc ngang >14,933… px. Chừa khoảng 4 px, chọn xuống 10–13 hoặc ngang 19–20 về phía sạch. Tin vừa, không áp dụng khi trượt.
## C · N7 — Bóng điều khiển
|Khoảng (ms)|n|min|p50|p90|max|
|---|---:|---:|---:|---:|---:|
|Đặt → hiện|148|45,13|72,23|88,97|548,33|
|Space đầu → nổ|148|61,55|152,98|264,63|536,82|
|Space cuối → nổ|148|61,55|149,30|181,75|351,76|

Cú nhanh nhất có bom khác cùng nổ. 34 cú không thấy bom đồng thời phủ bóng, nhanh nhất 105,39 ms.
Phải bấm lại 13/148, sau lần hai 110–174 ms mới nổ. Cả 148 lần kích đầu đều đang chạy. Từ hiện tới Space đầu, <10 ms có 12/35 bấm lại, 10–<50 có 0/6, 50–<100 có 1/27 (56,2 ms), ≥100 có 0/80. 6/13 ca bấm lại thấy thêm bom thường gần chân, nghi đặt thay vì kích.
Bóng vào ô hình 145/148. Lúc nổ có 11 lần trong vùng, 10 có khiên. 123313 giây 79,859 ô 87 cạnh bóng 88, lệch xuống 19,36 px, chồng 21,9 px², không dính.
**Kết luận** Từ đặt đến Space dưới 120 ms có 13/38 lần bấm lại, từ 120 ms có 0/110. Tin vừa. Không có xác nhận máy chủ rằng phím đầu bị bỏ.
## E · N6 — Phi tiêu
102 lần trừ túi. Ước trúng nếu tâm đích nổ trong 600 ms, loại sát giờ tự nổ, nghi lây, Đinh hoặc bom bị đá. 92 trúng, 9 hụt, 1 chưa rõ (021408 giây 66,65). Trễ trúng min / p50 / p90 / max = 97,8 / 240,1 / 354,4 / 515,9 ms.
|Hướng · lệch tuyệt đối|<4 px|4–<8 px|8–<10 px|≥10 px|
|---|---:|---:|---:|---:|
|Ngang · theo y|26/27|20/22 (1 chưa rõ)|5/8|—|
|Dọc · theo x|32/33|8/11|1/1|—|

99/102 đang chạy, cả 102 dịch ≥0,5 px trong 28 ms sau bấm. Phím rẽ sau 3,8–223,9 ms, p50 34,1. Rẽ dưới 10 ms trúng 12/21, 10–<50 ms 42/42, từ 50 ms 38/39 và 1 chưa rõ. 161448 giây 77,451 ném trúng nhưng mất khiên tự động lúc 77,717. 114733 giây 149,6 hụt, mất thú lúc 149,849 trước khi đích nổ. 105248 và 132145 bật khiên tay.
**Kết luận** Tin vừa. Cách 3 ô trúng 32/34, gồm 1 ngang lệch xuống 8,7 và 1 dọc lệch trái 9,5 px. Chưa chốt giới hạn. Rẽ quá sớm đi cùng cả 9 lần hụt, chưa chứng minh nguyên nhân.
## F · Hai pha phụ
063435 giây 35,017 bom mình #65 ô 30 nổ cùng #68 ô 31. Ép trái vào tường 16 ở ô 17 (2,1), bom chéo 31 vừa mất thì trượt xuống. Tia ô 32 chồng 272 → 358,4 px² lúc 35,025, mới báo hết đường. Khiên bật 35,084. Tin cao về quỹ đạo.
Đứng trong 1 px, quyết định gần nhất bác sat_ranh ≥1 s. Lô 8 chỉ 160507 ô 32 giây 34,857–36,988 (2,131 s) và 161802 ô 88 giây 3,633–5,067 (1,436 s). 19 trận còn lại xác định được lô đều 0 s. Không có danh sách lô 7 riêng. 054445 đo được 146,62 s. Tin vừa về nguyên nhân.
## SỐ DÙNG CHO GÓI B VÀ C
|Đại lượng|Số đề nghị|Độ chắc|Mẫu|
|---|---:|---|---:|
|N3 cộng vào y hình khi lấy ô|4 px|Cao|11.536/11.563|
|N3 trễ hiện p90|90 ms|Cao|11.563|
|N3 lệch tiến tối đa thử khi lướt ngang|14 px|Vừa|71 trong 12–<15|
|N8 tuổi hiện tối thiểu nên nhắm|200 ms|Vừa|219/219 cặp từ 200–<300, 143 B|
|N1/N2 ngưỡng giữ lại|316 px²|Vừa|3.081 đợt theo hình mình|
|N1/N2 biên dự phòng tia đơn|4 px|Thấp, đề xuất|116 đợt đứng ngang hoặc dọc|
|N7 từ đặt tới kích tối thiểu thử|120 ms|Vừa|0/110 bấm lại|
|N6 giữ hướng sau ném để thử|50 ms|Vừa, chưa tối ưu|38/39, 1 chưa rõ|
<!-- DU -->
