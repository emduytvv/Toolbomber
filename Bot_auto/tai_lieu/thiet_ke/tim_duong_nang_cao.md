# Làm lại cách TÌM ĐƯỜNG để đi thẳng trên mạng đường move nâng cao · tư duy · 22/12/2026

Trạng thái: **KHÔNG DÙNG nguyên bản này.** Người dùng 22/12 ~06:10 chọn cách đơn giản hơn: tìm đường theo ô giữ nguyên, chỉ đổi điểm nhắm trong ô từ tâm sang điểm nửa ô (CHOT.md mục 4). Phần số đo, ca nguy (mục 5) và cách đo (mục 6) vẫn dùng. Chỉ phần DI CHUYỂN (lời người dùng 22/12 ~02:00: "làm move cho ổn trước").
Nhãn số: [ĐO] có trong file đo / báo cáo; [MÃ] đọc từ code; [SUY] suy luận, chưa kiểm. Ô: H1–H13 (hàng, trên xuống), C1–C15 (cột, trái sang phải).

## 1. Tóm tắt (lời thường)
- **Bỏ cách cũ** "tìm đường theo giữa ô, tiện thì lệch". Lô 20 cách cũ mới đi đường 12,4 % [ĐO do_buoc2, 3 trận]; vặn từng cửa chỉ thêm 0,01–2 điểm % [ĐO 20261222_pro_lo20.md mục 2].
- **Cách mới: bot tìm đường thẳng trên mạng đường** (lưới ranh trong ảnh `duong_move_nang_cao.png`). Giữa ô chỉ là đường dự phòng, dùng khi mạng không có lối.
- Hai lớp. Lớp 1 giữ nguyên: chọn việc, đích, giờ tới, mọi cửa an toàn. Lớp 2 mới: chọn ĐƯỜNG ĐI theo px trên mạng tới đúng đích đó.
- Ví dụ: đứng giữa H5 C3, cần tới H8 C7. Cũ: chạy giữa H5, về giữa C7 rồi mới rẽ xuống. Mới: lệch xuống vào đường ngang H5|H6, chạy sang phải,
  tới ranh C7|C8 thì rẽ xuống, chạy trên đường dọc tới H8. Tổng quãng chỉ chênh vài px, vì rẽ ở góc không phải về giữa ô.
- Gặp lịch nổ thì **đổi mép trên cùng đường** (6 px) trước khi phải bỏ đường. Lô 20 bỏ đường hàng hễ hàng dưới còn BẤT KỲ lịch tia nào (251 / 285 lần) [ĐO lô 20 mục 3]: cách mới xét theo giờ thân đi qua.
- Đầu trận farm là chính: chỉ đi mạng khi tới ô farm không trễ hơn (mục 4). Nối bom, Đinh, Phi tiêu, Bóng điều khiển, kéo quả: CHƯA đổi (mục 3).
- Luật cứng duy nhất: **không để dính bom**. Mọi bước vẫn qua cửa cũ `duyet_di` / `duyet_dat`. Tắt công tắc thì bot chạy y hệt bản trước.

## 2. Mô hình mạng
Thân = hộp 32 × 15 px, từ y + 4 tới y + 19. Dính khi tổng phần thân trên các ô có tia ≥ 316 px² (thân 480) [ĐO SO_DO L]. Thước của não đòi < 256 tại chỗ đứng và < 316 khi xê dịch 3–4 px [MÃ nua_o.py MAC_DINH].
**Đường DỌC = ranh giữa 2 cột** (dải xám nhạt trong ảnh). Mỗi ranh có 2 MÉP:
- Mép trái của ranh C2|C3: lệch phải 17 px so với giữa C2. Bom rơi C2. Thân nằm trên C2 285 px², trên C3 195 px² [MÃ duong_nc.py].
  Chịu được tia dọc riêng C3. Tia riêng C2 thì thước bác (285 ≥ 256), dù game chỉ dính từ 316.
- Mép phải: ngược lại. **Đổi mép = 6 px, ~18 ms ở tốc 10** (334 px/s [ĐO SO_DO 1]). Luật: đứng mép XA cột sắp nổ. Mép xa vẫn qua thước: 195 px², xê 4 px còn 255 < 316 [SUY tính].
  Hai cột cùng có tia lúc mình ở đó: ranh đó không dùng được.
**Đường NGANG = ranh hàng r với hàng r + 1** (dải xám đậm). Chỉ một phía (lệch lên ~30 px thì bom đã sang hàng trên [ĐO CHOT 4]). Có 3 chỗ đứng:
- "Ranh" lệch xuống 8,5 px: thân 240 / 240 hai hàng [SUY tính]. Game cho né từng hàng riêng trong dải 6,2–10,8 [ĐO], thước (xê 4 px) thì bác cả hai.
  → Chỉ dùng khi lúc mình ở đó cả hai hàng đều không có tia. Đây là chỗ đứng mặc định, sẵn sàng đổi cả hai phía.
- "Thấp" lệch xuống 12 px: hàng mình 128 px², hàng dưới 352 px² [SUY tính]. Né được tia hàng mình, bom vẫn rơi hàng mình (ranh +16 [ĐO SO_DO L]).
- Hàng dưới sắp có tia: lên lệch ≤ 4 px (coi như giữa ô, rời đường). Hai hàng cùng có tia: không dùng.
  Đây là cách xử lý "dải 2 px hẹp" (người dùng giao 21/12): không cố đứng trong dải hẹp khi có tia; chọn chỗ đứng theo hàng nào sắp nổ.
**Góc** = chỗ đường dọc gặp đường ngang. Rẽ ở góc không tốn thêm px. **Giữa ô** = đường cũ, luôn có trong mạng.

**Nút và cạnh** (cho người code):
- Nút = (ô chứa (x, y + 4), tư thế). Tư thế: giữa; mép trái / mép phải (đường dọc); ranh / thấp (đường ngang); góc = một mép + một chỗ đứng ngang.
- Cạnh đi 1 ô giữ tư thế: 40 px. Cần MỌI ô thân vắt lên đi được: sàn, không bom (kể cả Space chưa hiện), không món hại.
- Cạnh đổi tư thế trong ô: giữa → mép 17 px (51 ms ở tốc 10); đổi mép 6 px; xuống ranh 8,5 px; ranh → thấp 3,5 px.
  Mỗi lần đổi phím cộng trễ phím 10 ms (6–16) [ĐO SO_DO 2]. Rẽ ở góc: chỉ trễ phím.
- Giá một đường = giờ tới thật + λ × số giây đi ngoài mạng. λ đặt ở mục 4 và câu hỏi 2.
**Giờ tới / giờ rời và an toàn: tính trên px thật của thân, không trên ô.**
- Mỗi (ô, tư thế) có lịch nguy riêng: lúc nào tổng diện tích thân trên các ô có tia vượt ngưỡng thước. Cộng MỌI ô thân chạm, kể cả nổ lây, trễ server, biên như `San`.
- Sai số dọc hướng chạy: biên giờ như cũ. Sai số vuông góc: trôi lúc chạy thẳng trên đường, lô 20, đo bằng (lệch lớn nhất − nhỏ nhất) trong quãng:
  đường dọc 31 quãng giữa 0, p90 3,0, max 3,8 px; đường ngang 50 quãng giữa 0, p90 3,7, p95 5,3, max 5,6 px [ĐO script tạm `agent_td/troi_lan.py`]. Chạy giữa làn: giữa 3,3–3,8, p90 5,7–7,5 px.
- Vừa đổi phím thì thân trôi theo phím cũ: giữa 2,7 px, p90 7,3, p95 9,1 px ở tốc 10 [ĐO bàn giao việc 1 mục 4; soi1 #16]. Phải xét cả quãng trôi này, và cả đoạn phanh khi tới đích (soi1 #5).
- Trượt làn: ép phím vào ô bị chặn. Ép ngang mà lệch xuống chút nào là trượt xuống (82 / 83). Ép dọc mà lệch ngang ≥ 6 px là trượt sang bên [ĐO SO_DO 3].
  Game kéo về tâm làn còn trống mất 25–78 ms. → Cạnh trên đường chỉ có khi cả hai ô thân vắt đều trống. Đường tới chỗ bị chặn thì phải về giữa TRƯỚC đó.

## 3. Khi nào vẫn đi giữa ô; nối bom và món trong giai đoạn này
- Đi giữa ô khi:
  - chỗ hẹp (ô bên / ô dưới là tường, thùng, bom; người dùng: "đứng giữa bình thường thôi");
  - phía trước một trong hai làn bị chặn;
  - hai cột / hai hàng kề cùng có tia lúc mình đi qua;
  - tốc vừa đổi trong 0,3 s (Sâm hết, Keo, Superman) hoặc nhịp đọc dài hơn 30 ms: không VÀO tư thế mới, đang ở mép đường dọc thì giữ [MÃ duong_nc toc_on, nhip_dai];
  - tới ô có món cần nhặt bằng đường dọc. Lệch 15–21 px mới có 2 mẫu nhặt [ĐO SO_DO M], gói 0 đếm lại ở lô 20. Đường ngang lệch xuống ≤ 12 px vẫn nhặt (lệch dọc tới +15: 800 / 817 [ĐO SO_DO M]).
- Giữ nguyên cách cũ, không qua lớp 2: đẩy thùng, khoan, chạm, Đinh lướt, ném, kíp, nhảy Lò xo, thả lệch, đứng lệch chờ món nổ.
  Space vẫn qua `duyet_dat` + `bom_chac` với px thật [MÃ cua_pro.py], như lô 20 (34 / 34 bom trên đường đúng ô).
- Vòng nối (lô 20: 103 s "có vòng" + 26 s đi tới ô nối, phần lớn nhất của 356 s không đi đường [ĐO lô 20 mục 2]): đề xuất ở **gói 3**, theo câu hỏi 1.
  Đi mạng tới khi còn ≥ 0,4 s trước giờ phải có mặt ở ô nối. Sau đó về đúng cách đi và tư thế cũ (giữa ô / góc thả lệch) [SUY: 17 px là 51–85 ms ở tốc 10–6, chừa ×5].
  Giờ bấm, ô nối, thả lệch không đổi.
- Để giai đoạn sau (gộp bước 2 + 3): bấm Space / món từ đường (nối sát từ đường, Bóng điều khiển đặt → sang ô kề → nổ, Phi tiêu đứng lệch, kéo 2–3 quả).
  Mạng đã để sẵn chỗ: mỗi tư thế biết "bom rơi ô nào" và "chịu được tia nào", lớp tấn công sau chỉ cần đặt điểm bấm là một nút của mạng.

## 4. Pha farm đầu trận
- Pha farm = còn hơn 14 thùng (cùng mốc `cham/do_buoc2.py`). Trong pha farm λ = 0. Chỉ chọn đường trên mạng khi giờ tới ô farm KHÔNG trễ hơn đường cũ quá 1 khung (8,3 ms).
  Đường dài bằng nhau thì chọn đường nhiều mạng hơn. Bom vẫn đặt khi đang chạy (CHOT 6). Thân ở mép đường dọc hay đường ngang thì bom vẫn rơi đúng ô [ĐO SO_DO L].
- "Không chậm" bằng số:
  - mỗi chuyến farm trễ hơn kế hoạch cũ: p95 ≤ 8 ms (não tự ghi cả hai giờ tới);
  - dòng 8 (giây sân còn ≤ 14 thùng): trung bình 3 trận ≤ 40,5 s. Nền 6 trận trung bình 37,5 s (lô 19: 37, 42, 41; lô 20: 34, 40, 31) [ĐO], cộng 3 s nhiễu [SUY];
  - số bom pha farm không ít hơn nền.

## 5. An toàn: ca nguy đã biết → thiết kế mới tránh thế nào
| Ca (nguồn) | Cách tránh |
|---|---|
| Trôi theo phím cũ khi đổi phím, p95 9,1 px, chồng 240 → 318,6 (soi1 #16) | Kiểm cả đường gấp khúc của kế hoạch bằng `San.doan`, gồm đoạn trôi p95 trước mỗi chỗ rẽ và đoạn phanh ở đích. Thiếu biên thì rẽ ở chỗ khác hoặc đi giữa |
| Chỉ thử thước ở chỗ đích của làn, không thử chỗ thân đang đứng (soi1 #5) | Lịch nguy tính cho MỌI nút trên đường, từ chỗ thân thật |
| Trượt làn khi ô trước bị chặn; bom mới hiện trước mặt lúc ở mép 17 px, chồng tới 331,66 (soi2 #4) | Cạnh trên mạng chỉ có khi hai làn trống. Bom mới hiện thì tính lại ngay nhịp đó, có đoạn trượt của phím cũ (`diem_truot`). Thêm ca bàn tay 331,66 |
| Đứng lắc dọc mà ô trên bị chặn → ép vật cản lúc lệch 17 px (soi1 #6) | Chỉ đứng trên đường dọc khi khối 2 × 2 phía lắc trống. Không thì lắc giữa ô như cũ (`huong_dung`) |
| Hai cột / hai hàng kề cùng có tia (pro_nen_tang A1) | Lịch nguy của tư thế cộng diện tích mọi ô → nút đó nguy, bot không đi |
| Cột mình sắp nổ khi ở mép 17 px (285 ≥ 256, phán quyết soi1) | Đổi sang mép kia của cùng ranh (6 px). Không đủ giờ thì về giữa / rời như cũ |
| Hàng dưới có lịch tia ở xa vẫn bị bỏ đường (lô 20 #4) | Xét theo giờ thân ở trên đoạn đó. Đứng CHỜ thì vẫn đòi chỗ "sạch" như `San` (lệch ≤ 8 px khi hàng dưới còn lịch), để cửa không bác |
| Hướng cuối sau khi trả về cách cũ không qua thước (soi2 #3) | Hướng cuối mỗi nhịp, của kế hoạch hay dự phòng, đều qua `duyet_di` + kiểm đoạn kế hoạch |
| Nhịp nhẹ dùng cờ cũ (soi1 #9) | Xoá cờ `tren_duong` / kế hoạch đầu mỗi nhịp; nhịp nhẹ chỉ dùng kế hoạch khi lưới, bom, lịch không đổi |
| Tốc vừa đổi, nhịp dài (soi1 #7; A6) | Không vào tư thế mới trong 0,3 s / nhịp > 30 ms; đường ngang không dùng |
| Tia cắt ngang đường đang đi (CHOT 4) | Như đi giữa ô: giờ tới / giờ rời theo lịch, được đi QUA ô sẽ nổ khi chưa tới giờ (CHOT 5) |
| Space kích kíp ra bom thường (lô 20 #1) | Không thuộc phần đi; Codex đang sửa riêng |

## 6. Cách đo (luật CHOT mục 3: số nền trước, đo từng dòng)
Số nền: lô 19 (bản gốc e6ca429) và lô 20 (7423c3f), mỗi lô 3 trận, 4 máy Cực khó, Thuyền Chiến 15 [ĐO `cham/do_buoc2.py`, chạy lại 22/12].
| Dòng | Thước | Lô 19 | Lô 20 | Hướng |
|---|---|---|---|---|
| 1. Đi theo đường / có đường | do_buoc2 dòng 1 | 5,9 % | 12,4 % | gói 1 ≥ 35 %; gói 3 ≥ 60 % |
|   đi dọc · đi ngang · đứng yên | dòng 1 con | 0,6 · 10,9 · 8,0 % | 10,8 · 13,6 · 14,7 % | tăng cả ba |
|   pha farm · pha đánh | dòng 1 con | 3,9 · 6,5 % | 12,3 · 12,4 % | farm tăng mà không chậm (mục 4) |
| 2. Chạy dọc ≥ 1 ô · chạy ngang ≥ 1 ô | dòng 2 | 0 · 44 quãng | 31 · 50 quãng | tăng; trôi lớn nhất ≤ 6 px |
| 6. Tia sượt không dính: trên đường / giữa ô | dòng 6 | 11 / 145 | 26 / 118 | chỉ xem, không chấm |
| 7. Dính / hết đường | dòng 7 + bang_diem | 0 / 3 | 0 / 1 | dính 0; hết đường ≤ nền |
| 8. Giây sân còn ≤ 14 thùng | dòng 8 | 37, 42, 41 | 34, 40, 31 | trung bình ≤ 40,5 s |
| 3, 5. Bom trên đường; quả cuối hiện khi gốc ≤ 0,35 s, giữa | dòng 3, 5 | 5 %; 52 %, 0,336 s | 8 %; 58 %, 0,332 s | không xấu đi |
| Giây không đi đường, chia theo lý do | MỚI `cham/do_duong_ly_do.py` (Claude chính viết) | – | 356 s (bảng Codex) | "không lý do" ≤ 5 % |
| Nhịp tính não p50 / p99 | ghi.py / phát lại | ~3,9 / 8,7 ms [ĐO soi1 #17] | – | ≤ +1 / +2 ms |
| Số lần đổi phím mỗi phút | MỚI, gộp vào thước trên | đo ở gói 0 | đo ở gói 0 | không tăng quá 15 % |
Kèm bảng từng món trước / sau (Đinh, Phi tiêu, Bóng điều khiển: dùng, trúng, gặp khiên, hụt) bằng `bang_diem`, như mọi lô.
**Vì sao 60 % rồi mới tới "gần như cả trận"** [SUY, từ bảng giây theo lý do của Codex lô 20]:
- Gói 1 gỡ: lịch nổ 36 s, đi vòng 30,6 s, đã chọn chưa vào 18,2 s, đang chạy 8,9 s, một phần hết làn và bỏ theo việc. Khoảng 120–150 / 356 s → ~35–45 %.
- Gói 3 gỡ phần lớn 103 + 26 s của vòng nối → ~55–65 %.
- Còn ~47 s "không qua bộ chọn" (món, thả lệch, Đinh lướt) thuộc gói gộp bước 2 + 3. Xong gói đó mới đòi ≥ 80 % = "gần như cả trận".
- Đánh máy có thể không thấy lợi; gói được GIỮ khi đi đường tăng rõ và không hại: dính, hết đường, farm, nối sát (CHOT 4, 21/12 ~22:50).

## 7. Chia gói (mỗi gói một lô 3 trận riêng, thứ tự từ trên xuống)
0. **Đo, không đổi não** (Claude chính).
   Thước lý do. Trôi vuông góc theo |lệch − đích| (p95, không phải lớn − nhỏ). Nhặt ở lệch 15–21 px từ lô 20. Đếm đổi phím. Số này chốt biên sai số vuông góc cho gói 1.
1. **Mạng + lớp 2 cho đi thường và đứng chờ**: cho, mua ngoài vòng, nhặt, farm (λ = 0), rình, áp sát; đường ngang theo giờ; đổi mép; vào đường giữa quãng khi đáng.
   Thay `_huong_nc`. Lúc nguy hoặc dư giờ < 0,3 s thì vẫn đi cách cũ. Rủi ro VỪA: đảo phím, farm chậm.
2. **Né / rút / thoát trên mạng**: lúc đứng chỗ không sạch, `_rut_chac`, thoát dọc. Chỉ chọn mạng khi tới chỗ an toàn KHÔNG chậm hơn (câu hỏi 4).
   **Rủi ro CAO NHẤT (dính).** Phải qua bàn cảnh 187 cảnh dính 0 trước khi đánh.
3. **Vòng nối**: đi mạng tới sát ô nối rồi về tư thế cũ (câu hỏi 1). Rủi ro CAO về nối sát (soi1 #15: đổi quỹ đạo làm quả hiện trước 293 → 410 ms).
Sau 3: gộp bước 2 + 3 (bấm từ đường).

## 8. Câu hỏi cho người dùng (cách chơi; đáp án đề xuất ghi trước)
1. Lúc đang có vòng nối, trong giai đoạn "chỉ move" này:
   (A) đi đường nâng cao tới khi còn ~0,4 s trước giờ phải ở ô nối, rồi về đúng cách cũ;
   (B) giữ cách cũ suốt vòng (nối an toàn, nhưng mất ~1/3 thời gian đi đường);
   (C) đi đường cả lúc bấm quả nối (đụng nối bom, đáng lẽ để gói gộp).
2. Ngoài pha farm, chịu đi chậm hơn bao nhiêu để cả quãng nằm trên đường?
   (A) tới ~10 % thời gian chuyến đi, tối đa 0,06 s một chuyến;
   (B) không chậm chút nào, chỉ đi khi dài bằng nhau;
   (C) tới ~25 %.
3. Hai lối dài bằng nhau: một lối nhiều đường nâng cao, một lối ra chỗ vắng hơn (xa máy, nhiều lối thoát; CHOT 5). Chọn:
   (A) chỗ vắng trước, cùng độ vắng thì lấy lối nhiều đường;
   (B) đường nâng cao trước;
   (C) tuỳ: đang farm thì chỗ vắng, đang đánh thì đường.
4. Đang ở chỗ sắp nổ, phải chạy ra:
   (A) chỉ đi đường nâng cao khi tới chỗ an toàn không chậm hơn đi giữa ô;
   (B) lúc nguy luôn đi giữa ô như cũ;
   (C) ưu tiên đường nâng cao, chịu chậm tới ~0,03 s nếu vẫn còn dư giờ.

## 9. Phần kỹ thuật (cho người code)
**Đặt code**
- MỚI `nao_pro/mang_duong.py`:
  - `lich_tu_the(san, i, tu_the)`: lịch nguy của một nút, tính lười, nhớ trong nhịp. Dùng `nua_o.chong` + `san.khoang`, cùng biên `San`.
  - `tim_mang(san, x, y, dich, han, lam)`: Dijkstra theo (ô, tư thế, khe giờ), cùng cách khe giờ của `San.tim` [MÃ nao/duong.py:154–204]. Trả `KeHoach`: đường gấp khúc px + giờ, tư thế từng đoạn, giờ tới, giây ngoài mạng.
  - `kiem_ke_hoach(san, kh, x, y, giu)`: `San.doan` trên đoạn kế, có đoạn trôi p95 + `di_dung.diem_truot` của phím cũ.
  - `lai(kh, x, y, v, giu)`: rẽ sớm theo trôi giữa 2,7 px, sửa lệch bằng nhịp một khung, luôn ≥ 1 phím. Dùng lại `NaoPro._dnc_can`.
- `nao_pro/nao_pro.py`: `_huong0` gọi `_huong_mang` thay `_huong_nc` khi bật `nua_o.mang_duong`. `_huong_mang` giữ kế hoạch qua các nhịp.
  Tính lại khi lưới / bom / lịch / đích đổi hoặc thân lệch khỏi kế hoạch > 4 px. Có trễ đổi kế hoạch: đường mới phải tốt hơn ≥ 1 khung mới đổi, chống đảo phím.
  Ghi `pro_mang_vao` / `pro_mang_roi` (lý do) / `pro_mang_cham`, cùng kiểu `_dnc_ghi`. Gói 2: `_rut_chac`, nhánh thoát. Gói 3: chỗ `co_vong`.
- `nao_pro/cua_pro.py`: KHÔNG đổi luật cửa. `tren_duong` như cũ. `duong_nc.py` giữ cho công tắc cũ; dùng lại `_moc`, `_o_quet`.
- **KHÔNG đụng `nao/`, `mon/`.** Chỉ gọi đọc: `San.doan`, `San.cham`, `khoang`, `sach_tu`, `di`, `bong`; `di_dung.truot` / `diem_truot`.
  Một chỗ có thể cần người dùng quyết: `San.o_trung` coi lệch xuống > 9 px là "đứng ở hàng dưới" [MÃ nao/duong.py:95–102]. Thiết kế này KHÔNG sửa mà né: đứng chờ thì giữ lệch ≤ 8 px khi hàng dưới còn lịch.
- Công tắc + số (`thong_so_pro.json` → `nua_o`): `mang_duong` (tắt = y hệt bản trước), `lam_farm` 0, `lam` 0,10, `tre_toi_da` 0,06 s,
  `dx` 17, `doi_mep` 6, `dy_ranh` 8,5, `dy_thap` 12, `e_vuong` (lấy từ gói 0), `t_ve_noi` 0,4 s.
**Chi phí mỗi nhịp** (nền p50 / p99 ≈ 3,9 / 8,7 ms [ĐO soi1 #17]; 3,0–3,5 / 6,8–7,7 ms [ĐO bàn giao mục 5])
- Lớp 1 (`San.tim2`) không đổi. Lớp 2 chỉ mở nút có giờ tới ≤ giờ tới đích cũ + `tre_toi_da`, cỡ 300–600 nút [SUY]. Lịch tư thế tính lười.
- Kế hoạch dùng lại nhiều nhịp. Đích: ≤ +1 ms p50, ≤ +2 ms p99. Nhịp nào lớp 2 quá 2 ms (đồng hồ `perf_counter`) thì nhịp đó đi cách cũ, ghi `pro_mang_cham`.
**Kiểm offline** (không chạy trên cây đang có Codex sửa)
- `kiem_pro --ban-tay` đạt hết, cộng ca mới:
  - hàng dưới nổ sau 2 s: đi đường ngang rồi rời kịp;
  - cột mình sắp nổ: đổi mép;
  - ô trên bị chặn: không lắc trên đường dọc;
  - bom mới hiện trước mặt ở mép 17 px: ca 331,66;
  - farm không trễ > 8 ms; vòng nối giữ nguyên giờ bấm;
  - tắt công tắc: y hệt.
- Tắt ≡ bản trước: mã băm quyết định bằng `dem_chen --dong-ho` (scratchpad `agent_buoc2`).
- Bàn cảnh `kiem_nhanh` (Claude chính chạy; nền 187 cảnh dính 0, hết đường 0).
- Phát lại lô 20 bằng `vong_pro --xem`: tỉ lệ nhịp kế hoạch nằm trên mạng, số lần cửa bác kế hoạch, nhịp tính. Trận giả `thu_tran` (chưa thẩm định).
**Rủi ro kỹ thuật**
- Kế hoạch và cửa "cãi nhau" (cửa bác → dự phòng → nhịp sau lại kế hoạch): đếm đổi phím.
- Giờ tới lớp 2 lệch với `San` làm vòng nối trễ: gói 3 riêng.
- Phát lại và trận giả không có trễ phím thật, va chạm thật: chỗ dễ sai nhất là lúc vào mép / đổi mép.
