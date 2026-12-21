# Đề bài: làm nốt BẢNG THEO DÕI cạnh game (21/12/2026 ~19:50)

Mục tiêu: người dùng nhìn một cửa sổ cạnh game HLM36 là thấy ngay thông số địch (bước 1), của mình và bảng di chuyển của mình. Lời người dùng: "làm 1 tab bên cạnh để thể hiện thông số đó lên bao gồm cả ảnh icon, giao diện dễ nhìn để từ lần sau tôi theo dõi cho dễ, bao gồm cả bảng move giao diện của nhân vật mình".
Bản đầu đã chạy, commit `699a6ec`: `nao_pro/bang_theo_doi.py` (đọc docstring trước), icon ở `nao_pro/mau/icon/`, `dieu_phong._mo_song` + `BoGhiGac._viet` chép bản trực tiếp, `danh_lo.Lo.mo_bang` tự mở cửa sổ. Ảnh mẫu: `/private/tmp/claude-501/s/366119877098/scratchpad/bang1.png`, `bang_rank.png`.

6 dòng của bước 1 (bảng phải thể hiện đủ): pet gì + còn mấy lượt cứu; còn Kim không, mấy khiên, mấy Lò xo, mấy món dame; tốc + tầm bom; giờ khiên của địch và của mình; phản xạ thật + thói quen rẽ từng đối thủ; luật rank (không khiên tự động, hết giờ là hoà).

> **ĐỔI ~19:55 (người dùng): "làm thành 2 tab riêng, 1 tab địch 1 tab mình cho dễ nhìn, bảng di chuyển cho to xíu dễ nhìn".** Hai cửa sổ riêng hiện cùng lúc trong một tiến trình: "Theo dõi ĐỊCH" và "Theo dõi MÌNH" (bảng di chuyển là phần chính, ô bàn 26–30 px); nhớ vị trí người dùng kéo; đóng cả hai mới thoát; `--png` ra hai ảnh.

## Việc
1. **Thử trực tiếp 1 trận tập** (được phép, không hỏi): từ `Bot_auto/`,
   `python3 do_dac/chay_roi.py do_dac/ban_ghi/thu_bang.log bash -c "cd ~/BomberTool/Bot_auto && ~/SacNuocAutoClick/.venv/bin/python -u nao_pro/danh_lo.py --cu 699a6ec --moi 699a6ec --so 1 --ten thu_bang; echo XONG_THU ma \$?"` (in PID; chờ nền theo PID, không ngồi `sleep` dài).
   Codex đang chạy song song và hay giữ khoá việc nặng: mã 10 (bận) thì thử lại sau 20 s, tối đa ~15 lần. truoc_tran báo máy tải cao thì đợi vài chục giây rồi thử lại. KHÔNG dừng tiến trình của Codex.
   Kiểm: cửa sổ tự mở, đặt cạnh game, số chạy theo trận, không giành tiêu điểm, CPU của cửa sổ lúc chạy đều (đang đo ~25 % lúc mới mở, mục tiêu ≤ 15 % một nhân: vẽ thưa hơn hoặc chỉ vẽ khi có mẫu mới), trễ hiển thị. So `mẫu→phím` p50 / p99 của trận này với lô 19 (3,6–3,8 / 7,9–8,4 ms) để chắc bot không chậm đi.
   Chụp cửa sổ theo dõi và cửa sổ game thụ động (không bấm): `/private/tmp/claude-501/s/366119877098/scratchpad/chup.py <pid game> <giây> <thư mục>` chụp game mỗi 0,2 s; PID game HLM36 lấy bằng `PY nao_pro/phong_lo.py kho`.
2. **Cắt icon thật** cho ô còn đang là chữ: `kim, phi_tieu, keo, bay_chuot, vo_chuoi, kinh_soi, tang_hinh, pet` (Thủy Long). Nguồn: ảnh game chụp trong trận (thanh món ô 1–8, bảng V bot tự mở lúc đầu trận, thú cưng cạnh nhân vật ở phòng chờ) hoặc ảnh có sẵn trong kho (`../train/mau`, `../treo/mau`, `../cap/mau`; mẫu Kim có thể ở `vp_kim.png`). Tách nền, cỡ ≥ 32 px, đúng tên file như khoá trong `TUI` / `O_DICH`. Không vẽ tay icon giả; không có ảnh thật thì để ô chữ và báo lại.
3. **Icon mặt nhân vật / máy** cạnh tên nếu cắt được từ ảnh thật (mã máy N01–N04 của HUD hoặc phòng chờ). Không được thì thôi.
4. **Soi lại giao diện bằng ảnh** (`--xem FILE --tu GIAY --png`): ít nhất 4 lúc khác nhau (đầu trận còn thùng; địch đang bị nhốt; có khiên đang chạy; gần hết giờ + có địch gục) và một ảnh kiểu đánh rank 1 đấu 1. Chữ không tràn, không đè, không cắt; số quan trọng đọc được trong nháy mắt. Sửa chỗ xấu.
5. Số phải ĐÚNG: đối chiếu 3 thời điểm giữa bảng và bản ghi (`mon/so_dich.py` `xem()`, `tui`), nhất là giờ khiên, số Kim còn, tầm bom. Số suy ra phải nhìn ra là suy ra (đang dùng dấu ≤).

Được sửa: `nao_pro/bang_theo_doi.py`, `nao_pro/mau/icon/*`. CẤM sửa mọi file khác (nhất là `mon/`, `cham/`, `do_dac/`, `nao/`, `nao_pro/dieu_phong.py`, `danh_lo.py`, `thong_so_pro.json`, code não, CLAUDE.md, CHOT.md, NOI_TIEP.md); cần đổi thì ghi vào báo cáo.
An toàn: không bấm gì trong game ngoài lệnh đánh trận ở việc 1; không mở túi đồ, không mua, không đụng 2 game nick khác; cửa sổ chỉ đọc file, không giành chuột / bàn phím. Không commit git, không tạo .bak. Không chạy `codex`. Tên file / khoá không dấu, chữ hiện cho người dùng có dấu.
File tạm: `/private/tmp/claude-501/s/366119877098/scratchpad/bang_agent/`. PY = `~/SacNuocAutoClick/.venv/bin/python` (3.9, không có Pillow; có cv2, AppKit).

Báo lại (ngắn): việc nào xong, số đo (CPU, trễ, mẫu→phím), icon nào còn thiếu và vì sao, đường dẫn ảnh chụp cuối (4 lúc + rank + ảnh cửa sổ thật cạnh game), kết quả trận thử (mã, dính, dọn phòng), điều cần người dùng quyết.
