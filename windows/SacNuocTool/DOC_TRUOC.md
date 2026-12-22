# Chuyển BOT 800 và BOT 2000 (game "Sặc Nước Online") từ macOS sang Windows

Đóng gói ngày 16/12/2026. Bản gốc chạy trên macOS. Việc của bạn: dựng bản Windows, **chỉ gồm BOT 800 và BOT 2000**.
Người dùng trả lời tiếng Việt, hỏi thì đưa trắc nghiệm 2–4 đáp án, thích đơn giản (một công tắc bật / tắt).

## Luật bắt buộc

- Tool không chiếm chuột / bàn phím / màn hình thật; cửa sổ game bị che vẫn phải chạy.
- Không tự chạy tool khi người dùng chưa đồng ý; thử trên ảnh chụp trước, có chế độ chỉ nhìn.
- Mua đồ chỉ bằng **vàng**, không tiêu Xu. Túi đồ: không bao giờ bấm XÓA.
- Không bấm nút tắt game (764, 615). Không bấm THOÁT RA (717, 609) ở phòng chờ (chỗ đó là nút Tin nhắn).
- Mật khẩu chỉ lưu trên máy (`treo/tai_khoan.json`, mẫu: `tai_khoan.mau.json`), không ghi vào log / tài liệu.
- Không tự commit git. Người dùng đã chấp nhận rủi ro bị khoá nick.

## Hai bot

**BOT 800** (phát macro đã ghi, đánh 1 máy level Bình thường, map Đấu loại 2, nhân vật Siêu Lucy):
1. Mỗi tab: `treo/chuan_bi.py PID bot800` (về màn quen, chọn Đấu loại 2, mua món < 5000 thì 7 × 999, xếp ô 1, 2, 3, 5).
2. `macro.py play bot800.json 0 80 <gap> PID... --spawn --taophong`: nhận spawn trên / dưới (dưới thì đảo phím dọc),
   thấy THẮNG thì dừng macro, THOÁT RA, tạo lại phòng.
Mã phím trong `bot800.json` **đã là Virtual-Key của Windows** (macro gốc đến từ bản Windows), thời gian tính bằng giây.
Chi tiết và số đo: `BomberTool/tai_lieu/BOT800.md`, `TOI_UU.md`.

**BOT 2000** (nhìn màn, đánh máy level Cực khó, map Sự kiện 2, nhân vật Siêu Lucy):
`bot2000/bot2000.py PID` mỗi tab một tiến trình; tự mua đồ (< 500 thì 1 × 999), xếp ô 1–6, tạo phòng.
`b2k.py` nhận diện bàn. Chi tiết: `BomberTool/bot2000/GHI_CHU.md`.

Điều kiện chạy (ô vật phẩm, phím, máy): `BOT800_DIEU_KIEN`, `BOT2000_DIEU_KIEN` trong `SacNuocAutoClick/SacNuocTool.swift`.
File Swift cũng là mẫu giao diện (tài khoản, bật/tắt, nhật ký, đếm vàng); chỉ lấy phần BOT 800, BOT 2000.
Bỏ qua phần Macro tự ghi, Cặp 2 tab, Dark Hero, train. Một số tài liệu có nhắc tới chúng.

## Phải thay gì khi sang Windows

| macOS | Ở đâu | Windows (gợi ý, chưa thử) |
|---|---|---|
| Chụp cửa sổ bằng Quartz | `macro.py` (find_wid, grab), `dylib/cua_so.py` | `PrintWindow` với cờ 2 |
| Gửi phím: `key stream` (`postToPid`), dòng "PID MÃ 1|0" | `key.swift`, `macro.py` (VK2MAC) | `PostMessage` WM_KEYDOWN/UP kèm scan code |
| Bấm chuột ngầm qua dylib + file lệnh (trái, phải, kéo, di, gõ chữ) | `autoclick.m`, `chuot.py` | `PostMessage` WM_MOUSEMOVE / BUTTON; WM_CHAR |
| Mở nhiều bản game | `mo_game.sh`, `dang_nhap.py` | chạy .exe nhiều lần |
| `fcntl` khoá file, `/tmp`, đường dẫn `~/BomberTool`, `~/SacNuocAutoClick` | nhiều file | `msvcrt` / thư mục tạm; gom về 1 thư mục, đường dẫn tương đối |
| `session.txt` trong `~/Library/Application Support/BoomViet/...` | `dang_nhap.py` | tìm vị trí tương ứng trong AppData |
| App SwiftUI | `SacNuocTool.swift` | Python + tkinter là đủ |

Python cần: opencv-python, numpy, pywin32.

## Toạ độ và ảnh mẫu: phải kiểm lại

- Toạ độ, ngưỡng, ảnh mẫu đo trên cửa sổ Mac **800×632, gồm thanh tiêu đề 32 px**. Vùng client có lẽ là 800×600,
  tức (x, y − 32): **phải chụp ảnh để xác nhận**, chú ý DPI scaling.
- Cách ít sửa nhất: hàm chụp trả ảnh 800×632 (đệm 32 px trên đầu), hàm bấm trừ 32 px.
- Font / màu trên Windows có thể khác: mẫu không khớp thì cắt lại (`tao_phong_mau.npz`, `treo/mau/`, `bot2000/mau_*.png`).
- Mẫu đo ở game 2.9.6; game hiện tại 2.9.9. Một số bước mua / xếp đồ chưa được thử lại trên bản mới.
- Thời gian trong `bot800.json` và trong `bot2000.py` tính theo độ trễ máy Mac: phải thử và chỉnh lại.
- `SacNuocAutoClick/HANDOFF_WINDOWS.md` là bàn giao cũ cho **chế độ khác** (đánh round). Chỉ tham khảo phần
  "Gợi ý kỹ thuật cho Windows"; yêu cầu chức năng trong đó không áp dụng.

## Thứ tự nên làm

1. Chụp được cửa sổ game khi bị che; phím và chuột ngầm ăn (con trỏ thật không nhúc nhích).
2. Chạy chế độ nhìn trên ảnh chụp: nhận phòng chờ, spawn, bàn Sự kiện 2.
3. BOT 800: tạo phòng, rồi phát macro. 4. BOT 2000. 5. Mua / xếp đồ, đăng nhập. 6. Giao diện.
