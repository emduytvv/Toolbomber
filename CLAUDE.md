# BomberTool: tool tự động cho game "Sặc Nước Online" (macOS)

Tool **mới** để treo / tự chơi game. Tool cũ ở `~/SacNuocAutoClick/`: chỉ đọc để dùng lại, **không sửa / xoá / di
chuyển**; cần code thì chép sang BomberTool. Máy mới: làm theo [SETUP.md](SETUP.md).

## Người dùng

- Trả lời **tiếng Việt**. Cần hỏi thì đưa trắc nghiệm 2–4 đáp án. Thích **đơn giản** (một công tắc bật / tắt).
- **Không tự commit git.** Đã chấp nhận rủi ro bị khoá nick.
- Vật phẩm rẻ: chọn cách nhanh nhất, không cần tiết kiệm đồ. Món ở phím 1–6 người dùng đổi tuỳ lúc: **không gán cứng**.

## An toàn

- Không tự chạy tool / script / binary khi người dùng chưa đồng ý; thử trên ảnh chụp trước.
- Túi đồ: **không bao giờ bấm `XÓA`**. `TRANG BỊ`, kéo thả, nút "+" phải hỏi trước (trừ tool tự mặc đồ ở Kế hoạch).
- Không bấm nút tắt game (764, 615). Không bấm THOÁT RA (717, 609) ở phòng chờ (đó là nút Tin nhắn).
- Mua đồ chỉ bằng **vàng**, không tiêu Xu. Mật khẩu nick không ghi vào .md / log, không gửi ra ngoài.

- **Tool không được chiếm chuột / bàn phím / màn hình của máy** (người dùng dặn 15/12/2026): bấm chuột ngầm qua dylib,
  phím gửi thẳng vào PID game (`postToPid`), chụp cửa sổ kể cả khi bị che. Không di chuột thật, không gửi sự kiện HID,
  không kéo cửa sổ game lên trước, không đổi bộ gõ của máy. Người dùng vẫn làm việc khác trong lúc tool chạy.

## Cách làm việc

- Thông tin **dùng chung** (giao diện, toạ độ, shop, túi đồ, vật phẩm, máy, map, sảnh…) thì ghi ngay ra file theo
  chủ đề, không chờ nhắc. Chưa có file thì tạo, thêm vào bảng dưới. Riêng của một tool thì ghi trong thư mục tool đó.
- **Gặp vấn đề thì tự tìm cách giải quyết** (đọc code, thử, chụp màn, làm thêm công cụ), rồi ghi cách làm (và điều đã
  thử mà không được) vào file hợp chủ đề để lần sau làm luôn.
- Admin game hay sửa map / giao diện: ghi kèm ngày đo, bản game, cỡ cửa sổ; thấy lệch thì sửa file.
- CLAUDE.md chỉ giữ ý chung, ngắn. Chi tiết để file riêng và trỏ tới.
- **Tool không được đứng im** (người dùng dặn 15/12/2026): bật ở màn nào cũng phải tự về màn quen trước
  (`treo/man_hinh.py`), cú bấm quan trọng phải kiểm lại và bấm lại, hỏng thì thử lại; dừng thì ghi lý do vào log file.
  Thử cả trường hợp bật ở màn lạ (trong trận, bảng đang mở…) trước khi báo xong.

## File ghi chú

| File | Nội dung |
|---|---|
| [CHUYEN_MAY.md](CHUYEN_MAY.md) | **Máy mới đọc trước**: clone 2 repo git, khôi phục trí nhớ Claude (`claude_nho/`) + ảnh ghi, train tiếp từng bước |
| [GAME.md](GAME.md) | App game, cỡ cửa sổ, toạ độ cũ 1200×932 |
| [SANH.md](SANH.md) | Đăng nhập, kênh, sảnh, tạo phòng, phòng chờ (đá máy, nhận level / map), chọn map, thoát trận |
| [SHOP.md](SHOP.md) | Shop: bố cục, cách mua, giá, món ở trang nào; tool tự mua `treo/mua_do.py` (đọc "có N"; BOT 2000: < 500 → 1 × 999, BOT 800: < 5000 → 7 × 999, bằng vàng) |
| [KEYS.md](KEYS.md) | Phím tắt, mã phím Mac |
| [ITEMS.md](ITEMS.md) | Công dụng vật phẩm, số tối đa mỗi trận |
| [CHARACTERS.md](CHARACTERS.md) | Nhân vật, chỉ số |
| [BOTS.md](BOTS.md) | Máy (bot): 6 level (mặc định Thường), vàng mỗi trận thắng 200–2000, số dame để chết |
| [KY_THUAT.md](KY_THUAT.md) | Kỹ thuật dùng lại: tìm cửa sổ, chụp, bấm chuột ngầm (dylib, chuột phải), phím, nhận diện; tool cũ; môi trường |
| [LOI_HAY_GAP.md](LOI_HAY_GAP.md) | Lỗi đã gặp, bài học |
| [QUYEN_MACOS.md](QUYEN_MACOS.md) | Quyền macOS (cấp cho VS Code; cách mở app tool) |
| [BOT800.md](BOT800.md), [TOI_UU.md](TOI_UU.md) | Riêng BOT 800 (macro Đấu loại 2), kinh nghiệm tối ưu |
| [bot2000/GHI_CHU.md](bot2000/GHI_CHU.md) | Riêng BOT 2000 (máy Cực khó, map Sự kiện 2) |
| [TUI_DO.md](TUI_DO.md) | Túi đồ: ô đồ mang vào trận, trang phục |
| [cap/GHI_CHU.md](cap/GHI_CHU.md) | Riêng tool cặp 2 tab (map Golem truy đuổi, nick chính ăn vàng, nick phụ hồi sinh) |
| [CO_CHE.md](CO_CHE.md) | Cơ chế game ĐO được: bóng nổ ~3 s, tia nước ~0,5 s, tầm, tốc độ đi ~0,5 s/ô; nhận bóng / nước / đồ rơi trên ảnh; việc còn phải đo trong game |
| [DARK_HERO.md](DARK_HERO.md) | Map Dark Hero: số lần trúng để chết, cách nó đánh, thưởng (túi vàng, map Bonus, giới hạn lượt) |
| [darkhero/GHI_CHU.md](darkhero/GHI_CHU.md) | Riêng tool tìm + né Dark Hero (phòng riêng mỗi nick, nhận diện bàn, né, ghi hình) |
| *(chưa có)* `MAPS.md` | Bản đồ |

## Kế hoạch: tool treo trọn gói (15/12/2026)

Người dùng chỉ điền tài khoản + mật khẩu vào tool; tool tự: đăng nhập, vào kênh → kiểm và mặc đúng nhân vật / item →
món thiếu thì mua bằng vàng (BOT 2000: < 500 → 1 × 999; BOT 800: < 5000 → 7 × 999) → vào / tạo phòng rồi treo (BOT 800, BOT 2000…).

- **Treo nhiều nick cùng lúc, mỗi nick một khác:** số lượng từng món khác nhau, có nick **chưa mua** món nào đó (số 0,
  shop không hiện "có N"), nên **ô vật phẩm 1–6 cũng khác**. Tool không được đoán: với từng nick phải đọc số lượng
  trong shop, mua món thiếu, rồi xếp / đọc lại ô vật phẩm thật (nhận bằng biểu tượng) trước khi treo.
- Người dùng chốt (15/12/2026): **chỉ kiểm / mua món mà kiểu treo của nick dùng**; **tự xếp ô 1–6** theo kiểu treo
  (BOT 800, BOT 2000 xếp khác nhau).
- **Mua đồ chỉ lúc bật tool** (người dùng chốt 15/12/2026), quy tắc theo kiểu treo (xem trên), rồi xếp ô 1–6.
  **Không** kiểm / mua trong lúc đang treo.
- Cấu hình theo từng nick (tài khoản, kiểu treo, món cần có, ô mong muốn) để trong file trên máy, không ghi vào .md.

## Môi trường, chạy

- macOS 26, Apple Silicon. Game 2.9.6 (SDL), cửa sổ **800×632** (gồm thanh tiêu đề 32 px), toạ độ đo từ góc trên-trái
  cửa sổ. Chi tiết: [GAME.md](GAME.md).
- Python: `~/SacNuocAutoClick/.venv/bin/python` (opencv, numpy, pyobjc; không có Pillow).
- Mở game: `~/BomberTool/dylib/mo_game.sh` (dylib bấm chuột trái + phải ngầm).
- Tool và app tool phải chạy từ **shell VS Code** (quyền cấp cho VS Code): [QUYEN_MACOS.md](QUYEN_MACOS.md).

## Quy ước

- Tên file, thư mục, khoá JSON, log, chú thích: tiếng Việt không dấu. Chữ hiện cho người dùng: có dấu.
- Log dạng `HH:MM:SS nội dung`, flush ngay. Dừng bằng SIGTERM / Ctrl+C; `finally` luôn nhả phím, lưu file.
- Thông số chỉnh được để JSON / biến môi trường cạnh script. Đường dẫn tính theo thư mục script.
- Sửa file quan trọng thì giữ bản cũ `*.bak_YYYYMMDD[_lý_do]`.
- Tool mới phải có cách thử không bấm (chế độ chỉ nhìn, debug trên ảnh tĩnh) trước khi gửi phím / chuột thật.
