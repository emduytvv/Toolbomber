# haolam05/Boom-Online có gì dùng được cho sân tập?

Đọc tĩnh [bản 1416764](https://github.com/haolam05/Boom-Online/tree/1416764ef1e99d5a1b5ff2a36ebb6cd271c9967a). Tác giả tự làm lại bằng Ruby/Gosu, cố mô phỏng luật cũ. Hai người dùng chung bàn phím, đấu nhau hoặc hợp tác qua 16 màn (`README.md:3–7,22–26`, `setup.rb:51–58`). Không có căn cứ coi đây là mã gốc hay luật đã đo. Các tệp Ruby dưới đây nằm trong `lib/`.
**Giấy phép** — Không thấy LICENSE, COPYING hay tuyên bố cấp phép chung cho mã và ảnh trong bản tải.

## So với Sặc Nước Online

Đối chiếu [CO_CHE.md](../../../CO_CHE.md) và [THIET_KE.md](../../gia_lap/THIET_KE.md) dòng 45, 56–58, 67–71, 80–83.

| Cơ chế | Bản Ruby và điểm khác biệt |
|---|---|
| Bàn | 1.000 × 1.000 px trừ 2 hàng thông tin, ô 50 px → **20 × 18**. Solo sinh ngẫu nhiên. Màn 15 là màn boss, khác Thuyền chiến 15 **15 × 13** (`setup.rb:7–13,25–32,41–42`, `map.rb:190–192`, `pirate_boss_map_level_15.rb:6–25`). |
| Giờ nổ | **3 s từ lúc đặt**. Gần mốc thật ước tính 3 s, nhưng trung vị **2,82 s** tính từ lúc thấy bóng nên không thể kết luận lệch 0,18 s (`boom.rb:5,23–32,47–49`). |
| Tia | Xét trúng mỗi lần vẽ trong **1 s**. Đúng hiện tượng bước vào muộn vẫn trúng, kéo dài hơn gấp đôi **0,48 s** quan sát được (`boom.rb:6,36–49,68–82,158–165`). |
| Tốc đầu | `speed = 2` nhưng vòng lặp dùng `dist <= speed`, nên đường trống đi **3 px/lượt**, tức **3,6 ô/s nếu 60 lượt/s**, chậm hơn ~5 ô/s (`setup.rb:69–70`, `player.rb:160–180`, `game.rb:229–238`). |
| Trượt và rẽ | Thả phím ngừng bước, không thấy quán tính. Đổi hướng hoặc đặt bóng thì làm tròn cả hai trục về ô gần nhất, đúng nửa ô chọn trái/trên. Bóng chặn đường như vật cản (`game.rb:97–105,138–141,230–238`, `player.rb:104–111,184–198`, `map.rb:43–61`). |
| Hitbox | Nếu ảnh người và bóng đều 50 × 50 px, tia phải chứa điểm chân y+42 và một trong hai đoạn ngang x+8…33 hoặc x+25…50, tính cả mép. Vắt đôi trái/phải thì tia bên phải có thể trúng, bên trái hụt. Chưa xác nhận quy tắc lệch này ở game thật (`player.rb:9,115–117,251–270,283–292`, `boom.rb:52–60,164`). |
| Bọt | Nhốt **3 s** so với ước lượng thật ~1,7 s. Đi 1 px/lượt, cấm đặt bóng. Địch chạm hạ trước khi xét đồng đội cứu hoặc tự dùng Life (`player.rb:6–9,56–98,160–161,201–204,294–310`). |

**Tầm và dây chuyền.** Khởi đầu 1 bóng, tầm 1 ô mỗi hướng. Nhặt thêm bóng, tốc hoặc tầm thì chỉ số tương ứng tăng 1. Tia đọc tầm hiện tại của chủ mỗi lần vẽ, kể cả bóng đã đặt (`setup.rb:60–70`, `game.rb:248–252`, `boom.rb:81–99`).
Tường cứng chặn trước ô, đá mềm đầu tiên nhận tia rồi chặn, hết tia mới gỡ. Tia xuyên bóng và bật cờ nổ cho bóng chạm. Bóng được vẽ sau có thể nổ cùng khung, bóng đã vẽ phải chờ lượt sau (`map.rb:22,119–120`, `boom.rb:29–32,47–49,113–118,148–181`, `game.rb:310–321`).

**Đồ dưới mỗi đá mềm.** Bốc sẵn khi tạo bàn, 35% rỗng. Thêm bóng, tốc, tầm, radar đồ, radar bóng và phi tiêu mỗi loại 10%. Life 1%, khiên 2%, lò xo 2%. Đây là tỷ lệ riêng của bản Ruby (`map.rb:12–20,216,250–269,276–288`).

## Máy có biết né và đặt bóng không?

- Lính và boss đuổi người gần cùng hàng/cột, gặp vật cản thì chọn ngẫu nhiên một hướng vuông góc. Có kiểm tra bước đi đè bóng, chưa thấy dự báo tia, giờ nổ hay tìm đường thoát trước khi đặt (`map.rb:134–137,291–312`, `pirate_boss_map_level_4.rb:16–42`, `pirate.rb:41–52`).
- Boss màn 15 thử ra đòn cách nhau 10 s, tầm 3. Rải ngẫu nhiên, nhắm người, vây vuông, phủ biên mỗi kiểu 10%, phủ mọi ô trống 1%, bỏ lượt 59%. Boss đặt từ xa nên các mẫu này hợp làm bài tập né (`pirate_boss_map_level_15.rb:25–31,42–43`, `pirate_boss_map_level_9.rb:27–31`, `pirate_boss.rb:58–69,99–111,150–212`).

**Kết luận —** So với [nghlong](repo_boom_online_nghlong.md), bản này có thêm bọt và mẫu tấn công để thử né, nhưng không cung cấp luật thật hay thuật toán bot tự né và đặt bóng an toàn.
