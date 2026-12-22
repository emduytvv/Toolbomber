# SanBossHero 1.1.0 và BomberTool tu22

**Có dấu hiệu SanBossHero biết một số trạng thái trước khi chúng hiện thành hình trên bàn chơi.** Video cho thấy khá rõ cách hai acc phối hợp. Nguồn dữ liệu của tool vẫn là giả thuyết, nhất là với tọa độ nhân vật và bóng.

## Ba khung hình khi boss rơi vàng

Nguồn là video `auto fam hero 1 tiếng 6 triệu vàng.mp4`, 60 khung/giây. Mỗi cột ghép bàn chơi bên phải với phần nhật ký ở **cùng khung hình**. Đếm từ khung 0, đọc từ trái sang phải.

![Ba khung hình ở 27,350 giây, 27,500 giây và 27,617 giây](20261218_hero_vang.jpg)

| Khung | Giây | Nhật ký và hình trong game |
|---|---:|---|
| 1641 | 27,350 | Tool báo 75 túi/đồng vàng, trong đó có 5 túi to. Game đã báo thưởng trong kênh hệ thống, trên bàn vẫn còn tia nước. |
| 1650 | 27,500 | Log liệt kê loại 31–35 và cập nhật còn 55 túi/đồng. Chưa thấy vàng rải trên bàn bên phải. |
| 1657 | 27,617 | Túi và đồng vàng đồng loạt hiện ra trên bàn bên phải, sau dòng báo đầu 16 khung, khoảng 267 ms. |

Chênh lệch này khiến giả thuyết tool chỉ đếm từng hình vàng trên cửa sổ đang thấy kém thuyết phục. Tuy vậy, log có thể dùng dữ liệu từ cửa sổ khác, quy tắc tính sẵn hoặc nguồn trạng thái trực tiếp. Hai cửa sổ có thể hiển thị lệch nhau. Mã `Forest00`, `p1160`, các mã đồ và ô “Chờ nhận diện” đều không đủ để xác định tool đọc bộ nhớ, gói tin hay ảnh. Số 75 và 55 là số tool báo, chưa kiểm chứng được số thực trên bàn.

## Cách hai acc chia việc

| Giây trong clip | Tín hiệu và quyết định ghi trong log |
|---|---|
| 1,65–3,18 | Bỏ trận 43, tạo phòng mới, chọn Rừng 1. Trận 44 gặp Chiến binh truyền thuyết ở Võ sĩ huyền thoại 1. Phòng FFA có 2 acc, số máy thêm vào bằng 0. |
| 5,87–5,95 | Acc phụ dùng Nhân sâm, tầm nổ ghi từ 2 lên 7. Acc chính giữ an toàn. |
| 9,73–10,04 | Tool báo boss dùng Kim lần đầu, cả hai acc bị kẹt và gọi khiên. Acc phụ còn có dòng dùng Kim Plus thoát nhốt. |
| 12,38–16,22 | Acc chính canh khiên đợt hai theo lần boss dùng Kim. Acc phụ báo cách boss 2 ô rồi 1 ô, gọi Khiên, bom, Đinh, Keo và Bẫy. Mốc 0,08 giây đi kèm Đinh là chữ trong log, chưa đo được thời gian phím thực. |
| 21,57–21,73 | Tầm nổ acc phụ về 2, acc phụ chuyển sang né. Acc chính bật Sâm và nhận vai tấn công. |
| 26,32–27,50 | Acc chính áp sát 1 ô, gọi Khiên, bom, Đinh, Keo và Kim. Tool báo hạ boss sau 24,5 giây, acc chính ưu tiên túi to, acc phụ đứng yên. |

Các dòng dùng đồ cho biết quyết định của tool. Chưa thể xác nhận game chấp nhận hết lệnh. Clip chỉ có một lần gặp boss, không đo được tỉ lệ thắng dài hạn hoặc vàng mỗi giờ.

## Số đo của tu22

Đối chiếu [log ngày 18/12](../../du_lieu/log/chay_20261218_bluee.txt) với `lenh.jsonl` và `quyet_dinh.txt` từng trận. Lấy 26 trận Xứ Kẹo 6 có dòng kết thúc, bỏ trận 27 dừng giữa chừng. Cả lô dùng một acc đấu bốn máy Cực khó. [Bộ nhận diện](../../nhan_dien/nhin_ban.py) lấy thông tin từ ảnh và [bộ tính nguy hiểm](../../nao/nguy_hiem.py) đã có dự đoán tia nước, nổ dây chuyền và đường rút.

| Phép đo trên 23.379 khung trong trận | Trung vị | Phân vị 90 |
|---|---:|---:|
| Giữa hai lần chụp xong liên tiếp trong cùng trận | 95 ms | 144 ms |
| Chụp cửa sổ | 40 ms | 44 ms |
| Xử lý ảnh và quyết định sau khi chụp | 47 ms | 86 ms |
| Từ lúc bắt đầu chụp đến đầu bước gửi phím | 88 ms | 127 ms |

Các mốc lấy từ [vòng điều khiển](../../dieu_khien/tran.py) theo thứ tự `tc1[i] − tc1[i−1]`, `tc1 − tc0`, `tb − tc1`, `tg0 − tc0`. Chưa tính độ trễ game nhận phím.

[Khiên chủ động](../../nao/nao.py) đang tắt khi tập né. Có 269 lần ghi “lẽ ra khiên”, trong đó 115 lần thời gian tới vụ nổ theo dự báo còn tối đa 100 ms, kể cả các mốc vừa qua giờ dự báo. Đây là các lần cảnh báo, không phải số lần trúng hay số lần khiên chắc chắn cứu được.

## Thử nghiệm nên làm trước

Giữ nguyên chế độ tập né. Tách một chế độ săn boss dùng lại [cách phối hợp Khiên và Đinh của bot2000](../../../bot2000/bot2000.py). Chỉ cho acc đang có Sâm áp sát khi biết vị trí boss và còn phương án bảo vệ. Nếu mất dấu thì dừng tấn công, ưu tiên rút. Đổi vai khi có tín hiệu hết Sâm. Xác nhận khiên đã bật trước khi tính đường xuyên tia.

Để biết cải thiện đến từ đâu, so cùng boss, cùng trang bị và cùng bộ nhận diện, chỉ đổi cách chia vai và dùng đồ. Đo số lần thắng trên số lần gặp boss, thời gian hạ, số lần bị nhốt và vàng ròng mỗi giờ tính cả thời gian tìm phòng. Giữ điểm né sạch riêng cho bài tập bốn máy.
