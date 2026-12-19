> **SỬA 18/12 ~22h (CHOT mục 5, thắng mọi chỗ trái trong bản này):** ĐƯỢC đi qua ô sẽ nổ khi chắc ra kịp trước giờ nổ sớm nhất
> và còn đường trú sau đó. Chỗ nào dưới đây ghi "cấm từ vùng sạch" / "dù còn lâu mới nổ" là bản cũ.

# THIẾT KẾ NÃO BOT SẶC NƯỚC ONLINE
**Bản tổng hợp Claude + Codex A + Codex B · 18/12/2026 · Chờ duyệt**

# PHẦN 1 — CHO NGƯỜI CHƠI DUYỆT

## 1. Mục tiêu

- **BLUEE · Siêu Lucy · Thuyền Chiến 15 · Đấu trường · 4 máy Cực khó.**
- Tập né, chạy, farm và nhặt đồ. Chưa đánh máy, không dùng khiên tay.
- Đạt **0 lần dính dame trong 10 trận liên tiếp**, kể cả khiên tự động, pet hoặc Kim cứu.
- Xong mới chuyển sang săn Dark Hero và Super Fighter.

## 2. Bot nhìn thấy gì?

- Đọc trực tiếp bộ nhớ game, chỉ đọc, không sửa giá trị, không cần nhìn ảnh.
- Biết chính xác vị trí mình, từng máy, tường, thùng, bóng, tia nước và đồ rơi.
- Biết chỉ số mình, bóng nào vừa xuất hiện, bóng nào bị đá, tia nào chưa tan.
- Đầu trận dùng Kính soi để biết thùng quanh mình chứa gì, ưu tiên phá thùng có món cần.

## 3. Bot nghĩ theo thứ tự nào?

1. **NÉ**, luôn giữ sẵn đường thoát.
2. **Ultra = Kim = Quỷ đỏ**, còn cần thì xa mấy cũng lấy.
3. **Bóng = Nước = Giày** còn cần trong 7 ô.
4. **FARM** phá thùng.
5. Món cần ở xa hơn 7 ô.
6. Hết việc thì chạy ra chỗ vắng, rộng, nhiều đường thoát.

## 4. Né và chạy ra sao?

- Mỗi quả bóng vừa xuất hiện, bot tính ngay những ô sẽ nổ, kể cả nổ dây chuyền và thùng vỡ mở đường cho tia sau.
- Đang ở chỗ sạch thì **không bước vào ô có hoặc sẽ có tia**, dù còn lâu mới nổ.
- Nếu bóng mới đặt khiến mình nằm trong vùng nguy thì lập tức rút ra trước khi nổ.
- Tia còn trên ô thì vẫn cấm vào. Tia tan hẳn mới được đi.
- Trước mỗi bước đi và mỗi lần đặt bóng, bot phải tìm được chỗ trú qua hết các đợt nổ đã biết.
- **Luôn giữ phím hướng.** Rẽ thì bấm hướng mới trước, nhả hướng cũ sau. Đặt bóng vẫn chạy.
- Cần trú thì ép tường chắc. Không có tường thì lắc trong một ô. Nửa ô chỉ dùng để cứu nguy cuối cùng.
- Chủ động tránh chỗ đông máy, nhiều bóng cùng hàng hoặc cột và ngõ cụt.

## 5. Biết tầm bóng máy bằng cách nào?

- **Mới phát hiện:** bật Radar có thể đọc được tầm từng quả bóng, kể cả bóng máy. Cần kiểm trong trận thật.
- Nếu đúng thì dùng tầm của từng quả. Không phải đoán máy nào đã đặt quả đó mới né được.
- Không có Radar hoặc số đọc chưa đáng tin thì tính dài tới vật cản, đồng thời học riêng từng máy qua Nước, Ultra và tia thật.
- Máy vừa nhặt Nước thì tính cả bóng đã đặt có thể dài thêm.

## 6. Farm và nhặt đồ ra sao?

- Còn thùng thì luôn tìm cách farm. Chạy ngang chỗ đặt tốt là đặt ngay, không dừng.
- Có bao nhiêu suất thì tận dụng hết nếu phá thêm được thùng và vẫn thoát được. Thùng lẻ một quả.
- Trong hốc chỉ cần **một ô trú tới kịp** là đủ đặt. Bị kín thì tìm thùng đẩy được để mở đường.
- Món đầy coi như sàn. Kính soi chỉ nhặt tiện đường. Tránh hẳn món cấm và món lạ.
- Có Quỷ đỏ thì tránh đá bóng ngoài ý muốn.

## 7. Cửa sổ NÃO và cách biết đã xong

- Hiện bàn thật, ô đỏ sắp nổ, tia đang cháy, tầm từng máy, đường chạy, đường rút và chỗ định đặt bóng.
- Hiện việc đang làm, lý do chọn hoặc bỏ đặt, phím đang giữ, số dame và số trận sạch liên tiếp.
- Mỗi lần dính đều tự chỉ ra bóng nào, bot đã biết chưa, lẽ ra phải đi đâu.
- Mỗi lô 2 trận rồi phân tích. Phải vừa né sạch vừa chạy và farm thật.

## 8. Năm câu cần duyệt

**1. Nếu Radar đọc đúng tầm bóng máy thì dùng thế nào?**  
A. **(Khuyên)** Duy trì suốt trận khi còn Radar. · B. Chỉ dùng khi sân bắt đầu nhiều bóng. · C. Không dùng, tự học tầm.

**2. Khoảng cách 7 ô tính thế nào?**  
A. **(Khuyên)** Theo đường an toàn ngắn nhất thực sự đi được. · B. Cộng khoảng cách ngang và dọc, kể cả phải đi vòng.

**3. Hai món cùng ưu tiên thì lấy món nào trước?**  
A. **(Khuyên)** Món tới nhanh hơn, đường rút tốt hơn. · B. Món dễ bị máy tranh mất. · C. Món giúp farm nhanh hơn.

**4. Có cần đặt mức farm tối thiểu để công nhận trận sạch?**  
A. **(Khuyên)** Đo một lô farm thật rồi chốt mức. · B. Chỉ cần không bỏ cơ hội đặt an toàn. · C. Chỉ xét dame.

**5. Khi một bản đã ổn, có cho phép chạy nghiệm thu tiếp mà không sửa sau mỗi lô sạch không?**  
A. **(Khuyên)** Có, giữ nguyên bản tới đủ 10 trận, vẫn phân tích từng lô 2 trận. · B. Không, giữ nguyên luật hiện tại và cộng chuỗi qua các lần sửa.

---

# PHẦN 2 — CHO NGƯỜI VIẾT CODE

## 1. Kết luận chung và lựa chọn thiết kế

`Bot_auto/CHOT.md` có ưu tiên cao nhất. Dùng BLUEE và Siêu Lucy thay thông tin HLM36 trong cả ba bản cũ.

**Cả ba bản thống nhất:**

- Viết mới toàn bộ não, dùng bộ đọc `Bot_auto/bo_nho/`, không lấy code não hoặc nhận diện của `train/`.
- Một nguồn dữ liệu chung, một bản đồ nguy hiểm, một bộ tìm đường và một cửa an toàn cho mọi hành động.
- Theo dõi từng bóng từ khi xuất hiện tới khi tia cuối cùng tan, xét dây chuyền và thay đổi địa hình.
- Xét toàn bộ thân và quãng di chuyển, giữ đường rút trước khi quyết định.
- Điều khiển theo vị trí thực, nối phím liên tục, đặt bóng khi chạy.
- Ghi mọi nhịp, tự phân tích dame, kiểm bằng trận thật. Không dựng sân giả lập.
- Không dùng AI chơi trực tiếp. Ngoài trận được dùng công cụ dựng phòng và đăng nhập theo CHOT.

**Những chỗ khác nhau được chọn như sau.**

| Vấn đề | Phương án chọn và lý do |
|---|---|
| Một vòng lặp hay nhiều luồng điều khiển | Một vòng đọc → tính → gửi phím. Dễ kiểm thứ tự và tránh gửi lệnh từ dữ liệu cũ. Chỉ tách khi đo thấy không kịp. |
| 50 hay 60 nhịp/giây | Chưa chốt tần số. Đo trọn vòng rồi chọn nhịp ổn định đáp ứng độ trễ thực tế. |
| Chạy cắt qua ô sẽ nổ | Cấm từ vùng sạch theo CHOT. Chỉ cho phép rút khỏi vùng nguy đã bao lấy mình. |
| Hết đường có giảm biên không | Không giảm biên, không tự thu ngắn tầm máy. Ghi hết đường và dùng cách cứu nguy cuối cùng. |
| Học tầm hay dùng Radar | Ưu tiên Radar sau kiểm chứng từng bóng. Khi thiếu dữ liệu dùng giả định dài và học ngầm. |
| Chọn điểm farm bằng điểm số hay thứ tự | So lần lượt món cần, thùng mới, thời gian tới và đường rút. Dễ giải thích, không cần trọng số tự đặt. |
| Ép vào thùng để trú | Chỉ ép tường cứng hoặc mép bàn chắc chắn. Thùng có thể dịch hoặc vỡ. |
| Ghi chậm thì bỏ mẫu | Không âm thầm bỏ. Đánh dấu mọi khoảng thiếu, trận thiếu bằng chứng không được chứng nhận sạch. |
| Đo bằng cách cố tình dính | Trước hết lấy từ trận thật đã ghi. Nếu vẫn thiếu thì xin duyệt riêng phép đo có chủ đích. |
| Nghiệm thu qua nhiều bản | Đề xuất cùng một bản. Chưa duyệt câu 5 thì giữ nguyên luật mỗi lô 2 trận, không tự lặp lô chưa sửa. |

## 2. Kiến trúc trong `Bot_auto/nao/`

```text
Bộ nhớ game → doc → ban → nguy → viec ↔ duong → cua → phim
                     │       │       │           │       │
                     └───────┴───────┴───────────┴───────┘
                                     ↓
                         ghi → bản ghi → mo_xe
                                     ↓
                                  cua_so
```

| File | Đầu vào → đầu ra |
|---|---|
| `chay.py` | PID, chế độ, thông số → điều phối vòng lặp và vòng đời trận |
| `kieu.py` | Khai báo cấu trúc dữ liệu dùng chung |
| `doc.py` | Bộ đọc `bo_nho/` → `Mau` đã kiểm, thời gian đọc và lỗi |
| `ban.py` | `Mau` + lịch sử → `Ban`, bóng, suất, thùng, đồ và trạng thái người |
| `tam.py` | Radar, bóng, tia, đồ mất → tầm từng bóng, hồ sơ từng máy và độ tin cậy |
| `nguy.py` | `Ban` + bóng dự kiến → `LichNguy` của từng ô |
| `duong.py` | `Ban` + `LichNguy` + vị trí → đường đi, đường rút, giờ tới và giờ dư |
| `viec.py` | Bàn + đường tới được → các việc theo đúng thứ tự CHOT |
| `cua.py` | Việc + lệnh dự kiến → duyệt hoặc bác, lý do và đường lui |
| `phim.py` | Lệnh đã duyệt → sự kiện nhấn/nhả, xác nhận phản hồi |
| `vat_pham.py` | Ô vật phẩm, số lượng, hiệu lực → đề nghị dùng Kính hoặc Radar |
| `ghi.py` | Mọi mẫu và sự kiện → bản ghi nén theo trận |
| `mo_xe.py` | Bản ghi → báo cáo dame, dự báo sai, lỗi điều khiển và farm |
| `cua_so.py` | Bản sao trạng thái mới nhất → cửa sổ NÃO |
| `so_do.json` | Hằng số, đơn vị, nguồn, ngày đo, phiên bản game và sai số |

Một tiến trình não cho một game, một khách đọc socket duy nhất. Gom các lần đọc, không quét bộ nhớ trong lúc chơi.
Ghi trận chạy nền. Cửa sổ chạy riêng, không mở socket game, không làm chậm vòng điều khiển.
Mỗi quyết định gắn số thứ tự mẫu. Lệnh quá hạn phải bị bác trước khi gửi.
Chế độ `CHI_XEM` không khởi tạo bộ gửi phím hoặc chuột.

## 3. Đọc dữ liệu và dựng bàn

### 3.1. Các trường cần dùng

Địa chỉ dưới đây tính từ gốc game Mac 3.0.1, trừ các trường ghi rõ thuộc người hoặc bóng.

| Dữ liệu | Địa chỉ hoặc trường | Nguồn |
|---|---|---|
| Lưới sống | `0x7bb3f0` | BONG_BAN |
| Người, bóng, tia, đồ | `0x7bb408`, `0x7bb420`, `0x7bb438`, `0x7bb450` | BONG_BAN |
| Giờ trận, giờ còn lại | `0x7bb540`, `0x7bb548` | BONG_BAN |
| ID mình | `0x7bce60` | NHAN_VAT |
| Tên và danh sách khối | `0x7bb620`, `0x7bb650` | BONG_BAN |
| Chân, vị trí thứ hai | Người `+0x78/+0x7c`, `+0x80/+0x84` | NHAN_VAT |
| Nhốt, sống, gục, bất tử, khiên | Người `+0xa1/+0xa2/+0xa3/+0xa6/+0xa7` | NHAN_VAT |
| Bóng tối đa, Nước, Tốc | Người `+0xac/+0xb0/+0xb4` | NHAN_VAT |
| Superman, Radar còn lại, khiên còn lại | Người `+0xd7/+0xd8/+0xdc` | NHAN_VAT, DO_THEM |
| ID bóng, đang bay, đích bay | Bóng `+0x48`, `+0x14`, `+0x18/+0x1c` | BONG_BAN |
| Kiểu bóng, quyền đứng trên bóng, tầm | Bóng `+0x30`, `+0x50`, `+0x78` | DO_THEM |
| Kết quả Kính, lúc hết hiệu lực | `0x7bd418`, `0x7bc4c8` | DO_THEM |
| Màn hình, kết quả trận, giờ nhận trạng thái | `0x7bc3fc`, `0x7bb54c`, `0x7bc4a0` | DO_THEM |
| Chế độ, mã map, kiểu bóng theo người | `0x7bb3d8`, `0x7bb698`, `0x7bb498` | DO_THEM |
| Ô vật phẩm, số lượng còn lại | `0x7bd430`, `0x7bcb30` | DO_THEM |

Các trường mới trong `DO_THEM.md` được tìm bằng phân tích mã chương trình. Hành vi trong trận còn phải kiểm.

**Sửa cách hiểu cũ:** bóng `+0x50` cho biết ID mình có trong danh sách `st`, không dùng để xác định chủ bóng. `+0x88` chưa đủ căn cứ xác định chủ. Bỏ `+0x2c`.

### 3.2. Kiểm từng mẫu

- Đọc giờ máy đơn điệu trước và sau lượt đọc, giờ trận, thời điểm nhận trạng thái và số thứ tự mẫu.
- Đọc lại tiêu đề các vector. Lưới phải đọc hai lần giống nhau, đủ 13 hàng × 15 cột, chỉ có 0/1/2.
- Nhận mình bằng ID. Giữ tọa độ số thực, không làm tròn khi tính đường.
- Kiểm đúng BLUEE, Siêu Lucy, map, chế độ, 4 máy Cực khó trước khi điều khiển.
- Đối chiếu cờ màn hình, kết quả và đồng hồ trận. Trận mới xóa lịch bóng, máy, thùng đã soi và lệnh chờ.
- Lỗi mẫu thì đọc lại ngay. Không dùng dữ liệu lỗi để xác nhận tia tan, bóng mất hoặc món đã nhặt.
- Dữ liệu cũ thì khóa Space và vật phẩm, chỉ dùng đoạn rút còn bảo đảm từ mẫu tốt cuối. Mất bảo đảm thì báo lỗi, ưu tiên giữ vị trí an toàn.
- Sai cấu trúc hoặc bản game không tương thích thì chỉ xem.

## 4. Tầm bóng và đồ trong thùng

### 4.1. Radar và tầm từng bóng

Thứ tự xử lý:

1. Kiểm `rad` của mình và `pw` từng bóng trước, trong, sau Radar, gồm bóng máy và bóng đã đặt trước lúc bật.
2. So `pw` với tia thật đã lan hết, tách nhánh không bị chắn, nhánh bị chắn và dây chuyền.
3. Khi xác nhận đúng mới dùng `pw` hợp lệ của từng quả để né. Vẫn theo dõi thay đổi sau nhặt Nước.
4. Radar hết, `pw` bằng 0, thiếu, mâu thuẫn hoặc chưa kiểm thì dùng phương án dự phòng ngay.
5. Nếu đã bật mà phát hiện một lần dự đoán thiếu tầm thì khóa việc thu hẹp tầm bằng nguồn đó và báo lỗi.

Không dùng `power = 0` của máy làm tầm thật. Không lấy trần Nước 8 của BLUEE áp cho máy.

### 4.2. Học tầm dự phòng

- Mỗi máy lưu ID, Nước có thể đã nhặt, Ultra, tầm từng quan sát, tầm dùng để né và lịch sử thiếu dữ liệu.
- Gán chủ theo vị trí lúc bóng hiện, đường di chuyển, Space của mình và kiểu bóng nếu đã kiểm phân biệt được.
- Không chắc chủ thì giữ nhiều ứng viên. Không chắc tầm thì tính dài tới vật cản hoặc mép bàn.
- Nước biến mất dưới chân máy, không bay, không lẫn tia và không tranh thì ghi tăng một nấc. Tranh chấp thì giữ khả năng tăng cho mọi máy liên quan.
- Ultra, Superman hoặc mất mẫu có thể làm sai lịch nhặt thì quay về tầm dài.
- Chỉ học tầm chính xác từ tia đơn có chủ đủ chắc, đầu tia tự nhiên và phía sau còn sàn. Tia bị chắn chỉ cho giới hạn dưới.
- Tầm học chạy ngầm để so với thực tế. Chưa chứng minh được giới hạn trên đáng tin thì không dùng để thu ngắn vùng né.
- Nhặt Nước hoặc Ultra thì tính lại cả bóng đã đặt của mình và máy, giữ khả năng dài hơn cho tới khi kiểm được cơ chế thật.

### 4.3. Kính soi

`DO_THEM.md` cho thấy đồ ẩn chỉ đến qua gói `scan`. Phương án hiện tại là dùng Kính đầu trận khi an toàn và có Kính.

- Kiểm dữ liệu trước khi soi, sau khi soi và khi thùng vỡ. Đối chiếu `(cột, hàng, mã món)` với món rơi thật.
- `0x7bd418` có thể giữ dữ liệu từ trận trước. Chỉ nhận kết quả mới xác định thuộc trận hiện tại.
- Chỉ gắn món với ô còn là thùng trên lưới sống. Thùng dịch mà không theo dõi chắc được thì bỏ thông tin món.
- Nhớ kết quả đã xác nhận tới khi thùng vỡ. Ngoài vùng soi là chưa biết.
- Nếu sau này xác nhận có đủ đồ ẩn từ đầu trận thì bỏ Kính và Radar theo CHOT mục 6.
- Chỉ dùng vật phẩm khi biết đúng ô, phím và số lượng. Nếu cần bảng V thì phải đọc được trạng thái chọn món. Không bấm mò.

## 5. Bản đồ nguy hiểm theo thời gian

`LichNguy[c,r]` chứa nhiều khoảng `[sớm, muộn]`, ID bóng nguồn, chuỗi kích nổ, loại nguy và độ chắc chắn.

### 5.1. Giờ nổ

Gọi `a` là lần đọc tốt cuối chưa có bóng, `b` là lần đầu thấy bóng. Dùng cùng hệ thời gian sau khi đồng bộ.

```text
dự_kiến    = b + 2,93 s
nổ_sớm     = a + 2,90 s − biên_nổ
nổ_muộn    = b + 2,98 s + biên_nổ
hết_nguy   = nổ_muộn + trễ_lan_tới_ô + thời_gian_tia + biên_tan
```

Các số trên là khoảng quan sát ở Xứ Kẹo 6, chưa phải giới hạn tuyệt đối trên Thuyền Chiến 15.

- Bóng có sẵn khi bắt đầu đọc hoặc mới phát hiện sau khoảng mất dữ liệu thì coi có thể nổ ngay.
- Bóng quá giờ còn hiện vẫn nguy. Bóng vừa mất chưa thấy tia vẫn giữ dự báo.
- Tia thật được thêm trực tiếp theo từng ô và giây còn lại. Không xóa bằng một mốc chung cho cả hàng.
- Chưa đo trễ lan thì lấy nguy từ lúc nguồn nổ sớm nhất. Chưa có căn cứ xác nhận tia cuối đã tan thì chưa mở đường.
- Bóng bị đá hoặc bay giữ ID và tuổi, xét hợp các vị trí có thể nổ trên quãng đường và ô đích.

### 5.2. Quét tia và dây chuyền

```text
khởi tạo giờ nổ riêng của mọi bóng, kể cả bóng chờ xác nhận
lặp đến khi không còn thay đổi:
    với mỗi bóng A và mỗi vị trí có thể nổ:
        thêm tâm và quét bốn hướng theo tầm né
        gặp tường cứng → dừng
        gặp thùng còn nguyên → ghi thùng bị phá, dừng trước thùng
        nếu thùng có thể đã vỡ trước hoặc cùng đợt → xét thêm nhánh đi xuyên
        nếu tia có thể chạm bóng B:
            kéo giờ nổ sớm của B về giờ tia A có thể tới
            giữ khả năng B nổ riêng nếu chưa chắc bị kích
    cập nhật thời điểm các thùng có thể vỡ
hợp các khoảng chồng nhau, giữ nguồn của từng khoảng
thêm toàn bộ tia thật đang đọc được
```

Không giới hạn số bóng nối. Khi chưa rõ tia xuyên bóng hay thứ tự nổ đồng thời thì lấy hợp những khả năng nguy.
Lưới sống quyết định ô đi được. Thùng dự đoán sắp vỡ chưa được dùng làm lối đi hoặc tường trú.

## 6. Tìm đường và cửa an toàn

### 6.1. Quy tắc

- Tìm đường theo ô × khoảng thời gian an toàn × hướng chạy. Dùng hàng đợi ưu tiên giờ đến sớm.
- Khởi đầu từ tọa độ chân thật. Mỗi cạnh xét cả quãng căn góc, trượt, thời gian nối phím và vùng thân quét qua.
- Tốc chậm dùng kiểm thoát kịp, tốc nhanh dùng kiểm vượt ranh.
- Ô có tia hoặc sẽ có tia của bóng đã biết bị cấm đi vào từ vùng sạch, kể cả khoảng trống giữa hai đợt.
- Nếu đang bị bao trong vùng dự báo nguy, chỉ xét đoạn rút cần thiết ra vùng sạch trước hạn. Không chạm tia thật, không quay lại vùng vừa thoát.
- Bóng chặn đường. Khi đang được phép đứng trên bóng thì cho rời ra, không cho quay xuyên lại.
- Ô trú phải an toàn qua hết mọi đợt đã biết, có cách giữ vị trí hoặc chạy tiếp an toàn. Một ô đạt là đủ.
- Không tính nửa ô, khiên, pet hoặc Kim thành điều kiện để duyệt đặt bóng.

### 6.2. Mã giả

```text
tim_duong(chân, giờ, hướng, bàn, lịch, chế_độ):
    đưa trạng thái đầu vào hàng đợi
    khi còn trạng thái:
        lấy trạng thái tới sớm nhất
        nếu đạt đích và còn đường trú → trả đường
        với mỗi hướng kề hoặc cách giữ vị trí hợp lệ:
            tính khoảng vị trí và thời gian toàn thân đi qua
            loại tường, thùng, bóng chặn, món cấm và tia thật
            nếu đang sạch mà bước vào vùng sẽ nổ → loại
            nếu đang rút mà không ra kịp trước hạn có biên → loại
            nếu chờ mà không ép tường hoặc lắc an toàn được → loại
            lưu trạng thái tốt hơn và đường đi tới đó
    trả không có đường

cua_an_toan(lệnh, mẫu):
    bác nếu mẫu lỗi, quá hạn hoặc thiếu thông số cần thiết
    tính quãng thân đi tới lúc có thể đổi lệnh tiếp theo
    xét cả phím đã gửi nhưng chưa có hiệu lực
    nếu có Space:
        kiểm suất và ô rơi trong toàn bộ khoảng sai số
        thêm bóng dự kiến, tính lại lịch nguy và dây chuyền
        xét cả trường hợp đặt thành công và đặt hụt
    nếu có đẩy thùng hoặc nhặt món làm đổi tốc / tầm:
        xét trạng thái trước và sau hành động
    nếu quãng đi vi phạm luật né → bác
    nếu bất kỳ khả năng nào không còn đường trú → bác
    duyệt bước đầu, lưu đường lui và thời gian dư

mỗi mẫu mới:
    cập nhật bàn và lịch nguy
    kiểm lại đường đang chạy và đường lui
    nếu đang nguy → tìm đường rút trước
    nếu đang sạch → duyệt việc theo thứ tự ưu tiên
    gửi bước đầu tiên qua cửa, tính lại ở mẫu kế
```

Nếu nhiều đường đạt thì chọn đường dư giờ, ít rẽ, nhiều lối ra và xa máy. Giữ mục tiêu cũ khi vẫn phù hợp để tránh đảo hướng liên tục.

**Hết đường:** khóa đặt bóng, tìm cách giữ thân trong phần còn sạch bằng ép tường hoặc lắc trong ô. Nửa ô chỉ là cứu nguy cuối cùng. Không lắc được mới buộc đứng yên. Ghi rõ tình trạng mất đường.

## 7. Điều khiển phím

- Trong thời gian điều khiển bình thường, tập phím hướng đang giữ không được rỗng.
- `doi_huong(mới)` thực hiện nhấn hướng mới → nhả hướng cũ. Mọi thay đổi hướng đi qua một hàm này.
- `dat_bong()` nhấn rồi nhả Space, giữ nguyên hướng chạy. Không đợi bóng hiện mới chạy.
- Tâm ô là `(40c + 20, 40r + 20)`. Tính lúc rẽ theo vận tốc, độ trễ và dung sai đo được.
- Rẽ hụt thì tính lại từ chân thật. Không giật ngược liên tục để căn tâm.
- Còn đường rộng thì tiếp tục chạy. Cần trú thì ép tường cứng hoặc mép bàn. Không có tường mới lắc.
- Bảng V chỉ dùng khi an toàn. Nếu vẫn đi được thì tiếp tục đi. Nếu có nguy thì thoát bảng theo cách đã kiểm.
- So hướng và vị trí thật với lệnh đã gửi. Loại trừ vật cản, nhốt, trượt, bảng V và trễ dữ liệu trước khi kết luận nuốt phím.
- Phím không ăn thì thử lại hoặc dùng phím phụ đã kiểm qua cửa an toàn. Lỗi kéo dài thì khóa Space, báo lỗi và xử lý ngoài trận.
- Nhả phím khi kết thúc điều khiển, gục, hết trận hoặc dừng chương trình.

## 8. Farm và nhặt đồ

### 8.1. Chọn việc

| Bậc | Việc |
|---|---|
| 1 | Né và giữ đường thoát |
| 2 | Ultra = Kim = Quỷ đỏ còn cần, mọi khoảng cách |
| 3 | Bóng = Nước = Giày còn cần trong 7 ô |
| 4 | Farm |
| 5 | Bóng = Nước = Giày còn cần ngoài 7 ô |
| 6 | Chạy ra vùng vắng, rộng và nhiều lối thoát |

Kính soi chỉ nhặt tiện đường. Cùng bậc tạm chọn đích tới nhanh hơn và có đường rút tốt hơn, chờ duyệt câu 2–3.

Mã món theo `DO_THEM.md`: `1` Bóng, `2` Nước, `3` Giày, `4` Ultra, `13` Quỷ đỏ, `41` Kim, `43` Kính soi, `54` Radar.
Mã `5` Giày đá bóng, `6` Găng, `40` Phi tiêu. Cấm các món này, thú cưỡi, quỷ tím/xanh và mọi mã chưa xác định được phép nhặt.
Mã 1–3 đã kiểm bằng thay đổi chỉ số. Các mã mới cần đối chiếu trong trận thật. Món chưa xác nhận xử lý an toàn như món lạ.
Đầy Bóng 9, Nước 8, Giày 10 thì coi món tương ứng là sàn. Bỏ Ultra khi Nước 8, Quỷ đỏ khi Giày 10. Trần Kim **CHỜ ĐO**.
Tách chỉ số Superman tạm khỏi chỉ số thường. Khi có Quỷ đỏ, tránh chạm bóng có thể bị đá và cập nhật ngay nếu bóng dịch.

### 8.2. Đặt bóng

```text
suất_còn = bóng_tối_đa − bóng_mình_đang_có − Space_chờ_xác_nhận
với mỗi ô có thể tới:
    tìm thùng đầu tiên trên mỗi hướng theo tầm chắc của mình
    bỏ thùng đã chắc chắn bị phá bởi bóng khác
    xếp theo món cần → số thùng mới → thời gian tới → đường rút
khi chạy ngang ô đặt có ích và còn suất:
    nếu cửa duyệt → Space ngay, trừ suất dự kiến, tiếp tục chạy
    nếu cửa bác → ghi lý do, nối sang việc kế tiếp
```

- Đặt ké trên đường nhặt nếu không làm mất ưu tiên hoặc đường thoát. Không giữ suất để chờ điểm đẹp hơn.
- Quả tiếp theo phải tính cùng mọi quả trước và khả năng nổ lây. Không đặt trùng cho một thùng lẻ.
- Đối chiếu Space với ID bóng mới. Lệch ô thì tính lại ngay. Đặt hụt chỉ hoàn suất sau hạn xác nhận đã đo.
- Không chắc chủ thì giữ khoảng số suất có thể còn, chỉ dùng suất chắc chắn còn.
- Hết suất thì di chuyển tới vị trí đặt kế tiếp hoặc nhặt theo ưu tiên. Không đứng chờ.
- Hốc không có ô trú thì tìm `Box_Movable` có ô sau trống và an toàn. Kiểm cả trường hợp đẩy thành công và thất bại.
- Giữ hướng đẩy tới khi lưới xác nhận ô cũ `2→0`, ô mới `0→2`. Đẩy hụt quá hạn thì đổi phương án.

## 9. Ghi trận, mổ xẻ dame và cửa sổ NÃO

### 9.1. Ghi mỗi nhịp

Ghi toàn bộ trạng thái trận đọc được, thời gian, mẫu lỗi, phiên bản não, thông số, lịch nguy, chủ và tầm dự đoán, mục tiêu, đường đi, đường rút, lệnh duyệt/bác, thời gian dư, sự kiện phím và phản hồi thật.

### 9.2. Chấm dame

- Nhốt mới, khiên tự động xanh lá kích hoạt, pet cứu, Kim cứu hoặc gục do tia đều tính.
- Một lần trúng dẫn tới nhốt rồi Kim cứu chỉ tính một dame. Khiên x2 tiêu hai lượt thật thì tính hai dame.
- Superman hoặc bất tử riêng lẻ chưa đủ chứng minh được cứu. Trường hợp chưa rõ đánh dấu nghi, không công nhận trận sạch.
- Đi vào tia khi đang được bảo vệ vẫn ghi lỗi né riêng.

### 9.3. `mo_xe.py` tự chạy sau trận

1. Ghép vị trí thân với ô tia, truy về tâm nổ, ID bóng và chuỗi kích nổ. Không chắc thì liệt kê ứng viên.
2. Xác định bot đã thấy bóng từ lúc nào, dự báo giờ, tầm và vùng tia có đúng không.
3. Lùi từng nhịp tìm lần cuối còn đường thoát bằng đúng dữ liệu bot có lúc đó.
4. In hướng, ô, thời điểm lẽ ra phải đi, thời gian dư và hướng thực tế.
5. Đối chiếu thêm với diễn biến thật sau đó để phân biệt quyết định sai với nguy hiểm chưa thể biết.
6. Phân loại lỗi đọc, tầm, giờ nổ, thân, mất đường, tự nhốt, rẽ trễ, nuốt phím, nổ lây bất ngờ hoặc chưa rõ.

Mỗi trận thống kê cả tia thật ngoài dự báo, suýt dính, đường bị loại oan, thời gian khựng, suất bỏ phí, đặt hụt, thùng phá và món nhặt.

### 9.4. Cửa sổ NÃO

- Đỏ đậm là tia thật, đỏ nhạt là vùng sẽ nổ kèm thời gian, cam là dự báo chưa chắc.
- Xanh lá là đường đi, xanh dương là đường rút, viền xanh là ô trú, vàng là ô đặt và thùng mục tiêu, dấu × là món cấm.
- Vẽ chân thật, vùng thân, từng bóng, tầm từng máy và nguồn tầm Radar hoặc tự học.
- Bên cạnh hiện chỉ số, suất, việc, phím, giờ dư, tuổi dữ liệu, dame, chuỗi sạch và nhật ký ngắn giải thích từng quyết định.

## 10. Bảng hằng số và số cần đo

Tại thời điểm tổng hợp chưa có `Bot_auto/do_dac/SO_DO.md`. Không lấy số đề xuất của ba bản làm số đo thật.

| Đại lượng | Giá trị hoặc trạng thái | Nguồn |
|---|---|---|
| Bàn và ô | 15 cột × 13 hàng, 40 px/ô | BONG_BAN, NHAN_VAT |
| Chỉ số đầu và trần | 2/2/6 và 9/8/10 | CHOT §3, NHAN_VAT |
| Mốc nhặt gần | 7 ô | CHOT §7 |
| Bóng thường | Khoảng 2,93 s, quan sát 2,90–2,98 s | BONG_BAN, Mac 3.0.1, Xứ Kẹo 6 |
| Tia mới trên từng ô | Khoảng 0,63–0,65 s còn lại | BONG_BAN |
| Đọc riêng 5 người | Khoảng 4 ms/lượt | NHAN_VAT |
| Chu kỳ theo dõi bóng được khuyến nghị | ≤ 0,1 s, cần kiểm lại | BONG_BAN |
| Tốc BLUEE cũ | Khoảng 5 ô/s, chỉ tham khảo | CO_CHE, ảnh bản 2.9.6 |
| Biên thân cũ | ±0,3 ô, giả định dự phòng, chưa phải số đo va chạm | CO_CHE |
| Radar | 30 s/cái, tối đa 6 theo tài liệu vật phẩm | DO_THEM dẫn ITEMS, hiệu lực thực CHỜ ĐO |
| Đọc trọn bàn, nhịp game, thời gian tính, tần số vẽ | CHỜ ĐO | Ghi thời gian từng công đoạn |
| Tốc thực từng nấc 6–10 và lệch vị trí mạng | CHỜ ĐO | So hai cặp tọa độ khi đi và rẽ |
| Trễ phím, quãng trượt, vùng rẽ, giữ hai hướng, biên lắc | CHỜ ĐO | Ghép sự kiện phím với đường chân |
| Trễ Space, ô rơi, khoảng đặt liên tiếp, trả suất | CHỜ ĐO | Ghép Space với ID bóng |
| Thân trúng tia, nửa ô, phạm vi chạm món | CHỜ ĐO | Ca thật theo hướng và vị trí |
| Giờ nổ tại TC15, trễ lan tia, trễ lây, lúc hết gây dame | CHỜ ĐO | Ghép bóng và từng ô tia |
| Tia xuyên bóng, thùng vỡ đồng thời, tia phá hoặc hất đồ | CHỜ ĐO | Đối chiếu lưới, bóng và đồ |
| Thời gian đẩy, quãng dịch, điều kiện đẩy | CHỜ ĐO | Lưới sống và khối |
| Tầm máy, tác động Nước lên bóng cũ, độ đúng Radar | CHỜ ĐO | `pw`, đồ nhặt và tia thật |
| Kính, mã món mới, trần Kim, bảng V, số lượng còn | CHỜ ĐO | `scan`, `slots`, `remaining`, món rơi |
| Dấu pet, Kim, khiên tiêu lượt và ngưỡng nuốt phím | CHỜ ĐO | Sự kiện và trạng thái người |
| Biên nổ, biên tan, biên di chuyển, hạn mẫu và xác nhận | CHỜ ĐO | Tổng hợp sai số thực tế |

Mỗi số đo lưu điều kiện, số mẫu, trung vị, khoảng dao động, trường hợp xấu nhất và nguồn bản ghi. Chưa đủ căn cứ thì không bật hành động phụ thuộc vào số đó.

## 11. Kế hoạch triển khai và chỉ số xong

Mọi tính năng mới đều chạy chỉ xem trước. Các chỉ số dưới đây là tiêu chí nghiệm thu đề xuất, chưa phải kết quả đã đạt.

| Bước | Làm gì | Xong khi |
|---|---|---|
| **0. CHỈ XEM** | Đọc TC15, ghi trận, vẽ bàn, tuyệt đối không gửi phím hoặc chuột | Đủ mình và 4 máy, đúng bàn, không nhận trận cũ, 0 lệnh gửi, mọi khoảng thiếu được báo |
| 1. Kiểm dữ liệu | Đo nhịp đọc, kiểm trường mới, Radar, Kính và mã món khi có sự kiện thật | Có bảng nguồn tin cậy, phân biệt rõ đã kiểm và chưa biết |
| 2. Chấm dame | Viết `mo_xe.py`, kiểm các ca cứu và gục đã ghi | Mọi ca có kết luận hoặc đánh dấu nghi, không đếm trùng |
| 3. Đo chuyển động | Sau khi được duyệt mới thực hiện phép đo cần phím trên game thật | Có tốc, trễ, vùng rẽ, quãng trôi, Space và biên cần thiết cho tính năng sắp bật |
| 4. Bản đồ nguy | Chạy dự báo không bấm, so từng ô với tia thật | 0 ô tia bị bỏ sót từ bóng đã biết trong tập kiểm, báo riêng nguồn xuất hiện muộn |
| 5. Tìm đường | Vẽ đường đi, đường rút và kết quả cửa | 0 bước duyệt từ sạch vào nguy, mọi hành động thường được duyệt đều có đường trú |
| 6. Di chuyển và né | Bật hướng, chưa farm, cho phép đẩy thùng khi đã kiểm | 0 lần tự nhả hết hướng, 0 lần chủ động vào tia, mọi ca dính có báo cáo |
| 7. Farm | Một quả rồi nhiều quả, hốc kín, đẩy thùng | 0 lần tự nhốt do lệnh đặt được duyệt, mọi quả có đối chiếu, không bỏ suất an toàn vô lý |
| 8. Nhặt và vật phẩm | Ghép đủ ưu tiên, Kính và Radar theo kết quả kiểm | 0 món cấm, 0 sai thứ tự, 0 dùng nhầm vật phẩm |
| 9. Nghiệm thu | Chơi đầy đủ trên đúng sân test | **0 dame trong 10 trận liên tiếp**, đủ bằng chứng, đạt mức farm được duyệt |

**Kỷ luật chạy thử:** mỗi lô đúng 2 trận BLUEE, tự phân tích và sửa trước khi chạy tiếp theo CHOT. Không loại trận xấu khỏi lịch sử. Trận thiếu dữ liệu hoặc còn nghi dính không được tính sạch. Ngoại lệ nghiệm thu cùng bản chỉ áp dụng nếu người dùng duyệt câu 5.

**Thứ tự ưu tiên khi sửa:** đếm dame đúng → dự báo đủ tia → giữ đường thoát → điều khiển đúng → farm nhanh → nhặt đúng. Không lấy thành tích farm bù lỗi né.

**Chốt hướng làm:** bắt đầu bằng cửa sổ NÃO chỉ xem và bộ ghi trận. Chứng minh bot đọc đúng, dự báo đúng và chỉ ra được nguyên nhân dính dame trước khi giao quyền điều khiển. Chưa chuyển sang săn boss cho tới khi hoàn thành nghiệm thu.