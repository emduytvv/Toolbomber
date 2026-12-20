# HLM36 · Soi bước 0 vòng 2 trước lô 10 · 20/12/2026
So fbbc6f8 → 53fd1f3, dấu 7eb49e54 → adf26ca2. Dòng mã theo bản sau, mặc định trong nao_pro/. Chỉ thử ngoại tuyến, mon.du_nem = 0,0.

## 1. Ca pro_mang và bảo vệ khi trễ
**ĐO ĐƯỢC. Ca sai phụ thuộc đồng hồ. Có một lỗi giữ mạng thật ở cả hai bản.**
- Dựng lại kiem_pro.py:95–99. Chỉ đổi ngân sách đã tiêu lúc vào _dat nhịp trước. Với 0 ms, cả hai ghi đúng 5/5. Với 5 ms, cũ vào nhịp nhẹ 5/5, mới 4/5. Cả 9 lần nhẹ chỉ thấy pro_muon, nhịp kế mới có pro_mang. Cờ cu và ngung_noi đều bật, cửa dời nguy sớm 455 ms, không thả.
- nao_pro.py:155,172–175,233–251,277–281,693,987–1004. Quá 2,4 ms có thể hoãn. Nhịp nhẹ cập nhật mạng và dựng lại sân, nhưng không gọi _ghi_mang. Cờ chuyển trạng thái còn chờ, giờ ghi có thể muộn. Dòng 240 mới chỉ ép tính đủ khi đang chờ Phi tiêu, ca này không có.
- **P0.** Bàn trống, mình ô 97 tốc 10 sức 7, bom máy ô 52 tuổi 2,425 s tầm 5. Bốn máy ô 100–103. Lấy vòng một quả ô 97 từ mon/vong.tim, nạp qua _nhan_vong. Sau 47 ms giả lập đã tính 3 ms ở _dat, nhận hoan_nhip_sau. Sau 11 ms nữa đưa trễ 160 ms.
- Cả hai bản lúc 13,26 vẫn ra Space, pro_vong_tha và pro_don kiểu vong1 ô 97, cu=0,115, dư 0,068 s dù ngung_noi=True. Đây là quyết định trên bàn dựng, chưa phải bằng chứng đã dính trong trận.
- Nguyên nhân ở nao_pro.py:247,985–988. Vào _dat_vong trước chặn đòn lẻ. Nhịp nhẹ bỏ _ke_hoach nên không chạy vong_noi.py:92–94. Dòng 219–227 không xét cờ. Cũng bỏ ưu tiên chạy ra ở nao_pro.py:694–696.
- Vẫn giữ lịch theo giờ bấm qua cua_pro.py:50–61,68–82,27–31 và nao_pro.py:273. Đinh lướt xử lý trước nhịp nhẹ, huỷ nếu chưa bấm Đinh (169–172,204–206). Mở món mới bị chặn tại mon_danh.py:188. Đòn đã tiêu món có thể làm nốt.

## 2. A · Nhớ gốc bị khoá
**ĐO ĐƯỢC.** Ghi _rut_buoc sau khi nhận đường ở nao_pro.py:783–784 là đúng. Phép bắt khoá đầu vẫn gọi _khoa_that → _khoa_o (787,833–854). Bàn tay mới đạt 8/8. Tôi thử thêm các ca sau.

|Ca độc lập|Kết quả|
|---|---|
|Ô 97, máy 99, gốc 52 và 124 nổ sau 1,275 và 1,355 s. Huỷ vòng 52, lối 98→99.|Bắt đúng máy, rút về 96. Bộ tìm trả 15 vòng gốc 124, gồm 94→93→108. _loc_khoa loại cả 15 vì lệch 80 ms. Chưa chấm lợi ích của chúng.|
|Bỏ gốc 52 khỏi danh sách dự báo, để gốc 151 nổ muộn hơn 80 ms.|Vẫn nhớ 52. Đổi riêng ô 0 xa đường thì lại quên ngay với lý do ban_doi. Dòng 807 so giờ ±90 ms, dòng 831 lấy cả lưới.|
|Giả lập cam_goc còn 0,5 s ở giờ T+80 ms, khoá mới tại T.|Dòng 814–816 giữ hạn nhưng dời tâm cấm về T. Ứng viên T+160 ms từ bị cấm thành được qua. Nếu tâm cách 160 ms thì lệnh cũ được giữ.|
|Phát cửa sổ ngắn 160507 quanh 145,3 và 163130 quanh 67,1.|Gốc 164 cũ huỷ 145,86 và 146,29, mới một lần 145,84. Gốc 161 không tái hiện ở cả hai bên. 161135 gốc 142 mới huỷ 76,18 và 76,96, cách 0,78 s.|

**SUY ĐOÁN.** Có thể bỏ nối oan. rut.nho_s=0,5 là thời gian im liên tục, mỗi lần còn máy khoá lại tính từ đầu. Khi gốc còn dưới 0,75 s, cam_goc vẫn có thể dư gần 0,1 s hoặc còn hạn cấm cũ 0,3/0,5/0,8 s (vong_noi.py:167,233,242).
NaoPro gọi super rồi mới lọc (820–827). Gốc phụ bị lọc sau khi đã lấy ba ứng viên đầu (vong_noi.py:131–133), không đôn hạng tư. Có thể mất lượt tìm. Chưa thấy bỏ qua phép bắt khoá thật trên vòng đã nhận. Số huỷ giảm không chứng minh giữ đủ mọi ca khoá. Chưa xác nhận độc lập 50 → 1 trên đủ sáu trận.

## 3. B · Phi tiêu
**ĐO ĐƯỢC.** 161448 mẫu 77,451 ô 71, bom máy #150 ô 73. Cửa cũ cho, dư 47,3 ms. Bản mới trả pro_nem_khong, p=0,8, không bấm. Giờ nổ sớm 108 ms. Sau biên an toàn, ô 71 nguy từ +62 ms. san.doan gặp nguy ở +64,6 ms (cua_pro.py:219–228). Bác đúng ở đoạn trôi, trước khi tìm ô trú.
- Giờ sớm t1 đã truyền ở cả hai bản. Mới cộng giữ mặt 50 ms vào dự đoán 12 ms, kiểm đoạn đi rồi tìm từ +50 ms. Hai mốc không trùng. Đây là dự đoán vị trí, chưa mô phỏng đúng từng khung.
- Trên 26 cú thật, lấy mẫu cuối theo thời gian máy không muộn hơn pro_mon, dựng lại bàn và hỏi riêng cửa. Tôi được **17/26**, trong đó 16 cả hai cửa cho, 1 chỉ cửa mới cho (164629 lúc 64,40). Cửa cũ chỉ khớp 24/26 (lệch 160821 lúc 136,84 và 164629 lúc 64,40). Không tái lập chính xác trạng thái lúc bấm. Không coi chênh 1 với số agent là hồi quy.
- **Suýt dính.** 164315 ô 146 ném xuống #139 ô 191. Mẫu 56,905 bị bác, hai mẫu 56,913 đều được _nem duyệt, chọn trú 145. Mẫu cuối dư 22,7 ms. Lúc 57,139 tia sống ô 161 giao thân theo x2,y2 tới 397,5 px², trên ngưỡng 316. Hình chỉ 21, không khiên, không bị nhốt. Cả ba mẫu ghi tròn 56,91.
- 160821 giây 126,11 ô 134 ném #232, dư 22,4 ms. Mẫu còn giao đủ diện tích với ô 149 cách lúc tia hiện 96 ms. 161802 giây 89,62 có giao tia nhưng đã có khiên. Các vệt đi này thuộc bản ghi cũ, chưa chứng minh đường mới sẽ dính.
- Dựng mình 97, ném sang 104, bom thứ hai ô 79 quét 82. Chọn 113, đi xuống sau khi giữ mặt, không thả khi còn trong vùng. Quét thêm 105 thế có bom ở hàng dưới, 56 được cửa cho, không thấy bí trong tối đa 22 nhịp đầu. Chỉ thử thoát ngắn, cố định máy, cho qua điểm đáng ném.
- giu=0 giữ công thức cũ. So trực tiếp hàm cũ với mới trên 111 lượt gọi cùng đầu vào, ba mức du, không lệch kết quả. Bóng điều khiển vẫn gọi mặc định (mon_danh.py:179,195).

**SUY ĐOÁN.** Không thấy ép lao vào tia khác đã biết. kq.sach xét toàn lịch nguy (nao/duong.py:148–152,179–191). Nhưng chỉ ưu tiên đích, không giữ cứng đường. ra có thể rỗng, hết ô trú ngoài vùng thì quay về ngoai hoặc ds, sau đó còn _thu_loi và _rut_chac (mon_danh.py:228–238, nao_pro.py:697–701,743). Cấm thả ở 983 chỉ xét ô tâm sau xử lý món. Mất ID thì hết ép ngay (mon_danh.py:149–151), tia còn lại do cửa thường xử lý.

## 4. Phạm vi và thời gian
**ĐO ĐƯỢC.** Trong nao_pro đúng năm file. Ngoài đó có sáu tệp tài liệu, gồm NOI_TIEP.md. Không đổi trọng số mục tiêu, chạm, Đinh hay Bóng. Có thêm nghỉ rủ ném tại ô vừa bị bác 0,6 s viết cứng (mon_danh.py:225,335), chặn cả mục tiêu khác cùng ô. Trong lúc thoát có thể bỏ chạm, nối và đẩy thùng.
Sáu đoạn 3,2 s quanh 145,3 / 67,1 / 75,6 / 140,1 / 36,0 / 56,3 của 160507 / 163130 / 161135 / 161802 / 163707 / 164315. Mỗi bản 1.569 nhịp, đồng hồ thật. p50 tính 3,87 → 3,84 ms, p99 gộp 7,71 → 7,64 ms. Chưa thấy tăng đáng lo. Không thay phép kiểm đủ sáu trận. Bộ 40 lượt và 187 cảnh dùng du_nem=0,04, không xác nhận bản 0,0.

## 5. Kết luận · PHẢI SỬA TRƯỚC lô 10
1. **P0** Sau cập nhật ở nao_pro.py:241, ghi chuyển mạng ngay. Nếu ngung_noi thì bỏ nhịp nhẹ, tính đủ. Chặn thêm trước _dat_vong. Kiểm cả hai nhánh đồng hồ, ca 160 ms phải không nối, ca 500 ms ghi đúng nhịp. Giữ lịch theo lệnh.
2. **A** Tách nhớ khoá khỏi cam_goc. Nhận diện bằng ô gốc và ID bom nếu có, chỉ so lưới trên ô liên quan. Lọc trước lấy ba hạng. Kiểm lại ba ca dựng, giữ nguyên hạn cấm cũ và lần bắt khoá thật đầu.
3. **B** Giữ du_nem=0,0. Khi còn trong vùng, xác nhận lại đường ra sau các bước đổi đích. Không có đường sạch thì chuyển cứu nguy, không trả lại danh sách đánh. Thử lại 77,451 và ba mẫu 56,91 với lệch vị trí và trễ phím. Chạy lại bộ lọc đúng cấu hình.
**Lô 10 sau sửa.** So mỗi bản ba trận sạch xen kẽ. Đếm huỷ lặp cùng ID trong 0,5 s, lần đầu bắt được trên ca khoá thật, thời gian cấm và vòng hợp lệ bị lọc. Với Phi tiêu đếm cơ hội, bác, ném, nổ, đổi đường, thả trong vùng, bí và mất khiên trong 1 s. Ghi dư đường, nhịp nhẹ còn nối khi ngung_noi, p99 tính và mẫu→phím. Tách trận không có cơ hội.
<!-- DU -->
