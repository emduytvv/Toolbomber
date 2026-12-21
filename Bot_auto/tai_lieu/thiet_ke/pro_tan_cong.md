# Tư duy TẤN CÔNG cho não chuyên nghiệp (HLM36) · bản đề xuất 20/12/2026

> **Người dùng đã trả lời các câu hỏi cuối file (20/12/2026 ~08:10): xem [thao_luan_slide_20261220.md](thao_luan_slide_20261220.md) mục 5. Chỗ nào file này khác mục đó thì THEO MỤC ĐÓ** (ví dụ: 2 bot đấu bình thường, không làm chậm; không để dành Đinh, đan xen bom và món; giẫm bẫy không được chạm ngay; hộp Bóng điều khiển hiện là địch đã biết; không nhặt thú; rank không có khiên tự động).

**Trạng thái: ĐỀ XUẤT, CHỜ NGƯỜI DÙNG DUYỆT. Chưa có dòng code nào.** Viết từ [thao_luan_slide_20261220.md](thao_luan_slide_20261220.md) (7 nguyên tắc + câu trả lời của người dùng), [TONG_HOP_38.md](../phan_tich/video/TONG_HOP_38.md), [SO_DO.md](../../do_dac/SO_DO.md), [hlm36.md](../ban_giao/hlm36.md), review lô 5.

Phần nền (nửa ô, Lò xo, khiên của mình, bẫy chuột, đọc người, cách dựng 2 bot đấu nhau, cách ĐẾM đồ của địch) ở `pro_nen_tang.md`; file này chỉ nhắc khi tấn công cần dùng.

Luật đã chốt giữ nguyên (CHOT.md mục 4, 8, 11): nối cực sát là số 1 · chỉ lao chạm khi địch hết hẳn đồ cứu · địch vừa thoát thì giãn · đổi mạng chỉ khi có khiên · Bóng điều khiển đặt là nổ nhanh · Đinh không ăn dame vào mình · Đinh đã đặt thì phải có bom lên nổ.

Bổ sung của người dùng 20/12 (mắt người không kịp phản ứng với đòn nổ tức thì; phải đoán hướng địch chạy; phải tính địch còn bao nhiêu đồ, còn Kim không; 0,15 s chỉ là số tạm, sẽ cập nhật từ trận đánh người thật) nằm ở mục C1, C2, C3, C7.

Nhãn: **[BẰNG CHỨNG]** có trận / số đo · **[SUY LUẬN]** ý của Claude, chưa có số. Mọi ngưỡng ghi "tạm" là điểm xuất phát, chỉnh theo trận.

---

## 1. Tóm tắt một trang (người dùng đọc phần này)

1. **Một phép tính duy nhất thay cho mọi chiêu: "địch còn chạy đi đâu được?"** Mỗi nhịp bot tính từ chỗ địch đứng: với tốc của họ, bom nào nổ lúc nào, tường và thùng ở đâu, thì họ còn những ô nào để sống. Mọi quả bom mình thả chỉ nhằm một việc: làm số ô đó co lại. Co về 0 là nhốt. Vượt trụ, đánh đáy, cắt dọc rồi ngang, lùa về gốc cũ, mượn bom địch… đều chỉ là kết quả của phép tính này trên một map cụ thể. Map nào cũng chạy được.
2. **Bot biết "còn thiếu mấy quả nữa thì địch hết đường".** Thiếu 1 quả mà mình tới kịp chỗ thả: đánh ngay. Thiếu 2–3: kéo 2–3 quả. Thiếu nhiều hơn: chưa phải lúc, chỉ thả gốc để lần sau thiếu ít hơn.
3. **Nhiều gốc lệch giờ, rồi cho NỔ CÙNG LÚC bằng quả nối cuối.** Địch né gốc sắp nổ bằng cách đứng sang vùng của gốc còn non (họ nghĩ còn 1–2 giây). Một quả "cầu" thả lúc gốc già còn 0,3 giây nối hai cụm lại: cả hai nổ một lượt, chỗ họ vừa trốn cũng nổ. Đây là dạng chung của "kéo sát 2–3 quả" và là chỗ thuật toán hơn hẳn người, vì người không nhớ nổi giờ từng quả.
4. **Đinh, Phi tiêu, Bóng điều khiển chỉ bấm khi tính ra trúng.** Phép tính: món này từ lúc bấm tới lúc tia chạm chỗ địch mất bao lâu; trong lúc đó địch (đoán hướng họ chạy, phản xạ tạm lấy 0,15 giây) có kịp đưa thân ra khỏi tia không. Không kịp thì bấm. Số 0,15 là số chỉnh được, bot tự đo lại từ các trận đánh người thật.
5. **Ô đứng quyết định trúng hay hụt, không phải khoảng cách.** Né tia NGANG bằng cách nhích xuống chỉ cần 6 px, né tia DỌC cần 15 px, đi lên cần 29 px. Vì vậy địch đứng ở chỗ không nhích xuống được (hàng sát mép dưới, ngay trên tường / thùng / bom) hoặc trong ngõ hẹp là mục tiêu của món kích nổ. Đây là lý do thật của chiêu "đánh đáy", đúng cho mọi map.
6. **Đếm đồ cứu của địch để biết đòn này là để BÀO hay để GIẾT.** Còn khiên tự động / Kim: bào bằng bom thường (rẻ), giữ Đinh. Hết Kim: dồn Đinh + kéo 2–3 quả + bồi, được bật khiên lao chạm.
7. **Đánh vào các "cửa sổ" tính được bằng đồng hồ:** địch vừa bật khiên → thả gốc ngay cạnh, nó nổ đúng lúc khiên hết (bom 2,975 s, khiên 2,97 s); địch rơi thú đứng yên → quả thứ hai đã chờ sẵn; địch bấm Lò xo → biết trước ô đáp; địch đang kéo bom → cho bom của chính họ nổ sớm.
8. **Mỗi đòn phải lấy được một thứ** (một khiên, một Kim, một Lò xo, con thú, hoặc mạng). Đòn không lấy được gì thì không thả. Thước đo không phải số bom mà là số thứ lấy được mỗi phút.

---

## 2. Từng nguyên tắc

Mỗi mục ghi đủ 6 phần: **Nói gì · Vì sao · Tính · Phải đo · Kiểm · Rủi ro.**

### Số dùng chung trong cả file

| Việc | Số | Nguồn |
|---|---|---|
| Tốc | 33,3 px/s × Tốc. Tốc 10: 334 px/s, 1 ô (40 px) mất 0,12 s. Tốc 8: 265 px/s, 0,15 s / ô | SO_DO 1 |
| Thân dính tia của một ô khi | lệch ngang \|dx\| < 15 px VÀ lệch dọc −29 < dy < +6 px so với tâm ô đó (dy < 0 là đứng trên) | SO_DO 7 |
| Quãng né ngắn nhất `e` | tia NGANG: xuống 6–7 px (ô dưới phải trống), lên 29 px. Tia DỌC: sang ngang 15 px (ô bên phải trống). Ngõ 1 ô: đi hết chiều dài tia | suy từ hộp trúng |
| Bom | nổ 2,975 s sau khi hiện; hiện sau khi bấm 0,07–0,09 s; hai lệnh thả cách ≥ 0,12 s; quả hiện < 0,15 s trước nổ thì KHÔNG nổ cùng (0 / 4) | SO_DO 5, 6; lô 3 |
| Tia | lan 0,033 s mỗi ô; cháy 0,76 s; bom và đồ không chặn tia, tường / thùng chặn | SO_DO 6 |
| Trễ từ bấm tới nổ | Đinh (Space trên Đinh) 0,06–0,07 (chậm nhất 0,12) · Bóng điều khiển: Space → nổ 0,145 (0,08–0,19), cả đòn đặt + kích 0,25–0,44 · Phi tiêu 0,20 (2–3 ô) / 0,29 (4) / 0,33 (5) / 0,36–0,45 (6–7) | SO_DO H, I |
| Khiên | Khiên 2,97 s · Khiên đội 4,97 s (đo 4,87) · khiên tự động 2,97 s · bất tử sau thoát nhốt ~0,96 s | SO_DO, thong_so_mon |
| Lò xo | bắt đầu 0,06 s, bay 0,33 s qua đúng 1 ô vật cản, đang bay không dính, ô đáp còn tia thì dính ngay | SO_DO H |

**Luật hai biên (dùng ở mọi mục):** số nào chưa chắc thì tính AN TOÀN CỦA MÌNH bằng biên xấu cho mình (nổ sớm nhất, tầm dài nhất), tính TRÚNG ĐỊCH bằng biên xấu cho đòn (nổ muộn nhất, tầm ngắn nhất, địch phản xạ nhanh nhất). Cả hai cùng đạt mới bấm.

---

## A. Dồn địch hết đường: một thuật toán chung

### A1. Bản đồ thoát của địch
- **Nói gì.** Mỗi nhịp tính cho ĐỊCH đúng cái mình vẫn tính cho mình khi né: từ chỗ họ đứng, theo từng lát thời gian, họ tới được ô nào mà chưa dính tia; cuối cùng còn bao nhiêu **chỗ trú** (ô đứng được tới khi mọi tia đã biết tan hết). Kèm **giây dư** (đường thoát tốt nhất của họ thừa bao nhiêu giây; âm là không kịp) và **số cửa** (số lối độc lập dẫn tới chỗ trú).
- **Vì sao.** [BẰNG CHỨNG] 401 quả nối cuối của HLM36: "quả có phủ ô địch không" không dự báo được dính (24 % so với 22 %); cái dự báo được là giây dư (< 0: dính 60–100 %; 0–0,1 s: 45 %; > 0,1 s: 18 %). Nhưng giây dư hiện chỉ tính trong MỘT cụm bom (`mon/vong.giay_du`), coi các cụm khác là ô cấm tĩnh. 13 / 122 quả cuối hụt vì "ô địch đứng vốn trong vùng bom khác", 25 vì "không có địch trong 2 bước": bot chọn quả theo gốc, không theo địch. Ý 7 của bản tư duy v1 ("tính cho địch y như cho mình") chưa được làm đầy đủ.
- **Tính.**
  1. *Đầu vào (đọc bộ nhớ):* lưới tường / thùng; mọi quả bom (ô, giờ hiện, tầm, chủ, có phải Bóng điều khiển); tia đang cháy (ô, giờ tan); địch: x2, y2, Tốc, hướng, đang khiên / bất tử tới giờ nào, cưỡi thú, đá được bóng (+0xa4), lời nguyền; sổ đồ cứu của địch (từ `pro_nen_tang.md`).
  2. *Lịch nổ toàn bàn:* giờ nổ từng quả có tính nổ lây (lặp tới khi ổn định, bom của ai cũng vậy), giờ tia tới từng ô (0,033 s / ô), tan sau 0,76 s; thùng vỡ thì ô đó mở ra sau khi tia tan.
  3. *Bản thô (mỗi nhịp, rẻ):* chia thời gian thành lát dài bằng giờ địch đi 1 ô (tốc 10: 0,12 s) tới khi tia cuối cùng tan (tối đa ~3,9 s). Tập ô địch có thể đang đứng `S` lan từng lát: `S` mới = (`S` cũ + 4 ô kề) bỏ ô bị chặn lúc đó (tường, thùng, bom chưa nổ) bỏ ô đang có tia trong lát đó. Trong quãng phản xạ đầu thì `S` đi theo dự đoán hướng (mục C2), sau đó mới lan tự do. Làm bằng mặt nạ bit 195 ô như `mon/vong.py` đang dùng: mỗi lát vài phép dịch bit.
  4. *Kết quả:* chỗ trú = `S` ở lát cuối; `S` rỗng ở lát nào thì đó là giờ bị nhốt; số cửa = số ô mà bỏ riêng ô đó đi thì chỗ trú giảm (thử từng ô trên vành vùng nguy).
  5. *Bản tinh (chỉ cho 1–3 phương án đã lọc):* tính lại theo px thật của thân: lệch tâm lúc đầu, hướng né ngắn nhất của từng ô (xuống 6, ngang 15, lên 29), tia tới từng ô theo khoảng cách tới quả nổ. Như `giay_du_than` đang có, nhưng chạy trên lịch nổ toàn bàn.
  6. *Ba bản song song:* "tay không" (không dùng đồ) · "có Lò xo" (thêm bước nhảy qua 1 ô chặn, đang bay 0,33 s không dính) · "có khiên" (bỏ qua tia tới khi khiên hết). Tay không rỗng mà có đồ thì không rỗng = đòn **ép đồ**; cả ba rỗng = đòn **trúng thật**.
- **Phải đo.** (Đ1) vị trí địch mình đọc được chậm bao nhiêu so với thật; (Đ2) hộp trúng của người khác có đúng như của mình không, tia chấm trên máy ai; (Đ9) bom vừa hiện có chặn ngay người đang vắt nửa thân vào ô đó không; (Đ14) thời gian tính, p99 phải ≤ 6 ms như hiện nay.
- **Kiểm.** Bước đầu chỉ làm THƯỚC ĐO, không đổi hành vi. Phát lại 41 trận HLM36 đã ghi: lúc mỗi quả nối cuối hiện, ghi giây dư toàn bàn, so với kết quả thật. Đạt: dự báo dính tốt hơn giây dư trong cụm (Brier thấp hơn trên 22 trận giữ lại) và nhóm "giây dư < 0" dính ≥ 60 %.
- **Rủi ro.** Tính nặng: giữ bản thô mỗi nhịp, bản tinh chỉ khi có sự kiện (bom mới, địch qua ranh ô). Sai tầm bom địch làm sai cả bản đồ: dùng luật hai biên.

### A2. "Còn thiếu mấy quả" và chọn quả nào, ô nào, lúc nào
- **Nói gì.** Từ bản đồ thoát, bot thử từng ô mình TỚI KỊP: thả một quả ở đó (nó chặn đường ngay khi hiện, và ra tia lúc cụm của nó nổ) thì chỗ trú của địch còn gì. Số quả ít nhất để chỗ trú về rỗng gọi là **Q**. Q = 1 và tới kịp: đánh. Q = 2–3: kéo dãy. Q lớn: không đánh, chỉ thả gốc làm Q nhỏ đi cho lượt sau.
- **Vì sao.** [BẰNG CHỨNG] 84 / 142 quả nối của lô 2 không phủ máy nào; 18 / 122 quả cuối kéo thẳng theo đuôi địch; pro cũng vậy (15, 14, 24, 29, 36, 38: kéo thẳng mà hụt). Lý do chung: quả đặt ở nơi địch ĐÃ đi qua. Phép thử trên lịch thời gian tự loại các quả đó: quả hiện sau khi địch đã qua thì chỗ trú không giảm.
- **Tính.**
  1. *Ứng viên:* ô trống mình tới được trong ≤ 1,2 s theo đường an toàn của mình (đường của mình được dùng thêm Lò xo và khiên nếu còn), còn suất bóng. Mỗi ô có giờ hiện sớm nhất = giờ tới + 0,08 s.
  2. *Mỗi ứng viên có 2 tác dụng, tính cả hai:* **tường** (ô đó thành ô chặn từ lúc hiện) và **tia** (nếu ô nằm trong vùng một cụm sắp nổ thì nó nổ cùng cụm, chữ thập của nó thêm vào; nếu chữ thập của nó chạm quả của cụm khác thì cụm kia nổ theo: mục B2).
  3. Chạy lại bản thô cho từng ứng viên (≤ ~30 ô). Q = 1 nếu có ô làm chỗ trú "tay không" rỗng. Chưa có thì ghép đôi trong 8 ô tốt nhất (Q = 2), rồi bộ ba theo dãy liền đường chạy (Q = 3).
  4. *Điểm một phương án* = P dính (từ giây dư bản tinh, bảng đo) × giá trị trúng (theo sổ đồ, mục C7) + P ép đồ × giá món bị ép + 0,3 × mức Q giảm ở mốc 1 giây sau − giá món mình tốn − phạt rủi ro của mình (cửa an toàn hiện có vẫn duyệt từng Space).
  5. *Đón đầu, không đuổi đuôi:* tự có trong bước 3. Thêm một luật mềm: ứng viên nằm trên vệt địch vừa đi (≤ 0,4 s trước) bị trừ điểm.
  6. Quả cuối vẫn theo luật cực sát: hiện lúc cụm còn 0,28–0,35 s (có khiên / Lò xo che: 0,16–0,20 s, không dưới 0,15).
- **Phải đo.** Đ9 (tường tức thì); người đá được bóng thì quả mình thả không còn là tường (bóng lăn đi): phải coi là "không chặn" với địch có +0xa4.
- **Kiểm.** Bàn cảnh `nao_pro/do/canh.py` (482 cảnh): số quả nối không phủ ai phải giảm, nhốt mỗi quả nối tăng, dính của mình không tăng. Rồi 2 trận 4 máy Cực khó: nhốt đúng máy mỗi phút tăng so với `be1344bc`, dính 0. Rồi A / B bằng 2 bot: bản mới đấu bản đóng băng 10 trận, đổi bên; đạt khi **hiệu số nhốt** (số lần nhốt địch trừ số lần mình bị nhốt) mỗi trận dương và mình dính không tăng.
- **Rủi ro.** Thả tường quanh địch cũng là thả tường quanh mình: mọi quả vẫn qua phép thử "địch thả ngay một quả thì mình còn sống không" đang có. Quả chỉ để chặn mà không nổ kịp là quả lộ: giới hạn 1 quả kiểu đó mỗi lượt.

### A3. Ô khó thoát: cùng một tia, đứng chỗ khác nhau thì khác hẳn
- **Nói gì.** Mỗi ô có sẵn một con số: địch đứng đó thì né tia ngang mất mấy px, né tia dọc mất mấy px. Ô ngay trên tường / thùng / bom / mép dưới bàn: không nhích xuống được, né tia ngang phải đi lên 29 px hoặc chạy dọc hàng. Ô trong ngõ 1 ô: né tia dọc phải chạy hết ngõ. Bot ưu tiên ra đòn khi địch đang ở ô khó thoát, và chọn hướng tia theo ô.
- **Vì sao.** [BẰNG CHỨNG] hộp trúng không đối xứng (SO_DO 7: trên −29, dưới +6). Ở tốc 10 với phản xạ 0,15 s, địch né xong sau: tia ngang có lối xuống 0,17 s · tia dọc 0,195 s · tia ngang chỉ còn lối lên 0,24 s · ngõ dài 2 ô ≥ 0,39 s. Các pha pro ăn bằng món đều rơi vào nhóm sau: đáy và dưới trụ (13@36, 21@22,07, 22@50,4), khe thùng (36@44,6; 28@50 chưa chắc), sát mạn (22@56,4, 33@58). [SUY LUẬN] "đánh đáy", "Đinh ngoài trụ", "chặn khe" là một điều: địch đang ở ô có `e` lớn.
- **Tính.** Với từng ô trống, từ lưới + bom đang nằm: `e_ngang` = 6 nếu ô dưới trống, không thì 29 nếu ô trên trống, không thì quãng tới đầu tia theo hàng; `e_doc` = 15 nếu có ô bên trống, không thì quãng tới đầu tia theo cột. Ô bị cả tia ngang lẫn dọc: phải ra khỏi cả hai. Giờ né = phản xạ + `e` / tốc. Bản tinh của A1 đã tính đúng điều này; bảng `e` chỉ để LỌC NHANH và để chọn chỗ thả gốc (gốc nằm cùng hàng với các ô `e_ngang` lớn mà địch hay qua).
- **Phải đo.** Đ2. Địch có nhích xuống 6 px được khi ô dưới là bom vừa hiện không.
- **Kiểm.** Phát lại mọi đòn Đinh / tiêu / Bóng điều khiển đã ghi (BLUEE 106 Đinh, 118 Bóng điều khiển; HLM36 59 tiêu): chia theo `e` của ô địch lúc nổ. Đạt nếu nhóm `e` lớn dính rõ hơn nhóm `e` nhỏ.
- **Rủi ro.** Không có. Chỉ là cách lọc.

### A4. Thả gốc theo thế vây, không theo "địch hay đứng đâu"
- **Nói gì.** Gốc tốt là gốc mà 2,5 giây sau làm Q nhỏ: nó cắt bàn thành phần hẹp và phần rộng, địch ở phần hẹp, mình ở phần rộng. Gốc non đặt đúng chỗ địch sẽ trốn gốc già. Không cần đuổi: mình đặt ở chỗ họ BUỘC phải qua.
- **Vì sao.** [BẰNG CHỨNG] cách chấm gốc cũ đáng 0,23, bằng chọn bừa (0,24); bản `goc.py` 0,35–0,37; biết trước tương lai 0,93: còn rất nhiều chỗ để hơn. `goc.py` đoán địch bằng bước đi ngẫu nhiên của máy, không dùng được với người. Pro: "cụm trước để lùa, cụm sau để bắt" (video 1 giây 105; 34@33–34; 41@43,8).
- **Tính.** Với ô gốc ứng viên `g` (mình tới được ≤ 1 s): (1) dựng lịch nổ có `g`; (2) lấy chỗ trú của địch đối với các gốc GIÀ hơn `g` (nơi họ sẽ đứng chờ); (3) điểm = phần chỗ trú đó nằm trong vùng của `g` (gốc non phủ chỗ trốn) + số cửa của địch bị `g` chặn + 1 nếu tồn tại ô cầu nối `g` với gốc già (mục B2) mà mình có đường tới và đường ra − phạt nếu `g` nằm trong vùng quả nổ trước nó dưới 1,0 s (nổ lây sớm, đã đo: 47 / 58 gốc nổ sớm là vì vậy). Giữ giãn giờ 0,8–1,2 s giữa các gốc như đang có.
- **Phải đo.** Không có số mới; cần mô hình địch cho người (C2).
- **Kiểm.** Bàn chấm `nao_pro/do/goc_*.py`: giá trị một gốc trên 22 trận giữ lại phải hơn 0,283 hiện có. Rồi trận thật: tỉ lệ gốc múa được nối ≥ 42 % (mức lô 4), dính 0.
- **Rủi ro.** Đổi cách chấm gốc từng làm tỉ lệ nối lùi (lô 5): đưa vào bằng công tắc, so cùng thước `dat_lo.py`.

### A5. Các chiêu trong video là trường hợp riêng

| Chiêu trong slide | Trong thuật toán này là |
|---|---|
| Trên trụ đánh đáy (13@36), Đinh ngoài trụ, ĐK chặn khe | địch ở ô `e` lớn, số cửa ≤ 2; Q = 1–2 (A2, A3) |
| Cắt dọc rồi ngang (34@34, 41@43,8) | hai cụm lệch giờ: cụm 1 làm chỗ trú dồn về một hàng, cụm 2 phủ hàng đó (A4); nối cầu thì thành nổ cùng lúc (B2) |
| Lùa về gốc cũ (34@99,7, 37@70,53) | dãy bom chưa nổ là TƯỜNG; lối còn lại dẫn vào vùng gốc già (A2 tác dụng tường) |
| Mượn đầu địch (02@58,5, 23@35,5) | bom địch nằm trong cùng lịch nổ, cùng là tường và là tia (B4) |
| Bắt ô vừa sạch (15@141) | quả cuối phủ đúng chỗ trú còn lại (A2) |
| Vượt trụ bỏ đuôi, nhảy sang mặt trống (03@79, 05@69, 26@37,8) | đường của MÌNH có thêm bước Lò xo, nên mình tới được ô thả mà địch tưởng mình không tới kịp (A2 bước 1) |
| Nối xuyên bàn (15@138–141) | quả cầu nối hai cụm xa nhau (B2) |
| Bắn xa bắt gần (40@23,5, 43@30,4) | tiêu vào quả GẦN MÌNH, dây chuyền mang tia tới chỗ địch (C4) |

### A6. Khác gì HLM36 đang làm

| | HLM36 hiện nay (`be1344bc`) | Đề xuất |
|---|---|---|
| Bắt đầu từ | gốc đã thả → tìm dãy nối 1–2 ô liền cạnh | địch → ô nào làm họ hết chỗ trú |
| Phạm vi | một cụm; cụm khác là ô cấm tĩnh | cả bàn theo thời gian: mọi cụm, tia đang cháy, bom địch |
| Địch đi thế nào | bước ngẫu nhiên đo từ máy (`phan_bo`) | đoán hướng theo ý định, rồi né TỐT NHẤT sau phản xạ (C2) |
| Bom là | nguồn tia | nguồn tia VÀ tường ngay lúc hiện |
| Nổ lây sang cụm khác | tránh (gốc bị kéo nổ sớm là 0 điểm; cấu hình lô 6 mới bắt đầu chấm lại bằng `mua.lay_*`) | vũ khí chính khi có tính trước (B2) |
| Đồ của địch | chỉ đếm 3 kim của máy | ba bản đồ: tay không / Lò xo / khiên; sổ đồ quyết bào hay giết |
| Nhìn xa | 1 vòng | Q: thiếu mấy quả, 2 bước |

Phần THI HÀNH (đứng chờ ô sạch, bấm quả cuối đúng 0,28–0,35 s, lối ra, cửa an toàn) giữ nguyên của `mon/vong.py` + `vong_noi.py`. Cái thay là CHỌN MỤC TIÊU.

---

## B. Nối tự do nhiều tầng

### B1. Cây nổ lây: nối ở bất kỳ ô nào trong vùng cụm
- **Nói gì.** Mọi quả bom trên bàn (của ai cũng vậy) nối với nhau thành các **cụm**: quả này nằm trong tia quả kia thì cùng cụm, cả cụm nổ theo quả già nhất. Ô nối hợp lệ là BẤT KỲ ô trống nào nằm trong vùng tia của cụm, không riêng chữ thập của gốc. Quả vừa nối làm vùng rộng ra, nên có thêm ô nối mới: nối vào quả vừa nối, nối giãn sang hướng khác, nối hai đầu khác nhau của cùng cụm.
- **Vì sao.** Người dùng (nguyên tắc 3): "đặt bên trái, sang phải nối 1–2 quả, lên trên nối tiếp vào 1–2 quả vừa đặt". [BẰNG CHỨNG] `vong.tim` đã cho nối ở mọi ô trong vùng cụm, nhưng dãy nối phải LIỀN nhau 1–3 ô, bắt đầu trong 6 bước quanh mình, tối đa 2 quả; chưa có nối hai chỗ rời nhau.
- **Tính.** Giữ `vong.cum` (cụm + giờ nổ). Thêm: (1) dãy nối được RỜI: ô thứ hai chỉ cần nằm trong vùng (cụm + quả thứ nhất) và mình chạy tới kịp (≥ 0,12 s sau lệnh trước, quãng chạy / tốc); (2) chấm cả cây bằng bản đồ thoát (A1), không chấm từng quả; (3) thứ tự thả: quả xa lối ra của mình trước, quả cuối cạnh lối ra.
- **Phải đo.** (Đ10) ngưỡng "hiện bao lâu trước nổ thì còn nổ cùng": hiện có 0 / 4 dưới 0,15 s; cần 20 mẫu trong dải 0,10–0,25 s vì mọi quả nối và quả cầu dựa vào số này.
- **Kiểm.** Diễn tập tất định + bàn cảnh: số gốc có vòng khả thi tăng, dính 0. Trận thật: gốc múa được nối ≥ 42 %, quả cuối ≤ 0,35 s ở ≥ 60 % số vòng (điều kiện đạt đang ghi ở `thong_so_pro.json` mục `dat`).
- **Rủi ro.** Dãy rời làm mình ở trong vùng nổ lâu hơn: mỗi quả kế phải được cửa duyệt TRƯỚC khi thả quả đầu (bài học lô 5: 23 / 27 dãy đứt vì cửa không cho quả hai).

### B2. Nối cầu: nhiều gốc lệch giờ, nổ cùng một lúc
- **Nói gì.** Giữ 2–3 gốc lệch giờ 0,8–1,2 s như đã chốt. Địch né gốc già (A) bằng cách đứng trong vùng gốc non (B, C) vì họ thấy còn 1–2 giây. Lúc A còn 0,3 s, thả **quả cầu**: một quả nằm trong vùng A mà chữ thập của nó chạm B. Cả A, B và cầu nổ cùng lúc. Hai quả cầu thì kéo cả C. Đây chính là "đặt 2, 3, 4 gốc rồi kéo sát 2–3 quả một lúc".
- **Vì sao.** [BẰNG CHỨNG] quả hiện < 1 s trước tia mới nhốt được người (6 / 47; ≥ 1,5 s: 0 / 29, VIDEO_PRO). Một quả cầu biến cả cụm non (nhiều quả, vùng rộng) thành "bom nổ sớm 1–2 giây", trong khi quả cầu hiện ở chỗ xa địch. Pro gần như không làm có chủ đích (15@138–141 là pha rõ nhất, ăn bọc cuối; 29@14,5; họ bỏ ~45 / 56 cơ hội nối). HLM36 hiện TRÁNH nổ lây (review lô 5 mục 4.3: "loại cả ô nổ lây có lợi", 14 / 28 gốc bị loại vốn nối được). [SUY LUẬN] người khó đọc kịp một quả cầu ở xa: phản xạ với cầu chậm hơn với bom thả ngay cạnh.
- **Tính.**
  1. Với mỗi cặp cụm (già A nổ lúc T_A, non B nổ lúc T_B, T_B − T_A ≥ 0,5 s): ô cầu = ô trống trong vùng A, chữ thập (tầm của mình) chạm một quả của B, không bị tường chắn. Hiện có sẵn mọi thứ để tính bằng mặt nạ bit.
  2. Lịch nổ mới: B nổ lúc T_A (+ 0,033 s / ô lan). **Mức sớm** = T_B − T_A.
  3. Chấm bằng A1 với lịch mới; địch được báo trước = giờ cầu hiện tới T_A (0,28–0,35 s). Phản xạ với cầu: tạm 0,25 s (số riêng, đo ở C3).
  4. Sập vòng (cho nổ cùng lúc) khi P dính ≥ 0,5 hoặc ép được đồ; không thì giữ lệch giờ, chỉ nối thường.
  5. Lúc thả gốc non đã phải biết ô cầu, đường tới, đường ra (A4 cộng điểm cho gốc "có cầu").
  6. Trước khi sập, còn suất thì gieo 1 gốc mới ở phía bên kia để không hở nhịp (E2).
- **Phải đo.** Đ10. Phản xạ của người với quả cầu (chỉ đo được khi đánh người).
- **Kiểm.** Phát lại: đếm trong 41 trận có bao nhiêu lúc tồn tại ô cầu tới kịp (cơ hội bị bỏ). Bàn cảnh: thêm ca "cầu" vào `kiem_canh.py`, mình không dính. 4 máy: nhốt mỗi phút. Hiệu quả thật với người: chỉ biết khi đánh người; với 2 bot thì chỉ kiểm được cơ chế và an toàn.
- **Rủi ro.** Sập hết thì 3 giây sau không có gốc nào già để nối: phải gieo trước (bước 6). Quả cầu làm vùng nổ rộng đột ngột quanh MÌNH: cửa an toàn phải chạy với lịch có cầu trước khi bấm. Không sập khi địch đang khiên / bất tử.

### B3. Kéo 2–3 quả: quả đầu là tường hoặc cầu, quả cuối là dao
- **Nói gì.** Hai lệnh thả cách nhau ≥ 0,12 s nên trong dãy 3 quả, quả đầu hiện lúc cụm còn ~0,55 s, quả hai ~0,43 s, quả cuối 0,28–0,35 s. Địch chạy thoát quả đầu dễ (0,55 s đủ đi 3 ô). Vì vậy chia việc: quả đầu và quả hai để CHẶN CỬA (tường) hoặc KÉO THÊM CỤM (cầu), quả cuối mới là quả phủ chỗ trú còn lại.
- **Vì sao.** [BẰNG CHỨNG] dãy 3 quả đã thử: hai quả đầu hiện lúc gốc còn 0,43–0,56 s, máy thoát hết (máy rời vùng sau trung vị 0,23 s) → đang giới hạn 2 quả. Người dùng vẫn muốn kéo 2–3 quả: làm được nếu quả đầu không cần "bắt" ai.
- **Tính.** Từ lúc quả thứ k hiện tới lúc nổ, địch đi được (giờ còn − phản xạ) × tốc: tốc 10 là 134 / 94 / 53 px cho quả 1 / 2 / 3. Quả đầu chỉ có ích nếu: (a) nó đứng ngay trên một cửa của địch (tường), hoặc (b) nó là cầu sang cụm khác, hoặc (c) vùng nó phủ thêm cách mọi lối ra > 134 px. Không thuộc ba loại thì bỏ, kéo ít quả hơn. Chọn số quả = Q của A2 (1, 2 hoặc 3). Có khiên / Lò xo che lúc nổ thì cả dãy lùi sát hơn 0,12 s (0,40 / 0,28 / 0,16).
- **Phải đo.** Không số mới ngoài Đ9, Đ10.
- **Kiểm.** Bàn cảnh trên 23 ca dãy đứt của lô 5 + trận thật: dãy đủ ≥ 2 quả mà quả cuối ≤ 0,35 s tăng, dính 0.
- **Rủi ro.** Lịch sử dính của HLM36 nằm ở quả thứ 2–3 (lô 3: 3 / 4 lần mất khiên). Giữ luật "xác nhận từng quả rồi mới kéo tiếp" và "được bỏ quả chót".

### B4. Bom của địch cũng là gốc
> **Người dùng BỎ phần Phi tiêu vào bom địch khỏi luật bước 3 (21/12/2026 ~18:10).** Không làm thêm theo mục này.
- **Nói gì.** Lịch nổ không phân biệt chủ. Ba cách dùng: (1) nối quả mình vào cụm của địch (quả mình nổ theo giờ bom họ); (2) cầu từ cụm già của mình sang bom NON của địch: bom họ nổ sớm trong khi họ còn đứng gần nó; (3) dùng dãy bom của họ làm tường.
- **Vì sao.** Người dùng: "có thể nối chính bom của địch luôn". [BẰNG CHỨNG] 23@35,5: địch đang kéo 4 quả, Bóng điều khiển của pro quét cả 4, bọc cuối; 02@58,5; trong 73 lần pro bị dính, 18 lần là đang tự kéo / kích mà thân còn trên tia (nhóm lớn thứ hai): người chơi yếu nhất là LÚC ĐANG ĐẶT BOM. Người vừa thả bom luôn còn đứng trong chữ thập của nó thêm ~0,2–0,5 s.
- **Tính.** Bom địch vào `vong.cum` như bom mình (đã vậy). Tầm: dùng `pw` khi Radar bật; không có thì luật hai biên (tính trúng: tầm ngắn nhất từng thấy của họ; tính an toàn của mình: dài nhất). Cửa sổ "địch đang kéo": địch có ≥ 2 quả hiện trong 0,5 s gần nhất và thân còn trong vùng các quả đó → xét ngay cầu / món kích vào bất kỳ quả nào trong đó (mục D5).
- **Phải đo.** (Đ11) đọc tầm bom của người chơi khác (máy thì đã có). Tiêu trúng bom địch có nổ như bom mình không (Đ4).
- **Kiểm.** 2 bot đấu nhau: đếm số lần quả mình nổ theo cụm địch và số lần bom địch nổ sớm do cầu của mình; mình không dính vì sai tầm.
- **Rủi ro.** Địch chủ động kích bom của họ sớm hơn (28@60). Sai tầm. Không đứng chờ trong vùng bom địch.

### B5. Suất bóng: chia cho gốc và cho nối
- **Nói gì.** Số gốc và số suất để dành tính theo số bóng đang có, không cố định.
- **Tính (tạm).** Bóng ≤ 3: 1 gốc + 1–2 suất nối. 4–5: 2 gốc + 2 suất. ≥ 6: 3 gốc (mỗi gốc 1–2 quả) + 2–3 suất. Khi có gốc còn < 1,2 s và địch trong tầm thì không thả gốc mới làm tụt suất nối dưới Q. Bom nổ là suất về ngay: sau khi sập vòng có lại gần đủ suất trong lúc tia còn cháy 0,76 s (dùng ở E2).
- **Vì sao / Kiểm / Rủi ro.** [BẰNG CHỨNG] lý do đứt vòng `het_gio` 11, không còn suất làm hụt Đinh lướt 1 lần. Kiểm bằng `loai_goc.py`: nhóm "bận / hết suất" không tăng. Rủi ro: để dành nhiều quá thì ít gốc; chỉnh theo trận.

---

## C. Kích nổ tức thì (Đinh, Phi tiêu, Bóng điều khiển): một loại, một phép tính

**Ý nền (người dùng):** mắt người không phản ứng kịp với bom nổ tức thì; đây là chỗ mình ăn điểm. Nhưng chỉ ăn khi trễ của món NGẮN HƠN giờ địch cần để né ở đúng ô họ đang đứng. Phép tính dưới đây trả lời đúng câu đó.

### C1. Phép tính trúng hay hụt
- **Nói gì.** Trước khi bấm, tính: tia sẽ tới từng ô lúc nào; trong lúc chờ, địch đi theo hướng dự đoán hết quãng phản xạ rồi né theo đường tốt nhất; thân họ có kịp ra khỏi mọi ô có tia không. Không kịp ở (gần) mọi nhánh dự đoán thì bấm.
- **Vì sao.** Người dùng chốt mô hình này. [BẰNG CHỨNG] một biến "dư = báo trước − giờ địch cần để ra" giải thích cả Đinh lẫn Bóng điều khiển, cả boss lẫn máy (121 lượt: dư < 0 ăn 33 / 38; > 0,3 s ăn 3 / 35). 6 phi tiêu lô 5 nổ đúng 6 / 6 mà nhốt 0 / 6: 5 lần máy rẽ ra trước khi tia tới (có lần chỉ sớm 87 ms), 1 lần gặp khiên; cách chấm cũ vẫn cho điểm cao.
- **Tính.**
  1. *Giờ nổ:* t_nổ = giờ bấm + trễ món. Tính trúng dùng trễ MUỘN (Đinh 0,12 · Bóng điều khiển kích 0,19 · tiêu: bảng theo số ô + 0,05); tính an toàn của mình dùng trễ SỚM (Đinh 0,04 · kích 0,08 · tiêu: bảng − 0,05).
  2. *Giờ tia tới ô c:* t_nổ + 0,033 × (số ô từ quả gần c nhất trong chuỗi nổ − 1). Cả chuỗi nổ lây nổ cùng nhịp.
  3. *Mốc địch bắt đầu thấy (t_thấy):* Đinh: lúc bom hiện trên Đinh · Phi tiêu: lúc tiêu rời tay · Bóng điều khiển: lúc quả HIỆN (tính chặt; xem câu hỏi 5) · quả nối thường: lúc quả hiện.
  4. *Trong [t_thấy, t_thấy + phản xạ]:* địch đi theo các nhánh dự đoán hướng (C2), mỗi nhánh một xác suất.
  5. *Sau đó:* từ vị trí mỗi nhánh, tìm đường né tốt nhất theo px thân (A1 bản tinh). Dư của nhánh = lớn nhất trên các đường của (giờ tia tới ô − giờ thân rời ô), lấy chỗ hẹp nhất trên đường.
  6. *Nhánh "dính"* khi dư < −0,04 s (biên tạm: gói vị trí địch tới 33 ms một lần + sai số tốc). **P trúng** = tổng xác suất các nhánh dính.
  7. *Bỏ ngay* nếu lúc tia tới địch còn khiên / bất tử / đang bị nhốt sẵn (pro phí 7 tiêu + 4 Bóng điều khiển + nhiều Đinh vào bọc chưa vỡ).
  8. *Ngưỡng bấm (tạm):* đòn GIẾT (địch hết Kim) P ≥ 0,6 · đòn BÀO bằng món P ≥ 0,8 · đòn ép đồ không dùng món kích.
  9. *Đồ tay của địch:* bấm Lò xo / Khiên là phản xạ chậm hơn rẽ (tạm 0,30 s). Món kích có trễ ≤ 0,2 s thì coi như đồ tay KHÔNG cứu được; chỉ khiên tự động, Kim, pet đỡ được.
- **Phải đo.** Đ1, Đ2 (sai 15 px là sai kết quả); Đ4 tốc tiêu đủ mẫu; C3 phản xạ.
- **Kiểm.** Phát lại mọi đòn món đã ghi (BLUEE 85 trận, HLM36 41 trận): P trúng tính lại so với kết quả thật. Đạt: nhóm P ≥ 0,8 dính ≥ 70 %, nhóm P < 0,3 dính ≤ 15 %, và 6 tiêu lô 5 phải ra P thấp. Trận thật 4 máy: số món bấm sẽ GIẢM, tỉ lệ "nổ mà địch dính hoặc mất khiên" phải ≥ 50 %. 2 bot: đủ mẫu cho từng món.
- **Rủi ro.** Chặt quá thì cả trận không bấm món nào: ghi lại mỗi lần "đã xét mà không bấm" kèm P để chỉnh ngưỡng; mỗi lô rà món mang mà dùng = 0.

### C2. Dự đoán hướng địch sẽ chạy
- **Nói gì.** Không coi địch "cứ đi thẳng". Ở mỗi ngã rẽ họ có thể đi thẳng, rẽ, quay đầu, đứng. Bot cho mỗi lựa chọn một xác suất từ 5 thứ đọc được, ra vài nhánh; phép tính trúng chạy trên từng nhánh.
- **Vì sao.** Người dùng yêu cầu (bổ sung 20/12). [BẰNG CHỨNG] 6 tiêu lô 5: máy rẽ ở ô kế (ví dụ 141 → 142 → 157), mô hình "đi thẳng" đoán sai phần lớn. Mục 8 của TONG_HOP_38: người có thói quen lặp trong trận (dọc xuống rồi ngang đáy 3 lần ở 02; men ngoài trụ ở 34, 38; rơi thú rồi hạ lại đúng cột ở 40; vừa né xong quay vào tia ở 9 trận).
- **Tính.** Xác suất mỗi hướng ở ngã rẽ kế = tích của:
  1. **Quán tính:** đi thẳng 1 · rẽ 0,3 · quay đầu 0,2 · đứng lại 0,3 (số tạm, lấy từ số đo máy; người sẽ đo lại). Chưa tới tâm ô thì chưa rẽ được: vị trí trong ô cho biết ngã rẽ sớm nhất.
  2. **Hình bàn:** hướng bị chặn = 0. Ngõ cụt, khe 1 ô: chỉ còn 1–2 hướng. Càng ít hướng càng chắc.
  3. **Bom đang ép về đâu:** dựng "bản đồ nguy THEO MẮT HỌ" (mỗi quả nổ đúng giờ riêng + dây chuyền đang thấy; không có quả mình sắp thả). Hướng dẫn vào ô họ cho là sắp nổ: × 0,05. Hướng dẫn tới chỗ trú gần nhất theo mắt họ: × 3.
  4. **Ý định đang thấy:** trong 0,4 s gần nhất họ đang tiến về đâu: NÉ (về chỗ trú) · LẤY (món trên sàn họ còn thiếu) · ĐÁNH (về phía mình, hoặc về gốc của chính họ khi gốc đó còn < 0,6 s: họ sắp nối) · không rõ. Hướng hợp ý định: × 2.
  5. **Thói quen của chính người đó trong trận:** đếm ở mỗi ngã rẽ họ đã chọn gì (thẳng / trái / phải / quay), khi bị ép họ lùi hay lao qua, có hay quay vào tia vừa nổ không, ô nào họ hay về trú. Trộn với số chung: (số lần đếm + 8 × số chung) / (tổng + 8); sau ~8 lần quan sát thì thói quen riêng nặng bằng số chung.
  Lấy các nhánh có xác suất ≥ 0,1. **Độ đoán được** = xác suất của nhánh lớn nhất; bị ép càng nhiều thì càng cao.
- **Hệ quả cho cách đánh.** Dồn TRƯỚC, kích SAU: bom thường làm địch chỉ còn 1–2 hướng, lúc đó món kích mới gần như chắc. Đây là lý do nối A với C.
- **Phải đo.** Độ đúng của dự đoán: mỗi nhịp ghi phân bố dự đoán cho +0,2 s và +0,35 s, sau đó so ô thật. Với máy: đo ngay trên 41 trận. Với người: chỉ từ trận đánh người.
- **Kiểm.** Đạt khi đoán trúng ô sau 0,2 s nhiều hơn "đi thẳng" và hơn `phan_bo` hiện có (so bằng điểm log trên trận giữ lại). Riêng phần thói quen: so có / không có, trên nửa sau của trận.
- **Rủi ro.** Học thói quen từ quá ít mẫu rồi đoán liều: vì vậy trộn với số chung và chỉ bấm khi P trúng gom đủ nhánh. Người giỏi cố ý đổi thói quen: giữ trọng số quán tính và hình bàn làm gốc.

### C3. Phản xạ của địch: số tạm 0,15 s, đo lại từ trận thật
- **Nói gì.** 0,15 s là thông số, không phải hằng số. Bot ghi mọi lần địch bị bất ngờ, đo họ mất bao lâu mới đổi hướng, theo từng người và từng tình huống, rồi cập nhật.
- **Tính (cách đo từ trận ghi).**
  1. *Sự kiện bất ngờ:* một mốc t_thấy (bom nối hiện, quả cầu hiện, Bóng điều khiển hiện, tiêu rời tay, bom lên Đinh) mà TRƯỚC đó đường địch đang đi là an toàn, SAU đó cứ đi tiếp thì dính.
  2. *Giờ phản xạ:* từ t_thấy tới gói vị trí đầu tiên mà vận tốc của họ đổi (đổi hướng, dừng, hoặc bắt đầu chạy) theo hướng làm giây dư tăng. Trừ đi độ trễ đường truyền đo ở Đ1. Không đổi gì tới lúc tia tới: ghi là "không kịp" (mẫu bị chặn trên, vẫn dùng được cho phân vị).
  3. *Chia ô:* 3 tình huống (đang chạy thẳng · đang đứng yên · đang bị ép, tức đã phải né quả khác) × 4 loại mốc (nối thường · cầu · Bóng điều khiển · tiêu / Đinh). Thêm 1 ô riêng: phản xạ bấm đồ (từ t_thấy tới lúc khiên / Lò xo của họ bật).
  4. *Số dùng để tính trúng:* phân vị 25 % của ô đó (3 / 4 số lần họ chậm hơn số này), không dùng trung bình.
  5. *Khi nào đổi số chung:* ô đó có ≥ 30 mẫu từ ≥ 5 người khác nhau và số mới lệch > 0,02 s. Mỗi lần đổi tối đa 0,03 s, ghi ngày + số mẫu vào `thong_so_mon.json` (`doi_thu.nguoi.phan_xa`, đang để trống).
  6. *Trong trận, theo người đang gặp:* NÊN chỉnh, trong khung 0,08–0,35 s. Số của người đó = (n × trung bình của họ + 10 × số chung) / (n + 10). Chỉnh XUỐNG nhanh: thấy họ phản xạ nhanh hơn số đang dùng 0,03 s hai lần thì hạ ngay về mức đó (khỏi phí món). Chỉnh LÊN chậm theo công thức. Lưu theo tên đối thủ để gặp lại thì dùng tiếp.
  7. *Đo thêm:* sau khi phản xạ, họ có chọn đúng hướng né tốt nhất không (tỉ lệ). Người hay chọn sai thì bảng "dư → xác suất dính" của người sẽ cao hơn của máy; lập bảng riêng khi đủ ~200 lượt.
- **Vì sao.** Người dùng (bổ sung 20/12). Số hiện có: máy rời vùng nổ sau trung vị 0,23 s (2.718 lượt), boss ~0,18 s; người: chưa có mẫu nào từ bộ nhớ (38 video không đo được phản xạ).
- **Phải đo.** Đ1 trước tiên (không có nó thì số phản xạ lẫn cả trễ mạng). Mẫu người đầu tiên: xem câu hỏi 8.
- **Kiểm.** Chạy cách đo này trên máy Cực khó trước: phải ra gần 0,23 s đã biết. 2 bot đấu nhau: phải ra đúng số phản xạ mình cài cho bot kia (phép thử của chính cái thước).
- **Rủi ro.** Gói vị trí 33 ms một lần nên mỗi mẫu sai ±17 ms: cần nhiều mẫu, không đổi số theo 1–2 lần.

### C4. Chọn món nào

Giờ địch cần để né (tốc 10, phản xạ 0,15 s): tia ngang có lối xuống 0,17 s · tia dọc 0,195 s · tia ngang chỉ còn lối lên 0,24 s · mỗi ô phải chạy thêm +0,12 s. Món trúng khi trễ của nó nhỏ hơn số này.

| Món | Trễ (muộn nhất) | Trúng khi | Hợp nhất lúc | Giới hạn |
|---|---|---|---|---|
| **Đinh** (bom lên Đinh) | 0,06 (0,12) | địch chưa kịp phản xạ: trúng mọi ô trong chữ thập, trừ khi quán tính 0,12 s đưa họ ra (đang chạy vuông góc, cách mép < 40 px) | địch trong tầm bom quanh chỗ mình đứng; chốt dãy kéo 2–3 quả; đòn giết | mình ở ngay tâm nổ: phải có đường lướt góc dưới (ô bên + 2 ô dưới trống) hoặc khiên; phải còn suất bóng |
| **Bóng điều khiển** | kích 0,145 (0,19); cả đòn 0,22–0,44 | tính từ lúc quả hiện: địch phải cần > 1 ô để ra (`e` ≥ 35–95 px): ngõ, hốc, cụm dày | làm KÍP cho cụm bom thường đang nằm (đặt vào vùng cụm, Space: cả cụm nổ); không cần thẳng hàng, không cần gốc già | địch thấy quả hiện; mình phải ra khỏi chữ thập hoặc đứng góc dưới |
| **Phi tiêu** | 0,20 (2–3 ô) → 0,45 (7 ô) | 2–3 ô: `e` ≥ 17–20 px (tia dọc không ô bên, tia ngang không lối xuống). 4–5 ô: cần ngõ / cụm dày ≥ 1,5 ô. 6–7 ô: ≥ 2 ô | kích từ xa an toàn; kích gốc non của mình khi địch bước vào ô khó thoát | phải thẳng hàng, không vướng; giữ hướng mặt ≥ 0,05 s; cách bom ≥ 2 ô |

- **"Xa gần không quan trọng" đúng theo nghĩa nào.** Tiêu trúng quả ĐẦU TIÊN trên đường bay; dây chuyền nổ cùng nhịp. Vậy trễ chỉ tính theo khoảng cách từ mình tới quả gần mình nhất, không theo khoảng cách tới địch: **bắn quả gần mình (2–3 ô), để dây chuyền mang tia tới chỗ địch.** Đây là dạng chung của "bắn xa bắt gần" (40@23,5). Nhưng nếu quả duy nhất trên đường bay ở xa 6–7 ô thì địch có thêm ~0,2 s: lúc đó xa gần CÓ ảnh hưởng tới trúng. Khi múa, ưu tiên đứng ở ô có đường bắn 2–3 ô tới một quả trong cụm đang phủ địch (thay điểm `rinh` hiện nay).
- **Thứ tự chọn.** Tính P trúng cho mọi món khả thi. Lấy món P cao nhất; ngang nhau (lệch < 0,1) thì: đòn bào lấy món còn nhiều nhất so với giờ còn lại, đòn giết lấy Đinh trước.
- **Vì sao.** [BẰNG CHỨNG] bọc do món trong 38 trận báo trước rất ngắn: Đinh ≤ 0,1–0,3 s, Bóng điều khiển 0,15–0,5 s, tiêu 0,1–0,44 s. HLM36: Đinh 30 / 30 nổ, 24 đòn có máy dính; Bóng điều khiển nổ → nhốt 10–25 %; tiêu 10 / 31 rồi 0 / 6. Thứ tự Đinh > Bóng điều khiển > tiêu khớp đúng thứ tự trễ.
- **Phải đo.** (Đ4) tiêu ném lúc thân lệch xuống 7–11 px có trúng bom cùng hàng không (để ném mà không cần rẽ; phần nửa ô). (Đ5) Bóng điều khiển đặt tại góc dưới ô rồi Space ngay: cả đòn có xuống ~0,22 s mà mình không dính không. (Đ6) Đinh đặt lên bom có sẵn mới nổ 6 / 9.
- **Kiểm.** Như C1, tách theo món. **Rủi ro.** Đinh xịt (cấm theo CHOT mục 8): chỉ đặt Đinh khi đường lướt + suất bóng đã chắc.

### C5. Kéo 2–3 quả rồi kích: cụm DÀY tự chủ, không cần gốc già
- **Nói gì.** Thả liền 2–3 quả trên đường chạy rồi kích ngay bằng món. Không phải đợi gốc nào sắp nổ. Cụm 3 cột liền nhau làm địch ở cột giữa phải đi 55 px mới ra (tốc 10: 0,31 s kể cả phản xạ), nên cả Bóng điều khiển và tiêu gần cũng trúng.
- **Vì sao.** Người dùng: "có thể kéo 2–3 quả rồi đinh tiêu kích nổ". [BẰNG CHỨNG] 21@15,67: L sáu quả + Đinh, báo cuối 0,12 s, bọc; 18@33,85–36,14: Khiên đội + 3 Đinh đổi trục, 3 bọc / 4.
- **Tính (tốc 10, giờ tính từ lúc quả 1 hiện).**

  | Cách chốt | Quả 1 / 2 / 3 hiện | Nổ lúc | Địch được báo: quả 1 / quả cuối |
  |---|---|---|---|
  | Quả cuối thả lên Đinh (Đinh lướt) | 0 / 0,12 / 0,32–0,36 | 0,38–0,43 | 0,40 s / 0,06 s |
  | Quả cuối là Bóng điều khiển, Space ngay | 0 / 0,12 / ~0,30 | 0,45–0,55 | 0,5 s / 0,15–0,25 s (nhanh nhất khi đứng được góc dưới, Đ5) |
  | Chạy thêm 2 ô, quay lại ném tiêu | 0 / 0,12 / 0,24 | ~0,68 | 0,68 s / 0,44 s |
  | (so sánh) nối vào gốc già | theo gốc | theo gốc | 0,55 s / 0,28–0,35 s |

  Hình cụm chọn theo A1: xếp dãy sao cho ô địch đang đứng nằm ở cột / hàng GIỮA, hoặc phía ngoài là tường (2 quả + tường = 3 quả). Chỉ mở đòn khi P trúng (C1) tính cho lúc nổ đạt ngưỡng NGAY TRƯỚC quả đầu, và xét lại trước quả cuối: địch đã đổi nhánh thì bỏ quả cuối, không đặt Đinh.
- **Phải đo.** Đ6; đường lướt Đinh khi vừa thả 2 quả sau lưng (ô bên + 2 ô dưới còn trống không).
- **Kiểm.** Diễn tập tất định: 0 dính, 0 Đinh hao. 4 máy: đếm riêng đòn kiểu này, nhốt / đòn. 2 bot.
- **Rủi ro.** Mình tự xây tường sau lưng (lỗi cũ "rải 3 quả sau lưng"): lối ra phải ở PHÍA TRƯỚC dãy. Không làm khi địch còn khiên.

### C6. Kích hụt thì bồi món khác trong 0,76 giây
> **Người dùng BỎ luật này (21/12/2026 ~18:10).** Không làm; công tắc `cum.boi` để tắt.
- **Nói gì.** Đòn kích hụt vẫn để lại tia cháy 0,76 s: tia là tường. Địch vừa né xong đang ở một **túi** nhỏ cạnh tia, chỗ đứng gần như biết chắc. Nếu có món thứ hai đưa được tia vào túi đó trước khi tường tan và phép tính ra trúng: bấm ngay. Không có thì thôi, không bấm cho có.
- **Vì sao.** Người dùng (câu 9): "kích nổ xịt rồi tiêu tiếp". [BẰNG CHỨNG] 18@64–65: Bóng điều khiển ép xuống h9, tiêu bắn h10, bọc cuối; 34@24,9: Đinh ép lên rồi tiêu đánh đôi dưới. Phản ví dụ: xả 6 món khi đã bọc (19), 3 Bóng điều khiển chạy sau người (09).
- **Tính.** Ngay khi đòn 1 nổ: chạy A1 với tia mới làm ô chặn tới t_nổ + 0,76; túi = tập ô địch còn tới được. Túi ≤ 4 ô và có món đưa tia phủ cả túi với P ≥ ngưỡng → bấm. Lúc LẬP đòn 1 đã chấm luôn "nếu hụt thì có bồi không": phương án có sẵn quả thứ hai cạnh túi dự kiến được cộng điểm (đòn hai lớp, E3). Cặp đòn tính là MỘT đòn: bỏ khoảng nghỉ 3 s giữa hai đòn món (`mon.cach_don`) cho riêng cú bồi.
- **Phải đo.** Hai món bấm cách nhau tối thiểu bao lâu thì game nhận (hiện để 0,08 s, chưa đo).
- **Kiểm.** Phát lại các đòn hụt đã ghi: bao nhiêu lần có bồi khả thi. Trận thật: đếm cặp (hụt → bồi) và kết quả.
- **Rủi ro.** Tiếc món rồi bấm đuổi: cú bồi phải qua đúng ngưỡng P như đòn mới.

### C7. Dùng sổ đồ của địch: đòn này để bào hay để giết
- **Nói gì.** Cùng một lần nhốt, giá trị khác hẳn theo đồ địch còn. Bot đọc sổ (khiên tự động, Kim, lượt pet, Khiên tay, Lò xo đã dùng mấy; cách đếm ở `pro_nen_tang.md`) rồi chọn MỤC ĐÍCH và PHƯƠNG TIỆN.
- **Vì sao.** Người dùng (bổ sung 20/12; luật "chỉ lao chạm khi hết hẳn đồ cứu"). [BẰNG CHỨNG] Kim cứu 14 / 14 lần trong 0,3–0,8 s; máy: tự thoát < 3 lần thì chết 0–1 %, đủ 3 lần chết 46 %; pro tốn 10 lượt món kích vào bọc chưa vỡ mà không được gì.
- **Tính.** Lớp đỡ còn lại = khiên tự động + Kim + (pet: 0,6 mỗi lượt còn, tối đa 2).

  | Sổ đồ của địch | Mục đích | Phương tiện | Không làm |
  |---|---|---|---|
  | Còn khiên tự động | bào khiên | bom thường: nối sát, cầu, bịt cửa. Món kích chỉ khi P ≥ 0,8 và món đang thừa so với giờ còn lại | không Đinh, không bật khiên lao vào. Khiên họ bật xong: giãn + thả gốc ngay (D2) |
  | Hết khiên tự động, còn Kim | bào Kim | như trên + tiêu / Bóng điều khiển khi tính ra trúng | không lao chạm; không kích thêm vào bọc |
  | Hết Kim (pet còn hoặc hết) | GIẾT | Đinh trước; kéo 2–3 rồi kích; bồi; được bật khiên băng tia tới chạm | — |
  | Sổ chưa chắc (không thấy hết) | coi như còn | theo dòng trên của nó | không đoán "nằm lâu là hết Kim" (34 nằm 2,7 s vẫn ra) |

  Giá trị trúng đưa vào điểm A2 (tạm): còn lớp đỡ: 1 / (số lớp); hết Kim: 10 × (1 − 0,6 nếu pet còn lượt). **Đồng hồ bào:** số đòn trúng cần = số lớp + 1; nếu (giờ còn lại) / (số đòn cần) < nhịp trúng hiện tại của mình thì hạ ngưỡng xả món sớm hơn (không để hết giờ mà Đinh còn nguyên).
  **Đòn chậm bào đồ tay, đòn nhanh bào đồ tự động:** bịt cửa bằng bom thường (báo trước dài) ép địch tốn Lò xo / Khiên với giá 1 quả bom; món kích (≤ 0,2 s) thì đồ tay không kịp, chỉ khiên tự động / Kim / pet đỡ. Vì vậy thứ tự hợp lý của một trận: ép đồ tay bằng tường → bào lớp tự động bằng nối sát → giết bằng món kích.
- **Phải đo.** Người đánh rank mang gì lúc vào trận (câu hỏi 2). Đọc được túi của người khác không (agent nền tảng).
- **Kiểm.** 4 máy: đã có (3 kim). 2 bot: mỗi trận ghi sổ bot A đoán về B so với túi thật của B (B tự đọc được): sai ≤ 1 món mỗi trận.
- **Rủi ro.** Đếm sai một Kim thì lao chạm nhầm: chỉ lao khi sổ CHẮC (đã thấy đủ số lần dùng), không khi "có lẽ hết".

### C8. Hơn pro ở đâu
38 trận: Bóng điều khiển ăn 22 / 77, Đinh 17 / 68, Phi tiêu 16 / 100 (tổng 55 / 245 = 22 %), nhưng món kích vẫn đi kèm 54 / 115 lần bọc. Họ hụt vì 6 lý do, cả 6 đều là thứ thuật toán không mắc:

| Pro hụt vì | Số thấy được | Bot |
|---|---|---|
| Kích vào bọc chưa vỡ / địch đang che | 7 tiêu + 4 Bóng điều khiển lúc bọc còn; 37@52,9 đánh lúc địch cũng đang che | đọc cờ nhốt, khiên, bất tử: P = 0, không bấm |
| Tiêu lệch hàng / bay qua chỗ trống | 5 | biết chính xác quả đầu tiên trên đường bay |
| Đinh bỏ lại không có bom | ≥ 14 | chỉ đặt Đinh khi bom + đường lướt đã chắc |
| Đánh chỗ địch vừa rời | 05, 09, 21@26,45… | dự đoán hướng + trễ món |
| Không biết ô nào khó thoát | — | `e` từng ô theo px |
| Hụt rồi xả tiếp vô ích | 19 (6 món), 09 | bồi chỉ khi tính ra trúng |

Đích đề xuất: mỗi món kích bấm ra thì ≥ 50 % lấy được một thứ (bọc, khiên tự động, pet). Bấm ít hơn pro nhưng trúng gấp đôi.

---

## D. Các cửa sổ thời gian

Mỗi cửa sổ là một lúc mà bản đồ thoát của địch tự nhiên hẹp lại hoặc đoán được chắc. Tất cả đi qua cùng phép tính A1 / C1; phần dưới chỉ nêu cái RIÊNG.

### D1. Địch rơi thú, đứng yên
- **Nói gì.** Địch cưỡi thú bị trúng thì mất thú, đứng yên một lúc, trúng tiếp là dính ngay (người dùng xác nhận). Vậy đánh người cưỡi thú luôn là đòn HAI NHỊP: quả một làm rơi thú, quả hai đã chờ sẵn để nổ đúng lúc họ đứng yên.
- **Vì sao.** Người dùng (nguyên tắc 6). [BẰNG CHỨNG] 40@16,82 và 39@23,6: pro bắt lại ngay chỗ rơi rùa bằng tiêu.
- **Tính.** Địch đang cưỡi thú (đọc bộ nhớ): mọi phương án ở A2 chấm thêm "sau khi trúng lần 1 tại ô c lúc t, có nguồn tia thứ hai tới ô c trong (t + δ, t + X)?" với X = thời gian đứng yên (PHẢI ĐO). Nguồn thứ hai theo thứ tự chắc: cụm khác nổ lệch 0,2–0,5 s (hai gốc lệch giờ, không tốn món) · tiêu vào quả đã nằm sẵn (0,2–0,45 s) · Bóng điều khiển đã đặt trước, Space lúc thấy rơi thú (0,145 s) · Đinh nếu đứng sát. Vị trí địch lúc đứng yên là biết chắc: P trúng ≈ 1 nếu kịp X.
- **Phải đo.** (Đ3) X bao lâu; tia của CHÍNH quả làm rơi thú còn cháy có nhốt họ luôn không hay phải là quả khác; có cờ "vừa rơi thú" trong bộ nhớ không; thú chậm (rùa) tốc bao nhiêu. Máy không cưỡi thú: đo bằng 2 bot (một bot nhặt thú).
- **Kiểm.** 2 bot: 20 lần rơi thú, tỉ lệ nhịp hai trúng ≥ 80 % khi phép tính nói kịp.
- **Rủi ro.** X ngắn hơn trễ món thì chỉ còn cách hai cụm lệch giờ. Địch còn khiên tự động thì nhịp hai chỉ lấy được khiên.

### D2. Địch đang bật khiên: thả gốc NGAY, nó nổ lúc khiên vừa hết
- **Nói gì.** Người dùng đã chọn: giãn ra, canh nổ lúc khiên hết. Cách làm bằng đồng hồ: bom nổ 2,975 s sau khi hiện, Khiên dài 2,97 s. Thấy địch bật Khiên (kể cả khiên tự động vừa bật vì trúng đòn) là thả gốc ngay trong vùng họ hay ở: quả hiện sau ~0,1 s, nổ sau khi khiên họ tắt ~0,1–0,2 s. Khiên đội (4,97 s): thả gốc lúc khiên còn ~3,0 s. Rồi nối sát / nối cầu vào gốc đó như thường: quả nối hiện lúc họ còn khiên (họ không sợ), nổ lúc khiên vừa tắt.
- **Vì sao.** [BẰNG CHỨNG] pro tự dính 4–5 lần đúng lúc khiên hết giữa tia (02@61,3, 12@67, 28@37,8, 32@46,9, 42@12,8): người không canh nổi giờ khiên của chính mình. Món kích bấm vào người đang che là phí (28@13–15, 37@52,9: 0 / 5).
- **Tính.** Đọc giờ khiên địch bật + loại → T_hết (biên ±0,12 s). Trong lúc khiên còn: mọi món kích P = 0; mình giữ cách ≥ 4 ô và không ở ngõ (người đang che hay lao tới bịt mình). Mục tiêu thời gian cho mọi gốc / cụm quanh họ: tia tới trong [T_hết, T_hết + 0,25 s]; A1 chạy với "miễn tia tới T_hết". Tia đã cháy sẵn mà T_hết rơi vào trong 0,76 s của nó thì ô đó cũng là ô chết: chấp nhận cả [T_hết − 0,6, T_hết].
- **Phải đo.** (Đ7) đọc được loại khiên và giờ bật của người khác chưa; khiên hết lúc đang đứng trong tia thì dính ngay (pro video nói có).
- **Kiểm.** 2 bot: bot B bật khiên theo lịch; đếm gốc của A nổ trong 0,25 s sau khi khiên B hết ≥ 70 % số lần B bật khiên trong tầm; số món A bấm lúc B đang che = 0.
- **Rủi ro.** Gốc nằm 3 giây thì họ thấy và bỏ đi: đây là đòn lấy NHỊP (họ phải rời chỗ ngay khi hết khiên), ăn thật là nhờ quả nối / cầu cuối.

### D3. Khiên của mình là một quỹ thời gian
- **Nói gì.** (Câu 4A.) Bật khiên để đánh thì tính trước: trong N giây che làm được mấy đòn, đòn cuối xong còn đủ giờ ra khỏi mọi tia. Trong khiên: nối sát tới 0,16–0,20 s, Đinh đứng tại chỗ, băng tia tới ô thả mà địch tưởng mình không tới được, đổi trục sau mỗi đòn.
- **Vì sao.** [BẰNG CHỨNG] 18@33,85–36,14: một Khiên đội, 3 Đinh đổi trục, 3 bọc; phản ví dụ 09@70–74 (3 Bóng điều khiển chạy sau người), khiên hết giữa tia 5 lần.
- **Tính.** Giờ khiên còn − 0,12 (biên) ≥ giờ đòn cuối nổ + giờ ra khỏi ô có tia cuối cùng (tới khi tia tan hoặc tới ô sạch). Mỗi đòn trong chuỗi phải nhắm CỬA KHÁC (bản đồ thoát đã đổi sau đòn trước). Địch cũng đang che thì không mở chuỗi. Bật khiên chủ động chỉ khi giá trị trúng cao (C7: địch hết khiên tự động trở đi), theo luật "khiên: hết đường hoặc chủ động lao vào dame".
- **Phải đo / Kiểm / Rủi ro.** Đã có số khiên. Kiểm bàn cảnh: 0 lần khiên hết giữa tia. Rủi ro: cạn khiên cứu mạng; giữ luật chừa 1 cái tới 40 s cuối đang có.

### D4. Địch bấm Lò xo: biết trước ô đáp
- **Nói gì.** Lò xo bay 0,33 s, đáp đúng ô thứ hai phía trước, đang bay không đổi hướng được, đáp vào ô còn tia là dính ngay. Thấy địch bắt đầu bay là biết chắc 0,33 s nữa họ ở đâu: nếu có món đưa tia tới ô đáp trong lúc đó thì gần như chắc trúng.
- **Vì sao.** [BẰNG CHỨNG] của chính mình: 3 / 3 lần nhảy ngang tia không dính lúc bay, dính 0,01–0,08 s sau khi đáp vì ô đáp còn tia. Pro dùng Lò xo 45 lần, 41 lần "đi qua được": đây là đồ thoát chính của người. [SUY LUẬN] chưa thấy pro nào đón ô đáp.
- **Tính.** Phát hiện bay (bộ đếm 0,33 s trên người đó). Ô đáp = ô + 2 theo hướng. Cần tia sống ở ô đáp tại t_đáp: tia cháy 0,76 s nên nổ ở bất kỳ lúc nào trong [t_đáp − 0,7, t_đáp] đều được. Món kịp: Đinh, kích Bóng điều khiển đang nằm, tiêu ≤ 4 ô. Ngoài ra, khi lập đòn bịt cửa (C7) mà biết họ sẽ phải nhảy: xếp sẵn cụm thứ hai phủ các ô đáp có thể (thường chỉ 1–2 ô).
- **Phải đo.** (Đ8) đọc được lúc người KHÁC bắt đầu bay và hướng; xác nhận dính ở ô đáp với người khác.
- **Kiểm.** 2 bot: bot B nhảy theo lịch, A đón; trúng ≥ 70 % khi phép tính nói kịp.
- **Rủi ro.** Thấp. Tốn món nếu họ còn khiên tự động: theo C7.

### D5. Địch đang kéo bom hoặc sắp nối
- **Nói gì.** Lúc địch vừa thả 2–3 quả liền là lúc họ đứng giữa chữ thập của chính họ, đường ra chỉ còn 1–2 lối. Cho một quả trong đó nổ sớm (cầu từ cụm già của mình, hoặc món kích) là dùng bom họ đánh họ. Tương tự: gốc của họ còn < 0,6 s thì họ sắp quay lại nối, vị trí đoán được.
- **Vì sao.** [BẰNG CHỨNG] 23@35,5 (bọc cuối); 18 / 73 lần pro bị dính là lúc đang tự kéo / kích, thêm 24 lần kẹt mép hoặc đứng đầu dãy.
- **Tính.** Điều kiện: địch có ≥ 2 quả hiện trong 0,5 s gần nhất và thân còn trong vùng các quả đó. A1 coi các quả đó là tường (họ không quay lại được qua bom vừa thả) → số cửa thường = 1. Xét theo thứ tự: quả cầu thường (nếu mình có cụm còn 0,3–0,6 s chạm tới) · tiêu vào quả đầu dãy · Bóng điều khiển. Qua ngưỡng C1 thì bấm.
- **Phải đo.** Đ4 (tiêu vào bom địch), Đ11 (tầm bom địch).
- **Kiểm.** 2 bot (cả hai cùng nối bom nên cửa sổ này xuất hiện nhiều): số lần bắt được / số lần cửa sổ mở.
- **Rủi ro.** Mình cũng đang ở gần cụm họ: an toàn theo biên xấu (tầm dài nhất).

### D6. Địch đứng yên: núp, mở bảng đồ, nhặt, farm
- **Nói gì.** Không đọc được "địch đang mở bảng". Chỉ cần một dấu chung: **đứng yên** ≥ 0,25 s, hoặc đang đi đường đoán chắc (thẳng tới món, lùi khỏi bom farm của họ trong hốc). Đứng yên thì không có quán tính, mọi né đều bắt đầu từ 0: phép tính C1 chặt nhất và dễ trúng nhất. Người dùng (câu 3): địch đứng yên núp thì chủ động kích.
- **Tính.** Địch đứng yên ở ô có `e` lớn (A3) + có quả phủ ô đó → xét món kích ngay, không chờ dịp khác. Địch farm trong hốc: bom của chính họ đã lấy mất gần hết chỗ trú; một quả mình thả ở miệng hốc (tường) là Q = 1 với giá một quả bom thường, ép họ tốn Lò xo / Khiên (C7). Địch đi lấy món: nhánh "LẤY" ở C2 có xác suất cao, đón ở ô trước món.
- **Vì sao.** [BẰNG CHỨNG] 21@≈31: Đinh trên hốc lúc gấu dừng, báo < 0,1 s, bọc cuối; 40@23,5 địch nán sát buồm. Pro mở bảng V lúc địch phải lo né (04, 29, 39): người thật cũng đứng yên lúc đó.
- **Phải đo / Kiểm / Rủi ro.** Không số mới. Kiểm bằng phát lại: P trúng theo "địch đứng yên bao lâu". Rủi ro: người giỏi đứng yên để nhử ở ô dễ thoát: `e` nhỏ thì phép tính tự từ chối.

### D7. Địch vừa thoát nhốt
- **Nói gì.** Giữ luật: giãn ra (≥ 4 ô), không món kích trong ~1 s bất tử, không đuổi. Phần tấn công được phép: các gốc đã nằm và việc múa vẫn tiếp tục; gốc mới thả trong lúc giãn nhắm nổ SAU khi bất tử hết ở vùng họ đang chạy tới. Phản đòn ngay (chiêu 23, 28 của slide): không lấy, đúng câu trả lời 7A và 14.
- **Kiểm.** Số món bấm trong 1 s sau khi địch thoát = 0.

### D8. Bốn cửa sổ nhỏ đọc được từ bộ nhớ [SUY LUẬN, chưa có số với người]
- **Sâm của địch hết.** 37 / 38 trận pro bật Sâm ở giây ~3–8, Sâm dài 15 s: quanh giây 18–23 chỉ số của họ tụt ngay lập tức (tốc 1–4 nấc, đo trên nick mình). Bot đọc tốc mới trong 1 nhịp, người phải vài nhịp mới quen. Trong 2–3 s đó, phép tính C1 chạy với tốc mới của họ (chậm hơn = dễ trúng hơn). Ngược lại lúc họ còn Sâm mà mình đã hết: giãn.
- **Địch dính lời nguyền** (đảo phím, tự rải bom, 12 s, đọc ở +0xb8): né kém hẳn. Hạ ngưỡng P xuống 0,5 trong lúc đó.
- **Địch dính Keo** (tốc còn ~65 px/s tới 12 s, tia nước rửa mất): phép tính C1 chạy với tốc 65 thì gần như ô nào cũng là ô khó thoát. Thấy cờ dính Keo là xét món kích ngay, bằng quả KHÔNG phủ lên chỗ keo trước khi trúng người. Người có chịu giẫm Keo không là việc của phần đặt bẫy, không bàn ở đây.
- **Địch hết suất bom** (mọi quả của họ đang nằm): trong lúc đó họ không bịt được mình. Phép thử "địch thả ngay một quả thì mình còn sống không" được nới → mình vào gần, nối sát hơn. Đây là nguồn gỡ cái "khoá lưng quá tay" của lô 5 (93 / 233 vòng bị bỏ) một cách có căn cứ: đếm suất thật của địch thay vì luôn giả định họ thả được.
- **Kiểm.** Mỗi cái là một công tắc; đo P trúng thật trong cửa sổ so với ngoài cửa sổ trên trận ghi. Không hơn thì gỡ.

### D9. Ngay sau một vụ nổ lớn: gieo lại sau lưng tia
- **Nói gì.** Cụm vừa nổ: suất bóng về gần đủ, tia cháy 0,76 s là tường, địch bị giữ ở một phía. Dùng 0,76 s đó thả 1–2 gốc mới ở các cửa của phía địch. Không đuổi theo người; đặt ở chỗ họ sẽ phải qua khi tia tan.
- **Vì sao.** [BẰNG CHỨNG] review lô 5: 167,69–172,01 trống 4,32 s giữa hai lệnh lúc cần ép máy cuối; bản mới "không có bom nào" 5 % thời gian. Pro: "nổ cụm này thì cụm kia đã đặt xong".
- **Tính.** Lúc cụm nổ: A1 với tia mới → các cửa của vùng địch đang đứng. Gốc mới đặt ở ô cửa mà mình tới được trước khi tia tan, theo A4.
- **Kiểm.** Thời gian "không có gốc nào trong 5 ô quanh địch" mỗi trận giảm; dính 0.

---

## E. Mở rộng: tư duy tấn công còn thiếu

### E1. Mỗi đòn phải lấy được một thứ
- **Nói gì.** Người đánh rank có nhiều lớp: Lò xo 3, Khiên 2 + Khiên đội 1, khiên tự động, Kim, pet. Thắng là bào hết các lớp nhanh hơn họ bào mình. Mỗi đòn chấm bằng "lấy được gì": mạng · Kim · khiên tự động · lượt pet · Khiên tay · Lò xo · con thú · hoặc ít nhất là vị trí (Q giảm). Không lấy được gì thì không thả.
- **Vì sao.** [BẰNG CHỨNG] 1.263 quả múa của HLM36 trúng 127; 84 / 142 quả nối không phủ ai; số bom không quyết định thắng trong video (87 so với 86 quả / phút). Nhốt 166 lần chỉ chết 23: nhốt không phải là đích, bào hết lớp mới là đích.
- **Tính.** Bảng giá (tạm, thang 0–10): mạng 10 · Kim 3 · khiên tự động 2 · lượt pet 2 · Khiên đội 1,5 · Khiên 1 · Lò xo 0,7 · thú 0,7. Giá tăng khi lớp đó là lớp cuối. Điểm phương án ở A2 dùng bảng này. Thước mới của mỗi trận: **giá trị lấy được mỗi phút** và **hiệu số** với giá trị mình bị lấy.
- **Phải đo.** Sổ đồ (nền tảng). **Kiểm.** `mo_tran.py` thêm bảng "mỗi đòn lấy được gì". Đạt: tỉ lệ đòn "không lấy gì" giảm mỗi lô.
- **Rủi ro.** Ham bào đồ rẻ mà quên giết: đồng hồ bào ở C7.

### E2. Giữ nhịp: địch luôn phải né, không kịp dựng đòn
- **Nói gì.** Một đòn của người (gốc + quay lại nối) cần ~3 giây yên ổn. Nếu cứ ~1 giây lại có một vụ nổ buộc họ đổi chỗ thì họ không dựng được gì, và mình an toàn hơn. Nhịp đến từ gốc lệch giờ 0,8–1,2 s đặt ở cửa của họ, không từ việc đuổi.
- **Vì sao.** [BẰNG CHỨNG] múa gần (≤ 4 ô) mới ăn, xa hơn giảm 62 %; mình dính chủ yếu khi bị bịt lối: địch rảnh tay là mình nguy. [SUY LUẬN] chưa có số về người.
- **Tính.** Thước **thời gian rảnh của địch** = tổng thời gian mà trong 1,5 s tới không có tia nào buộc họ rời ô đang đứng (theo A1). Đích tạm: khi đã vào pha đánh, rảnh ≤ 40 % thời gian. Dùng làm điểm cộng nhỏ khi chọn chỗ gốc (A4) và làm thước review, không làm lệnh.
- **Kiểm.** 2 bot A / B: bản có điểm nhịp so với bản không; xem số đòn nối mà BOT KIA thả được mỗi phút có giảm không, và hiệu số nhốt.
- **Rủi ro.** Thả gốc để "giữ nhịp" mà không có mục tiêu đã từng hỏng (nối giữ nhịp: nhốt 6 / 142). Vì vậy đây chỉ là điểm cộng khi hai gốc ngang nhau.

### E3. Đòn hai lớp: lớp lộ để ép đường, lớp giấu để bắt
- **Nói gì.** Người né theo cái họ THẤY. Bot giữ hai bản đồ: "theo mắt địch" (bom nổ đúng giờ riêng, chưa có quả mình sắp thả) và "sự thật sắp tới" (sau cầu / món kích). Đòn tốt là đòn mà chỗ trú theo mắt họ nằm trọn trong vùng nổ thật. Lớp lộ: gốc đếm 3 giây, dãy tường. Lớp giấu: quả cầu phút chót, món kích, bom tàng hình.
- **Vì sao.** [BẰNG CHỨNG] `mon/vong.py`: "địch biết né vùng của gốc nên đứng ở ô sạch ngay ngoài vùng đó". **Bom tàng hình** là lớp giấu mạnh nhất: 38@49,61 nhốt bằng quả đã nằm 2,6–2,9 s (bom thường tuổi đó: 0 / 29), 32@81,1 (năm quả mờ, bọc cuối), 09@114,1, 02@81,5 (bọc cuối). HLM36 đang để trống ô này (đã hết). [SUY LUẬN] với người, 16 giây tàng hình đáng giá hơn cả 3 Bóng điều khiển; với máy thì vô ích (máy không nhìn).
- **Tính.** Chỗ trú theo mắt địch `R_thấy` (A1 trên bản đồ theo mắt họ). Điểm "giấu" của một phương án = phần `R_thấy` bị vùng nổ thật phủ, nhân xác suất họ ở đó. Bật tàng hình khi: có ≥ 4 suất, địch trong 5 ô, vừa có một gốc LỘ còn 1,5–2,5 s gần họ; trong 16 s đó thả gốc giấu vào `R_thấy` của gốc lộ, và vẫn nối sát.
- **Phải đo.** Người thật thấy bom tàng hình tới mức nào (câu hỏi 4); Radar của họ có lộ vùng nổ của bom tàng hình không.
- **Kiểm.** Không kiểm được bằng máy hay 2 bot (cả hai đọc bộ nhớ). Chỉ kiểm được khi đánh người: nhốt mỗi phút trong 16 s có tàng hình so với ngoài.
- **Rủi ro.** Mình cũng phải "thấy" bom tàng hình của mình (đọc bộ nhớ thì thấy). Mở bảng V để bật mất ~0,3 s đứng yên: bật lúc đã tách xa (câu 13A).

### E4. Chia bàn, giữ cửa
- **Nói gì.** Bàn có những ô cổ chai (bỏ ô đó thì vùng địch tách khỏi phần còn lại). Một quả bom ở cổ chai đóng cửa 2,975 s + 0,76 s tia. Đóng 1–2 cửa là địch chỉ còn một khoang nhỏ để mình nối sát vào. Thùng chưa phá cũng là tường: khi farm, bớt phá các thùng đang làm tường cho khoang phía địch.
- **Vì sao.** [BẰNG CHỨNG] pro giữ dãy chưa nổ làm tường (34, 31, 23, 37); bị ép góc thì dấu sớm nhất là quả thứ 2–3 thẳng hàng hướng về tường. [SUY LUẬN] phần "farm có chủ đích" chưa có số.
- **Tính.** Cổ chai = ô mà A1 báo "bỏ ô này thì chỗ trú giảm > 50 %". A4 đã cộng điểm cho gốc đặt ở cửa. Phần thùng: trừ nhẹ điểm phá thùng là tường của khoang địch đang ở, chỉ trong pha đánh.
- **Kiểm.** Diện tích vùng địch tới được trong 2 s, trung bình mỗi trận, phải giảm; mình dính không tăng.
- **Rủi ro.** Map trống không có cổ chai thì mục này tự tắt (điểm 0). Tự nhốt mình trong khoang: phép thử an toàn hiện có.

### E5. Đá bom sắp nổ về phía địch (khi có Quỷ đỏ / Giày đá)
- **Nói gì.** Bom bị đá lăn thẳng 0,055 s / ô tới khi gặp vật cản, giờ nổ không đổi. Đá một quả còn 0,3–0,5 s về phía địch là đưa một vụ nổ gần như tức thì tới chỗ cách 5–8 ô mà không tốn món.
- **Vì sao.** [BẰNG CHỨNG] số đo ở SO_DO mục K (32 cú, trận 101333). Người dùng đã cho nhặt Găng / Giày đá. [SUY LUẬN] hiệu quả với người chưa có số.
- **Tính.** Thêm vào lịch nổ: quả bị đá có ô thay đổi theo thời gian, dừng ở ô trước vật cản; vùng nổ tính ở ô dừng (hoặc ô đang lăn tới lúc hết giờ). Chấm bằng A1 như mọi phương án.
- **Phải đo.** Bom đang lăn có chặn người / có nổ lây giữa đường không; Giày đá (mã 5) có giống Quỷ đỏ không.
- **Kiểm.** 4 máy khi nhặt được Quỷ đỏ; đếm riêng. **Rủi ro.** Địch cũng đá lại được. Làm SAU CÙNG, chỉ khi lõi A–C đã ổn.

### E6. Đánh người khác đánh 4 máy ở đâu

| | 4 máy Cực khó | Người (1 đấu 1) |
|---|---|---|
| Biết giờ nổ | biết hết, phản ứng với bom hiện sau trung vị 0,23 s | ước chừng: rời ô sớm thừa ~1,2 s, vào lại trễ ~1,1 s |
| Lớp giấu (cầu, tàng hình) | vô ích | chỗ ăn chính |
| Di chuyển | gần như ngẫu nhiên | có ý định, có thói quen: đoán được (C2) |
| Đồ cứu | 3 kim + khiên bật sớm 0,25 s; bạn nó chạm cứu | Lò xo, Khiên, khiên tự động, Kim, pet; không ai cứu |
| Nguy cho mình | bị 2–4 máy bịt lối tình cờ | bị một người CỐ Ý dồn; nhưng chỉ phải tính 1 đối thủ |
| Đòn phủ nhiều ô | có lợi (4 mục tiêu) | vô nghĩa: mọi quả phục vụ một bản đồ thoát |

Hệ quả cho cách kiểm: **máy** để kiểm thi hành và an toàn (dính 0, p99, món không xịt); **2 bot** để kiểm cơ chế và đồng hồ (rơi thú, khiên, Lò xo, sổ đồ, A / B hai bản); **người thật** mới kiểm được phản xạ, thói quen, lớp giấu. Không chép tỉ lệ từ loại đối thủ này sang loại kia (đã ghi ở `mon_chung.md`).

### E7. Những điều KHÔNG đáng làm
- **Chiêu gắn với hình map** (kịch bản quanh trụ, quanh buồm): thay bằng A. Người dùng đã bác.
- **Đã bị người dùng bác, không đề xuất lại:** để dành Bóng điều khiển chờ đôi (chiêu 27) · dí ngay khi địch vừa ra (28) · nhảy tới bọc như một chiêu riêng (20) · chờ địch tự vào tia như một kế hoạch (21) · kích chỉ để lùa.
- **Ném tiêu vì "phủ nhiều ô"** và **nối để giữ nhịp không mục tiêu**: đã thử, hỏng (hlm36.md mục 3).
- **Đoán hết Kim theo thời gian nằm.**
- **Tìm kiếm sâu nhiều nước hoặc tự học bằng giả lập:** quá nặng cho nhịp 6 ms, và CHOT mục 2 đã bỏ sân giả lập. Nhìn trước 2 bước (Q) là đủ.
- **Phi tiêu vào bom địch làm đòn chính:** chỉ khi cửa sổ D5 mở và tính ra trúng.
- **Vỏ chuối, Bẫy chuột như đòn tấn công chủ lực:** chưa có số; bẫy chuột thuộc phần nền tảng (rải trước khi hết thùng).
- **Chỉnh mô hình bước ngẫu nhiên của máy cho khớp người:** sai gốc; người có ý định.

---

## 3. Thứ tự đưa vào HLM36

Mỗi bước là MỘT công tắc. Thứ tự kiểm của mỗi bước: phát lại trận ghi → bàn cảnh + diễn tập tất định → 2 trận 4 máy Cực khó phòng khoá → (khi có) 10 trận 2 bot bản mới đấu bản đóng băng. Gỡ ngay nếu: mình dính tăng, hết đường tăng, p99 > 6 ms, hoặc gốc được nối / quả cuối sát tụt dưới mức `dat` (42 % / 60 %).

| Bước | Việc | Phụ thuộc | Vì sao ở vị trí này |
|---|---|---|---|
| 0 | Các phép đo Đ1, Đ2, Đ4, Đ9, Đ10 (bảng dưới) | 2 bot dựng xong | sai 15 px hay 0,05 s là sai mọi phép tính sau |
| 1 | **Bản đồ thoát của địch làm THƯỚC ĐO** (A1), chỉ ghi vào bản ghi, không đổi hành vi | — | rủi ro 0; mọi bước sau dùng nó; kiểm ngay trên 41 trận cũ |
| 2 | **Phép tính trúng / hụt + dự đoán hướng** cho 3 món (C1, C2, C4), thay cách chấm tiêu / Bóng điều khiển / Đinh | 1 | người dùng nêu đầu tiên (tỉ lệ trúng); chỉ làm bấm ÍT đi nên không tăng dính |
| 3 | **Chọn quả nối cuối theo bản đồ thoát + Q** (A2, A3), giữ nguyên phần thi hành vòng | 1 | sửa đúng lỗi "quả cuối không phủ ai" |
| 4 | **Nối cầu, hết phạt nổ lây có lợi** (B1, B2) + chia suất (B5) | 3, Đ10 | lợi lớn nhất với người; đổi cả cách thả gốc nên sau bước 3 |
| 5 | **Kéo 2–3 có vai** (B3) và **kéo rồi kích** (C5), **bồi sau hụt** (C6) | 2, 4 | dễ tự dính nhất: làm khi cửa an toàn đã quen với lịch mới |
| 6 | **Sổ đồ quyết bào / giết** (C7, E1) | nền tảng đếm đồ | cần agent kia xong phần đếm |
| 7 | **Cửa sổ:** khiên địch (D2), ô đáp Lò xo (D4), địch đang kéo bom (D5), rơi thú (D1), hết suất bom (D8) | 1, 2, Đ3, Đ7, Đ8 | mỗi cái nhỏ, độc lập, bật từng cái |
| 8 | **Thả gốc theo thế vây** (A4), gieo lại sau tia (D9), điểm nhịp (E2), giữ cửa (E4) | 3, 4 | đổi chỗ thả gốc từng làm lùi: để sau, so bằng công tắc |
| 9 | **Đo phản xạ + thói quen theo người** (C3, phần 5 của C2) | đánh người | chỉ có mẫu khi đi rank / đánh với người |
| 10 | Bom tàng hình (E3), đá bom (E5) | 9 | chỉ có ích và chỉ kiểm được với người |

### Phải đo trước (gom từ các mục)

| Mã | Đo gì | Cách đo | Cho mục |
|---|---|---|---|
| Đ1 | Vị trí địch mình đọc (x2, y2) chậm bao nhiêu so với vị trí thật | 2 bot cùng máy, cùng đồng hồ: so (x, y) của B trong game B với (x2, y2) của B trong game A | A1, C1, C3 |
| Đ2 | Hộp trúng của người khác; tia chấm theo vị trí trên máy nào | B đứng yên ở các mép (lệch ngang 13–17 px, xuống 5–8 px, lên 27–31 px), A cho nổ | A1, A3, C1 |
| Đ3 | Rơi thú: đứng yên bao lâu; tia cũ có nhốt không; cờ trong bộ nhớ | 2 bot, B cưỡi thú, 20 lần | D1 |
| Đ4 | Phi tiêu: trễ theo 2–10 ô (mỗi mốc ≥ 5 lần); ném khi lệch xuống 7–11 px có trúng không; trúng bom địch có nổ không | 2 bot / phòng 1 máy Rất dễ | C4, B4, D5 |
| Đ5 | Bóng điều khiển đặt ở góc dưới ô rồi Space ngay: tổng trễ, mình có dính không | phòng 1 máy Rất dễ, còn khiên tự động | C4, C5 |
| Đ6 | Đinh đặt lên bom có sẵn: tỉ lệ nổ theo tuổi bom và lệch tâm (đang 6 / 9) | như Đ5 | C5 |
| Đ7 | Khiên của người khác: đọc loại + giờ bật; hết khiên trong tia thì dính | 2 bot | D2 |
| Đ8 | Lò xo của người khác: đọc lúc bay, hướng; dính ở ô đáp còn tia | 2 bot | D4 |
| Đ9 | Bom vừa hiện có chặn ngay người đang vắt vào ô đó không; người đá được bóng thì sao | 2 bot | A2, B3 |
| Đ10 | Quả hiện bao lâu trước nổ thì còn nổ cùng (dải 0,10–0,25 s, 20 mẫu) | phòng 1 máy Rất dễ | B1, B2, B3 |
| Đ11 | Tầm bom của người khác: `pw` có đúng khi Radar bật | 2 bot | B4, D5 |
| Đ12 | Phản xạ người thật theo tình huống (C3) | trận đánh người | C1, C3 |
| Đ13 | Hai món bấm sát nhau tối thiểu bao lâu thì game nhận | phòng 1 máy Rất dễ | C6 |
| Đ14 | Thời gian tính bản đồ thoát: p99 | phát lại | A1 |

---

## 4. Câu hỏi cho người dùng

Chỉ hỏi điều cần bạn quyết hoặc chỉ bạn biết. Đáp án khuyên để đầu; câu hỏi về luật game thì không có đáp án khuyên.

**1. Đánh rank 1 đấu 1, hết giờ mà chưa ai chết thì tính sao?**
- A. Hoà.
- B. Có luật phân thắng thua (ví dụ ai bị nhốt ít hơn).
- C. Không nhớ rõ.

**2. Người đánh rank thường có những đồ cứu nào lúc vào trận?**
- A. 2 khiên tự động + 1 Kim + pet.
- B. 1 Kim + pet, không có khiên tự động.
- C. Tuỳ người, không đoán trước được.

**3. Địch còn khiên tự động hoặc còn Kim (trúng cũng chưa chết). Bot dùng gì để bào?**
- A. (Khuyên) Chủ yếu bom thường nối sát và bịt lối; Đinh để dành cho lúc trúng là chết; Phi tiêu và Bóng điều khiển chỉ bấm khi tính ra gần chắc trúng.
- B. Món nào tính ra trúng là bấm luôn, không để dành món nào.
- C. Không dùng món nào cho tới khi địch hết Kim.

**4. Bom đặt lúc đang bật Bóng tàng hình: người thật có nhìn thấy không?**
- A. Gần như không thấy, rất dễ dính.
- B. Thấy mờ mờ, người giỏi vẫn né được.
- C. Không rõ.
(Nếu A: đáng mua lại và dùng mỗi trận khi đánh người.)

**5. Hộp Bóng điều khiển vừa hiện ra gần mình thì người giỏi thường làm gì?**
- A. Chạy ngay khỏi hàng và cột của nó.
- B. Phần lớn không kịp để ý.
- C. Tuỳ trình độ.
(Câu này quyết bot tính "địch được báo trước" từ lúc hộp hiện hay từ lúc bấm nổ.)

**6. Bom của địch vừa đặt, họ còn đứng gần: bot cho nó nổ sớm (nối bom mình vào, hoặc ném Phi tiêu vào) thường xuyên hay thỉnh thoảng?**
- A. (Khuyên) Coi như bom mình: cứ tính ra trúng là làm.
- B. Chỉ nối bom thường vào; Phi tiêu thì vẫn chủ yếu bắn bom mình.
- C. Thỉnh thoảng thôi, tập trung bom mình.

**7. Địch rơi thú rồi đứng yên: theo kinh nghiệm của bạn khoảng bao lâu?**
- A. Rất ngắn, dưới nửa giây.
- B. Khoảng 1 giây.
- C. Lâu hơn 1 giây.
- D. Không nhớ, cứ đo.

**8. Số phản xạ 0,15 giây cần mẫu người thật. Lấy mẫu đầu tiên từ đâu?**
- A. (Khuyên) Bạn tự đánh với bot 3–5 trận trong phòng khoá trước khi cho đi rank.
- B. Không cần, cho đi rank luôn rồi bot tự đo dần.
- C. Nhờ một người khác đánh với bot.
