# Phím tắt – Sặc Nước Online

Lấy từ màn **CÀI ĐẶT BÀN PHÍM** trong game (ngày 14/12/2026). Người dùng đổi được phím trong màn này, nên
tool **không gán cứng**: để phím trong file cấu hình, mặc định theo bảng dưới.

Mỗi hành động có 2 phím, phím chính và phím phụ, bấm phím nào cũng được.
"Số phụ" là phím bên **bàn phím số** (numpad).

| Hành động | Phím chính | Mã Mac | Phím phụ | Mã Mac |
|---|---|---|---|---|
| Đi sang trái | Mũi tên trái | 123 | A | 0 |
| Đi sang phải | Mũi tên phải | 124 | D | 2 |
| Đi lên | Mũi tên lên | 126 | W | 13 |
| Đi xuống | Mũi tên xuống | 125 | S | 1 |
| Đặt bóng | Space | 49 | Số phụ 0 | 82 |
| Dùng vật phẩm | Control trái | 59 | Control phải | 62 |
| Ô vật phẩm 1 | 1 | 18 | Số phụ 1 | 83 |
| Ô vật phẩm 2 | 2 | 19 | Số phụ 2 | 84 |
| Ô vật phẩm 3 | 3 | 20 | Số phụ 3 | 85 |
| Ô vật phẩm 4 | 4 | 21 | Số phụ 4 | 86 |
| Ô vật phẩm 5 | 5 | 23 | Số phụ 5 | 87 |
| Ô vật phẩm 6 | 6 | 22 | Số phụ 6 | 88 |
| Ô vật phẩm 7 | 7 | 26 | Số phụ 7 | 89 |
| Ô vật phẩm 8 | 8 | 28 | Số phụ 8 | 91 |
| Bảng vật phẩm | V | 9 | Option phải | 61 |
| Biểu cảm | E | 14 | — | |

**Mã Mac** là mã phím ảo macOS (`kVK_*`), dùng trong `CGEvent(keyboardEventSource:virtualKey:keyDown:)`. Chú ý
mã của phím 5 và 6 không theo thứ tự (5 = 23, 6 = 22).

## Phím khác đã biết (không có trong bảng cài đặt)

- **F5** (mã 96) = **BẮT ĐẦU** trận ở phòng chờ. Tool cũ đã dùng phím này.

## Ghi chú cho tool

- Người dùng chủ yếu dùng **Ô vật phẩm 1–6**. Món nào ở ô nào thì đổi tuỳ lúc (xem [ITEMS.md](ITEMS.md)).
- **Dùng vật phẩm (Control)** dùng món đang được chọn. Ví dụ Coin hồi sinh: gục rồi bấm Ctrl.
- Control và Option là **phím bổ trợ (modifier)**. Gửi bằng CGEvent có thể khác phím thường, vì macOS báo chúng bằng
  sự kiện `flagsChanged`. Tool cũ chưa từng gửi 2 phím này, nên **phải thử** trước khi dựa vào.
- Gửi phím thì luôn gửi đủ **nhấn và nhả** (xem [LOI_HAY_GAP.md](LOI_HAY_GAP.md)).

## Bảng vật phẩm V trong trận (đo 15/12/2026, game 2.9.6, cửa sổ 1200 thu về 800, trận thử 18:55)

- **V** (mã 9, gửi qua key stream `postToPid`) mở **bảng 5×5 ô** = đủ 24 ô vật phẩm (8 ô số + 4 cụm góc) quanh ô "X" giữa;
  bảng hiện **cạnh nhân vật** (vị trí đổi theo chỗ đứng). **V lần nữa đóng bảng.** Người dùng: "bật V lên là dùng được full
  item" → món ở ô góc (không có phím số) vẫn dùng được, không cần đổi ô 1–6.
- Chú thích trên bảng: **"Mũi tên chọn ô · Enter/Alt chọn · Ctrl/Space chọn + dùng"**. Con trỏ = viền vàng 1 ô, lúc mở
  có thể đang ở ô chọn lần trước (HLM36: ô 3 Khiên). Tên món đang trỏ hiện trên đầu bảng.
- **Trong lúc bảng mở, mũi tên điều khiển CON TRỎ, không đi lại được** (trận 19:01: tool không thấy bảng vì mất mũi tên
  → giữ phím đi → con trỏ chạy sang Khiên đội; đã sửa: nao.py xử lý bảng trước mọi việc khác, nguy hiểm thì đóng).
- **Ctrl trái (59) gửi qua key stream CÓ tác dụng**: dùng món đang ở khung "VẬT PHẨM Ctrl" bên phải (Radar x05 → x04 lúc
  10,07 s, BLUEE). Ctrl phải (62): chưa thấy tác dụng (lúc đó khung là Khiên Plus đang bật, không chắc).
- Ô bảng: bước 34,25 px, ô ~31 px; nhận bảng bằng mẫu lõi ô X `train/mau/v_x.png`. Code: `train/nao/kinh_soi.py`.
- **19/12/2026 (3.0.1): con trỏ bảng V luôn bắt đầu ở ô X giữa; V → mũi tên → Ctrl trái là chọn + dùng luôn (0,2–0,36 s), không cần nhìn ảnh. Không bấm Enter** (bảng chưa mở thì Enter mở ô chat).
  Ô Ctrl tự đổi theo món vừa dùng / vừa nhặt. Số đo: `Bot_auto/do_dac/SO_DO.md` mục H.

## Phím lưu theo TỪNG MÁY (đo 22/12/2026)

- Lưu ở `~/Library/Application Support/BoomViet/data/BoomViet/keymap.txt`, không theo tài khoản: `KEYMAP1 16` rồi 16 cặp (chính, phụ) mã SDL, thứ tự như bảng trên (trái, phải, lên, xuống, bóng, dùng món, ô 1–8, bảng V, biểu cảm).
- Bot cần: dùng món = Control trái (224), bảng = V (25). Máy mới có sẵn Option trái (226) và X (27) → bot mở bảng 47 lần mà Khoan, Radar không vơi (trận 185332); món ở phím 1–8 vẫn ăn.
- Đổi máy thì xem file này trước khi đánh.
