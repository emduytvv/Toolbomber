# Đề bài: HÌNH "vệt thật so với đi theo ray" cho hai đoạn người dùng đã cắt · 23/12/2026 ~12:40 · Claude chính giao

Mục tiêu: cho người dùng (người chơi pro, đánh giá bằng mắt) THẤY cùng một quãng đi mà bot đi theo ray thì trông ra sao, trước khi code não. Chỉ vẽ, KHÔNG sửa não.
Thư mục làm việc: `/Users/duy/Toolbomber/Bot_auto`. Ra: `tai_lieu/di_ray/doan2_ray.png`, `tai_lieu/di_ray/doan3_ray.png` (và `.mp4` nếu kịp), script ở `do_dac/thu_nua_o/di_ray/`.

## Hai đoạn (đúng hai ảnh người dùng cắt ra để chê)
- Đoạn 2: trận `095952`, giờ trận 84,1 → 86,5 s. Hình cũ: `tai_lieu/mat_do_lo27/muc1_doan2.png`.
- Đoạn 3: trận `100621`, giờ trận 114,1 → 116,5 s. Hình cũ: `tai_lieu/mat_do_lo27/muc1_doan3.png`.
Bản ghi: `do_dac/ban_ghi/20261223_<trận>_pro.jsonl.gz`. Cách đọc + cách vẽ đã có sẵn ở `do_dac/thu_nua_o/ly_do_ngoai_khe/video.py` (dùng `nao_pro/do/canh.py`); số từng nhịp ở `/private/tmp/claude-501/s/072625228524/scratchpad/lydo/nhip.json` (mất thì chạy lại theo `ly_do.py`, `dot.py` cùng thư mục).

## Đọc trước
`CHOT.md` mục 3 dòng "★ ĐI THEO ĐƯỜNG NÂNG CAO NHƯ ĐI TRÊN RAY" (23/12); `do_dac/SO_DO.md` mục L (dòng "VẼ / XEM HÌNH thì vẽ theo THÂN"); `NOI_TIEP.md` mục 23/12 ~11:45.

## Luật vẽ (người dùng đã bắt lỗi hai lần, phải đúng)
- Vẽ theo TÂM THÂN = (x, y + 11,5), không theo toạ độ hình. Ô 40 px, sân 15 × 13.
- Vẽ ĐỦ đường nâng cao dọc (đường kẻ giữa hai cột) VÀ ngang (đường kẻ giữa hai hàng), đúng trên đường kẻ ô. Chỉ tô đậm đoạn đường DÙNG ĐƯỢC lúc đó (hai ô hai bên đều đi được: không tường, thùng, bom); đoạn bị chặn tô mờ hoặc không tô.
- Tường, thùng, bom (kèm giây còn lại), địch: vẽ như hình cũ.

## Tuyến "đi theo ray" tính thế nào (mô phỏng trên giấy, KHÔNG gọi não mới)
- Mốc = điểm đầu đoạn, điểm cuối đoạn, mỗi chỗ bot thả bom (phím Space trong bản ghi), mỗi lúc đích của não đổi sang ô khác quá 1 ô (lấy từ phát lại; không lấy được thì dùng chỗ vệt thật đổi hướng lớn, và GHI RÕ đã dùng cách nào).
- Giữa hai mốc liền nhau: đường ngắn nhất trên mạng đường (nút = giao điểm đường kẻ, cạnh = đoạn đường kẻ mà hai ô hai bên đi được theo trạng thái sân lúc đó); bằng nhau thì ít rẽ nhất, giữ hướng đang chạy. Mốc không nằm trên đường thì kéo về điểm đường gần nhất.
- Chỉ rẽ ở giao điểm. Được đi giữa ô CHỈ ở đoạn hai bên đều bị chặn; tô màu khác và ghi chú đoạn đó.
- Tia: một bên cháy thì vẫn ở trên đường; đoạn mà hai ô hai bên cùng cháy lúc thân đi qua thì không được đi qua (chọn đường khác hoặc chờ trên đường). Nếu không tìm được tuyến an toàn theo luật này thì GHI RÕ ở đâu, lúc nào; không vẽ gượng.
- Không khẳng định bot mới sẽ đi đúng như vậy: ghi trên hình "tuyến minh hoạ theo luật mới, chưa phải não chạy thật".

## Mỗi hình
Hai khung cạnh nhau cùng tỉ lệ: TRÁI "Bot đã đi (lô 27)" = vệt thật; PHẢI "Đi theo ray" = tuyến mới, có chấm ở mốc. Dưới mỗi khung ba số: quãng đường (px và ô), số lần đổi hướng, % quãng đường nằm trên đường nâng cao. Chữ tiếng Việt có dấu, đủ lớn để đọc trên màn hình; nền tối như hình cũ. Làm xong MỞ hình ra xem lại (đọc file PNG) và tự kiểm: đường ngang có trùng đường kẻ ô không, vệt trái có khớp hình cũ không, tuyến phải có chỗ nào cắt qua tường / thùng / bom không.

## Giới hạn
Được tạo: file trong `tai_lieu/di_ray/`, `do_dac/thu_nua_o/di_ray/`, thư mục tạm `/private/tmp/claude-501/s/072625228524/scratchpad/ray_hinh/` (chạy `~/SacNuocAutoClick/.venv/bin/python`, không có Pillow: dùng numpy + cv2 + CoreText như `video.py`; bỏ thư mục scratchpad khỏi `sys.path` như các script cũ).
CẤM sửa: `nao/`, `nao_pro/`, `mon/`, `cham/`, `CLAUDE.md`, `CHOT.md`, `CHOT_BOSS.md`, `TIEN_DO.md`, `NOI_TIEP.md`, `san_boss/`, các hình cũ trong `tai_lieu/mat_do_lo27/`. Không commit git, không tạo .bak, không mở / chạy game, không gửi phím / chuột, không gửi gì ra ngoài máy.
Lệnh nặng qua `do_dac/nang.sh`, tối đa 2 tiến trình cùng lúc, mỗi lệnh ~1–2 phút. Không ngồi chờ bằng sleep. Ngân sách ~45 phút, tối đa 70 phút.

## Báo lại (ngắn)
Đường dẫn hình; ba số trái / phải của từng đoạn; mốc lấy bằng cách nào; chỗ tuyến ray phải đi giữa ô hoặc không tìm được đường an toàn (ở đâu, vì sao); điều còn ngờ về độ đúng của hình.
