# Túi đồ, ô vật phẩm, trang phục – Sặc Nước Online

Cửa sổ 800×632, bản 2.9.6, ngày 15/12/2026. Mới xem, **chưa bấm nút TRANG BỊ / CHỌN NHIỀU / kéo thả**.
**Không bao giờ bấm `XÓA`.**

## Mở

Thanh dưới **CÁ NHÂN (660, 615)** → bảng "Cá Nhân". Thẻ phải: THÔNG TIN ~(530, 104), **VẬT PHẨM ~(620, 100)** (mở sẵn),
HỘI NHÓM ~(710, 104). Thẻ con của VẬT PHẨM (y 137): Thẻ ~(442), **Vật dụng ~(497)**, Trang bị ~(559), Biểu cảm
~(640), Ô chứa ~(710). Đóng: ĐÓNG LẠI ~(306, 553).

Bên trái: CHỌN NHÂN VẬT ▼ ~(306, 138), ảnh nhân vật, VÀNG (số đèn 7 đoạn ~(306, 357)), Tên, Sinh nhật, Giới tính,
Cấp, Bang hội.

## Vật dụng (đồ mang vào trận)

Nhân vật ở giữa ~(585, 282); xung quanh là các ô đồ đang mang:
- **8 ô có số** (góc trên-trái mỗi ô có số 1–8). Lúc xem: 1 Lò xo ~(585, 222), 5 Khiên ~(585, 184),
  6 Khiên Plus ~(466, 282), 2 Đinh bẫy ~(505, 282), 4 Khiên tự động ~(663, 282), 8 trống ~(702, 282),
  3 Nhân sâm ~(585, 341), 7 Bóng điều khiển ~(585, 377).
- 4 cụm 2×2 ô không số ở 4 góc (Cờ lê, Cá hộp, Thuốc, Kim đôi; Khoan, Khiên đội, Kim, trống; Keo dính, Radar,
  Phi tiêu, Kính soi; Khiên tự động đôi, Bình oxy, trống, Bóng tàng hình).

Túi đồ bên dưới: lưới 4 × 2 món, mỗi món có số lượng "x…" (vd. Khiên tự động x727, Phi tiêu x5472, Khoan x2434), trang
01–05 ở y ~541; nút CHỌN NHIỀU ~(556, 409), TRANG BỊ ~(620, 409), **XÓA ~(716, 409): không bấm**.

**Ô có số 1–6 ở đây = phím 1–6 trong trận** (người dùng xác nhận 15/12/2026). Thanh "CÁ NHÂN" trong trận lấy đúng theo
các ô này. Muốn đổi món ở phím nào thì xếp lại ô ở đây. Mỗi kiểu treo cần một cách xếp riêng (tool tự xếp trước khi
treo). Lúc BOT 2000 chạy (04:06) ô là 1 Bóng điều khiển, 2 Đinh, 3 Khiên tự động đôi, 4 Khiên tự động, 5 Khiên,
6 Khiên Plus; sau đó (04:18) đã bị đổi thành cách xếp ở trên.

## Xếp ô (làm được 15/12/2026): `treo/xep_do.py PID bot2000|bot800|darkhero [--thu]`

- **Kéo thả** món vào ô số (người dùng xác nhận; bấm trái / phải vào ô không làm gì). Kéo vào ô đang có món: **hai
  món đổi chỗ**. Kéo từ cụm ô góc vào ô số cũng đổi chỗ. Dylib BomberTool lệnh `keo X1 Y1 X2 Y2` (`chuot.keo`).
- **Khung 24 ô** (dò khung xám, mỗi ô 31×29, góc trên-trái): ô số 5 (570,173), 1 (570,208), 6 (451,268), 2 (490,268),
  4 (650,268), 8 (689,268), 3 (570,328), 7 (570,363); cụm góc: (455|494, 177|211), (646|685, 177|211),
  (455|494, 325|359), (646|685, 325|359). Toạ độ ước lượng ở mục trên lệch 4–7 px, đừng dùng.
- Nhận món: mẫu phần dưới-phải lòng ô (`mau_o`: y+9..27, x+9..29) vì ô số có chữ số đè góc trên-trái; ô số và ô góc vẽ
  hơi khác nên mỗi món có thể có 2 mẫu (`ten.png`, `ten__so.png`, `ten__goc.png` ở `treo/mau/do/`). Món đúng khớp
  1,00, món sai ≤ 0,64 (ngưỡng 0,8). Tool **tự học mẫu**: kéo xong mà món đổi chỗ không nhận ra thì lưu ảnh ô đó.
- Rê chuột vào ô: chú thích có **số món đang có** ("có 66"), giá, "Đã đặt lên ô vật phẩm".
- Cách xếp: BOT 2000 = 1 Bóng điều khiển, 2 Đinh, 3 Khiên tự động đôi, 4 Khiên tự động, 5 Khiên, 6 Khiên Plus;
  BOT 800 = 1 Khoan, 2 Lò xo, 3 Đinh, 5 Nhân sâm; **Dark Hero** (người dùng chốt 15/12) = 1 Radar, 2 Khiên Plus,
  3 Khiên, 4 Kim Plus, 5 Đinh, 6 Bóng điều khiển, 7 Khiên đội, 8 Nhân sâm + 2 món AUTO (Khiên tự động, Khiên tự động
  đôi) ở **ô góc** bất kỳ (`GOC` trong `xep_do.py`: ưu tiên ô góc trống, rồi ô góc có món kiểu này không cần). Đổi qua
  lại 7–8 s. BOT 2000 tự gọi bước này lúc bật.
- **Ô góc bị khoá** (nick chưa mở, HLM36 15/12/2026): cả 16 ô góc là nền xanh có hoa văn (không phải ô xám). Nhận bằng
  mẫu `treo/mau/o_goc_khoa.png` (phần `mau_o`, lệch trung bình < 10). Tool không đặt món AUTO được, báo THIẾU. Có lẽ
  mở bằng "Slot mở rộng" (shop trang 04, 9.000 vàng; BLUEE có 4) – **chưa thử, phải hỏi người dùng**.
- Ô trống (xám phẳng): độ lệch màu `mau_o` ~3; ô có món ≥ 20 (Kim nhỏ ~23).
- Kéo món từ túi vào ô số đang có món khác: món cũ **về túi** (không đổi chỗ sang ô khác).
- Chạy thật Dark Hero 15/12/2026 11:12–11:16: BLUEE xếp đủ 8 ô + Khiên tự động ở góc 5 (685,177), Khiên tự động đôi
  ở góc 6 (646,211); HLM36 xếp đủ 8 ô (kéo 7 món từ túi), 2 món AUTO **không đặt được** (ô góc khoá).
- Mẫu mới: `mau/do/radar__goc|__so`, `kim_plus__so`, `khien_doi__goc|__so`, `khien_tu_dong__goc`;
  `mau/tui/radar`, `kim_plus`, `khien_doi` (cắt `a[y+10:y+38, x+6:x+34]` của ô túi góc (x, y), giống mẫu cũ).
- **Món chỉ có trong túi** (không nằm trong 24 ô): lật túi (5 trang, nút trang y 541, x 488/524/558/592/626) tìm bằng
  mẫu `treo/mau/tui/` (ngưỡng 0,85), **kéo thẳng từ ô túi vào ô số** là được. Túi: 8 ô / trang, góc trên-trái
  (443|515|587|659, 415|474), mỗi ô 67×56; mẫu lấy phần giữa-trái (tránh NEW, dấu ✓, số lượng). Món đang mang có ✓.
- **Game vẽ trang túi chậm:** bấm trang rồi đọc ngay là ra trang cũ (đã tìm sai trang). Chờ vùng túi đổi rồi đứng yên
  2 khung (`lat_trang`). Đọc ô thì dời chuột ra chỗ trống (765, 300) trước, đọc 2 lần khớp nhau mới tin.
- Thử thật 15/12/2026 trên nick maingx (đang sai đồ, 3 món chỉ có trong túi): xếp đủ 6 ô BOT 2000.
- Chưa làm: món chưa có (không có cả trong túi) thì báo THIẾU; phải mua (`treo/mua_do.py`, SHOP.md) rồi chạy lại.

## Trang bị (trang phục)

Thẻ con "Trang bị": ô Biểu hiện, Tóc giả, Mũ, Mặt nạ, Y phục, Túi xách, Đôi cánh, Đặc biệt, Bom nước, Bóng mờ; túi
trang phục bên dưới. Không liên quan ô vật phẩm.

## Ghi chú

- Vàng tăng đúng 6.000 sau 3 trận thắng máy Cực khó (4.535.021 → 4.541.021): khớp 2.000 vàng / trận (BOTS.md).
