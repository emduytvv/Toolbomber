# Kinh nghiệm tối ưu thời gian mỗi trận (BOT 800, ngày 14/12/2026)

Ghi lại cách đã làm để lần sau tối ưu tiếp, hoặc tối ưu map / chế độ khác, khỏi mò lại từ đầu.
Nhân vật Siêu Lucy, map **Đấu loại 2** (`Tournament02`), đánh 1 máy ở Đấu trường, cửa sổ game 800×632.
Máy ở đây là **level Bình thường: 1 dame là chết, không khiên, không kim** (xem [BOTS.md](BOTS.md)), nên dính bóng là chết. Cả cách đánh (đinh + bóng nhốt rồi
chọc) dựa vào điều này: gặp máy có khiên / kim thì phải làm lại.

## Kết quả

| Mốc | Thời gian một vòng (F5 → F5) | THẮNG hiện (tính từ F5) |
|---|---|---|
| Lúc đầu: macro gốc, nghỉ 8,5 s giữa các trận | hơn 16 s | 6,2 s |
| Tạo lại phòng bằng tool (dylib cũ, 0,4 s mỗi cú bấm) | khoảng 10 s | 6,2 s |
| + dừng macro khi thấy THẮNG, lò xo sớm, sâm | khoảng 9,3 s | 5,8 s |
| + dylib mới (lệnh `1lan`), bỏ chờ dòng nhắc | khoảng 7,6 s | 5,8 s |
| + khoan / lò xo / đinh sát mép, nối 2 nút XÁC NHẬN | khoảng 7,0 s | 5,61 s, **nhưng thỉnh thoảng trượt** |
| **Bản đang dùng `bot800.json`** (lùi lại cho chắc) | **khoảng 7,2 s** | **5,78 s**, thắng 20/20 khi thử |

Bài học lớn nhất: **bản sát mép nhất không phải bản tốt nhất.** Một trận hỏng mất thêm khoảng 6 s (chờ 3 s, bỏ
trận, tạo phòng lại). Chỉ 2–3% trận hỏng đã ăn hết 0,1–0,2 s tiết kiệm được. Người dùng thấy trượt ở khoan và
ở đinh/bóng, nên đã lùi lại. Luôn chừa **biên ≥ 0,1 s** so với mốc bắt đầu hỏng, và thử **≥ 15–20 trận** (đủ cả
spawn TRÊN lẫn DƯỚI) trước khi chốt.

## Thời gian đi đâu (đo bằng quay khung hình)

- **0 → 3,25 s:** F5, vào bàn (thấy bàn sau 0,30–0,38 s), đếm ngược 3-2-1. **Cố định**, không bớt được. Phím
  bấm trước 3,25 s bị bỏ qua (sâm bấm ở 3,30 s vẫn có lúc không ăn).
- **3,25 → khoảng 4,2 s:** đi từ spawn tới khe hàng rào, giữa đường khoan 1 thùng.
- **Lò xo:** nhảy qua 2 ô (ô hàng 7 chặn cả người lẫn nước, khoan không phá được; ô hàng 8 là thùng). Bay khoảng
  0,35 s, sau khi bấm có trễ 0,1–0,25 s.
- **Đinh + bóng:** bóng nổ ngay trên đinh. Bong bóng nhốt bot thành hình sau khoảng 0,27 s, rồi chạm mới giết
  được. Bấm S sớm hơn **không** nhanh hơn.
- **Giết → chữ THẮNG:** khoảng 0,2 s. Tool bắt được ở khung đầu của chữ (ngưỡng 1,5%).
- **THẮNG → phòng mới:** 1,3–1,4 s, phần lớn là chờ game và máy chủ.
- Spawn **DƯỚI chậm hơn TRÊN khoảng 0,05 s**: các lần hỏng khi sát mép hầu hết rơi vào spawn DƯỚI.

## Các mốc biên đã thử

| Thứ | Thử | Kết quả |
|---|---|---|
| Sâm | 2,99 / 3,30 bấm 1 lần | không chắc ăn. Nhấp 3 lần 3,30 / 3,34 / 3,38 thì ăn |
| Khoan | 3,42 | có trận hụt (nhân vật chưa sát thùng) → dùng **3,50 + 3,62** (khoan đôi, cú sau dự phòng) |
| Lò xo (khoan 3,42) | 4,10: 10/10 · 4,05: 6/6 · 4,00: 4/6 · 3,95: 0/6 | biên khoảng 4,00–4,05 → dùng **4,20** cho khoan 3,50 |
| Đinh / bóng | 4,654 / 4,70: thắng; sớm 0,045–0,1 s: DƯỚI hỏng; bóng sát đinh 0,02 s: hỏng | dùng **lò xo + 0,62 / + 0,666** |
| S lần 2 | sớm 0,1 s | không nhanh hơn |
| Giữ S suốt cú nhảy | | thua 5/5 |
| Đặt bóng từ xa, bỏ lò xo khoan thẳng | | không được (ô hàng 7 chặn) |
| Neo giờ macro theo lúc thấy bàn | độ lệch F5 → bàn chỉ 0,30–0,38 s, phần lớn do nhịp chụp | không đáng |
| Nhấp liên tục khoan / lò xo | | tốn hết x3 mỗi trận, có khi phá nhầm |

## Tạo phòng nhanh

- **Dylib** (`autoclick.m`): đọc file lệnh mỗi 0,05 s. Có lệnh `X Y 1lan`: bấm 1 lần rồi dylib tự xoá file. Game
  đứng hình thì lệnh nằm chờ, không mất. Đây là thay đổi lợi nhất (3,4 s → 1,5 s). Phải mở lại game mới nạp.
- **Không chờ thứ không cần:** dòng nhắc "Đấu với máy…" đè nút XÁC NHẬN 1,7 s. Chỉ chờ dòng map được chọn rồi bấm.
- **Bấm nối** (`CHAIN = {2, 7}`): hai nút XÁC NHẬN bấm ngay sau cú bấm trước, bớt khoảng 0,24 s. Đừng nối bước
  có thể khác nhau giữa các lần (nhóm Đấu loại bị thu sau khi mở lại game, bấm mù sẽ chọn nhầm map).
- Nối "CHỌN BẢN ĐỒ" ngay sau thêm máy thì không nhanh hơn.
- **Bảng mờ dần vẫn khớp mẫu:** bấm xong thì chặn 1,5 s, kẻo bấm 5 lần và rơi xuống danh sách phòng.

## Cách làm (quy trình)

1. **Tắt tool chính trước khi thử.** Hai tiến trình cùng gửi phím vào một game thì số liệu vô nghĩa (agent thử
   ngày 14/12 đã bị lẫn vì người dùng bật tool giữa chừng).
2. **Quay khung hình** (`rec.py`, 12–30 ảnh/giây) rồi ghép ảnh cột giữa theo mốc F5 (`sheet2.py`). Mốc F5 phải lấy
   từ log (`run.py` in `F5 n <time.time()>`). Đừng đoán đầu trận bằng nút THOÁT RA: dễ lệch.
3. **Sinh biến thể macro** (`gen.py` theo tham số, `gen2.py` tự do theo phím), mỗi lần đổi **một** thông số.
4. **Chạy K trận** (`run.py MACRO.json K`): in từng trận `T5.61` / `DHỎNG` (spawn + thời điểm THẮNG) và vòng
   trung bình. Tìm biên bằng cách đẩy tới lúc bắt đầu hỏng, rồi lùi lại ≥ 0,1 s.
5. **Theo dõi khi tool chính đang chạy** (`watch.py GIAY`): chỉ chụp, đếm thắng / bỏ trận, mỗi lần bỏ trận lưu 8 s
   khung trước đó để xem trượt ở đâu.
6. Chốt bản ổn định vào `~/SacNuocAutoClick/bot800.json`, **lưu bản cũ** vào `ban_ghi/`.

Đồ (sâm, khoan, lò xo, đinh) rất rẻ, không cần tiết kiệm khi thử.

## File trong `toi_uu/`

Chạy bằng `~/SacNuocAutoClick/.venv/bin/python`. Các script gửi phím thật vào game (trừ `watch.py`, `rec.py`,
`sheet2.py`, `g.py shot`).

| File | Làm gì |
|---|---|
| `gen.py TEN sam=.. d=.. j=.. sup=.. n3=.. sp=.. s2=..` | tạo macro theo các mốc: sâm, khoan, lò xo, nhả S, đinh, bóng, S lần 2 |
| `gen2.py TEN "S:2.99-4.4;5.0-6.8" "N1:3.50,3.62" ...` | tạo macro tự do: S giữ theo đoạn, các phím khác nhấp 0,08 s |
| `run.py MACRO.json K [PID]` | chạy `macro.py play … --spawn --taophong` K trận, in kết quả |
| `watch.py GIAY` | chỉ chụp: đếm thắng / bỏ trận, lưu khung các trận hỏng |
| `rec.py GIAY` / `sheet2.py OUT T_F5 A B` | quay khung vào `rec/`, ghép ảnh cột giữa từ A tới B giây sau F5 |
| `g.py shot TEN` / `g.py click X Y` | chụp cửa sổ / bấm thử 1 lần |
| `map_tournament02.txt` | lưới map dựng từ ảnh (agent B). Lưu ý: ô hàng 7 cột 7 ghi là bụi nhưng thực tế **chặn** |
| `mau_5.61s_nhanh_nhat.json` | bản nhanh nhất (sát mép, có trượt) |
| `mau_5.78s_bot800.json` | bản đang dùng |

## Còn có thể thử

- Lò xo phản ứng theo màn hình (bấm đúng lúc tới khe hàng rào), thay vì theo giờ. Khó vì chữ "BẮT ĐẦU" che nhân
  vật tới khoảng 4,4 s. Nếu làm được thì vừa nhanh vừa chắc.
- Giờ riêng cho spawn TRÊN và DƯỚI (TRÊN nhanh hơn khoảng 0,05 s): lợi trung bình chỉ khoảng 0,03 s.
- Hạ khoảng cách 0,1 s giữa hai lệnh `1lan` trong dylib: bớt khoảng 0,1 s mỗi vòng, phải mở lại game.
- Dữ liệu game (`BoomViet/data/*.dat`, gói BVPK1) bị mã hoá: không đọc được số chính thức.
