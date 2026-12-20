# Tư duy NỀN TẢNG cho não chuyên nghiệp (HLM36) · bản đề xuất 20/12/2026

> **Người dùng đã trả lời các câu hỏi cuối file (20/12/2026 ~08:10): xem [thao_luan_slide_20261220.md](thao_luan_slide_20261220.md) mục 5. Chỗ nào file này khác mục đó thì THEO MỤC ĐÓ** (ví dụ: 2 bot đấu bình thường, không làm chậm; không để dành Đinh, đan xen bom và món; giẫm bẫy không được chạm ngay; hộp Bóng điều khiển hiện là địch đã biết; không nhặt thú; rank không có khiên tự động).

**Trạng thái: CHỜ NGƯỜI DÙNG DUYỆT. Chưa có dòng nào ở đây được đưa vào code.** Đề bài: [thao_luan_slide_20261220.md](thao_luan_slide_20261220.md). Mảng tấn công (dồn địch, nối nhiều tầng, phép tính trúng / hụt) ở `pro_tan_cong.md`; file này chỉ lo phần nền: di chuyển, giữ mạng, tài nguyên, đọc đối thủ, cách tập.
Nhãn nguồn: **[ĐO]** số đo trong game của mình · **[MÃ]** đọc từ mã game (`bo_nho/TOAN_BO.md`) · **[VIDEO]** 38 trận pro (`phan_tich/video/TONG_HOP_38.md`, số hai chữ số là trận) · **[SUY]** suy luận của người viết, chưa kiểm.
Từ dùng trong file: **gốc** = quả bom đặt trước; **nối** = thả thêm quả nằm trong tia của gốc để nó nổ theo; **nhốt** = bị bọc trong bóng nước; **dư** = số giây còn thừa trước khi tia tới thân; **lớp đỡ** = thứ cứu được một lần dính (khiên, Kim, pet, thú); **dx, dy** = vị trí mình trừ tâm ô đang xét, tính bằng px, dy dương là thấp hơn tâm ô (xuống phía dưới màn hình).

## 1. Tóm tắt một trang

1. **Nửa ô thật ra là "luật một phần ba".** Game chỉ tính dính khi hơn 2/3 thân nằm trên ô có tia. Thân lại nằm thấp so với điểm đứng. Nên muốn thoát một đường tia, không cần đi hết một ô (40 px): **xuống 7 px, sang ngang 15 px, hoặc lên 30 px là đủ.** Ở tốc 10 đó là 0,02 / 0,045 / 0,09 giây thay cho 0,12 giây.
2. **Một chỗ ghi chú cũ nói quá:** đứng vắt giữa hai cột chỉ thoát khi MỘT trong hai cột có tia. Hai cột kề cùng nổ thì dính chắc. Người chỉ đoán được, còn bot biết trước cột nào, hàng nào sẽ nổ nên chọn được đúng phía để lệch. Đây là chỗ mình hơn người.
3. **Thả bom, ném Phi tiêu, kích Bóng điều khiển, giẫm Đinh đều làm từ "tư thế lệch sẵn"**: bấm xong gần như đã an toàn, không cần rẽ, không cần khiên. Nhờ vậy quả nối cuối có thể sát hơn nữa (hiện 0,28–0,35 giây, có thể xuống khoảng 0,20–0,25 giây ở chỗ đủ rộng). Phải đo mấy phép trước khi tin, và tập theo 7 bậc từ dễ tới khó.
4. **Giữ mạng: 73 lần pro tự dính quy về 5 câu hỏi bot tự trả lời trước MỖI lần bấm** (lúc nổ thân mình ở đâu; nổ xong còn đường không; địch thả hoặc kích ngay thì sao; khiên / Lò xo có còn tới lúc ra khỏi tia không; ô sắp tới có bẫy không). Không thêm luật cấm lẻ.
5. **Sổ "địch còn gì".** Túi đồ của địch không đọc được, nhưng mọi lần họ dùng món đều để lại dấu trong bộ nhớ. Bot đếm: khiên, Khiên đội, Kim, lượt pet cứu, thú, Lò xo, Phi tiêu, Bóng điều khiển, Đinh. Chưa chắc thì coi như họ còn đủ. Sổ này quyết định mình được liều tới đâu và khi nào được lao tới chạm.
6. **Lò xo là một "bước đi đặc biệt"** trong tìm đường: 0,39 giây không tia nào chạm, qua một vật cản. Thoát thân, đổi bên để nối, vượt tường bom đều là cùng một phép tính. Dùng tự do cả 3 cái; cái cuối chỉ "đắt" hơn khi mình đã hết khiên.
7. **Đọc người bằng số đo, không bằng đoán.** Con số phản xạ 0,15 giây là số tạm. Mỗi trận với người thật, một script tự rút ra hồ sơ từng đối thủ (phản xạ, hay rẽ phía nào, bị ép chạy về đâu, khi nào bật khiên, bấm Kim sau bao lâu). Đủ mẫu mới đổi số.
8. **Tập 2 bot:** bot đóng vai địch phải cố ý "nhìn chậm như người", nếu không kết quả tập sẽ sai. Bản mới luôn đấu bản cũ đã đóng băng. Bốn máy Cực khó vẫn là bài kiểm an toàn bắt buộc.

## 2. Từng nguyên tắc

Mỗi nguyên tắc ghi 6 ý: **Nói gì · Vì sao · Tính thế nào · Phải đo · Kiểm · Rủi ro.** Mã phép đo (N1, L2, S3…) xem bảng ở mục 3.

### A. Nửa ô là nền của mọi thứ

#### A1. Luật một phần ba (bản đồ vị trí an toàn)
- **Nói gì.** Thân mình là một hộp rộng 32 px, cao 15 px, nằm THẤP hơn điểm đứng (từ y + 4 tới y + 19). Dính khi tổng phần hộp nằm trên các ô có tia từ 316 px² trở lên (hộp 480 px²). Nói ngược lại: **chỉ cần hơn 164 px², tức hơn 1/3 thân, nằm trên ô sạch là không dính.**
- **Vì sao.** [MÃ] hàm 0x1001b69e0; [ĐO] 22 / 23 lần mình dính có diện tích ≥ 316; ngang trúng xa nhất 14,8 px, thoát gần nhất 15–16 px; dưới tia trúng +5,5, thoát +7,2; trên tia trúng tới −29,3 (SO_DO mục 7). Đinh lướt 10 / 10 không dính là ứng dụng đầu tiên của luật này.
- **Tính thế nào.** Với một điểm đứng (x, y) và tập ô sẽ có tia: cộng diện tích chồng của hộp thân với từng ô có tia, so với 316. Hàm đã có sẵn: `nao/nguy.py` `dien_tich_chong`, `trung_hop`. Bảng dưới đây là kết quả tính sẵn (tính lại bằng công thức, khớp số đo):

| Tia nào đang / sẽ cháy | Đứng ở đâu thì KHÔNG dính | Quãng ngắn nhất từ tâm ô |
|---|---|---|
| Tia DỌC, chỉ ở cột mình | lệch ngang ≥ 15 px về phía cột sạch | 15 px |
| Tia DỌC, chỉ ở cột bên | đứng trong cột mình, lệch về phía đó không quá 25 px | 0 |
| Tia NGANG, chỉ ở hàng mình | lệch XUỐNG ≥ 6,2 px (nhắm 8–13), hàng dưới sạch | 7 px |
| Tia NGANG, chỉ ở hàng mình, muốn né LÊN | lên ≥ 29,2 px (nhắm 31) | 30 px |
| Tia NGANG, chỉ ở hàng dưới | lệch xuống không quá 10,8 px | 0 |
| HAI CỘT kề cùng có tia | **không có chỗ nào ở giữa.** Phải ra ngoài 15 px về phía cột thứ ba còn sạch | 15 px tính từ tâm cột ngoài |
| HAI HÀNG kề cùng có tia | **không có khe.** Lên trên hàng trên 29,2 px hoặc xuống dưới hàng dưới 6,2 px | – |
| Chữ thập tại ô mình (bom dưới chân) | **góc dưới:** (\|dx\| − 4) × (dy − 1) > 164. Ví dụ (16 ; 14,7), (18,6 ; 14,6), (20 ; 12). Hoặc dy ≥ 16 và \|dx\| ≥ 15 | 31 px, đi 2 đoạn |
| Chữ thập tại ô mình, muốn né lên | (16 ; −38) | 54 px |

  Thời gian tương ứng: 

| Quãng | Tốc 6 | Tốc 8 | Tốc 10 |
|---|---|---|---|
| Xuống 7 px | 0,035 s | 0,026 s | 0,021 s |
| Ngang 15 px | 0,075 s | 0,056 s | 0,045 s |
| Lên 30 px | 0,150 s | 0,112 s | 0,090 s |
| Góc dưới 31 px | 0,155 s | 0,116 s | 0,093 s |
| Cả ô 40 px (cách tính cũ) | 0,200 s | 0,150 s | 0,120 s |
| Sang ô bên rồi xuống 7 px (47 px) | 0,235 s | 0,176 s | 0,140 s |

- **Ba điều rút ra, lời thường:**
  1. **Né tia ngang thì đi XUỐNG, đừng đi lên** (7 px so với 30 px). Né tia dọc thì trái phải như nhau (15 px).
  2. **"Nửa ô đúng nghĩa"** (thân nằm đúng trên ranh hai ô) là vùng an toàn với tia của TỪNG bên riêng lẻ: theo chiều ngang vùng này rộng 10 px (dx 15–25), theo chiều dọc chỉ rộng 4,6 px (dy 6,2–10,8). Hai bên cùng nổ là dính.
  3. **Đứng vắt phải VUÔNG GÓC với đường tia.** Tia chạy ngang qua cả hai ô mình đang vắt (vắt trái–phải trên một hàng đang nổ) thì vắt cũng vô ích [ĐO 153410: dính 2 / 2 ở lệch ngang 19,5 và 17,4 px].
- **Sửa ghi chú cũ.** `nao_chuyen_nghiep.md` dòng 38 và đề bài ghi "vắt giữa 2 cột thì thoát tia dọc của cả 2 cột": chỉ đúng khi mỗi lần một cột nổ. CHOT mục 4 còn dòng "nửa ô chỉ dùng làm chỗ trú CUỐI CÙNG" (viết 15–18/12 lúc chưa có số): người dùng đã đổi ý ngày 19 và 20/12, main nên sửa dòng đó sau khi duyệt.
- **Phải đo.** N1 (hai cột kề cùng nổ: công thức báo dính, chưa đo riêng), N2 (lệch xuống 7 / 8 / 10 / 13 px với tia ngang chỉ ở hàng mình: mới có 2 điểm +7,2 và +9,7 cùng 33 lượt lệch 17–19 px).
- **Kiểm.** Phát lại mọi lần dính đã ghi (HLM36 13 lần, BLUEE 60 lần): công thức phải báo ≥ 316 ở đúng những lần đó. Trong trận: mỗi lần dính script in diện tích chồng và điểm đứng. Đạt: không lần dính nào mà công thức báo < 316.
- **Rủi ro.** Mã game ghi tia còn ≤ 0,25 s thì không tính, nhưng mới 1 ca [ĐO]: **không dựa vào**, giữ luật "chờ tia tắt hẳn" (CHOT mục 4). Công thức là của bản 3.0.1: game cập nhật thì chạy lại bài kiểm này trước.

#### A2. Đứng lệch có chủ đích (tư thế mặc định)
- **Nói gì.** Mỗi khi đứng chờ, rình, múa gần bom, bot không chọn "ô" mà chọn "điểm trong ô": điểm mà mọi đợt nổ có thể tới trong 1 giây tới đều không đạt 316 px².
- **Vì sao.** Người dùng: "nhân vật nên thường xuyên ở trạng thái nửa ô", "move 1/2 ô rất quan trọng". Đo 2 trận lô 4b (232433, 232748) [ĐO sơ bộ]: HLM36 hiện ở sát tâm ô chỉ 15–16 % thời gian, nhưng các lần lệch là tình cờ; mỗi trận có 51–67 đợt thân chạm một phần vào tia mà không dính, hầu hết dưới 120 px², tức là chưa cố ý dùng.
- **Tính thế nào.** Đầu vào: lịch nguy theo ô (đã có), các "kịch bản nổ" trong 1 s tới = từng cụm bom nổ một mình + cụm bị kích sớm nếu địch còn món kích (xem sổ ở C1). Với ô đang đứng, xét 9 điểm ứng viên: tâm; lệch ngang ±20; lệch xuống 10; góc dưới trái / phải (±20 ; 14); và ba điểm tương ứng ở ô đang định tới. Loại điểm có kịch bản nào ≥ 316 − 60 (biên 60 px² ≈ 2–4 px). Trong số còn lại chọn điểm tới nhanh nhất và từ đó tới việc kế tiếp ngắn nhất. Không còn điểm nào thì mới coi ô đó là nguy như cách cũ.
- **Giữ chỗ lệch mà vẫn "luôn giữ một phím hướng"** (CHOT mục 5): lắc qua lại trong vùng an toàn (mỗi lần đổi phím đi ít nhất 1 khung hình = 1,7 px ở tốc 6, 2,8 px ở tốc 10, nên vùng ngang 10 px lắc được, vùng dọc 4,6 px thì không). Khi biết trước chỉ một bên nổ thì không cần vùng hẹp: lệch xuống 8–15 px là vùng rộng 8 px.
- **Phải đo.** N5 (lắc giữ chỗ sai lệch bao nhiêu; ép phím ngang vào chỗ cả ô bên lẫn ô chéo đều bị chặn có giữ được lệch dọc không).
- **Kiểm.** Bậc 1–2 của bài tập (A7), rồi 4 máy Cực khó: đếm "đợt tia đi qua lúc đang dựa vào tư thế lệch" và số dính. Đạt: 0 dính trong 200 đợt đầu; số lần "hết đường" giảm so với bản trước.
- **Rủi ro.** Trượt làn: ép phím ngang mà lệch xuống dù 0,5 px, ô bên bị chặn và ô chéo trống thì game tự kéo mình xuống hàng dưới [ĐO 82 / 83]. Tư thế lệch xuống đúng là tư thế dễ bị trượt nhất: trước khi lệch phải kiểm hàng dưới sạch, và dùng `mon/di_dung.py` để đoán trượt. Không dùng khi tốc vừa đổi (Sâm hết, dính Keo, Superman vừa bật) trong 0,3 s đầu.

#### A3. Chạy trên đường ranh
- **Nói gì.** Ở chỗ rộng từ hai làn trở lên, chạy đúng trên ranh giữa hai làn (lệch ngang 20 px khi chạy dọc). Tia chạy dọc theo MỘT trong hai làn đó không trúng được mình. Tia cắt ngang đường chạy thì vẫn trúng.
- **Vì sao.** [ĐO] hai làn cùng trống thì game giữ nguyên độ lệch khi đi (9 / 11). [SUY] đây là cái pro gọi là "đi nửa ô": video thấy họ đứng trong khe giữa hai dải tia nhiều lần (21 10,3–10,7 "đứng lọt cột trống giữa tia") nhưng video không đủ nét để đo px.
- **Tính thế nào.** Tìm đường như cũ theo ô, thêm một lựa chọn cho mỗi đoạn thẳng: đi giữa làn hay đi trên ranh với làn bên (cần cả hai làn trống suốt đoạn). Chọn ranh khi trong lịch nguy có tia song song trên đúng một trong hai làn vào lúc mình đi qua. **Bắt buộc đoán trước chỗ một làn bị chặn:** tới đó game tự kéo về tâm làn còn trống (mất 25–78 ms [ĐO khi rẽ]); nếu làn còn trống chính là làn có tia thì đoạn này cấm.
- **Phải đo.** N4 (chạy 6 ô trên ranh: độ lệch trôi bao nhiêu; gặp chỗ một làn bị chặn thì bị kéo về đâu, mất bao lâu; chạy ngang với lệch xuống 8–12 px có giữ được không).
- **Kiểm.** Bậc 3 bài tập; đạt 20 / 20 không dính. Trong trận: ghi mỗi lần dùng, kết quả.
- **Rủi ro.** Chạy ngang trên ranh hai hàng là vùng 4,6 px: **không dùng ở tốc 10.** Chỉ dùng kiểu "lệch xuống 8–15 để né tia của hàng trên". Hai ca trượt chưa rõ lý do trong 11 lần đo → phải đo N4 trước.

#### A4. Thả lướt: thả bom từ góc dưới rồi đi luôn
- **Nói gì.** Thay vì thả bom ở giữa ô rồi chạy cả ô, thả lúc thân đang ở góc dưới của ô và đang lướt ngang ra. Bom vẫn rơi vào ô đó, còn mình chỉ cần lướt thêm vài px là ra khỏi cả tia ngang lẫn tia dọc của nó.
- **Vì sao.** [ĐO] Đinh lướt: Space lúc lệch ngang 9,4–14,6, lệch xuống 12,6–15 px, 10 / 10 đúng ô, không dính. Bom vào ô đang đứng khi lệch xuống ≤ 15 px và còn cách ranh ngang ≥ 5 px. Từ lệch (13 ; 14,7) tới điểm an toàn (16 ; 14,7) chỉ 3 px = 0,01–0,02 s. So với cửa hiện tại: quả nối cuối chỉ thả được khi gốc còn ≥ 0,32–0,37 s (tốc 10).
- **Tính thế nào.** Điều kiện ô: khối 2 × 2 gồm ô thả, ô bên, ô dưới, ô chéo đều đi được; ô chéo không có tia nào trong 0,8 s sau lúc nổ. Kiểu thứ hai khi ô bên bị chặn: thả ở mép dưới (dy 14–15) rồi rẽ ngang vào ô chéo, cần ô dưới và ô chéo trống (16 px, 0,05 s ở tốc 10). Giới hạn còn lại không phải giờ mình thoát mà là **bom phải hiện trước lúc cụm nổ đủ lâu mới nổ theo**: dưới 0,15 s là 0 / 4 nổ cùng [ĐO lô 3], nên nhắm quả cuối HIỆN lúc gốc còn 0,20–0,25 s (bấm trước đó 0,083 s). Ô không đủ điều kiện thì giữ cửa cũ 0,28–0,35 s.
- **Phải đo.** N3 (bom rơi ô nào theo từng px lệch xuống 12–19 và lệch ngang 13–19, tách đứng yên / đang đi; hai công thức `y // 40` và `(y + 4) // 40` đang cho kết quả trái nhau ở vùng này), N8 (bom hiện trước cụm nổ 0,15 / 0,20 / 0,25 s thì có nổ cùng không, mỗi mốc 10 lượt).
- **Kiểm.** Bậc 4 bài tập (30 / 30 đúng ô, 0 dính), rồi 4 máy: tỉ lệ quả cuối hiện ≤ 0,25 s, máy dính / quả, mình dính. Đạt: dính không tăng, tỉ lệ nổ cùng gốc ≥ 95 %.
- **Rủi ro.** Tốc thấp thì vùng bấm hẹp (lô 4a: tốc 6 bấm ở 16,6 px, bom rơi sang ô bên; đã có `dx_max(v)`). Ô chéo bị địch thả bom chặn ngay sau Space: phải có đường dự phòng "dừng ở góc dưới ô bên" như Đinh lướt đã làm. Không thay cửa an toàn hiện có, chỉ thêm một nhánh.

#### A5. Món kích nổ từ tư thế lệch (Phi tiêu, Bóng điều khiển, Đinh)
- **Nói gì.** Người dùng: "chỉ cần đứng 1/2 ô rồi tiêu là nó nổ mình cũng không ăn dame, không phải rẽ". Hình học ủng hộ: 
  - **Phi tiêu ném NGANG** vào bom cùng hàng: đứng lệch xuống 8–13 px. Tia ngang của quả đó quét qua hàng mình mà không trúng. Điều kiện: hàng dưới sạch, và mình cách cột của mọi quả sẽ nổ theo ít nhất 1 ô (vì tia dọc của nó thắp ô chéo dưới).
  - **Phi tiêu ném DỌC** vào bom cùng cột: đứng lệch ngang 15–19 px về phía cột sạch. Vùng này hẹp (5 px) nếu game tính cột của tiêu theo ô đứng.
  - **Bóng điều khiển:** đặt lúc đang lướt góc dưới như A4, bóng vừa hiện (0,06–0,08 s) là Space ngay vì lúc đó thân đã ra ngoài; nổ sau 0,12–0,18 s. Cả đòn còn khoảng 0,20–0,26 s (hiện 0,28–0,44 s) và địch chỉ nhìn thấy quả đó 0,12–0,18 s. Hiện địch thấy quả 0,26–0,4 s nên chạy kịp, nhốt chỉ 10–25 % [ĐO `mon_chung.md`].
  - **Đinh:** giữ kiểu lướt đã có.
- **Vì sao.** [VIDEO] pro hụt hơn nửa số món (Bóng điều khiển 22 / 77 ăn, Đinh 17 / 68, Phi tiêu 16 / 100); 18 lần tự dính vì kích khi thân còn trên đường tia (08, 14, 22, 28, 29, 33, 42…). Tư thế lệch cắt được cả hai: không tự dính, và không mất thời gian rẽ nên bấm được sát lúc tính ra trúng.
- **Tính thế nào.** Trước khi bấm: (1) dựng tập ô sẽ nổ nếu quả đích nổ ngay (cả nổ lây, cả Bóng điều khiển bị lây); (2) lấy vị trí thân tại lúc nổ sớm nhất (Phi tiêu 0,16 s + 0,04 s mỗi ô; Bóng điều khiển 0,12 s; Đinh 0,04 s) nếu giữ nguyên phím; (3) diện tích chồng < 316 − 60 thì được bấm. Phi tiêu: giữ nguyên hướng mặt ≥ 0,05 s sau khi bấm [ĐO]. Phần "có trúng địch không" là của mảng tấn công.
- **Phải đo.** N6 (ném ngang ở lệch xuống 0 / 8 / 12 / 15 / 17 / 19 px và ném dọc ở lệch ngang 0 / 10 / 15 / 17 / 19 px, bom cách 3 ô: tiêu có trúng bom không, mình có dính không; đây là phép đo người dùng hỏi tới), N7 (Space → nổ của Bóng điều khiển: cần cả phân bố, nhất là lần nhanh nhất; đặt Bóng điều khiển lúc đang lướt thì rơi ô nào).
- **Kiểm.** Bậc 5 bài tập: mỗi món 20 lượt, nổ đúng 20 / 20, dính 0. Trong trận: món nổ mà mình dính = 0.
- **Rủi ro.** Bóng điều khiển còn trên sân thì Space là kích chứ không đặt bom: nhịp nối phải biết điều đó. Một lần Space đầu không kích, 0,36 s sau mới nổ [ĐO]: không đứng chờ trong tư thế hẹp, kích xong đi tiếp.

#### A6. Sai số và tốc độ
- **Nói gì.** Tư thế nào cũng phải chừa biên bằng đúng sai số của mình ở tốc đang chạy.
- **Số.** Vị trí đổi mỗi 8,3 ms: 1,7 px mỗi khung ở tốc 6, 2,2 ở tốc 8, 2,8 ở tốc 10. Nhả phím dừng sau 1 ms nhưng trôi thêm ~2 px. Phím tới màn mình 10 ms (6–16). Game chấm dính theo vị trí trên máy MÌNH [ĐO Đinh, 202 lần], nên số bot đọc được chính là số bị chấm, không có sai số mạng cho thân mình. Sai số gộp khi dừng: khoảng ±2 px (tốc 6) tới ±3 px (tốc 10); khi bấm lúc đang chạy: 3 ± 2 px ở tốc 10.
- **Biên đề xuất.** Ngang: nhắm 20 px (biên ±5). Xuống: nhắm 10–13 px (biên trên ≥ 4 px). Góc khi bom đã nằm sẵn: nhắm (22 ; 16) trở ra, vùng rộng. Góc khi phải thả bom từ đó: theo số Đinh lướt. Diện tích: đòi < 256 px² thay cho < 316.
- **Tốc đổi đột ngột.** Sâm hết ở giây 15: tốc tụt 1–4 nấc ngay [ĐO]; Keo: tốc 2 (67 px/s, 7 px mất 0,10 s, 15 px mất 0,22 s); Superman: lên 10. Mọi phép tính dùng tốc đọc được ở nhịp đó, và 2–3 s trước khi Sâm hết thì tính bằng tốc gốc.
- **Phải đo.** Không cần phép mới; N5 cho ra sai số dừng thật.
- **Kiểm.** Bậc 1 bài tập: tới điểm cho trước, sai ≤ 2 px, 50 / 50 lần ở tốc 6, 8, 10.
- **Rủi ro.** Máy bận thì nhịp não dài ra (p99 từng lên 25 ms lúc chạy việc nặng, dính 1 lần): nhịp vừa rồi dài hơn 12 ms thì không vào tư thế hẹp.

#### A7. Bài tập theo bậc ("train kỹ")
Phòng tập khoá, máy Rất dễ, còn Khiên tự động làm lưới đỡ, dùng lại khung `do_dac/do_dinh_luot.py` (giữ phím của não, làm một lượt thử rồi trả). Bậc sau chỉ mở khi bậc trước đạt.

| Bậc | Tập gì | Đạt là |
|---|---|---|
| 1 | Tới một điểm (dx, dy) cho trước và giữ 1 giây, ở tốc 6 / 8 / 10 | sai ≤ 2 px, 50 / 50 |
| 2 | Bom đơn của mình nổ, đứng ở từng vị trí trong bảng A1 (xuống 8 / 10 / 13; ngang 16 / 20 / 24; góc dưới) | 0 dính, 30 / 30 mỗi kiểu; ca đối chứng (hai cột kề, lệch 5 px) phải dính |
| 3 | Chạy trên ranh 6 ô, bom nổ dọc một làn | 0 dính, 20 / 20 |
| 4 | Thả lướt bom thường; rồi nối thật vào gốc còn 0,30 → 0,25 → 0,20 s | đúng ô ≥ 98 %, 0 dính 30 / 30, nổ cùng gốc ≥ 95 % |
| 5 | Phi tiêu ngang / dọc, Bóng điều khiển lướt, Đinh lướt ở mọi tốc | mỗi món 20 / 20 nổ đúng, 0 dính |
| 6 | 4 máy Cực khó, bật từng kỹ năng một, mỗi lô 2 trận | 0 dính do tư thế lệch; nối sát không lùi |
| 7 | 2 bot đấu nhau (mục G) | như G |

### B. Lò xo dùng tự do cả 3 cái

Số nền [ĐO]: bấm → bắt đầu bay 0,06 s; bay 0,33 s; đang bay tia không chạm (3 / 3); qua đúng 1 ô vật cản, đáp tâm ô sau nó; mặt phải quay đúng hướng. Mô tả trong game: "mỗi ô nhảy qua tốn 1 Lò xo, tối đa 3 ô"; [VIDEO 08] có một cú số Lò xo tụt 2 → 0, tức vật cản dày 2 ô thì tốn 2 cái trong một cú (chưa đo ở mình).

#### B1. Lò xo là một bước đi đặc biệt trong tìm đường
- **Nói gì.** Không viết ba chiêu riêng. Trong tìm đường của mình thêm một loại bước: "từ ô i nhảy qua vật cản j sang ô k, mất 0,39 s, tốn 1 Lò xo, trong lúc đó tia không chạm". Thoát khi hết đường, đổi bên sau khi thả bom, vượt tường bom của địch, tới chạm địch đang bị nhốt đều tự ra từ cùng một phép tính, ở mọi map.
- **Vì sao.** [VIDEO] 45 suất Lò xo, 41 có lợi rõ: đổi phía chủ động (13 18,33; 16 18,40; 35 27,49; 19 5,29 ngay lúc farm), thoát kẹp (36 40,47; 37 56,15; 39 31,35), tấn công (26 36,82 nhảy qua tường chữ L rồi kéo 2–3 quả, địch bị nhốt; 03 78,76 và 05 69,40 thả dãy sát vật cản rồi nhảy qua, người đuổi ở lại chịu tia: 3 pha, 3 lần nhốt). Pro 36 thua khi còn 2 Lò xo vì không tính ô đáp từ trước.
- **Tính thế nào.** Mỗi nhịp, với ô đang đứng và 4 hướng: có vật cản kề (bom, thùng, khối) và ô đáp hợp lệ (B3) thì bước nhảy tồn tại. Giá của bước = 0,39 s + "giá một Lò xo". Giá Lò xo: thấp khi còn 3 hoặc 2; cái cuối giá cao hơn CHỈ KHI mình đã hết khiên tay (khi đó nó là đồ thoát thân duy nhất); về gần 0 trong 20 s cuối trận. Không còn luật "chừa 1 cái" và "cách nhau 25 s" như code lúc 07:30 20/12 (`nao_pro._nhay_thoat`, thông số `lo_xo.cach`): hai luật đó trái với ý "tự do cả 3".
- **Phải đo.** L1, L2, L3, L4, L5, L6 (bảng mục 3).
- **Kiểm.** 4 máy Cực khó: mỗi lần nhảy ghi mục đích, ô đáp, 1,5 s sau có dính không, có nối / nhốt được không. Đạt: ≥ 2 Lò xo dùng mỗi trận, 0 lần dính trong 1,5 s sau khi đáp, số lần "hết đường mà còn Lò xo rồi vẫn dính" = 0.
- **Rủi ro.** Ô đáp chỉ có một nên dễ đoán: người thấy mình bay có thể thả bom đón (bay 0,33 s, phản xạ của họ đủ kịp). Xem B3 điều 5.

#### B2. Nhảy để nối: nhảy qua VẬT CHE, không phải lúc nào cũng qua quả vừa thả
- **Nói gì.** Thả quả nối rồi nhảy qua chính quả đó thì ô đáp vẫn nằm trên đường tia của nó: phải đáp TRƯỚC lúc nổ rồi còn bước ra khỏi đường tia (7–15 px). Cách này không sát hơn đi bộ. Cái sát hơn hẳn là: **thả quả nối cạnh một thùng hoặc khối cứng rồi nhảy qua chính vật đó.** Vật đó chặn tia, ô đáp phía sau nó sạch, và mình đang bay đúng lúc cụm nổ.
- **Vì sao.** [ĐO] tia dừng ở tường và thùng, không phủ lên ô thùng; đang bay không dính. [VIDEO] 05 69,40 (thêm quả sát trụ, nhảy qua trụ, 0,1 s sau dãy nổ, địch bị nhốt), 03 78,76. Đây là dạng chung của chiêu "vượt trụ" trong slide: trụ, thùng, khối nào cũng được.
- **Tính thế nào.** Bấm Space, 0,03 s sau bấm Lò xo. Bay từ khoảng +0,09 s tới +0,42 s tính từ Space. Cụm nổ phải rơi trong khoảng đó, và bom phải hiện trước lúc nổ ≥ 0,15–0,20 s (N8) → thả lúc gốc còn 0,25–0,35 s tính từ lúc bấm, tức quả HIỆN lúc gốc còn ~0,17–0,27 s. Ô đáp phải sạch tại +0,42 s và 0,5 s sau đó. Kết hợp với A4: **ô có khối 2 × 2 trống thì thả lướt (không tốn gì); ô sát vật cản, ngõ cụt thì dùng Lò xo.** Hai cách phủ gần hết mọi ô của mọi map.
- **Nhảy qua tường bom của địch.** Bot biết giờ nổ từng quả: chọn quả nổ MUỘN nhất trong tường để nhảy qua, hoặc quả mà ô đáp có lối ngang ngay. Thời gian cần = 0,39 s + thời gian ra khỏi đường tia; không đủ thì bước nhảy đó không tồn tại.
- **Phải đo.** L2 (nhảy qua khối cứng / trụ được không: video có, mình chưa đo), L1.
- **Kiểm.** Bài tập riêng trong phòng tập: 10 lượt thả cạnh thùng rồi nhảy, gốc còn 0,35 / 0,30 / 0,25 s. Đạt: 0 dính, nổ cùng gốc.
- **Rủi ro.** Thùng bị quả khác phá trước lúc mình đáp thì tia đi xuyên tới ô đáp: phải kiểm lịch nguy của ô đáp với giả định thùng đã vỡ. Tốn 1 Lò xo mỗi lần: chỉ dùng khi phép tính trúng của mảng tấn công đạt ngưỡng.

#### B3. Quy tắc ô đáp (một danh sách dùng chung)
1. Là ô ngay sau vật cản theo hướng mặt (hoặc sau 2–3 ô nếu L1 xác nhận, tốn 2–3 cái).
2. Đi được; không có bom, bẫy, Keo, Đinh, thú của bất kỳ ai.
3. Không có tia từ lúc đáp tới lúc mình ra khỏi ô (tính bằng px theo A1).
4. Từ ô đáp, tại giờ đáp, còn đường sống theo lịch nguy (code đã có phần này).
5. **Chống bị đón:** nếu địch còn bom hoặc món kích và tới được cạnh ô đáp trong 0,39 s thì sau khi đáp phải còn dư ≥ 0,3 s kể cả khi họ thả ngay; không đạt thì chỉ nhảy khi đang hết đường.
6. Thân căn thẳng trục nhảy (code đang đòi lệch ≤ 12 px; đo L4 để biết nhảy từ tư thế lệch có được không).

#### B4. Còn 0 Lò xo thì chơi khác đi
- **Nói gì.** Lò xo là bảo hiểm cho việc "đi vào chỗ chỉ có một lối ra". Hết Lò xo thì bảo hiểm đó mất, phải tự siết.
- **Tính thế nào.** Khi số Lò xo = 0: (1) địch trong 4 ô thì ô đứng và ô thả phải có ≥ 2 lối ra không chung ô nào (trước là 1); (2) quả nối cuối chỉ thả ở ô thả lướt được (A4) hoặc có lối rút thường; (3) giá của khiên tăng một bậc, bớt kiểu "bật khiên lao vào dame"; (4) biên giờ cộng thêm 0,03 s (bảng C3). Ngược lại, khi sổ báo ĐỊCH còn 0 Lò xo thì báo cho mảng tấn công: tường bom kín nhốt được họ.
- **Vì sao.** [SUY] từ [VIDEO] nhóm lỗi "kẹt mép / chọn nhầm khe" 24 lần, trong đó nhiều lần pro còn Lò xo mà không có ô đáp (36, 12 62–67).
- **Phải đo.** Không. **Kiểm.** So số lần hết đường ở đoạn trận sau khi hết Lò xo với đoạn trước. Đạt: không cao hơn. **Rủi ro.** Siết quá thì nối lùi như lô 5: đây là điểm trừ, không phải cửa cấm.

### C. Đồng hồ tài nguyên của cả hai bên

#### C1. Sổ "địch còn gì" (bảng cho mảng tấn công dùng)
- **Nói gì.** Túi đồ của người khác không có trong bộ nhớ máy mình (rà `TOAN_BO.md`: 0x7bcb30 chỉ là túi của mình [MÃ]). Nhưng mỗi lần họ dùng món đều có dấu. Bot giữ cho mỗi đối thủ một sổ, đầu trận ghi mức TỐI ĐA được mang, thấy dùng thì trừ, thấy nhặt thì cộng.
- **Vì sao.** Người dùng: "phải có cả phân tích… địch đang còn bao nhiêu item, còn Kim không". [VIDEO] Kim cứu 14 / 14 lần trong 0,3–0,8 s; nằm lâu không có nghĩa là hết đồ cứu (34 nằm 2,7 s vẫn ra; 01). Luật đã chốt "chỉ lao chạm khi địch HẾT HẲN đồ cứu" cần một con số, không cần cảm giác.

| Món của địch | Tối đa mang | Đọc THẲNG được | Tự ĐẾM bằng dấu gì | Chưa chắc thì coi là |
|---|---|---|---|---|
| Khiên (bấm tay) | 2 | đang bật hay không (người +0xa7), đồng hồ khiên (+0xdc) | mỗi lần cờ khiên bật mà không phải Khiên đội, không phải tự động | còn 2 − đã đếm |
| Khiên đội | 1 | ai đang có và từ lúc nào (0x7bd1f0) | 1 lần | còn 1 tới khi thấy |
| Khiên tự động | 2 (nếu chế độ đó cho mang) | cờ khiên như trên | khiên bật trong ~0,25 s trước lúc tia tới thân mà trước đó không có dấu chủ động | Đánh máy: còn đủ. Đánh người: **hỏi người dùng (câu 2)** |
| Kim | 1 + nhặt thêm trên sàn | không | mỗi lần thoát nhốt (0x7bd220, cờ nhốt tắt mà không chết) KHÔNG kèm hiệu ứng pet = 1 Kim. Thấy món Kim trên sàn biến mất ở ô địch đứng thì +1 | còn ≥ 1 cho tới khi đếm đủ; địch nhặt món mình không kịp nhận loại thì coi là +1 Kim |
| Pet cứu | 2 lượt, mỗi lượt 60 % (pet Thủy Long) | hiệu ứng pet cứu, Superman (hàng đợi 0x7bd310, cờ +0xd7) | mỗi hiệu ứng pet cứu = 1 lượt | còn 2 − đã đếm; pet khác loại: **câu 4** |
| Thú cưỡi | 1 con đang cưỡi | loại thú (+0x60), vừa rơi thú (+0xfc), giờ mất thú (+0x130) | – | đọc thẳng, không cần giả định |
| Bất tử sau khi thoát | ~1,0 s | cờ +0xa6 | – | đọc thẳng |
| Số lần đã bị nhốt | – | 0x7bb550 | – | đọc thẳng |
| Lò xo | 3 | đang nhảy (+0x88, +0x8c) | mỗi lần nhảy −1 (−2 nếu vật cản dày, chờ L1) | còn 3 − đã đếm |
| Phi tiêu | 3 + nhặt thêm | giờ ném (+0xe8) | mỗi lần giờ ném đổi −1; nhặt tiêu trên sàn +1 (video có lúc 3 → 6) | còn đủ |
| Bóng điều khiển | 3 | bom đang nằm (danh sách bóng) | mỗi quả không tự nổ của họ −1 (cách nhận loại bom của người khác: chờ S3) | còn đủ |
| Đinh | 3 | danh sách bẫy 0x7bb468 loại `pin` | mỗi Đinh mới không phải của mình −1 | còn đủ |
| Bẫy chuột / Keo / Vỏ chuối | 2 / 3 / 1 | danh sách bẫy (loại `trap` hoặc `net`, `glue`, `banana`) nếu bẫy của địch có trong đó (chờ S2) | như trên | còn đủ |
| Bóng tàng hình | 3 lần × 16 s | chờ S3 | bom của họ đổi sang kiểu ẩn | còn đủ |
| Radar | 6 × 30 s | cờ và đồng hồ Radar của họ (+0xd6, +0xd8) | – | đang bật |
| Sâm, Superman | 1 × 15 s; 12 s | +0xd5, +0xec; +0xd7 | – | đọc thẳng |
| Số bom, tầm, tốc | – | +0xac, +0xb4; tầm +0xb0 với máy luôn 0, với người chưa biết (S4); có Radar thì đọc `pw` từng quả | đếm bom đang nằm theo chủ | tầm dài nhất đã thấy |

- **Tính thế nào.** Từ sổ, mỗi nhịp xuất ra cho từng đối thủ: `lop_do` = danh sách lớp đỡ còn (khiên tay, đội, tự động, Kim, lượt pet, thú) kèm mức chắc; `che_toi` = giờ khiên đang bật sẽ hết (Khiên 2,97 s, Khiên đội tính 4,97 s cho địch); `bat_tu_toi`; `kich_con` = còn Phi tiêu / Bóng điều khiển / Đinh không; `nhay_con`. **Quy tắc giả định một chiều:** mọi chỗ chưa chắc đều lấy theo hướng bất lợi cho mình: tính lao chạm thì coi họ còn đồ cứu; tính đứng trong vùng bom thì coi họ còn món kích.
- **"Hết hẳn đồ cứu" tính ra số.** Người đã bị nhốt thì chỉ còn Kim và pet cứu được (khiên phải bật trước). Pet cứu hay không là tính ngay lúc bị nhốt (CHOT mục 8) nên sau ~0,3 s không có hiệu ứng pet là lượt đó trượt. Vậy điều kiện = Kim (mức trên) = 0 VÀ (hết lượt pet HOẶC đã quá 0,3 s không có hiệu ứng pet).
- **Phải đo.** S1 (so sổ với túi thật của bot kia: đây là phép kiểm có đáp án), S2, S3, S4, S10, K2, K3.
- **Kiểm.** 2 bot: sau mỗi trận so từng món. Đạt: khiên, Khiên đội, Lò xo, Phi tiêu, Bóng điều khiển, Đinh, lượt pet đúng 100 %; Kim không bao giờ đếm THIẾU (đếm thừa thì được). Với 4 máy: số lần tự thoát đã khớp 3 Kim (590 lần [ĐO]).
- **Rủi ro.** Đọc sót một lần dùng (đứt mẫu > 100 ms) làm sổ lạc quan sai: mọi món đều kiểm chéo bằng hai dấu khi có (ví dụ khiên: cờ + đồng hồ). Không đủ hai dấu thì giữ mức tối đa.

#### C2. Đồng hồ khiên hai bên
- **Nói gì.** (a) Địch bật khiên: mình giãn ra, canh nổ đúng lúc khiên họ hết (đã chốt; phần canh nổ thuộc mảng tấn công). (b) Khiên của mình phải còn tới lúc thân RA KHỎI tia cuối cùng, không phải tới lúc bấm.
- **Vì sao.** [VIDEO] 5 lần pro dính vì khiên hết giữa chừng (02 61,3; 12 67,3 Khiên đội hết ≈ 67,16; 28 37,8; 32 46,9; 42 12,8). 16 lần dính vì giao nhau với người đang có khiên (01, 03 26, 08 35,1, 32 52,7, 33 30,6, 37 50,5…): người có khiên đi xuyên tia, mọi "tường tia" không chặn được họ.
- **Tính thế nào.** 
  - Khiên mình: trước mọi việc dựa vào khiên, tính `t_ra` = lúc diện tích chồng của thân với mọi tia còn cháy (kể cả đợt nổ lây kế tiếp, mỗi ô cháy 0,76 s, lan 33 ms mỗi ô) tụt dưới 316. Đòi `t_ra` ≤ giờ khiên hết − 0,15 s. Khiên đội của mình tính 4,87 s (số đo thấp), của địch 4,97 s. Không lập kế hoạch cần hai khiên nối nhau (đo ở boss: khiên không nối chồng).
  - Khiên địch đang bật: vùng họ tới được trong thời gian khiên còn = tốc họ × giây còn, đi xuyên tia. Trong vùng đó mình không đứng ở ô chỉ có một lối ra, không đứng thẳng hàng trống với họ; ưu tiên có vật cản ở giữa. Hết khiên thì bỏ ràng buộc.
- **Phải đo.** K1 (bấm khiên thứ hai lúc cái đầu còn 0,1–0,5 s: đặt lại 2,97 s, bị bỏ, hay cộng), K2 (đồng hồ +0xdc là "đã chạy" hay "còn lại"; Khiên đội 4,87 hay 4,97 s).
- **Kiểm.** Phát lại mọi đòn có khiên đã ghi: đếm lần khiên hết khi diện tích chồng còn ≥ 316. Đạt: 0. Đấu 2 bot: lần mình dính trong lúc địch có khiên = 0.
- **Rủi ro.** Số Khiên tự động trong túi mình cập nhật trễ 5–18 s [ĐO]: tự đếm bằng cờ khiên, đừng đọc túi.

#### C3. Độ liều từng lúc
- **Nói gì.** "Liều" không có nghĩa là chịu dính. Nó là mình cho phép biên mỏng tới đâu, cần mấy lối ra, đứng gần tới đâu. Tính từ lớp đỡ của mình và sổ của địch, trượt mượt, không nhảy bậc cứng.
- **Vì sao.** CHOT mục 8 (pet tính vào độ liều, pet chỉ là lưới đỡ), mục 11 (đổi mạng chỉ khi có khiên; không xả vội, không ôm). [VIDEO] 14 và 20 thua khi còn đủ khiên: có đồ mà không tính.
- **Tính thế nào (điểm xuất phát, chỉnh theo lô):**

| Mình còn | Biên giờ tối thiểu | Lối ra cần khi địch trong 4 ô | Được làm |
|---|---|---|---|
| Khiên tay + Lò xo | 0,04 s (như hiện tại) | 1 | nối cực sát mọi kiểu; bật khiên lao vào dame; đổi mạng có khiên |
| Hết khiên tay, còn Lò xo | 0,06 s | 1 + có ô đáp | nối cực sát bằng thả lướt hoặc Lò xo |
| Hết cả hai, còn Kim hoặc lượt pet | 0,09 s | 2 | nối sát thường 0,28–0,35 s; không vào trong 3 ô khi địch còn món kích |
| Hết sạch | 0,12 s | 2 | múa xa, món kích từ xa, giữ ≥ 5 ô |

  Phía địch chỉnh thêm: họ đang có khiên → lùi một dòng; sổ báo họ hết món kích → bỏ phép thử "cụm này bị kích ngay thì sao"; mình đang Sâm hoặc Superman → lên một dòng (đã chốt: 12 s Superman là lúc lao vào đánh).
- **Phải đo.** Không. **Kiểm.** Mỗi lô: số lần dính và hết đường theo từng dòng của bảng. Đạt: dòng nào cũng 0 dính; dòng trên cùng vẫn giữ được tỉ lệ nối sát. **Rủi ro.** Biên quá dày ở dòng dưới làm bot thụ động: nếu hai lô liền không ra đòn ở dòng 3–4 thì hạ biên.

#### C4. Một bảng đồng hồ cho mọi hiệu ứng có giờ
Sâm 15 s, Superman 12 s, Radar 30 s, Bóng tàng hình 16 s, Keo 12 s, lời nguyền 12 s, khiên 2,97 / 4,97 s, bất tử 1,0 s, tia 0,76 s, bom 2,975 s: của cả mình và địch, cùng một cấu trúc `{ai, cái gì, hết lúc nào}`. Mọi nguyên tắc ở file này chỉ hỏi bảng đó. [SUY] Lợi: thêm hiệu ứng mới của map lạ chỉ là thêm một dòng.

### D. Giữ mạng kiểu pro

#### D1. Năm câu hỏi trước mỗi lần bấm
- **Nói gì.** 73 lần pro tự dính trong 38 trận rơi vào 5 nhóm. Mỗi nhóm đổi thành một câu hỏi bot trả lời bằng số trước khi bấm Space, bấm món, hoặc bước vào một ô. Đây là gom lại các cửa đang có thành một danh sách, bổ sung chỗ thiếu; không phải thêm luật cấm.

| Nhóm lỗi của pro [VIDEO] | Số lần | Câu hỏi bot phải trả lời | Hiện có chưa |
|---|---|---|---|
| Tự kéo / kích khi thân còn trên đường tia (08, 14 ×4, 28, 29 19,8, 42 23,1 "tách rồi vẫn chung hàng") | 18 | **1. Lúc nổ sớm nhất thân mình ở đâu, diện tích chồng < 316 chưa?** Tính đủ MỌI đường tia (rời cột còn dính hàng), cả nổ lây, trễ phím ở mức xấu. Kéo dãy thì hỏi lại sau từng quả | Có cho Đinh lướt và quả nối; cần dùng chung thước px của A1 cho mọi món |
| Quay lại chỗ chưa sạch, gặp đợt nổ kế (06 7,0; 29 9,26; 15 145,7) | 9 | **2. Nổ xong, ô mình định về có sạch HẲN chưa (mọi quả thắp được nó đã nổ và tia đã tắt), và có đường tới đó không?** | Có (lịch nguy theo ô). Thiếu: thùng sắp vỡ làm tia đợt sau đi xa hơn |
| Giao nhau, bám người, cắt sau lưng địch (01, 04, 08 35,1, 15 ×2, 33 ×2…) | 16 | **3. Nếu địch thả bom ngay ở ô họ tới được trong 0,25 s, hoặc kích ngay cụm họ kích được (theo sổ C1), mình còn sống không?** Địch đang có khiên thì coi họ đi xuyên tia | Có `song_neu_may_tha`, nhưng lô 5 cho thấy quá tay (93 / 233 vòng bị bỏ, 87 lần không hề bị khoá). Cần cân theo sổ và khoảng cách |
| Khiên hết giữa chừng | 5 | **4. Khiên / Lò xo định dùng có còn tới lúc ra khỏi tia không?** (C2, B3) | Một phần |
| Kẹt mép, đứng đầu dãy, chọn khe vẫn bị quét (02, 03 ×3, 16, 18 50,2 "đứng khe giữa hai bom bị tia xuyên", 36 56 thua) | 24 | **5. Chỗ mình sắp đứng còn mấy lối ra thật, và trễ được mấy giây?** Bom không chặn tia; đầu dãy bom là chỗ tia dài nhất; mép bàn mất sẵn một hướng | Có `loi_thoat.tre`, `_o_thoat`; thiếu tính lối ra bằng px (7 / 15 / 30) và bằng Lò xo |
| Nghi giẫm bẫy (12 40,6) | 1 | (kèm câu 5) ô sắp tới có bẫy, Đinh, Keo, thú không? | Có ô cấm |

- **Vì sao.** Ngoài video: 4 lần dính đầu của HLM36 và các lần hết đường sau này đều thuộc đúng các nhóm này (bị bịt lúc băng qua vùng sắp nổ; tự rải tường chữ L; trượt làn vào hàng đang nổ; chờ quả kế quá giờ).
- **Tính thế nào.** Một hàm chung nhận "việc sắp làm" (thả ô nào, bấm món gì, đi đường nào) trả về 5 con số: diện tích chồng xấu nhất, dư tới chỗ trú, dư khi địch ra nước hiểm nhất, dư của khiên, số lối ra. Mỗi số so với biên ở bảng C3. Câu 3 chỉ tính nước của địch khi họ ở trong tầm tới thật (đề xuất của review lô 5: cách ≤ 150 px và tới được ô chặn trong 0,20 s) và chỉ tính "kích ngay" khi sổ báo còn món kích.
- **Phải đo.** Tần suất thật người và bot "thả khoá lưng" khi mình đang trong vùng bom (đấu 2 bot, rank): để câu 3 có trọng số đúng. Với máy đã có: 6 / 93.
- **Kiểm.** Phát lại 13 lần dính + mọi lần hết đường của HLM36: mỗi câu hỏi bắt được mấy lần, bác oan mấy đòn tốt (thước đã dùng cho `_bi_bit_cuoi`: bác 13 %, bắt 7 / 27). Đạt trong trận: 0 dính / 10 trận liên tiếp, đồng thời gốc được nối và quả cuối ≤ 0,35 s không thấp hơn lô 4b.
- **Rủi ro.** Chính là lỗi lô 5: an toàn quá tay thì hết nối. Mỗi câu hỏi phải báo cáo cả hai số (bắt được, bác oan); câu nào bác oan nhiều mà bắt ít thì hạ xuống thành điểm trừ.

#### D2. Luôn giữ lối ra: "địch cần mấy nước để khoá mình"
- **Nói gì.** Đo vị trí của mình bằng một con số: địch phải thả ít nhất mấy quả (hoặc dùng mấy món) thì mình hết đường. Bằng 1 thì rời đi trước khi họ làm. Bằng 2 trở lên thì yên tâm làm việc.
- **Vì sao.** Người dùng: "luôn trong trạng thái chủ động và không để họ lùa vào góc". [VIDEO] dấu sớm nhất của bị ép góc là quả thứ 2–3 thẳng hàng hướng về tường; 12 65,5 thoát được vì ra ngang trước quả thứ hai.
- **Tính thế nào.** Chạy chính thuật toán dồn địch của mảng tấn công với vai đổi ngược (mình là người bị dồn), giới hạn 2 nước của địch, mỗi 3–4 nhịp một lần (không cần mỗi nhịp). Lối ra tính cả px (A1), cả Lò xo (B1), cả khiên nếu còn. Kết quả 1 → cộng điểm mạnh cho việc đổi chỗ; 0 → dùng Lò xo / khiên ngay, không đợi.
- **Phải đo.** Thời gian tính (đích p99 < 1,5 ms; `bit` cũ p99 6,5 ms là quá nặng để gọi dày). **Kiểm.** AUC đoán "dính trong 1,5 s" trên bản ghi (thước cũ 0,54–0,57 ở pro: gần như đoán mò; bản mới phải > 0,7 mới đáng nối vào). **Rủi ro.** Không đạt 0,7 thì KHÔNG đưa vào, giữ cách hiện tại.

#### D3. Khi nào được liều
Chỉ bốn trường hợp, đều đã có trong luật chốt: có khiên phủ tới lúc ra (đổi mạng); đang Sâm / Superman; địch đang bị nhốt và sổ báo hết hẳn đồ cứu; 20 giây cuối khi luật hết giờ bất lợi cho mình (chờ câu 3). Ngoài ra dùng bảng C3. Không cố ý dính vì trông vào pet (đã chốt).

### E. Bẫy chuột và các món ít dùng

#### E1. Bẫy chuột: rải sớm, ở cổ chai, nhớ mãi
- **Nói gì.** Bẫy chỉ đặt được ở ô sàn kẹp giữa hai thùng đối diện, nên phải rải trong lúc farm, trước khi thùng vỡ hết. Đặt rồi thì còn mãi tới khi có người giẫm, kể cả khi thùng hai bên đã vỡ và tia đã quét qua. Giẫm là bị nhốt như dính bom.
- **Vì sao.** Người dùng (câu 8). [ĐO] ô kẹp trên / dưới đặt được 1 / 1; bẫy của mình nhốt được mình (121015), Khiên tự động không bật. [VIDEO 12] bẫy nằm ≥ 12 s sau khi thùng mất, pro giẫm lại đúng đường cũ, bị nhốt sau ~0,1 s dù đang bật Radar. Với máy: 0 / 3, nên chỉ có nghĩa khi đánh người.
- **Tính thế nào.** 
  - **Chỗ đáng đặt** (chấm điểm từng ô ứng viên, dùng thuộc tính map ở H3): (1) ô sẽ thành **cổ chai** khi thùng quanh đó vỡ (ô mà bỏ đi thì sàn tách làm hai phần); (2) ô nằm trên đường ngắn nhất từ phía địch tới món đồ ngon mà Kính soi đã thấy; (3) ô trên lối rút địch hay dùng (hồ sơ F2). Trừ điểm nếu ô đó nằm trên đường mình cần: lối thoát chính, đường vòng nối bom. Đặt tối đa 2 cái, trong 25 s đầu.
  - **Lúc đặt:** đang farm đi ngang ô ứng viên, ô sạch ≥ 0,5 s theo lịch nguy xấu nhất, địch cách ≥ 5 ô (mở bảng V đứng yên 0,21–0,36 s).
  - **Nhớ và tránh:** mọi bẫy đọc từ danh sách bẫy 0x7bb468; bẫy của mình và của địch đều là ô cấm trên đường mình (đã có `o_cam`). Nếu S2 cho thấy bẫy địch KHÔNG có trong bộ nhớ: đánh dấu "ô nghi" mỗi khi địch đứng yên ≥ 0,2 s ở một ô kẹp hai thùng trong lúc farm.
  - **Lùa:** báo cho mảng tấn công rằng ô có bẫy mình là ô địch hoặc không dám vào (mất một lối chạy) hoặc vào thì bị nhốt. Cả hai đều lợi.
- **Phải đo.** B1 (hai thùng trái–phải có đặt được không; thùng đẩy được có tính không), S2 (bẫy địch có trong danh sách của mình không; người có nhìn thấy bẫy mình không: câu 6), N9 (đứng lệch thì giẫm bẫy tính theo ô nào), L5 (bay Lò xo qua bẫy có dính không).
- **Kiểm.** 2 bot: tỉ lệ bẫy có người giẫm, mình tự giẫm = 0, thời gian mất để đặt. Đạt: ≥ 1 trong 4 bẫy có người giẫm hoặc làm địch đổi đường rõ; không lần nào mình bị bom dí lúc đang mở bảng. Không đạt sau 20 trận thì bỏ món này.
- **Rủi ro.** Tự nhốt mình khi hết đường mà ô thoát duy nhất là bẫy của mình: lúc đặt đã trừ điểm ô nằm trên lối thoát. Tốn 0,3 s đứng yên đầu trận lúc pro hay ép sớm (14 / 37 trận ép trước giây 10).

#### E2. Keo: món chống bị bám, bấm được ngay
- **Nói gì.** Keo ở phím số (ô 4) nên dùng được tức thì. Vai trò chung: thả dưới chân khi địch đang đuổi sát sau lưng hoặc lao tới lúc họ có khiên. Họ hoặc khựng lại, hoặc chạy tốc 2 trong 12 s.
- **Vì sao.** [ĐO] 48 / 51 lần Keo có người dính là trong 1 giây đầu; nằm lâu gần như phí. [VIDEO] 16 lần pro dính vì bị bám và giao nhau. CHOT mục 8: Keo nay dùng cả với người. Địch tốc 2 thì mọi phép "địch kịp thoát" của mảng tấn công nghiêng hẳn về mình trong 12 s.
- **Tính thế nào.** Bấm khi: địch cách ≤ 2 ô theo đường đi, đang chạy về phía mình (dự phóng 0,2 s của họ đi qua ô mình đang đứng), và mình có lối ra phía trước. Không đặt ở ô sắp có tia (tia xoá Keo). Keo của mình là ô cấm với mình (8 lần tự giẫm, 96 s tốc 2 [ĐO]).
- **Phải đo.** B2 (tốc thật khi dính; người nhìn thấy Keo thì có né không: chỉ rank trả lời). **Kiểm.** 2 bot và rank: tỉ lệ Keo có người dính trong 1 s; số lần mình dính lúc bị bám. **Rủi ro.** Người thấy Keo sẽ vòng: khi đó nó vẫn cắt được một lối đuổi, nhưng đừng trông vào việc làm chậm.

#### E3. Bóng tàng hình, Vỏ chuối
- **Bóng tàng hình** (3 lần × 16 s, mở bảng V): chỉ có nghĩa với người. Bật khi địch KHÔNG có Radar đang chạy (đọc được cờ Radar của họ) và mình sắp nuôi ≥ 2 gốc gần họ. [VIDEO] 38 45,75 bật rồi đặt dãy, địch bị nhốt 49,61; pro hay bật lúc tách xa. Máy và bot đọc dữ liệu nên không kiểm được ở phòng tập: chỉ đo ở rank (so tỉ lệ dính của bom ẩn và bom thường). Rẻ, đáng thử. HLM36 đang hết món này, cần mua lại.
- **Vỏ chuối** (1 cái): chưa có số nào, máy chưa từng trượt. Để sau cùng; đo ở 2 bot (B2) rồi mới nghĩ.

### F. Đọc người; mở trận, giữa trận, cuối trận

#### F1. Người khác máy ở đâu
| | Máy Cực khó [ĐO] | Người (pro) [VIDEO / lời người dùng] | Bot dùng thế nào |
|---|---|---|---|
| Phản ứng với bom mới | rời vùng sau trung vị 0,23 s | số tạm 0,15 s; mắt không kịp với đòn nổ tức thì | tham số theo đối thủ (F2) |
| Biết giờ nổ | chính xác | ước chừng: rời sớm thừa ~1,16 s, vào lại trễ ~1,07 s | mình đi sát đuôi tia được, họ thì không (H5) |
| Lớp đỡ | khiên tự động bật ~0,25 s trước nổ; tự thoát đúng 3 lần | khiên phải bấm tay; Kim bấm sau 0,3–0,8 s; pet 60 % | sổ C1 |
| Thói quen | không rõ | có: xuống rồi ngang đáy (02), vượt đầu dãy (09, 01, 05), men ngoài vật cản (34, 38), né xong quay vào tia còn cháy (9 trận), vừa thoát quay thẳng lại (20, 29) | hồ sơ F2 |
| Bẫy, Keo, bom ẩn | không giẫm bẫy; đọc được hết | giẫm bẫy (12); bị bom ẩn che mắt | E |
| Nửa ô | không | có dùng | địch biết nửa ô thì phải thắp HAI đường kề nhau mới trúng (báo mảng tấn công) |
| Đấu trí | không | đọc được thói quen của mình | H6 |

#### F2. Hồ sơ đối thủ: con số phản xạ là số TẠM, cập nhật theo trận thật
- **Nói gì.** 0,15 s chỉ để khởi động. Bản ghi mỗi trận đã chứa toàn bộ trạng thái từng nhịp, nên không phải ghi thêm gì lúc đánh: một script chạy SAU trận (chỉ đọc bản ghi) rút ra các mẫu dưới đây và cộng vào hồ sơ.
- **Vì sao.** Người dùng 20/12: "mắt người không phản ứng nhanh kịp… cái thông số 0,15 sau này cho đi đánh rank để train với người thật sẽ phải update dựa vào các trận". [VIDEO] không đo được phản xạ (hình thưa), chỉ biết báo trước < 1 s thì dính 6 / 47.
- **Mỗi trận rút ra gì.**

| Nhóm mẫu | Cách nhận ra trong bản ghi | Ghi lại |
|---|---|---|
| Phản xạ | "kích thích bất ngờ" = bom mới hoặc tia mới phủ ô địch đang đứng / sắp tới trong 0,3 s, còn < 1 s là nổ. Đo từ lúc nó hiện tới lúc vận tốc địch đổi (đổi hướng, đứng → chạy, chạy → dừng) | trễ (nấc 50 ms vì gói mạng cách nhau ~33 ms); loại kích thích; họ đang làm gì; kết quả (thoát / dính / bật khiên). Bỏ mẫu trễ < 60 ms (trùng hợp) và mẫu mà hướng cũ vốn đã thoát |
| Hướng né | cùng các lần trên | giữ hướng / rẽ vuông (trái, phải) / quay ngược; về phía rộng hay phía tường; về phía vật cản hay xa nó |
| Bị ép chạy về đâu | lúc số lối ra của họ ≤ 2 | chọn lối nào, lối đó rộng hay hẹp, gần hay xa mình, có quay lại ô vừa nổ trong 0,8 s không |
| Khiên | cờ khiên bật | bật trước tia bao lâu; bật để thoát hay để lao vào; bật xong lao tới hay rút |
| Kim | bị nhốt → thoát không có pet | số giây từ nhốt tới thoát; 1 s bất tử sau đó đi đâu (lao lại hay giãn) |
| Lò xo, món kích | cờ nhảy, giờ ném, Đinh, bom không tự nổ | dùng lúc nào, mình đang ở đâu, trúng hay hụt; mình đứng trong chữ thập bom của họ bao lâu thì bị kích |
| Nửa ô | vị trí px của họ lúc tia tới | tỉ lệ đứng lệch 15–25 px; có né bằng lệch không |
| Nhịp trận | – | giây bắt đầu ép; khoảng cách hay giữ; thời gian farm |

- **Lưu ở đâu.** Đề xuất `Bot_auto/nao_pro/doi_thu/<ten_nick>.json` (mỗi đối thủ một file: mẫu thô gọn + số tóm tắt + số trận + ngày), cùng thư mục có `_chung_nguoi.json` (gộp mọi người thật) và `_chung_bot.json`. Máy thì đã có trong `mon/thong_so_mon.json` mục `doi_thu`. Chỉ lưu tên nick trong game và số đo, không lưu gì khác.
- **Bao nhiêu mẫu thì đổi số.**
  1. Vào trận: đọc tên địch (danh sách phòng đọc được từ bộ nhớ), nạp hồ sơ riêng; chưa có thì dùng số chung của người; chưa có nữa thì 0,15 s.
  2. **Số chung** chỉ đổi khi có ≥ 60 mẫu phản xạ hợp lệ, từ ≥ 10 trận và ≥ 5 đối thủ khác nhau. Mỗi lần đổi không quá 0,03 s, lưu số cũ để lùi.
  3. **Số riêng một người** trộn dần: (n × số riêng + 10 × số chung) ÷ (n + 10). Tức 10 mẫu thì tin một nửa, 30 mẫu trở lên coi như của riêng họ.
  4. **Dùng phân vị nhanh, không dùng trung vị:** lưu cả phân bố, đưa cho phép tính trúng con số ở mức 20 % nhanh nhất (để phép tính vẫn đúng khi họ phản xạ tốt). Cách dùng cụ thể do mảng tấn công quyết.
  5. Thói quen hướng: cần ≥ 8 lần cùng tình huống mới dùng, và chỉ dùng như xác suất (ví dụ 70 / 30). Trong một trận, mẫu của chính trận đó nặng gấp ba; đoán sai hai lần liền thì quay về số chung (người đổi thói quen khi bị bắt bài).
  6. Mẫu từ 2 bot đấu nhau KHÔNG bao giờ trộn vào hồ sơ người.
- **Lưu ý về số đo.** Cái đo được là phản xạ của người CỘNG trễ mạng hai chiều của họ. Đó cũng chính là thứ phép tính cần (mình luôn thấy họ muộn đúng chừng ấy), nên không phải tách ra. Chỉ cần đo một lần ở 2 bot xem riêng phần mạng là bao nhiêu (S5).
- **Kiểm.** Chạy script trên bản ghi 4 máy trước: phải ra lại con số 0,23 s đã đo tay. Rồi 2 bot ở chế độ giả người (G): phải ra đúng độ trễ mình đã cài cho bot kia (±0,05 s). Đạt hai bài đó mới tin số đo trên người thật.
- **Rủi ro.** Mẫu ít mà đổi số là chạy theo may rủi: giữ đúng ngưỡng trên. Một người có thể dùng nhiều nick, một nick có thể nhiều người chơi: hồ sơ riêng chỉ là điểm trừ / cộng nhẹ quanh số chung.

#### F3. Mở trận
- **Nói gì.** Giữ nguyên điều đã chốt (Sâm + 3 Khoan ngay, farm theo "độ muốn farm", cơ hội ngon thì đánh). Thêm bốn việc nền:
  1. **Tranh đồ cứu:** Kim trên sàn là +1 lớp đỡ cho bên nào nhặt. Đã soi thấy Kim thì lấy trước, kể cả khi mình không cần (đã chốt nhặt mọi khoảng cách; thêm ý "để địch khỏi lấy").
  2. **Giây 12–15, lúc Sâm sắp hết:** tốc sắp tụt 1–4 nấc. Không ở trong 4 ô quanh địch, không đang giữa một vòng nối cần tốc cao.
  3. **Rải Bẫy chuột trong 25 s đầu** khi đấu người (E1).
  4. **Vẫn chạy 5 câu hỏi D1 trong lúc farm:** [VIDEO] 14 / 37 trận pro bắt đầu ép trước giây 10; người sẽ không đợi mình farm xong.
- **Vì sao.** [VIDEO] bảng mở trận 37 trận; [ĐO] Sâm 14,97–14,99 s rồi tụt ngay. **Tính.** Các điểm cộng / trừ trong chấm điểm nước đi, không có mốc giây cứng (đã chốt không dùng mốc cứng). **Phải đo.** Không. **Kiểm.** 4 máy và 2 bot: số lần dính trong 20 s đầu = 0; chỉ số lúc giây 30 không thấp hơn bản trước. **Rủi ro.** Tranh đồ xa quá làm chậm farm: tính bằng giây đi thật.

#### F4. Giữa trận: làm hai việc cùng lúc
- **Nói gì.** Người dùng đã chọn: mở bảng đồ lúc bom đang đếm hoặc đã tách xa. Định nghĩa bằng số "cửa sổ rảnh" để mở bảng V (0,21–0,36 s đứng yên, Space và phím số bị nuốt):
  - ô đang đứng sạch thêm ≥ 0,5 s theo lịch nguy xấu nhất (tính cả địch thả ngay, kích ngay);
  - địch cách ≥ 4 ô theo đường đi, HOẶC địch đang bận né (đang trong vùng bom, dư của họ < 0,5 s);
  - mình không có vòng nối nào tới hạn trong 0,6 s tới.
  Gom các món cần mở vào một lần (Radar nối, Bóng tàng hình, Bẫy): khe giữa hai lần mở 13–49 ms vẫn ăn [ĐO 22 / 22]. Món vừa dùng gần nhất thì bấm Ctrl, khỏi mở bảng.
- **Vì sao.** [VIDEO] pro mở bảng ngay sau khi thả cụm và đã rẽ ra ô sạch (04, 29, 39, 30, 13); mở sát giờ nổ thì dính (09 28,1 nghi). [ĐO] 211 / 8.612 lệnh đặt bom từng bị mất vì bảng đang mở.
- **Phải đo.** Không. **Kiểm.** Số lệnh mất khi bảng mở = 0; số lần dính trong 0,5 s quanh lúc mở bảng = 0; Radar phủ ≥ 95 % thời gian trận. **Rủi ro.** Chờ cửa sổ rảnh mãi thì Radar hở: quá 2 s chưa có cửa sổ thì tự tạo (rẽ ra ô sạch).

#### F5. Cuối trận và khi vừa thoát nhốt
- **Còn ít giờ** (review lô 5: trận 060434 hết 180 s còn 1 máy; 3 gốc thả ở giây 177–179 không kịp nổ; giây 163 còn chạy đi nhặt Nước):
  1. Không thả gốc nào mà giờ nổ rơi sau lúc hết trận, trừ khi nó dùng để chặn đường.
  2. 25 giây cuối không đi nhặt đồ cách quá 3 ô.
  3. Giá của mọi món về 0 dần trong 30 giây cuối: còn Phi tiêu, Bóng điều khiển, Đinh, Lò xo thì dùng hết vào đòn có phép tính trúng tốt nhất.
  4. Nếu luật hết giờ có lợi cho mình thì chơi giữ: giãn ra, bảng C3 lùi một dòng. Bất lợi thì lên một dòng (vẫn chỉ đổi mạng khi có khiên). **Luật hết giờ ở trận đánh người: chưa biết, câu 3.**
- **Mình vừa thoát nhốt** (đã chọn: mặc định giãn, chỉ phản khi địch đang lao tới và khoá được lối): mình có ~1,0 s bất tử, client không tính dính trong lúc đó [MÃ]. Dùng 1 giây này để đi XUYÊN tia ra chỗ có số lối ra lớn nhất, không quay lại hướng cũ, không bám theo địch ([VIDEO] 08 49,1 bám thẳng rồi thua). Phản đòn chỉ khi địch trong 2 ô, đang đi về phía mình, và phép tính của mảng tấn công đạt.
- **Mình đang bị nhốt:** chỉ chậm ~0,7 s là bị chạm ([VIDEO] 20). Lớp `Kim` đã có (chờ pet 0,12 s). Thêm: địch tới chạm được trong < 0,35 s thì bấm Kim ngay, không chờ pet.
- **Kiểm.** Phát lại 060434 từ giây 162; 2 bot: giây từ lúc còn 30 s tới đòn có mục tiêu đầu tiên. **Rủi ro.** Xả món cuối trận vào chỗ không có cửa là phí cho lô đo: vẫn đòi phép tính trúng tối thiểu.

### G. Tập 2 bot đấu 1 đấu 1 trong phòng khoá (chỉ đề xuất, chưa dựng gì)

#### G1. Tập để kiểm những gì máy không cho kiểm
Bẫy chuột; rơi thú; khiên bấm tay; Kim bấm trễ; Lò xo của địch; địch biết nửa ô; trễ vị trí qua mạng; và quan trọng nhất: **sổ "địch còn gì" có đáp án** vì bot kia đọc được túi thật của chính nó.

#### G2. Ba kiểu cặp đấu, mỗi kiểu trả lời một câu hỏi
| Cặp | Bot địch | Dùng để | KHÔNG dùng để |
|---|---|---|---|
| **Giả người** (chính) | cùng não nhưng "nhìn chậm" (G3) | đo tỉ lệ trúng của đòn nổ sát, món kích, bẫy, sổ địch, script hồ sơ | – |
| **Hết sức** | cùng não, không trễ | bài kiểm GIỮ MẠNG nặng nhất: địch phản xạ trong 1 nhịp, kích chuẩn từng px | chỉnh ngưỡng tấn công (bot không trễ né được gần hết, số sẽ bi quan sai) |
| **Mới đấu cũ** | bản đóng băng tốt nhất trước đó (`nao_dong_bang/pro_<mã>`) | quyết có thay bản không: bản mới phải thắng ≥ 60 % trong ≥ 20 trận, đổi chỗ xuất phát | – |

#### G3. Bot "giả người": cách xử lý việc bot không có trễ phản xạ
- **Nói gì.** Một công tắc cho bot đóng vai địch. Bật lên thì:
  1. **Nhìn chậm:** mọi thứ MỚI do đối phương gây ra (bom mới, tia nổ sớm, đối phương đổi hướng, món đặt sàn) tới não nó sau một độ trễ rút ngẫu nhiên từ phân bố của người. Khởi đầu: nhanh 0,15 s, giữa 0,22 s, chậm 0,30 s [SUY: phản xạ nhìn của người thường 0,2–0,25 s]; sau này lấy đúng phân bố trong `_chung_nguoi.json`. Việc nó tự làm và thứ nó đã thấy rồi thì không trễ.
  2. **Không biết giờ nổ chính xác:** giờ nổ nó dùng = giờ thật lệch ngẫu nhiên ±0,15–0,3 s, nên nó rời sớm và vào lại trễ như người.
  3. **Đồ cứu bấm trễ:** Kim sau 0,3–0,8 s ([VIDEO] 14 / 14), khiên sau độ trễ nhìn.
  4. Tuỳ chọn: không đọc danh sách bẫy và bom ẩn (như mắt người).
  Ba mức: dễ / vừa / khó = trễ giữa 0,30 / 0,22 / 0,15 s.
- **Vì sao.** Người dùng (main chuyển lời, 20/12): bot đấu bot thì không có trễ như người, kết quả tập sẽ lệch. Không làm thế này thì mọi ngưỡng món sẽ được chỉnh cho một đối thủ không tồn tại.
- **Kiểm.** Script hồ sơ (F2) chạy trên các trận này phải đo lại đúng độ trễ đã cài. **Rủi ro.** Bot giả người vẫn là bot: đường chạy, thói quen của nó không giống người. Vì vậy số từ đây chỉ là bước giữa; số cuối cùng phải đến từ rank.

#### G4. Chống học thói xấu của nhau
1. Mọi thống kê ghi kèm loại đối thủ: `may_cuc_kho` / `bot` / `bot_gia_nguoi` / `nguoi`. Không chép tỉ lệ từ loại này sang loại khác (đã là nguyên tắc ở `mon_chung.md`).
2. Thay đổi nào thắng ở 2 bot cũng phải qua lại 2 trận 4 máy Cực khó (0 dính) trước khi giữ.
3. Không sửa não để khai thác một lỗi RIÊNG của bản cũ: lỗi đó ghi lại để sửa cho cả hai, không tính là tiến bộ.
4. Hai bot dùng hạt ngẫu nhiên khác nhau và chọn ngẫu nhiên giữa các nước ngang điểm, đổi chỗ xuất phát, đổi map: nếu không, hai bản tất định sẽ lặp lại đúng một trận.

#### G5. Thứ tự tập và số đo mỗi trận
| Bước | Việc | Đạt là |
|---|---|---|
| 0 | Đo cơ chế hai người, chưa đánh: S1–S10 (bảng mục 3) | có đủ số |
| 1 | Sổ "địch còn gì" so với túi thật | đúng 100 % các món đếm được, Kim không đếm thiếu |
| 2 | Giữ mạng: cặp "hết sức" | 0 dính trong 10 trận mà vẫn ra đòn (không trốn) |
| 3 | Đòn nổ sát và món kích: cặp "giả người" mức vừa rồi khó | tỉ lệ trúng theo từng món, so với phép tính dự báo |
| 4 | Bẫy chuột, Keo chống bám, canh nổ lúc khiên hết, rơi thú | từng món có số |
| 5 | Mới đấu cũ mỗi khi có bản mới | ≥ 60 % / 20 trận |

Mỗi trận ghi: ai thắng, giây; từng lần dính của mỗi bên (bom của ai, báo trước bao lâu, dư của người dính, đang dựa vào cái gì: tư thế lệch / khiên / Lò xo); nhốt → chết hay thoát bằng gì; món dùng, trúng / hụt; sổ địch sai món nào; số lần hết đường; p99 của nhịp não.

#### G6. Cái gì vẫn kiểm bằng 4 máy Cực khó; cần gì ở nick thứ hai
- **Vẫn dùng 4 máy cho:** an toàn dưới mật độ bom cao từ 4 phía (1 đấu 1 không tạo được); tỉ lệ gốc được nối, quả cuối sát; farm và độ muốn farm; chốt mạng nhiều mục tiêu; tốc độ tính (p99).
- **Nick thứ hai cần:** nhân vật cùng chỉ số (kiểu Siêu Thiên Sứ / Siêu Lucy: 2 / 2 / 6, tối đa 9 / 8 / 10); bộ 8 ô và bảng V giống HLM36 (để sổ có đáp án đủ món); pet Thủy Long nếu muốn kiểm đếm lượt pet, hoặc cố ý để pet không cứu cho vài lô ngắn kiểm kết liễu; đủ vàng mua món (rẻ). Chọn nick nào: **câu 1.**
- **Rủi ro.** Hai game + hai não cùng máy trong lúc 3 nick khác cày vàng: máy bận đã từng làm dính (p99 25 ms). Nên tập 2 bot lúc tạm dừng cày, hoặc chấp nhận loại các trận có nhịp > 20 ms.

### H. Mở rộng: những tư duy còn thiếu ở mảng nền

#### H1. Chọn chỗ đứng: an toàn VÀ đe doạ
- **Nói gì.** Mỗi ô (và mỗi tư thế trong ô) có hai điểm số. An toàn = D2 (địch cần mấy nước để khoá mình) + số giây trễ được. Đe doạ = trong 0,5 s tới, từ đây mình tới được bao nhiêu ô nối / ô thả mà vùng nổ phủ chỗ địch có thể đứng. Chỗ đứng tốt là chỗ cao cả hai.
- **Ba mẫu hình dùng được ở mọi map** [SUY, có ví dụ video]: (1) **đứng chéo** với địch, không chung hàng / cột trống: họ không đánh thẳng được bằng một quả hay một Phi tiêu, còn mình bước một bước là vào hàng ([VIDEO] "tiến tới 1–2 ô rồi tách vuông góc"; 02 47,5 hai bên chung cột, cứ kéo lên thì bị cắt ngang). (2) **Đứng sau vật che:** khối cứng chặn tia, nên ô ngay sau khối so với bom địch là ô miễn tia. (3) **Đứng ở ngã ba, ngã tư**, không đứng cuối hành lang.
- **Tính thế nào.** Hai điểm số cộng vào chấm điểm nước đi lúc "chờ / rình / múa" (code đã có chỗ đứng sẵn `rinh`: thêm thành phần an toàn bằng D2 và thành phần chéo). **Phải đo.** Không. **Kiểm.** Phát lại trên bản ghi: điểm chỗ đứng ở 1,5 s trước các lần dính / hết đường phải thấp hơn rõ so với lúc bình thường; 4 máy: hết đường giảm, nối không lùi. **Rủi ro.** Thêm điểm số là thêm việc tính: gộp vào nhịp nhẹ, không tính mỗi nhịp.

#### H2. Khoảng cách đẹp
- **Nói gì.** Khoảng cách tính theo ĐƯỜNG ĐI, không theo đường chim bay. Ba vùng: **vùng ra đòn** dưới 2 ô, chỉ ở trong đó ≤ 0,6 s rồi tách; **vùng đe doạ** 2–4 ô, khi mình có gốc sắp nổ và còn ≥ 2 suất bom; **vùng chờ** 4–6 ô và đứng chéo. Địch đang có khiên: lùi ra ngoài quãng họ chạy được trong lúc khiên còn, hoặc để vật cản ở giữa.
- **Vì sao.** [ĐO] múa xa hơn 4 ô thì máy dính giảm 62 % dù số bom gần như cũ. [VIDEO] pro giữ 4–8 ô khi dò đường, 7–12 ô khi chưa tranh được cửa, áp 1–2 ô rồi tách. Người dùng: không cần đuổi người để dame.
- **Tính thế nào.** Một hàm điểm theo khoảng cách đường đi, đỉnh ở 3 ô khi có gốc sắp nổ, đỉnh ở 5 ô khi không có; cộng vào chấm điểm chỗ đứng. Số 3 và 5 là điểm xuất phát. **Kiểm.** Phân bố khoảng cách của bot so với lúc máy / người dính. **Rủi ro.** Không biến thành "bám theo": điểm này nhỏ hơn điểm an toàn.

#### H3. Đọc map lạ thành "ngõ cụt, hành lang, cổ chai, vật che"
- **Nói gì.** Đầu trận (một lần, vài ms) bot đổi lưới map thành các thuộc tính. Mọi nguyên tắc trong file này và bên tấn công chỉ hỏi các thuộc tính đó, không hỏi "trụ", "cột buồm". Trụ của map thuyền chỉ là "một khối cứng có đường vòng quanh".
- **Tính thế nào.** Từ lưới (sàn, khối cứng, thùng) dựng HAI đồ thị sàn: hiện tại, và "khi thùng vỡ hết". Với mỗi ô sàn tính: số lối kề; độ sâu ngõ cụt; có phải cổ chai không (bỏ ô đó thì sàn tách đôi); có thuộc một vòng khép kín quanh vật cản không (chỗ chạy vòng được); có khối 2 × 2 trống phía dưới không (thả lướt A4); có vật cản kề + ô đáp không (Lò xo B1); độ dài hàng / cột trống qua ô (tia và Phi tiêu đi xa tới đâu); có nằm sau khối cứng so với hướng nào không (vật che); có kẹp giữa hai thùng không (Bẫy chuột E1). Thùng vỡ thì cập nhật lại phần quanh nó.
- **Vì sao.** Người dùng: "không muốn tư duy đơn lẻ mỗi map này có cái cột kia", "phải tư duy rộng ra". 
- **Phải đo ở mỗi map mới.** Hình thùng nào đẩy được (ở Thuyền Chiến 15 chỉ `Box03`); khối nào nhảy Lò xo qua được; đồ rơi kiểu gì; có vật thể đặc biệt không (**câu 8**).
- **Kiểm.** Chạy bộ tính trên lưới của các map đã có trong bản ghi (Thuyền Chiến 15, các map boss, map vàng), in bản đồ thuộc tính cho người xem; rồi đánh 2 trận ở một map thứ hai với 4 máy. Đạt: không cần sửa dòng nào trong não khi đổi map. **Rủi ro.** Map có cơ chế riêng (nếu có) cần thêm loại ô: chưa biết cho tới khi hỏi.

#### H4. Thú cưỡi
- **Của mình.** Đã chốt: không nhặt, ô thú là ô cấm (từng cưỡi nhầm Rùa 135 s tốc 2). Thêm từ mã game: lúc lên thú bị khoá di chuyển tới 0,45 s [MÃ, chưa đo], nên giẫm nhầm thú lúc đang né là rất nguy. Lỡ cưỡi rồi thì xuống thế nào: **câu 7.**
- **Của địch.** Thú là một lớp đỡ (đang cưỡi thì client bỏ qua lần dính [MÃ], mất thú thay cho bị nhốt). Sổ C1 đọc thẳng loại thú. Tốc của họ đổi theo thú (rùa 2, cú 5, cá mập 7, rùa đỏ 9, đĩa bay 10 [MÃ]); đĩa bay đi được trên thùng, nên đường chạy của họ phải tính lại ([VIDEO] 14: địch lên đĩa bay, bom không còn chặn đường như lúc đi bộ). Rơi thú thì đứng yên một lúc và dính ngay (người dùng): bao lâu thì đo S6 qua trường "giờ mất thú". Địch vừa NHẶT thú cũng có thể bị khoá 0,45 s: cửa sổ thứ hai cho mảng tấn công [SUY].

#### H5. Đi sát đuôi tia
- **Nói gì.** Người chờ tia tan rồi mới vào, trễ khoảng 1 giây. Bot biết từng ô tia tắt lúc nào: bước vào đúng lúc tắt hẳn (cộng 1–2 khung hình), và đi qua ô SẼ nổ khi chưa tới giờ (đã chốt ở CHOT mục 5). Kết quả: mình tới chỗ mà người tưởng còn bị tia chặn, sớm hơn họ gần một giây.
- **Vì sao.** [VIDEO cũ, 7 trận] người rời ô sớm thừa ~1,16 s, vào lại trễ ~1,07 s. [ĐO] tia 0,758 s (0,72–0,79), lan 33 ms mỗi ô. Đây là lợi thế nhịp thuần tuý của thuật toán, dùng được ở mọi map.
- **Tính.** Đã có trong lịch nguy; cái thêm là đưa "giờ vào được" vào việc chọn đường tới chỗ đứng đe doạ (H1) và đường quay lại nối. Giữ luật chờ tắt HẲN, không dùng mẹo 0,25 s cuối. **Kiểm.** Giây trung bình từ lúc tia tắt tới lúc mình vào ô cần vào, so với bản trước; dính do vào tia = 0. **Rủi ro.** Đợt nổ kế (nhóm lỗi V): luôn kiểm cả các cụm chưa nổ phủ ô đó.

#### H6. Chống bị đối thủ dùng đúng các đòn này lên mình
| Đòn của họ | Mình chống bằng |
|---|---|
| Kích nổ tức thì (Phi tiêu, Bóng điều khiển, Đinh) | Không đứng trong chữ thập của quả nào họ kích được, TRỪ KHI tư thế px của mình an toàn với quả đó nổ ngay (A2). Phi tiêu chỉ bay thẳng theo hướng mặt tới khi gặp tường / thùng: họ phải chung hàng hoặc cột với quả bom. Ô có Đinh của họ = ô không thả bom, và bom họ thả lên đó nổ ngay. Sổ báo họ hết món kích thì bỏ ràng buộc |
| Nối sát nút | Khi một gốc bất kỳ còn < 0,5 s: không đứng ở ô mà "thêm một quả ở chỗ họ tới được" sẽ phủ mình và mình không ra kịp theo px. Bot phản ứng trong 1 nhịp, lợi hơn người ở đây |
| Dồn hết đường | D2 |
| Bẫy, Keo, Vỏ chuối | Đọc danh sách bẫy; ô nghi (E1) |
| Chạm khi mình bị nhốt | Kim ngay (F5); khi mình hết Kim thì chỗ đứng phải xa hơn quãng họ chạy trong 0,5 s hoặc có vật cản |
| Canh nổ lúc khiên mình hết | Ra khỏi vùng bom trước khi khiên hết 0,15 s (C2) |
| Đọc thói quen của bot | Chọn ngẫu nhiên giữa các nước ngang điểm; không lặp một kiểu hai lần liền; đảo giờ nối (đã chốt ở bản V1) |

Kiểm: cặp "hết sức" ở G2 chính là bài kiểm của cả bảng này.

### Điều KHÔNG đáng làm (nói thẳng)
- **Dùng vùng dọc 4,6 px làm chỗ đứng "an toàn hai phía" ở tốc 9–10:** hẹp hơn hai khung hình. Bot biết hàng nào nổ, chỉ cần lệch hẳn một phía.
- **Dựa vào "tia còn ≤ 0,25 s không gây dính":** mới 1 ca, trái luật đã chốt.
- **Bẫy chuột, Vỏ chuối, Bóng tàng hình khi đấu máy:** máy không giẫm (0 / 3) và đọc được hết.
- **Luật "chừa 1 Lò xo" và "hai lần nhảy cách nhau 25 s":** trái ý người dùng; thay bằng giá trượt.
- **Lấy số từ 2 bot đấu nhau làm số của người.**
- **Gọi phép thử "địch khoá lưng" cho mọi địch ở mọi khoảng cách:** lô 5 đã cho thấy mất nối mà không thêm an toàn; chỉ gọi khi địch tới được thật.
- **Chiêu riêng cho trụ, cột buồm; nhảy tới bọc; đứng góc hay ngồi trên thú chờ (pro 12 đứng 8 s):** người dùng đã bỏ hoặc không có lợi.
- **Đưa D2 vào nếu nó đoán dính không hơn 0,7 AUC:** thước cũ gần như đoán mò, không nối vào chỉ vì "nghe hợp lý".
- **Vỏ chuối:** một cái, chưa có số nào; làm sau cùng.

## 3. Phép đo cần làm trước, và thứ tự đưa vào HLM36

### 3.1 Bảng phép đo
Nơi đo: **T** = phòng tập khoá, máy Rất dễ, còn Khiên tự động (khung `do_dac/do_dinh_luot.py`); **2B** = cần hai bot trong một phòng; **R** = chỉ đo được khi đánh người thật. Mọi phép đo chỉ đọc bộ nhớ.

| Mã | Đo cái gì | Cách đo | Nơi | Cần cho |
|---|---|---|---|---|
| N1 | Hai cột kề cùng có tia, đứng đúng giữa (lệch 20 px): dính không. Một cột thì thoát không | 2 bom ở 2 cột kề nổ cùng lúc, rồi từng quả; 5 lượt mỗi kiểu | T | A1 |
| N2 | Tia ngang chỉ ở hàng mình, lệch xuống 7 / 8 / 10 / 13 px | bom cùng hàng khác cột; 5 lượt mỗi mốc | T | A1, A5 |
| N3 | Bom rơi vào ô nào theo từng px: lệch xuống 12–19, lệch ngang 13–19; đứng yên và đang đi | kiểu `dat` đã có, quét dày | T | A4 |
| N4 | Chạy trên ranh 6 ô: lệch trôi bao nhiêu; gặp chỗ một làn bị chặn thì bị kéo về đâu, mất bao lâu | chạy dọc và ngang, có / không vật cản bên | T | A3 |
| N5 | Giữ chỗ lệch: lắc ±3 px sai bao nhiêu; ép ngang khi ô bên và ô chéo đều chặn có giữ được lệch dọc không | đứng 2 s mỗi kiểu | T | A2, A6 |
| N6 | **Phi tiêu từ tư thế lệch:** ném ngang ở lệch xuống 0 / 8 / 12 / 15 / 17 / 19; ném dọc ở lệch ngang 0 / 10 / 15 / 17 / 19; bom cách 3 ô | mỗi mốc 3 lượt: tiêu có làm bom nổ không, mình có dính không | T | A5 |
| N7 | Bóng điều khiển: Space → nổ nhanh nhất là bao lâu; đặt lúc đang lướt góc thì rơi ô nào | 30 lần kích lấy phân bố; 10 lượt "đặt lướt rồi kích ngay" | T | A5 |
| N8 | Bom phải hiện trước cụm nổ bao lâu thì mới nổ cùng: 0,15 / 0,20 / 0,25 s | 10 lượt mỗi mốc | T | A4, B2 |
| N9 | Đứng lệch thì giẫm bẫy, nhặt đồ tính theo ô nào | bẫy / đồ ở ô dưới, đứng lệch xuống 8 / 12 / 15 | T | E1 |
| L1 | Lò xo qua vật cản dày 2 và 3 ô: có nhảy không, tốn mấy cái, bay bao lâu | 3 lượt mỗi kiểu | T | B1, C1 |
| L2 | Lò xo qua khối cứng, thùng đẩy được, sát mép bàn | 2 lượt mỗi loại | T | B2, H3 |
| L3 | Ô đáp bị chặn: game báo gì, có mất Lò xo không | 3 lượt | T | B3 |
| L4 | Nhảy lúc đang lệch nửa ô: có nhảy không, đáp ở tâm hay giữ lệch | lệch 10 / 15 / 20 px | T | B3 |
| L5 | Đang bay qua ô có bẫy / Keo / đồ: có dính, có nhặt không | 2 lượt mỗi loại | T | B3, E1 |
| L6 | Sau khi đáp bao lâu thì điều khiển lại được; nhảy khi dính Keo có được không | 5 lượt | T | B1 |
| K1 | Bấm khiên thứ hai lúc cái đầu còn 0,1 / 0,5 s: đặt lại, bị bỏ hay cộng | 3 lượt mỗi mốc | T | C2 |
| K2 | Đồng hồ khiên trong bộ nhớ là "đã chạy" hay "còn lại"; Khiên đội 4,87 hay 4,97 s | đọc trong lúc bật | T | C1, C2 |
| K3 | Cách phân biệt Khiên tự động với khiên bấm tay ở người khác | so giờ bật với giờ tia tới | 2B | C1 |
| B1 | Bẫy chuột: hai thùng trái–phải có đặt được không; thùng đẩy được có tính không; thùng vỡ rồi bẫy còn không | 2 lượt mỗi kiểu | T | E1 |
| B2 | Keo: tốc thật khi dính; Vỏ chuối: trượt nhanh bao nhiêu, có lái lại được không | bot kia giẫm | 2B | E2, E3 |
| S1 | Sổ "địch còn gì" so với túi thật của bot kia | cả trận | 2B | C1 |
| S2 | Bẫy / Đinh / Keo của ĐỊCH có nằm trong danh sách bẫy trên máy mình không | bot kia đặt, mình đọc | 2B | E1, H6 |
| S3 | Bóng điều khiển và bom ẩn của địch hiện thế nào trong bộ nhớ mình; nhận ra loại bằng trường nào | bot kia đặt | 2B | C1, H6 |
| S4 | Tầm bom của NGƯỜI khác có đọc thẳng được không (với máy luôn 0) | so với tia thật | 2B | C1 |
| S5 | Vị trí địch mình thấy trễ bao nhiêu so với vị trí thật trên máy họ | hai bản ghi cùng đồng hồ máy | 2B | F2, A1 (đoán địch đứng nửa ô) |
| S6 | Rơi thú: đứng yên bao lâu; lên thú: bị khoá bao lâu | một bot nhặt thú, bot kia đánh | 2B | H4, mảng tấn công |
| S7 | Trong phòng hai người: Khiên tự động, pet có hoạt động như khi đấu máy không | đếm | 2B | C1 |
| S8 | Hết giờ khi cả hai còn sống: game xử thế nào | để hết 1 trận | 2B | F5 |
| S9 | Chạm người đang bị nhốt: phải gần tới mức nào (px); bất tử sau thoát bao lâu | bot kia cố ý vào bẫy | 2B | F5, mảng tấn công |
| S10 | Nhận ra địch nhặt Kim (mã món, lúc biến mất) | đặt cảnh có Kim trên sàn | 2B | C1 |
| R1 | Phản xạ, thói quen của người thật (F2); hiệu quả Bóng tàng hình; người có né Keo, bẫy không | script hồ sơ sau mỗi trận rank | R | F2, E |

### 3.2 Thứ tự đưa vào HLM36 (từng điều một; điều nào làm dính nhiều hơn thì gỡ)
1. **Thước px dùng chung (A1), chỉ GHI chưa đổi hành vi:** mọi cửa an toàn ghi thêm "theo px thì an toàn / nguy". Đối chiếu với thực tế 2 lô. Không tốn rủi ro, là nền cho mọi bước sau.
2. **Sổ "địch còn gì" + bảng đồng hồ (C1, C4), chỉ ghi và hiện ở cửa sổ não.** Kiểm bằng 4 máy (3 Kim, khiên tự động).
3. **Luật khiên dư tới lúc ra khỏi tia + năm câu hỏi dùng chung (C2, D1).** Đây là phần giảm dính; làm trước các phần tăng liều. Kèm việc cân lại phép thử "địch khoá lưng" theo review lô 5.
4. **Lò xo thành bước đi trong tìm đường, bỏ luật chừa cứng (B1, B3)** sau khi đo L1–L4.
5. **Bài tập A7 bậc 1–3, rồi bật tư thế lệch khi đứng chờ (A2).**
6. **Thả lướt cho quả nối cuối (A4), nhảy qua vật che để nối (B2)** sau N3, N8, bậc 4.
7. **Phi tiêu, Bóng điều khiển từ tư thế lệch (A5)** sau N6, N7, bậc 5. (Phi tiêu đang tạm ngừng tự ném sau lô 5: bật lại cùng lúc với phép tính trúng mới của mảng tấn công.)
8. **Chỗ đứng, khoảng cách, đi sát đuôi tia (H1, H2, H5); cuối trận (F5).**
9. **Độ liều theo bảng C3** khi sổ đã chạy đúng.
10. **Dựng 2 bot: bước 0 → 5 của G5;** trong đó mới bật Bẫy chuột, Keo chống bám (E).
11. **Thuộc tính map (H3)** trước khi đổi sang map thứ hai.
12. **Script hồ sơ đối thủ (F2):** viết sớm (kiểm bằng 4 máy và bot giả người), nhưng chỉ đổi con số khi có trận rank đủ mẫu.
13. **D2 (địch cần mấy nước để khoá mình):** chỉ nối vào nếu bài kiểm trên bản ghi đạt.

## 4. Câu hỏi cho người dùng

**Câu 1. Cho hai bot đấu nhau thì lấy nick nào làm nick thứ hai?**
- A. Một nick phụ đang cày vàng (HLM39 hoặc MaiNgx), mua thêm đồ cho giống HLM36. (khuyên)
- B. BLUEE, tạm ngừng săn boss trong lúc tập.
- C. Lập một nick mới chỉ để tập.

**Câu 2. Khi đánh leo hạng với người, đối thủ có được mang Khiên tự động (khiên xanh lá tự bật khi sắp dính) không?**
- A. Không, chỉ có khiên phải bấm tay. (xem video thì có vẻ vậy)
- B. Có, như lúc đánh máy.
- C. Không chắc.

**Câu 3. Trận đánh người hết giờ mà cả hai còn sống thì tính sao?**
- A. Hoà, không ai thắng.
- B. Bên bị dính ít hơn thắng.
- C. Tính theo cách khác, hoặc không chắc.

**Câu 4. Đối thủ đánh leo hạng thường có pet cứu như Thủy Long của mình (cứu tối đa 2 lần mỗi trận) không?**
- A. Hầu hết có, cứ tính họ được cứu tối đa 2 lần. (khuyên, cho an toàn)
- B. Tuỳ người: có người không có pet cứu, có người pet cứu nhiều hơn 2 lần.
- C. Không chắc.

**Câu 5. Địch giẫm phải Bẫy chuột ngay sát mình (cách một ô, quanh đó không có bom), mình chạy tới chạm mất chưa tới 0,3 giây. Làm gì?**
- A. Chạm ngay, vì họ chưa kịp bấm Kim. (khuyên)
- B. Vẫn giữ luật cũ: chỉ chạm khi chắc họ hết Kim và pet.

**Câu 6. Bẫy chuột mình đặt thì đối thủ là người có nhìn thấy không?**
- A. Thấy rõ như mình thấy, chỉ là họ hay quên.
- B. Thấy mờ, phải để ý mới thấy.
- C. Không thấy.

**Câu 7. Lỡ cưỡi phải thú chậm (như Rùa) thì có cách tự xuống không?**
- A. Không, chỉ khi bị dính bom mới rơi.
- B. Có cách xuống (cho biết bấm gì).
- C. Không chắc.

**Câu 8. Các map đánh leo hạng có thứ gì đặc biệt ngoài tường, thùng và thùng đẩy được không (ví dụ ô trượt, cổng dịch chuyển, bụi che người)?**
- A. Không, chỉ khác cách xếp tường và thùng.
- B. Có, vài map có thứ riêng (cho biết map nào, thứ gì).
- C. Không chắc.
