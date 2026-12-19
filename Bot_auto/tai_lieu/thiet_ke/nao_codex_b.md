# Thiết kế não bot mới · Sặc Nước Online

## Tóm tắt 10 dòng

1. Một bộ đọc bộ nhớ duy nhất, cả não dùng chung dữ liệu, không nhìn ảnh.
2. Đề xuất chạy 50 nhịp/giây, mỗi nhịp cập nhật bàn, tính nguy hiểm và quyết định phím.
3. Nhớ riêng từng bóng từ lúc xuất hiện đến khi tia cuối cùng tan hết.
4. Tính trước cả dây chuyền, thùng sắp vỡ và khả năng tầm bóng tăng sau khi nhặt Nước.
5. Trước khi đi hoặc đặt bóng, phải tìm được đường thoát qua toàn bộ đợt nổ đã biết.
6. Giữ phím liên tục, rẽ theo điểm ảnh, đặt bóng ngay khi chạy ngang ô cần đặt.
7. Còn thùng thì farm liên tục, tận dụng hết suất bóng có ích và an toàn.
8. Nhặt đúng thứ tự người chơi chốt, tránh tuyệt đối món cấm và món chưa rõ.
9. Cửa sổ não vẽ trực tiếp dự định của bot, script tự phân tích từng lần dính dame.
10. Chỉ chuyển sang săn boss khi đạt **0 dame trong 10 trận liên tiếp** trên sân test.

---

## 1. Phạm vi và kiến trúc

**Sân duy nhất:** HLM36 · Siêu Thiên Sứ · Thuyền Chiến 15 · Đấu trường · 4 máy Cực khó.

Chỉ né, di chuyển, farm và nhặt đồ. Không chủ động đánh máy, không khiên tay, không giả lập.

Viết mới toàn bộ thuật toán. Giữ bộ đọc bộ nhớ của `Bot_auto/bo_nho/`, không lấy code não hoặc nhận diện của `train/`.

### 1.1. Bảy khối

```text
Bộ nhớ game (chỉ đọc)
          ↓
① Đọc và kiểm tra dữ liệu
          ↓
② Bàn hiện tại + trí nhớ từng bóng, từng máy
          ↓
③ Bản đồ nguy hiểm theo thời gian
          ↓
④ Chọn việc + tìm đường + kiểm đường thoát
          ↓
⑤ Điều khiển phím theo điểm ảnh
          │
          ├── ⑥ Ghi toàn bộ trận
          └── ⑦ Cửa sổ NÃO
```

Sau này săn boss chỉ cần bổ sung việc mới vào khối ④. Mọi quyết định vẫn phải qua kiểm tra an toàn chung.

### 1.2. Tiến trình và nhịp chạy

Các tần số dưới đây là **mục tiêu thiết kế**, chưa phải kết quả đo.

| Thành phần | Nhịp đề xuất | Nhiệm vụ |
|---|---:|---|
| Luồng đọc | 50 Hz | Đọc trọn trạng thái mỗi 20 ms |
| Luồng não | Theo mẫu mới | Tính nguy hiểm, đường đi, quyết định |
| Luồng phím | Theo hạn từng lệnh | Bấm, đổi hướng, đặt đúng lúc |
| Luồng ghi | Liên tục | Ghi theo hàng đợi, không làm chậm não |
| Tiến trình cửa sổ | 20 Hz | Vẽ trạng thái mới nhất |

- **Mỗi game chỉ có một tiến trình đọc và một khách socket.** Gộp đọc người, bàn, bóng, tia, đồ vào cùng lượt đọc.
- Cửa sổ và bộ ghi nhận bản sao dữ liệu. Không mở thêm kết nối tới game.
- Đọc riêng 5 người đã đo khoảng 4 ms. Đọc đủ mọi thứ ở 50 Hz có kịp không **chưa biết**.
- Ghi giờ máy trước và sau khi đọc, dùng đồng hồ đơn điệu để tính trễ. Ghi cả giờ trận để theo dõi bóng.
- Não luôn xử lý mẫu mới nhất. Nếu chậm, bỏ quyết định cũ, vẫn giữ dữ liệu cho bộ ghi.
- Không quét toàn bộ bộ nhớ khi bot đang chơi.

### 1.3. Kiểm tra trước khi chơi

- Ngoài trận dùng công cụ dựng phòng sẵn có theo luật chốt. Kiểm đúng nick, nhân vật, map và từng máy Cực khó. Lưu ý tên phòng có thể hiện **Leo hạng 9**.
- Trong trận nhận mình bằng ID, kiểm chỉ số đầu **2 Bóng / 2 Nước / 6 Tốc**, trần thường **9 / 8 / 10**. Phân biệt hiệu ứng Superman tạm thời.
- Lưới sống phải đủ 13 hàng × 15 cột, đọc hai lần giống nhau, chỉ chứa 0, 1, 2. Kiểm lại tiêu đề các vector sau khi đọc.
- Đồng hồ trận phải chạy. Ngoài trận bộ nhớ có thể giữ nguyên bàn cũ. Trận mới phải xoá toàn bộ trí nhớ trận trước.
- Mẫu lỗi thì đọc lại ngay. Dữ liệu quá cũ thì ngừng đặt, không mở đường mới bằng thông tin cũ, chỉ thực hiện phần rút còn được bảo đảm.
- Mất dữ liệu kéo dài thì báo lỗi, kết thúc điều khiển an toàn và đánh dấu trận thiếu dữ liệu.

---

## 2. Mô hình bàn và bản đồ nguy hiểm

### 2.1. Não biết gì?

| Đọc được | Phải tự tính hoặc dò thêm |
|---|---|
| Toạ độ chân x, y chính xác dạng số thực, hướng, tốc | Tốc thực tế tính bằng px/s, thân trúng tia |
| Sống, gục, nhốt, khiên và thời gian khiên | Số khiên còn, Kim còn, pet vừa cứu |
| Số bóng tối đa và tầm của mình | Số suất bóng đang dùng |
| Ô bóng, ID, đang bay, chủ còn đứng trên | Chủ bóng, giờ nổ, tầm máy |
| Từng ô tia, hướng, loại, giây còn | Giờ tia sẽ tới những ô tiếp theo |
| Sàn, tường, thùng, mã đồ rơi | Đồ giấu trong thùng, một số mã món |

Một ô 40 px. Ô `(cột, hàng)` tính từ 0. Giữ nguyên số thực x, y khi điều khiển, không làm tròn sớm.

Mỗi ô lưu riêng địa hình, đồ, bóng, tia hiện tại và **danh sách các khoảng thời gian nguy hiểm**. Một ô có thể bị nổ nhiều lần liên tiếp.

### 2.2. Đồng hồ của từng bóng

Mỗi bóng có hồ sơ riêng theo ID, gồm ô hiện tại, giờ thấy đầu, giờ thấy gần nhất, chủ dự đoán, tầm, giờ nổ sớm và muộn.

- Bóng thường mới xuất hiện có giờ nổ dự kiến bằng **giờ thấy đầu + 2,93 giây**.
- Bộ nhớ bản 3.0.1 đã đo khoảng 2,90–2,98 giây ở các mẫu đọc dày. Đây là khoảng quan sát được, chưa phải giới hạn tuyệt đối.
- Lấy cả mốc lần đọc hợp lệ cuối chưa có bóng để bù sai số thấy muộn.
- **Bóng nằm sẵn khi bắt đầu đọc** có tuổi chưa biết. Coi như có thể nổ ngay, giữ vùng nguy tới khi xác nhận nổ và hết tia.
- Sau quãng mất dữ liệu dài, bóng mới phát hiện cũng xử lý như bóng không biết tuổi.
- Bóng bị đá hoặc bay giữ nguyên ID và giờ gốc. Theo dõi ô đi, ô đến và các vị trí có thể nổ trên đường.
- Bóng biến mất chưa đủ để mở đường. Phải kiểm tia hoặc giữ dự báo tới khi hết hạn an toàn.

### 2.3. Tính tia và dây chuyền

1. Từ tâm bóng quét bốn hướng theo tầm đang xét.
2. Gặp tường cứng thì dừng. Gặp thùng thì đánh dấu thùng sẽ vỡ và dừng. Theo số đo hiện có, ô thùng bị phá không chứa tia của chính lần phá đó.
3. Nếu tia có thể chạm bóng khác, kéo giờ nổ quả đó về sớm hơn.
4. Tính lại các quả bị ảnh hưởng cho tới khi không còn giờ nào thay đổi. Không giới hạn số quả nối.
5. Tính lại vật cản theo thứ tự thời gian. Thùng bị phá trước có thể mở đường cho tia sau xuyên qua.
6. Khi thứ tự vỡ thùng hoặc nối bóng chưa chắc, giữ cả hai khả năng nguy hiểm. Không xoá giờ nổ riêng chỉ vì dự đoán có thể nối.
7. Tia thật trong bộ nhớ luôn được bổ sung vào lịch, kể cả khi không tìm được bóng nguồn.

**Tia lan dần.** Ô xa tâm có thể xuất hiện muộn hơn và tan muộn hơn. Bộ nhớ từng ô đã thấy thời gian còn ban đầu khoảng **0,63–0,65 giây**. Không lấy mốc 0,5 giây để mở đường cứng.

Chỉ mở ô sau khi tia thật đã mất, hết thời gian dự phòng và không còn đợt nguy hiểm khác.

### 2.4. Tầm bóng của từng máy

Theo dõi riêng từng ID máy, tuyệt đối không lấy trường sức nước bằng 0 của máy làm tầm thật.

- **Chưa biết:** tính dài tới vật cản hoặc hết bàn.
- Khi bóng xuất hiện, xét vị trí và đường đi gần nhất của từng người. Kết hợp cờ chủ còn đứng trên bóng, chuỗi số bóng `bst` và lệnh Space của mình.
- Nếu nhiều người có thể là chủ, giữ danh sách ứng viên, né theo tầm dài nhất.
- Nước biến mất tại chân máy thì ghi nhận máy đó có thể tăng một nấc. Ultra có thể đưa lên trần.
- Loại trường hợp món bị tia phá, đang bay hoặc nhiều người cùng tranh. Chưa phân biệt được thì tăng mức nguy cho các máy có khả năng nhặt.
- Học từ tia thật khi biết đủ chắc chủ bóng. Đo từ tâm tới đầu tia sau khi lan hết, ưu tiên hướng còn sàn trống phía sau.
- Tia bị thùng, tường hoặc mép bàn chặn chỉ cho biết **tầm ít nhất**, không dùng để kết luận tầm tối đa.
- Giữ riêng tầm đã quan sát và tầm dùng để né. Chỉ thu ngắn tầm né khi có đủ bằng chứng và lịch nhặt đồ không bị thiếu.
- Giả định nhặt Nước làm tăng cả tầm những quả **đã đặt**, áp dụng cho mình và máy. Tính lại ngay khi thay đổi.
- Dò thêm vị trí lưu tầm máy trong những lượt đo riêng, không làm nghẽn socket lúc chơi.

### 2.5. Biên an toàn

Biên thời gian gồm sai số thấy bóng, tuổi dữ liệu, thời gian tính, trễ phím, trượt sau đổi hướng và sai số giờ nổ.

Biên vị trí gồm kích thước thân thực tế, độ lệch vị trí mạng và quãng trôi.

**Giá trị chính xác chưa biết.** Đo trước rồi dùng phía bất lợi. Tốc chậm để kiểm có chạy kịp, tốc nhanh để kiểm có trượt quá góc.

---

## 3. Tìm đường an toàn theo thời gian

### Hai việc phải phân biệt

- **Đang ở chỗ sạch:** không tự bước vào làn có hoặc sẽ có tia của bóng đã biết, dù còn lâu mới nổ.
- **Đã nằm trong vùng nguy:** do máy vừa đặt, do mình vừa đặt hoặc do tầm tăng. Tìm đường rút liên tục ra ngoài trước hạn, tránh mở thêm nguy hiểm, không quay lại làn vừa thoát.

Không dùng việc “vẫn còn đủ giây” để chạy tắt xuyên qua làn nguy khi đang ở chỗ sạch.

### Cách tìm

Dùng tìm đường theo **ô × thời điểm × hướng đang chạy**. Cùng một ô nhưng đến vào hai thời điểm khác nhau có thể cho kết quả khác nhau.

- Bắt đầu từ vị trí chân thật, kể cả đang giữa hai ô.
- Mỗi bước tính thời gian đi thẳng, rẽ, quãng trôi và các ô mà thân quét qua.
- Kiểm toàn bộ đoạn đi, không chỉ kiểm tâm ô đến.
- Bóng chặn đường. Nếu đang đứng trên bóng của mình thì được rời ra, không tính đường quay xuyên lại.
- Chờ chỉ hợp lệ khi có thể ép tường hoặc lắc an toàn.
- Đích trú phải giữ được qua những đợt nổ còn lại hoặc có đường nối tiếp an toàn.
- Ưu tiên ra vùng rộng, xa máy, ít bóng cùng hàng/cột và nhiều lối thoát. Máy là yếu tố để chọn nơi tốt, không mặc định biến ô máy thành tường.

### Mã giả

```text
Mỗi mẫu bộ nhớ mới:
    cập nhật bàn và lịch nguy hiểm
    nếu đang nguy:
        tìm đường rút ngay
    nếu đang sạch:
        xét từng việc theo thứ tự ưu tiên
        tìm đường tới việc và đường thoát sau việc
        chọn việc đầu tiên thực hiện an toàn được

    nếu định đặt bóng:
        thêm bóng dự kiến vào bản tính tạm
        tính lại toàn bộ dây chuyền và vật cản
        bác đặt nếu không tìm được đường rút

    kiểm đoạn phím sắp chạy bằng vị trí chân mới nhất
    chỉ thực hiện đoạn đầu đã kiểm
    giữ sẵn đoạn rút tiếp theo
```

**Mỗi nhịp đều kiểm lại.** Bóng mới, tia mới, thùng dịch, thay đổi tốc hoặc lệch đường đều có quyền huỷ kế hoạch ngay.

Nếu hết đường sạch, chọn cách còn nhiều khả năng thoát nhất. Nửa ô chỉ là phương án cứu cuối cùng, không được dùng làm lý do cho phép đặt bóng.

Thuật toán bảo đảm đường thoát đối với dữ liệu đã biết và sai số đã tính. Máy vẫn có thể đặt bóng mới chặn cửa sau quyết định.

---

## 4. Điều khiển phím như người chơi liên tục

### 4.1. Không nhả hết phím hướng

Trong lúc điều khiển bình thường, luôn giữ ít nhất một phím hướng.

Ví dụ đang chạy phải, cần rẽ lên:

```text
Giữ Phải → nhấn Lên → nhả Phải → tiếp tục giữ Lên
```

- Không nhả ở giữa hai ô, khi vừa đến đích, khi đổi việc hoặc khi Space.
- Biết hướng tiếp theo trước khi tới góc.
- Phím lấy từ cấu hình. Mũi tên và WASD là hai bộ mặc định có thể kiểm tra.
- Mọi lệnh bấm đều có lệnh nhả tương ứng. Thu hồi phím khi kết thúc điều khiển.

### 4.2. Rẽ theo điểm ảnh

Tâm ô là `(40 × cột + 20, 40 × hàng + 20)`.

Não dự đoán vị trí chân lúc phím mới thực sự có tác dụng, dựa vào tốc thực đo và độ trễ hiện tại.

- Bấm rẽ sớm vừa đủ để chân lọt vào khoảng rẽ được.
- Kiểm cả lúc hai phím cùng được giữ và khả năng game tự trượt theo góc.
- Nếu đã lỡ góc thì tính đường mới ngay, tránh giật ngược liên tục để cố về tâm.
- Sau khi nhặt Giày, Quỷ đỏ hoặc có hiệu ứng tạm, cập nhật tốc trước lần rẽ tiếp theo.

### 4.3. Khi cần giữ vị trí

1. Có đường sạch rộng thì chạy tiếp.
2. Cần giữ tại chỗ thì ép vào tường chắc chắn, không ép vào thùng sắp vỡ hoặc góc có thể trượt.
3. Không có tường thì lắc trong một ô, đổi chiều trước khi thân vượt ranh an toàn.
4. Không lắc được mới buộc đứng yên, ghi rõ lý do.

Bảng V là trường hợp riêng. Nếu mũi tên đang điều khiển con trỏ thì không tính chúng là phím di chuyển. Có nguy phải đóng bảng ngay.

### 4.4. Đặt bóng lúc chạy

- Dự đoán ô đặt tại thời điểm Space có hiệu lực. Chỉ bấm khi toàn bộ khoảng sai số rơi vào ô mong muốn.
- Nhấn và nhả Space trong lúc vẫn giữ hướng chạy. Rút ngay, không chờ bóng hiện.
- Tạm trừ một suất và tính nguy hiểm ngay từ lúc gửi lệnh.
- Khi ID bóng mới xuất hiện thì xác nhận ô thật. Lệch ô phải tính lại đường ngay.
- Nếu đặt hụt thì hoàn suất sau thời hạn xác nhận đã đo. Không bấm bù mù.

### 4.5. Game nuốt phím

So lệnh đã gửi với hướng, vị trí chân và quãng đường đáng lẽ đi được.

Nếu giữ phím mà không tiến trên sàn trống, loại trừ nhốt, bảng V, ép tường, thùng và trễ mạng. Thử gửi lại hoặc đổi sang phím phụ đã kiểm, vẫn giữ hướng an toàn.

Nếu lỗi lặp lại, ngừng đặt bóng, ghi sự cố. Sau trận tự phục hồi game theo quy trình ngoài trận. Không tính trận lỗi là trận né đạt.

---

## 5. Farm và nhặt đồ

### 5.1. Thứ tự quyết định cố định

| Ưu tiên | Việc |
|---:|---|
| 1 | **Né và bảo toàn đường thoát** |
| 2 | Ultra = Kim = Quỷ đỏ, mọi khoảng cách, còn cần |
| 3 | Bóng = Nước = Giày trong 7 ô, còn cần |
| 4 | Farm phá thùng |
| 5 | Bóng = Nước = Giày xa hơn 7 ô |
| Tiện đường | Kính soi |

Trong cùng mức, ưu tiên món tới nhanh, đường rút đẹp và có thể nối việc tiếp theo.

- Bóng 9, Nước 8, Giày 10 thì món tương ứng coi như sàn. Nước 8 bỏ Ultra, Giày 10 bỏ Quỷ đỏ.
- Trần Kim nhặt thêm **chưa biết**, cần đọc được số Kim còn.
- Cấm cả đi vào và trượt qua thú cưỡi, quỷ tím/xanh, Găng, Phi tiêu, Giày đá bóng và mọi món lạ.
- Mã 1/2/3 đã đối chiếu bằng thay đổi chỉ số. Mã Ultra 4 cần xác nhận thêm bằng bộ nhớ. Mã Kim, Kính và Quỷ đỏ trên TC15 chưa biết.
- Khi có Quỷ đỏ, tính khả năng đá bóng. Không lấy bóng làm điểm ép hoặc chủ động đá trong giai đoạn này.

### 5.2. Biết đồ trong thùng

Dò trước xem bộ nhớ đã chứa danh sách món ẩn chưa. Ưu tiên kiểm vector ứng viên `gốc + 0x7bd418`.

- Nếu đọc được từ đầu trận thì bỏ Kính soi và Radar.
- Nếu chỉ đọc được khi dùng Kính thì dùng ngay đầu trận khi an toàn và có Kính. Kiểm vùng 5×5 quanh vị trí dùng, nhớ món tới khi thùng vỡ.
- Ngoài vùng đã soi vẫn là chưa biết. Không suy ra thùng rỗng nếu dữ liệu soi chưa được xác nhận đầy đủ.
- Cần đọc được vật phẩm, trạng thái bảng V và ô đang chọn trước khi tự dùng. Không đoán phím số hoặc dùng nhầm khiên.

### 5.3. Chọn ô đặt

Xét các ô sàn có thể tới. Mỗi ô tính được bao nhiêu thùng mới trong bốn hướng theo tầm chắc chắn của mình.

Ưu tiên lần lượt:

1. Phá thùng có món còn cần.
2. Phá nhiều thùng mới bằng một quả, mở thêm lối đi.
3. Đặt sớm, ít vòng, có sẵn đường rút dẫn tới việc tiếp theo.
4. Nếu ngang nhau thì chọn phía vắng máy, rộng và ít bóng.

Không tính lại thùng đã chắc chắn bị quả khác phá. Không đặt chỉ để trúng máy.

### 5.4. Đặt nhiều quả

- Suất còn = sức chứa hiện tại − bóng mình đang nằm − lệnh đặt đang chờ xác nhận.
- Đặt A xong, trên đường rút tìm ngay vị trí B, rồi C cho tới khi hết suất có ích.
- Mỗi quả mới phải kiểm lại toàn bộ đường thoát với **tất cả bóng trước đó**, kể cả khả năng nối sớm.
- Cụm nhiều thùng thì tận dụng hết suất. Thùng lẻ chỉ cần một quả.
- Đã hết suất thì chạy lấy đồ hoặc tới trước vị trí đặt kế tiếp. Không đứng chờ bóng nổ.
- Hết thùng thì tiếp tục nhặt đồ còn cần và chạy ở vùng an toàn rộng.

### 5.5. Hốc kín và đẩy thùng

**Có một ô trú an toàn tới kịp là đủ để đặt.** Không bắt buộc hai đường thoát.

Nếu không còn ô trú, tìm thùng đẩy được và kiểm ô phía sau trống. Dùng loại khối `Box_Movable` kết hợp lưới sống để phân biệt với thùng cố định.

Giữ hướng đẩy cho tới khi lưới xác nhận ô cũ thành sàn, ô mới thành thùng. Cập nhật cả đường đi lẫn đường tia ngay khi thùng dịch.

Đẩy hụt quá thời gian đã đo thì đổi hướng khác. Không húc mãi một thùng.

---

## 6. Các số cần đo trước khi viết não điều khiển thật

Đo trên game thật bằng bộ nhớ và nhật ký thời điểm gửi phím. Số cũ từ ảnh chỉ để tham khảo.

Mỗi phép đo lưu số mẫu, trung vị, khoảng thường gặp và trường hợp xấu nhất quan sát được.

| Cần đo | Hiện biết | Cách đo bằng bộ nhớ |
|---|---|---|
| Thời gian đọc trọn bàn | Chưa biết | Ghi giờ bắt đầu/kết thúc từng lượt, đếm mẫu lỗi và khoảng mất mẫu |
| Nhịp cập nhật của game | Chưa biết | Đếm thời gian giữa các lần x, y, giờ trận và vector thay đổi |
| Tốc px/s ở từng mức 6–10 | Chưa biết | Giữ hướng trên đoạn thẳng, chia chênh lệch x/y cho thời gian, tách từng tốc |
| Độ lệch vị trí mạng | Chưa biết | So hai cặp x/y trong phần tử người chơi khi đi, rẽ và bị kéo lại |
| Trễ nhấn, đổi và nhả phím | Chưa biết | Từ giờ gửi đến lúc hướng và vận tốc thực đổi |
| Quãng trôi sau đổi hướng | Chưa biết | Đo phần x/y tiếp tục tăng theo hướng cũ sau lệnh rẽ |
| Dung sai rẽ góc | Chưa biết | Ghi độ lệch chân so với tâm khi rẽ thành công, hụt hoặc trượt, đủ bốn hướng |
| Hai phím giữ cùng lúc | Chưa biết | Thay đổi khoảng chồng phím, đọc hướng và đường chân thực tế |
| Biên lắc trong một ô | Chưa biết | Đo quãng đảo chiều theo tốc và trễ, kiểm thân có vượt ranh không |
| Space tới bóng xuất hiện | Chưa biết | Ghép giờ nhấn Space với ID bóng mới trong vector |
| Ô bóng rơi khi chạy | Chưa biết | So ô bóng mới với x/y lúc nhấn và các vị trí sau đó, tách hướng và tốc |
| Khoảng cách giữa hai lần đặt | Chưa biết | Đo hai Space liên tiếp khi còn suất, kiểm đủ hai ID |
| Lúc trả suất bóng | Chưa biết | So lúc bóng biến mất, lúc tia xuất hiện và lần đặt thành công tiếp theo |
| Thời gian bóng thường | Khoảng 2,93 s | Đo lại trên TC15 từ ID mới tới tia tâm, loại dây chuyền |
| Trễ lan tia mỗi ô | Chưa biết | Ghi giờ xuất hiện tia tâm, thân, đầu theo từng khoảng cách |
| Tia tồn tại và còn gây dame | Bộ đếm đầu khoảng 0,63–0,65 s | Theo dõi từng ô tới lúc biến mất, đối chiếu sự kiện trúng gần cuối tia |
| Trễ kích nổ dây chuyền | Chưa biết | Ghép giờ tia tới ô bóng thứ hai với giờ xuất hiện tâm nổ thứ hai |
| Thùng vỡ và tia kế tiếp | Chưa biết | Ghi thứ tự lưới 2→0 và các tia đi qua cùng ô |
| Thân trúng theo tâm hay mép | Chưa biết | So x/y sát ranh với tia đơn và cờ nhốt/khiên, tách ngang, dọc, hướng tiếp cận |
| Nửa ô có an toàn không | Chưa biết | Gom các ca đứng lệch hai phía quanh ranh, đối chiếu tia và sự kiện trúng |
| Thời gian đẩy thùng | Chưa biết bằng bộ nhớ | Từ lúc chân ép thùng tới lúc hai ô lưới đổi và khối dịch xong |
| Tầm máy đầu trận và sau nhặt | Chưa biết | Ghép ID máy, món mất, chủ bóng và chiều dài tia không bị chắn |
| Nước tác động lên bóng đã đặt | Chưa biết | So tia của bóng đặt trước khi nhặt với chỉ số sau khi nhặt |
| Mã món và trần Kim | Chưa biết đầy đủ | Ghép mã món biến mất với thay đổi chỉ số, số lượng vật phẩm hoặc hiệu ứng |
| V, Kính, Kim và tình trạng cứu | Chưa biết đầy đủ | Dò trường thay đổi trước/sau mở bảng, chọn món, tiêu món, bị nhốt và thoát |
| Ngưỡng phát hiện nuốt phím | Chưa biết | So phân bố thời gian không nhúc nhích khi lệnh thành công và khi thất bại |

Các ca trúng dùng để đo phải tách khỏi lô chấm thành tích. Không tự suy ra ngưỡng an toàn từ vài lần thoát may mắn.

---

## 7. Ghi trận, tự tìm nguyên nhân và cửa sổ NÃO

### 7.1. Ghi từng nhịp

Ghi toàn bộ trạng thái trận đọc được, không cần sao chép toàn bộ bộ nhớ tiến trình.

- Giờ máy, giờ trận, thời gian đọc, mẫu lỗi, phiên bản não và thông số.
- Lưới, người chơi, vị trí thật, chỉ số, hiệu ứng, bóng, tia, đồ rơi.
- Chủ và tầm dự đoán, thời điểm đã biết bóng, các khoảng nguy hiểm và nguồn gây nguy.
- Việc được chọn, việc bị bác và lý do, đường dự định, đường thoát, thời gian dư.
- Phím đang giữ, giờ nhấn/nhả thật, vị trí dự đoán và kết quả thực tế.

Ghi có nén. Mọi mẫu thiếu phải có dấu báo, không âm thầm bỏ qua.

### 7.2. Script tự phân tích dame

Nhận lần trúng bằng thay đổi cờ khiên tự động, nhốt mới, Kim tiêu khi thoát, pet cứu hoặc gục. Một lần nhốt rồi thoát chỉ tính một dame.

Cờ Superman hoặc bất tử riêng lẻ chưa đủ chứng minh pet cứu. Phải dò thêm dấu hiệu và số lượng vật phẩm để tránh đếm thiếu.

Với mỗi lần trúng, script tự thực hiện:

1. Ghép ô thân với tia thực tế, lần ngược về tâm nổ và ID bóng.
2. Tìm quả kích nổ đầu chuỗi, chủ có khả năng nhất và tầm thật.
3. Kiểm bot đã biết bóng từ lúc nào, dự báo đúng giờ và đúng vùng chưa.
4. Lùi từng nhịp tới quyết định cuối cùng còn đường thoát.
5. Tính lại bằng đúng dữ liệu bot có lúc đó, chỉ ra hướng, ô và thời điểm lẽ ra phải đi.
6. Đối chiếu với diễn biến thực tế về sau để phân biệt lỗi quyết định và thông tin chưa thể biết.

**Kết quả mỗi ca** gồm bóng gây dame, biết trước bao lâu, sai ở đâu, bước sửa cụ thể và mức chắc chắn.

Phân nhóm lỗi đọc, sai chủ/tầm, sai giờ, mất cửa rút, đặt tự nhốt, rẽ trễ, trượt góc, nuốt phím hoặc máy chặn bất ngờ. Không đủ bằng chứng thì ghi **chưa rõ**.

### 7.3. Cửa sổ NÃO

| Hiển thị | Ý nghĩa |
|---|---|
| Đỏ đậm | Tia đang tồn tại |
| Đỏ nhạt, kèm số giây | Làn sẽ nổ của bóng đã biết |
| Cam | Vùng chưa chắc về tầm, chủ hoặc giờ nổ |
| Xanh lá | Đường định đi và ô trú |
| Xanh dương | Đường rút sau quả định đặt |
| Dấu × | Ô có món cấm |
| Vòng quanh chân | Phạm vi thân và quãng trôi dự đoán |

Bên cạnh bàn hiện tầm từng máy, mức chắc chắn, số suất bóng, chỉ số mình, phím đang giữ, tuổi dữ liệu và số dame.

Dưới bàn có nhật ký ngắn giải thích việc vừa chọn hoặc vừa huỷ. Người xem phải thấy được **vì sao bot không đặt dù còn suất**.

---

## 8. Kế hoạch làm từng bước

Mọi bước đều có chế độ **chỉ quan sát**, tính và ghi lệnh dự kiến nhưng không gửi phím. Đối chiếu trên dữ liệu trận thật, không dựng sân giả lập.

| Bước | Thử không bấm trước | Chỉ số xong |
|---|---|---|
| 1. Đọc TC15 | Theo dõi trận, vẽ bàn và trạng thái | Đúng mình, đủ 4 máy, không nhận lưới rác hoặc trận cũ |
| 2. Đo chuyển động | Ghi đường chân và các sự kiện có sẵn | Có bảng tốc, trễ, góc, quãng trôi sau lượt đo thật có kiểm soát |
| 3. Đo bóng và tia | Dự báo từng ô rồi đối chiếu tia thực | Không bỏ sót ô tia đã biết nguồn trong tập kiểm |
| 4. Học tầm máy | So lịch nhặt với từng vụ nổ | Không đánh giá ngắn hơn tia thực, báo riêng số ca chưa biết chủ |
| 5. Chấm dame | Phân tích các trận thật đã ghi | Mọi lần cứu/gục đều có kết quả hoặc được đánh dấu nghi |
| 6. Tìm đường | Vẽ đường dự kiến tại từng mẫu | Không duyệt bước từ sạch vào nguy, mọi đường duyệt có lối rút |
| 7. Điều khiển | Ghi chuỗi phím dự kiến và thời điểm rẽ | Không có khoảng nhả hết phím tự ý, không có lệnh rẽ quá hạn đã biết |
| 8. Né thật | Theo dõi dự kiến trước khi bật phím | Không tự bước vào vùng nguy, ghi đủ các lần dính và lỗi phím |
| 9. Farm một quả | Vẽ ô đặt, vùng tia và đường rút | Mọi lệnh đặt có đường thoát, xác nhận được ô đặt thật |
| 10. Farm nhiều quả | Xét từng quả tiếp theo trên bàn thật | Không tự khoá đường, không bỏ suất có ích mà không có lý do |
| 11. Nhặt đồ và Kính | Ghi món định lấy, món loại và lý do | Đúng thứ tự ưu tiên, không nhặt món cấm, không chạy tìm món đã đầy |
| 12. Ghép toàn bộ | Soát quyết định và thời gian xử lý | **0 dame trong 10 trận liên tiếp**, đủ dữ liệu chấm |

Mỗi lô đúng **2 trận HLM36**, sau đó phân tích và sửa trước khi chạy lô tiếp theo. Không tự chạy lặp nhiều lô khi chưa sửa gì.

Ngoài dame, theo dõi thời gian từ cơ hội an toàn đầu tiên tới quả đặt đầu tiên, bóng đặt thành công/phút, thùng mới phá, suất bỏ phí, món nhặt đúng, thời gian khựng và số lần húc vô ích.

Không lấy farm nhanh để bù điểm né. Cũng không công nhận bot né tốt bằng cách bỏ farm.

---

## 9. Rủi ro và điều cần duyệt

### Rủi ro lớn nhất

- **Đọc đúng nhưng điều khiển sai.** Vị trí đọc được có thể khác vị trí server dùng để tính trúng. Đây là phần cần đo kỹ nhất.
- **Chưa biết đúng chủ và tầm máy.** Né quá ngắn sẽ chết, né quá dài có thể tự bịt hết đường.
- **Thiếu dấu hiệu pet và số vật phẩm.** Có thể báo nhầm 0 dame. Trận còn ca nghi không được chứng nhận sạch.
- **Máy đặt bóng mới ngay cửa rút.** Cần chủ động chạy ra vùng thoáng trước khi bị dồn.
- **Game cập nhật hoặc nuốt phím.** Phải kiểm dữ liệu và phản hồi thực tế, không tin tuyệt đối lệnh đã gửi.

### Ba câu hỏi cho người chơi

**1. Mốc nhặt đồ trong 7 ô tính theo cách nào?**

- **A.** Số bước thực tế trên đường đi an toàn ngắn nhất. *(Đề xuất)*
- **B.** Khoảng cách ngang cộng dọc, kể cả phải đi vòng.

**2. Khi hai vị trí farm đều an toàn, một chỗ đặt được ngay phá 2 thùng, chỗ kia phải chạy thêm để phá 3 thùng, chọn kiểu nào?**

- **A.** Đặt ngay rồi chạy tiếp đặt quả sau. *(Đề xuất)*
- **B.** Ưu tiên chỗ phá nhiều thùng hơn mỗi quả.

**3. Khi đã đạt 2 trận sạch và không còn lỗi cần sửa, kiểm chứng đủ 10 trận thế nào?**

- **A.** Cho phép giữ nguyên bản để chạy tiếp từng lô 2 trận, vẫn phân tích sau mỗi lô cho tới đủ 10. *(Đề xuất, cần duyệt ngoại lệ cho giai đoạn nghiệm thu)*
- **B.** Giữ nguyên luật hiện tại, sau mỗi lô phải có sửa đổi rồi mới chạy tiếp.

---

**Đề xuất chốt:** Làm bộ đo và bộ chấm dame trước, sau đó mới viết phần điều khiển. Phần quan trọng nhất của não mới là kiểm được đường rút từ vị trí chân thật, trước từng bước đi và từng lần Space.

Bản này là thiết kế để duyệt. Chưa chạy game, chưa gửi phím hoặc chuột, chưa sửa file dự án và chưa kiểm chứng các thông số còn thiếu.