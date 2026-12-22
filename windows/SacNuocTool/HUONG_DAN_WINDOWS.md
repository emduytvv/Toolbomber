# Sặc Nước Tool trên Windows: BOT 800 / BOT 2000

Bản chuyển từ macOS sang Windows (16/12/2026), thử trên game **3.1.1**, Windows 11, màn hình 150%.

## Bản 18/12/2026 (game 3.1.4): đổi gì

- **Nhân vật đúng = Thiên Sứ HOẶC Siêu Thiên Sứ** (người dùng chốt). Đang là 1 trong 2 thì để nguyên; chưa đúng thì tool tìm
  ô Thiên Sứ **theo hình** trong lưới (mỗi nick xếp lưới khác nhau: bluee ở hàng 1 cột 4, WhyNot không có ở 3 hàng đầu), cuộn
  từng nấc; nick không có Thiên Sứ thì chọn Siêu Thiên Sứ. Mẫu cắt từ ảnh thật 3.1.4 (`SacNuocAutoClick\mau_nhan_vat\`).
- **Sửa lỗi lặp "F5 chưa ăn"**: bấm F5 mà vẫn ở phòng chờ (phòng không máy / sai map) thì tool sửa phòng (chọn Đấu loại 2 +
  thêm máy; không được thì "←" ra sảnh, tạo phòng mới) rồi kiểm nhân vật. 3 lần liền không được: thôi treo tab đó.
- **Vào trận map lạ 4 trận liền** (không nhận ra spawn: chọn map hỏng) cũng thôi treo tab đó, không đánh bừa mãi.
- **Game 3.1.4 vẽ chữ khác 3.1.1** (gốc của các lỗi): nút CHỌN BẢN ĐỒ / nhãn [Máy] lệch 10,1 / 11,7 so với ngưỡng 10 nên tạo phòng
  hỏng; mẫu chữ chọn map và số lượng trong shop không khớp. Đã sửa cho cả BOT 800 và BOT 2000: so thêm theo hình
  (`cua_so.khop_mau`), chọn map theo dòng nhóm (`chon_map.py`), đọc số shop bằng mẫu mới (`mau/shop/so_314.npz`).
  Đã thử trên ảnh thật + bảng map giả lập; **chưa chạy trên game thật**.
- **Nhật ký ra file** `nhat_ky.log`. Có lỗi: bấm đúp **`GOM_LOI.bat`** → `SacNuocTool_LOI_<ngày>.zip` trên Desktop để gửi kiểm.

## Dùng

1. Bấm đúp **`SacNuocTool.bat`** để mở bảng điều khiển (`SacNuocTool.bat --on` thì mở là bật luôn).
2. **＋ Thêm nick** (tài khoản / mật khẩu / kênh), rồi bấm **Đăng nhập**: tool tự mở tab game, điền, vào kênh.
3. Tick **Phát** ở các nick muốn treo, chọn **BOT 800** hoặc **BOT 2000**, bấm **BẬT TOOL**.
4. Bấm lại nút (hoặc đóng bảng) để **TẮT**: dừng hết, nhả phím, trả chuột cho game.

Tài khoản lưu ở `BomberTool/treo/tai_khoan.json` (chỉ trên máy này). Thống kê vàng ở `cai_dat.json`.

## Gửi sang máy Windows khác

1. Máy này: bấm đúp **`DONG_GOI.bat`** → ra `SacNuocTool_<ngày>.zip` cạnh thư mục tool. Gói KHÔNG có tài khoản / mật khẩu,
   thống kê vàng, log.
2. Máy kia: cài Python 3.10+ (python.org, tick "Add python.exe to PATH"), giải nén, bấm **`CAI_DAT.bat`** một lần,
   rồi mở **`SacNuocTool.bat`**, thêm nick.
3. Game cài ở đâu cũng được: tool tự dò (game đang chạy, `%LOCALAPPDATA%\BoomViet`, Desktop, ổ C/D); không thấy thì
   bấm **Chọn file game**. Lần đầu tool đặt chế độ 800×600 cho đúng file đó → **tắt game, mở lại** một lần.
4. Game phải cùng bản **3.1.1** (mẫu ảnh cắt ở bản này). Game cập nhật bản mới thì có thể phải cắt lại mẫu.
5. Phần mềm diệt virus có thể cảnh báo vì tool ghi vào bộ nhớ game (móc chuột); khi đó cho phép thư mục tool.

## Quy tắc mua đồ (bằng vàng, không bao giờ tiêu Xu)

| Bot | Khi nào | Quy tắc |
|---|---|---|
| BOT 800 | lúc bật, mỗi 30 phút, hoặc 3 trận liền không thắng | món < 1000 thì mua **2 × 999**, rồi xếp lại ô 1, 2, 3, 5 |
| BOT 2000 | lúc bật | món < 500 thì mua 1 × 999 |

Thiếu vàng thì mua được món nào mua món đó, món còn thiếu ghi trong nhật ký. Đổi chu kỳ kiểm: biến môi trường `KIEM_DO` (giây), `KIEM_THUA` (số trận).

## Khác bản Mac

- **Cỡ game 800×600.** Tool tự đặt chế độ tương thích "DPI unaware" cho `BoomViet.exe` (khoá HKCU
  `...\AppCompatFlags\Layers`). Game vẽ 800×600, Windows phóng lên cho vừa màn. Lần đầu thì phải tắt game, mở lại.
  Gỡ: xoá giá trị đó trong registry.
- **Bấm ngầm**: PostMessage + móc `GetCursorPos` trong game (`SacNuocAutoClick/moc_chuot.py`) thay cho dylib. Chuột thật
  không bị động tới.
- **Lúc bot chạy, cửa sổ game bị khoá với chuột / bàn phím thật** (để chuột thật không chen vào cú bấm của tool).
  TẮT tool là mở lại. Tắt tính năng này: biến môi trường `KHOA_GAME=0`. Nếu tool bị tắt ngang mà game không nhận chuột:
  `python SacNuocAutoClick\win_game.py tha <PID game>`.
- Game bị **thu nhỏ** thì tool tự mở lại (không giành focus). Bị cửa sổ khác che thì vẫn chạy.
- **Màu**: ảnh chụp được đổi về hồ sơ màu của màn Mac lúc cắt mẫu (`BomberTool/dylib/man_hinh_chuan.icc`).
- **Game 3.1.1 đổi giao diện**, đã cắt lại mẫu (bản cũ giữ trong `*_mac296*`): shop (thứ tự món, phông số), bảng mua,
  "Sai tên đăng nhập", ô máy trong phòng, chữ "Sự kiện 2" ở phòng chờ. Chọn bản đồ giờ **tìm chữ** (`chon_map.py`)
  vì 3.1.1 thêm nhiều nhóm map. Level Cực khó nhận bằng biểu tượng (chữ "Cực khó" không còn).
- **Mở thêm tab game**: tool xoá phiên đăng nhập đã lưu trước, kẻo tab mới tự vào nick cũ và đá tab đang treo.

## Đã thử thật (16/12/2026, nick bluee)

- Đăng nhập tự động, chọn kênh; shop (đọc số 33/33, bảng mua rồi HỦY); xếp ô bằng kéo thả; tạo phòng, đá máy thừa, chọn map.
- BOT 800: 6/6 + 4/4 trận THẮNG (cả spawn trên lẫn dưới), ~11 s / vòng, +800 vàng / trận.
- BOT 2000: trận 1 THẮNG (31 s); trận 2 bỏ sau 6 lần nổ (đúng luật của bot gốc).
- **Chưa thử**: mua thật (bấm XÁC NHẬN) vì lúc thử mọi món đều > 1000; treo nhiều tab cùng lúc.

## Kiểm nhanh khi có lỗi

```
python SacNuocAutoClick\win_game.py ds                      # liệt kê tab game (PID, cỡ)
python BomberTool\treo\dang_nhap.py PID --thu               # nhận màn đăng nhập / chọn kênh / sảnh
python BomberTool\treo\mua_do.py PID bot800 --thu-bang      # mở shop, thử bảng mua rồi HỦY (không mua)
python BomberTool\treo\xep_do.py PID bot800 --thu           # đọc 8 ô vật phẩm
python SacNuocAutoClick\chon_map.py debug ANH.png           # tìm dòng map trong ảnh bảng CHỌN BẢN ĐỒ
```
Ảnh lỗi: `%TEMP%\sacnuoc_mua_do\`, `%TEMP%\sacnuoc_ban_do_*.png`, `SacNuocAutoClick\spawn_log\`, `BomberTool\bot2000\log\`.
