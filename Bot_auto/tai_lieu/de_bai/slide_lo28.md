# Đề bài: SLIDE PDF kết quả LÔ 28 (24/12/2026, làm qua đêm, người dùng xem buổi sáng)

Bạn là agent làm slide. KHÔNG sửa code não, KHÔNG dùng game, KHÔNG push git, KHÔNG commit. Chỉ ghi trong `tai_lieu/slide_nguon/lo28/` (nguồn, hình) và xuất `tai_lieu/lo28_ket_qua.pdf`.
Thư mục gốc: `/Users/duy/Toolbomber/Bot_auto`. Python: `~/SacNuocAutoClick/.venv/bin/python` (không có Pillow). Lệnh nặng (phát lại trận, vẽ nhiều khung) chạy qua `do_dac/nang.sh <lệnh>`, tối đa 2 việc nặng cùng lúc (người dùng chốt CPU ≤ 50 %; có bộ canh sẽ tạm ngưng tiến trình thừa, đứng hình một lúc là bình thường).

## Người đọc
Người dùng là người chơi pro của game "Sặc Nước Online" (kiểu đặt bom), KHÔNG phải kỹ sư. Họ chủ yếu KIỂM và DUYỆT. Họ đã dặn:
- slide luôn là PDF; cách in: `tai_lieu/slide_nguon/in_pdf.md` (đọc trước). Mẫu slide cũ: `tai_lieu/slide_nguon/lo27_viet.py`, `di_ray_viet.py`; PDF cũ để xem phong cách: `tai_lieu/lo27_nua_o_muc1.pdf`, `tai_lieu/di_theo_ray_bao_cao_2312.pdf`.
- chữ tiếng Việt có dấu, câu ngắn, đơn giản; điều phức tạp phải có HÌNH từ trận thật (sân 15 × 13 ô, ô 40 px), không giải thích px / toạ độ chỉ bằng chữ;
- báo cáo + mọi câu hỏi gom trong MỘT slide; câu hỏi dạng 2–4 lựa chọn; ít câu hỏi nhất có thể;
- báo lô luôn kèm bảng từng món (Đinh, Phi tiêu, Bóng điều khiển: dùng · trúng · gặp khiên · hụt) trước / sau;
- điều đo ra khác cách họ đang nghĩ phải nói thẳng, có hình.
Tối đa khoảng 10 trang. Trang đầu là kết luận, đọc 20 giây hiểu ngay.

## Bối cảnh (đủ để viết đúng)
- "Đường nâng cao" (ray): mỗi ô có 3 vạch cố định (trái, phải lệch 17 px so với giữa cột; dưới lệch xuống 8,5 px). Bot pro đi sát các vạch này thay vì giữa ô. Người dùng chốt: cổng lô 28 = (1) đi trên đường ổn, nhắm 60–75 % thời gian; (2) KHÔNG ĐỨNG YÊN (kể cả đợi dưới 0,1 giây; buộc chờ thì đi qua lại trên vạch, không vào giữa ô; "lắc cũng giống đứng yên"); (3) không dính bom. Hạ máy, nối bom, dùng món: CHỈ BÁO KÈM, chưa sửa (người dùng sẽ dạy nối + món sau).
- Đo hiệu quả chỉ tính từ lúc farm xong (pha đánh), trận 4 máy Cực khó, map Thuyền Chiến 15. Lô = 3 trận chỉ bản mới.
- Điều người dùng chốt (đọc khối "★ ĐI THEO ĐƯỜNG NÂNG CAO NHƯ ĐI TRÊN RAY" trong `CHOT.md`, nhất là các dòng 21:45 → 23:45 ngày 23/12).
- Diễn biến qua đêm: `NOI_TIEP.md`, các mục "23:50 QUY TẮC QUA ĐÊM", "24/12 00:35", "24/12 02:05".

## Số liệu (đã chấm, dùng đúng số trong file; KHÔNG tự bịa, số nào không có thì ghi "chưa đo")
Lô 28 = bản `noi-ray 1b89389` (ray `1f123b9`), 3 trận mạng sạch: `do_dac/ban_ghi/20261224_020128_pro.jsonl.gz`, `…_020441_…`, `…_020722_…`.
- Thước đi trên đường: `do_dac/ban_ghi/lo28_thuoc.txt` (bảng "BẢNG GỘP LÔ": số chính 68,7 %; từng trận 71,9 / 61,3 / 71,0; ở liền một ô > 0,3 s 13,8 %). Lô 26 = 24,5 %, lô 27 = 45,3 % (ở liền một ô 23,5 % / 17,5 %): chạy lại `do_dac/nang.sh ~/SacNuocAutoClick/.venv/bin/python cham/do_ray.py --lo 26 27` nếu cần thêm dòng.
- Bảng điểm: `do_dac/ban_ghi/lo28_bang_diem.txt` (dính 0, bị nhốt 0, mất khiên 0; thắng 1/3; máy chết 8; nhốt do bom mình 2,71 / phút; gốc múa đã nối 32/188 = 17,0 %; món: Đinh dùng 9 · ích 8 · gặp khiên 0 · phí 1; Bóng điều khiển dùng 9 · ích 0 · gặp khiên 4 · phí 5; Phi tiêu ném 0). Số lô 27 để so: chạy `do_dac/nang.sh ~/SacNuocAutoClick/.venv/bin/python -B cham/bang_diem.py do_dac/ban_ghi/20261223_095952_pro.jsonl.gz do_dac/ban_ghi/20261223_100307_pro.jsonl.gz do_dac/ban_ghi/20261223_100621_pro.jsonl.gz` (lô 26: 040054, 040409, 040723, 041037 cùng ngày 23/12).
- Đứng yên theo vị trí (`cham/dung_yen.py`: không dịch quá 1 px trong ±40 ms, từ lúc farm xong): lô 26: 2,9 / 4,7 / 5,2 / 6,7 % (gộp 4,9 %); lô 27: 1,7 / 2,2 / 1,6 % (gộp 1,9 %); lô 28: 2,1 / 3,4 / 1,8 % (gộp 2,3 %). Các trận tập của bản ray trong đêm: tập 4 (bản `c9153b4`, 23:11) 5,2 %; tập 5 (bản `2b114d0`, 00:16) 10,5 %; tập 6 (bản lô 28, 01:57) 1,2 %. NÓI THẬT: lô 28 đứng yên ngang lô 27 (bộ lái cũ), giảm mạnh so với các bản ray đầu đêm; chưa về 0. Còn 6 đợt ≥ 0,3 s trong 3 trận: 020128 giây 48,31 (0,73 s), 139,78 (0,36), 87,64 (0,33); 020441 giây 139,95 (1,32 s), 141,33 (0,96 s); 020722 giây 45,05 (0,76 s).
- Vì sao còn đứng (theo lý do): người dựng đang viết `tai_lieu/phan_tich/20261224_lo28_dung_yen.md` (khoảng 20–30 phút nữa có). Làm các trang khác trước; có file thì thêm một trang "đứng yên còn lại ở đâu" kèm hình 1–2 đoạn. Chưa có lúc bạn xong thì ghi "đang mổ".
- Sáu trận tập trong đêm (bảng nhỏ, để người dùng thấy tiến trình): tập 4 `c9153b4`: 73,4 % trên đường, đứng yên 5,2 %, dính 0; tập 5 `2b114d0`: 69,6 %, 10,5 %, dính 0 (mạng không sạch); tập 6 `1b89389`: 65,9 %, 1,2 %, dính 0. Log: `do_dac/ban_ghi/tap_ray_4.log` … `tap_ray_6.log`, thước `tap_ray_N_thuoc.txt`.
- ĐIỀU MỚI ĐO RA, KHÁC CÁCH ĐANG NGHĨ (phải có một trang riêng, có hình trận thật): "LÕI 25 PX" của quả bom mình vừa thả: `tai_lieu/phan_tich/20261224_luat_25px.md`. Nói đơn giản: vừa thả bom, mình còn đứng đè lên ô bom thì đi đâu cũng được; nhưng một khi thân đã ra xa tâm bom 25 px (hơn nửa ô một chút) thì KHÔNG quay vào lại được nữa, dù trông như vẫn còn chạm ô bom; giữ phím về phía bom là đứng im. Hai người đo độc lập ra cùng luật (17 / 17 và 27 / 27 lượt bị chặn đều dừng đúng 25 px). Đây là nguyên nhân chính làm trận tập 5 đứng yên 10,5 %; đã đưa luật vào bot và vào bàn thử. Hình: lấy ca thật ở trận `20261224_001646` giây 113,45 (thân ô 107, bom ô 121) hoặc 148,45 (thân ô 155 giữ trái về bom 154 vừa thả), vẽ sân quanh đó: ô bom, vòng lõi 25 px, vị trí thân, mũi tên phím đang giữ, chữ "bị chặn ở đây 2,2 giây".
- Lỗi tìm ra và sửa trong đêm (một trang, mỗi lỗi một dòng, lời thường): (1) bot có thể đứng đợi cách chỗ an toàn 16 px, ngay chỗ sắp cháy (người soi tìm ra, đã sửa); (2) luật lõi 25 px; (3) bot lắc tại chỗ tới 0,9 giây vì hai phần của bot cãi nhau về phím; (4) bot báo "kẹt" oan ở hàng dưới cùng của sân nên đứng; (5) đang chạy thoát thì bị việc nối bom giành lái; (6) chạy thoát sát giờ mà vẫn cố vòng ra vạch nên chậm. Nguồn: `tai_lieu/phan_tich/20261224_noi_ray_code_soi3.md` (có mục "Phán quyết Claude chính"), `NOI_TIEP.md`.
- Còn vướng (một trang, nói thẳng): thắng 1/3 và nối bom tụt (gốc múa đã nối 17,0 %; so với lô 27 lấy từ bảng điểm bạn chạy) vì phần nối trên ray chưa làm (người dùng dạy sau); Bóng điều khiển 0 trúng / 9 lần; lúc đợi bot còn ở giữa ô khoảng 12–13 % thời gian đợi (đo trên bàn thử); thời gian từ lúc đọc game tới lúc bấm phím p99 khoảng 11 ms (trước ray khoảng 10 ms; xem `lo28.log` dòng "mẫu→phím"); bản cuối chưa được Codex kiểm chéo (đang làm); một cảnh trên bàn bot thả quả nối lúc dư mỏng khi có máy sát bên.

## Hình / video trận thật (bắt buộc có)
1. Hình so cách đi: cùng một sân, vệt đi của bot trong pha đánh ở một trận lô 27 và một trận lô 28 (ví dụ 20–40 giây liên tục, hoặc mật độ cả pha đánh), có kẻ sẵn các vạch đường nâng cao để thấy lô 28 bám vạch hơn. Hàm đọc bản ghi và hình học vạch: xem `cham/do_ray.py` (dải đường: dọc 14,5–20 px từ giữa cột, ngang 6,2–10,8 px dưới giữa hàng) và các script vẽ cũ trong `tai_lieu/slide_nguon/` (`dung.py`, `xem.py`, `lo27_viet.py`) và `do_dac/thu_nua_o/`. Bản ghi: mỗi dòng JSON; dòng có `"nguoi"` là danh sách người chơi, phần tử có `[0] == true` là mình, `[5]`, `[6]` là x, y (px sân, ô = 40 px); `"gio"` là giây trận; pha đánh bắt đầu ở "Mảng từ giây" đầu tiên trong `lo28_thuoc.txt` (020128: 36,90; 020441: 45,42; 020722: 44,94; lô 27: 095952: 32,27; 100307: 41,40; 100621: 43,89).
2. Hình cho trang lõi 25 px (mô tả ở trên).
3. Nếu làm được trong ~30 phút: một video mp4 20 giây vệt đi của bot ở một trận lô 28 (kiểu `tai_lieu/di_ray/goi1c_20giay.mp4`; công cụ dựng video cũ nằm ở cây `/Users/duy/Toolbomber/.claude/worktrees/di-ray/Bot_auto/do_dac/thu_nua_o/di_ray/`), lưu `tai_lieu/di_ray/lo28_20giay.mp4`. Không kịp thì bỏ, ghi rõ là chưa làm.
Hình biểu đồ số (cột / đường) thì đơn giản, nhãn tiếng Việt, số ghi thẳng trên cột.

## Trang cuối: câu hỏi cho người dùng (dạng lựa chọn, 3–4 câu, mỗi câu 2–4 đáp án, đáp án đề xuất để đầu và ghi "(đề xuất)")
1. Phần ĐI TRÊN ĐƯỜNG + KHÔNG ĐỨNG YÊN của lô 28: (a) Đạt, chuyển sang dạy nối bom trên ray (đề xuất nếu bạn xem trận thấy ổn) · (b) Chưa đạt, còn đứng / lắc: chỉ chỗ, sửa tiếp phần đi · (c) Cần xem thêm trận trực tiếp rồi mới nói.
2. Đang đi giữa một đoạn mà đích đổi: (a) Giữ như hiện nay: đi tới giao điểm rồi mới quay (đúng điều đã chốt) · (b) Cho quay đầu ngay giữa đoạn (đo thử trên bàn: tới đích nhanh hơn 157 → 182 px/giây, đứng yên cũng giảm; chưa thử trận thật). Kèm một hình nhỏ minh hoạ hai cách.
3. Lúc buộc phải đợi mà vạch gần đó không an toàn: (a) Được ở giữa ô nhưng vẫn phải di chuyển (đề xuất) · (b) Vẫn phải tìm vạch khác dù xa hơn · (c) Trường hợp này cho đứng yên.
4. Sao lưu: (a) Đã xem xong, cho đẩy GitHub + iCloud · (b) Chưa, đợi báo dừng.

## Cách làm và nộp
- Viết HTML mỗi trang một `<section>` 1920 × 1080 theo `in_pdf.md`, in PDF bằng Chrome headless, rồi MỞ từng trang PDF ra xem (đổi sang PNG bằng `sips` hoặc `qlmanage`, đọc bằng công cụ Read) để kiểm chữ tràn, hình vỡ, số sai trước khi nộp.
- Đối chiếu lại MỌI con số trên slide với file nguồn trước khi nộp; số nào tự tính thì ghi cách tính trong báo cáo nộp.
- Báo cáo nộp (ngắn): đường dẫn PDF, số trang, hình / video đã làm, số nào tự tính, chỗ nào còn "chưa đo / đang mổ".
