# HLM36 · Kiểm sửa 1 gói 3A · 0abbb53 → cf33657
**Câu 1 · Bảy việc** (T = nao_pro/tinh_trung.py, M = nao_pro/mon_danh.py). 1. **CHƯA**. T:209–231 cộng đúng khi đứng yên. T:251–274 sai cả hai chiều trên đường né.  2. **ĐÚNG**. T:203–206 chia lại trọng số. Từ tâm ô 97 chạy phải 88 px, tổng 0,80045 → 1.
3. **CHƯA**. M:166–266 kiểm tâm, cờ và thân. Chưa tách hết ca tranh nguồn. Khi thiếu tâm vẫn có thể ghi `thoat`.
4. **ĐÚNG**. M:293–296,361,809 ghi P ngay lúc đặt Đinh ở cả hai lối.  5. **ĐÚNG**. M:149–164 giữ lý do cuối, thêm lý do tại đỉnh P. Bằng điểm lấy đỉnh cuối.
6. **ĐÚNG**. M:418–443,469–476 chỉ đổi giờ dự báo P đặt. `_ra` và kích giữ nguyên. M:41 và thong_so_pro.json:41 vẫn chỉ ghi P ĐK. Trên 17 cú, dự báo 660→394 ms, thật 368 ms (trung vị). Sai số tuyệt đối trung bình 277→35 ms.
7. **ĐÚNG**. T:30, thong_so_pro.json:39 giữ 250 ms ở 3 ô. Vượt 1/25 (0/21 mẫu + 1/4 mới). Cự ly khác vượt 0/40.
Không thấy đổi cửa an toàn hoặc cách bấm khác ngoài P Đinh và tiêu. kiem_pro.py:1021–1029 có sửa dữ kiện ca cũ, thêm tia. Bộ 1504 đạt 137/144, sai 7 ca bước 2. Tôi chạy lại riêng `--ban-tay` đạt 144/144. Chưa rõ nguyên nhân.
**Câu 2 · Mười ca tự dựng** ở 200 px/s, bắt đầu né lúc 0. Đúng 8. Ô 97 chồng 315 ngoài, 316,05 trúng. Hai ô 240+240 đủ lúc 133 ms. Ba ô 97/112/113 đủ 414. Tia bên tắt trước/sau mốc 100 ms đúng 1 ms cho ngoài/trúng. Lùi (300,275) lên 5 px thoát hàng dưới, dư 75 ms. Tia khác tới 160 ms mới đủ 480.
Sai 2. Từ (300,260) chỉ đi phải 97→98→99. Tia đòn tới 97/98 lúc 100/320 ms, tia khác tới 98 lúc 90 ms. T:251–257 báo dư 25 ms nhưng lúc 100 ms chồng 240+240, dính.
Ca kia, 97 cháy từ 130 ms, tia khác ở 98 từ 300 ms. T:256 cấm hẳn 98, báo hết lối. Chạy phải chỉ chồng 150 rồi 240 px² ở hai mốc, thoát. T:267–270 mỗi bước tăng 1 px, giới hạn tới tâm kế ≤60 px, không lặp vô hạn.
## 3. Soi từng cú lệch (M:166–266, cham/bang_diem.py:443–464)
Dựng lại 42/42 cú ở nhịp thật. Nhãn sửa khớp phép ghép riêng theo tâm, tia sống đúng cụm và cờ mới trên thân x2,y2. Đinh 12/18, tiêu 3/7, ĐK 4/17. Có 9 cú chuyển cờ ngay mẫu nổ, không biết thứ tự trong mẫu.
Cả 12 cú bảng điểm nhận thêm đều là khiên bật trước tâm. Dưới đây ghi giây bấm, máy, số ms bật trước nổ và đỉnh chồng px² trong 550 ms từ nổ. Lúc bật, cả 14 lượt đều chồng 0 px² tia sống của đòn và 480 px² nếu gộp mọi ô từng cháy của cụm.
|Trận|Phi tiêu|Bóng điều khiển|
|---|---|---|
|132426|66,87 N02 267/480|14,93 N02 266/480 · 32,64 N03 92/480|
|133057|–|32,99 N04 200/480 · 83,16 N02 251/480 và N03 217/480|
|133726|118,42 N02 280/0|91,62 N02 233/480 và N01 181/480|
|134115|–|23,34 N04 110/480|
|134737|87,93 N03 67/480|30,72 N01 32/480 · 52,50 N01 330/480|
|135408|–|14,41 N01 208/480|
Nhãn sửa đúng cả 12 theo luật `gap_khien`. Chưa chứng minh cú đó làm mất khiên tự động. 135408 giây 12,41 máy bị nhốt bởi bom ô 19, Đinh 106 không được nhận. Hai Đinh bảng điểm bỏ ngỏ, 133726 giây 26,17 N03 chồng 196,5 sau 402 ms, 134115 giây 41,43 có tâm 54 nhưng chưa ghép chắc.
Đề xuất bang_diem.py:449–464,518–551 chỉ nhận cờ mới từ mẫu nổ tới +400 ms, x2,y2 ≥316 trên tia sống đúng cụm, tranh nguồn ghi chưa rõ. Riêng bỏ bào trước nổ trên nhãn đã ghép, lô 14/15/16 giảm 7/13/7 cú ích (19 ĐK, 8 tiêu), tổng 78→51.
M:245 khóa `dang_nhot`. 135051 giây 76,46 N03 thoát lúc 76,85 rồi bật khiên lúc 76,92, chồng 480 nhưng còn bất tử. 132741 giây 32,37 N04 bật khiên +182 ms, chồng 435 trên cụm Đinh, bom 185 cũng phủ đủ. M:249 nhận bào dù tranh nguồn.
## 4. Brier trên 11 trận do công thức cũ chọn
T:99–130 dựng lại tại mẫu bấm. Khớp P gốc 42/42 cú mới đến 0,01. Thứ tự là cũ (chặn ở 1) / 0abbb53 / cf33657. Chung tính lúc kích, ĐK đặt chấm riêng. Thấp hơn tốt hơn.
Ưu tiên 75 cú rõ theo tiêu chí trên. Loại 7 cú bảng điểm chưa ghép chắc (gồm kích lại 120257 giây 36,89) và 135051 giây 76,46. Vẫn có thiên lệch do cách cũ chọn.
|Tập|Chung|Đinh|Tiêu|ĐK kích|ĐK đặt|
|---|---|---|---|---|---|
|14 (40 rõ)|0,324/0,231/0,230|0,180/0,238/0,234|0,291/0,229/0,223|0,485/0,226/0,231|0,460/0,402/0,486|
|15–16 cũ (35 rõ)|0,421/0,294/0,299|0,341/0,260/0,261|0,532/0,546/0,551|0,439/0,176/0,185|0,386/0,311/0,375|
|Gộp 75 (30/16/29)|0,369/0,260/0,262|0,255/0,248/0,246|0,411/0,387/0,387|0,464/0,203/0,210|0,427/0,362/0,436|
|Cả 83 theo tia và cờ¹|0,356/0,250/0,252|0,252/0,226/0,224|0,412/0,415/0,415|0,432/0,190/0,196|0,407/0,345/0,431|
¹ Đếm từng lệnh, cả kích lặp. Kiểm thêm nếu tính cả ca mơ hồ theo cờ trên tia, bỏ nguồn khác cũng đủ 316. P hơn phép cũ chủ yếu lúc kích ĐK. Chưa hơn 0abbb53. P đặt mới ≥0,7 trúng 3/16 trong tập rõ.
**5. P99 đạt giới hạn 10%.** vong_pro.py:448–458 `--xem` mã 0 cả 4 lượt. 400 nhịp cuối (nao/choi.py:101) 134115 là 68,19→19,68 ms khi tải cao, 135408 là 7,15→5,94. Đảo thứ tự đo toàn trận 13.530/10.956 nhịp, 7,979→7,920 (−0,7%) và 7,303→7,413 ms (+1,5%).
## 6. B · Giữ cf33657 nhưng sửa thêm trước khi dùng cho 3B
1. M:234–266 tách hụt chắc / gặp khiên / không rõ. Chỉ bồi khi thấy đúng tâm và máy thoát, hết bảo vệ, không tranh nguồn. `trung=0` chưa đủ.
2. T:251–274 kiểm tổng chồng theo giờ tới trên từng đoạn, kể cả ô trung gian. Khóa hai ca sai trước khi dùng P chọn kíp.
3. M:418–443 giữ `trung.chi_ghi=["remote"]`. Đo riêng P đặt kíp cho cụm dày trên lô mới. Giờ nổ sát hơn vẫn chưa đủ để giao P quyết định đặt.
<!-- DU -->

## Phán quyết Claude chính (21/12 15:45, theo skill `codex-soi`)
1. Câu 1 việc 1 + mục 6.2 (`_du` sai hai chiều trên đường né). **ĐÚNG.** Tự dựng lại 2 ca trên `cf33657` (tốc 200 px/s, từ (300, 260), chỉ đi phải 97 → 98 → 99): ca 1 `_du` = +0,025 s nhưng lúc 0,100 s thân chồng 480 px² (ô 97 tia đòn + ô 98 tia quả khác tới từ 0,090 s); ca 2 `_du` = −9 (hết lối) nhưng chạy phải chỉ chồng nhiều nhất 240 px². → giao sửa.
2. Câu 1 việc 3 + mục 6.1 (nhãn chưa tách tranh nguồn; thiếu tâm vẫn ghi `thoat`). **ĐÚNG.** `mon_danh.py` (bản `cf33657`) dòng 249 nhận `nhot` / `mat_khien` chỉ cần thân chồng vùng đòn, không kiểm quả khác cũng phủ đủ; dòng 260 máy không có nhãn thì thành `thoat` kể cả khi `t_no` là None. → giao sửa: tách "hụt chắc / gặp khiên / không rõ", chỉ bồi khi hụt chắc.
3. Mục 3 (bảng điểm tính dư 12 cú: khiên bật trước tâm nổ; lô 14–16 ích 78 → 51). **ĐÚNG về số** (phiên Codex sửa bảng điểm dựng lại ra đúng 12 cú). Đụng THƯỚC CHẤM (`cham/`): theo skill phải HỎI người dùng. Claude chính đã giao sửa lúc 15:19, trước khi đọc skill (skill dựng 15:16–15:19); bản sửa ([20261221_sua_bang_diem_3.md](20261221_sua_bang_diem_3.md), bộ thử 180/180, không lô nào đổi kết luận) đang nằm ở cây làm việc, CHƯA commit, chờ người dùng chọn.
4. Mục 4 (75 cú không bị P chọn: Brier 0,369 / 0,260 / 0,262; P lúc đặt Bóng điều khiển 0,427 / 0,362 / 0,436) + mục 6.3. **NHẬN theo số của phiên soi** (không tự tính lại; cùng chiều với bảng của phiên sửa trên bộ mẫu). Hệ quả: giữ `chi_ghi = ["remote"]` cho quả lẻ; gói 3B không để P lúc đặt một mình quyết định đặt kíp (đã nhắn agent 15:20).
5. Câu 1 "bộ lọc 1504 bàn tay 137/144, chưa rõ nguyên nhân". **Không phải lỗi code:** lúc đó máy quá tải (League of Legends + 8 luồng lọc + Codex, tải 25); chạy riêng 144/144 (Claude chính 15:13, phiên soi cũng ra 144/144). Ghi nhớ: bàn tay có ca nhạy giờ thật, máy nặng thì chạy lại riêng.
6. Việc 2, 4, 5, 6, 7 của đề bài sửa: phiên soi đánh ĐÚNG, không có gì phải phán thêm. Câu 5 (p99): đạt.
- Gạt ra ngoài: phiên soi không có mục này (đề bài viết trước khi có skill). Việc CHƯA ai soi: 9 cú "chuyển cờ ngay mẫu nổ" (không biết thứ tự trong mẫu); vì sao khiên máy hay bật 200–300 ms trước tâm nổ (phản ứng của máy với hộp điều khiển hay do quả nổ trước). Phán: nhận vào phạm vi của lần soi gói 3B / bộ mẫu việc B. Giá nếu sai: đánh giá Bóng điều khiển lệch (đang có 7–11 / 18 cú mỗi lô gặp khiên).
- **Quyết:** phát hiện 1 + 2 là lỗi kỹ thuật → giao phiên Codex sửa não `01a294ae-…` (vòng sửa 2 của gói 3A, trần 3 vòng), làm SAU KHI agent gói 3B nộp vì chung file `mon_danh.py` / `tinh_trung.py`. Phát hiện 3 → hỏi người dùng.
