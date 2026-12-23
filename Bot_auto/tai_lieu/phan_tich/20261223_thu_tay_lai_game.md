# Thử tay lái ray trong game thật · 23/12/2026 ~16:30 · agent Opus high

**Kết quả: CHƯA chạy trận thật nào (0 trận), chưa có số thật về độ bám vạch.** Lái thử ở đầu trận như đề bài là không làm được: cả 8 chỗ sinh ra của sân đều không có đoạn đường nâng cao nào dài quá một ô. Bộ thử đã viết xong, đã thử không bấm; muốn có số thì phải lái giữa trận, việc này ngoài đề bài nên chờ duyệt.

Hình: `tai_lieu/di_ray/thu_game_1.png` (sân đầu trận, 8 chỗ sinh ra).

## Vì sao không lái được ở đầu trận
Lưới lúc vào trận giống hệt nhau ở 67 / 70 trận gần nhất; 3 trận còn lại lưới khác, chưa xem. Tính bằng chính `ray.Mang` commit `27ff8c1` (lệnh `--hoc`).

| Chỗ sinh (cột, hàng) | Số trận / 70 | Hốc | Đường dài nhất | Giao điểm đủ 4 ô |
|---|---|---|---|---|
| C2H12, C12H12 | 12, 7 | 4 ô, chữ L | 1 ô | 0 |
| C5H0, C9H0 | 11, 5 | 3 ô, hàng ngang | 1 ô | 0 |
| C1H5, C13H5 | 6, 6 | 4 ô, hàng dọc | 1 ô | 0 |
| C4H7, C10H7 | 12, 11 | 1 ô, không đi đâu được | 0 | 0 |

Đường trái / phải cần hai cột trống cạnh nhau, đường dưới cần hai hàng trống. Hốc đầu trận chỉ rộng một ô, nên:
- (a) chạy thẳng trên vạch và (b) rẽ ở giao điểm đủ 4 ô: **0 / 8 chỗ**.
- (c) góc thiếu ô chéo: chỉ 2 / 8 chỗ (19 / 70 trận). (d) nhích: có chỗ làm được, nhưng không đo được trên vạch.
- Lúc đó tốc mới là 6 (200 px/s), không phải 10 (334 px/s) như lúc bot chạy trong trận.

(c) và trễ phím thì bản ghi cũ đã có số thật (cột "game thật" ở bảng dưới), nên không chạy trận chỉ để lấy lại hai số đó.

## Bảng đo
Cột bàn giả: chính kịch bản của bộ thử, chạy trong mô phỏng của gói 1b (`mo_phong.py`, `27ff8c1`), trên 136 cảnh sân thật giữa trận, mỗi cảnh 3 hạt = 408 lượt. Sân đóng băng, không tia, không bom mới. Hai số cách nhau dấu "·" là hai bộ cảnh: 3 trận lô 27 · 8 trận đo ngày 21/12.

| Số đo | Bàn giả | Game thật |
|---|---|---|
| Trong ±2,5 px, đường dọc | 95,8 · 95,5 % | **chưa đo** |
| Trong ±2,3 px, đường ngang | 86,6 · 86,0 % | **chưa đo** |
| – sau khi đã chạy qua 1 ô, dọc / ngang | 98,8 / 92,4 · 98,8 / 92,5 % | **chưa đo** |
| Lệch dọc giữa / p90 (px) | 1,2 / 2,2 · 1,1 / 2,2 | **chưa đo** |
| Lệch ngang giữa / p90 (px) | 0,8 / 2,4 · 1,2 / 2,6 | **chưa đo** |
| Sai số 30 ms sau rẽ, giữa / p90 (px) | 1,4 / 2,9 · 1,5 / 3,0 | **chưa đo** với tay lái này |
| Dịch mỗi nhịp nhích (px) | 2,8 · 2,8 | **chưa đo** |
| Trễ phím → thân đổi hướng | giữa 16,7 ms (thước chỉ đọc theo khung 8,3 ms) | 10 ms (6–16, n 612), SO_DO mục 2, đo từ trước |
| Game kéo ở góc thiếu ô | đúng công thức lệch / tốc (mô phỏng cài sẵn) | lệch / tốc, sai p5 −17, p50 −1, p95 +8 ms (`20261223_luat_va_vat.md`) |

- Hai cột trễ phím không so thẳng được: cách đo khác nhau. Khi có trận thật thì chấm cả hai bằng cùng `--cham`.
- Con số bàn giả cao hơn hẳn con số cả trận của gói 1b (74,5 % quãng sát đường), vì ở đây không có tia, không phải đợi, không phải cắt nhiều. Đừng dùng nó thay cho % trên đường của lô.
- **Hằng số nào phải đổi: chưa kết luận được cái nào.**

## Bộ thử (`do_dac/thu_nua_o/di_ray/thu_game_ray.py`)
- Mượn nguyên `vong_pro.choi_that(lop=...)` như `do_dinh_luot.py`: phòng khoá, cổng kiểm, khoá "đang đánh", dọn phòng, gửi phím đều là hàm có sẵn. Không sửa file nào có sẵn.
- Não vẫn tính mỗi nhịp; công cụ chỉ giữ phím tối đa 6 giây. Trả phím ngay trong nhịp khi: tia gần 3,5 ô, ô đang đứng sắp nổ, máy tới gần 3,5 ô, não báo nguy, bị nhốt / khiên, người dùng bấm, hết trận, lỗi. Lỗi thì thôi thử cả trận đó.
- Kịch bản chọn theo sân đọc được lúc đó, không gán toạ độ.
- Đã kiểm trong game giả (script tạm): 8 kiểu kết thúc (xong, tia, máy, não báo nguy, người bấm, hết trận, bom mới, lỗi giữa chừng) đều nhả hết phím. Chưa ai soi code này.
- `--thu 10274` trên game đang mở: đọc được, báo "phòng chờ, không ở trong trận", không gửi gì. Vì không có trận nên **chưa in được kịch bản từ game sống**; phần đó mới thử trên 11 bản ghi.

## Đề xuất: lái giữa trận, phòng 2 máy Rất dễ
Đợi não phá thùng xong, lúc yên thì lái, như `do_dinh_luot.py` đã làm ngày 21/12. Thử không bấm trên bản ghi:

| Bản ghi | Trận | Lần mở được | Yên liền, mức giữa | Từ 1,5 giây | Dài nhất |
|---|---|---|---|---|---|
| 4 máy Cực khó (lô 27) | 3 | 49 | 0,1 s | 0 | 0,98 s |
| trận đo 21/12 (1–2 máy, chưa kiểm cấp máy) | 8 | 87 | 0,3 s | 9 | 2,68 s |

Số này là mức thấp: trong bản ghi, bot vẫn tự thả bom và chạy về phía máy; lúc công cụ giữ phím thì nó không thả bom. Dài thêm bao nhiêu thì chưa biết. Phòng 4 máy Cực khó thì gần như không đủ yên để đo.

Các lối khác: chỉ lái ở hốc chữ L (an toàn nhất, nhưng chỉ ra lại số đã có); đổi sang sân trống (phải sửa hạ tầng, vì cổng chỉ nhận Thuyền Chiến 15).

## Cần trước khi chạy
1. Claude chính duyệt lái giữa trận (`--da-duyet`; thiếu cờ này công cụ từ chối).
2. Game đang ở phòng R477: phòng KHÔNG khoá, 1 máy "Zom Kang", bản đồ cũng là "Leo hạng 9". Tôi không tạo phòng này và chưa đụng vào. Hạ tầng chỉ dựng phòng từ sảnh, nên phải rời phòng này trước: `PY nao_pro/phong_lo.py roi --ma-phong R477`.
3. Các lần tôi hỏi, khoá "đang đánh" đều đang bị việc nặng giữ. Lúc đó công cụ báo bận (mã 10) và không bấm gì. Cần một khoảng không ai chạy `nang.sh`.

## Lệnh (từ `Bot_auto/`, PY = `~/SacNuocAutoClick/.venv/bin/python`, T = `do_dac/thu_nua_o/di_ray/thu_game_ray.py`)
- Trận thật, sau khi duyệt: `python3 do_dac/chay_roi.py do_dac/ban_ghi/thu_game_ray.log PY -u T --choi 10274 --so 3 --luc giua --da-duyet --may 2 --cap rat_de --commit <SHA>`
- Chấm: `PY T --cham do_dac/ban_ghi/*_thu_game_ray.jsonl.gz`. Vẽ vệt: `PY do_dac/thu_nua_o/di_ray/ve_thu_game.py vet <bản ghi> tai_lieu/di_ray/thu_game_2.png`
- Bàn giả với commit khác: `do_dac/nang.sh PY T --thu-file <bản ghi...> --ra canh.json`, rồi `do_dac/nang.sh PY T --ban-gia canh.json --hat 3 --commit <SHA>`

## BỔ SUNG (Claude chính, 23/12 ~16:40): ĐÃ CHẠY 3 TRẬN THẬT, lái GIỮA TRẬN
Lệnh (qua cổng `do_dac/cong_tran.sh`, log `do_dac/ban_ghi/thu_game_ray.log`): rời phòng R477 → `thu_game_ray.py --choi 10274 --so 3 --luc giua --da-duyet --may 2 --cap rat_de --commit 27ff8c1`. Phòng tập khoá R382, 2 máy Rất dễ, Thuyền Chiến 15. Ba trận dài khoảng 60 giây mỗi trận (não hạ 2 máy dễ rất nhanh), dính 0, nhốt 0. Bản ghi: `do_dac/ban_ghi/20261223_163343 / 163452 / 163550_thu_game_ray.jsonl.gz`.
Công cụ cầm phím 14 lần, 993 nhịp (khoảng 8 giây), tốc lúc lái 7–10. Lý do trả phím: có tia 9, ô đang đứng sắp nổ 3, máy gần 2.

| Số đo (ray `27ff8c1`) | Bàn giả (sân đóng băng) | GAME THẬT (3 trận) |
|---|---|---|
| Trong dải, đường dọc | 95,8 % | **85,2 %** (708 mẫu) |
| Trong dải, đường ngang | 86,6 % | **64,4 %** (180 mẫu); sau ô đầu 84,5 % |
| Lệch dọc giữa / p90 | 1,2 / 2,2 px | 1,5 / 2,8 px |
| Lệch ngang giữa / p90 | 0,8 / 2,4 px | 0,6 / 8,5 px |
| Sai số sau rẽ giữa / p90 | 1,4 / 2,9 px | 1,6 / **6,6 px** (32 lần rẽ) |
| Dịch mỗi lần nhích | 2,8 px | **7,9 px** (chỉ 2 lần) |
| Trễ phím giữa / p90 | 16,7 ms | **21,4 / 27,2 ms** (91 lần đổi phím) |
| Game kéo ở góc thiếu ô | cài sẵn | 0 lần (chưa gặp khúc cắt) |

**Đọc ra:** game thật bám vạch KÉM hơn bàn giả (dọc 85 so với 96 %; sau rẽ p90 6,6 so với 2,9 px), phím trễ hơn bàn giả ~5 ms, và một lần nhích ngắn nhất đi ~8 px (to hơn dải ±2,5 px) nên không thể sửa lệch nhỏ bằng nhích. Vì vậy số "% trên đường" 74,5 của bot ray trên bàn giả đang LẠC QUAN. Mẫu còn ít (nhích 2, kéo 0, tốc lẫn 7–10): phải chỉnh bàn giả theo số này rồi chạy thêm trận (8–10 trận ngắn) để có nhích và khúc cắt.

## BỔ SUNG 2 (Claude chính, 23/12 ~17:20): ĐO LẠI VỚI RAY `f1c65da` (tay lái đã chỉnh theo số game thật)
Lệnh như trên với `--so 8 --commit f1c65da` (log `do_dac/ban_ghi/thu_game_ray2.log`). **Dừng sau 4 trận** vì người dùng hỏi ba lần "đánh 2 bot làm gì" và nói đúng: trận với 2 máy Rất dễ hết sau ~1 phút, sân còn đầy thùng, nên KHÔNG đo được hiệu quả đi trên đường ở pha đánh. Loại trận này chỉ đo được "tay" (trễ phím, sai số rẽ, nhích). Bản ghi: `do_dac/ban_ghi/20261223_171302 / 171359 / 171447 / 171617 / 171656_thu_game_ray.jsonl.gz` (trận cuối bị dừng, không lượt lái nào).

| Số đo trong GAME THẬT | ray `27ff8c1` (3 trận) | ray `f1c65da` (4 trận) |
|---|---|---|
| Trong dải, đường dọc | 85,2 % (708 mẫu) | **98,4 %** (629 mẫu) |
| Trong dải, đường ngang | 64,4 % (180 mẫu) | **95,5 %** (178 mẫu) |
| Lệch dọc giữa / p90 | 1,5 / 2,8 px | 1,3 / 2,4 px |
| Lệch ngang giữa / p90 | 0,6 / 8,5 px | 0,8 / 1,7 px |
| Sai số sau rẽ giữa / p90 | 1,6 / 6,6 px (32 lần) | **0,9 / 2,4 px** (26 lần) |
| Dịch mỗi lần nhích | 7,9 px (2 lần) | 4,8 px (9 lần) |
| Trễ phím giữa / p90 | 21,4 / 27,2 ms | 19,0 / 25,2 ms |
| Game kéo ở góc thiếu ô | 0 lần | 1 lần: 6,9 ms, 2,4 px |

**Đọc ra:** chỉnh tay lái theo số đo thật có tác dụng rõ trong game thật (lúc sân yên). Chưa nói được gì về pha đánh: mẫu đều ở giây 14–76 của trận, phần lớn lúc còn farm, tốc 7–10, vùng đi được 8–65 ô.
**Bài học:** (1) đo hiệu quả phải ở trận 4 máy Cực khó, từ lúc farm xong (≤ 14 thùng), bằng `cham/do_ray.py`; làm ngay khi bước 1 nối não chạy được (trận TẬP bật ray), không dùng phòng 2 máy dễ nữa. (2) `kill -TERM` vào script cổng lúc 17:16 không tới được tool (lệnh `bash -c 'a; b'` không chuyển tín hiệu), tool thành mồ côi và vào thêm một trận; đã TERM đúng PID tool (nó chờ hết trận rồi dọn) và sửa `do_dac/cong_tran.sh` cho chuyển TERM tới tiến trình cháu + đợi dọn xong (phần "đang chạy lệnh" chưa thử lại được vì lúc thử còn bận chỗ).
