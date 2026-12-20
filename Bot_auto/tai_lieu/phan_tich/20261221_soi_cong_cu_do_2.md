# Soi lại an toàn đo nửa ô · 21/12/2026
So 1ae86c7 → d393f9b. Chỉ đọc mã và thử giả trong RAM qua do_dac/nang.sh. Máy từ chối hạ ưu tiên nice. Không nối game.
D = do_dac/do_dinh_luot.py, K = do_dac/ke_hoach_do_nua_o.json. Trong nao_pro/, V = vong_pro.py, P = dieu_phong.py, C = choi_lo.py.

## 1. CHƯA · Có thể nhận Dễ thành Rất dễ
- **ĐẠT canh người và dừng.** V:377–396,409–435, P:62–67,636–667. Canh từ trước dựng tới hết dọn. TERM chỉ đặt cờ. Cổng cho nhả phím. nao/choi.py:196–215 nhả và đóng trước dọn.
- Giả TERM hai lần, lần hai trong dọn. Thứ tự ghi được là canh → dựng → nhả → dọn → tắt canh, mã 143. Giả nhận phòng mở có người lạ, cổng khoá, không bấm dọn, trả 11. P:119–129,609–614 chỉ xoá cảnh báo khi xác nhận sảnh sạch.
- **CHƯA cấp máy.** P:450–511,546–557 chỉ chứng minh ba ảnh khác nhau. Hai ảnh mỗi mốc phải khớp ≥ 0,97. Các mốc phải khác < 0,90. Ảnh cuối so lại với chính nó và loại Cực khó, Siêu khó.
- Thử hai ô 75 và 181. Ô 181 nuốt lần hạ thứ hai. Ảnh Dễ đứng yên thì bị chặn đúng. Chỉ dịch cả hai ảnh mốc giữa 1 px rồi trả về vị trí cũ, điểm giữa hai mốc Dễ còn 0,8183. Ảnh cuối trùng mốc Dễ ô 75 gần 1,00.
- P:514–527 vẫn báo “2 máy, Rất dễ”. Kiểm ảnh dùng trước F5 cũng qua (P:300–307). Đây là phản ví dụ trên ảnh giả. Chưa biết tần suất lệch trên game thật.
- Chặn oan lúc lấy mốc ném Hong thì có dọn. Sai ảnh lúc xác minh cuối hoặc F5 khoá cổng, mã 7, cần người xem phòng (P:305,574, V:421).

## 2. ĐẠT · Nhả phím và trả quyền
- V:291–318, D:199–240,256–277,425–428,749–769 tách do_luot và thu_nguoi. Đăng ký phím trước gửi. Khi thử người, trả quyền đo vẫn giữ chặn não.
- 24 ca giả trên phải (124), Space (49), món (87). Bỏ lượt, quá hạn, thiếu người, hết trận, thử người, lỗi sau gửi, SystemExit và CanNguoi đều nhả hết phím đo. Thử thêm trễ 9,2 s cũng trả quyền.
- D:443–494,686–699 chỉ nhận quyền dọn bóng khi rảnh. Giả não giữ hướng, vừa Space 8,3 ms, sai ID, bom thường hoặc x2 hay y2 trong tia đều không kích. Bóng đúng của mình ở (3,2) thì nhận quyền trước Space.

## 3. ĐẠT chốt trước khi đặt · Còn rủi ro sau khi đặt
- D:269–284,392–396 chặn túi cũ, thiếu khiên, số 0 và cả khi đã dính hai lần dù túi còn báo 2. Dọn bóng cũ vẫn có thể Space khi hết khiên. Đây là thao tác ngoài lượt.
- D:515–522,609–680 kiểm lại trong 0,6 s trước Space. Giả noi:0.15, gốc (7,6) còn 0,25 s. Chặn (9,6), lệch x2 thêm 8 px hoặc trễ xử lý 170 ms đều bỏ quả hai và rút xuống (8,7).
- D:470–494,596–602 xét cả hai vị trí. Giả dkl:13.5:5 kích ở +0,442 s, chồng 68 và 246 px², cùng dưới 256.
- **Giới hạn** D:515,625–627,702–708 ngừng kiểm lối khi đã ra lệnh rút. Giả bom mới ở (9,6) sau Space thứ hai 8,3 ms, cả noi:0.25 và noi:0.15 đều dính một lần. Nên theo dõi lối tới khi thoát tia.
- K:8–17 đã bỏ bốn đối chứng, hai cot:15 cuối đợt 1. **Nên bỏ** nemn:0, nemd:10, nemd:0 khỏi đợt 2 (K:23–28). Hai lần chắc dính đã hết dự phòng trong một trận. Lượt ba phải chờ trận khác.
- K:35–39, D:88–116,366–384,730–734,1178–1191. Thử --dot 3 bằng dữ liệu giả, dkl cần dk đạt, dkl:13.5:5 cần thêm ba bậc dkl. noi:0.15 cần đủ 0.30, 0.25, 0.20. Kế hoạch tự nhập ngoài --dot không có chốt này.

## 4. ĐẠT đường đánh thường · CHƯA giữ khoá tới hết phân tích
- V:364,377–408, P:306–307,429,536–545. Truyền 3 máy Cực khó thì cần 4 người. Mặc định vẫn 4 máy. Giả hai trận tốt trả 0, trận đầu lag trả 6, gục liền hai trận trả 3, dọn hỏng trả 9. Canh người, TERM và mã 11 đổi như mục 1.
- V:427,436 nay đóng khoá trước khi mổ bản ghi. Lô mới có thể chạy chồng lúc mổ. Nên đóng sau mổ trong finally như thứ tự cũ. Đo tắt mổ (D:1196). danh_lo.py:108–110 gọi C riêng.

## 5. CHƯA CHẠY THẬT
Trước trận thử đợt 1, sửa P:546–557 để từng ô phải khớp mẫu Rất dễ đã xác nhận độc lập khi dựng và trước mỗi F5. Thiếu mẫu thì dừng. Thử lại ca lệch 1 px ở mục 1.
<!-- DU -->
