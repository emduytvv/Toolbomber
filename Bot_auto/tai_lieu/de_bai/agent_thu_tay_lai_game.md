# Đề bài: THỬ TAY LÁI RAY TRONG GAME THẬT (trận tập) · agent Opus high · 23/12

Thư mục `/Users/duy/Toolbomber/Bot_auto`. Viết tiếng Việt có dấu. Khoảng 60–75 phút. Đây là việc DUY NHẤT hiện được đụng game.

## Vì sao
Bot "đi theo ray" mới chỉ chạy thử trên bàn giả. Người dùng chấm lô tới bằng **% trên đường nâng cao**; bàn giả cho thấy 14,4 % quãng đường bị mất vì tay lái lệch 3–6 px, nhưng mô hình trôi / trễ phím / game kéo của bàn giả là suy từ số đo cũ, chưa từng được kiểm bằng chính tay lái mới trong game. Trước khi nối ray vào não, cần số THẬT: lái bằng `lai_ray` trong một trận tập, đo độ bám vạch, sai số sau rẽ, và khúc "cắt qua tâm ô" có đúng như luật va vật đã đo (game tự kéo, mất = lệch / tốc).
Người dùng đã cho phép (23/12 ~16:15): "Dùng được, cứ tự chạy" (game bản HLM36 đang mở sẵn, PID 10274, mở đúng cách bằng `dylib/mo_game.sh 1`).

## Đọc trước (bắt buộc, trước khi chạy bất cứ thứ gì đụng game)
`/Users/duy/Toolbomber/CLAUDE.md` (mục An toàn, Cách làm việc, Môi trường, Quy ước); `Bot_auto/README.md`; `/Users/duy/Toolbomber/SANH.md` (sảnh, phòng, vào / thoát trận), `KEYS.md`, `LOI_HAY_GAP.md`; `tai_lieu/thiet_ke/ke_hoach_pro_v2.md` (cách dựng lô thử, phòng khoá, kiểm máy); code hạ tầng (CHỈ ĐỌC, không sửa): `nao_pro/vong_pro.py` (vòng chơi của não pro: đọc mẫu, gửi phím), `nao_pro/mo_tran.py`, `nao_pro/dat_lo.py`, `danh_lo.py`, `phong_khoa.py`, `nao/choi.py`, `nao/dieu_khien*.py` hoặc nơi gửi phím thật; `do_dac/SO_DO.md` mục 3, 4, L; `tai_lieu/phan_tich/20261223_luat_va_vat.md`; tay lái mới: cây `/Users/duy/Toolbomber/.claude/worktrees/di-ray/Bot_auto/nao_pro/ray.py`, `lai_ray.py` (một agent khác đang sửa: mỗi lần chạy, CHÉP hai file ở một commit cụ thể của nhánh `di-ray` ra thư mục tạm rồi import từ đó; ghi commit đã dùng; bắt đầu với `27ff8c1`).

## Việc
1. **Bộ thử** `do_dac/thu_nua_o/di_ray/thu_game_ray.py`: trong một trận TẬP (phòng khoá, đúng cách các lô thử đang dựng), ngay sau khi trận bắt đầu và TRƯỚC khi đặt quả bom nào, lái nhân vật bằng `lai_ray` theo một kịch bản ngắn trong hốc xuất phát (các ô trống quanh chỗ sinh ra), ghi từng mẫu (t, x, y, phím đang gửi, hướng game đang nhận, lưới quanh mình). Hết kịch bản (tối đa ~6 giây, hoặc khi có bom / tia / máy tới gần trong 3 ô) thì trả quyền cho não nền đánh nốt trận như một trận tập bình thường (hoặc thoát trận theo đúng cách an toàn có sẵn nếu đó là cách hạ tầng làm). Kịch bản, chọn theo hình hốc thật đọc được lúc đó (không gán cứng toạ độ):
   a. chạy thẳng trên đường trái / phải (dọc) và đường dưới (ngang) trọn quãng có được, tới lui 2–3 lượt: đo lệch khỏi vạch từng mẫu;
   b. rẽ ở giao điểm đủ 4 ô nếu hốc có: đo sai số ngay sau rẽ;
   c. rẽ ở góc thiếu ô chéo (hốc chữ L thường có): giữ phím cho game kéo qua tâm ô: đo thời gian mất và quãng ngoài đường, so với 26 ms / 51 ms của luật;
   d. nhích sửa lệch một nhịp: đo dịch được bao nhiêu px.
2. **Chế độ thử không bấm** (bắt buộc làm và chạy TRƯỚC): `--thu` đọc game thật, in kịch bản sẽ chạy và phím sẽ gửi, KHÔNG gửi phím / chuột. Chỉ khi bản thử in ra hợp lý mới chạy thật.
3. **Chạy thật** ít nhất 3 trận tập (mỗi trận một lượt kịch bản), cách nhau đủ để không dồn. Mỗi trận lưu bản ghi vào `do_dac/ban_ghi/thu_game_ray_<giờ>.jsonl.gz` (hoặc đúng dạng bản ghi sẵn có nếu hạ tầng tự ghi).
4. **Đo và so với bàn giả**: bảng: % mẫu trong ±2,5 px (dọc) và ±2,3 px (ngang) quanh vạch; lệch mức giữa / p90; sai số sau rẽ mức giữa / p90; thời gian game kéo ở góc thiếu ô; dịch mỗi nhịp nhích; trễ từ lúc gửi phím tới lúc thân đổi hướng. Cạnh mỗi số: số tương ứng mà bàn giả của gói 1b đang giả định (xem `mo_phong.py` ở cây `di-ray` và `tai_lieu/ban_giao/ray_goi1b_ban_giao.md`). Nêu rõ số nào lệch nhiều và nên sửa mô hình / hằng số nào của `lai_ray`.

## An toàn (không được sai)
- Chỉ trận TẬP phòng khoá theo đúng cách có sẵn; không vào trận rank / trận với người thật. Không chiếm chuột / bàn phím / màn hình của máy: phím gửi thẳng vào PID game, chuột ngầm qua dylib, như hạ tầng đang làm; dùng lại hàm có sẵn, KHÔNG viết cách gửi phím mới.
- Túi đồ: không bấm `XÓA`; không tiêu Xu. Không in mật khẩu. Không đóng / mở lại game; chỉ dừng tiến trình do chính bạn mở, theo PID.
- `finally` phải nhả hết phím; dừng bằng SIGTERM / Ctrl+C phải sạch. Log `HH:MM:SS nội dung`, flush ngay, dừng thì ghi lý do.
- Trong lúc trận thật chạy, giữ đúng khoá "đang đánh" mà hạ tầng dùng (`/tmp/sacnuoc_dang_danh`) để các việc nặng khác tự nhường; chạy rời bằng `do_dac/chay_roi.py`, chờ bằng lệnh nền, không `sleep` dài.
- Không sửa file hạ tầng / não / thước có sẵn (`nao/`, `nao_pro/`, `mon/`, `cham/`, `danh_lo.py`, `phong_*.py`...). Chỉ thêm file mới của bạn. Không commit git. Không ghi gì vào cây `.claude/worktrees/`.
- Có gì bất thường (không vào được phòng, game ở trạng thái lạ, nhân vật không nhận phím, thấy người thật trong phòng): DỪNG, nhả phím, ghi lại, báo; không thử cách khác liều hơn.

## Nộp
`tai_lieu/phan_tich/20261223_thu_tay_lai_game.md`: cách dựng, số trận, bảng đo so với bàn giả, 1–2 hình PNG (`tai_lieu/di_ray/thu_game_N.png`, vẽ theo quy ước 3 vạch mỗi ô ở `do_dac/SO_DO.md` mục L: vệt thật trong game đè lên các vạch), kết luận: tay lái bám vạch trong game thật tới đâu, hằng số nào phải đổi, điều chưa thử được. Tin báo lại: tóm tắt đúng các mục đó + lệnh để chạy lại bộ thử với một commit khác của `di-ray` (tôi sẽ nhờ chạy lại khi tay lái được sửa).
