# Game Sặc Nước Online: app, cửa sổ, toạ độ cũ

Chuyển từ CLAUDE.md ngày 15/12/2026. Giao diện ngoài trận (800×632): [SANH.md](SANH.md).

## Game

- App: `/Applications/SacNuocOnline.app`, bundle id `com.sacnuoc.online`, bản **2.9.6** (ảnh cũ còn có 2.8.2).
- Một file chạy universal (x86_64 + arm64) `Contents/MacOS/SacNuocOnline`, viết bằng **SDL 2.30.9**.
  Ký **ad-hoc**, không có hardened runtime, nên `DYLD_INSERT_LIBRARIES` vẫn nạp được (bộ tool cũ đã làm vậy).
- `NSHighResolutionCapable = false`: game không Retina. Cửa sổ **1200 × 932 điểm, tính cả thanh tiêu đề macOS
  (~28 px)**. Chụp ở độ phân giải danh nghĩa ra đúng 1200×932 px, nên **toạ độ ảnh = toạ độ cửa sổ, tỉ lệ 1:1**.
  Mọi toạ độ trong tool cũ đo từ góc trên-trái **của cả cửa sổ** (gồm thanh tiêu đề).
- Ảnh khác 1200×932 (cửa sổ thu nhỏ ở dải Stage Manager ra ~120×150, thu xuống Dock, đổi cỡ) thì tool cũ **bỏ
  khung đó**, không đoán tỉ lệ.
- **Cỡ cửa sổ do game tự chọn** (đọc mã ngày 14/12/2026): game vẽ gốc 800×600, phóng ×1 / ×1,5 / ×2; thanh tiêu đề
  thật là **32 px** (800×632, 1200×932). Lựa chọn lưu ở `~/Library/Application Support/BoomViet/data/BoomViet/window.txt`
  (0 / 5 = tự động, 1 = 1200x900, 2 = 1600x1200, 3 = phóng vừa màn, 4 = ?). Game **giới hạn** mức phóng theo màn:
  m = min(rộng × 3/4, cao) của màn (điểm); m > 1079 mới cho ×1,5, > 1439 cho ×2. Màn MacBook mặc định
  1512×982 (m = 993) **chỉ được 800×632**; muốn 1200×932 phải để màn "Nhiều không gian hơn" (1800×1182) hoặc màn ngoài.
  Log của game: `boot.txt` / `boot_prev.txt` cùng thư mục (dòng `cỡ cửa sổ: chế độ N xS -> WxH`).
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
