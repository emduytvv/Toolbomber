# Đề bài: Đinh lướt trên MẠNG NHANH (23/12/2026 ~02:05)
Lô 25 (8 trận thật, máy mới, trễ mạng p50 11 ms): cả 4 lần dính (1 não cũ, 3 não mới) đều là Đinh lướt. `cham/do_luot.py` đo mọi cú lướt:
| | Space → tia ô Đinh hiện | dính |
|---|---|---|
| Máy cũ (rtt 36–50 ms), 12 cú | sớm nhất 40, giữa 66, muộn 96 ms | 0 |
| Máy mới (rtt 11 ms), 18 cú | sớm nhất **21**, giữa **37**, muộn 75 ms | **4** |
Công thức thoát (dx − 4)(dy − 1) > 164 lúc nổ đúng cả 4 ca: 161 (013827 g35,33), 147 (014633 g60,03), 139 (015302 g36,99), 104 (015302 g53,15: phím vừa đảo từ trái sang phải đúng nhịp Space, `huong_cu` 1). `mon/don_no.py` `nguong_luot` giả định nổ sớm nhất 0,035 s.

## Việc (worktree của bạn: đưa nhánh lên bot-auto mới nhất trước; bản lùi `dinh-luot-lui-chua-dat` KHÔNG gộp, chỉ lấy ý)
1. Đọc: `tai_lieu/phan_tich/20261222_dinh_khong_khien_soi1..3.md` + phán quyết. Chạy lại `cham/do_luot.py` lấy số nền.
2. Giờ nổ sớm nhất theo mạng THẬT lúc đó: từ trễ mạng game đo (`tt` / `s["tre_mang"]`), vd sớm nhất ≈ rtt + 8–10 ms, kẹp [0,015; 0,035]; mạng chậm thì y như cũ. Chỉ não pro (tham số, mặc định như cũ cho não boss). Mạng chập chờn thì lấy mức sớm (an toàn).
3. Cửa sổ bấm sẽ hẹp hẳn (tốc 320, dy 13,5: ngưỡng ~11,7, trần 13,2 px; mỗi nhịp đi 2,6 px) nên phải có cách bấm trúng cửa sổ: xét dy sâu hơn (14–15,5), chạy từ xa hơn, hẹn giờ bấm giữa hai nhịp, hoặc cách khác. Chọn cách ĐƠN GIẢN nhất đạt số.
4. Không Space ở nhịp phím vừa đảo / thân chưa chạy ra đúng hướng (#8). Lỡ cửa sổ thì KHÔNG đứng chờ trong ô có Đinh khi có tia sắp tới: né bình thường được ưu tiên (lỗi NẶNG của soi 3).
5. Rà các số khác trong não pro giả định mạng chậm: `dinh_no`, kíp kích → nổ, Phi tiêu, bom hiện sau Space (`hien_min` 0,20 / `hien_truoc`), `tre_cu`... Đo lại trên 9 trận máy mới (013159 013827 014332 014948 013513 014018 014633 015302 191547) so 12 trận máy cũ; bảng số cũ / mới; số nào sai theo hướng NGUY HIỂM thì sửa, còn lại chỉ ghi.
Số phải đạt: lưới giả phải dùng giờ nổ lấy từ bảng ĐO máy mới (21–75 ms) chứ không 35–39 ms: dính 0 hoặc gần 0; số cú lướt nổ được không tụt quá nhiều so bản gốc trên cùng lưới (báo thật). Lưới cũ (mạng chậm) không xấu đi. Đinh bỏ dở / sót sàn: đếm.
Bàn tay đạt hết + ca mới dựng từ 4 ca dính thật (phải SAI trên bản gốc). Bộ kiểm boss đạt hết.
Luật chung như đề trước (`agent_dinh_khong_khien.md`): chỉ worktree, 1 tiến trình nặng qua `nang.sh`, commit trong nhánh, không mở game, không codex. Không bật lại kiểu Đinh bật khiên. Bàn giao: `tai_lieu/ban_giao/dinh_mang_nhanh_ban_giao.md`. Ngân sách ~90 phút.
