# Vật phẩm dùng trong trận – Sặc Nước Online

Danh sách công dụng của từng vật phẩm. Mọi mô tả đều lấy từ tooltip trong game (bản 2.9.6, đọc ngày 14/12/2026).

## Cách dùng chung

- Muốn mang vật phẩm vào trận thì phải đặt nó lên **ô vật phẩm** (cụm ô quanh nhân vật trong bảng Cá Nhân).
- Mỗi món có giới hạn **tối đa mỗi trận**. Túi có hàng nghìn cái thì mỗi trận cũng chỉ dùng được bấy nhiêu.
- Ô có số dùng bằng **phím số**. Người dùng thường dùng 6 món bằng phím **1–6**, và món nào ở phím nào thì đổi
  tuỳ lúc. Ô không số chọn bằng "x", hiện chưa cần quan tâm.
- **AUTO**: món tự kích hoạt khi nằm trong ô vật phẩm, không cần bấm phím.
- Nhãn trong túi: `V` = đang đặt trên ô vật phẩm; `NEW` = mới nhận, chưa xem; `x1234` = số lượng.

## Danh sách (29 món)

Cột **Tối đa** là số cái mang được mỗi trận. Cột **Giá** là giá ghi trong tooltip.

### Thoát / sống sót khi bị nhốt trong bóng nước

| Tên | Icon | Công dụng | Tối đa | Giá |
|---|---|---|---|---|
| **Kim** | Ghim/kim xanh nhỏ | Đang bị nhốt trong bóng nước: bấm dùng để **thoát ra ngay**. | 1 | 24 |
| **Kim Plus** | Kim xanh lớn có lông | **KHÔNG dùng được trong trận (người dùng chốt 19/12/2026): tool bỏ qua món này.** Mô tả của game: như Kim, mỗi trận mang được 2 cây. | 2 | 36 |
| **Bình oxy** | Bình oxy xanh-trắng | Đang bị nhốt: bấm dùng để **thở thêm**. Thời gian đến lúc bóng vỡ được tính lại từ đầu. | 1 | 15 |
| **Khiên tự động** (AUTO) | Khiên xanh lá, viên đá xanh dương | **Khiên bị động DUY NHẤT có tác dụng (người dùng 17/12, NGUOI_DUNG_CHOT 45): x2 = đỡ 2 dame.** Để trong ô vật phẩm: **tự bật khiên 3 giây khi sắp bị nhốt** (1 lần). **Mỗi khiên chỉ kích hoạt được 1 lần mỗi trận** (người dùng chốt 16/12/2026): ô x2 = 2 khiên = tối đa 2 lần hứng, mỗi lần tụt 1 nấc (x2→x1→x0, ô xám); hết là hết. Đo 20 lượt: 2→1 rồi 1→0 cách ~25–30 s, hoặc 2→0 trong 1 khung (~0,3 s); HUD đọc số xN được (`train/nhan_dien/doc_so_khien.py`, GHI_CHU.md). | 2 | 96 |
| **Khiên tự động đôi** (AUTO) | Khiên đỏ-vàng | Để trong ô vật phẩm: sắp bị nhốt mà **người yêu (đã kết đôi) đang cùng đội** trong trận thì tự bật khiên 3 giây. Được dùng trước Khiên tự động thường. Cũng chỉ kích hoạt 1 lần/trận. Đo 16/12/2026 (20 lượt tập né, không ai kết đôi): ô 6 LUÔN x1, kể cả sau khi ô 5 đã hết và bị nhốt: hợp mô tả (cần người yêu cùng đội mới kích hoạt). | 1 | 96 |
| **Kim đôi** | Phi tiêu đầu trái tim đỏ | Người yêu (đã kết đôi) bị nhốt: bấm dùng lúc mình đang tự do để **cứu từ xa**. Nhẫn đôi Kim cho 2 cây mỗi ngày. | 2 | 30 |

### Hồi sinh (chỉ dùng ở chế độ đánh quái hoặc Đấu trường)

| Tên | Icon | Công dụng | Tối đa | Giá |
|---|---|---|---|---|
| **Đồng xu giải cứu** | Đồng xu vàng, trái tim đỏ | Chế độ đánh quái (Vượt ải, Boss, Phiêu lưu, Quái vật mùa 2): bấm dùng để **hồi sinh 1 đồng đội đã gục** (người gần nhất). Mua ở cửa hàng hoặc nhặt trên map quái. Còn hạn Thẻ giải cứu thì mỗi ngày được tặng 3 đồng. | 1 | 12 |
| **Coin hồi sinh** | Đồng xu tím, dấu "+" vàng | Chế độ đánh quái (không dùng ở map Bonus): gục rồi bấm **Ctrl** (hoặc phím số của ô chứa Coin / nút VẬT PHẨM) để **tự hồi sinh tại chỗ sau 3,5 giây**. | 1 | 150 |
| **Coin hồi sinh Đấu trường** | Đồng xu tím, tim vàng | Chỉ dùng ở **Đấu trường** (đánh với máy): gục rồi bấm Ctrl (hoặc phím số của ô chứa Coin / nút VẬT PHẨM) để hồi sinh tại chỗ sau 3,5 giây, bất tử 2,4 giây. Tối đa 1 lần mỗi trận. Coin hồi sinh thường không dùng được ở đây. | 1 | 500 |

### Phòng thủ chủ động

| Tên | Icon | Công dụng | Tối đa | Giá |
|---|---|---|---|---|
| **Khiên** | Khiên nhỏ xanh bạc | Bấm dùng: **chống tia nước trong 3 giây**. | 2 | 50 |
| **Khiên Plus** | Khiên xanh lớn, viền pha lê | Như Khiên (3 giây), nhưng mỗi trận mang được 3 cái. | 3 | 96 |
| **Khiên đội** | Khiên đỏ có cánh | Bấm dùng: **bạn và cả đội miễn nước 5 giây**. | 1 | 120 |

### Tấn công / bẫy đối thủ

| Tên | Icon | Công dụng | Tối đa | Giá |
|---|---|---|---|---|
| **Phi tiêu** | Vài mũi phi tiêu đỏ | Ném theo hướng đang nhìn. Bay thẳng tới khi gặp tường hoặc hộp; **trúng bóng nước thì bóng nổ ngay**. | 3 | 22 |
| **Bóng điều khiển** | Hộp kíp nổ có ống đỏ | Đặt bóng **không tự nổ**, bấm **SPACE** để kích nổ (người dùng xác nhận 19/12/2026; đo 12 lần: nổ sau ~0,145 s, lần Space đó không đặt bóng, 2 quả trên sàn thì nổ cùng lúc, 1 lần). Bóng vẫn nổ dây chuyền nếu trúng tia nước khác. | 3 | 48 |
| **Bóng tàng hình** | Giọt nước xanh | Bấm dùng: trong 16 giây, bóng bạn đặt **đối phương khó nhìn thấy**. | 3 | 100 |
| **Đinh bẫy** | Cây đinh/ghim tròn xanh | Đặt dưới chân: bóng nước nào nằm trên ô có đinh **nổ ngay**. | 3 | 15 |
| **Vỏ chuối** | Quả chuối vàng | Đặt dưới chân: đối thủ giẫm phải **trượt dài** tới khi đâm vào vật cản. | 1 | 15 |
| **Keo dính** | Tuýp keo đỏ-vàng | Đặt dưới chân: đối thủ đi vào vùng keo bị **chậm (tốc 2) trong 12 giây**. Tia nước xoá được keo; Thuốc giải được. | 3 | 15 |
| **Bẫy chuột** | Bẫy chuột vàng | Đặt dưới chân: đối thủ giẫm phải **bị nhốt như dính bóng nước**. Đang cưỡi thú thì rơi khỏi thú. Tia nước không xoá được bẫy. | 2 | 15 |

### Di chuyển / phá map

| Tên | Icon | Công dụng | Tối đa | Giá |
|---|---|---|---|---|
| **Khoan** | Mũi khoan đỏ | **Phá ngay 1 khối** phá được nằm trước mặt. | 3 | 25 |
| **Lò xo** | Lò xo có nắp xanh-cam | **Nhảy qua** bóng nước và vật cản phía trước. Mỗi ô nhảy qua tốn 1 lò xo, tối đa 3 ô. | 3 | 18 |

- **Khoan, đo trong trận 19/12/2026 (3.0.1, HLM36, n 17):** đứng kề thùng, đang giữ phím hướng vào thùng, bấm phím món → thùng mất sau 0,05–0,09 s (trung vị
  0,073), không hụt lần nào. Tên trong bộ nhớ: `drill`. Dùng được ngay khi giờ trận chạy (bấm liền 3 cái trong ~0,8 s).

- **Lò xo, đo 19/12/2026:** nhảy qua đúng 1 ô vật cản (bóng / thùng), đáp ô sau nó, bay 0,33 s, 1 cái / lần; đang bay thì tia không chạm (3 / 3), ô đáp phải sạch. Chi tiết + bảng V, Ctrl, Bẫy chuột, Khiên Plus: `Bot_auto/do_dac/SO_DO.md` mục H.
- **Bẫy chuột:** chỉ đặt được ở ô kẹp giữa 2 thùng đối diện (đo 1 / 1, đúng lời người dùng).

### Thông tin

| Tên | Icon | Công dụng | Tối đa | Giá |
|---|---|---|---|---|
| **Radar** | Chảo radar xanh | Bấm dùng: **thấy vùng tia nước của mọi bóng** trong 30 giây. | 6 | 25 |
| **Kính soi** | Ống nhòm/kính xanh-trắng | Bấm dùng: **thấy đồ giấu trong các hộp** trong 12 giây. **Vùng soi = KHỐI VUÔNG 5×5 quanh ô đứng lúc dùng (bán kính 2 ô theo cả 2 trục, kể cả 4 góc (±2, ±2))**. ĐO 16/12/2026 từ 96 lượt log `Kính soi: thấy món` + vị trí thân lúc dùng (`quyet_dinh.txt`): 213 / 216 món nằm trong |dx| ≤ 2 và |dy| ≤ 2 (góc (±2, ±2): 31 món; (±2, 0) 42; …); 3 món ngoài là ca mất vị trí (hàng 0–1 đoán). Người dùng 16/12 13:4x: "chỉ soi vài ô quanh người" (thay ý 15/12 "cả bản đồ"). Thùng ngoài 5×5 = CHƯA BIẾT; thùng trong 5×5 không hiện đồ = rỗng. Code: `nao/kinh_soi.py` `SOI_R` (2), `NhoSoi.vung / rong()`. Dùng được ngay từ giây 0 (người dùng). | 1 | 15 |

### Tăng sức mạnh / giải hiệu ứng

- **Nhân sâm, đo 19/12/2026 (3.0.1, Siêu Thiên Sứ, 8 trận, bấm ở giây 0,1):** ăn sau 0,06–0,08 s; 2 / 2 / 6 → **7 / 7 / 10**; kéo dài 14,97–14,99 s rồi tụt về chỉ số gốc + món
  đã nhặt. Lúc tụt, tốc giảm 1–4 nấc ngay: đường đi và bom đặt 2–3 s cuối phải tính bằng tốc gốc.

| Tên | Icon | Công dụng | Tối đa | Giá |
|---|---|---|---|---|
| **Nhân sâm** | Củ nhân sâm cam có mặt, lá xanh | Bấm dùng: bóng, sức nước và tốc độ **vượt mức tối đa** của nhân vật 1 nấc (không quá 10), trong 15 giây. | 1 | 50 |
| **Thuốc** | Lọ thuốc tím | **Xoá hiệu ứng xấu** do vật phẩm ác quỷ (nguyền Quỷ tím, chậm do keo…). | 3 | 46 |

### Thú cưỡi / chế độ đặc biệt

| Tên | Icon | Công dụng | Tối đa | Giá |
|---|---|---|---|---|
| **Cá hộp** | Lon xanh lá, số "3" | Đang cưỡi rùa chậm: cho rùa ăn để thành **rùa nhanh**. | 1 | 15 |
| **Cờ lê** | Cờ lê bạc | Đang cưỡi phi thuyền hỏng: sửa thành **phi thuyền bay nhanh**. | 1 | 15 |
| **Nhím giả** | Con nhím nâu | Chỉ dùng ở kiểu chơi **Con nhím**, khi chưa hoá nhím: **giả làm nhím 15 giây** để đối thủ tưởng bạn đã vỡ bóng. Bấm phím bóng hoặc dính nước thì hết giả. | 10 | 10 |
| **Siêu nhím** | Lon đỏ-cam | Chỉ dùng khi **đã hoá nhím**: nhím chạy nhanh hơn (tốc 4 lên 6) và xoay tròn một vòng. | 1 | 10 |

## Đo trong trận (15/12/2026)

- **Kính soi**: dùng qua bảng V (V → mũi tên tới ô Kính soi → Space "chọn + dùng"), không cần nằm ở ô 1–6. BLUEE có
  1 cái (cụm góc), HLM36 không có. Tool: `train/nao/kinh_soi.py` (mẫu `train/mau/v_kinh_soi.png`), dùng 1 lần đầu
  trận khi yên. Hình đồ trong hộp lúc soi: xem `CO_CHE.md` (chưa có ảnh thì ghi "chưa đo").
- **Kim** (thường): trận Đấu trường chỉ **1 cây** (ô 4 x1 → x0 sau lần dùng; bấm lúc x0 không có tác dụng, game không
  báo). Thanh CÁ NHÂN dưới đáy: ô i = x 240+40(i−1)..+40, y 592–632 (cửa sổ 800); ô hết món thì số ô (góc trên-trái)
  mờ hẳn và biểu tượng xám. Tool đọc bằng `nhin_hud.thanh_vat_pham` (`train/nhan_dien/`) (mẫu `mau/vp_*.png`, chữ số `mau/so_*.png`).
- **Đồ rơi trên sàn** (Thuyền chiến 15): 3 món farm nhận bằng mẫu ảnh `train/mau/do_{nuoc,giay,bom}.png`:
  **bình thuốc xanh = Nước** (tầm), **giày trượt đỏ = Giày** (tốc độ), **bóng xanh có mắt = Bom** (thêm bóng) (theo người
  dùng: 3 món farm GIÀY / BOM / NƯỚC; tên từng hình là ĐOÁN, chưa đo hiệu ứng sau khi nhặt). Món khác thấy trên sàn: rùa
  xanh, nhím tím đầu lâu (bất lợi?), phi tiêu đỏ (Kim?), quạt xanh.

