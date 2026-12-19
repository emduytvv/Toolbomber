# Đọc bộ nhớ game (CHỈ ĐỌC, KHÔNG GHI): thư mục riêng `Bot_auto/bo_nho/`, không thuộc `train/`

File: `GHI_CHU.md` (file này: cách làm, sự cố), `NHAN_VAT.md` (người chơi), `BONG_BAN.md` (bàn, bóng, tia, đồ rơi);
script `bo_nho.py` (client socket + dò kiểu Cheat Engine), `nhan_vat.py`, `bong_ban.py` (đọc trạng thái trận), `do_vi_tri.py`
(dò bằng tương quan), `do/` (kết quả dò). Phía game: `../../dylib/autoclick.m`.

Người dùng chốt 18/12/2026 sau khi xem video tool người khác ([../tai_lieu/VIDEO_TOOL_KHAC.md](../tai_lieu/VIDEO_TOOL_KHAC.md)):
được đọc bộ nhớ game, **không ghi / sửa giá trị**. Mục tiêu: thay nhận diện ảnh (bóng bị che, chớp tắt, thấy muộn) bằng
số đọc thẳng từ game.

## Cách làm (không cần Cheat Engine)
- Game Mac: Mach-O C++ (arm64 + x86_64), ký adhoc, **không hardened runtime** → dylib nạp bằng `DYLD_INSERT_LIBRARIES`
  (`mo_game.sh`) chạy TRONG tiến trình game, đọc bộ nhớ của chính nó, không cần `task_for_pid` / sudo / tắt SIP.
- `dylib/autoclick.m` (18/12): luồng riêng mở socket `/tmp/sacnuoc_bonho_<pid>.sock`, lệnh `vung` / `anh` / `doc HEX N`
  (không có lệnh ghi; đọc bằng `mach_vm_read_overwrite` nên trang hỏng không văng game; `SO_NOSIGPIPE`). File
  `/tmp/sacnuoc_autoclick_<pid>` có chữ `bonho` = dylib mới. **Game mở bằng dylib cũ phải mở lại** mới có socket.
- Build ra file tạm rồi `mv` (không ghi đè file dylib đang nạp): lệnh ở đầu `autoclick.m`.
- `Bot_auto/bo_nho/bo_nho.py PID ...`: dò kiểu Cheat Engine: `tim GIA_TRI` (quét ~900 MB vùng ghi được trong ~1,5 s), `loc GIA_TRI`
  / `loc doi|giu|tang|giam`, `xem`, `chuoi "CHU"`, `doc HEX N`, `vung`, `anh` (địa chỉ gốc game). Kết quả dò lưu ở
  `Bot_auto/bo_nho/do/` (`--ten` đặt tên lượt dò).

## Đã tìm được (game 3.0.1 Mac, 18/12/2026)
| Giá trị | Địa chỉ | Ghi chú |
|---|---|---|
| Trang danh sách phòng ở sảnh (tính từ 0: "3/23" = 2) | **gốc game + 0x7bc4f4** (i32, `__DATA` tĩnh) | thử: bấm mũi tên trang 5 lần, khớp cả 5; địa chỉ tĩnh → mở lại game chỉ cần gốc mới (`bo_nho.py PID anh`, dòng SacNuocOnline) |

### Vị trí nhân vật mình (trận Xứ Kẹo 6, 18/12 16:43, `do_vi_tri.py`, 45 mẫu, tương quan với p của bot)
Địa chỉ heap đổi mỗi lần mở game / có thể mỗi trận: chỉ là mốc để dò cấu trúc, chưa dùng được lâu dài.
| Giá trị | Địa chỉ (PID 4196) | Quan hệ với p (ô, số thực của bot) |
|---|---|---|
| x điểm ảnh (f32) | **tĩnh 0x10555c604** (= gốc game + 0x7bc604; cùng vùng `__DATA` với số trang), cũng 0x10555b6fc, 0x105555874 | ≈ 40 × p0 − 2 (r 0,99) |
| x, y điểm ảnh (f32, đối tượng heap) | 0xa26d79880 (x), 0xa26d79884 (y); 0xa26d79878 / 0xa26d7987c (bộ x, y thứ 2) | x ≈ 39 × p0, y ≈ 38 × p1 + 6 (r 0,98) |
| ô đứng (i32, cặp) | 0xa26d9e478 (cột ~ p0), 0xa26d9e47c (hàng ~ p1) | ≈ p (r 0,96: làm tròn) |
Ô = 40 px; p0 của bot = trục x (cột), p1 = trục y (hàng).

### NGƯỜI CHƠI (mình + máy): XONG 18/12 (chi tiết [NHAN_VAT.md](NHAN_VAT.md), đọc: `nhan_vat.py`)
- `std::vector` tĩnh: **gốc + 0x7bb408 / 0x7bb410 / 0x7bb418** = begin / end / cap; phần tử 0x158 byte; id mình ở gốc + 0x7bce60.
- Trường chính: x, y điểm ảnh f32 +0x78 / +0x7c (ô = x // 40); bị nhốt +0xa1; sống / gục +0xa2 / +0xa3; khiên +0xa7 (ms còn
  +0xdc); đội +0xa8; bóng tối đa +0xac, sức nước +0xb0 (chỉ mình); tốc +0xb4; hướng (chuỗi) +0x48; thú cưỡi +0x60.
- Kiểm 5 trận: vị trí lệch trung vị 0,15 ô so với ảnh (phần lệch = ảnh trễ ~0,1 s); máy vẽ lên ảnh đúng chân.
- Chưa kiểm: mở lại game (offset tĩnh dự đoán giữ), cờ gục của máy. 4 vector tĩnh kề (gốc + 0x7bb3f0, 0x7bb420, 0x7bb438,
  0x7bb450) có thể là bóng / đồ rơi.
- **Socket 1 khách mỗi lúc**: quét toàn bộ nhớ chặn mọi lần đọc khác. Tool thật cần 1 tiến trình đọc duy nhất mỗi game.

### BÀN + BÓNG + TIA + ĐỒ RƠI: XONG 18/12 (chi tiết [BONG_BAN.md](BONG_BAN.md), đọc: `bong_ban.py`)
Toàn bộ là biến tĩnh (gốc game + offset), **đã kiểm qua MỞ LẠI GAME** (PID 4196 gốc 0x104da0000 → PID 9565 gốc 0x104d20000,
offset giữ nguyên, > 10 trận). Vector = (begin, end, cap).
| Gốc game + | Nội dung |
|---|---|
| 0x7bb3f0 | lưới 13 hàng × 15 cột i32: 0 sàn, 1 cứng, 2 thùng |
| 0x7bb420 | bóng (phần tử 0x90: cột +0, hàng +4, id +0x48, chủ còn đứng trên +0x50, đang bay +0x14) |
| 0x7bb438 | tia (0x38: cột, hàng, giây còn lại f32 ~0,63 → 0, loại tâm / thân / đầu, hướng) |
| 0x7bb450 | đồ rơi (0x28: cột, hàng, mã món; 1 Bóng, 2 Nước, 3 Giày, 4 Ultra, 7 Cú, 8/14 Rùa, 9 Đĩa bay, 10 Ma, 11/12 Quỷ tím, 17 Quỷ xanh lá, 33/34 Túi) |
| 0x7bb540 / 0x7bb548 | giây trận (f64) / giây còn lại (i32) |
- **Không có trong bộ nhớ** (game theo server): bộ đếm giờ nổ bóng (đo: bóng nằm 2,93 s, 2,90–2,98, > 500 quả → tự nhớ lúc
  thấy đầu, đọc ≤ 0,1 s), tầm bóng máy, chủ bóng (gán người gần nhất lúc bóng hiện).
- Ngoài trận vector giữ dữ liệu trận cũ: xem giây trận có tăng không. Lưới đọc đúng lúc server gửi có thể rác: đọc 2 lần.

### Sự cố 18/12
- 17:17 bot thấy game NUỐT PHÍM mũi tên (lỗi game đã gặp 16/12) → tự kill + mở lại game (4196 → 9565). Lúc đó agent đang quét
  toàn bộ nhớ nhiều phút: chưa rõ có liên quan không, theo dõi tiếp.
- 17:50 tiến trình bot `chay.py` bị `kill -9` từ ngoài (agent bóng / bàn và agent nhân vật đều không kill): chưa rõ ai.

## Bài học
- Lọc `doi` (giá trị đổi) với số tự đổi chậm (số online) dễ sai: chọn giá trị **mình tự đổi được** (bấm) rồi lọc theo số đúng.
- Số trên màn có thể lưu lệch (tính từ 0): dò song song cả 2 cách đếm.
- zsh không tách chữ ở `set -- $x`: viết script bash (CLAUDE.md).

## Việc tiếp
1. Trong trận: toạ độ nhân vật mình (đi trái / phải rồi lọc `tang` / `giam`), danh sách bóng (ô + giờ), tầm nổ, máy.
2. Tìm chuỗi con trỏ từ vùng tĩnh tới dữ liệu trận (heap đổi mỗi trận) để không phải dò lại.
3. Admin cập nhật game → địa chỉ tĩnh có thể dời: dò lại hoặc tìm theo mẫu mã máy.
