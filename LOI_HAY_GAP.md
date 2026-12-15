# Lỗi đã gặp, bài học

Chuyển từ CLAUDE.md ngày 15/12/2026. Gặp lỗi mới mà giải được thì ghi thêm vào đây (hoặc file chủ đề), kèm ngày.

## Lỗi đã gặp, bài học

- **Luôn gửi cả nhấn lẫn nhả.** SDL lọc lệnh nhả lẻ khi nó tưởng phím đã nhả. Gỡ phím kẹt bằng **nhấp nhanh**
  (nhấn 30 ms rồi nhả) từng mũi tên. Từng có lỗi nhân vật đi mãi sang trận sau vì chỉ gửi lệnh nhả.
- **Bom tự đặt đầu round sau (chưa giải xong):** nick chưa đặt được bom lúc bấm (đứng chung ô, đang bị nhốt bóng)
  có vẻ bị game **giữ lượt bấm** và tự đặt sau đó. Đây mới là phỏng đoán. HANDOFF bảo bấm Space 2 lần cách
  0,15 s; `bomb.py` (mới hơn) đổi thành **bấm 1 lần, giữ 120 ms** vì lần thứ 2 cũng bị giữ lượt.
- Đồng hồ chế độ đặt bom: đứng ở 01:20 lúc đếm ngược rồi mới chạy. Hết round nó đứng yên 1–3 s, rồi round sau lại
  01:20 mà không về phòng chờ. Hết trận về phòng thì vùng này không còn là đồng hồ.
- Phát hiện hết round bằng "**số đứng yên > 1,5 s**", đừng dùng "2 lần đọc giống nhau" (chụp nhanh thì 2 lần trong
  cùng một giây cũng giống nhau). Chỉ hành động khi thấy đồng hồ **đi từ trên mốc xuống** để không bấm lặp. Cho
  dung sai `AT-2` vì chụp chậm có thể lỡ đúng giây.
- Không chụp được (thu nhỏ, khoá màn hình): ghi "không chụp được, chờ", chờ 2 s rồi thử lại. Chỉ dừng khi
  `kill -0 PID` báo game đã tắt.
- Stage Manager thu nhỏ cửa sổ nằm sau, nên tool không thấy gì. Autobot phải kéo game lên trước.
- Toạ độ bấm phải an toàn ở **mọi màn** (phòng chờ lẫn trong trận) nếu tool bấm liên tục.
- Bấm bằng chuột thật (HID) thì SDL bấm vào chỗ chuột di chuyển tới lần cuối. Nếu người dùng đụng chuột giữa lúc
  tool di chuột và lúc bấm, cú bấm sẽ trượt chỗ. **Kiểm vị trí con trỏ ngay trước mouseDown.** Cửa sổ game có thể
  nằm ở màn hình phụ với toạ độ âm, ví dụ x = -1514.
- Trong túi đồ **không bao giờ bấm `XÓA`**. `TRANG BỊ` / `CHỌN NHIỀU`, kéo thả hay nút túi "+" phải hỏi người dùng
  trước (riêng tool tự mặc đồ người dùng đã yêu cầu, xem "Kế hoạch" ở đầu file). Rê chuột là đủ để đọc tooltip.
- Bản 1 mở bằng `autoclick.sh start` thì game phải đang tắt. Bản 2 trở đi dùng `open -n`. Bản mở ngoài tool
  không có dylib nên không bấm chuột được. Hai bản cùng nick thì một bản bị đá ra.
- HANDOFF nói trong file game có chuỗi `BotBan` (cơ chế khoá nick bot). `strings` trên bản 2.9.6 **không thấy**
  chuỗi này (có `lg_Macro`), nên vẫn chưa rõ.
- **Bộ gõ tiếng Việt (Telex) làm sai chữ gõ bằng phím ảo** (15/12/2026): `postToPid` vẫn qua bộ gõ của macOS. Phím đi
  (mũi tên), Space, F5, số phụ không sao; gõ chữ vào ô nhập thì sai. Dùng lệnh `go` của dylib BomberTool (SANH.md).
  Không đổi bộ gõ của máy (luật không chiếm máy, CLAUDE.md).
- Tạo sự kiện chuột phải bằng `mouseEventWithType` có `buttonNumber = 0` → SDL hiểu là chuột trái (KY_THUAT.md).
- **Nhận nhân vật mình theo màu trang phục là hỏng khi đổi đồ** (15/12/2026, BOT 2000): băng đô đỏ của Siêu Lucy bị
  thay bằng mũ / áo Noel đỏ, tool nhận nhầm ô rồi tự "chỉnh" đi chỗ sai. Mũi tên đỏ trên đầu chỉ hiện lúc đếm ngược.
  Cách bền: so với ảnh nền lúc trống ở vùng nhân vật hay đứng (`bot2000/b2k.py` `me_nen`), lấy **mép dưới** của
  vùng khác nền (đầu chibi to tràn lên ô trên). Con trỏ game (đứng ở cú bấm cuối) cũng che hình: dời bằng lệnh `di`.
- **Tự học mẫu nhận diện là nguy hiểm** (15/12/2026, `treo/xep_do.py`): sau cú kéo, ô chưa kịp đổi mà tool đã lưu ảnh ô
  làm mẫu của món mới → lưu ảnh Đinh bẫy thành mẫu "Lò xo ở ô số" và "Khiên tự động đôi ở ô góc", lần sau xếp sai ô
  (BOT 2000 mang Nhân sâm ở ô 5). Giờ chỉ học khi ảnh ô không giống món nào khác (> 0,8) và ô không trống; mẫu sai
  cất ở `treo/mau/do_sai_20261215/`. Bài học: thêm mẫu tự động thì phải kiểm nó không trùng mẫu món khác.
- **Shop / bảng chọn map nhớ trạng thái lần trước** (thẻ shop đang mở, nhóm map đang mở): đừng bấm theo toạ độ cố
  định mà phải kiểm màn trước (SHOP.md lỗi 6, SANH.md mục chọn map).
- **Bật tool ở màn lạ là đứng** (15/12/2026): bật BOT 2000 lúc đang trong trận, cú ĐỒNG Ý của bảng hỏi thoát bị nuốt, bot
  chỉ bấm 1 lần rồi đi mua đồ / xếp ô ở màn sai và tự dừng. Giờ lúc bật luôn gọi `treo/man_hinh.py` `ve_man_quen`: nhận
  màn (bảng hỏi thoát, bảng quà, trong trận, shop / bảng mua, chọn map, tạo phòng, CÁ NHÂN, chọn kênh, sảnh, phòng)
  rồi bấm nút thoát của màn đó, lặp tới sảnh / phòng chờ; màn không nhận ra 3 s thì lưu ảnh `/tmp/sacnuoc_man_la_*`
  và bấm "←". `forfeit` bấm lại ĐỒNG Ý nếu bảng còn sau 1,2 s. Thử thật: shop, CÁ NHÂN, bảng hỏi kẹt đều thoát được.
  Bài học: tool nào cũng phải đưa game về màn quen trước khi làm, và mọi cú bấm quan trọng phải kiểm lại + bấm lại.

- **`pkill -f` của app giết nhầm shell** (15/12/2026): bật Cặp 2 tab thì app chạy `pkill -f "macro.py cap|cap/cap.py"`;
  shell nào có chuỗi đó trong dòng lệnh (vd lệnh vừa mở app vừa `pgrep -fl "cap/cap.py"`) bị giết theo (exit 144).
  Kiểm tiến trình bằng `ps | grep "cap\.py"` ở lệnh riêng, đừng ghép với lệnh mở app.

