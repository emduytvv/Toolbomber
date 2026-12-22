# Game Sặc Nước Online: app, cửa sổ, toạ độ cũ

Chuyển từ CLAUDE.md ngày 15/12/2026. Giao diện ngoài trận (800×632): [SANH.md](SANH.md).

## Game

- App: `/Applications/SacNuocOnline.app`, bundle id `com.sacnuoc.online`, bản **2.9.9** từ 16/12/2026 (trước là 2.9.6; ảnh cũ còn có 2.8.2, 2.9.6). Xem mục "Bản 2.9.9" cuối file.
- Một file chạy universal (x86_64 + arm64) `Contents/MacOS/SacNuocOnline`, viết bằng **SDL 2.30.9**.
  Ký **ad-hoc**, không có hardened runtime, nên `DYLD_INSERT_LIBRARIES` vẫn nạp được (bộ tool cũ đã làm vậy).
- `NSHighResolutionCapable = false`: game không Retina. Cửa sổ **1200 × 932 điểm, tính cả thanh tiêu đề macOS
  (~28 px)**. Chụp ở độ phân giải danh nghĩa ra đúng 1200×932 px, nên **toạ độ ảnh = toạ độ cửa sổ, tỉ lệ 1:1**.
  Mọi toạ độ trong tool cũ đo từ góc trên-trái **của cả cửa sổ** (gồm thanh tiêu đề).
- Ảnh khác 1200×932 (cửa sổ thu nhỏ ở dải Stage Manager ra ~120×150, thu xuống Dock, đổi cỡ) thì tool cũ **bỏ
  khung đó**, không đoán tỉ lệ.
- **Cỡ cửa sổ do game tự chọn** (đọc mã ngày 14/12/2026): game vẽ gốc 800×600, phóng ×1 / ×1,5 / ×2; thanh tiêu đề
  thật là **32 px** (800×632, 1200×932). Lựa chọn lưu ở `~/Library/Application Support/BoomViet/data/BoomViet/window.txt`
  (0 = 800x600, 1 = 1200x900, 2 = 1600x1200, 3 = phóng vừa màn, 5 = tự động, 4 = ?; đo lại 15/12/2026 theo `boot.txt`:
  chế độ 0 → x1 → 800x600, chế độ 1 / 5 → x1,5 → 1200x900. MacBook cũ chỉ cho x1 nên tự động cũng ra 800, từng tưởng
  0 = tự động). Game **giới hạn** mức phóng theo màn:
  m = min(rộng × 3/4, cao) của màn (điểm); m > 1079 mới cho ×1,5, > 1439 cho ×2. Màn MacBook mặc định
  1512×982 (m = 993) **chỉ được 800×632**; muốn 1200×932 phải để màn "Nhiều không gian hơn" (1800×1182) hoặc màn ngoài.
  Log của game: `boot.txt` / `boot_prev.txt` cùng thư mục (dòng `cỡ cửa sổ: chế độ N xS -> WxH`).
- **Máy hiện tại** (đo 15/12/2026): màn lớn (5K + màn ngoài 1080p), người dùng chọn mặc định **1200x900** (`window.txt` = 1)
  → cửa sổ 1200×932. Tool mới đi qua `cap/phong.py` thu ảnh về 800×632 (xem `train/tai_lieu/nhat_ky/20261215_sang_chieu.md`).
- `macro.py` (`grab`) từ 14/12/2026 nhận cả 800×632: phóng nội dung ×1,5 (giữ thanh tiêu đề 32 px) rồi dùng toạ độ
  1200×932 như cũ. Đã chạy thật ở 800 (14/12/2026): nhận ra phòng chờ, vào trận nhận đúng spawn trên / dưới.
  Bản trước khi sửa: `macro.py.bak_20261214_800x632`.
- Nhiều bản game chạy cùng lúc, mỗi bản một nick: `open -n -a /Applications/SacNuocOnline.app`. Liệt kê bằng
  `pgrep -f SacNuocOnline.app/Contents/MacOS`.
- **Máy (bot) và level: xem [BOTS.md](BOTS.md)**: người dùng quan tâm 2 level, Bình thường (1 dame là chết) và
  Cực khó (4–6 dame mới chết, phần lớn là 6). BOT 800 chỉ thắng được máy 1 dame.
- **Nhân vật: xem [CHARACTERS.md](CHARACTERS.md)** (nhân vật đang dùng, chỉ số Bóng nước / Sức nước / Tốc độ).
- **Phím tắt: xem [KEYS.md](KEYS.md)** (bảng Cài đặt bàn phím kèm mã phím Mac). Tóm tắt: mũi tên / WASD = đi;
  Space = đặt bóng; Control = dùng vật phẩm; 1–8 = ô vật phẩm; V = bảng vật phẩm; E = biểu cảm;
  **F5 = BẮT ĐẦU**.
- **Vật phẩm: xem [ITEMS.md](ITEMS.md)**: công dụng của 29 món (lấy từ tooltip game) và số tối đa mỗi trận.
- **Vật phẩm rất rẻ** (người dùng nói, 14/12/2026): không cần quan tâm chuyện tốn sâm, lò xo, khoan… khi chạy
  tool hay khi thử nghiệm. Chọn cách nhanh nhất, đừng cân nhắc tiết kiệm đồ.
  Người dùng chủ yếu dùng 6 món bằng phím **1–6**. Món nào ở phím nào thì người dùng **đổi tuỳ lúc**, nên tool
  **không được gán cứng**: phải cho cấu hình hoặc hỏi lại. `autobot.json` cũ gán 1 bẫy chuột, 2 đinh, 3 khiên,
  4 bật nhảy, đó chỉ là cách xếp cũ.

### Toạ độ đã đo (cửa sổ 1200×932)

| Thứ | Toạ độ | Nguồn |
|---|---|---|
| Nút BẮT ĐẦU (phòng chờ) | x 772–1052, y 778–858; điểm bấm dùng **(975, 817)** | HANDOFF, SacNuocTool |
| Đồng hồ góc phải (chế độ đặt bom) | hộp `(1020, 105, 1180, 170)`, 4 số đèn 7 đoạn vàng | `clock.py` |
| Đồng hồ GIỚI HẠN (chế độ cũ) | hộp `(1065, 138, 1170, 170)`, so với `timer_0130.png` | `hang.py` |
| Bàn đấu | gốc `(30, 93)`, ô 60 px, 15 cột × 13 hàng | `autobot.py` |
| Ô vật phẩm Ctrl / mép phải bản đồ | x ≥ 994, y 755–835 / x ≈ 942: không được bấm trúng | HANDOFF |
| Thanh CÁ NHÂN (số đồ "x2") | ô k: x = 362 + 60k, chữ số ở y 900–925 | `autobot.py` |
| Đèn đỏ góc cửa sổ (biết game đang giữ bàn phím) | pixel `(20, 15)`: R > 200, B < 150 | `autobot.py` |

(975, 817) được chọn vì tool bấm cả lúc đang đánh: trong phòng chờ điểm này vẫn nằm trên nút BẮT ĐẦU, trong trận
nó rơi vào nền khung VẬT PHẨM chứ không trúng bản đồ. Bản 2.9.6 vẫn có nút BẮT ĐẦU cùng chỗ (`autobot_mau/test/room.png`).

## Bản 2.9.9 (16/12/2026)

- Game báo bản mới lúc 11:48 (hộp "Có bản mới 2.9.9", chỉ nút CẬP NHẬT, xem LOI_HAY_GAP.md). **Người dùng tự bấm CẬP NHẬT**: game tải + cài đè
  `/Applications/SacNuocOnline.app` (Info.plist `CFBundleShortVersionString` = 2.9.9, file chạy 17,4 MB ghi 11:16, mục dữ liệu
  `~/Library/Application Support/BoomViet/data/update_ok.txt` = `3.1.1`, `viendich.dat` ghi 11:48) rồi game tự đóng; lúc đo (13:00) không còn
  tiến trình HLM36 nào (BLUEE PID 58534 vẫn bản 2.9.6, đang sống). Không đo được thời gian tải (người dùng tự bấm). Dấu thời gian file không khớp nhau (file chạy ghi 11:16 nhưng hộp 11:48 vẫn báo đang chạy 2.9.6): chỉ tin Info.plist hiện tại.
- **Chữ ký vẫn ad-hoc, không hardened runtime, SDL, universal** (`codesign -dv`): `DYLD_INSERT_LIBRARIES` vẫn nạp. `dylib/mo_game.sh 1` mở game 2.9.9, `lsof -p PID | grep autoclick` có dylib,
  `/tmp/sacnuoc_autoclick_<pid>` có, `AUTOCLICK_FILE=command.txt`. Không phải sửa dylib. Cửa sổ vẫn 1200×932 (window.txt = 1), tiêu đề "Sặc Nước Online 2.9.9".
- Mở game 2.9.9 vào thẳng màn chọn kênh (session cũ còn): `treo/dang_nhap.py PID HLM36` nhận "chon_kenh", bấm Kênh 6, tới sảnh (nick xHyo). Không còn hộp cập nhật.
- **Giao diện đổi nhẹ** (đo 16/12/2026, ảnh thu về 800; so với BLUEE còn 2.9.6 cùng lúc): chỉ thấy MỘT khác biệt: nút dưới cùng ở sảnh `ĐẠI SẢNH` (x ~ 256) thành `Q.TRƯỜNG` (cùng chỗ; ở phòng chờ vẫn "ĐẠI SẢNH").
  Thẻ "ĐẢO KHO BÁU", nút ĐẬP TRỨNG, chữ "Mới" trên NHIỆM VỤ có ở cả 2 bản. Mẫu của tool vẫn khớp: dựng phòng Đấu trường + map Thuyền Chiến 15 + 4 máy Siêu khó chạy đúng (điểm mẫu như cũ: the_dau_truong 1,00, chu_tc15 1,00, level_sieu_kho 1,00).
  Tên map ở khung BẢN ĐỒ phòng chờ lúc này hiện "Thuyền Chiến 15" (không phải "Leo hạng 9"; dung_phong nhận cả 2 tên). Ô "Người / Số người" ở khung BẢN ĐỒ chữ chồng nhau (lỗi vẽ của game, vô hại).
  Nhân vật xHyo đang chọn trong phòng chờ: Tia Chớp (nhân vật cơ bản, đội đỏ).

## Bản 3.0.0 (17/12/2026)

- 17/12 ~09:55: tắt 2 game (SIGTERM), mở lại bằng `mo_game.sh`; HLM36 gặp hộp "cập nhật" (`dang_nhap.py` thoát mã 2, không tự bấm). Ngay sau đó game tự cài bản mới (không do tool bấm): `/Applications/SacNuocOnline.app` Info.plist `CFBundleShortVersionString` = **3.0.0**, vẫn ad-hoc, universal; 2 tiến trình cũ biến mất và có 1 tiến trình mới KHÔNG dylib (PID 81429) -> `kill -TERM` rồi `mo_game.sh 1` + `2`: dylib nạp (`lsof`), tiêu đề cửa sổ "Sặc Nước Online 3.0.0", `dang_nhap.py` chạy bình thường (không còn hộp cập nhật), `dung_phong.py tc15` / `xk6` chạy đúng (mẫu khớp 1,00, máy Cực khó). Giao diện phòng chờ giống 2.9.9.

## Bản 3.0.1 (18/12/2026)

- 18/12 ~06:20: mở lại BLUEE bằng `mo_game.sh 2` (PID 3007, dylib nạp) gặp hộp "Có bản mới 3.0.1" (chặn hết màn, chỉ nút CẬP NHẬT ~(400, 416) ở toạ độ 800; ghi chú bản: điểm uy tín xem ở Cá nhân, báo rõ lý do + hạn khi tài khoản bị khoá…). Người dùng đồng ý: tool bấm ngầm CẬP NHẬT (`Game.bam(400, 416)` trong `treo/dang_nhap.py`), bấm 1 lần ăn ngay. Sau ~10 s game tự cài đè (Info.plist `CFBundleShortVersionString` = **3.0.1**) và tự mở lại PID mới (3908) mang `AUTOCLICK_FILE=command2.txt` nhưng **KHÔNG nạp dylib** (`lsof` không thấy autoclick.dylib) -> `kill -TERM 3908` rồi `mo_game.sh 2`: PID 3939, dylib nạp, tiêu đề "Sặc Nước Online 3.0.1", `dang_nhap.py 3939 BLUEE` đăng nhập + Kênh 6 tới sảnh bình thường (cửa sổ vẫn 1200×932).
- Giao diện sảnh (nhìn bằng mắt, chưa chạy dung_phong): thanh dưới cùng, thẻ ĐẢO KHO BÁU, TẠO PHÒNG / ĐI TẮT / PHÒNG CHỜ / LUYỆN TẬP, danh sách phòng, kênh chat, nút Q.TRƯỜNG: giống 3.0.0. Điểm uy tín nằm ở mục Cá nhân (chưa xem). Ảnh: scratchpad `bluee_sanh_301.png`.

## Bản 3.0.2 (22/12/2026, máy mới)

- Mở bản 2.9.6 bằng `mo_game.sh`: game **tự tải và cài, không cần bấm** (gói dữ liệu ghi "3.1.5", app lên **3.0.2**), rồi tự mở lại KHÔNG có dylib → tắt, mở lại bằng `mo_game.sh`. Cửa sổ vẫn 1200×932. Địa chỉ bộ nhớ đổi: [TOAN_BO.md](Bot_auto/bo_nho/TOAN_BO.md) mục 17.
