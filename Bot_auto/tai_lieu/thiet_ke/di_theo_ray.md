# Đi theo ray: tìm đường thẳng trên mạng đường nâng cao · bản thiết kế · 23/12/2026 (gom lại ~16:00)

Đây là bản sửa sau soi vòng 1. Chưa có quyết định cho các câu **CHỜ NGƯỜI DÙNG** ở B1, B7, B11 và A8. Bảng cắt và cách bù phím còn chờ đo. Nếu có chỗ trái nhau, theo khối “ĐI THEO ĐƯỜNG NÂNG CAO NHƯ ĐI TRÊN RAY” ở mục 3 của CHOT.md. Hàng H1–H13 tính từ trên xuống. Cột C1–C15 tính từ trái sang phải. Người dùng đã duyệt hình trong `tai_lieu/di_theo_ray_duyet.pdf`. Xem các thay đổi ở cuối tệp.

# PHẦN A. Cho người chơi (đọc phần này là đủ)

## A1. Vì sao trong hình thì thẳng mà vào trận lại bừa
Bot đang **tìm đường theo Ô**. Nó tính "đi H5C3 → H5C4 → H6C4", rồi trong từng ô mới tính "đứng lệch chỗ nào", và tính lại gần trăm lần mỗi giây. Thiếu một điều kiện là nó chạy song song ngoài đường. Sửa = viết lại phần đi, không vá tiếp.

## A2. Tìm theo RAY là gì
- Bỏ ô ra khỏi việc đi. Trên sân chỉ còn các **đường cố định** và các **giao điểm**, giống bản đồ tàu điện.
- Bot tính một tuyến, ví dụ: "chạy đường phải của C6, tới giao điểm với đường dưới của H4 thì rẽ phải, chạy tới C9". Rồi chạy đúng tuyến đó.
- **Chỉ rẽ ở giao điểm.** Giữa hai giao điểm chạy thẳng, trừ khi phía trước hết an toàn hoặc bị chặn.
- Hai tuyến dài bằng nhau: lấy tuyến ít rẽ, giữ hướng đang chạy. Đường ngang và đường dọc ưu tiên như nhau.

## A3. Mỗi ô có đúng 3 đường cố định: trái, phải, dưới
- Mép trên của ô không có đường (bạn đã tự test trong game). Đường là một vạch cố định, bot nhắm đúng vạch đó.
- **Đường trái, đường phải:** cách đường kẻ cột 3 px, nằm trong ô. Đứng đường phải của C6 thì bom rơi C6; nhích 6 px sang đường trái của C7 thì bom rơi C7. Nhích như vậy không phải là rời đường.
- **Đường dưới:** thuộc ô trên. Đứng đường dưới của H5 thì bom rơi H5. Muốn bom rơi H6 thì dùng đường trái, phải hoặc dưới của H6.
- Đường trái / phải né tia chạy theo cột của ô đó. Đường dưới né tia chạy theo hàng của ô đó.
- Ô bên kia là tường, thùng hoặc bom thì mất đường phía đó.

## A4. Khi có tia
- Một bên cháy thì cứ đi trên đường. Vừa rẽ mà còn trôi về phía lửa thì phải chọn lúc rẽ khác. Đừng lao vào góc có ba ô cháy.
- Hai bên cùng cháy thì chạy dọc đường sang đoạn khác. Ví dụ, đang đi giữa C6 và C7 mà cả H5 sắp cháy thì qua trước hoặc đợi tắt ở chỗ an toàn. **Tia không bao giờ là lý do vào giữa ô.**

## A5. Thả bom, nối bom
- Thả ngay trên đường, không dừng. Ví dụ, muốn thả ở H8C6 từ đường phải C6 thì phải chắc còn lối chạy lên H7 mới thả. Nhích sang đường trái C7 khi đã ra đủ xa. Phải tránh cả tia ngang của H8 lẫn tia dọc của C6.
- Tới sớm thì nhích dọc đường chờ tối đa 0,3 giây. Còn lâu hơn thì chọn đường dài hơn cho vừa giờ. Không kịp nối an toàn thì bỏ hẹn, tìm đòn khác.
- **Bình thường là lúc nào cũng đang nối** (giữ 2–3 quả gốc nằm lệch giờ). Hết thật thì chạy quanh đoạn vừa nối. Bỏ việc "đứng chờ" và "lắc".

## A6. Bốn lý do được rời đường
1. Hai bên đều bị chặn ở đúng đoạn đó. 2. Nhặt món. 3. Chạm máy bị nhốt, dùng Đinh. 4. Rẽ ở giao điểm thiếu một ô (bạn chọn A). Ngoài ra là lỗi và bị đếm.

**Lý do 4 làm thế nào.** Người to nên khi rẽ sẽ chạm cả bốn ô. Nếu ô chéo có bom, thùng hoặc tường thì bot cắt qua giữa ô bên cạnh **đúng một ô**, rồi lên lại đường ngay. Trên hình, quãng đường không dài thêm. Còn phải thử xem game kéo người thế nào.
- Trận 100307, giây 42,617, bot đang chạy trái ở H10. H11C7 có bom. Bot bấm xuống rồi bị kéo về giữa C6 và chạy giữa hai ô liền. Cách A trên hình chỉ cắt trong H10C6, lên đường dưới của ô đó rồi sang đường phải C5 để đi xuống.
- Cách B đi vòng xa thêm 1,6 đến 2 ô. Với tốc độ thật ở đoạn này, tính ra đi vòng sẽ dính tia.
- Bot đếm riêng các lần cắt này. Rời quá một ô là lỗi.

## A7. Đang chạy mà đổi đích thì sao
Bot không khoá đích. Ví dụ, địch rời H5C6 thì bot đổi chỗ thả và rẽ ở giao điểm gần nhất còn kịp lái. Nếu thiếu một ô thì phải bắt đầu cắt trước góc. Giữa đường chỉ quay đầu khi bị chặn hoặc sắp hết lối an toàn. Vừa thả bom hoặc sắp lỡ giờ thì xét lối ra ngay.

## A8. Còn hai câu, hỏi khi làm tới phần nối bom (gói 3–4), chưa cần trả lời bây giờ
1. **Đang có 2 quả gốc nằm sẵn, vẫn còn bom trong tay.** (A, đề xuất) thả thêm quả gốc thứ 3 nếu sau đó còn ít nhất 1 quả để nối; (B) dừng ở 2 gốc; (C) thả tới 3 gốc dù hết bom.
2. **Hết thật, chạy quanh đoạn vừa nối.** (A) vòng nhỏ quanh 1 ô, khoảng 0,5 giây; (B) vòng quanh 2 × 2 ô, khoảng 1 giây; (C, đề xuất) đổi qua lại giữa hai cỡ và đổi chiều cho khó đoán.

# PHẦN B. Cho người code

Nhãn: [ĐO] có lệnh / file; [MÃ] file:dòng ở `thu-di-khe-2` (76d4c56); [SUY] tính tay hoặc suy luận; **[ĐO LẠI]** số lấy từ bản mẫu có lỗi đã biết (B3), không dùng làm nền hay đích cho tới khi đo lại. Script: `do_dac/thu_nua_o/di_ray/ray_*.py`, gọi tắt là `ray_X` (cách chạy ở B12). Phép đo đều **chưa thẩm định**; phần phát lại dùng vị trí của trận thật nên não không phản hồi theo tuyến mới.
Dưới đây, “soi #” dẫn tới phát hiện cùng số và phán quyết ở `tai_lieu/phan_tich/20261223_thiet_ke_di_ray_soi1.md`. Các số trận và ca dựng dẫn theo báo cáo đó, không phải kết quả chạy lại. Tên tệp não viết gọn tính từ `nao_pro/`. `SO_DO.md` nằm trong `do_dac/`. `ray.py`, `lai_ray.py` và `duyet_ray` là phần **đề xuất**. Các dòng của não và bàn tay tính tại `76d4c56`. Dòng của tài liệu và nguồn slide tính ở bản đang đọc.

## B1. Mạng đường
**Toạ độ.** (x, y) = vị trí hình. Ô (c, r) đánh số từ 0, tâm cx = 40c + 20, cy = 40r + 20. Thân = hộp 32 × 15 px từ y + 4 tới y + 19. **Điểm xếp ô P = (x, y + 4)**: P ở ô nào thì nhân vật thuộc ô đó, bom rơi ô đó; mọi hình vẽ theo P (SO_DO mục L). Dính khi tổng diện tích thân trên các ô có tia ≥ 316 px² [ĐO SO_DO L].

**Ba đường của ô (c, r)** (vạch cố định, bot nhắm đúng số này):

| Đường | Toạ độ hình | P cách đường kẻ | Có khi |
|---|---|---|---|
| trái | x = cx − 17 | 3 px, trong ô | ô này và ô (c−1, r) đi được |
| phải | x = cx + 17 | 3 px, trong ô | ô này và ô (c+1, r) đi được |
| dưới | y = cy + 8,5 | 7,5 px, trong ô | ô này và ô (c, r+1) đi được |

Phía trên không có đường: vạch nằm ngay trên đó là đường DƯỚI của ô (c, r−1).

**Nút và cạnh.** D là đoạn dọc giữa hai cột. N là đoạn ngang dưới một ô. G là chỗ hai vạch cụ thể gặp nhau. Tạo nút tại từng điểm cần ra quyết định trên vạch. Mỗi nút mang toạ độ hình, tên vạch, ô chủ và bên của D. Cùng một đường kẻ cột có hai vạch D. Ở một góc lưới có hai vị trí G cách nhau 6 px, mỗi vị trí ứng với một bên. Không gộp chúng thành một điểm giữa.

| Loại | Cách lập mạng trước khi bỏ vật cản [SUY từ sân 15 × 13 ô] |
|---|---|
| D | Có 14 × 13 = 182 cặp ô kề ngang. Với mỗi cặp, tạo riêng đường phải của ô trái và đường trái của ô phải. |
| N | Có 15 × 12 = 180 cặp ô kề dọc. Mỗi cặp chỉ tạo đường dưới của ô trên. |
| G | Có 14 × 12 = 168 góc trong sân. Tách mỗi góc theo bên của D. Giữ cùng một mã góc khi kiểm hai bên. |
| O | Có 15 × 13 = 195 tâm ô. Chỉ dùng tâm để nhập đường từ chỗ thật hoặc đi qua đoạn bị kẹp theo lý do 1. Không nối tự do các vạch qua O. |

Chia vạch tại G, điểm rời và điểm lên lại của từng ca dưới đây. Chèn điểm hiện tại, điểm làm việc và điểm đổi bên khi cần. Nối theo thứ tự toạ độ. Độ dài cạnh thẳng bằng hiệu tuyệt đối của toạ độ thay đổi. Đổi bên là một đoạn ngang thật dài 6 px, bằng 2 × 3. Kiểm cả quãng này và tính thời gian một lần. Không mặc định mọi cạnh dài 20 px.

Một ô đi được khi nằm trong sân, `San.di` cho qua và không có bom thật hay lệnh đặt đang chờ trong `cua.cho`. Kiểm cả ô chủ lẫn ô kề. Kiểm lại các ô thân sẽ chạm suốt cạnh, kể cả khi trôi. Xem ngoại lệ ra khỏi chính quả vừa đặt ở cuối B1.

**Qua G.** Muốn đi thẳng hoặc rẽ qua G thì cả bốn ô quanh G phải đi được. Khi rẽ, gọi ô chung của hai đoạn là Q. Hai đoạn chỉ bảo đảm Q và hai ô kề Q. Phải xét riêng ô chéo đối diện Q. Nếu chỉ ô chéo bị chặn, dùng cách A dưới đây để rẽ trước G. Nếu Q hay một ô kề bị chặn, bỏ khúc rẽ đó. Mép sân không sinh thêm ô.

**Cắt đúng một ô.** Mỗi ca có ba điểm riêng theo thứ tự rời, đổi hướng trong khúc cắt và lên lại đường. Lưu cả Q, dấu s và số ca. Dù hai ca dùng chung toạ độ, chỉ nối tiếp theo đúng ca đã vào. Điểm giữa của ca 1 và 3 trùng tâm Q. Điểm giữa của ca 2 và 4 ở y = cy − 20. Không dùng O chung để chuyển ca, chờ hoặc đi thẳng. Lấy s = +1 khi ô chéo ở bên phải Q và −1 khi ở bên trái.

| Ca | Ô chéo | Rời đường tại | Đi qua | Lên lại đường tại | Ngoài đường |
|---|---|---|---|---|---|
| 1. đang xuống ở đường phía s của Q → rẽ ra đường dưới của Q, chạy hướng −s | (c+s, r+1) | (cx+17s, cy) | (cx, cy) | (cx, cy+8,5) | 25,5 px |
| 2. đang lên ở đường phía s của Q → rẽ ra đường dưới của ô TRÊN Q, hướng −s | (c+s, r−1) | (cx+17s, cy−20) | (cx, cy−20) | (cx, cy−31,5) | 28,5 px |
| 3. đang chạy hướng s trên đường dưới của Q → rẽ LÊN đường phía s của Q | (c+s, r+1) | (cx, cy+8,5) | (cx, cy) | (cx+17s, cy) | 25,5 px |
| 4. đang chạy hướng s trên đường dưới của ô TRÊN Q → rẽ XUỐNG đường phía s của Q | (c+s, r−1) | (cx, cy−31,5) | (cx, cy−20) | (cx+17s, cy−20) | 28,5 px |

[SUY] Khi thân vắt sang hàng của ô chéo, độ lệch ngang về phía s không được vượt 20 − 16 = 4 px. Khi thân vắt sang cột của ô chéo dưới, cần y ≤ cy + 20 − 19 = cy + 1. Với ô chéo trên, cần y ≥ cy − 20 − 4 = cy − 24. Ở đúng G, thân đè ô chéo 13 × 7,5 = 97,5 hoặc 19 × 7,5 = 142,5 px². Các phép tính này chỉ cho biết phần thân đè lên ô.

**CHỜ SỐ GÓI 1 và CHỜ THỬ GAME THẬT.** Giữ nguyên bảng hình học. Ca 1 và 3 chỉ dư 1 px theo chiều dọc. Ca 2 và 4 dư 4 px. Sau bù, trôi p95 còn 4,4–5,6 px theo B2. Nếu trôi 4,4 px về ô chéo lúc x = cx + 17s thì phần đè tương ứng là 13 × (4,4 − 1) = 44,2 và 13 × (4,4 − 4) = 5,2 px². Không suy ra từ diện tích rằng game sẽ cho qua hay giữ nguyên hướng.

- Mô phỏng riêng lúc ô trước bị chặn làm thân trượt sang bên và lúc ô trước thông nhưng ô chéo bịt làm thân bị kéo về tâm. `mon/di_dung.py:29–46` chỉ tính kiểu đầu. Kiểu sau đã thấy 11/11 lần, kéo mất 25–78 ms [ĐO SO_DO.md:43–50]. Ca 2 có thể bị kéo ngay từ cy, sớm 20 px. Ca 4 ép ngang ở cy − 31,5, tức thấp hơn tâm hàng trên 40 − 31,5 = 8,5 px, nên có thể trượt xuống.
- Với từng ca và cả hai dấu s, ghi giờ bấm, giờ nhả, vị trí hình lúc bắt đầu và hết kéo, độ trôi từng trục, thời gian ngừng tiến, điểm trở lại vạch và đỉnh S. Đo cả trường hợp có bom mới hoặc tia bật khi đang kéo. Đối chiếu vệt phím với vệt P. Mỗi khi game kéo, xác định lại điểm bấm kế từ vị trí thật. Chưa coi bốn bài bấm là đã chạy được.
- [SUY] Trên hình, hai đoạn thay cho đường qua G dài 17 + 8,5 = 25,5 hoặc 17 + 11,5 = 28,5 px. Ở 333 px/s, lấy độ dài chia tốc độ được khoảng 77–86 ms. Có thêm hai lần đổi hướng. Nếu đang ở bên kia của D, đổi bên trên đường trước khi cắt hoặc sau khi lên lại theo chiều đi. Tính riêng 6 px ấy.
- P chỉ đi qua Q. Riêng ca 2 và 4 có đoạn nối với đường dưới của ô trên Q dài 31,5 − 20 − 4 = 7,5 px trong ô trên. Không được kéo dài đoạn nối sang ô khác. Không được cắt ở G đủ bốn ô hay thiếu nhiều hơn một ô. Nếu phải rẽ và cách A hợp lệ thì dùng A. Không lấy đường vòng để né cắt, kể cả khi bằng giờ.
- Từ lúc rời đến khi lên lại, kể cả lúc trôi và kéo, Q phải không có tia. Cả thân phải qua B2. Không đạt thì tìm thời điểm an toàn khác trên đường hoặc tìm tuyến khác. Bắt đầu cắt thì ghi cờ “vừa cắt”. Chỉ xoá khi đã thực sự qua một G đủ bốn ô. Cấm cắt tiếp trước đó. Được kết thúc việc trên đoạn vừa lên nếu còn lối sống. Đổi đích, đổi việc và huỷ cắt theo B5.

**Ca thật 100307, giây 42,58–42,98.** [ĐO bản ghi, `tai_lieu/slide_nguon/di_ray_viet.py:71,78–88`, soi #4a.] Dưới đây dùng (x, y) của hình. Trên slide, cộng 4 vào y để ra P. Lúc 42,617, bot chạy trái ở H10 tại x = 241,4 và y = 380. Slide lấy mốc 42,627 tại đầu đường vẽ. Đó không phải giờ của mẫu này. Bom nằm ở H11C7. Bot bấm xuống lúc 42,647. Từ 42,657 tới 42,689, game kéo x từ 228,5 về 220. Bot chạy giữa C6 từ y = 380 tới 428 qua hai ô. Đó là lỗi theo luật mới.

- [SUY] So hai cách từ cùng mẫu 42,617. Đi trái 241,4 − 237 = 4,4 px để nhập đường phải C6 tại (237, 380). Giờ nhập giả định bằng 42,617 + 4,4/v giây, với v tính bằng px/s. Đây là chỗ bắt đầu so hình của ca 1, Q = H10C6 và s = +1. Vệt thật chưa chạy dọc trên vạch đó. Cần kiểm riêng thao tác nhập và đổi phím.
- A đi qua (220, 380), (220, 388.5), (197, 388.5), (197, 428.5) rồi tới (180, 428.5). Tại x = 197, bot xuống theo đường phải C5 qua góc đủ bốn ô. Từ chỗ nhập, A dài 17 + 8,5 + 23 + 40 + 17 = 105,5 px. B vòng lên y = 348,5, đi trái tới x = 197, xuống y = 428,5 rồi trái tới x = 180. B dài 31,5 + 40 + 80 + 17 = 168,5 px.
- Từ mẫu đầu, tổng lần lượt là 109,9 và 172,9 px. B xa hơn 63 px, tức 63/40 ≈ 1,6 ô. Vòng thêm hai cạnh trọn ô ở sát góc thì xa hơn 80 px. Chia 63 và 80 cho 333 được 0,19 và 0,24 s. [ĐO lại trong soi #4a] Giữ tia theo mẫu t, đi từng 0,01 px từ mốc chung và lấy S lớn nhất. Ở 290 rồi 333 px/s, A cho 0 ở cả hai tốc độ. B cho 330,24 rồi 31,59 px². B dính ở tốc thật khoảng 290 px/s. Đây là so hình trên lịch tia đã ghi.

**Đi thẳng khi hai bên bị chặn.** Chỉ đi giữa ở đúng quãng bị kẹp cả hai bên. Vào lại vạch ngay khi có lối. Hành lang hẹp liên tiếp phải kiểm từng ô. Đây là lý do 1. Không đi xuyên G khuyết, không dùng đường qua tâm để nối hai lần cắt.

**CHỜ NGƯỜI DÙNG về đường cụt.** Phân biệt chỗ bị kẹp thật với chỗ vẫn còn ô bên trống nhưng đường đang đi không thông tới đầu kia. Hình minh hoạ nhìn từ trên xuống cho thấy bot đi xuống ở đường phải C6. Dấu × là ô bị chặn. Cột C5 thông.

```text
        C5    C6    C7
H4      ·     · ↓   ·
H5      ·     Q ↓   ·
H6      ·     ·     ×
```

Khi cần đi tiếp dọc C6, cách thứ nhất cho đi thẳng qua giữa ô ở chỗ cụt và tính vào lý do 1. Cách thứ hai buộc đổi sang đường trái C6 từ chỗ còn đổi được. Nếu không đổi được thì tìm lối khác. Ghi riêng hai kết quả cho tới khi chốt. Nếu cần rẽ ngang ở góc khuyết thì vẫn theo bảng cắt.

**Bom vừa thả.** Chỉ miễn vật cản cho chính quả mình vừa đặt, trên quãng liên tục đi ra khỏi nó. Gắn quyền này với lệnh và đúng quả khi hiện. Hết đè thì mất quyền ngay. Không miễn tia, không quay vào, không miễn bom máy hay các ô khác mà thân đang đè. Không coi G khuyết là G đủ nhờ quyền này. Nếu lối ra phải qua G bị thiếu thì áp lại luật G, kể cả khi đi thẳng. Chưa chứng minh được lối ra thì không thả.
[ĐO `ray_ra_bom`, 33 bản ghi 22–23/12] Khi chạy tiếp sau thả, cả 22 lần đi dọc đều không bị kéo ngang quá 3 px. Đi ngang bị kéo 2/87 lần. Còn phải thử rẽ ngay sau thả.

**Liên thông và ô đặt được đều PHẢI ĐO LẠI.** [ĐO cũ `ray_do_mang` trên 371 s pha đánh lô 27.] Đếm theo cặp ô thì 89 % đoạn dọc và 88 % đoạn ngang có đường. Trong các góc, 78 % đủ bốn ô, 18 % thiếu một ô và 4 % thiếu nhiều hơn. Các tỷ lệ này chỉ mô tả ô trống.
Bỏ kết luận cũ về 0,0 % ô thiếu đường, 99,4 % có đường dọc, 99,3 % có đường ngang và cụm nối được 94 % hay 100 %. Đo lại cùng các mẫu và trọng số thời gian. Tách từng bên D, chỉ nhận N của ô chủ theo P. Đếm ô có điểm đặt qua B7 trên tổng ô trống. Tính phần mạng tới được theo cả hai chiều, với quyền cắt và miễn bom đúng từng trạng thái. Tách kết quả chỉ đi trên vạch và kết quả có các đoạn nối hợp lệ.

## B2. An toàn trên đường
Tại giờ t, lấy tập các ô q có t thuộc `San.khoang[q]`. Tính **S(x, y, t) bằng tổng diện tích thân đè lên các ô ấy**. Chỉ tính mỗi ô một lần, kể cả khi nhiều tia chồng nhau. Dùng `nua_o.chong` [MÃ `nua_o.py:74–89`]. Khi di chuyển phải có S < 316 px² ở mọi thời điểm. Điểm chờ còn phải qua phép thử riêng dưới đây.

**Phạm vi so với giữa ô.** [SUY] Khi thân chỉ đè hai ô của D hoặc N và đứng đúng vạch, nếu Q sạch thì nhiều nhất ô bên kia cháy. Trên D phần cháy tối đa là 19 × 15 = 285. Trên N nó là 32 × 7,5 = 240. Giữa Q mà Q cháy thì S = 32 × 15 = 480. Vì vậy nếu giữa Q an toàn thì vạch sẵn có trên đoạn ấy cũng an toàn ở đúng lúc đó. Lập luận này không áp dụng tại G, khi thân vắt thêm ô, lúc trôi hoặc cho cả hành trình. Muốn P vào hàng dưới thì y + 4 ≥ cy + 20, tức y ≥ cy + 16. Khi ấy thân đã nằm trọn trong hàng dưới. Ô dưới không có thêm đường ngang ở phía trên.

**Biên khi vừa rẽ vào một bên cháy.** [SUY] Bề rộng thân trong cột chủ là 16 + 3 = 19 px. Cột kia nhận 16 − 3 = 13 px. Bảng tính theo hướng trôi bất lợi, với đuôi trôi p95 7,1 px ở bảng đo bên dưới. Làm tròn để đọc, luôn xét bất đẳng thức gốc.

| Vị trí và phần cháy | S ngay trên vạch và quãng tới ngưỡng 316 | Biên còn lại sau trôi p95 đã bù |
|---|---|---|
| D, cột chủ cháy, kể cả khi cần thả vào cột đó | S = 285. Biên là (316 − 285)/15 ≈ 2,07 px. | Trôi 7,1 − 2,7 = 4,4 px. Còn 2,07 − 4,4 = −2,33 px. |
| D, cột bên kia cháy | S = 195. Biên là (316 − 195)/15 ≈ 8,07 px. | Còn 8,07 − 4,4 = 3,67 px. |
| N, một trong hai hàng cháy | S = 240. Biên là (316 − 240)/32 ≈ 2,38 px. | Trôi 7,1 − 1,5 = 5,6 px. Còn khoảng 2,38 − 5,6 = −3,22 px. |
| G, cháy trọn một cột hoặc một hàng | Tính theo D hoặc N tương ứng. | Chỉ dùng biên cùng trục ở trên nếu tập ô cháy không đổi. Nếu thay đổi, tính lại S. |
| G, ba hoặc bốn ô cháy | Ba ô cháy cho S ít nhất 480 − 19 × 7,5 = 337,5. Bốn ô cháy cho S = 480. | Đã dính ở G ngay khi chưa trôi. Phải ra khỏi vùng nguy trước khi tia bật. |
| Các điểm cắt | Nếu Q cháy, S có thể tới 480. Khi Q sạch vẫn phải cộng các ô khác. | Với vật chặn, ca 1 và 3 thiếu 4,4 − 1 = 3,4 tới 5,6 − 1 = 4,6 px. Ca 2 và 4 thiếu 0,4 tới 1,6 px do cùng phép trừ với 4. |

Nếu biên không đủ, không cho rẽ với hướng trôi ấy trong lúc tia đang bật. Thử vào sớm để ổn định kịp, đổi bên hợp lệ, đi dọc tới đoạn an toàn hoặc đợi tia tắt ở chỗ sạch. Không cấm cả đường vì một bên cháy. Trên vạch đã ổn định thì xét vị trí thật và lệnh còn trôi. Lệch 3 px về cột cháy có thể cho 285 + 15 × 3 = 330. Lệch 3 px về hàng cháy cho 240 + 32 × 3 = 336.

**Vùng nguy theo hướng đi.** [SUY] Khi chỉ hai ô đối diện qua D của cùng một hàng cháy, phần cao bị đè gần mép là 20 + 7,5 − d. Ở đây d là khoảng cách từ tâm thân tới tâm hàng. S đạt 316 khi d = 27,5 − 316/32 = 17,625 px. Tâm vùng tính theo y là cy − 11,5. Tương tự, hai ô đối diện qua N của cùng một cột cháy cho giới hạn 20 + 16 − 316/15 ≈ 14,93 px quanh cx.

Tại G có ba ô cháy, gọi w là bề rộng thân đè Q sạch ở G. Khi đi sâu d px về Q, giữ nguyên trục kia, cần phần sạch lớn hơn 480 − 316 = 164 px². Trong phần chưa đổi dốc, tính như sau.

| Hướng đi về Q | w = 13 px | w = 19 px |
|---|---|---|
| Đi dọc. Cần 480 − w × (7,5 + d) < 316. | d > 164/13 − 7,5 ≈ 5,12 px. | d > 164/19 − 7,5 ≈ 1,13 px. |
| Đi ngang. Cần 480 − (w + d) × 7,5 < 316. | d > 164/7,5 − 13 ≈ 8,87 px. | d > 164/7,5 − 19 ≈ 2,87 px. |

Ví dụ, với w = 13, đi dọc 4 px về Q vẫn cho 480 − 13 × 11,5 = 330,5. Khi đi ngược hoặc có trôi, lấy d thực sự còn được về phía sạch sau khi trừ quãng trôi ngược. Chẳng hạn, nếu còn trôi ngược 5,6 px dọc thì phải có d > 164/13 − 7,5 + 5,6 ≈ 10,72 px trước khi trôi. Đi ngang với w = 19 và trôi ngược 4,4 px thì cần d > 164/7,5 − 19 + 4,4 ≈ 7,27 px. Nếu hai trục đều thay đổi, tính lại phần sạch bằng rộng nhân cao. Không dùng một bán kính chung cho G.

**Kiểm suốt tuyến.** Chia vệt tại đầu và cuối lệnh, lúc đổi trục, tốc, bắt đầu hay hết trượt, đổi ô theo hình và theo P, mỗi lúc cạnh thân x ± 16, y + 4 hay y + 19 qua đường kẻ, cùng mọi giờ bật và tắt tia. Kiểm cả hai phía mỗi mốc và chính mốc đó. Trên từng khúc thẳng một trục giữa các mốc, S tuyến tính theo quãng đi. Lấy cực đại ở hai đầu. Nếu vị trí chưa chắc, bao mọi vị trí có thể đến trong từng khoảng giờ bằng hình chữ nhật. Chia cả hai trục tại mọi mốc đổi dốc rồi xét các đỉnh từng phần [MÃ `duong_nc.py:90–107,520–560`]. Tìm cả điểm S chạm ngưỡng trong khúc khi tính giờ vào và giờ ra. Không lấy mẫu cách 4 px. Gặp một khúc sai thì bỏ phương án đó và tìm tiếp.

**Chờ và trú.** Kiểm cả đường tới, quãng nhích dọc, chỗ đảo phím, phần trôi, các đợt tia tới khi tan và lối ra sau đó. Tại từng điểm chờ yêu cầu S < 256. Xê theo sai số 3–4 px ở tốc đang xét thì mọi vị trí phải có S < 316 [MÃ `nua_o.py:26–27,79–89`]. Thử cả máy áp vào và thả theo B7. Ví dụ, 240 đủ ở đúng vạch N nhưng xê 3 px về lửa thành 336 nên không được chọn làm điểm chờ. Giữ quyền trú trên vạch đạt cả hai điều kiện tới khi tia tan dù `tim2` không thấy ô sạch. Không đưa thân về giữa ô vì tia.

**Chọn bên D.** Xét an toàn trước. Muốn đặt bom thì phải dùng bên thuộc cột định đặt. Nếu chưa cần đặt và chỉ một cột có tia, ưu tiên vạch thuộc cột sạch. Còn lại, chọn bên gần nhất theo hướng tới. Giữa đoạn chỉ đổi bên để đặt hoặc tránh tia. Nếu trôi sang bên kia, cập nhật bên thực, kiểm lại ô đặt và căn về vạch đích theo B6. Đổi bên ở 290 px/s cần 6/290 s + 28,5 ms ≈ 49,2 ms trước cả nhịp đọc [SUY]. Khoảng trống giữa hai đợt dưới 0,05 s vẫn coi như liền. Trên mức đó cũng phải đủ giờ đổi và kiểm cả vệt.

**Trôi đo được** (lô 26 + 27, tốc 10) [ĐO `ray_do_troi`, từ vệt thật]:

| Việc | Số |
|---|---|
| Chạy thẳng một phím, lệch vuông góc | dọc: 93 % không đổi, p95 2,8 px (589 quãng); ngang: 90 % không đổi, p95 4,0 px (622 quãng) |
| Rẽ, trôi thêm theo phím cũ | giữa 2,7 px (một khung), p90 3,0–3,3, p95 6,6–7,1 (2.250 lần) |
| Giả lập rẽ vào đường dưới, bù 1,5 px | Có 79 % vào trong ±2,4 px. Có 15 % quá và 6 % thiếu. |
| Rẽ vào đường trái / phải, bù 2,7 px | 0,1 % quá 8,07 px; 6 % lọt sang đường của cột bên |
| Nhích một nhịp phím | giữa 3,0 px, p10 0, p90 5,3 (438 lần) |

[SUY] Lệch 2,4 px về hàng cháy đã cho 240 + 32 × 2,4 = 316,8. Không dùng tỷ lệ 79 % làm xác suất an toàn. Chưa rõ vì sao một số quãng thẳng vẫn lệch. Trôi p95 giúp dựng ca thử, không bảo đảm an toàn cho từng nhịp.

[MÃ `nao/duong.py:76–79,95–130`, `nao/thong_so_choi.json:6–7`] Sân thường dùng ngưỡng 316 − 2 × 25 = 266 trong `San.cham` và còn xét `o_trung`. Vì vậy không dùng trực tiếp `San.cham` hay `San.doan` để kết luận cho ray. B7 chuyển từng điều kiện của cửa đi sang kiểm bằng thân. Giữ các cửa riêng của món.

**Thoát chữ thập của chính quả vừa thả.** [SUY, soi #23] Xét tia dọc còn phủ cột bom và tia ngang phủ hàng bom. Gọi h là số px chiều cao thân còn đè hàng bom. Trước đổi bên D, S = 19 × 15 + (32 − 19)h = 285 + 13h. Sau đổi bên, S = 13 × 15 + (32 − 13)h = 195 + 19h. Với h = 6, kết quả là 363 rồi 309 px². Nếu đã cháy trước khi đổi thì vẫn dính. Phải kiểm cả lúc đổi.

Từ y = cy trên vạch dọc của cột bom, đi lên d px thì đáy thân ở cy − d + 19. Để còn đè hàng bom 6 px, cần cy − d + 19 = cy − 20 + 6. Vậy d = 33 px. Cộng 6 px đổi bên được 39 px. Lấy 39/333 và 39/290 được khoảng 117–134 ms, chưa tính trễ. Xuất phát ở G dưới thì phải lên thêm 8,5 px. Với hướng khác, tính lại từ thân thật. Đây là ví dụ, không phải mốc cho mọi quả. Phép tính chỉ xét tia. Phải kiểm riêng quyền đi ra, vật cản và G theo B1.

## B3. Tìm đường có giờ
**Dựng sân mỗi nhịp.** Lấy đúng sân của `CuaPro.moi_nhip`, kể cả nhịp nhẹ [MÃ `cua_pro.py:64–76,107–129,192–249,254–321`]. Dùng `San.di`, `San.bong`, `San.v`, `San.khoang`, `cam_qua` và `cua.cho` trên cùng sân. Giữ đối chiếu giờ Space với bom hiện đúng ô hoặc lệch ô. Nếu mạng trễ hoặc còn Đinh thì tiếp tục giữ lệnh theo `_doi_chieu`. Thử lại ca 091251 [soi #6]. Ghép từng giờ Space với giờ hiện của đúng quả rồi lấy hiệu. Kiểm lại hai độ trễ 349 ms và 2,8 s.

Giữ Đinh, Bóng điều khiển, kích sớm, bom lăn tới chỗ dừng, thùng vỡ, nổ lây cả chuỗi, tia thật, khiên đã xác nhận và trễ mạng. Tầm bom lấy từ `tam_ne`. Thiếu hồ sơ thì lấy `tam_may_dai` [MÃ `nao/tam.py:50–52,83–98`, `nao/cua.py:105–113`]. Với máy giả định thả, dùng cùng cận cho mọi lần thử. Không mặc định tầm 8 khi thiếu dữ liệu. Thử lại cảnh 060749 giây 65,92 [soi #6].

Sân thường đã trừ 86 ms ở đầu đợt, hoàn 30 ms cho tia dự báo và trừ 70 ms ở cuối. Sân gấp dùng bộ biên riêng [MÃ `nao/duong.py:76–92`, `nao/thong_so_choi.json:4–7`]. Không cộng trễ mạng lần nữa. Tách trễ phím của B5 khỏi biên mạng. Hiện `tre_bo` có thể bật vì `tim2` rỗng trước khi ray được hỏi. Ở nhánh ray, thử lối sống trên sân còn đủ trễ trước khi bỏ phần trễ thêm. Nếu phải bỏ, giữ cờ `tre_bo`, ghi lý do và cấm đặt. Không lấy kết quả rỗng của đường ô làm kết luận hết lối.

**Tìm trực tiếp.** Mỗi trạng thái lưu nút với toạ độ thật, bên, hướng vào, khe giờ an toàn, quyền cắt, giờ tới, giờ có thể bấm, hạn bấm và thời gian đã chờ cho hẹn đó. Mang theo quyền ra khỏi đúng quả vừa đặt cho tới khi rời nó. Khe là khoảng thời gian qua B2 tại vị trí ấy. Tách các khe trước, giữa và sau các đợt tia. Tính khe khi cần và dùng lại trong cùng lần tìm trên cùng sân. Đừng dừng ở khe tới được đầu tiên.

1. Bắt đầu tại x, y và giờ mẫu thật. Mô phỏng phím đang trôi và phần đã chốt theo B5. Kiểm đường nhập, mọi điểm bấm trước G và lối ra. Không nối tắt tới G đầu. Rẽ qua G chỉ khi đủ bốn ô. Nếu thiếu đúng ô chéo, xét khúc cắt B1 theo cờ vừa cắt. Sau thả cũng chỉ miễn cản cho chính quả đó khi đi ra.
2. Mở từng cạnh vào mọi khe có thể đến. Tính giờ thật bằng quãng từng trục chia tốc tương ứng, cộng thời gian chờ, đổi bên, trôi, kéo và chạy bù chưa tính trong quãng. Tính hai lượt trôi mỗi góc theo B7. Đối chiếu hạn từ giờ thật tới tư thế bấm. Không loại lượt đến muộn nếu lượt sớm không thể chờ hợp lệ tới giờ đó hoặc khác quyền đi tiếp.
3. Chỉ xét tuyến sống và kịp hạn. So giờ tới thực trước. Với việc có hẹn, tính tới đúng lúc có thể làm việc, kể cả phần chờ hợp lệ. Khi bằng giờ mới so số rẽ, rồi giữ hướng hiện tại. Nếu vẫn hoà thì ưu tiên tuyến đang đi còn hợp lệ. Nếu vẫn chưa phân được thì chọn tuyến ít đoạn có một bên cháy hơn. Ngang và dọc ngang quyền. Không cộng phạt theo lần rẽ hoặc qua tâm. Áp luật A trước khi so, không dùng số rẽ để né cắt.
4. Muốn chờ nối hay chờ mở khe, chỉ được nhích dọc D hoặc N sạch trên cả quãng ít nhất 12 px theo B6. Tổng chờ cho cùng hẹn tối đa 0,30 s, kể cả khi đổi nút hoặc tìm lại. Không chờ tại O, giữa khúc cắt hay trên vùng thân sẽ dính. Trú để sống qua đợt tia theo B2 là việc cứu nguy riêng. Không dùng quyền trú để kéo dài hẹn.
5. Nếu tới sớm trên 0,30 s, tìm đường dài hơn hoặc lượt tới muộn hơn sao cho phần còn phải chờ hợp lệ. Đặc biệt, trong khoảng trên 0,30 tới 0,48 s, không mặc định có thể chạy một vòng. Ví dụ, còn 310 ms thì chờ quá hạn. Vòng 4 × 40 = 160 px ở 333 px/s đã mất 160/333 ≈ 0,48 s chưa tính rẽ. Nếu không có cách đi vừa giờ thì bỏ hẹn và xét đòn khác. Với khoảng dài hơn cũng phải kiểm giờ và hình của từng vòng.
6. Tới điểm đặt chỉ là xong lượt đi. Thêm quả vào lịch, kiểm từ giờ bấm tới lúc thoát theo B7. Tới điểm làm việc khác cũng phải còn lối ra sau động tác. Kết thúc tuyến sống ở D hoặc N sạch qua các đợt đã biết, hoặc trú qua tia rồi đi tiếp được. Kiểm toàn tuyến theo B2. Bác một tuyến thì xét tiếp các khe và tuyến khác.

Kiểm thoát chữ thập theo B2 trên từng lối sau thả. Không dùng giờ tới điểm bấm làm giờ đã thoát.

**LỖI ĐÃ BIẾT của hai bản mẫu** (soát lại 23/12 chiều, chạy trên ba trận lô 27, dưới 1 phút):
1. `tuyen.py` (vẽ hình đoạn 2, 3): chỉ kiểm từng đoạn nên bỏ sót ô chéo. Đoạn 2 có 3 chỗ rẽ sát bom không đi được: giây 84,33 (thiếu H10C11), 85,78 (thiếu H9C13), 85,92 (thiếu H10C11). Đoạn 3: 0 chỗ.
2. `ray_thu_ray.py` đã kiểm đủ bốn ô ở giữa tuyến. Trong 2.010 lần rẽ không có lần nào rẽ ở G thiếu ô giữa tuyến. Bản mẫu vẫn nới ở G đầu khi thân đang đè bom. Bỏ cách nới ấy theo B1. Mẫu còn cho cắt hai lần liền ở 79/3.379 tuyến tới đích, tức 2,3 %. Mẫu chưa chọn bên và chưa nhớ hướng vào.

**SỐ PHẢI ĐO LẠI** sau khi có `ray.py` đúng luật. Cột phải là lần thử vá nhanh "cấm cắt hai lần liền" trên bản chép ở scratchpad, chỉ để biết cỡ sai:

| Số ở bản sáng | Từ đâu | Vá thử |
|---|---|---|
| Đoạn 2: đổi hướng 33 → 11, quãng đường 813 → 653 px, "100 % trên đường" | `tuyen.py` | chưa đo; 3 chỗ phải cắt, mỗi chỗ thêm 2 lần đổi hướng → ước 17 [SUY]. Đoạn 3 (49 → 10) không dính lỗi này |
| Không thấy chỗ an toàn: theo ô 48 lần, theo ray 6 / 3.470 (chỉ ray có 44, chỉ ô có 2) | `ray_thu_ray` | 48; **7** (44; 3) |
| Đi nối, 277 thời điểm: theo ô kịp 239, theo ray 232 (−3 %) | `ray_soi_ca` | 239; **225 (−6 %)** |
| Không có tuyến tới đích: 3 / 3.382 | `ray_thu_ray` | **11** |
| Tới chỗ sạch gần nhất: ray sớm hơn 34 ms (giữa), chậm hơn > 8 ms: 9 % | `ray_thu_ray` | chưa đo |
| Tới chỗ thả: ray sớm hơn 11 ms (giữa), p90 chậm 104 ms, > 60 ms: 15 % (đứng sẵn trên ray 11 %, ngoài ray 19 %) | `ray_thu_ray` | giữa như cũ, p90 thêm ~9 ms |
| 17 % chuyến có qua O, O chiếm 4,3 % số nút; số lần rẽ giữa 1, p90 3 | `ray_thu_ray` | chưa đo; phải tách "cắt" và "đi thẳng" |
| CPU, bảng dưới | `ray_thu_ray` | cả bản đồ thêm ~10 %; còn thiếu luật chọn bên và hướng vào |

→ Chỉ thay đường mà không đổi gì thì có thể mất 3–6 % lượt nối, nên giờ tới của ray phải được dùng ngay từ lúc nhận hẹn nối (B7).

**CPU [ĐO LẠI]** (Python thuần, chạy ở `nice`, nên hơi bi quan):

| Lần tính | giữa | p90 | p99 |
|---|---|---|---|
| Ray, dừng khi tới đích | 0,55 ms | 1,5 | 3,2 |
| Ray, cả bản đồ | 4,0 ms | 4,6 | 5,1 |
| `San.tim2` hiện nay (không dính lỗi mẫu) | 1,1 ms | 1,5 | 2,1 |

**Khi tính quá 2 ms.** Giữ ngân sách thử của bản trước. Có thể chia việc tìm đích và lập bản đồ sang nhịp sau. Bản đồ cả sân cho hẹn nối vẫn tính tối đa 10 lần/s ở nhịp nhẹ. Trung vị 4,0 ms của bản mẫu lớn hơn 2 ms. Chưa suy ra được chi phí mỗi nhịp từ số G cách nhau 40 px.

Lưu phần tìm dở kèm lưới, tập ô cấm, bom và giờ bấm chờ, lịch tia, tầm, tốc, khiên, biên mạng và loại sân. Khi sân đổi, bỏ kết quả cũ và phần tìm dở. Khi đích, hạn hoặc tư thế xuất phát đổi, chỉ dùng phần còn khớp sau khi kiểm lại từ thân và giờ hiện tại. Đường cũ chỉ là ứng viên. Chỉ tiếp tục nếu duyệt lại thấy còn sống qua lệnh, còn kịp quay và còn đường lui. Nếu không thì xử lý `nguy` hoặc `chan` ngay trong nhịp, bỏ Space chưa duyệt. Không hoãn kiểm sống để chờ bản đồ. `San.tim2` vẫn có thể cấp dữ liệu chấm điểm.

## B4. (đã chuyển xuống PHỤ LỤC: giữ đích, TẠM GÁC)
Không có khoá đích, không có danh sách sự kiện được đổi đích. Phần chọn đích của não giữ nguyên. Việc đích đổi do B5 chịu.

## B5. Đích đổi, giữ tuyến
**Đích tự do, khúc đã bấm phải lái cho xong.** Bộ chọn việc có thể đổi đích mỗi nhịp. Lưu đích mới nhất và ghi từng lần đổi. Giữa đoạn giữ hướng đã duyệt. Địch rời vùng gốc thì nhắm chỗ thả mới tại cơ hội rẽ gần nhất còn kịp. Không khoá đích.

1. Với mỗi lối, tìm **điểm bấm đầu tiên**. Khi rẽ thường, lấy giao của hai vạch đã chọn làm mốc hình. Khi cắt, lấy điểm rời ở B1. So với G, bốn mốc rời lần lượt sớm 8,5 px, 31,5 − 20 = 11,5 px, 17 px và 17 px. Nếu phải đổi bên hay game kéo sớm, tính cả thao tác đầu đó. G thiếu ô không phải nơi để đứng quyết định.
2. Từ vị trí thật, tính thời điểm đến mốc theo hướng vào. Lùi thời điểm đổi phím theo bù B6. Thử cả bấm nhịp này và đợi tới nhịp kế, có thời gian đọc, phím còn trôi, trễ tới 28,5 ms và kéo. Chốt ở **nhịp muộn nhất còn lái được** vào lối đã chọn. Không trừ hai lần cùng một quãng trôi. Nếu đợi sẽ hụt thì chốt ngay. Nếu đã hụt, loại lối đó. Khi đích đổi sau chốt, dùng giao điểm gần nhất còn lái được sau phần đã bấm.
3. Trước khi vào đoạn, chứng minh có đường ra hoặc có thể kết thúc an toàn. Xét cả G cụt, mép sân và hai G khuyết liên tiếp. Sau một lần cắt mà lối duy nhất đòi cắt tiếp thì loại ngay từ đầu. Ở G đủ ô, xét cả bốn hướng, kể cả quay lại. Nếu bị bịt giữa đoạn, quay theo `chan` trước khi chạm vật cản. Không đi tới G khuyết để thử.
4. Nếu chỉ đổi đích trong khi cắt, đi hết khúc đã duyệt. Giữ cờ vừa cắt qua mọi lần đổi đích, đổi chủ phím và tìm lại. Khi Q hoặc ô kề bị bịt, đường ra mất hay thân sắp chạm tia, huỷ khúc cắt ngay. Tìm đường lui từ đúng chỗ đang bị kéo. Không xoá cờ để cắt bù.
5. [SUY, soi #13] Với mốc thử 8 px, đổi ngay sau chốt và cách lần bấm kế thêm 40 px thì tệ nhất phải đợi khoảng 48 px cộng trễ phím. Hai đầu là 48/333 s + 8,5 ms ≈ 153 ms và 48/290 s + 28,5 ms ≈ 194 ms. Đây là ca 40 px. Khoảng giữa các vạch có thể là 2 × 17 = 34 hoặc 80 − 34 = 46 px. Không suy ra trần chung 333/40 ≈ 8,3 lần rẽ mỗi giây, nhất là khi cắt phải rẽ ba lần.

**Ưu tiên trước khi lỡ hạn.** Xét ngay quả chen, đường rút sau bấm và việc có hạn ngắn hơn thời gian đợi lần bấm kế, nhất là khi còn dưới khoảng 100 ms [soi #22a]. Dùng thời gian còn thật, không thêm ngưỡng cấu hình. Xét cả khi việc khác đang lái. Có thể nhận ngay nếu làm được trên đường đang chạy hoặc còn kịp bấm hợp lệ. Nếu không, bỏ hẹn chưa bấm. Không tự cho phép quay giữa đoạn để đuổi hẹn. Lối thoát sau bấm được ưu tiên ngay, không đợi G như đổi đích thường.

**Kiểm sống ở mọi nhịp.** Từ x, y thật, xét các nhánh giữ tiếp, đổi ngay và quay ngay. Bao cả lệnh đang trôi, thời gian tới lần đọc sau, trễ phím p95 28,5 ms [MÃ `duong_nc.py:33–35`], quãng bị kéo và đường lui tới chỗ sống. Tìm giờ bấm cuối còn quay kịp bằng cách xét các giờ đổi lệnh theo mốc B2. Nếu giữ tới nhịp sau sẽ qua giờ ấy và không có đường đi tiếp an toàn, phát `nguy` ngay. Đừng đợi tới lúc S đạt 316. Khi đoạn hoặc lối ra bị chặn, phát `chan`. Chỉ hai mã này cho quay giữa đoạn ngoài động tác chờ đã duyệt. Ghi mã, giờ, vị trí và lối còn lại.

[Ca dựng, soi #15] Trên lịch tia 100307, giả sử đi xuống từ (197, 354) lúc 42,942. H10C6 cháy lúc 42,975 và H10C5 lúc 43,000. Dựng lại bằng cách giữ lịch tia, đổi lên ngay với trễ 8,5 rồi 28,5 ms, lấy đỉnh S theo B2 ở 290 và 333 px/s. Ở trễ cao, báo cáo soi cho 339 và 327 px². Phải phát hiện nguy từ trước mẫu này. Đây không phải vệt bot thật.

**Khi nào tìm lại tuyến nếu đích giữ nguyên.** Giữ các mốc thử cũ [SUY]. Chưa đo độ xê của lịch giữa hai nhịp. Xét lại nếu lịch xê quá 20 ms hoặc có đợt mới, mất đoạn hay mất ô ở G, tới trễ quá 40 ms, bị đẩy hoặc trượt lệch quá 6 px mà một nhịp sửa không được, hay tốc thay đổi. Khi kiểm lại từ đầu mà tuyến cũ vẫn hợp lệ và kịp giờ thì giữ tuyến. Tuyến thay cũng theo điểm bấm còn kịp ở trên, trừ khi có `nguy` hoặc `chan`. Không lấy các mốc ấy để bỏ kiểm sống. Chẳng hạn 19 ms xê lịch cộng 39 ms chậm chân đã mất 58 ms. Đo lại ở gói 1, kể cả khi đích đảo A → B → A ngay trước và sau chốt. Ghi giờ đợi, G đã qua, lần quay lại và đoạn lặp giữa hai G.

## B6. Lái
- Chạy một trục và giữ ít nhất một phím hướng khi đang lái. Bấm phím mới trước khi nhả phím cũ [ĐO SO_DO.md:50–51]. Trên đoạn thẳng giữ cùng phím.
- **CHỜ SỐ GÓI 1.** Giữ các giá trị thử 1,5 px khi rẽ vào N và 2,7 px khi rẽ vào D. Ở tốc khác, bản cũ quy đổi xấp xỉ 1,5/333 s ≈ 4,5 ms và 2,7/333 s ≈ 8 ms. Giữ 8 px để thử mốc chốt ở B5. Không coi khoảng này là lệnh chốt cứng. Không đổi thông số trước khi đo.
- Tại G đủ ô, nhắm đúng vạch đã chọn và bấm ở nhịp còn cách vạch gần mức bù nhất trong các nhịp an toàn. Khi cắt, thử ba lần rẽ theo B1. Hai lần đầu dùng mức thử 2,7 px. Lần cuối theo vạch đích. Chặng 8,5/333 s ≈ 25,5 ms ngắn hơn trễ 28,5 ms. Phải kiểm cả chuỗi trước khi vào. Nếu bị kéo, lấy lại vị trí thật và kiểm tiếp. Không mặc định giữ phím là sẽ lên lại vạch.
- Nhích vuông góc một nhịp nếu lệch N quá 1,5 px về hàng sắp cháy, sai bên D, lệch kéo dài khỏi vạch hoặc cần sửa để `bom_chac` đạt. Kiểm cả nhích lẫn trở lại hướng chạy. Khi hết trôi mà các mẫu tiếp theo vẫn lệch, căn về đúng vạch ngay khi an toàn. Không nhận vạch khác chỉ vì thân trôi sang đó. Không bấm Space khi chưa đúng bên.
- Bình thường, sau một lần nhích, đợi thấy vị trí mới qua ít nhất hai nhịp trước khi nhích tiếp. **Nếu nhích hụt 0 px hoặc quá tay, xét `nguy` ngay trong nhịp phát hiện.** Không đợi hai nhịp hay tới ngưỡng tìm lại tuyến. Nếu không thể sửa an toàn, dùng lối sống đã kiểm.
- Chờ nối hoặc chờ khe mở thì nhích dọc giữa hai điểm cách nhau ít nhất 12 px trên cùng vạch. Kiểm cả lượt trở lại và giới hạn tổng 0,3 s ở B3. Khi trú tránh tia, ở lại trên vạch đến khi tan nếu qua B2. Không biến trú thành chờ nối.
- Nhịp đọc dài hơn 30 ms hoặc tốc vừa đổi trong 0,3 s thì không bắt đầu cắt [MÃ `duong_nc.py:50–51`]. Chỉ hoãn rẽ nếu đi thẳng vẫn an toàn và còn lối ra. Giữ giới hạn thời gian căn khi chậm theo `di_khe.py:21,197,235,248`. So quãng cần căn chia tốc với cả `CAN_LAU` và thời gian còn dư. Không đủ thì bỏ thao tác căn ấy và xét lại lối ra.

## B7. Ai quyết hướng và Space trong pha đánh

### B7.1. Một nơi trả quyết định

Khi bật ray ở pha đánh, đặt nhánh quyết định trong `NaoPro.quyet` ngay đầu `nao_pro.py:183–186`, trước `super().quyet`, trước các lối trả sớm và trước lời gọi ở dòng 222. Nhánh này tự đi hết một nhịp. Tuyệt đối không chạy `BoNao.quyet` rồi thay hướng trong kết quả. Ở `nao/viec.py:181–219`, đường ô có thể chuyển sang sân gấp hoặc cứu trước khi hỏi hướng. Khi mọi hướng bị bác mà chỗ đứng sạch, dòng 213 còn có thể rơi xuống `_dat` với hướng bị bác.

Giữ việc xoá trạng thái khi đổi trận, xác nhận bom, Kim, pet, nhảy, đọc chỉ số, món và sân, cập nhật trễ, tốc và suất [MÃ `nao_pro.py:186–206,244–258,404–408`, `nao/viec.py:181–192`]. Mỗi mẫu chỉ cập nhật một lần. Kiểm ngoài trận trước khi dùng dữ liệu cần người và lưới. Xét theo thứ tự sau.

1. **Ngoài trận.** Nếu chưa vào, thiếu người hoặc lưới, đã xong, đã gục hoặc không còn sống, trả `NGOAI` [MÃ `nao/viec.py:22,183`]. Không đặt, không giữ hẹn của trận cũ.
2. **Bị nhốt.** Bỏ việc đẩy và ngắt thao tác không còn hợp lệ. Giữ xử lý thoát nhốt, Kim và pet. Chỉ lấy hướng của `huong_tru` làm đề nghị khi bị nhốt, không phát Space [MÃ `nao/viec.py:186`, `nao/giu_phim.py:32–53`]. Khi thoát, nhận lại từ mẫu thật.
3. **Cứu nguy.** Xét B5 kể cả lúc đang có đòn. Tìm đường ray tới điểm sạch hoặc chỗ trú qua đợt trên sân thường rồi mới thử sân gấp. Khi tia quét qua cả hai bên, chạy dọc ray ra trước. Thử giữ hướng tới điểm ít tia trên ray, có tính trôi lúc đảo. Không chọn giữa ô vì tia. `tim2` rỗng không tước quyền trú hoặc đi tiếp. Giữ khả năng đá mở lối, nhảy và dùng món cứu. Kiểm đường bóng lăn, chỗ dừng, đường bay, lúc đáp, khiên và đường ra trước khi nhận. Khi đang bay hoặc đang thoát sau Đinh, phải tính cả phần game còn ép đi.
4. **Việc game buộc tư thế.** Chỉ giao phần bắt buộc cho việc đã qua B7.5. Cho việc ấy đề nghị phím. Khi hết phần bắt buộc thì trả quyền từ vị trí thật. Nếu không thể giao, bỏ việc hoặc hẹn chưa bấm và tiếp tục lối sống.
5. **Ray.** Giữ cách sinh việc, điểm, `giu_dich` và thứ tự xét ở `nao/viec.py:86–131`, `nao_pro.py:644–693,793–867`. Dùng `tim2` để hỗ trợ chấm. Không để danh sách ô sạch rỗng phủ quyết đường ray. Thay bước kiểm khả thi bằng tuyến thật tới điểm làm việc, kịp hạn và còn lối ra. Nếu đích đầu vô nghiệm, xét ứng viên kế theo cùng cách chấm. Chưa có việc thì theo B7.6. Không gọi nhánh trú cũ tại `nao_pro.py:795,864`.

**Lưới cứu cuối.** Chỉ gọi cách cứu cũ khi mạng ray không còn tuyến sống, kể cả trú. Giữ các phép thử của `_da_mo_loi`, `_nhay_thoat`, `_cuu_diem` và `_giu_diem_cuu` [MÃ `nao_pro.py:391–402,1107–1193`]. Không dùng kết quả hết giờ tìm như bằng chứng hết đường. Mỗi lần dùng lưới cuối phải ghi riêng mã `cuu_cu`, giờ, chỗ đứng, hướng, lý do cạn lối và kết quả. **Đếm mỗi lần là lỗi**, kể cả khi cứu được. Không gộp theo khoảng ghi thưa của `pro_het_duong`. Không công nhận việc về tâm tránh tia là hợp lệ. Ca phải giữ là 125856 giây 146,25 [soi #20] và `kiem_pro.py:1815`.

**Thu mọi đề nghị trước khi duyệt.** Những nhánh dưới đây không được tự trả phím, tăng số quả, ghi vừa đặt hay thay lối rút trong lúc thử.

| Nơi đang chen vào quyết định [MÃ] | Cách đưa về cùng một nơi |
|---|---|
| `nao_pro.py:203–218,260–308` | Đưa hướng nhảy từ `q_cu`, Đinh từ `_nhip_luot` và món lệch từ `_nhip_mon_lech` vào cùng lần xét. Giữ cả thời hạn game tự lái. |
| `nao_pro.py:310–351` | Nhịp nhẹ `_nhip_tha` phải xét lại phím cũ, sân, suất và hẹn. Nếu sai thì tính nhịp đủ. `_khong_di_bua` chỉ được đề nghị lùi. Không trả lại hướng đã bị bác hay nhả hết phím khi đang lái. Thử ca 130312 giây 153,5 ở dòng 311. |
| `nao/viec.py:197–214,221–225`, `nao_pro.py:1196–1250,1293–1298` | Đưa căn đẩy, giữ phím khi farm tại đích, các hướng từ `_huong0`, hướng dự phòng và gỡ kẹt `ck.nhip` về cùng nơi. Không để vòng thử bốn hướng tự lấy phím ngoài tuyến. |
| `nao_pro.py:225–241,2188–2216` | Xét `_go_ranh`, nhảy đổi bên, `_giu_sau_ranh`, giữ mặt ném và `_giu_mat_chac` trước khi chốt. Phải còn một hướng hợp lệ trong suốt quãng giữ. |
| `nao_pro.py:2025–2079`, `vong_noi.py:354–420` | `_dat` và `_dat_vong` chỉ đề nghị thao tác. Có thể tới giờ nối lúc một việc khác lái. Phải duyệt từ hướng mà việc ấy thực sự dùng. Chưa duyệt thì chưa chuyển sang quả kế. |

**Duyệt cuối một lần cho cả hướng và Space.** Xét lệnh đi, lệnh đặt hoặc kích, phần giữ và đường lui trên cùng mẫu. Hướng bị bác thì bỏ cả cặp. Thử lại từ cùng trạng thái trước lệnh. Nếu chỉ bỏ Space, kiểm lại đường khi không có quả đó. Hết hướng hợp lệ thì quay về bước cứu, kể cả khi đang sạch. Không gọi đặt với hướng vừa bị bác. Nếu còn ai thay hướng sau duyệt thì huỷ kết quả và duyệt lại cả hai trước khi trả phím.

Chỉ sau khi chốt mới cập nhật việc, hẹn, quả đã bấm, `q_cu` và giờ Space. Chỉ ghi `da_bam_space` một lần cho lệnh đặt thực sự xuất ra ngoài chế độ xem. Space kích không được tạo bom chờ ảo [MÃ `cua_pro.py:254–256`]. Tránh ghi sớm ở `nao/viec.py:215–217` và `nao_pro.py:278–282,346–351`. Nơi gửi nhận nguyên kết quả [MÃ `nao/choi.py:108–112`]. Luôn bấm hướng mới rồi mới nhả hướng cũ khi điều khiển được.

### B7.2. Từng điều kiện của `duyet_ray`

Chuyển đủ các việc của `duyet_di` [MÃ `nao/cua.py:66–89`, `nao/duong.py:143–203`]. Duyệt mọi phím ray, kể cả giữ nguyên, nhích, quay, rẽ, cắt, gỡ kẹt, cứu, nhịp nhẹ và phím dự phòng. Chạy lại với từng sân giả định do Space hoặc món tạo ra.

1. Chọn đúng sân. Sân thường giữ ô cấm, món hại, bẫy và biên thường. Khi hết lối thường mới dựng `san_gap`, dùng đúng `San.di` và biên của sân ấy. Ghi rõ mức gấp. Không nới vật cản, tầm bom hoặc ngưỡng thân. Không đặt bom thường trong lúc thu biên [MÃ `nao_pro.py:53–56`, `cua_pro.py:297–321`, `nao/viec.py:231`].
2. Từ x, y, phím thật và tốc thật, tính vị trí giữa và cuối lệnh trong `tam_xet` = 30 ms [MÃ `nao/thong_so_choi.json:10`]. Bác `o_cam` nếu vào ô không đi được. Kiểm cả phần thân mới quét qua, bom thật, bom chờ và ô cấm thêm. Chỉ dùng miễn ra ở B1. Tính đường bị gãy khi trượt, không nội suy một đường thẳng nối hai đầu.
3. Giữ phép thử `_phim_duoc`, `_truot_tia`, `_mot_quet`, `truot_vao_tia` và `quet_phim` [MÃ `nao_pro.py:1428–1439,1730–1734`, `duong_nc.py:491–589`]. Quét mọi thời điểm nhả phím cũ từ 0 tới 28,5 ms. Xét cả hai phía của mốc đổi ô, tâm và ngưỡng trượt. Lấy tốc não cho đầu gần và ít nhất 333,8 px/s cho đầu xa [MÃ `duong_nc.py:291,527–531`]. Lấy nhịp dài hơn giữa mẫu thật và 30 ms. Với mẫu 30 ms, quét giữ tới 30 + 28,5 = 58,5 ms, đổi tới 30 + 2 × 28,5 = 87 ms.
4. Thử cả sân thật và giả sử có thêm bom bịt trước mặt trong quãng ấy, kể cả sau khi phím cũ trôi. Xét trượt vào tia khi thùng chéo vỡ. Nếu trượt, tính thêm phần kéo 35 ms theo `cua_pro.py:433–436` đúng một lần. Khi ô trước thông và chéo bịt, dành quãng đầu cho kéo về tâm theo `duong_nc.py:665–671`. Kiểm lại từ chỗ và giờ hết kéo, kể cả khi không tiến dọc. Không cộng một hằng số rồi coi như vẫn đi đủ quãng.
5. Thay phép thử `San.cham` bằng B2 ở giữa, cuối và mọi mốc trong lệnh. Bác `cham_tia` khi thân dính. Thay `sach_diem` bằng phép kiểm các đợt còn lại tại thân ở điểm đi và điểm tới. Điểm sạch để ở lại phải an toàn qua hết các đợt và đạt phép thử chờ. Một bên cháy không tự làm cả vạch thành vùng cấm.
6. Khi đi từ sạch vào vùng thân sẽ bị trúng, bắt buộc có quyền đi qua trên tuyến đã duyệt. Cấm đi xuyên `cam_qua` của bom mù giờ hoặc đang bay. Nếu sai thì bác `tu_sach_vao_nguy`. Khi xuất phát sạch, thân phải ra trước đợt sớm nhất với dư `du_qua` 30 ms [MÃ `nao/thong_so_choi.json:4`]. Đây là dư đi qua, tách với 30 ms đã hoàn cho dự báo ở B3. Giữa hai đợt phải đợi đợt trước tắt hẳn. Nếu xuất phát đã nguy, tìm lối rút ngay theo giờ thật.
7. Không chờ trên vùng sẽ nổ trúng thân. Nếu cuối lệnh chưa sạch, tìm lại từ từng chỗ tới có thể có và đúng giờ tới sau trôi, trượt hay kéo. Giữ lượt thử cứu thứ hai tương ứng `cho=9.0` ở `nao/cua.py:84–89` để tìm khe sau và chỗ trú hợp lệ. Khoảng tìm 9 s không cấp quyền đứng trong vùng nổ hay chờ nối quá 0,3 s. Sau khi trú vẫn phải đi tiếp được. Không còn lối thì bác `het_duong_lui`. Phục hồi sân và giờ sau từng lần thử.

### B7.3. Ô thả, tư thế và cửa đặt

[MÃ `nao/duong.py:27`, `cua_pro.py:130–190`, `nua_o.py:22–32,47–57`] `o_cua(x,y)` lấy hàng theo y. Bom lấy theo P = (x, y + 4). Trong 4 px cuối hàng hai cách có thể cho hai ô khác nhau. Muốn dùng `bom_chac`, ô của P trong cả quãng chốt phải trùng ô định thả và `o_cua` lúc bấm.

| Ô thả | Điểm trên ray và điều phải kiểm |
|---|---|
| Ô A khi đi ngang | Nhắm y = cy + 8,5 trên đường dưới của A. P cách biên hàng dưới 20 − 8,5 − 4 = 7,5 px. Xét cả quãng chạy ngang còn lại trước khi chốt ô. |
| Ô A khi đi dọc | Nhắm x = cx ± 17. P cách biên cột 3 px. Muốn đặt vào cột bên thì đổi sang đúng vạch của nó cách 6 px. Duyệt lại từ vị trí thật. |
| Hàng kế khi đi xuống | Từ G dưới của A đi 10 px thì y = cy + 18,5. P đã sang hàng sau nhưng `o_cua` vẫn ở A. Không bấm. Chỉ xét khi y đã sang hàng, P đủ biên và cả quãng chốt đạt. |
| Hàng trên khi đi lên | Tại G dưới của ô hàng trên, P cách biên dưới của hàng đó 7,5 px và đang đi xa biên. Kiểm đúng cột và toàn bộ quãng chốt. Không tự động bấm khi vừa tới G. |
| Ô ngay dưới A khi đang đi ngang ở A | Không nhích xuống để đặt. Tìm đường trái, phải hoặc dưới của chính ô muốn đặt. |

[MÃ `thong_so_pro.json:68,73`] Quãng xét từ mẫu tới hết chốt ô là 6 + 30 = 36 ms. Theo phím cũ 6 + 12 = 18 ms đầu, rồi theo phím mới trong 36 − 18 = 18 ms. Tính cả vật cản và trượt. Kiểm ở đầu, mỗi chỗ gãy và cuối. P phải cách mọi mép ít nhất 2 px, tức −18 ≤ x − cx ≤ 18 và −22 ≤ y − cy ≤ 14. Sau Space chỉ xét phần thời gian còn lại. Không nhả hết phím để chờ giữ ô.

**Chỉ thay câu hỏi tìm đường thoát** của `duyet_dat`, `duyet_don`, `duyet_tai` bằng tìm trên ray, từ tư thế và giờ thật của từng lần thử. Không hỏi đường ô rồi mới cho ray thử khi đã qua. Giữ nguyên các cửa sau.

- [MÃ `nao/cua.py:92–102`, `nao/viec.py:227–239`, `nao_pro.py:2025–2079`] Giữ điều kiện theo việc, suất sau khi trừ bom còn nằm và bom chờ, cấm trùng ô, nghỉ giữa hai Space, mạng khựng, dữ liệu cũ, `tre_bo`, mức gấp, hạn, lợi ích, giữ suất và tránh đốt món. Kiểm khả năng bị kích sớm. Không để đổi nhánh xoá lý do vừa bị bác.
- [MÃ `nao/thong_so_choi.json:10–11`, `thong_so_pro.json:17`, `cua_pro.py:130–168,438–459`] Giữ hộp thường và hộp đòn ở đầu và sau `du_doan`. Nửa rộng tương ứng là 20 − 8 = 12 và 20 − 5 = 15 px. Khi bị `sat_ranh`, ray chỉ dùng lối đã có là `tren_duong` đúng thực tế và `bom_chac` đạt. Không nới hộp. Giữ dư đặt thường 0,15 s = 150 ms và dư đòn 0,04 s = 40 ms. Khi hỏi trước bằng `duyet_tai`, truyền điểm thật qua `dung`, cả giờ, quả trước và máy gần. So dư theo cửa đang hỏi.
- Với mỗi ô có thể nhận bom, dựng sân thử riêng. Giữ cả ô chính và các khả năng kề của `do_bom`, `thu_ke`. Bác ô kề bị chặn, có bom, có lệnh chờ hoặc không đủ dư. Lấy dư thấp nhất giữa các khả năng. Giữ `_duyet_sau` gọi `_duyet_mot_o` trên từng sân với giờ nổ của quả tương ứng. Phải có hướng thoát dùng được khi chưa phân biệt được ô rơi.
- [MÃ `nao_pro.py:353–369,2122–2178`, `vong_noi.py:207–258,354–406`] Giữ `_bit_duong`, `_bit_sau_tha`, `_bit_duoc`, `_con_thoat`, `_bi_bit_cuoi`, `_ra_bi_khoa`, `_het_cua`, `_tui_lua` và `song_neu_may_tha`. Dùng đúng điều kiện từng nhánh cho khiên, máy sát, quả gần nổ, số cửa và số ô thoát. Giữ yêu cầu bốn ô thoát từ quả thứ hai ở dòng 2151. Không áp `_het_cua` của quả giữa cho quả cuối. Giữ cấm đổi nhánh lách cửa trong 0,25 s theo dòng 2154. Đếm ô phân biệt trên tuyến thật, không đếm hai bên D thành hai ô thoát.
- [MÃ `cua_pro.py:259–321,411–431`, `nao_pro.py:2081–2086`] Thử máy thả tại chỗ và ở chỗ dự báo sau 0,2 s, tức 200 ms. Trong `_may_tai_cho`, lấy tầm theo B3 cho cả hai lần. Giữ thời điểm bom xuất hiện của phép thử. Dựng lại `_lich` với cả quả mình, bom chờ, quả trước và bom máy để lan hết chuỗi. Không chỉ ghép thêm vùng tia của một quả bằng `san_them`. Chạy các phép thử bịt trên chính các ô thân đi qua và giờ vào ra. Canh các cảnh 150751 giây 95,34, 232433 giây 165,13, 145019 giây 138,6 và chuỗi lây ở H9C9 [soi #11].

### B7.4. Cửa món

Giữ các cửa món dưới đây. Chỉ chuyển câu hỏi còn đường đi sau động tác sang ray. Không sửa cơ chế món, cách chọn lúc kích hoặc các biên riêng.

| Cửa hiện có [MÃ] | Điều phải giữ |
|---|---|
| `cua_pro.py:461–510` | Với Bóng điều khiển, `_san_thu_kich` phải dựng cả trường hợp kích nổ và trường hợp Space đặt bom thường vào từng ô có thể rơi. Kể cả khi bấm lại, `duyet_no` và `_duyet_no_san` phải qua trên mọi sân. Nếu qua ranh thì thử đường từ cả hai đầu. |
| `cua_pro.py:513–558` | Giữ `duyet_kich_lech` và `duyet_dung`. Kiểm tư thế, phía dựa, từng đợt, máy thả, khiên và lối sau khi tia cuối tắt. |
| `cua_pro.py:489–510,560–577`, `nao_pro.py:284–289,797–813` | Giữ `giu_nem`. Với Phi tiêu, thử cả cuối quãng giữ mặt và hết trôi. Giữ hướng ít nhất 50 ms [ĐO SO_DO.md:227]. Không dời giờ nổ. Hỏi đường từ đúng giờ hết giữ, đủ dư và ra ngoài vùng ném. Thử ca 161448 giây 77,45 [soi #11a]. |
| `cua_pro.py:579–620` | Giữ `duyet_dinh`, `duyet_goc` và `duyet_luot` theo từng kiểu Đinh. Giữ cửa khiên đã xác nhận ở kiểu cần khiên. Kiểm đường vào, chờ, giờ Space, nổ sớm và muộn, đường ra và lối sau khi hết khiên. Không lấy cửa của kiểu này thay kiểu kia. |

### B7.5. Giao và nhận quyền lái

[MÃ `di_khe.py:23,142`, `nao_pro.py:1196–1298,2218–2245,2301–2336`] Một việc chỉ được đề nghị phím trong phần đã nhận. Quyền này không bao gồm quyền tự gửi phím. Kể cả việc chưa bật khoá con cũng phải qua nơi chốt B7.1 khi khoá tổng đang bật ở pha đánh.

1. Khi giao từ ray cho việc riêng, truyền giờ mẫu, x, y thật, tốc, hướng đang giữ, lệnh chưa ăn và phần còn trôi. Gửi cả bom chờ và giờ bấm, ô có thể rơi, khiên đã xác nhận cùng giờ hết, điểm phải tới, hạn, bên đặt, cờ vừa cắt, hẹn và lối thoát đã duyệt. Ghi rõ ai đang lái, phần game buộc đi, lúc hết quyền và lý do được rời đường.
2. Bên nhận dựng lại từ đúng trạng thái ấy. Kiểm đường tới tư thế, quãng giữ, điểm và giờ trở ra, kể cả khi hẹn khác xen vào. Nếu không đủ thời gian hoặc mất lối thì không nhận. Bỏ hẹn không còn làm được. Với quả đã bấm, giữ đường thoát cho tới khi thân sạch hoặc có lối thay thế đã duyệt.
3. Khi trả về ray, truyền lại đủ các trường trên theo mẫu mới. Không giả định đã về tâm, hết trôi, hết tia hay đã dùng xong khiên. Ray kiểm phần còn bị ép đi, đường nhập lại vạch, hướng đầu, lối sau đó và hạn kế. Chỉ đổi chủ sau khi bên nhận qua kiểm. Nếu hỏng thì giữ bài thoát còn sống, bỏ hẹn và gọi cứu khi cần. Ghi cả lần nhận lẫn lần từ chối.
4. Không dùng `_huong_lech` trả `None` rồi đòi cả hai hướng đều nhả trong `_san_sang_lech`. Nếu không có hướng giữ được tư thế trên đường thì bỏ cơ hội đặt đó. Xem `nao_pro.py:2317–2336`. Không nhả hết phím để chờ nối.

| Việc và tỷ lệ thời gian trong pha đánh lô 27 [ĐO phát lại, bản trước B7] | Ai lái và khi nào phải giao |
|---|---|
| Múa chiếm 48,1 %. Đòn lẻ chiếm 1,8 %. | Ray tới đúng điểm thả trên vạch, đặt và thoát. Địch rời vùng thì theo B5. |
| Việc chờ chiếm 29,8 %. Cứu nguy chiếm 0,1 %. | Ray đưa thân tới chỗ sạch, trú, nhích đúng hẹn hoặc chạy vòng. Khi chưa có việc, vẫn để ray lái. Cứu theo B7.1. |
| Nối chiếm 10,8 %. | Khi đã bật nối, ray lái từ lúc đi tới, trong lúc giữ thế bấm, giữa các quả và lúc rút. Trước khi bật, kiểm giao hai chiều với nối cũ. Không trao quyền chỉ vì cùng ô. |
| Nhặt chiếm 2,8 %. | Đi đường dưới hoặc đường dọc của ô món trước. Lệch dọc 8–16 px nhặt được 76/77 lần. Lệch ngang 14–20 px được 26/28 [ĐO `ray_do_nhat`]. Hụt mới rời vạch đúng quãng lấy món theo lý do 2. |
| Chạm chiếm 2,6 %. | Ray tới vạch gần máy bị nhốt. Chỉ giao đoạn cuối cho `toi_diem` khi `_cham_duoc` kiểm cả tới, trễ và đường lui [MÃ `nao_pro.py:1201–1207,1252–1264`]. Canh 060749 giây 156,4 và `kiem_pro.py:2349–2354`. |
| Đinh, Đinh góc và Đinh lướt | Ray tới điểm vào. Giữ bài riêng theo lý do 3 cho tới khi đã thoát sạch. Thử 100621 giây 52,959 khi Đinh không khiên tại x = 438,9 và y = 195,2. Giao sớm về tâm có thể đưa thân vào tia [soi #22]. |
| Bóng điều khiển, Phi tiêu và khiên | Ray tới chỗ đặt, kích hoặc ném. Với Phi tiêu, chọn điểm cùng hàng hoặc cột như cũ. Giữ thao tác riêng đã duyệt ở B7.4. Với Bóng điều khiển, kiểm bài đặt, chạy một ô, đổi bên rồi kích theo đường thoát chữ thập. Chỉ kích từ 120 ms sau đặt [ĐO SO_DO.md:226]. Dùng khiên theo giờ đã xác nhận. Không tự miễn rời đường cho Bóng điều khiển cũ. |
| Khoan, đẩy thùng, Lò xo và `ra_kip` | Chỉ giao đúng phần căn bắt buộc hoặc lúc game tự lái. Lò xo phải xác nhận đáp. Xử lý cách đếm theo câu hỏi bên dưới. Đá mở lối do nhánh cứu B7.1 xét. |
| Farm chiếm 2,8 % trong pha đánh. | Khi còn tối đa 14 thùng, ray lo cả hướng ở ô đích. Khi còn nhiều hơn 14 thùng, giữ cách cũ [MÃ `duong_nc.py:31`, `nao_pro.py:1266`]. |

**CHỜ NGƯỜI DÙNG về việc buộc vào giữa ô.** Cách thứ nhất cho phép và đếm riêng đúng phần game buộc vào giữa ô khi khoan, đẩy thùng, dùng Lò xo hoặc làm `ra_kip`. Cách thứ hai tính là lỗi nếu quãng đó không thuộc bốn lý do. Trong lúc chờ, ghi tách phần này để có thể trình cả hai cách tính. Chưa thêm lý do miễn.

### B7.6. Nối, quả chen và lúc chưa có hẹn

**Nhận hẹn.** Lấy giờ tới hộp bấm thật của từng điểm, từng bên và từng lượt có thể tới. Dùng giờ đó ở `_toi`, `_ke_hoach`, `_lich_hai` và `_uv_noi`. Không trừ thêm 14/v hay nới hạn thêm 14/v khi giờ đã tính tới hộp [MÃ `vong_noi.py:49–65,115–205,314–331`]. Giữ `_bam_con`, `_han_bam` và khoảng nghỉ giữa hai quả. Kiểm giờ tới cho cả lượt sau khi xen việc khác. Mỗi góc tính trôi theo phím cũ và thời gian bù lại, tương ứng hai lượt trôi trong phép thử hạn [MÃ `nao_pro.py:1646–1672`]. Không cộng lại quãng vào vạch nếu thân đã ở đó.

Giữ cách chọn gốc, lịch và lợi ích. Thay tư thế ước từ tâm bằng điểm trên vạch khi gọi `_hoi_tai`, kiểm thế chờ và đường tới quả kế [MÃ `vong_noi.py:267–308,354–420`]. Duyệt cả hai giờ trước khi nhận vòng hai quả. Khi quả đầu đã bấm thì cập nhật sân và thử lại quả sau. Sân đổi, hẹn không còn kịp hoặc lối rút mất thì bỏ hẹn. Giữ nghĩa vụ `_noi_tiep` và `_tru_song` [MÃ `nao_pro.py:1908–1929`]. Nếu chỉ còn chỗ trú trên ray, vẫn xét nối tiếp khi đủ dư và thử máy thả vẫn sống. Không phụ thuộc vào chỗ trú giả thêm vào kết quả theo ô.

**Quả chen phải có đường ưu tiên ngay từ gói 2.** [MÃ `nao_pro.py:898–953,1095–1105,2049–2119`] Khi đòn lẻ, farm hoặc múa xin đặt trong lúc đang có vòng, giữ `_chen_duoc` sau các cửa cũ. Thêm quả chen vào lịch rồi kiểm lại vòng. Nếu giữ vòng được thì giữ. Nếu vòng hỏng và không có lối đủ dư thì bác quả chen. Nếu còn lối thì bỏ vòng khi thực sự bấm và giao ngay lối vừa duyệt cho `_rut_chac`. Giữ lối rút của quả chen sắp nổ kể cả khi không có máy gần. Mỗi nhịp thử lại khả năng bị bịt. Không đi theo hẹn đã bỏ. Không chờ G kế để bắt đầu rút.

[ĐO, soi #22a] Lọc lần hỏi `pro_chen` ở 100307 giây 134,809. Từ ô 119 tới 88 chỉ dư 94 ms, ít hơn ca đợi 153–194 ms ở B5. Đối chiếu 100621 giây 67,709 từ 125 ra 171 dư 221 ms. Canh ca mất lối vì theo hẹn cũ ở 192205 giây 153,16 bằng `kiem_pro.py:863–911`.

**Khi chưa có hẹn.** Bình thường giữ 2–3 gốc lệch giờ. Con số 49 % của `ray_vi_dich` là phần mẫu có hẹn, không cho biết thời gian có đủ gốc. Chưa có gốc đầu thì tìm chỗ thả gốc qua cách chấm hiện có. Nếu chưa có suất hay chưa có điểm đặt hợp lệ thì đi tiếp trên tuyến an toàn để chuẩn bị đòn sau. Không tự thả hết suất.

Khi hết mối nối, tìm vòng kín quanh đoạn vừa nối hoặc gốc gần nhất. Kiểm từng vạch, mọi góc đủ bốn ô và giờ qua từng điểm. Hai vòng minh hoạ có chu vi 4 × 40 = 160 và 4 × 80 = 320 px. Chia cho 333 được khoảng 0,48 và 0,96 s trước trễ. Nếu chưa có gốc nào thì đi quanh vùng của đòn dự kiến. Không có vòng kín thì đi sang đoạn sạch còn lối tiếp. Không dùng việc chạy qua lại giữa hai ô làm vòng. Nếu chỉ còn trú để sống thì ghi lý do và thời gian. Có đích mới thì rời vòng theo B5. **CHỜ NGƯỜI DÙNG ở gói nối** về suất giữ lại và cỡ vòng theo cả hai câu A8.

## B8. Hàm bị bỏ và nghĩa vụ chuyển sang ray

Bảng áp dụng khi ray nhận việc trong pha đánh. Giữ nguyên đường cũ lúc tắt và trong pha farm nhiều thùng. Cột cuối ghi dòng của `nao_pro/kiem_pro.py` tại `76d4c56` để tìm tình huống bàn tay gốc. Dùng lại tình huống để kiểm nghĩa vụ trên ray. Không sửa ca cũ. Các biến thể ghi thêm là ca cần dựng, chưa phải kết quả kiểm ray.

| Nơi bỏ cách lái cũ [MÃ] | Ai chịu trách nhiệm khi ray nhận việc | Bàn tay đối chiếu |
|---|---|---|
| `di_khe.py:138` · `huong` | `lai_ray.py` giữ trục, xét tốc và chọn phím theo vạch thật. | 2184–2197 |
| `di_khe.py:24` · `LAC` | `lai_ray.py` bỏ lắc theo khoảng cũ. Khi chờ, kiểm biên và ô đặt trên cả lượt đi về. | 2312 |
| `di_khe.py:27` · `_can` | `lai_ray.py` xét chỗ thân khi phím ăn và giới hạn căn khi chậm. | 2194,2197 |
| `di_khe.py:41` · `_can_goc` | `ray.py` tính từng góc đến đúng điểm bấm của hẹn. | 2316 |
| `di_khe.py:60` · `_du` | `ray.py` so dư thoát và dư tới giờ nối trước khi cho căn. | 2194,2316 |
| `di_khe.py:75` · `_sua_mong` | `duyet_ray` so tiếp tục với sửa lệch ở cả hai mức trễ khi dư mỏng. | 2286–2288 |
| `di_khe.py:107` · `_duyet_keo` | `duyet_ray` tính lại từ cuối quãng kéo cho cả phím dự phòng. | 2294–2302 |
| `di_khe.py:130` · `_duoi_chay` | `ray.py` bỏ hẳn lệnh cấm một bên cháy. Chỉ kiểm thân theo giờ. | 2292 |
| `nao_pro.py:1196` · `_huong0` | `lai_ray.py` nhận đúng chủ phím và giữ cửa chạm ở đoạn cuối. | 2349–2354 |
| `nao_pro.py:1293` · `_huong` | `duyet_ray` kiểm lại cả đề nghị gỡ kẹt trước khi đổi phím. | 1058 |
| `nao_pro.py:1302` · `_huong_nc` | `ray.py` tìm thẳng trên các vạch và phân biệt kẹt một bên với hai bên. | 2191–2193 |
| `nao_pro.py:1469` · `_huong_diem` | `duyet_ray` xét thân, trôi và vật mới bịt trên cả hướng định dùng lẫn hướng thay. | 1798–1802 |
| `nao_pro.py:1951` · `_dnc_can` | `lai_ray.py` bỏ lần căn quá lâu khi nhịp dài hoặc tốc vừa đổi. | 2196–2197 |
| `nao_pro.py:1403` · `_diem_gio_tha` | `ray.py` tính lúc vào hộp sau khi bẻ hướng thật. | 1845–1846 |
| `nao_pro.py:1441` · `_diem_chot_huong` | `duyet_ray` bắt buộc quét trượt và thử bịt với mọi phím cuối. | 1296–1307 |
| `nao_pro.py:1696` · `_doi_duong` | `ray.py` xét lối qua 96 khi đường xuống bị kéo muộn. | 2303–2306 |
| `nao_pro.py:1279` · `_thang_noi` | `lai_ray.py` giữ thẳng giữa hai quả khi cả đoạn còn thông. | 2111 |
| `nao_pro.py:1268` · `_lac_khe` | `lai_ray.py` kiểm lệnh còn trôi, ô thả và hạn chờ trước mỗi lần nhích. | 2103,2312 |
| `nao_pro.py:1640` · `_tra_ban` | `ray.py` tính dư của cả đường và giờ cháy tại chỗ đang đứng. | 2039 |
| `nao_pro.py:1646` · `_tra_vong` | `ray.py` kiểm hạn kể cả khi việc khác xen vào hẹn. | 1915 |
| `nao_pro.py:1657` · `_gio_hop` | `ray.py` tính hai lượt trôi mỗi góc và không cộng lại phần đã vào vạch. | 1846,1915 |
| `nao_pro.py:1676` · `_thu_khe` | `duyet_ray` kiểm cả dư lúc vào và quyền nhích ra xa tia. | 2039–2042 |
| `nao_pro.py:1686` · `_hen_lai` | `ray.py` loại hẹn đã lỡ và kiểm lại hẹn khi tới lượt lái. | 2047 |
| `nao_pro.py:2317` · `_huong_lech` | `lai_ray.py` giữ một hướng hợp lệ và chuyển đúng bên đặt. | 2103 |
| `nao_pro.py:2331` · `_san_sang_lech` | `duyet_ray` xét tư thế đang đi và hạn gửi. Không đòi nhả hai phím. | 2103,2132 |
| `nao_pro.py:34` · `_lop_tru` | `ray.py` tách trạng thái trú khỏi đường theo ô. | 1541 |
| `nao_pro.py:1775` · `_boc_tru` | `duyet_ray` không đi qua lớp bọc sân và cửa đi cũ do `nao_pro.py:153` cài. Giữ lớp bọc trên nhánh nền. Không cho kết quả trú lọt sang sân thử đặt. | 1534,1541 |
| `nao_pro.py:1787` · `_tim_tru` | `ray.py` kiểm đường vào, vùng trôi và chỗ trú suốt đợt. | 1517–1525 |
| `nao_pro.py:1828` · `_them_tru` | `ray.py` giữ phương án trú trên vạch khi đường ô rỗng. | 1538 |
| `nao_pro.py:1843` · `_dat_tru` | `ray.py` lưu riêng điểm, bên, giờ tới và dư của lần trú. | 1576 |
| `nao_pro.py:1846` · `_cat_tru` | `ray.py` tách chỗ trú khỏi đích đánh cùng ô khi đổi việc. | 1576 |
| `nao_pro.py:1856` · `_tot_tru` | `ray.py` truyền đúng tuyến trú đã chọn cho bộ lái. | 1538 |
| `nao_pro.py:1859` · `_chi_tru` | `ray.py` nhận lối trú duy nhất nếu qua kiểm máy áp. | 1609 |
| `nao_pro.py:1863` · `_chon_tru` | `ray.py` so lại dư khi máy tới gần. Không để lựa chọn trú xoá đường rút. | 1576 |
| `nao_pro.py:1877` · `_la_tru` | `lai_ray.py` kiểm đúng điểm và giờ của tuyến trú, không chỉ so ô. | 1576 |
| `nao_pro.py:1881` · `_duyet_di_tru` | `duyet_ray` kiểm lại từ cuối lệnh tới đúng điểm trú sau trôi. | 1525,1576 |
| `nao_pro.py:1888` · `_sau_tru` | `lai_ray.py` cập nhật trạng thái trú theo quyết định cuối. | 1538 |
| `nao_pro.py:1892` · `_huong_tru` | `lai_ray.py` không đảo vào tia. Giữ thân trong quãng đã duyệt. | 1525,1538 |
| `nao_pro.py:1931` · `_huong_diem_tru` | `lai_ray.py` tính cả độ trôi khi giữ điểm và lúc ra khỏi đó. | 2095–2100 |
| `nao_pro.py:1944` · `_ghi_tru` | `lai_ray.py` ghi khi nhận và mất chỗ trú cùng chủ phím. | 1576 |
| `duong_nc.py:674` · `duong_co_khe` | `ray.py` kiểm lại giờ, vật cản và tia của tuyến thay thế. | 2059 |
| `duong_nc.py:665` · `keo_px` | `duyet_ray` giữ phép tính kéo vì chéo bịt và kiểm cả thân sau kéo. | 2301–2305 |
| `duong_nc.py:347` · `bang_px` | `ray.py` cộng quãng thật từ phía đang đi tới phía rẽ. | 1661–1665 |
| `duong_nc.py:320` · `quang_duong` | `ray.py` lưu đúng trục, hướng vào và số lần đổi phím. | 1846 |
| `duong_nc.py:339` · `px_ca_duong` | `ray.py` tính quãng từ x, y thật, kể cả khi đã nằm trên đường. | 1674 |
| `duong_nc.py:211` · `lan_doc` | `ray.py` kiểm riêng hai vạch dọc, ô bên và đợt cháy. | 1694–1701 |
| `duong_nc.py:234` · `lan_ngang` | `ray.py` xét ô dưới theo giờ, không cấm vì một hàng cháy. | 1706,2292 |
| `duong_nc.py:377` · `lan_doc_diem` | `duyet_ray` thử bom mới khi phím cũ còn trôi dọc. | 1249,1307 |
| `duong_nc.py:592` · `lan_ngang_diem` | `duyet_ray` kiểm trượt vì bịt phía trước lúc chạy ngang. | 1301,1706 |
| `duong_nc.py:455` · `mot_cot` | `ray.py` giữ khả năng chạy tiếp khi chỉ cột chủ cháy. | 1698 |
| `duong_nc.py:460` · `mot_lan` | `ray.py` cộng mọi ô có tia đồng thời. Không sinh vạch mới. | 1701,1706 |
| `duong_nc.py:188` · `thoat_doc` | `duyet_ray` kiểm trôi khi đảo và quãng phải chạy bù. | 1872 |
| `duong_nc.py:631` · `diem_dung` | `ray.py` kiểm cả quãng chờ, vật bịt và hướng trượt. | 1050,1297 |
| `nao/giu_phim.py:16` · `chon_huong` | `lai_ray.py` dùng hướng của tuyến đã duyệt thay cho hướng tìm theo ô. | 2184–2190 |
| `nao_pro.py:121` · `huong_dung` | `duyet_ray` ngăn ép tường gây trượt sang lửa hoặc vô tình đá bom. | 1050,1307 |

**Ca cần bổ sung cho các dòng trên.** [ĐO, soi #8–#12, `tai_lieu/phan_tich/20261223_di_khe_soi2.md:3–6,10–11`]

- Ở ô 97, thử bịt 112 làm trượt vào 98. Thử bịt 98 sau 8,33 ms và bịt 82 sau 12,5 ms [MÃ `kiem_pro.py:1296–1307`]. Thử cả phím dự phòng, mẫu dài và khi vừa đổi tốc. Canh thêm cảnh ép tường 070605 giây 40 và thùng chéo vỡ 114418 theo SO_DO.md:48.
- Với ô 69, giữ ba mốc gốc ở `kiem_pro.py:2286–2288`. Dựng thêm bốn biến thể dư dưới 50 ms theo báo cáo soi đi khe. Với ô 97, bịt chéo 113 và cho tia tới sau 60 hoặc 75 ms. Không để dự phòng trả lại phím xuống vừa bị bác.
- Từ cùng vị trí lệch xuống 12 px của ca cũ, thử giữ lên rồi giữ xuống. Phải phân biệt trôi vào lửa với trôi ra. Từ ô 95 cho tia tới sau 85 ms, cho máy áp sát và thử cả khi `tim2` rỗng. Tại điểm chờ phải có S < 256. Khi xê dịch phải có S < 316. Vị trí khởi đầu của ca cũ không tạo thêm vạch.
- Kiểm hẹn 67 → 158, đường chữ Z và hẹn xen việc khi đã lệch 19 px [MÃ `kiem_pro.py:1845–1846,1915`]. Thử lại 232433 giây 92 và 94,94 cùng 125856 giây 89,55 [soi #12]. Không mất hạn vì tính lặp quãng vào làn. Không để thân mải căn khi bị chậm.

**Giữ phép thử dù bỏ nơi gọi cũ.** B7.2 vẫn cần `_phim_duoc`, `_truot_tia`, `_mot_quet`, `quet_phim`, `truot_vao_tia`, `di_dung.truot` và `di_dung.diem_truot`. Dùng `nua_o.chong`, `bom_roi`, `bom_roi_diem` và `CuaPro.bom_chac`. Không khôi phục `_duoi_chay`. Không nối lại móc trú trong `_chon`. Giữ xử lý nối tiếp và thử máy áp ở B7.6.

## B9. Đặt phần mới và bật theo việc

- `nao_pro/ray.py` dựng mạng, tìm tuyến có giờ, kiểm lối ra, lập bản đồ giờ tới và tìm vòng. Trả từng điểm, bên, hướng vào, giờ tới, giờ bấm, hạn đổi hướng, quyền cắt, dư nhỏ nhất, đường lui và sân đã dùng. Phân biệt đang tìm dở, không tới được đích và thật sự hết lối sống.
- `nao_pro/lai_ray.py` nhận tuyến và bản bàn giao B7.5. Việc đang làm phải đưa **điểm, hạn, bên thả, quyền điều khiển và lý do rời**. Bộ lái giữ hướng đã chốt, bước cắt đang làm và cờ vừa cắt. Mỗi nhịp trả đề nghị hướng, phần phải giữ, thời điểm đổi phím và lý do cần trả quyền hoặc tìm lại. Bộ lái không tự gửi Space.
- `nao_pro/cua_pro.py` đặt `duyet_ray` theo B7.2 và cung cấp sân cho từng khả năng đặt hay kích. `nao_pro/vong_noi.py` dùng giờ tới và tư thế của ray. `nao_pro/nao_pro.py` là nơi duy nhất chốt cả hướng và Space theo B7.1. Tên các hàm mới của gói 1 theo bàn giao sau khi đo. Không sửa `nao/` hay `mon/`.
- Chỉ có **một khoá tổng `nua_o.ray`**. Nếu thiếu hoặc tắt, mọi khoá con vô hiệu. Không tạo trạng thái hay cài móc của ray, không đổi thứ tự gọi, giờ bấm, phím, Space hay log của nền. Pha farm trên 14 thùng cũng dùng nguyên lối cũ. Bật tổng trong pha đánh thì dùng chung sân, duyệt cuối, cứu nguy, bàn giao và ghi log từ gói 2. Khoá con chỉ chọn việc nào giao ray lái. Nối cần có giờ tới, đặt và thoát. Vòng chờ cần nối. Món cần bàn giao và các cửa B7.4. Việc chưa bật vẫn phải đề nghị qua B7.1. So lúc tắt theo B11.

## B10. Đo
**Phạm vi.** Thước đọc bản ghi, không gọi lại não. Dùng mẫu (t, x, y) của mình, `luoi`, `bong`, `tia`, `do` và sự kiện `sk`. Chỉ lấy pha đánh còn tối đa 14 thùng, mình sống và không bị nhốt. Bỏ cặp mẫu cách trên 0,1 s hoặc nhảy quá 12 px. Ô tính theo P. Đoạn thẳng gồm các bước liên tiếp cùng trục và cùng chiều, mỗi bước ít nhất 0,5 px. Đứng trên 0,06 s thì ngắt. Giữ dung sai nhận vệt của bản trước. Khi đi dọc, độ lớn lệch ngang nằm trong 17 ± 2,5 px. Khi đi ngang, độ lệch xuống nằm trong 8,5 ± 2,3 px. Chỉ nhận vạch đi được theo B1. Dung sai này chỉ dùng để đo vệt.

**Số chính khi rời đường không lý do** bằng (tổng px chạy trên đường / 40) chia cho số lần rời không lý do. Đơn vị là ô chạy trên đường mỗi lần rời. Cùng hàng phải báo số lần, lần/phút và **% giờ ở ngoài không lý do** bằng 100 × tổng thời gian ở ngoài không lý do chia tổng thời gian hợp lệ. Nếu đã đi trên đường mà không rời sai lần nào thì ghi 0 lỗi và để trống thương số. Không đi trên đường thì ghi thiếu mẫu cho thương số. Vẫn báo thời gian ở ngoài. Mức đích **đặt sau số gói 1, bàn với người dùng**. Luật chơi vẫn là mọi lần rời ngoài bốn lý do đều tính lỗi.

**Ba số nửa ô có mẫu số khác nhau.** [ĐO cũ, soi #28] Dòng 0 của `do_buoc2` lấy 100 × `muc_tren` / `muc_co` theo giây [MÃ `cham/do_buoc2.py:97–114`]. Với % px có đường, chia số px trên vạch cho số px đi ở nơi có đường cho hướng đó. Với % mọi px, chia số px trên vạch cho toàn bộ px hợp lệ. Nhân từng thương với 100. Không đem mức đích của dòng 0 áp cho hai số đo bằng px. Dùng cùng phiên bản thước để đo lại hai lô 26 và 27 trước khi so.

| Số | Tính từ bản ghi |
|---|---|
| 1. Đổi hướng / giây | số đoạn thẳng bắt đầu ÷ giây pha đánh (cách của `doan.py`) |
| 2. Đoạn thẳng mức giữa | trung vị độ dài px các đoạn thẳng; kèm % đoạn ≥ 40 px, % quãng đường nằm trong đoạn ≥ 80 px |
| 3. Lần rời đường không lý do | Tính từ mẫu cuối trên đường tới mẫu đầu lên lại hoặc hết quãng. Đổi bên 6 px và rẽ đúng G đủ bốn ô với chỗ hở không quá 12 px theo quy ước cũ không phải rời đường. Chỉ trừ đúng phần thực hiện một trong bốn lý do. |
| Hai bên bị chặn | Kiểm từng đoạn thực sự bị kẹp theo B1. Đánh dấu riêng đoạn cụt để tính theo cả hai phương án. |
| Nhặt món | Đối chiếu món ở ô P hoặc ô kề và lúc lấy món trong khúc rời hay trong 0,3 s sau đó. Chỉ tính phần đi lấy món. |
| Chạm hoặc Đinh | Đối chiếu `pro_cham`, `pro_dinh_dat` hoặc `pro_luot_mo` tới `pro_luot_xong` với phần làm việc thực tế. Không miễn cả khúc chỉ vì có sự kiện. |
| Việc bắt buộc ở giữa ô | Tách đúng phần B7.5 còn chờ quyết định. Trình cả kết quả tính lỗi và kết quả đếm riêng. Bóng điều khiển cũ không tự được miễn. |
| 4. Lần cắt ở giao điểm | Kiểm đúng ca B1. Hai vạch phải khác trục, chung Q và thiếu đúng ô chéo. P chỉ ở Q, trừ phần nối 7,5 px ở ô trên của ca 2 và 4 với dung sai đo cũ 2 px. Khúc rời không quá 40 px. Đếm riêng số lần, số lần mỗi phút và giây ở ngoài. |
| – **cắt quá một ô (LỖI)** | như trên nhưng P sang ô thứ hai hoặc khúc rời > 40 px; hoặc hai lần cắt liền mà ở giữa không qua G đủ 4 ô. Đích 0 |
| 5. Phần quãng đường trên vạch | Báo riêng % px có đường và % mọi px. Tách dọc và ngang. |

| Dòng người dùng chốt | Con số | Nền lô 27 | Đích | Script |
|---|---|---|---|---|
| Không rời đường vô lý | Số ô trên đường mỗi lần rời vô cớ, số lần, lần/phút và % giờ ở ngoài vô cớ | Nhãn cũ có 149 lần trong 371 s. Phải đo lại cùng thước. | | Gói 0 đối chiếu với `lydo_bac.py` cũ. |
| Cắt đúng một ô | lần cắt / phút · cắt quá một ô | chưa có | theo dõi · 0 | gói 0 |
| Chạy một mạch | đổi hướng mỗi giây | 18,4 | ≤ 6 [dự đoán của bản trước] | `doan.py` |
| Chạy một mạch | đoạn thẳng mức giữa | 8,6 px | ≥ 40 px = 1 ô [đoán] | `doan.py` |
| Nửa ô theo giờ | % giờ trên đường trong thời gian đi nửa ô được ở pha đánh, dòng 0 | 51,38 % | ≥ 75 % theo bản trước. Mức 80–85 % chỉ là dự đoán cũ. | `cham/do_buoc2.py` |
| Nửa ô theo quãng có đường | % px có đường | 45,8 % theo thước nháp [soi #28] | | Gói 0 đo lại. |
| Nửa ô theo toàn quãng | % mọi px | 42,93 % theo thước nháp [soi #28] | | Gói 0 đo lại. |
| Ngang = dọc | % trên đường lúc đi dọc · ngang | 49,2 · 38,2 % | chênh ≤ 5 điểm [đoán] | `do_buoc2.py` |
| Luôn đang nối | % thời điểm có hẹn nối; giây ở cùng một ô > 0,3 s | 49 %; chưa đo | ≥ 70 % [đoán], gói 4 | `ray_vi_dich.py`; gói 0 |
| Không dính | dính / hết đường | 0 / 1 | 0 / 0 | `do_buoc2`, `bang_diem` |
| Nối không tụt | gốc nối; quả cuối ≤ 0,35 s | 22,6 %; 42 % | không thấp hơn nền | `bang_diem` |
| Đinh | Số lần dùng, trúng, gặp khiên và hụt | 9 lần dùng, 9 trúng, 0 khiên, 0 hụt | Không tụt. | `bang_diem` |
| Bóng điều khiển | Ghi riêng lệnh, ô bom hiện, lây và ích. | Có 3 lần gặp khiên và 6 lần hụt. Trong 3 + 6 = 9 lần dùng, có 0 lần trúng [soi #29] | | `bang_diem` và đối chiếu lệnh với bom. |
| Phi tiêu | Tách dùng, trúng, gặp khiên và hụt. | Không có lần ném. | Thiếu mẫu. | `bang_diem` |
| CPU | nhịp não p50 / p99 | đo lại ở gói 0 | ≤ +0,5 / +2 ms; máy ≤ 50 % | phát lại |
| (theo dõi, KHÔNG có đích) | đổi đích khi chưa tới, mỗi giây | 7,1 | – | `ray_dich_nhay.py` |

Nền chạy lại 23/12: `do_buoc2.py --cu 040054 040409 040723 041037 --moi 095952 100307 100621`, `doan.py`; gốc nối, từng món, 149 lần: NOI_TIEP.md.

**Đối chiếu Bóng điều khiển.** Ghi từng lệnh đặt, kích và bấm lại với giờ, ô định đặt, hướng và tư thế. Ghép với mã bom mình, giờ hiện và ô hiện thật. Tách đúng ô, lệch ô, kích thành đặt và chưa rõ. Ghi riêng quả nào lây, lúc lây và ích thực tế theo kết quả trúng, khiên hoặc hụt. Không lấy 0 trúng làm sàn “không tụt”. Đối chiếu cách nhận quả ở `nao_pro.py:2344–2361,2376–2393`. Để đối chiếu số nền, lọc từng món ở cùng pha của ba trận lô 27 trong `bang_diem`. Đếm riêng từng kết quả rồi cộng số lần dùng. Nếu thiếu bằng chứng thì ghi chưa rõ.

**Log từ gói nối não.** Mỗi nhịp ghi giờ mẫu, vị trí, phím đang giữ, chủ đề nghị, chủ được giao, lệnh cuối và lý do bị bác hoặc đổi chủ. Ghi từng lần đổi đích trước và sau chọn, kể cả A → B → A, lúc chốt, G dự kiến và G thực qua. Ghi từng hẹn nhận, dời, bỏ hoặc bấm cùng gốc, điểm, hạn, bên, giờ tới, dư và kết quả thoát. Ghi riêng lúc dùng cứu cũ. Không suy các lần đổi ấy từ `qd` thưa.

Đo thời gian có 2–3 gốc bằng cách cộng thời lượng các khoảng có đúng số gốc đang nằm. Ghi thời gian không có vòng kín, thời gian ở lại hay quay lại vùng hai ô và số lần đảo sau G. Phân biệt nhích có hẹn với chạy lặp không có việc. Kiểm ngang dọc ngang quyền bằng các lựa chọn cùng giờ và cùng số rẽ.

## B11. Chặng và lô thật đầu tiên

**CHỜ NGƯỜI DÙNG chọn thứ tự.** Cả hai cách đều giữ nguyên chiến thuật, khoá tổng ở B9 và bộ kiểm dưới đây. Lọc trên bàn giả và bàn với người dùng trước khi qua gói sau. Lô thật đầu tiên chỉ đánh bản mới.

- **A. Claude chính đề xuất gộp gói 2 và 3 trước lô thật đầu tiên.** Làm và lọc từng gói. Chỉ đánh lô khi cả múa và nối đều chạy trên ray. [ĐO lô 27, soi #22] Lọc các quyết định `qd` pha đánh chuyển từ múa, chờ, nhặt, farm hoặc đòn lẻ sang nối. So độ lệch lớn nhất trên hai trục với 15 px. Có 79/139 lần ở ngoài hộp. Chiều ngược lại có 58/143 lần. Ví dụ ở 095952 giây 47,333 và 60,124. Từ lệch 17 px về tâm mất 17/333 tới 17/290 s, tức 51–59 ms trước trễ. Gộp hai gói tránh phải về tâm theo cách nối cũ và mất giờ nối khi đổi việc.
- **B. Giữ thứ tự cũ.** Sau gói 2, đánh lô đầu chỉ với bản mới. Múa chạy trên ray, nối vẫn dùng cách cũ. Đo riêng các lần bàn giao ngoài hộp, thời gian căn và hẹn lỡ. Phải kiểm giờ tới, thoát và bàn giao hai chiều trước lô này. Sau đó mới làm gói 3 và so lại. Rủi ro là nối trễ và thân rời đường khi chuyển việc.

**Bộ kiểm bắt buộc ở từng gói từ 0 đến 5.** Chạy lại đủ **347 bàn tay, 187 cảnh và diễn tập** [ĐO nền `NOI_TIEP.md`, mục `20261223_0815_nen`, soi #30]. Kể cả phương án A cũng kiểm riêng từng gói. Claude chính chạy kiểm dài. Giữ nguyên mọi ca cũ. Đối chiếu cùng đầu vào khi tắt với nền `12dc93c` theo từng quyết định, hướng, Space, hẹn và log. Báo riêng sai khác với `76d4c56`. Không lấy nhánh lô 27 thay cho nền tắt. Với mỗi gói, ghi dính, bí, farm, nối, từng món và chi phí nhịp. Ghi ngoại lệ, thiếu mẫu và ca không chạy được. Không suy từ kết quả nền ra kết quả mới.

| Gói | Phần làm và kiểm thêm ngoài bộ chung | Điều dễ sai |
|---|---|---|
| 0 | Chốt phiên bản thước B10. Claude chính duyệt trước khi đưa thước vào `cham/`. Thử vệt dựng tay và đo lại lô 26, 27. Đo CPU nền trên cùng máy. | Một lần rời dài có thể làm số lần/phút giảm trong khi giờ ngoài đường tăng. |
| 1 | Chạy tìm và lái ngoài não trên sân lô 27. Lấy đích từ bot thật và mô phỏng trôi. Đo lại liên thông B1 và mọi số đánh dấu ở B3. Giữ cả đích tồn tại dưới 0,1 s. Vẽ lại hình đoạn 2 và 3, cùng vệt thật và vệt thử theo P của SO_DO.md:209. Cho người dùng xem video đặt hai vệt cạnh nhau trước lô. Kiểm từng khúc theo B2, kể cả khi trôi. | Mô phỏng có thể bỏ sót kéo sớm, khe sạch sau và giờ tới sai ở G đầu. |
| 2 | Nối ray vào múa, né, nhặt, đòn lẻ và farm ít thùng. Bật luồng chung B7, log, quả chen và bàn giao. Thử hết hướng ở chỗ sạch, nhịp nhẹ, cứu khi đường ô rỗng và đổi đích sát hạn. Giữ yêu cầu cũ là không dính. | Phím dự phòng có thể lọt cửa hoặc làm mất lối rút sau Space. |
| 3 | Nối theo giờ ray, thả trên đường và kiểm thoát sau từng quả. So gốc nối, nối sát và vòng hai quả với nền. Giữ yêu cầu gốc nối trên bàn giả không thấp hơn nền. Chạy lại 153220 giây 135 [soi #30]. | Hẹn có thể trễ vì tính thiếu trôi hoặc trừ hai lần quãng tới hộp. |
| 4 | Giữ 2–3 gốc, chọn vòng và đến đúng giờ. Thử khi chưa có gốc, hết suất, không có vòng kín và hạn 301 ms, tức nhiều hơn 300 ms đúng 1 ms. Đo tỷ lệ có hẹn, thời gian ở một chỗ và thời gian lặp hai ô. | Bot có thể lắc thay cho đi vòng hoặc dùng hết suất nối. |
| 5 | Nối đường tới chạm và Đinh. Kiểm Bóng điều khiển và Phi tiêu. So bảng từng món. Dựng ca kích thành đặt, qua ranh và giữ mặt sau ném khi chưa đủ mẫu thật. | Kích có thể sinh bom kề. Giao lại quá sớm sau Đinh hoặc Phi tiêu có thể mất lối ra. |

**Thử ở gói 1.** Cho cả hai bên, hai chiều, hai trục và các mức trễ 0, 8,5 và 28,5 ms như `kiem_pro.py:2202`. Thử một bên cháy, hai bên cháy, tia cắt ngang, G có ba ô cháy, bốn ca cắt, hai G thiếu liền, đường cụt, mép sân, bịt trước mặt, rẽ sau thả, nhích hụt và quá tay. Thử đổi đích A → B → A, nhịp quá 2 ms, mất lối quay và đổi sân khi đang tính. Không nối tắt tới G đầu, không chờ ở O, không bỏ khe đến muộn và không dùng tầm giả khi thiếu hồ sơ. Kiểm lại các góc trên cả hai hình.

**Trước gói nối não phải thử cắt góc trong game thật.** Dùng góc chữ L ở ô xuất phát. Thử bốn ca B1 và hai phía khi sân cho phép. Ghi những ca không dựng được. So phím, hình, giờ kéo và điểm nhập lại theo B1 với mô phỏng. Chưa có vệt bấm trọn thì ghi chưa xác nhận. Đây là phép thử góc riêng, không phải lô đánh đầu ở A hay B. Hỏi hai câu A8 khi làm tới nối và chọn vòng.

## B12. Chạy lại số đo; điều chưa chắc
`PY=~/SacNuocAutoClick/.venv/bin/python`. Script `ray_*` đọc / ghi `.pkl` cạnh nó; dữ liệu tạm đang ở scratchpad `ray_tk/`. Thứ tự: `ray_doc_vet.py TRẬN…` (vết, phím) → `ray_do_mang`, `ray_do_troi`, `ray_do_nhat`, `ray_ra_bom`; `ray_dump_san.py CÂY_76d4c56 TRẬN s_TRẬN.pkl` qua `do_dac/nang.sh` → `ray_thu_ray`, `ray_soi_ca`, `ray_su_kien`, `ray_dich_nhay`, `ray_vi_dich`.
Bản chép trong `do_dac/` đã chạy thử lại với trận 100621, trừ `ray_dump_san` và `ray_soi_ca` (chỉ chạy bản gốc ở scratchpad). Xoá `.pkl` sau khi dùng. Soát bản mẫu ở B3: scratchpad `ray_gom/soat_mau2.py` (đọc `ray_tk/s_*.pkl`, ~50 s); chỗ rẽ sai của đoạn 2: `ray_slide/kt_goc.py`; ca thật B1: `ray_slide/ca.py`.

Chưa chắc:
- Rẽ ngay sau khi thả bom trên đường: chưa đo. Đuôi lệch lúc chạy thẳng: chưa rõ gốc.
- Bốn ca B1 đang chờ số gói 1 và thử game thật theo B11. Vệt gần góc chưa chứng minh được cả bài bấm.
- Thời gian kéo 25–78 ms ở SO_DO.md:43 có thể dài hơn 17/333 s ≈ 51 ms. Phải tính lại đường từ lúc và chỗ hết kéo theo B7.2.
- Nhặt ở lệch 18–20 px: 7 / 9, mẫu nhỏ.

# PHỤ LỤC. Giữ đích: TẠM GÁC, chỉ theo dõi số (KHÔNG code)
Người dùng ~13:25: "kể cả đổi thì do đoạn thuật toán move chứ 9,2 làn/s kh liên quan". Có ray rồi thì đo lại cảnh chạy ra rồi quay lại; chỉ mở lại phần này nếu người dùng bảo.
- **Số nền** [ĐO phát lại lô 27, 375 s, `ray_dich_nhay`, `ray_su_kien`, `ray_vi_dich`; phát lại nên có thể khác lúc chơi thật một ít]: đích đổi 9,2 lần / s; chưa tới đã đổi 7,1; nhảy xa hơn 1 ô 5,7; quay lại đích vừa bỏ trong 0,3 s: 1,9. Một đích giữ được giữa 0,055 s. 84 % lần đổi khi chưa tới: trong 30 ms trước đó không có bom mới, bom mất hay lưới đổi. Đổi nhiều nhất: múa → múa 766, chờ → chờ 618, múa ↔ chờ 1.064.
- **Chỗ chọn lại mỗi nhịp** [MÃ], để tra khi cần: `nao/viec.py:194` gọi `_chon` ở mọi nhịp đủ; `nao_pro/nao_pro.py:814–851` xếp điểm, 866 ghi đè `self.dang`; điểm cộng `giu_dich` chỉ khi cùng việc và cùng ô (`nao/viec.py:111, 120, 131`, `nao_pro.py:677, 689, 706`); thay đích sau khi chọn: `_thu_loi` 857, `_rut_chac` 859, `_chon_tru` 864, `_noi_tiep` 1929.
- Luật khoá đích và bảng sự kiện của bản sáng: xem `git show c9db599:…` mục B4. Không dùng.

# Thay đổi 23/12 chiều (so với bản sáng)
1. Giữ đích: A7 / B4 thành phụ lục TẠM GÁC. Bỏ khoá đích khỏi B5, B6, B8, B9, B11; ở B10 chỉ còn là số theo dõi, không có đích. A1 bỏ "lỗi thứ hai: đổi ý liên tục".
2. B5 viết lại: đích đổi thì chạy tới giao điểm kế mới rẽ; quay đầu giữa đoạn chỉ vì `nguy` / `chan`; ghi rõ giới hạn 8,3 lần rẽ / s.
3. Giao điểm thiếu một ô: chốt A, là lý do thứ tư. B1 có bảng 4 ca với toạ độ rời / lên lại đường, 5 điều cấm, ca thật 100307, số của cách B bị bác.
4. Tách "cắt một ô" (lý do 4) khỏi "đi thẳng qua giữa ô" (lý do 1), có điều kiện hình học cho từng loại.
5. Cách gọi: mỗi ô có 3 đường cố định trái / phải / dưới; toạ độ và cách vẽ theo điểm (x, y + 4). Bỏ cách nói đường ngang chung của hai hàng.
6. Điều kiện rẽ: đủ 4 ô, chỉ rõ ô thứ tư là ô chéo với Q. Bộ tìm đường thêm trạng thái "vừa cắt".
7. Lỗi bản mẫu: `tuyen.py` thiếu ô chéo (3 chỗ ở đoạn 2); soát thêm thấy `ray_thu_ray.py` không dính lỗi đó nhưng cho cắt hai lần liền (2,3 % tuyến). Thêm bảng SỐ PHẢI ĐO LẠI; bỏ "33 còn 11" và "48 còn 6" khỏi phần A.
8. A8: câu 1 đã trả lời (A), câu 2 lấy B; hai câu còn lại chuyển sang hỏi ở gói 3–4.
9. B10: thêm cách tính từng số từ bản ghi, thước riêng cho lần cắt và "cắt quá một ô", % quãng đường trên đường.
10. B11: gói 1 đo lại số của bản mẫu và thêm ca tay (bốn ca cắt, hai giao điểm thiếu ô liền nhau, đích đổi giữa đoạn); gói 2 không còn khoá đích.

# Thay đổi sau soi vòng 1

So với chính bản thiết kế ở `541265e` (nội dung từ `12dc93c`), các thay đổi là những mục sau.

1. A4–A7 làm rõ lúc rẽ gặp lửa, thả, chờ, cắt và đổi đích.
2. B1 tách nút theo bên và theo ca cắt. Ví dụ 100307 có riêng quãng nhập vạch. Các số liên thông phải đo lại.
3. B2 giới hạn chứng minh ở thân đoạn. Phần này tính lại biên sau trôi và đường thoát chữ thập. Phải kiểm mọi mốc đổi ô, đổi dốc và đổi tia.
4. B3 giữ các lượt tới khác giờ, so giờ thật trước và bỏ kết quả hết hiệu lực. B5–B6 chốt theo điểm bấm đầu, kiểm đường lui từng nhịp và ưu tiên lối thoát sau quả chen.
5. B7 quy về một nơi duyệt hướng cùng Space. Giữ các cửa đi, đặt và món. Hai bên phải kiểm trước khi giao phím. Cứu cũ luôn tính lỗi.
6. B8 đối chiếu từng hàm với nghĩa vụ và bàn tay. B9 thống nhất khoá tổng và các khoá theo việc.
7. B10 tách ba mẫu số nửa ô, lấy số ô trên đường mỗi lần rời vô cớ làm chính và ghi kèm giờ ở ngoài. Bổ sung log và đối chiếu Bóng điều khiển.
8. B11 trình hai thứ tự đánh lô. Phải thử góc trong game trước khi nối não. Đường cụt, việc buộc vào giữa ô, suất dự trữ và cỡ vòng vẫn chờ người dùng.
