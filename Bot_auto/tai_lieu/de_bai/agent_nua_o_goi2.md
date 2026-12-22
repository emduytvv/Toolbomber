# Đề bài gói 2: THẢ BOM + NỐI BOM theo tư duy nửa ô (23/12/2026 ~01:10)
Mục tiêu: nối bom tốt lên rõ (vòng 2 quả xong nhiều hơn, quả cuối sát hơn) mà không thêm dính / hết đường. Đi nửa ô chỉ tăng thật khi phần nối thôi kéo thân về giữa ô và thôi đẩy thân vào đường ra quá mỏng.
Bản gốc: commit 99eba43, làm trong git worktree của bạn.
Đọc trước: CLAUDE.md; CHOT.md mục 3 (dòng 22/12 đêm), mục 4 (nửa ô), 5, 8; `tai_lieu/thiet_ke/tu_duy_nua_o_TONG_HOP.md` + `tu_duy_nua_o_danh.md`; `tai_lieu/phan_tich/20261222_tu_duy_nua_o_soi1.md` mục 5, 6 + phán quyết; `20261222_noi_tut_chan_doan.md`; `tai_lieu/ban_giao/nua_o_goi1_ban_giao.md`; `tai_lieu/thiet_ke/mau_de_bai.md` (luật chung, danh sách CẤM sửa).

## Việc, theo thứ tự
0. CHẨN ĐOÁN trước khi code (~45 phút), mỗi ý có số + ca thật:
   a. Vì sao vòng 2 quả đứt sau quả 1 (lô 24: 28/38) và vì sao 84 % hẹn bỏ trước quả 1 (58 % hết mục tiêu). Cái nào sửa được bằng cách chọn hẹn chắc hơn / chọn lại mục tiêu, cái nào là địch đi thật.
   b. Vì sao bật `gio_than` + `hen_khi_noi` thì nối tụt (vòng 34 → 20, lỡ giờ 22 → 30, mốc giờ +2,05 s). Nghi: vào / ra khe trễ giờ bấm; đứng lệch > 12–15 px bị cửa bác `sat_ranh`.
   c. Các ca hết đường: não thả quả nối cuối khi đường ra chỉ dư 0,05–0,15 s rồi máy bịt lối (152905 g97,91, g95,21; 152551 g151,24; 153220 g59,21; 125856 g96,98).
1. THẢ TỪ KHE / GÓC: bỏ việc kéo thân về gần giữa ô để bấm khi thước chắc ô bom (`nua_o` ranh hàng +16, cột 20, tính trôi 0–30 ms) đã báo rơi đúng ô. Công tắc `vong.tha_khe`.
2. TRỐN THEO ĐIỂM + BẤM THEO ĐỒNG HỒ (bắt buộc bật CÙNG NHAU, từng làm vòng 6 → 2 khi tách): chỗ trốn gồm điểm nửa ô, thân an toàn tới khi tia tắt hẳn, có lối đi tiếp, máy gần thả thêm 1 quả vẫn sống; quả cuối bấm khi gốc còn ~0,30–0,33 s, tính trễ nhịp + hiện bom, không chờ "dư còn 0,075". Mỗi biên trừ đúng một lần. Nghỉ Space 0,12 s. Công tắc `vong.tron_diem`.
3. KHÔNG thả quả cuối khi đường ra quá mỏng mà máy ở gần lối ra (việc 0c). Công tắc `vong.ra_chac`.
4. Nếu 0a cho thấy đáng: hẹn chắc hơn (bớt hẹn ảo). Công tắc riêng.
5. Thử lại `gio_than` + `hen_khi_noi` trên nền 1–4: nửa ô, nối, hết đường.
KHÔNG đụng Đinh, Bóng điều khiển, Phi tiêu, pha farm, não boss. `mon/vong.py`, `nao/duong.py` dùng chung: chỉ thêm tham số, mặc định như cũ. Tắt hết công tắc = y hệt 99eba43 (mã băm chuỗi phím 2 trận).
Được sửa: `nao_pro/vong_noi.py`, `nao_pro/nao_pro.py`, `nao_pro/cua_pro.py`, `nao_pro/lap_don.py` (chỉ phần nối), `mon/vong.py` + `nao/duong.py` (chỉ thêm tham số), khối `vong` / `nua_o` của `thong_so_pro.json`, THÊM ca vào `kiem_pro.py`.

## Số nền (đo lại bản gốc trên cùng thước trước khi so)
Trận giả 285 cảnh: vòng đủ 2 quả 69, quả cuối ≤ 0,35 s 104/170, lỡ giờ 56, hết đường 2, dính 0, trúng 251, nửa ô 29,8 %. Lô 24 thật: gốc nối 15,1 %, vòng 2 quả 10, quả cuối ≤ 0,35 s 35 %.
Script: `do_dac/thu_nua_o/goi1/` (`ks2.py` bằng code thật, `GOC_BA=` trỏ tới Bot_auto của worktree bạn), `do_dac/thu_nua_o/danh/`.

## Tự kiểm
Bàn tay (325/0 ở gốc) + ca mới phải SAI trên gốc; trận giả: sàng lô 24 + 21 ở HAI mốc giờ (0 và +2,05 s), bản cuối đủ 285; ca bắt buộc `--gio ca` ± 50 ms; nhịp p99. Nhiễu lớn: ghép cặp theo cảnh, nói rõ chênh nào nằm trong nhiễu. Không ca nào từ sạch sang dính.
Tối đa 2 tiến trình Python nặng, `nice -n 15`. Bộ canh `do_dac/giu_cpu.py` tự ngưng tiến trình thừa (trạng thái T = đang xếp hàng): đừng giết, đừng tự chạy tiếp. Khi có trận thật, `nang.sh` tự đợi: bình thường, NHƯNG lệnh không qua `nang.sh` phải tự dừng khi `/tmp/sacnuoc_dang_danh` đang bị giữ (chạy mọi việc nặng qua `nang.sh`).
Được commit trong nhánh worktree (không push, không gộp). Không mở game, không gửi phím, không chạy codex, không sinh agent con. PY = `~/SacNuocAutoClick/.venv/bin/python`. Bản ghi thiếu thì đọc ở `/Users/duy/Toolbomber/Bot_auto/do_dac/ban_ghi/`.
Bàn giao: `tai_lieu/ban_giao/nua_o_goi2_ban_giao.md` trong worktree. Ngân sách ~3 giờ; hết giờ dừng ở bước đã sạch, cái chưa đạt để TẮT.
Thư mục tạm: `/private/tmp/claude-501/s/072625228524/scratchpad/goi2/`.
