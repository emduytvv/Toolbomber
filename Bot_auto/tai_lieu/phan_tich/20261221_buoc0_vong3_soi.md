# HLM36 · Soi bước 0 vòng 3 trước lô 10
So 53fd1f3 → 07af325. Chỉ kiểm ngoại tuyến. Dòng mã tính trong `nao_pro/` bản sau.
## 1. Mạng trễ
**Đo lại.** Ô 97, bom máy 52 tuổi 2,425 s tầm 5, máy 100–103. Cùng đồng hồ giả, hoãn sau 3 ms tính. Thêm 11 ms, đưa trễ 160 ms ở giây 13,26.
Space 1 → 0, `pro_vong_tha` 1 → 0, `pro_mang` 0 → 1 ngay nhịp đó. Bản mới tính đủ, bỏ vòng. Trễ 110 ms cũng chặn dù chưa bật `cu`. 40 ms vẫn giữ vòng chờ sát.
**Soi mã.** `nao_pro.py:248–250,316,876–878,1063–1069` và `vong_noi.py:92–94` chặn nhận vòng, thả theo vòng và nối lẻ khi `ngung_noi`. Không thấy đường nối chủ động khác.
Farm, gốc múa vẫn qua cửa và có thể nổ lây. Đòn đã tiêu món được làm nốt (`nao_pro.py:213,1086–1102`, `mon_danh.py:175–190`).

|Sáu trận sạch, giữ vị trí cũ. Ba hàng đầu cố định ngân sách, 85.326 mẫu mỗi bản, hạt 36|53fd1f3|07af325|
|---|---:|---:|
|Nhận vòng từ trạng thái chưa có vòng|590|601|
|Lượt nhận tính cả thay kế hoạch tại `_nhan_vong`|2.935|2.939|
|Lệnh nối `pro_vong_tha`|123|131|
|Lệnh nối đếm lại từ log người sửa, đồng hồ thật|126|123|

Không thấy tụt bất thường. Phát lại chỉ đo quyết định.
## 2. Nhớ gốc khoá
**Đo lại, đạt 3/3.** Mình 97, máy 99 khoá thật, rút về 96. Loại 33 vòng gốc 52, giữ 15/15 vòng gốc 124 dù nổ lệch 80 ms.
Đổi ô 0 vẫn nhớ. Mất 52 dù còn 151 nổ muộn 80 ms, thay ID tại 52 hoặc đổi ô 98 đều xét lại. `cam_goc` giữ tâm T+80 ms và hạn 0,5 s, vẫn cấm T+160 ms.
Lần đầu vẫn do `_khoa_that → _khoa_o` quyết trước khi nhớ. Lọc trước khi lấy ba ứng viên (`nao_pro.py:819–833,855–933`). Log 160507, gốc 164 huỷ đúng một lần mỗi bản ở 145,81 s.

## 3. Phi tiêu
**Đo lại.** 161448, 77,451 s, ô 71 → #150 ô 73. Bác cả hai mẫu ở đoạn trôi trước khi tìm ô trú (`cua_pro.py:219–228`).
164315, ô 146 → #139 ô 191. Mẫu 56,905 s bị bác. Hai mẫu 56,913 s duyệt tới ô 145, dư 15,66 và 22,71 ms. Giữ mặt thêm 16,6 ms thì cả ba đều bị bác.
**Rủi ro còn lại.** Trễ rẽ có thể ăn hết phần dư. Thử 0,022 s vẫn lọt một mẫu. Nếu muốn chặn cả ba, mức nhỏ nhất theo ms là `mon.du_nem = 0,023` s. Giữ nguyên 0,0 theo chốt.
Sau thử lối và rút, não kiểm lại đích. Hết lối thì thử đá, Lò xo rồi khiên (`nao_pro.py:181–182,719–720,763–778,946–980`).
**Ca dựng, chưa thấy trong trận.** Giả sử vùng nhớ còn 97–104 và 119, bom đã ở 119, ô 97 không còn tia. Có vùng nhớ thì bấm Lò xo 97 → 67 qua thùng 82. Bỏ vùng nhớ thì không bấm. Có thể tốn oan.
Chỉ cấp khiên thì không bấm. Khiên cần dự báo tia tại thân dưới 0,5 s. Vẫn có thể phí nếu dự báo sai (`mon_danh.py:232–233,247–252,365–370`). Lô 10 nên đối chiếu lần cứu sau ném với tia thật.

## 4. Ngoài ba mục
Không thấy đổi riêng cách chọn địch, chạm, chấm nối, Đinh hay Bóng điều khiển. Chỉ thêm `mon.nghi_ru_nem = 0,6` s theo ô và ID. Sáu tệp hạ tầng trong diff thuộc 0bb6fc5 và ec6f81e.
Bộ kiểm điều phối 20261221_0149 đạt 91/91. Diễn tập 40 lượt và 187 cảnh đều không dính. Ca trễ cũ 51,95 s vẫn dính 5 lần. Chưa thể kết luận an toàn khi lag.

## 5. Kết luận — 07af325 ĐƯỢC ĐÁNH lô 10, 6 trận xen kẽ với fbbc6f8.
<!-- DU -->
