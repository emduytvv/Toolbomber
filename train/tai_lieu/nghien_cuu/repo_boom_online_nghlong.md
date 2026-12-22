# Boom Battle có cho ta luật thật để làm sân tập không?

**Không.** Bản Java này hữu ích để tham khảo cách tách vòng lặp, bản đồ và sự kiện trong trận. Nếu lấy nguyên luật để tập né, bot sẽ học rằng có thể đi xuyên bóng, bước vào làn nước quá sớm và không cần tính đường chạy của máy. **Không dùng repo để điền bất kỳ thông số còn thiếu nào ở [THIET_KE.md §2](../../gia_lap/THIET_KE.md).**

Đối chiếu ngày 15/12/2026 với Sặc Nước Online 2.9.6, Đấu trường, Thuyền chiến 15, hai người và bốn máy Siêu khó. Phân tích tĩnh bản [boom-online tại commit `8520ae1`](https://github.com/nghlong3004/boom-online/tree/8520ae1e25313d58d16e2215a179871a453e7e1f). Đã đọc mã, tài liệu và dữ liệu bản đồ. Với JAR, chỉ đọc mục lục, cấu hình và văn bản giấy phép. Không biên dịch, cài đặt hay chạy game hoặc JAR. Các số quy đổi dưới đây giả sử vòng lặp đạt nhịp cấu hình.

| Đại lượng | Boom Battle theo mã | Sặc Nước theo dự án | Đánh giá |
|---|---:|---:|---|
| Bàn gồm cả biên | 21 × 13, ô 48 px | 15 × 13, ô 40 px ở ảnh chuẩn | Khác cả bố cục lẫn vùng đi được |
| Bóng thường tự nổ | 300 nhịp = **1,50 s** | **2,82 s** trung vị từ lúc thấy | Sớm hơn mốc quan sát 1,32 s |
| Tia | 60 nhịp danh nghĩa = **0,30 s** | **0,48 s** trung vị còn hiện | Ngắn hơn 0,18 s. Cả hai đều có thể gây trúng khi bước vào muộn |
| Đi thẳng ban đầu | **2,50 ô/s**, 0,40 s/ô | **5,0 ô/s**, 0,20 s/ô | Chậm hơn 50% |
| Số bóng / tầm đầu trận | 1 / 1 ô mỗi phía | Cấu hình 2 / Sức 2, từng thấy tia 1 và 2 ô | Khác cấu hình, một số tia ngắn trùng |
| Sau khi trúng | 1 mạng, gục ngay | Có nhốt, Kim, khiên, pet, thú | Thiếu cả giai đoạn cứu |
| Máy | 3 vị trí ghi Bot khi chơi ngoại tuyến, không thấy mã ra quyết định | 4 máy Siêu khó hoạt động | Không có AI tương ứng để tham khảo |

**Cách tra dòng.** `C/` là `client/src/main/java/vn/nghlong3004/boom/online/client/`, `S/` là `server/src/main/java/vn/nghlong3004/boom/online/server/`, `R/` là `client/src/main/resources/`. Các đường khác tính từ gốc repo. Các mã A1–H3 trỏ vào [thiết kế sân tập](../../gia_lap/THIET_KE.md). Số đo ưu tiên bản cập nhật trong thiết kế và [CO_CHE.md](../../../CO_CHE.md), đặc biệt mục luật trúng tia. Hai bản [cơ chế](boom_online_co_che.md) và [chiến thuật](boom_online_chien_thuat.md) cung cấp giả thuyết để đối chiếu, không dùng làm số đo 2.9.6.

## 1. Nguồn gốc và độ tin

- **Bản làm lại cá nhân, độ tin cao.** `README.adoc:1-3,24-30,118-123` gọi dự án là Boom Battle v2.0, tháng 01/2026, ghi rõ mô phỏng Boom Online 2D để thực hành OOP, SOLID, mẫu thiết kế và WebSocket. `server/src/main/resources/templates/otp-password-vi.html:39` cũng dùng tên Boom Online Remake. Client Java Swing, Java 21 và server Spring Boot 4.0.0 khớp `client/pom.xml:7-18`, `server/pom.xml:5-15,29-30`.
- **Không có bằng chứng đây là mã Nexon/VNG rò rỉ hoặc dịch ngược.** Không thấy tài liệu đo, trích dẫn mã gốc, quy trình khôi phục mã, bảng đối chiếu phiên bản hay dữ liệu thực nghiệm đi kèm các hằng số. Nên xếp chúng vào nhóm *tham số riêng của bản làm lại*. Chưa đủ căn cứ nói tác giả là sinh viên, tự nghĩ ra từng số hay chưa từng đo riêng. Bản tải chỉ có lịch sử nông tại commit trên.
- **Tài liệu mô tả cả phần dự kiến.** `README.adoc:267-277,307-310,332-336,347-356` nói tới `AgentManager`, sinh đồ khi bắt đầu và nhịp trong `GameConstant`. `server/docs/low-level-design.adoc:26-44` ghi cấu trúc dự kiến. Đường chạy thực tế dùng ba bộ quản lý người, bóng và đồ trong `C/core/state/PlayingState.java:111-131,142-168`. Phải kiểm nơi gọi trước khi dùng một hằng số hay tên lớp làm bằng chứng.

## 2. Nhịp trận, bóng và tia

**Đơn vị quyết định kết quả.** `docs/high_level_design.adoc:61-70` nêu mục tiêu FPS > 60 và UPS > 200. Cấu hình thực là **60 lần vẽ và 200 lần cập nhật logic mỗi giây** tại `R/application.properties:2-7`, đọc ở `C/configuration/ApplicationConfiguration.java:37-54`. `C/core/GameLoop.java:12-25,35-69` chia thời gian riêng cho hai việc. Mỗi bước logic là 5 ms. Khi phải chạy bù đến 5 bước, vòng lặp bỏ phần tích lũy còn lại. Vì vậy số giây thực có thể dài hơn khi máy chậm.

Mỗi lượt cập nhật đi qua `C/core/GamePanel.java:34-36` và `C/core/GameContext.java:50-55`. Trong trận, `C/core/state/PlayingState.java:96-132` xử lý đồng hồ → người đi → bóng và tia → xét trúng → cập nhật và nhặt đồ → xét chết và kết thúc. **Đi vào một ô có cả tia và đồ có thể chết trước khi nhặt.**

| Luật | Mã và phép tính | Đối chiếu |
|---|---|---|
| B1 · Giờ nổ | `C/model/bomb/Bomb.java:16-17,27-46` đặt `60 × 5 = 300`, trừ 1 mỗi lần cập nhật bóng ở `C/core/manager/BombManager.java:86-103`. Đủ 300 lần thì nổ, tương đương 1,50 s. | **Khác.** `THIET_KE.md:45` lọc vệt ≥1 s, trung vị 2,82 s, P90 2,95 s, P99 3,38 s. `CO_CHE.md:5-10` có mẫu cũ 2,75 s và ước lượng khoảng 3 s từ đặt. Khoảng từ khi thấy đến khi thấy nước không đo trực tiếp từ phím Space. |
| C1–C2 · Tia còn gây trúng | `C/model/bomb/Explosion.java:19,29-46,74-92` đếm 60, còn ≤30 chuyển sang mờ, 0 thì xong. `C/core/manager/BombManager.java:86-90,164-179,199-201` giảm ngay lượt sinh và gỡ trước xét trúng. Vì thế có **59 lần xét**, từ 59 đến 1, kể cả 30 lần mờ. Gỡ sau 59 khoảng 5 ms tính từ lượt sinh, tức 0,295 s. | **Khớp cách xét lại, khác thời lượng.** `THIET_KE.md:56-57`, `CO_CHE.md:55-69,100-122` ghi 0,48 s, P90 0,64 s và 4/6 ca bước vào tia có dấu trúng. Luật tập coi nước còn hiện là nguy hiểm. Chưa đo riêng mảnh tan cuối cùng. |
| H1 · Hết giờ | `C/session/GameSession.java:20,68-72,87-115` dùng đồng hồ thực 180 s. `S/service/impl/GameServiceImpl.java:42-50,142-165` hẹn 3 phút, xét người sống cuối, hết giờ chỉ có người thắng nếu còn đúng 1. Ngoại tuyến xem `C/core/state/PlayingState.java:225-279`. | **Khớp xấp xỉ giới hạn** với HUD 02:59, trận ghi dài 120–171 s (`THIET_KE.md:112`). Chưa suy được luật kết thúc theo đội. H3 đo nhịp đọc ảnh 0,08 s, không dùng làm bước vật lý. |

**Hệ quả cho bot né.** Giả sử đã biết chính xác lúc tia bắt đầu. Ở mốc +0,35 s, Java đã gỡ tia đơn. Trên sân thật, mốc này vẫn sớm hơn trung vị tan 0,13 s. Với tốc độ 5 ô/s, người chơi có thể đi sâu thêm 0,65 ô trong khoảng chênh đó. Không dùng mốc Java để mở lại đường.

**Server không cung cấp một đồng hồ nổ chuẩn khác.** `S/service/impl/GameServiceImpl.java:100-139,217-221` chuyển tiếp vị trí và lệnh đặt, nhận báo trúng. `C/model/game/PlaceBombData.java:9` chỉ chứa cột, hàng, sức. Dù gói ngoài có dấu thời gian, `C/core/state/PlayingState.java:373-387` và `C/core/manager/BombManager.java:76-84` dựng bóng mới ở máy nhận với đủ 300 nhịp. Hai máy có thể thấy nổ lệch nhau.

**Không thể sửa bằng một hệ số thời gian.** Muốn 300 nhịp thành 2,82 s cần khoảng 106,4 cập nhật/s. Muốn 60 nhịp thành 0,48 s cần 125. Muốn bước 0,6 px đạt 5 ô/s trên ô 48 px cần 400. Ngay ở cấu hình gốc, trước khi bóng tự nổ, nhân vật chỉ đi thẳng được khoảng **3,75 ô**. Tích hai trung vị quan sát của dự án cho khoảng **14,1 ô** trên đường trống. Đây là so sánh quy mô quãng đường, chưa trừ phản hồi, vật cản hay nổ nối.

## 3. Bàn, di chuyển và vị trí trúng

### A1–A7 · Năm tên bản đồ dùng chung một bố cục

- `C/constant/GameConstant.java:14-20`, `C/constant/PlayingConstant.java:13-25` quy định 32 × 1,5 = **48 px/ô**, toàn khung 25 × 13 = 1200 × 624 px. Trừ 4 cột HUD còn **21 × 13** = 1008 × 624 px. Vành ngoài toàn đá, phần trong còn 19 × 11 trước khi trừ cản.
- `C/model/map/MapType.java:12-22`, `C/loader/MapLoader.java:21-28` chọn tệp theo tên. Đối chiếu trực tiếp `R/map_data/{desert,land,town,underwater,xmas}_mode.txt:1-13` cho **5 tệp giống nhau**. Đếm mỗi bàn được 109 đá, 15 sàn, 133 gạch, 16 hộp quà, tổng 273. `C/model/map/TileType.java:12-17` và `S/model/TileType.java:14-19` lần lượt gán **0, 1, 2, 3**. Dễ đọc nhầm vì `C/constant/MapConstant.java:10-14` ghi sàn 0. Luồng đi và phá khối dùng `TileType` ở `C/model/map/GameMap.java:21-49`.
- `C/core/manager/BomberManager.java:32-37,63-84,97-102` cho bốn vị trí cố định theo thứ tự danh sách, (1,1), (19,1), (1,11), (19,11). **Khác hẳn** `CO_CHE.md:3` và `THIET_KE.md:33-39,116-144`. Thuyền chiến 15 có 195 ô, bản dựng từ ảnh ước 138 khối, 8 điểm xuất phát, 4 trụ và 3 ô thân tàu. (1,1) và (1,11) lại là trụ. Hàng 0 đi được ở sân thật. Không ánh xạ gạch và hộp quà sang khối vàng và thùng X, cũng không suy được đẩy thùng hay thân tàu chắn tia.

### D1–D8, B3–B4 · Đi, dừng, đặt bóng

| Thành phần | Boom Battle | Sặc Nước |
|---|---|---|
| Bước đi | `C/model/bomber/Bomber.java:19-23,32-56`, `C/core/manager/BomberManager.java:104-129` đi một bước 0,6 px mỗi lượt hợp lệ. 0,6 × 200 / 48 = 2,5 ô/s. | **Khác.** D1 ở `THIET_KE.md:67` dùng 1.167 và 919 mẫu, cùng trung vị 5,0 ô/s. Mốc 6,5 ô/s trong `CO_CHE.md:12` đến từ đoạn ngắn. |
| Rẽ và nhả phím | `C/input/InputHandler.java:25-33,44-55` ưu tiên lên → xuống → trái → phải khi giữ nhiều phím. Hết hướng thì đứng. Không có bước tự nắn trục, quán tính hay đẩy. Cứ 3 lượt (15 ms) kiểm tra một lần, chỉ gửi khi vị trí hoặc hướng đổi (`C/core/manager/BomberManager.java:39,131-155`). | **Chưa đối chiếu được cơ chế.** D4–D6 ghi lệch tâm đích trung vị 0,35 ô, từ khung nhả tới đứng 0,08 s, từng trượt 0,8 ô khi rẽ. Lẫn trễ công cụ. 0,1 s là giả định phản hồi. Nhịp gửi mạng Java không đo trễ phím. |
| Bóng cản lối | `C/collision/CollisionDetector.java:25-52` chỉ hỏi sàn. `C/core/manager/BombManager.java:51-84,195-197` kiểm bóng trùng ô khi đặt. Bóng nằm trong danh sách riêng, không đổi sàn. Ai cũng có thể đi qua và quay lại, người khác cũng không cản. | **Khác giả định né.** B3 còn thiếu đo về chủ bóng, thời điểm rời và quyền quay lại. Không dùng đường thoát đi xuyên bóng của bản Java. |
| Ô đặt và nhặt | Space gọi đặt khi còn sống (`C/core/state/PlayingState.java:574-581,602-609`). Đặt, nhặt và xét tia đều lấy cùng một ô tâm (`C/model/bomber/Bomber.java:99-113`, `C/core/manager/ItemManager.java:142-170`). | **Chưa xác nhận.** B4 ghi 4/9 lần đặt khi chạy lệch 1 ô. D7 đo chân lúc xuất phát ở phần lẻ x = 0,52–0,55, y = 0,40–0,53. Sai số quan sát và chuyển động giữa ảnh có thể đổi ô. |

### E1 · Ba hình khác nhau ở cùng một nhân vật

1. **Hình vẽ.** `C/constant/BomberConstant.java:12-13`, `C/renderer/BomberRenderer.java:21-24,46-76` vẽ người thường 52 × 63 px, căn đáy. Tia cũng vẽ tràn ô với hệ số 1,2 và mờ dần (`C/renderer/ExplosionRenderer.java:21,41-60`). Mũ hoặc hình nước lấn sang ô kế không quyết định trúng.
2. **Va tường.** Với (x,y) là góc trên trái của ô nhân vật 48 px, `C/collision/CollisionDetector.java:16-17,25-52` lấy 60% cạnh = 28,8 px, căn giữa ngang, sát đáy dọc rồi lùi 4 px mỗi mép. Bốn góc có hoành độ x + 13,6 hoặc x + 34,4 px và tung độ y + 23,2 hoặc y + 44,0 px. Hộp hiệu dụng **20,8 × 20,8 px**, nửa cạnh 0,217 ô, tâm thấp hơn tâm ô 0,2 ô. Nếu một góc ở vị trí kế bị chặn thì bỏ cả bước.
3. **Trúng tia.** `C/core/state/PlayingState.java:501-520` chỉ kiểm **một điểm** (x + 24, y + 24), chia từng trục cho 48 rồi lấy phần nguyên trên bàn. Không gọi hộp va tường. Tâm đúng ranh thuộc ô bên phải hoặc phía dưới, bất kể đi từ đâu tới. Không kiểm phần trăm thân, hướng trước đó hay đoạn đã quét. Không lọc chủ bóng hoặc đội. Trúng bóng mình và người khác phù hợp nguy cơ B6, nhưng mã không mô hình hóa đội.

**Thử suy trên các ca đã ghi, chưa phải phát lại.** Nếu tạm đồng nhất điểm chân đo được với tâm Java, đứng x = 13,05 khi tia cột 12 thì thoát, đứng y = 7,05 khi tia hàng 7 thì trúng. Cả hai phù hợp nhóm A ở `CO_CHE.md:78-89`. Nhưng khi y = 8,82 trước tia hàng 9, mã vẫn cho an toàn tại điểm ấy. Có 5 ca đi xuống trúng dù điểm cuối đo được còn cách ranh 0,15–0,22 ô. Khoảng ảnh trung vị 0,20 s đủ bỏ sót gần một ô di chuyển (`CO_CHE.md:111-122`).

Vì vậy quy tắc tâm giải thích được một số ảnh, chưa phân biệt được nó với sai lệch mốc chân hay hướng tiếp cận. Nhóm A có 1 trúng, 1 thoát, 2 chưa chắc. Nhóm B có 4 trúng, 1 không thấy trúng, 1 chưa chắc. Nhóm C gần tâm ô kề có 0/8 trúng. **Đúng 50/50 vẫn thiếu mẫu.** Không suy nửa thân ±0,3 ô từ hằng số 0,6 của Java. ±0,3 là biên phòng ngừa của dự án (`CO_CHE.md:51-76,124-137`).

## 4. Đường tia và dây chuyền phụ thuộc thứ tự

- **B2, C3–C4.** `C/core/manager/BombManager.java:51-73,92-113` đếm bóng đang nằm theo chủ, lấy sức **lúc đặt**. `C/model/bomb/Bomb.java:19-33` giữ sức bất biến. Nhặt Nước sau khi đặt không kéo dài quả cũ trong repo. Đây vẫn là câu hỏi mở của [TU_DUY_CHOI.md](../TU_DUY_CHOI.md) dòng 134. Sức 1–8 là số ô tối đa **mỗi hướng**. Dải nước máy dài 5 → 8 → 9 → 12 → 14 ô trong `CO_CHE.md:31-33` có thể gộp nhiều tâm, không thể dùng để xác nhận hay bác trần một nhánh.
- **C5.** `C/model/bomb/Explosion.java:40-55`, `C/model/bomber/Direction.java:14-18`, `C/core/manager/BombManager.java:125-148` dựng ngay tâm và bốn nhánh. Gặp biên hoặc đá ở bước i thì chỉ tới i−1. Gặp gạch hoặc hộp quà thì **tính cả ô i**, đổi nó thành sàn ngay và dừng. Khớp nguyên tắc phá khối đầu. Người, đồ và bóng khác không cắt nhánh. Tia A có thể đi tiếp qua B theo sức A. Chưa có đủ số đo cho từng loại vật cản của sân thật.
- **B5.** `C/core/manager/BombManager.java:92-114,156-162` chỉ đánh dấu bóng trúng là `EXPLODING` lúc **tạo** tia. B đứng sau A trong danh sách thì nổ cùng lượt. Nếu đã duyệt B thì B chờ lượt sau, danh nghĩa **+5 ms**. Nhiều mắt xích ngược thứ tự có thể cộng dồn. Bóng mới đặt vào nước cũ cũng không được hàm này quét lại mỗi lượt. Sặc Nước có nối, độ trễ và việc tia A đi qua B còn phải đo. Không gán 5 ms cho game thật.
- **C6.** Hai bóng cùng đến hạn ở hai phía một thùng. Bóng duyệt trước phá rồi dừng. Bóng duyệt sau thấy sàn và có thể đi xuyên vị trí thùng ngay trong lượt đó. Đổi thứ tự có thể đổi bên bị quét. Đây là hệ quả sửa bàn khi đang duyệt, không chứng minh được luật đồng thời của 2.9.6 (`THIET_KE.md:49-61`).

## 5. Đồ rơi và chỉ số

**F1–F3 · Hai lần rút ngẫu nhiên.** Lần đầu quyết định có đồ hay không, lần sau chọn loại. Hai phía cùng ghi tỷ trọng Bom 40%, Nước 35%, Giày 25% **với điều kiện đã rơi đồ**. Nhân với xác suất ra đồ cho kết quả danh nghĩa trên mỗi lần xử lý phá khối.

| Loại khối Java | Có món | Không có | Bom | Nước | Giày |
|---|---:|---:|---:|---:|---:|
| Gạch `BRICK` | 40% | 60% | 16% | 14% | 10% |
| Hộp `GIFT_BOX` | 100% | 0% | 40% | 35% | 25% |

- Ngoại tuyến xem `C/model/item/ItemSpawner.java:14-56`, `C/model/item/ItemType.java:12-18`. Trực tuyến xem `S/util/ItemSpawner.java:20-60`, `S/model/ItemType.java:14-20`. Với 133 gạch và 16 hộp, nếu phá hết và mỗi khối chỉ được xét một lần, kỳ vọng **69,2 món** trước khi bị lấy hoặc phá. Không dùng tỷ lệ này cho 138 khối Thuyền chiến 15.
- Mã chọn món **khi khối vỡ** ở `C/core/state/PlayingState.java:153-177`. Trực tuyến, `S/service/impl/GameServiceImpl.java:66-79` bốc theo từng báo cáo phá khối. Không thấy bước loại báo cáo trùng ô tại đây. `C/core/manager/ItemManager.java:66-82` bỏ món gửi đến nếu ô đã có món hoạt động. Nếu hai máy cùng báo một viên gạch, hai lần rút độc lập cho xác suất có ít nhất một lần thành công là **64%**. Đây là tình huống suy từ mã, chưa quan sát khi chạy.
- **Khác bằng chứng F3.** `THIET_KE.md:92-96` ghi Kính soi thấy món trước khi phá và món rơi đúng vị trí. Điều này ủng hộ món được xác định trước khi vỡ, chưa xác định thời điểm cụ thể. F1–F2 vẫn thiếu tỷ lệ từng loại khối và cả nhóm đồ khác. Kính soi thật có bán kính 2 ô, 12 s. Radar hiện vùng tia 30 s, tối đa 6 lần (`ITEMS.md:68-69`). Không có hai cơ chế ấy trong bộ hiệu ứng Java.

**F4 · Thời điểm tia phá đồ khác lúc xét người.** `C/core/manager/BombManager.java:105-123` báo từng ô đúng lúc tạo tia. `C/core/manager/ItemManager.java:118-134,218-228` và `C/model/item/Item.java:16,32-47,61-73` bảo vệ đồ mới 60 lượt, khoảng 0,30 s, khỏi bị phá nhưng vẫn cho nhặt. Nhờ vậy món vừa ra không bị chính tia phá khối xóa. Tia mới có thể xóa đồ cũ mà vẫn đi tiếp. Khớp việc đồ thật có thể mất khi trúng tia, chưa có số đo bảo vệ. Trực tuyến chờ phản hồi mới áp hiệu ứng cho người nhặt (`C/core/manager/ItemManager.java:142-185`, `C/core/state/PlayingState.java:435-465`).

**B2, C3, D2–D3, D8, F5 · Ba hiệu ứng duy nhất** được đăng ký tại `C/model/item/ItemEffectRegistry.java:14-26`. `C/model/bomber/BomberType.java:12-21` có bốn kiểu hình. `C/core/manager/BomberManager.java:69-84` dùng chỉ số hình cho bộ vẽ, không khởi tạo bảng sức riêng. So với [CHARACTERS.md:20-30](../../../CHARACTERS.md), [ITEMS.md:95-98](../../../ITEMS.md) và `TU_DUY_CHOI.md:44-51` như sau.

| Món và dòng mã trong `C/model/item/` | Java | Sặc Nước 2.9.6 |
|---|---|---|
| Bom · `BombUpEffect.java:13-21` | 1 → 8, +1 suất | Siêu Lucy 2 → 9. Khác cả hai đầu. +1 mỗi món còn cần đo. |
| Nước · `FireUpEffect.java:13-21` | 1 → 8, +1 ô mỗi phía | Sức 2 → 8. Trùng số trần, chưa biết quy đổi mọi nấc. Tia đầu 2 ô ở một người và 1 ô ở người kia cần kiểm biến thể nhân vật. |
| Giày · `SpeedUpEffect.java:13-21` | 0,60 → 1,80 px/lượt, +0,15. Tương ứng 2,5 → 7,5 ô/s, +0,625 ô/s | Thanh Tốc 6 → 10, chưa có đường quy đổi từng Giày. Sau 4 Giày Java mới đạt 5 ô/s. Không suy hiệu ứng từ tốc có S khoảng 6,3 ô/s hay đĩa bay 1,76 ô/s. |

## 6. Nhốt, cứu và máy

**E2–E7 · Trúng là mất mạng ngay.** `C/model/bomber/BomberState.java:9-14`, `C/model/bomber/Bomber.java:19-23,63-90` và `S/model/PlayerGameState.java:15-16,26-31` đặt 1 mạng, trừ 1 là chết. Không có trạng thái bọt chờ cứu. Nhánh `DYING` và miễn trúng 120 lượt chỉ đến được nếu sau khi trừ vẫn còn mạng. Còn có hai lần giảm bộ đếm cho người cục bộ còn sống mỗi lượt (`C/core/manager/BomberManager.java:104-116,157-166`). Không lấy 120 chia 200 để suy thời gian nhốt hay khiên. Bốn hình chết đổi sau mỗi 15 lượt chỉ phục vụ hiển thị (`C/animator/BomberAnimator.java:17-20,42-49,67-75,96-98`).

Trên sân thật, mốc bọt **~1,7 s** còn là ước lượng. Kim thường 1 cây/trận, khiên tự động 3 s, bọt ngắn 0,1–0,3 s trước dấu pet cứu là các cơ chế khác nhau. Chạm bọt để cứu hoặc hạ còn cần kiểm (`THIET_KE.md:80-86`, `ITEMS.md:22-27,92-94`). Java không cho số thay thế. Nếu chấm theo sống/chết của bản này sẽ bỏ mất các lần được cứu mà [tư duy chơi](../TU_DUY_CHOI.md) tính là lỗi né.

**G1–G5 · Có chỗ dành cho máy, thiếu thuật toán chơi.** Đường từ phòng chờ vào trận cho thấy vì sao mô tả AI trong README dễ gây hiểu lầm.

1. `README.adoc:200-201,291-292,335` nhắc AI và AgentManager. `docs/low_level_design.adoc:48-51` đề xuất đi ngẫu nhiên, đuổi hoặc đứng yên.
2. `C/service/impl/InMemoryRoomServiceImpl.java:28-61,145-156` tạo 4 chỗ, 1 chủ và 3 Bot cùng ID −1, cùng chỉ số chỗ 1, chọn hình ngẫu nhiên. Online cũng tối đa 4 người, các chỗ trống không phải bot (`S/service/impl/RoomServiceImpl.java:68-104,390-398`).
3. `C/session/PlayingSession.java:52-78` chuyển người vào trận nhưng bỏ cờ bot. `C/model/playing/PlayerInfo.java:9-20` không có cờ này. `C/core/manager/BomberManager.java:104-129,157-166,212-220` chỉ điều khiển người cục bộ và nhận tọa độ người khác qua mạng. Cập nhật chung chỉ giảm bộ đếm và cập nhật hình. Đặt bóng từ phím và nhặt đồ cũng chỉ áp cho người cục bộ.

Suy từ mã, ba máy ngoại tuyến đứng ở điểm xuất phát và có thể bị trúng. Không thấy tìm đường, né, farm, đặt bóng hay điều chỉnh cấp. **Không có hành vi Siêu khó để trích.** Mốc 32 / 25 / 22 / 10 vệt mỗi 30 s ở G1 là toàn bàn có lẫn bóng người, không phải nhịp một máy. [BOTS.md:9-26,39-46](../../../BOTS.md) có 6 cấp, Thường 1 đòn, Cực khó 4–6 đòn do tiêu đồ. Chưa có số tương ứng cho Siêu khó. Một mạng của Java không giải quyết được G3 hay G4.

## 7. Dùng gì cho sân tập và giới hạn giấy phép

**Nên giữ cách phân việc.** Tách cập nhật khỏi vẽ, tách lớp địa hình khỏi bóng và danh sách tia đang sống, tách phép thử bước đi khỏi phép xét trúng. Một ô có thể thuộc nhiều đợt tia. Khi đợt đầu hết, đợt sau vẫn còn. Nếu làm sân tập, dùng đồng hồ mô phỏng và nguồn ngẫu nhiên có thể phát lại như [THIET_KE.md §1](../../gia_lap/THIET_KE.md). Không mang theo thao tác bỏ lượt khi chậm, giờ thực của máy, sự phụ thuộc vào thứ tự duyệt bóng hay giao tiếp mạng.

**Ưu tiên kiểm ba tình huống có thể làm đổi quyết định né hoặc farm.**

| Tình huống cần phân biệt | Dữ liệu quyết định |
|---|---|
| Một người đứng sát ranh, đổi phía tia rồi đảo hướng đi tới. Sau đó thử bước vào khi tia đã hiện 0,1 / 0,2 / 0,3 s. | D-4 phân biệt luật một điểm với ảnh hưởng hướng và pha tan. Không mặc định hết nguy sau 0,30 s. |
| Hai bóng cùng chạm một thùng, hoặc A chạm B có tầm ngắn hơn và còn ô trống phía sau. | B5, C5–C6 cần giờ hai tâm và ô cuối mỗi nhánh. Đảo thứ tự danh sách trong bài kiểm để phát hiện kết quả phụ thuộc mã. |
| Đặt A trước khi nhặt Nước, đặt B sau khi nhặt, so hai nhánh trống không nối nhau. | C3, F5 kiểm thời điểm chốt sức. Với F1–F3, đếm riêng khối vàng và X, đối chiếu món đã soi, tách món bị xóa hoặc bị nhặt ngay khỏi thùng rỗng. |

Theo `THIET_KE.md:146-170`, tầng 1 yêu cầu đúng bố cục, lệch trung vị giờ nổ và thời gian tia dưới 0,05 s, tốc dưới 5%, khớp ≥16/18 ca trúng và toàn bộ ca chắc. Riêng bàn và tốc đã loại bản Java nguyên trạng. Chênh lệch thời gian danh nghĩa cũng lớn hơn ngưỡng. Chưa phát lại để chấm 18 ca, chưa có cơ sở dùng cho kiểm hồi quy hay chỉnh tham số theo điểm trận.

**Giấy phép.** Không tìm thấy tệp LICENSE, COPYING hay tuyên bố cấp quyền chung cho mã game trong bản tải. `server/pom.xml:17-19` có thẻ giấy phép rỗng. `client/pom.xml:136-145` là bộ lọc đóng gói. Các mục MIT và Apache ở `R/themes/themes.json:1-5,32-36` dành cho giao diện. Các văn bản trong `out/artifacts/boom_online_client_jar/boom-online-client.jar` như `META-INF/LICENSE:1-3` và `META-INF/thirdparty-LICENSE:1-4` không cho thấy quyền dùng toàn bộ mã game. Mẫu thư `server/src/main/resources/templates/otp-password-vi.html:39` còn ghi bảo lưu quyền.

Theo [GitHub về kho không có giấy phép](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository#choosing-the-right-license), quyền xem và fork kho công khai không tự cấp quyền sao chép, sửa rồi phân phối lại. [WIPO phân biệt ý tưởng và cách thể hiện](https://www.wipo.int/en/web/copyright/faq-copyright). Phương án ít rủi ro là ghi lại nhận xét kỹ thuật và tự viết độc lập từ đặc tả, số đo của dự án. Tránh chép hoặc dịch sát mã Java sang Python, lấy bản đồ, ảnh, âm thanh hay đóng gói JAR nếu chưa có quyền phù hợp. Ghi nguồn không thay thế việc xin phép. Quyền đối với tài nguyên bên thứ ba cần kiểm riêng, kể cả khi tác giả cho phép dùng phần mã của họ.
