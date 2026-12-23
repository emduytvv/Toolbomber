# Sửa `di_khe` sau soi vòng 2 (agent Opus, 23/12/2026 ~09:50)
Đọc `~/BomberTool/Bot_auto/tai_lieu/phan_tich/20261223_di_khe_soi2.md`, nhất là "Phán quyết Claude chính". Luật, file được sửa, điều cấm: như `tai_lieu/de_bai/codex_sua_di_khe.txt`.
Cây: `/private/tmp/claude-501/s/072625228524/scratchpad/wt_sua_khe`, nhánh `di-khe-sua`, từ 147bfaa (merge bot-auto trước).
Sửa, theo thứ tự:
1. **1a, 1b:** lúc dư mỏng đừng đổi hướng liên tiếp khi lệnh cũ còn đang trôi; so lối thoát tính từ chỗ thân tới SAU khi lệnh đang trôi chạy hết. Ca 235 ms và 205 ms của Codex phải không chồng hơn lúc tắt.
2. **6a, 2a (rung):** phím căn không đảo A→B→A trong 50 ms; đợi phím vừa bấm ăn rồi mới xét đảo, trừ khi tia ép. Ca thật: 232433 từ giây 35, g39,07-39,12 (trái / phải mỗi nhịp vì ngưỡng dư mỏng bật tắt liên tục: cần độ trễ hai ngưỡng); 014633 g44,823-44,871. Số đảo ở góc hai trục phải về gần mức tắt (30).
3. **Giữ cửa đặt:** số lần bị bác sát ranh 766 → 1.042. Sắp tới giờ thả thì đừng căn ra chỗ cửa đặt bác. Đây là nghi vấn chính của việc máy trúng giảm. KHÔNG nới cửa.
4. **2b1:** duyệt cú kéo cho cả phím cuối (nhánh dự phòng, chon_huong).
5. **2e:** nhãn / giây `tren` theo vết thật, bỏ cộng nhãn cũ qua khoảng trống.
6. **8a:** chỉ làm nếu gọn: đừng bấm quả múa khi đường ra dư ~0 và ô đang nhờ thùng sắp vỡ chắn tia.
Đo (tắt / 147bfaa bật / bản mới bật): 62 cảnh cũ + 37 cặp Codex (013513 014633 015302 013827, giờ đầu 40,7 + 13k; tính trúng tới khi bom cuối nổ): nửa ô, máy trúng, bom mỗi lượt trúng, vòng 2 quả, dính, hết đường, đảo A→B→A góc hai trục, số nhịp đứng yên, bị bác sát ranh. Bàn tay tắt phải 0 SAI.
Đích: nửa ô >= 50 %, máy trúng không kém tắt ngoài nhiễu, rung không hơn tắt. Không đạt thì báo số thật, không chỉnh ngưỡng cho đẹp.
Tối đa 2 tiến trình nặng qua `do_dac/nang.sh`, chia nhỏ từng lượt. Có thể có lô trận thật xen vào: việc nặng sẽ phải đợi, cứ để đợi. Không đụng game, không push, không gọi Codex. Trần ~60 phút. Viết vào `tai_lieu/phan_tich/20261223_di_khe_sua2.md` ở cây chính.
