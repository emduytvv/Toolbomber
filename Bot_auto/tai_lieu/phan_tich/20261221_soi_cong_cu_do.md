# Soi an toàn công cụ đo nửa ô · 21/12/2026
So ea114a5 → 1ae86c7. HEAD c05e39a không đổi phần soi. Chỉ thử giả trong RAM. Qua do_dac/nang.sh, --kho in đủ 3 đợt, --tu-thu đạt 3.760/3.760. Máy từ chối hạ ưu tiên nice.
D = do_dac/do_dinh_luot.py, F = do_dac/phim.py. Trong nao_pro/, V = vong_pro.py, P = dieu_phong.py, C = choi_lo.py. Các lần bấm dưới đây đều là mô phỏng.

## 1. Nhả phím và trả quyền · CHƯA
- D:183–201,348–350,540 chỉ nhả hướng khi trả quyền. Space và phím món chờ nhịp sau. Giả hang:8 bấm Space ở +0,167 s, bỏ vì máy tới ở +0,175 s. Não đã được trả quyền nhưng Space còn giữ tới khoảng +0,217 s.
- **Kẹt Space khi lỗi ghi.** Giả F:28–32 đã gửi xuống, hàm ghi lỗi một lần. D:183 chưa kịp hẹn nhả. D:555–558 bắt lỗi rồi tiếp tục. Sau 0,2 s phím 49 vẫn trong p.giu, danh sách nhả rỗng, thu=False.
- D:427–436 quay mặt tối đa ba lần, giả nhấn trái rồi nhả đúng. Mẫu hợp lệ quá 9 s thì bỏ. D:214–217,391–413 bỏ qua hạn khi thiếu mẫu hợp lệ hoặc đã thấy nổ. Thử riêng DoLuot thiếu người 9,5 s vẫn giữ phải và thu=True. Vòng ngoài có nhả khi mất hẳn mẫu 1 s.
- Hết trận hoặc CanNguoi thì nao/choi.py:196–215 và P:296–297,328–332 nhả các phím đã ghi nhận. Cờ thu có thể còn bật trên đối tượng kết thúc, không truyền sang trận mới. CanNguoi không bị D:555 nuốt.
- **SIGTERM** tại V:366 gọi sys.exit ngay. Giả ngắt sau ghi lệnh xuống ở F:28 trước khi thêm vào p.giu ở F:31. Dọn xong chỉ thấy Space xuống, thiếu lệnh lên. TERM lần hai còn có thể cắt ngang dọn.
- **Tranh quyền với người.** V:291–306 dùng chung thu để thử người giữ phím trong 0,4 s. D:318–324,383–384 không kiểm cờ này. Giả đang thử, công cụ vẫn bấm Space ở +0,167 s. Hết 0,4 s não xoá thu khi lượt đo vẫn chạy.
- **Tranh Space với não.** D:222,357–371 chạy cả ngoài lượt. Giả não vừa nhấn Space, công cụ nhấn tiếp sau 8,3 ms. Nếu ô nhớ trong sot có bom thường thay bóng điều khiển, công cụ vẫn kích. Giả ô (3,2) có bom thường, Space đặt thêm bom ngay chân (7,6).

## 2. Đường gửi · ĐẠT qua cổng, CHƯA canh suốt trận
- D:33,39,183–193,348–350,438,496 chỉ dùng hướng, Space và ô 1–8 qua dk.p → F:35–46 → C:48–53,73–75 gắn P:291–332. Không thấy công cụ tự gửi chuột, V, Ctrl hay nút khác trong lượt. Dựng phòng, chọn nhân vật và F5 là đường chung. doc_do_luot.py:16–29 chỉ đọc bản ghi.
- Khi nhấn trong trận, P:299–323 kiểm cờ nhường, mẫu màn 4 không quá 1 s, nick và người lạ. Không đọc lại kênh hay PID mỗi phím như ngoài trận (P:73–88,399–406). Giả sai nick hoặc có cờ thì chặn, chỉ đổi kênh trong mẫu vẫn qua.
- **P0** V:371 tạo CanhNguoi(pid) thiếu cong rồi tắt ngay sau dựng. Gọi C.mot trực tiếp nên bỏ qua C:188. Từ chọn nhân vật tới dọn, đưa game lên trước không còn tự bật cờ nhường. Khi đo, mon/bang_v.py:31–35 còn đặt dk.phim=None nên V:300 không nhận ra hướng lạ.

## 3. Phòng hai máy và đường dọn
- **ĐẠT quân số.** D:835–852 → V:365–373 → P:264–287,449–484. Giả mình + 2 máy qua F5. Một hoặc ba máy, mở khoá, người lạ hay sai bản đồ đều bị chặn. P:151–175,300–321 dùng so_may=2. Space qua với đủ hai máy hoặc máy vắng đã gục và hết sống, chặn thiếu máy chưa rõ lý do.
- **CHƯA xác minh Rất dễ.** do_dac/phong_do.py:77–84 chỉ hạ hai lần khi thêm máy. P:461,470–480 chỉ kiểm cấp khi cuc_kho, luôn in “Cực khó”. Giả không có bằng chứng cấp vẫn qua.
- V:387–393 gọi đúng P:512–555 nếu cổng chưa khoá. P:236–246 đã đọc lại sau ảnh cuối. Cổng khoá thì không bấm dọn. V không xử lý mã 11 riêng như danh_lo.py:194–197. V:379–381 cũng bỏ kiểm mạng đầu đợt khi truyền VongDo.

## 4. Rủi ro cho nhân vật
- **Nguy nhất là noi:0.15.** D:390–413,476–484 ưu tiên tia gốc rồi mới xét dính. Khi đã chốt 0,6 s cuối thì bỏ kiểm bom lạ, máy và tia lạ. Giả P(7,6), bom mới chặn đường rút (9,6), vẫn thả quả hai và dính. Trễ 153 ms, gốc còn 80 ms vẫn thả và dính. Khi nổ sớm trước ra2, D:506–512 chưa có lệnh rút.
- D:450–451,463–490 kích theo x,y. Giả dkl:13.5:5 lúc kích chồng 138 px² theo hình nhưng 317 px² theo x2,y2, vượt ngưỡng dính 316. D:369–370 cũng không tính hướng đang chạy. Giả cách hai trục 60 px, chạy trái tốc 10 vẫn dính khi kích dọn.
- D:319–320 dùng số khiên lớn nhất từng thấy. Giả túi từ 2 về 0 mà thiếu sự kiện dính vẫn mở lượt. Trận thử sau sửa nên bỏ đối chứng ở ke_hoach_do_nua_o.json:17, hoãn cot:15 sát ngưỡng 315 px². Chưa đưa noi và dkl vào thử đầu.

## 5. Quyết định
**CHƯA CHẠY THẬT.** Cần sửa ba việc trước khi chạy theo đợt.
1. V:365–393 giữ CanhNguoi(pid, cong) đến hết dọn, TERM chỉ đặt cờ. P:461–480 xác minh và ghi đúng cấp Rất dễ.
2. D:183–217,318–324,357–371,552–559 tách quyền đo khỏi thử người, nhả đủ phím của lượt kể cả lúc lỗi, không tự Space khi não cầm phím.
3. D:319–320,390–413,463–490 chặn khi thiếu khiên, kiểm lại đường rút và thời gian thực còn lại, xét cả x2,y2. Nếu không đủ thì bỏ đặt và rút ngay.
<!-- DU -->
