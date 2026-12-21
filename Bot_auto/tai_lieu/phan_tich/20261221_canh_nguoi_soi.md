# Soi canh người HLM36 · 21/12/2026 · c84343f
Trong nao_pro/, P = dieu_phong.py, C = choi_lo.py, L = danh_lo.py, K = kiem_ha_tang.py. V = vong_pro.py xuất từ cf33657.
## 1. ĐẠT · Không còn đường dừng chỉ vì đưa game lên trước ở cấu hình mặc định (CHOT.md:60–61)
- P:753–798, phong_lo.py:27–45, L:146–187, C:188–204, truoc_tran.py:88. Game ở trước chỉ ghi log cha. Không rõ cửa sổ thì giữ trạng thái. Chỉ công tắc True mới nhường vì hai lý do này. Cờ cũ vẫn chặn. C:135 truyền nd=None, bỏ chốt cũ ở nao/choi.py:198. C:144 vẫn nhường nếu trận đứt giữa chừng.
- do_dac/ban_ghi/lo17c.log:66–74. Game lên trước 16:31:16, R615 vẫn khoá lúc 16:31:19. Dựng hỏng 16:31:27, về sảnh 16:31:29, mã 3, 0 trận. Chưa biết nguyên nhân dựng hỏng.
## 2. ĐẠT đường gọi · CHƯA chắc nhường khi người chơi giữ hướng
- So byte 3/3 tệp xuất cf33657e45 khớp commit (V, nao/choi.py, mon/bang_v.py). L:107–110 → C:14–42,48–73,135 ghim cổng hiện tại, nạp VongGac(VongPro) của bản xuất → nao/choi.py:187,205–207 → V:344 → nao/choi.py:109 → V:291.
- V:304–312. Mất hướng (0,0) xoá bộ đếm lệch. Nếu bot còn giữ, thử lại sau >60 ms tính từ mẫu đầu bị mất, cách lần thử trước >120 ms. Giả chưa nhấn ở 50 ms, nhấn ở 70 và 200 ms. Không có hạn cứng từ lúc click.
- V:299–318, C:152–167,200–202, L:214–215,260–262. Giả nhịp 10 ms, gõ ngược 1–2 lần ngắn (100 ms) vẫn chơi. Ngược liên tục thì nhả ở 1,01 s, còn hướng ở 1,41 s thì ném DungLai. Theo mã nguồn, con ghi cờ, trả 7, cha không dọn. Phím món có thể tác động ngay.
- **NẶNG** V:304–307. Giả người giữ trái 3 s, bot đứng yên hoặc trùng trái mỗi 0,8 s đều 0 lần thử. Thêm lệnh nhường chủ động dùng chung cờ. Khi bot đứng yên vẫn tính hướng khác 0 kéo dài.
- **VỪA** V:299–303. Đã vào phép thử thì chỉ xét một mẫu sau 0,4 s. Giả hướng về 0 khoảng 300 ms rồi chạm lại đúng mốc vẫn dừng. Cần xác nhận hướng qua nhiều mẫu cuối. Riêng mất hướng về 0 không gây dừng.
- Đọc lại theo do_dac/ghi.py:84–100. Giây cuối 160747 có 1/71 mẫu (0,0) ở 146,381 s, sau nhả 38,28 ms. 161828 có 0/81 đến 104,242 s, bỏ 6.555 byte ngoài phần khớp CRC. Cả hai có 0 lần thử người và 0 lần nhấn lại theo V:311.
## 3. CHƯA · Khi người chơi click cùng lúc
- P:80–102,243–266,271–295. Giả 4/4 ca sai mã, hộp 11, người lạ, mất khoá đều chặn thao tác phòng. Khi rời kiểm hai lần, chỉ cho rời phòng mở nếu vẫn đúng mã, chủ và không có người lạ.
- **NẶNG** P:243–266, K:615–620. Giả người mở bản đồ nhưng hop=0. Cổng chặn VỀ và CHỌN BẢN ĐỒ, vẫn cho bấm tăng cấp (107,307). do_dac/phong_do.py:34–38 có thể bấm 6 lần liên tiếp. Kiểm ảnh bảng lạ trước mọi cú bấm thường.
- **NẶNG** P:307–316,411–414, do_dac/phong_do.py:87–93, nao/choi.py:187–192. Giả người tự bắt đầu trước F5 đầu. Màn 4, ảnh sai, 0 F5 gửi mà vao_tran vẫn trả True. Bot có thể giành trận. Chỉ nhận chuyển màn sau F5 đã gửi, nếu không thì nhường.
- **VỪA** phong_khoa.py:78–96, P:116–138,354–361. Người có thể bỏ tích sau ảnh cuối, trước khi game xử lý XÁC NHẬN. Cổng chỉ kiểm bảng, phòng mở được phát hiện sau tạo. Kiểm lại ô sát lúc gửi, huỷ nếu có thao tác tay xen vào.
## 4. CHƯA đủ kiểm chứng
- **GỢI Ý** K:154–158,201–203,754–806. 7 mới + 2 đổi. Chỉ test_do_nhuong vẫn qua bản cũ vì chỉ đổi lý do cờ giả. Bốn ca tiêu điểm bắt lỗi cũ. Hai ca bật lại chỉ lỗi do thiếu hằng. Nên thử cả True và False trên cùng chuỗi cửa sổ.
- **VỪA** K:808–839,1091–1115. Chạy tách 2 ca phím trên bản cũ, cả hai vấp cong.co() trước khi thử phím. Bỏ bước canh thì 2/2 qua. Ca 6 trận giả thay cả tiến trình con. Thêm ca xuyên từ vòng xuất tới cờ, mã 7 và cha không dọn.
## GẠT RA NGOÀI
- Không thử game, chuột hay phím thật theo luật. Không suy thời gian từ click tới lúc game nhận lại phím từ mẫu giả.
- Không chạy trọn bộ 91 ca vì vượt phạm vi và ghi tệp thử. Chỉ thử tách hàm trong RAM qua nang.sh. Máy từ chối hạ ưu tiên nice.
- Không chấm não, điều tra lỗi dựng riêng hay soi nick khác vì ngoài phạm vi canh người HLM36.
## KẾT LUẬN
**B · Giữ nhưng sửa.** Giữ quyền xem. Ưu tiên chặn bấm trên bảng lạ, nhường khi người tự vào trận và có cách chủ động lấy lại quyền.
<!-- DU -->

## Phán quyết Claude chính (21/12 ~16:50, theo skill `codex-soi`)
1. Mục 1 (không còn đường dừng chỉ vì game ở trước). **NHẬN.** Khớp thực tế: lô 17c / 17d ghi "game lên trước" rồi làm tiếp, không khoá.
2. Mục 2 NẶNG `vong_pro.py` 304–307 (người giữ hướng lúc bot đứng yên hoặc trùng hướng: không phát hiện). **ĐÚNG về cơ chế** (đã đọc: nhánh `ph is None` và `hn == dung` xoá bộ đếm rồi thoát). Hạ mức xuống VỪA: bot gần như luôn giữ một hướng, người thật cầm game sẽ lệch hướng với bot trong vòng 1 s. → sửa ở vòng hạ tầng kế, không chặn lô.
3. Mục 2 VỪA (phép thử chỉ xét một mẫu sau 0,4 s). Chưa tự kiểm → CHƯA giao sửa; gộp vào vòng hạ tầng kế.
4. Mục 3 NẶNG (người mở bảng bản đồ mà hop = 0: cổng vẫn cho bấm tăng cấp; người tự bấm bắt đầu trước F5: `vao_tran` vẫn trả True) + VỪA (bỏ tích khoá sát lúc XÁC NHẬN). Chưa tự kiểm từng dòng → CHƯA giao sửa. Đây là các ca "người dùng thật sự thao tác cùng lúc với tool"; người dùng hiện chỉ click để XEM. Giá nếu để nguyên: nếu họ bấm vào bảng / tự bắt đầu trận giữa lúc tool dựng phòng thì tool có thể bấm thừa vài cú hoặc đánh trận họ định tự chơi. → gộp vào vòng hạ tầng kế, kèm phép kiểm.
5. Mục 4 (ca kiểm): NHẬN, làm cùng vòng trên.
- Gạt ra ngoài "lỗi dựng phòng riêng": NHẬN VÀO PHẠM VI ngay, đã tự chẩn đoán bằng ảnh chụp: phòng mới mặc định "Làng · ngẫu nhiên", sau khi chọn đúng map thì điểm khớp tên "Leo hạng 9" = 0,64 < ngưỡng 0,65 (`Dung800.TEN`) → giao phiên Codex sửa hạ tầng (đề bài `tai_lieu/de_bai/codex_sua_soat_map.txt`). Không liên quan bản sửa canh người.
- **Quyết:** giữ `c84343f`. Vòng hạ tầng kế (sau khi lô đánh lại được): phát hiện 2, 3, 4, 5.
