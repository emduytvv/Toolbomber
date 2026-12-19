# THIẾT KẾ NÃO BOT MỚI · SẶC NƯỚC ONLINE
*Bản đề xuất Codex A · macOS · 18/12/2026 · Chờ người chơi duyệt*

## Tóm tắt 10 dòng

1. Viết lại não từ đầu, chỉ đọc bộ nhớ game, bỏ hoàn toàn nhận diện ảnh trong trận.
2. Một tiến trình đọc bàn liên tục, mục tiêu 50 lần/giây, đo tốc độ thật rồi điều chỉnh.
3. Mỗi ô có lịch nguy hiểm riêng, biết lúc tia tới, lúc tia tan và những đợt nổ tiếp theo.
4. Tầm từng máy được học riêng từ đồ nhặt và tia thật. Chưa chắc thì tính dài tới vật cản.
5. Trước mỗi bước đi và mỗi quả bóng đặt, phải tìm được đường thoát qua hết các đợt nổ đã biết.
6. Di chuyển liên tục, rẽ theo tọa độ điểm ảnh, luôn bấm hướng mới trước khi nhả hướng cũ.
7. Còn thùng thì chủ động farm, đặt hết suất có ích khi đang chạy, nhặt đồ đúng thứ tự đã chốt.
8. Cửa sổ NÃO vẽ trực tiếp bàn, nguy hiểm, đường chạy, mục tiêu và lý do quyết định.
9. Ghi toàn bộ trận để script tự tìm nguyên nhân từng lần dính dame và bước đi đáng lẽ phải chọn.
10. Thử trên HLM36, Thuyền Chiến 15, 4 máy Cực khó. Đạt khi **0 dame trong 10 trận liên tiếp**.

---

## 1. Kiến trúc

### 1.1. Phạm vi

- HLM36, Siêu Thiên Sứ, Đấu trường, Thuyền Chiến 15, 4 máy Cực khó.
- Chỉ né, di chuyển, phá thùng, nhặt đồ. Chưa chủ động đánh máy, không khiên tay.
- Chỉ đọc bộ nhớ. Không sửa giá trị game, không nhìn ảnh trong trận, không làm sân giả lập.
- Giữ bộ đọc của `Bot_auto/bo_nho/` làm nền. Viết mới toàn bộ thuật toán chơi, không lấy code não hoặc nhận diện của `train/`.
- Sau này thêm săn boss vào khối chọn việc. Mọi quyết định mới vẫn phải qua cùng bộ kiểm tra an toàn.

### 1.2. Sơ đồ hoạt động

```text
                  BỘ NHỚ GAME
                       ↓
              Đọc và kiểm dữ liệu
                       ↓
                 Mô hình bàn
                       ↓
              Lịch nguy hiểm từng ô
                       ↓
           Tìm đường + chọn việc cần làm
                       ↓
            Kiểm tra an toàn lần cuối
                       ↓
                Điều khiển phím

     Mỗi nhịp ──→ Ghi trận ──→ Script phân tích
              └─→ Cửa sổ NÃO
```

| Khối | Nhiệm vụ |
|---|---|
| Đọc bộ nhớ | Đọc chung người, bàn, bóng, tia, đồ, đồng hồ trận |
| Mô hình bàn | Nhớ lịch sử bóng, chủ dự đoán, chỉ số, thùng, đồ, vị trí |
| Nguy hiểm | Tính tất cả khoảng thời gian có thể dính tia trên từng ô |
| Tìm đường | Tìm đường đi và đường thoát theo thời gian, xét cả thân người |
| Chọn việc | Né, nhặt, farm, đẩy thùng, ra chỗ vắng |
| Điều khiển | Giữ hướng, rẽ, đặt bóng, kiểm game có ăn phím |
| Ghi trận | Ghi dữ liệu gốc, dự đoán, quyết định, phím và kết quả |
| Cửa sổ NÃO | Vẽ trạng thái để người chơi theo dõi trực tiếp |

### 1.3. Nhịp chạy và tiến trình

**Một game chỉ có một khách đọc socket.**

- Tiến trình chính có luồng đọc duy nhất, luồng tính quyết định và luồng điều khiển phím.
- Tiến trình phụ nhận dữ liệu từ tiến trình chính để ghi trận và vẽ cửa sổ NÃO. Không tự mở socket game.
- Phân tích sau trận đọc bản ghi. Không tranh socket với bot.
- Không quét toàn bộ bộ nhớ trong lúc bot chơi.

| Hoạt động | Nhịp đề xuất |
|---|---|
| Đọc bộ nhớ | 50 Hz, mỗi 20 ms |
| Tính nguy hiểm và kiểm đường đang chạy | Mỗi mẫu mới |
| Chọn lại việc | Khi bàn thay đổi, tới điểm rẽ hoặc hoàn thành việc |
| Điều khiển phím | Theo mốc thời gian cần bấm, không chờ cửa sổ vẽ |
| Cửa sổ NÃO | 20 Hz |
| Ghi trận | Mọi mẫu và mọi sự kiện phím |

Các nhịp trên là **mục tiêu thiết kế**, chưa phải tốc độ đã đo.

Bộ đọc người hiện mất khoảng 4 ms/lần. Bộ đọc bàn mất vài ms. Thời gian đọc đầy đủ và tính não ở 50 Hz còn phải đo.

### 1.4. Những gì cần sửa ở tầng đọc

- Gộp hai bộ đọc vào cùng một lần lấy dữ liệu. Giữ tọa độ `x, y` và thời gian gốc, không làm tròn trước khi tính.
- Nhận mình bằng ID. Theo dõi từng máy bằng ID trong trận, không dựa vào thứ tự trong danh sách.
- Đọc lưới hai lần giống nhau, đủ 13 × 15, giá trị chỉ gồm 0, 1, 2. Kiểm lại đầu danh sách trước và sau khi đọc.
- Đọc đồng hồ trận đầu và cuối mẫu, ghi thời gian thực khi đọc xong. Mẫu bị chờ lâu phải được đánh dấu.
- Đọc thêm đích bóng bị đá, vị trí bóng bay và loại thùng đẩy được. Các trường này chưa được xuất đầy đủ trong bộ đọc hiện tại.
- Đồng hồ trận phải đang chạy. Trận mới thì xóa toàn bộ lịch bóng và trí nhớ máy của trận trước.
- Không lấy dữ liệu trận cũ còn lưu trong bộ nhớ làm trận mới.

**Dữ liệu lỗi hoặc quá cũ:** không đặt bóng, không mở V, không đi theo mục tiêu cũ một cách mù quáng. Dùng phần đường rút còn được bảo đảm từ mẫu cuối, ưu tiên ép tường cứng an toàn và đọc lại ngay.

---

## 2. Bản đồ nguy hiểm theo thời gian

### 2.1. Mỗi ô có một danh sách khoảng nguy hiểm

Ví dụ minh họa, cùng một ô có thể bị hai quả bóng khác nhau quét qua.

```text
Thời gian →    an toàn    NGUY A    an toàn    NGUY B    an toàn
Ô đang xét     ─────────██████████──────────██████████─────────
```

Phải nhớ cả hai đợt. Không được thấy đợt đầu đã tan rồi quên đợt sau.

Mỗi khoảng nguy hiểm lưu giờ bắt đầu sớm nhất, giờ kết thúc muộn nhất, ID bóng gây ra và lý do dự đoán.

### 2.2. Tính giờ nổ

Số đã đo bằng bộ nhớ trên game Mac 3.0.1:

| Đại lượng | Kết quả |
|---|---|
| Bóng thường từ lúc xuất hiện tới nổ | Khoảng 2,93 giây |
| Khoảng đã quan sát khi đọc mỗi 30 ms | 2,90–2,98 giây |
| Tia mới xuất hiện trên từng ô | Còn khoảng 0,63–0,65 giây |
| Bộ đếm giờ nổ trong bóng | Không có |
| Chủ bóng và tầm máy | Không có trực tiếp |

Với mỗi bóng mới, nhớ hai mốc:

- `a` là giờ mẫu tốt cuối cùng chưa có bóng.
- `b` là giờ mẫu đầu tiên có bóng.

```text
Giờ nổ dự kiến = b + 2,93
Giờ sớm ban đầu = a + 2,90 − biên sai số
Giờ muộn ban đầu = b + 2,98 + biên sai số
```

Đây là khoảng dự đoán ban đầu. Phải kiểm lại bằng HLM36 trên Thuyền Chiến 15.

**Bóng đã nằm sẵn khi bắt đầu đọc:** tuổi chưa biết, coi như có thể nổ ngay. Không tự cấp thêm 2,93 giây để chạy.

**Bóng quá giờ vẫn còn:** tiếp tục coi là nguy hiểm tới khi xác nhận biến mất và tia đã tan. Không tự xóa theo tuổi.

Bóng bị đá hoặc đổi ô vẫn giữ ID và giờ gốc.

### 2.3. Tia và vật cản

Từ tâm bóng, xét bốn hướng riêng biệt.

- Gặp tường cứng thì dừng.
- Gặp thùng thì phá thùng đầu tiên và dừng. Theo dữ liệu đã đo, ô thùng bị phá không nằm trong tia của chính quả đó.
- Gặp bóng khác thì xét kích nổ dây chuyền.
- Khi thùng có thể vỡ trước quả tiếp theo, phải tính cả đường tia xuyên qua phần vừa mở.
- Nếu chưa rõ thứ tự vỡ thùng và nổ, lấy hợp các vùng có thể bị tia quét.

Không dùng sơ đồ thùng cố định. Lưới sống trong bộ nhớ quyết định thùng còn hay mất.

### 2.4. Nổ dây chuyền

Giả sử A nổ trước và tia A tới bóng B.

1. Dời giờ nổ sớm nhất của B về lúc tia A có thể tới.
2. Tính lại tia B, kể cả các bóng C, D phía sau.
3. Lặp đến khi không còn bóng nào bị kéo giờ nổ sớm hơn.
4. Nếu chưa chắc B bị kích, giữ cả đợt nổ dây chuyền và đợt nổ riêng của B.

Chưa đo được tốc độ lan tia thì tính nguy từ lúc bóng nguồn nổ, không dựa vào việc tia ở xa sẽ tới muộn.

Bóng mới đặt của mình cũng phải tham gia tính dây chuyền ngay khi xét đặt.

### 2.5. Tia còn trên ô

**Tia đang đọc được trong bộ nhớ có quyền ưu tiên cao nhất.**

- Mỗi ô tia có số giây còn lại riêng. Ô xa tâm có thể xuất hiện và tan muộn hơn.
- Cấm vào ô cho đến khi tia biến mất, qua biên an toàn và không còn đợt khác sắp tới.
- Khi bóng vừa biến mất, vẫn giữ dự đoán cho các ô tia chưa kịp lan tới.
- Không dùng một mốc chung kiểu “nổ xong 0,5 giây là cả hàng sạch”.

### 2.6. Tầm từng máy Cực khó

Mỗi máy có một hồ sơ riêng gồm số Nước đã nhặt, Ultra, các lần đo tia, tầm ước tính và độ chắc chắn.

**Đếm đồ nhặt**

- Món Nước biến mất khi một máy đi qua đúng ô, không có tia phá và không có người khác tranh thì cộng một lần cho máy đó.
- Ultra đưa tầm lên trần của máy. Trần máy hiện **chưa biết**.
- Nếu nhiều máy cùng có thể nhặt, giữ khả năng tăng tầm cho từng máy liên quan.
- Đồ đang bay chưa được tính là đã nhặt.

**Học từ tia**

- Ghép tâm tia mới với ID bóng vừa biến mất và vị trí chủ lúc đặt.
- Đợi tia lan hết, đo từng nhánh từ tâm tới đầu tia.
- Nhánh bị thùng, tường hoặc mép bàn chặn chỉ cho biết tầm ít nhất.
- Nhánh có đầu tia rõ, phía sau còn sàn trống và không lẫn tia khác mới dùng để xác định tầm.
- Không lấy chiều dài cả một hàng nổ dây chuyền làm tầm của một máy.

**Dùng khi né**

- Chưa biết chủ hoặc chưa chắc tầm thì tính dài tới vật cản.
- Chủ gần tâm bóng lúc xuất hiện chỉ là dự đoán. Nếu có nhiều chủ khả dĩ, lấy tầm lớn nhất có thể.
- Khi đủ dữ liệu mới thu hẹp tầm dự đoán. Thấy tia dài hơn dự đoán thì tăng ngay và kiểm lại cách đếm Nước.
- Nước hoặc Ultra mới nhặt được coi là có thể tăng tầm cả bóng đã đặt, áp dụng cho mình và máy.
- Tiếp tục dò riêng trường tầm máy trong bộ nhớ ngoài thời gian chạy bot.

**Không lấy trần Nước 8 của HLM36 áp cho máy.**

### 2.7. Biên an toàn

Tách ba loại sai số để biết cần sửa ở đâu.

| Biên | Thành phần |
|---|---|
| Giờ nổ | Khoảng cách giữa mẫu, dao động giờ nổ, trễ cập nhật game |
| Di chuyển | Tuổi dữ liệu, thời gian tính, trễ phím, quãng trượt khi rẽ |
| Thân người | Phần thân có thể trúng tia quanh điểm chân và sai số vị trí |

Giá trị chính xác đều **chưa biết**. Đo trước, lấy phía bất lợi khi tính đường. Không tự giảm biên chỉ vì không tìm thấy đường thoát.

---

## 3. Tìm đường an toàn

### 3.1. Tìm theo ô × thời điểm

Cùng một ô có thể đi được lúc này, nguy hiểm lúc khác và đi được trở lại sau khi tia tan.

Dùng tìm đường theo **khoảng thời gian an toàn của từng ô**, có xét hướng đang chạy và vị trí thật trong ô.

Mỗi bước phải kiểm:

- Thân người từ lúc bắt đầu đi tới lúc ra hết ô, gồm cả phần trượt khi đổi hướng.
- Tốc chậm nhất để xét có thoát kịp, tốc nhanh nhất để xét có trượt quá đích.
- Tường, thùng, bóng, món cấm và toàn bộ lịch tia trên đường.
- Đường tiếp theo sau khi tới đích. Không chọn một ô chỉ an toàn ngay lúc vừa tới rồi bị nhốt ở đó.

Ô sẽ có tia được đánh dấu ngay. Chỉ công nhận đoạn di chuyển an toàn khi toàn thân chắc chắn ra khỏi vùng đó trước hạn có biên. Tuyệt đối không bước vào tia đang tồn tại.

### 3.2. Mã giả

```text
mỗi khi có mẫu bộ nhớ mới:
    cập nhật bàn, bóng, máy, đồ
    tính lịch nguy hiểm tới hết mọi đợt tia đã biết

    nếu đường đang chạy không còn an toàn:
        bỏ mục tiêu cũ, tìm đường thoát ngay

    duyệt các việc theo thứ tự ưu tiên:
        tìm đường tới mục tiêu theo ô và thời điểm
        nếu định đặt bóng:
            thêm bóng dự kiến vào bản tính riêng
            tính lại toàn bộ dây chuyền
        tìm đường rút tới nơi an toàn qua hết các đợt nổ
        nếu cả đường đi và đường rút đều đạt:
            kiểm lại quãng trượt của phím sắp gửi
            thực hiện bước đầu tiên
            kết thúc nhịp

    nếu không có việc đạt:
        chọn đường ra chỗ vắng hoặc xử lý hết đường
```

### 3.3. Quy tắc giữ đường thoát

- Khi có nhiều đường đạt, ưu tiên đường dư thời gian, ít rẽ và tới vùng rộng.
- Chủ động ra chỗ ít bóng cùng hàng/cột, xa máy, nhiều hướng chạy tiếp.
- Máy đứng gần không tự biến ô sàn thành ô cấm.
- Không dựa vào một thùng chưa vỡ để chứng minh mình chắc chắn thoát được.
- Giữ đường cũ nếu vẫn tốt. Đổi ngay khi xuất hiện nguy hiểm mới.
- Hốc kín chỉ cần **một ô trú an toàn tới kịp**.

Không thể bảo đảm trước quả bóng máy chưa đặt hoặc dữ liệu game chưa gửi. Vì vậy mỗi mẫu mới đều phải xét lại đường rút.

---

## 4. Điều khiển phím và di chuyển liên tục

### 4.1. Giữ hướng

Trong khi điều khiển bình thường, luôn giữ ít nhất một phím hướng.

```text
Đang giữ Phải, cần rẽ Lên

    Nhấn Lên
    Nhả Phải
    Tiếp tục giữ Lên
```

- Không nhả hết phím giữa hai việc.
- Không nhấp từng bước để căn tâm.
- Đang né xong thì nối thẳng sang nhặt hoặc farm.
- Đặt Space vẫn giữ hướng chạy.
- Phím lấy theo cấu hình thực tế. Không gán cứng vị trí vật phẩm.

### 4.2. Rẽ theo điểm ảnh

Ô rộng 40 px. Tọa độ chân đọc trực tiếp từ bộ nhớ.

```text
Ô hiện tại  = (x // 40, y // 40)
Tâm ô       = (40 × cột + 20, 40 × hàng + 20)
```

Não dự đoán vị trí lúc game nhận lệnh dựa vào vận tốc hiện tại và độ trễ đã đo.

Khi sắp tới góc, bấm hướng mới đủ sớm để lúc game xử lý thì chân nằm trong vùng rẽ được. Không đợi tới tâm mới bắt đầu bấm.

Đo riêng rẽ trái, phải, lên, xuống, đổi ngược hướng và rẽ sát vật cản. Nếu trượt góc thì tính lại từ tọa độ thật ngay.

### 4.3. Khi cần giữ vị trí

Thứ tự xử lý:

1. Còn đường chạy an toàn thì tiếp tục chạy.
2. Cần trú thì giữ hướng ép vào tường cứng hoặc mép bàn, kiểm không trượt góc.
3. Không có tường thì lắc trong một ô, đổi hướng trước khi thân vượt ranh.
4. Hết đường và không thể lắc mới đứng yên theo ngoại lệ đã chốt.
5. Trú nửa ô chỉ là phương án cuối cùng khi không còn ô sạch. Không dùng để hợp thức hóa việc đặt bóng.

Không ép vào thùng sắp vỡ hoặc thùng có thể bị đẩy đi.

### 4.4. Đặt bóng khi đang chạy

- Tính ô bóng sẽ rơi tại thời điểm Space có hiệu lực.
- Chỉ bấm khi khoảng vị trí dự đoán cho phép đặt đúng ô và đường rút vẫn đạt.
- Space xong chạy tiếp ngay, không chờ thấy bóng mới chạy.
- Giữ một suất đang chờ xác nhận. Khi ID bóng mới xuất hiện thì đối chiếu ô thật.
- Nếu bóng rơi lệch, tính lại nguy hiểm và đường thoát lập tức.
- Nếu game nuốt Space, không tính là đã đặt. Chỉ thử lại khi vị trí mới vẫn thích hợp.

### 4.5. Game nuốt phím

So sánh phím đã gửi với hướng, tọa độ, tốc và trạng thái đi thực tế.

Nếu giữ hướng đủ lâu theo thời gian đã đo mà chân không tiến trên sàn trống:

- Loại trừ ép tường, đẩy thùng, bị nhốt, bảng V, vật cản mới và mẫu bộ nhớ lỗi.
- Thử chuyển sang phím phụ cùng hướng nếu đường vẫn an toàn.
- Nếu nhiều hướng hợp lệ đều không phản hồi, khóa đặt bóng, ghi lỗi điều khiển và báo trên cửa sổ NÃO.
- Phục hồi game ngoài trận nếu lỗi kéo dài. Không kết luận nuốt phím chỉ vì đang lắc trong hốc nhỏ.

---

## 5. Farm và nhặt đồ

### 5.1. Thứ tự tuyệt đối

| Ưu tiên | Việc |
|---|---|
| 1 | NÉ |
| 2 | Ultra = Kim = Quỷ đỏ, mọi khoảng cách, khi chưa trần |
| 3 | Bóng = Nước = Giày trong 7 ô |
| 4 | FARM |
| 5 | Bóng = Nước = Giày xa hơn 7 ô |
| Tiện đường | Kính soi |

Trong cùng một mức, chọn món tới nhanh hơn và có đường rút tốt hơn. Không cộng điểm farm để vượt món ưu tiên cao hơn.

### 5.2. Chỉ số và đồ cấm

- Đầu trận Bóng 2, Nước 2, Tốc 6. Trần thường 9 / 8 / 10.
- Đọc trực tiếp chỉ số của mình mỗi nhịp. Tách hiệu ứng Superman tạm thời khỏi chỉ số lâu dài.
- Bóng 9, Nước 8, Giày 10 thì món tương ứng được coi như sàn. Ultra bỏ khi Nước 8, Quỷ đỏ bỏ khi Giày 10.
- Kim mang vào trận và Kim nhặt thêm có giới hạn khác nhau. Trần nhặt **chưa biết**.
- Cấm thú cưỡi, quỷ tím, quỷ xanh, Găng, Phi tiêu, Giày đá bóng và mọi món chưa rõ.
- Kiểm cả quãng thân trượt qua món cấm.
- Sau khi lấy Quỷ đỏ, tránh bước vào bóng có thể bị đá. Nếu bóng dịch chuyển thì cập nhật ngay vị trí và vùng nguy hiểm.

Mã bộ nhớ 1, 2, 3 đã xác nhận bằng thay đổi chỉ số. Mã 4 đang được nhận là Ultra, cần kiểm lại bằng mức Nước. Mã Kim, Kính và Quỷ đỏ trên Thuyền Chiến 15 chưa xác nhận.

### 5.3. Chọn ô đặt bóng

Xét tất cả ô có thể tới và dùng tầm nước hiện tại để tìm thùng đầu tiên trên bốn hướng.

Ưu tiên lần lượt:

1. Phá được thùng có món còn cần.
2. Phá được nhiều thùng mới, tránh tính trùng thùng đã chắc chắn bị phá.
3. Tới và đặt nhanh, đường rút thuận hướng sang việc tiếp theo.
4. Mở thêm đường, ra khỏi ngõ cụt hoặc tới vùng rộng.

Mỗi thùng lẻ chỉ cần một quả. Nơi có nhiều thùng thì dùng hết các suất đặt có ích và an toàn.

### 5.4. Đặt nhiều quả

Ví dụ có hai suất:

- Chọn ô đặt A và đường rút.
- Trên đường rút tìm ô đặt B phá thêm thùng.
- Tính cả A và B nổ riêng, nổ dây chuyền và trường hợp B đặt hụt.
- Nếu còn đường thoát thì đặt B ngay khi chạy ngang.
- Tiếp tục tương tự khi có suất mới.

Mỗi quả bóng đã đặt hoặc đang chờ xác nhận đều chiếm một suất dự kiến. Không chờ quả trước nổ mới tìm quả sau.

**Không có trạng thái rảnh khi còn thùng.** Nếu chưa thể đặt thì chạy tới vị trí thuận lợi cho lần đặt kế tiếp hoặc lấy đồ theo thứ tự ưu tiên.

### 5.5. Hốc kín và đẩy thùng

- Có một ô trú tới kịp thì được đặt.
- Không có ô trú thì tìm thùng đẩy được, phía sau là sàn trống an toàn.
- Phân biệt thùng đẩy được bằng loại khối `Box_Movable`, đối chiếu lưới sống.
- Giữ hướng đẩy, theo dõi ô cũ chuyển 2 → 0 và ô mới 0 → 2.
- Nếu nguy hiểm xuất hiện thì hủy đẩy, đọc lại bàn ngay vì thùng có thể đã dịch.
- Không đẩy được thì thử hướng hợp lệ khác. Không húc mãi một thùng.

### 5.6. Kính soi

Trước hết kiểm tra bộ nhớ có chứa sẵn đồ trong thùng hay không.

- Có đầy đủ thì bỏ Kính soi và Radar.
- Không có thì dùng Kính ngay đầu trận khi đủ điều kiện an toàn và có Kính.
- Kiểm tra vùng `gốc + 0x7bd418`, hiện mới là ứng viên chứa kết quả soi.
- Kính theo số đo cũ soi vùng 5 × 5 quanh vị trí sử dụng. Nhớ món tới khi thùng vỡ.
- Ngoài vùng soi vẫn là chưa biết.
- Nếu phải mở V thì cần đọc được trạng thái bảng, ô đang chọn và món trước khi dùng. Tuyệt đối không bấm mò, tránh dùng nhầm khiên.

---

## 6. Những số phải đo trước khi viết não

Đo trên **game thật, đúng HLM36 và Thuyền Chiến 15**. Giai đoạn đầu chỉ làm bộ ghi và bộ đo. Những phép thử có phím thực hiện sau khi phương án được duyệt.

| Cần đo | Hiện biết | Cách đo bằng bộ nhớ |
|---|---|---|
| Thời gian đọc đầy đủ | Chưa biết | Ghi giờ bắt đầu/kết thúc mỗi mẫu, thống kê trung vị, p95, p99 và lần chậm nhất |
| Nhịp game cập nhật vị trí | Chưa biết | Đếm khoảng cách thời gian giữa các lần `x, y` thay đổi khi chạy thẳng |
| Tốc độ từng nấc 6–10 | Chưa biết px/s | Chia quãng đường chạy thẳng cho thời gian, nhóm theo trường tốc |
| Tốc lúc vừa chạy, vừa đổi hướng | Chưa biết | Theo dõi vận tốc từng mẫu trước và sau đổi hướng |
| Trễ phím hướng | Chưa biết | Từ giờ gửi phím tới lần đầu hướng và vị trí đổi đúng |
| Quãng trượt | Chưa biết | Đo số px đi tiếp theo hướng cũ sau khi gửi hướng mới |
| Dung sai rẽ góc | Chưa biết | Ghi độ lệch tâm lúc rẽ thành công/thất bại theo tốc và hướng |
| Hai phím giữ chồng nhau | Chưa biết | Đổi thứ tự nhấn/nhả, xem hướng thật và quãng đường hai trục |
| Biên lắc trong một ô | Chưa biết | Đo quãng đảo chiều lớn nhất vẫn giữ chân trong ô |
| Trễ Space → bóng hiện | Chưa biết | Ghép thời gian Space với ID bóng mới trong bộ nhớ |
| Ô bóng rơi khi chạy | Chưa biết | So vị trí chân lúc gửi, lúc bóng hiện và ô bóng thật |
| Khoảng cách tối thiểu giữa hai Space | Chưa biết | Khi đủ suất, đo khoảng gửi và số ID bóng thực sự xuất hiện |
| Quyền rời bóng vừa đặt | Có cờ `sk` | Theo dõi chân, cờ chủ đứng trên bóng và lúc ô bóng bắt đầu chặn |
| Giờ nổ bóng thường | Khoảng 2,93 s | Đo lại từ mẫu xuất hiện tới tâm tia, loại các quả bị kích |
| Độ trễ nổ dây chuyền | Chưa biết | So giờ tia A tới ô B với giờ tâm B xuất hiện |
| Tốc độ lan tia | Chưa biết | So giờ xuất hiện của tâm, thân và đầu tia theo khoảng cách |
| Thời gian tia gây dame | Tia tồn tại khoảng 0,63–0,65 s | Ghép thời gian tia còn lại với các lần chạm và cờ trúng trong trận thật |
| Biên thân trúng tia | Chưa biết | Ghi khoảng cách chân tới ranh ô ở các ca trúng/thoát, tách bốn hướng và trạng thái đi/đứng |
| Đứng nửa ô | Chưa biết dung sai | So các ca ở sát ranh, tia một phía, loại lúc đang bất tử hoặc được khiên che |
| Tầm bóng đã đặt sau nhặt Nước | Chưa biết | Đo tia đơn của bóng đặt trước khi chỉ số Nước tăng |
| Tầm đầu và trần từng máy | Chưa biết | Ghép chủ chắc chắn, đồ nhặt và nhánh tia không bị chắn |
| Thùng vỡ và tia sau xuyên qua | Chưa biết thời điểm | So giờ lưới đổi 2 → 0 với tia của các quả nổ liên tiếp |
| Thời gian đẩy thùng | Chưa biết trên bộ nhớ | Từ lúc chân chạm thùng tới khi lưới và tọa độ khối đổi |
| Mã Kim, Kính, Quỷ đỏ và trần Kim | Chưa biết | Ghép mã món mất với thay đổi số vật phẩm, tốc và hiệu ứng |
| Đồ trong thùng, trạng thái V | Chưa xác nhận | So dữ liệu trước, trong, sau soi và món thật khi thùng vỡ |
| Dấu hiệu AUTO, pet, Kim cứu | Chưa đủ | Ghép cờ nhốt, khiên, bất tử, số món giảm và thời điểm chạm tia |

Mỗi phép đo phải lưu số mẫu, khoảng dao động và trường hợp bất thường. Số đo cũ bằng ảnh chỉ dùng tham khảo.

**Ba nhóm cần ưu tiên trước:** tốc và phím, thân trúng tia, dấu hiệu dính dame. Thiếu một trong ba thì chưa thể kết luận bot né tốt.

---

## 7. Ghi trận và tự tìm nguyên nhân dính dame

### 7.1. Ghi mỗi nhịp

- Đồng hồ máy, đồng hồ trận, thời gian đọc, tuổi dữ liệu và mẫu lỗi.
- Toàn bộ trạng thái bộ nhớ đã đọc của người chơi, lưới, bóng, tia, đồ.
- Lịch sử từng bóng, chủ dự đoán, tầm, giờ nổ và dây chuyền.
- Vị trí thật, hướng, tốc, phím đang giữ, thời điểm nhấn và nhả.
- Việc đang làm, các đường đã xét, lý do chọn hoặc bác, đường rút và thời gian dư.
- Sự kiện đặt, nhặt, đẩy, trượt góc, nuốt phím, mất dữ liệu.
- Phiên bản não và bộ thông số dùng trong trận.

Ghi theo thứ tự thời gian, có số thứ tự mẫu để phát hiện thiếu dữ liệu. Ghi chậm không được làm chậm điều khiển.

### 7.2. Đếm dame

Tính một lần dính khi có bằng chứng khiên tự động kích hoạt, bị nhốt, pet cứu, Kim cứu hoặc gục do tia.

- Một lần chạm rồi bị nhốt, dùng Kim và thoát chỉ tính một dame.
- Khiên tự động x2 thực sự tiêu hai lượt thì tính hai dame.
- Superman tăng chỉ số không tự chứng minh vừa dính.
- Đi vào tia lúc đang được bảo vệ ghi riêng là lỗi né.
- Chưa đủ bằng chứng thì ghi **nghi dính**, không tự cho trận đạt.

### 7.3. Script phân tích sau trận

Với mỗi lần dính, script lần ngược bản ghi để trả lời:

1. Bóng nào gây ra, của ai, nổ riêng hay dây chuyền?
2. Não thấy bóng từ khi nào, dự đoán tầm và giờ nổ bao nhiêu?
3. Tia thật khác dự đoán ở đâu?
4. Bước cuối cùng còn đường thoát là lúc nào?
5. Khi đó lẽ ra phải chạy hướng nào, qua ô nào, dư bao nhiêu thời gian?
6. Não chọn sai, điều khiển sai hay hết đường từ trước?
7. Nếu hết đường thì quyết định nào trước đó khiến mình bị khóa?

Tính lại hai lượt trên dữ liệu trận thật: một lượt chỉ dùng thông tin đã biết lúc quyết định, một lượt đối chiếu với tia thực xuất hiện sau đó. Không dựng game giả lập.

**Mẫu kết quả mong muốn:**

```text
DAME — thời điểm, vị trí, hình thức được cứu
Bóng gây ra — ID, chủ, ô đặt, giờ thấy đầu
Dự đoán — giờ nổ, tầm, đường tia
Thực tế — giờ nổ, tầm, ô trúng
Cơ hội cuối — thời điểm và đường còn đi được
Lỗi chính — dự đoán / chọn đường / phím / dữ liệu
Cần sửa — điều kiện cụ thể
```

Nếu không xác định được một bóng duy nhất thì liệt kê các bóng khả dĩ, không đoán bừa.

### 7.4. Cửa sổ NÃO

| Hiển thị | Ý nghĩa |
|---|---|
| Đỏ đậm | Tia đang tồn tại |
| Đỏ nhạt | Ô sắp nguy hiểm, hiện số giây còn lại |
| Cam | Tầm hoặc giờ nổ chưa chắc |
| Xanh lá | Đường đang định chạy |
| Xanh dương | Đường rút sau khi đặt bóng |
| Vàng | Ô định đặt, thùng mục tiêu và món cần lấy |
| Tím | Món cấm |
| Vòng quanh nhân vật | Vị trí chân và biên thân đang tính |

Bên cạnh bàn hiện chỉ số mình, số bóng đang đặt, suất còn lại, tầm từng máy, tốc độ đọc, độ trễ và phím đang giữ.

Dưới cùng có log ngắn như:

```text
NÉ       Bóng máy sắp nối, chạy lên rồi trái
FARM     Đặt khi chạy, phá thêm hai thùng
NHẶT     Ultra còn cần, đường rút an toàn
BỎ ĐẶT   Quả mới khóa đường về
CẢNH BÁO Chưa xác định được tuổi bóng
```

---

## 8. Kế hoạch làm từng bước

Mỗi bước đều thử **không gửi phím trước** bằng cách theo dõi trận thật hoặc đọc lại bản ghi bộ nhớ thật. Không dùng giả lập để tuyên bố đạt.

| Bước | Làm gì | Thử không bấm trước | Chỉ số xong đề xuất |
|---|---|---|---|
| 1 | Gộp bộ đọc, ghi trận | Theo dõi trận thật | Đủ bàn, 5 người, đồng hồ, không nhận nhầm trận cũ, mọi mẫu lỗi được phát hiện |
| 2 | Cửa sổ NÃO | Vẽ từ dữ liệu đọc | Bàn và sự kiện thay đổi đúng theo từng mẫu, không làm chậm bộ đọc |
| 3 | Đo cơ chế | Phân tích các đoạn di chuyển và nổ có sẵn | Có bảng tốc, trễ, góc rẽ, thân và giờ nổ kèm sai số |
| 4 | Đếm dame | Đọc lại các ca nhốt, khiên, cứu | Mọi ca đều được đếm đúng hoặc đánh dấu nghi, không đếm trùng |
| 5 | Lịch nguy hiểm | So dự đoán trước nổ với tia thật | 0 ô tia bị bỏ sót từ bóng đã biết trong tập kiểm, báo riêng bóng xuất hiện muộn |
| 6 | Học tầm máy | Theo dõi từng ID và đồ mất | Không thu hẹp tầm sai ở các vụ nổ đo được |
| 7 | Tìm đường né | Vẽ đường đề xuất, kiểm với lịch tia | Không đề xuất bước chạm khoảng nguy, mọi đường được chọn có lối rút |
| 8 | Điều khiển hướng | Ghi lệnh dự kiến và thứ tự nhấn/nhả | 0 lần tự ý nhả hết, sau đó thử thật và đo trượt góc |
| 9 | Né thật | Kiểm trước các quyết định trên bản ghi | Không khiên tay, không chủ động vào tia, mọi lần dính có báo cáo |
| 10 | Farm một quả, đẩy thùng | Vẽ ô đặt và đường rút | Mọi lệnh đặt có đường thoát, đối chiếu được bóng thật và thùng vỡ |
| 11 | Farm nhiều quả, nhặt đồ | Kiểm đường sau từng quả dự kiến | 0 sai thứ tự ưu tiên, 0 nhặt cấm, không giữ suất khi có cơ hội đặt an toàn |
| 12 | Ghép toàn bộ | Đọc lại toàn bộ ca từng thất bại | **0 dame trong 10 trận liên tiếp** |

### Chỉ số theo dõi mỗi lô

- Tổng dame, thời điểm dame đầu, số lần vào tia.
- Số lần mất đường thoát và nguyên nhân.
- Số lần tự ý nhả hết hướng, khựng không lý do, trượt góc.
- Thời gian từ cơ hội đặt an toàn đầu tiên tới quả đầu.
- Bóng đặt thành công, đặt lệch, đặt hụt, số suất bị bỏ phí.
- Thùng mới phá được, số cơ hội đặt nhiều quả và số lần tận dụng.
- Món đúng đã nhặt, món cần bị bỏ lỡ, món cấm đã chạm.
- Khoảng trống dữ liệu và độ trễ lớn nhất.

**Mỗi lô đúng 2 trận HLM36.** Phân tích và sửa sau lô theo `CHOT.md`, không tự chạy lặp nhiều lô khi chưa sửa gì.

Không bỏ trận xấu khỏi chuỗi. Trận thiếu dữ liệu hoặc còn ca nghi chưa giải quyết không được tính là trận sạch.

---

## 9. Rủi ro lớn nhất

| Rủi ro | Cách xử lý |
|---|---|
| Đọc được bàn nhưng game phản hồi phím chậm | Đo độ trễ và tính vị trí lúc phím có hiệu lực |
| Gán nhầm chủ bóng, đo thiếu tầm máy | Giữ nhiều chủ khả dĩ, chưa chắc thì tính dài |
| Tính tầm quá dài làm bot tự kẹt | Học từng máy, đo số đường bị loại oan bằng tia thật, không tự giảm an toàn |
| Bóng xuất hiện muộn hoặc bị đá | Giữ tuổi theo ID, coi bóng không biết tuổi có thể nổ ngay |
| Đặt bóng đúng ý nhưng sai ô | Đo ô rơi khi chạy, kiểm khoảng vị trí và xác nhận bằng ID mới |
| Chưa đọc được số Kim, pet hoặc khiên đã tiêu | Dò thêm trường bộ nhớ, giữ ca nghi, chưa công nhận 0 dame |
| Chỉ lo né dẫn tới farm chậm | Thống kê cơ hội farm an toàn bị bỏ lỡ trong toàn trận |
| Game cập nhật làm đổi địa chỉ | Kiểm cấu trúc và giá trị trước khi cho phép điều khiển |

Theo tôi, lỗi khó nhất sẽ là **biết bóng sắp nổ nhưng đã chọn vị trí không còn đường ra**, tiếp theo là **tính đúng đường nhưng phím rẽ muộn**. Vì vậy hai phần này phải được kiểm riêng, ngay từ trước khi ghép farm.

## 10. Câu hỏi người chơi duyệt

Chỉ còn ba điểm về cách chơi và cách nghiệm thu chưa được quy định rõ. Phương án tôi đề xuất được in đậm.

**1. Khoảng cách 7 ô để ưu tiên nhặt đồ tính thế nào?**

- **A. Số bước thực tế theo đường đi an toàn ngắn nhất.**
- B. Khoảng cách ngang cộng dọc, kể cả phải vòng thùng.

**2. Khi hai món cùng mức ưu tiên đều lấy được, chọn món nào trước?**

- **A. Món lấy nhanh hơn và có đường rút tốt hơn.**
- B. Món có nguy cơ bị máy lấy mất trước.
- C. Món giúp tăng sức farm nhiều hơn.

**3. Chuỗi 10 trận sạch có cần cùng một phiên bản não không?**

- **A. Cần cùng một phiên bản. Khi đã ổn, duyệt riêng đợt nghiệm thu 10 trận, vẫn phân tích sau từng 2 trận.**
- B. Cộng dồn 10 trận sạch liên tiếp qua các phiên bản sửa sau từng lô.

---

**Đề nghị duyệt hướng làm:** một bộ tính nguy hiểm chung, một bộ tìm đường chung và một bộ điều khiển phím chung. Né, farm, nhặt đồ đều dùng ba phần này. Khi đạt 10 trận sạch mới mở thêm chiến thuật săn Dark Hero và Super Fighter.

*Đây là bản thiết kế dựa trên tài liệu và mã đọc bộ nhớ hiện có. Chưa chạy game, chưa đo thêm, chưa viết code và chưa thay đổi tệp dự án.*