# Đề bài: GÓI 1b "đi theo ray": sửa các điểm nợ của `ray.py` / `lai_ray.py` (vẫn chạy NGOÀI não) · agent Opus high · 23/12

Cây làm việc: `/Users/duy/Toolbomber/.claude/worktrees/di-ray` (nhánh `di-ray`, commit `ff0e828`), thư mục `Bot_auto/`. Viết tiếng Việt có dấu. Khoảng 60–75 phút. KHÔNG nối vào não, không đụng game.

## Đọc trước
1. `/Users/duy/Toolbomber/Bot_auto/tai_lieu/ban_giao/ray_goi1_ban_giao.md` (bàn giao gói 1: file, số, ca dính, điểm nợ).
2. `/Users/duy/Toolbomber/Bot_auto/tai_lieu/thiet_ke/di_theo_ray.md` phần A và B1–B6 (bản đã sửa sau soi, commit `5dab785` ở cây chính; cây `di-ray` có bản cũ hơn, đọc bản ở cây chính).
3. `/Users/duy/Toolbomber/Bot_auto/CHOT.md` mục 3 khối "★ ĐI THEO ĐƯỜNG NÂNG CAO NHƯ ĐI TRÊN RAY" và mục 5 (luôn giữ ≥ 1 phím).
4. `/Users/duy/Toolbomber/Bot_auto/tai_lieu/phan_tich/20261223_thiet_ke_di_ray_soi1.md` phát hiện #5, #13–#17 và mục "Phán quyết Claude chính".
5. `/Users/duy/Toolbomber/CLAUDE.md` mục An toàn, Quy ước.

## Việc
1. **Giờ tính.** Hiện p50 0,3 ms nhưng p99 ~13 ms, lớn nhất ~80 ms (lúc không có tuyến thì tìm hết sân nhiều lượt). Đích: p99 ≤ 2 ms, lớn nhất ≤ 5 ms trên máy này (đo bằng đúng cách đo cũ để so). Nhịp nào hết ngân sách thì cắt sang nhịp sau, nhưng KHÔNG được giữ tuyến đã hết an toàn: mỗi nhịp vẫn phải kiểm sống tuyến đang chạy (rẻ), tìm lại tuyến mới (đắt) mới được chia nhịp. Sân đổi thì bỏ kết quả tìm dở.
2. **Bảng "vật cản nào làm mất đường nào" thành MỘT chỗ cấu hình** trong `ray.py`. Hiện luật nằm rải trong code: "ô bên / ô chéo bị chặn thì mất đường", "rẽ phải đủ 4 ô". Một agent khác đang đo luật va vật thật của game từ bản ghi (đã thấy: chạy NGANG trên đường dưới ngay trên ô có bom thì game cho qua, không kéo); kết quả sẽ được Claude chính gửi cho bạn giữa chừng. Việc của bạn bây giờ: gom luật về một bảng theo (loại đường: trái / phải / dưới) × (loại vật: tường / thùng / bom) × (vị trí: ô bên, ô chéo trước, ô chéo sau, ô dưới) → còn / mất, mặc định y như hiện tại (chạy lại phải ra đúng số cũ). Khi nhận được bảng đo thì đổi cấu hình, chạy lại, báo số trước / sau.
3. **Hai ca dính còn lại.** (a) Hạt 5, 095952 giây 38,29: 336 px² một khung, trôi quá tay lúc rẽ sát cột đang cháy. (b) Hạt 2 với `--biet`, 095952 giây 173,73: 480 px², vào H10C10 rồi bốn phía bị bom bịt. Soi từng ca: lỗi của ray thì sửa (ví dụ (a): cấm rẽ khi biên sau trôi p95 âm; (b): trước khi vào một ô phải còn lối ra sau khi tính bom đang đếm), lỗi của cách chạy thử thì nói rõ vì sao. Thêm mỗi ca một ca tay vào `kiem_ray.py`.
4. **Đợi tia.** Hiện đợi < 0,2 s thì đứng nhả hết phím (trái CHOT "luôn giữ ≥ 1 phím"), lâu hơn thì chạy lùi rồi quay lại; tổng 72 / 371 s. Sửa: không bao giờ nhả hết phím; ưu tiên (i) tuyến khác tới đích không phải đợi, (ii) đi chậm lại bằng tuyến dài hơn trên ray, (iii) nhích dọc đường giữa hai điểm an toàn, biên độ ≥ 12 px. Đo lại và TÁCH tổng giây đợi thành: đợi vì đích (lấy từ bot thật) đang nằm trong vùng cháy hoặc không tới được, và đợi thật trên đường đi. Người dùng không muốn bot đứng / lắc một chỗ: báo số giây ở liền một ô > 0,3 s trước / sau.
5. **Sửa lệch.** Giữ cách bạn trước đã chọn (theo CHOT: nhắm đúng vạch; lệch > 2,4 px và còn chạy thẳng ≥ 36 px thì nhích một nhịp). Báo riêng số lần nhích và số lần đổi hướng do nhích.
6. **Chạy lại** 5 hạt × 3 trận lô 27 (thường và `--biet`): bảng số y như bàn giao gói 1 (đổi hướng / giây, đoạn thẳng mức giữa, % quãng sát đường dọc / ngang, quay đầu A → B → A, số lần cắt / đi thẳng giữa ô / đường cụt, chồng ≥ 316 px², không có tuyến, giờ tính p50 / p99 / lớn nhất, giây đợi). Số "chồng ≥ 316 px²" với `--biet` phải bằng 0; không bằng thì báo thật từng ca.
7. **Video.** Sau khi áp bảng luật đo được (việc 2), làm lại `goi1_20giay.mp4` + `.png` (cùng trận 100307 giây 75–95, cùng kiểu vẽ) thành `tai_lieu/di_ray/goi1b_20giay.mp4` + `.png` ở CÂY CHÍNH (`/Users/duy/Toolbomber/Bot_auto/tai_lieu/di_ray/`), và tự mở PNG kiểm. Chưa nhận được bảng luật khi các việc khác đã xong thì làm video với luật hiện tại và ghi rõ.

## Ràng buộc
- Chỉ sửa: `nao_pro/ray.py`, `nao_pro/lai_ray.py`, và các script gói 1 trong `do_dac/thu_nua_o/di_ray/` của cây `di-ray` (`mo_phong*.py`, `do_goi1.py`, `kiem_ray.py`, `video_ray.py`). Sửa bằng công cụ Edit / Write, không vá bằng script heredoc. Không sửa file nào khác, không sửa gì ở cây chính ngoài việc ghi video / PNG / bàn giao mới.
- 18 ca tay cũ phải vẫn đạt; không sửa kỳ vọng ca cũ để cho qua.
- Không import ray vào file não. Không mở / đụng game, không gửi phím / chuột. Không commit git (Claude chính commit). Không tạo `.bak`.
- Lệnh nặng qua `/Users/duy/Toolbomber/Bot_auto/do_dac/nang.sh`; máy giữ CPU ≤ 50 %. Python `~/SacNuocAutoClick/.venv/bin/python`. zsh: dùng `bash -c` khi có ký tự đại diện.
- Dữ liệu tạm của gói 1: `/private/tmp/claude-501/s/072625228524/scratchpad/ray_goi1/` (`san_TRAN.pkl`, `chay_mp.sh`, `chot.sh`, `lam_video.sh`); mất thì dựng lại bằng `mo_phong_san.py`.
- Số nào chỉnh nhiều vòng trên đúng ba trận này thì ghi rõ là chưa chứng minh cho trận khác. Không chỉnh thông số cho đẹp.

## Nộp
`/Users/duy/Toolbomber/Bot_auto/tai_lieu/ban_giao/ray_goi1b_ban_giao.md`: từng việc 1–7 làm thế nào (file : hàm), bảng số TRƯỚC / SAU, ca dính còn lại, ca tay (tổng đạt / sai), điều khác thiết kế, điều còn nợ. Tin báo lại: tóm tắt đúng các mục đó, nói thật cái chưa đạt.
