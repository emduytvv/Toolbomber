# Tư duy lại nửa ô: ĐI + NÉ + HẸN NỐI (việc A) · 22/12/2026

Trạng thái: **đề xuất, chưa code, chờ người dùng duyệt.** Đề bài: `tai_lieu/de_bai/agent_tu_duy_nua_o.md`. Phần đánh từ nửa ô ở `tu_duy_nua_o_danh.md`.
Nhãn: **[ĐO]** đo từ bản ghi · **[THỬ]** chạy thử luật mới trong trận giả dựng từ bản ghi (não tự lái mình; máy và bom máy đi đúng bản ghi, không phản ứng; tắt mọi đồ cứu) · **[CODE]** đọc từ code · **[SUY]** suy luận.
Từ dùng: **khe cột** = thân vắt giữa hai cột · **khe hàng** = thân thấp xuống, vắt giữa hai hàng · **góc** = lệch cả hai · **dư** = số giây còn thừa trước khi đường đang chạy bị nổ.

## 1. Tóm tắt
- **Sai ở gốc:** não coi giữa ô là chỗ đứng, nửa ô là phần xin thêm. Nên đảo lại: **khe là chỗ đứng, giữa ô là ngoại lệ**.
- Hai gốc chặn đề bài nêu đều đúng hướng. Hẹn nối bỏ trước quả 1 tới 84 %, nhưng lô 21–23 cũng 77–81 %, không phải lỗi mới. Có thêm gốc thứ ba: thước an toàn của não từ chối đúng cái điểm não nhắm tới.
- **Câu "địch phải chiếm 2 ô mới dame được" đúng khi tia chạy song song với khe.** Tia cắt ngang khe thì một tia là dính, nên phải đổi thế theo tia.
- **Sáu luật** (mục 4): khe là chỗ đứng · tia tính theo giờ thân ở đó · dư mỏng thì chạy thẳng · không vào khe về phía đang cháy · hẹn nối chỉ lái thân khi thật sự đi nối · đường bằng nhau thì lấy đường có khe.
- **Trận giả, 285 cảnh của 11 trận: nửa ô 30 % → 57 %**, không thêm lần dính hay hết đường nào ở các cảnh đó, nhịp não vẫn dưới 9 ms (p99) [THỬ].
- **Chưa tới 75 %.** Chặn lớn nhất còn lại là đổi hướng quá nhiều (khoảng 7,5 lần mỗi giây) và thùng / bom chặn cả hai bên. Trận thật ước 50–57 % [SUY].
- **Cái giá phải canh:** số lần trúng máy trong trận giả giảm 227 → 189 (−17 %). Nối gần như không đổi.

## 2. Hiện não nghĩ thế nào, sai ở đâu
**Cách nghĩ hiện nay:** tìm đường qua giữa các ô → rồi mới hỏi "có được lệch không" → qua khoảng mười lý do từ chối → chỉ cần một lý do là về giữa ô. Nửa ô là phần thưởng xin thêm, không phải chỗ đứng gốc.

**Kiểm lại hai gốc chặn mà đề bài nêu: cả hai ĐÚNG về hướng, cần sửa ba chi tiết.**
1. *Hẹn nối ảo: đúng.* Lô 24 có 304 hẹn kết thúc, 255 (84 %) bỏ trước quả 1 [ĐO bản ghi thật].
   - Nhưng lô 21, 22, 23 cũng 77 %, 80 %, 81 %. Vậy đây là nếp sẵn có, không phải lỗi mới của lô 24.
   - Có hẹn mà chưa bấm quả 1 chiếm 39,5 % pha đánh. Trong đó **31,3 % là lúc não đang làm việc KHÁC**, chỉ 8,2 % là đang thật sự đi nối [ĐO phát lại].
2. *Nhìn quá xa: đúng, nhưng con số 101 / 113 s là trần dễ dãi.* Phép đo cũ chỉ hỏi "hai ô có cùng cháy không", chưa đặt thân vào làn. Tôi đo lại bằng thân thật và giờ thật:
   nhóm bỏ vì tia (`hai_tia` + `lich_no`) 61 s thì khoảng 50 s (81 %) vẫn đi nửa ô được [ĐO phát lại].
   Dịch cả quỹ đạo sang làn rồi so với tia thật, 6 trận: 4 chỗ dính thêm mà đi giữa thì không, trong 306 s. Hai chỗ là bom bị kích nổ sớm; hai chỗ kia chưa rõ nguyên nhân [ĐO].
3. *Gốc thứ ba, đề bài chưa nêu: thước của não từ chối đúng chỗ não nhắm tới.* Não nhắm lệch ngang 17 px, lệch xuống 8,5 px. Thước an toàn cộng sai số 4 px mọi phía. Kết quả [CODE, tính bằng đúng công thức]:

| Đứng ở | Tia chạy ở | Game | Thước của não |
|---|---|---|---|
| khe cột 17 px | cột mình | không dính | **từ chối** |
| khe hàng 8,5 px | hàng mình | không dính | **từ chối** |
| khe hàng 8,5 px | hàng dưới | không dính | **từ chối** |

   Tức đứng đúng chỗ não chọn thì hễ có tia là não bỏ chỗ đó. Các luật vá (`mot_cot`, `mot_hang`, `dy_san`) sinh ra để chữa chuyện này.

**Ca thật, lô 24** [ĐO phát lại; giây trận]:
- *Hẹn ảo:* 153220 giây 100,5: đang múa từ H10C5 xuống H12C5, có hẹn nối ở H10C5 còn 1,5 s → **đi giữa ô suốt 1,0 s**.
  152551 giây 138,4: múa H9C5 → H11C8, hẹn còn 1,34 s → đi giữa ô 0,58 s.
- *Nhìn xa:* 152905 giây 153,6: lắc ở H12C6–C7 suốt **1,3 s** giữa ô vì tia còn **0,61 s nữa** mới tới. 153220 giây 96,9: đi dọc C3 suốt 1,06 s giữa ô vì hai cột bên nổ ở hai lúc cách nhau hơn 1 s.
- *Vật cản:* 153220 giây 134,0: đi H2C3 → H1C3 → H1C1 → H2C1 suốt 0,92 s, chỉ thử đúng một đường.

**Đổi hướng quá nhiều:** pha đánh ba trận có 2.945 lần đổi dọc ↔ ngang, khoảng **7,5 lần mỗi giây**; chỉ 25 % lần đổi mà thân đã nằm sẵn trên khe mới [ĐO]. Mỗi lần còn lại phải tốn ~0,05 s để vào khe.

## 3. Thế nào chịu được tia nào
**Câu của người dùng "địch phải chiếm 2 ô mới dame được": ĐÚNG khi tia chạy SONG SONG với khe.** Khe cột: địch phải thắp cả hai cột. Khe hàng: phải thắp cả hai hàng. **Tia cắt ngang khe thì một tia là dính.** Ví dụ đứng khe C5|C6 ở H7: bom trên C5 không trúng, bom trên C6 không trúng, nhưng một quả bất kỳ trên H7 quét tới là trúng.

Đo bằng tia thật ở 6 trận, 78.139 lượt "ô có tia mà ô đó đủ chỗ cho cả ba thế" [ĐO]. Đứng giữa ô thì dính 100 %.

| Thế | Dính nếu đứng chính xác | Dính nếu thân lệch 3 px (thực tế) |
|---|---|---|
| Khe cột, chọn phía tốt hơn | 44 % | **44 %** |
| Khe hàng, thấp 8,5 px (não đang nhắm) | 51 % | **100 %** |
| Khe hàng, thấp 11 px | 51 % | **51 %** |
| Góc, chọn phía tốt hơn | **20 %** | 52 % |
| Chọn thế tốt nhất theo từng lần tia | 11 % | **11 %** |

- **GÓC không phải thế gốc.** Trên giấy nó tốt nhất: chịu được mọi tia đơn, một quả bom chỉ trúng nếu nằm ngay trong bốn ô quanh góc hoặc có hai quả chéo nhau. Nhưng chiều dọc chỉ có 4,6 px để đứng (6,2–10,8),
  mà chạy ngang trên khe hàng thân đã trôi p90 5,6 px, p95 7,2 px [ĐO 222 quãng]. Bản trước nói dải lắc quá hẹp là đúng. Góc chỉ là **chỗ đi qua khi rẽ**, không phải chỗ đứng.
- **Khe cột là thế gốc.** Dải 10 px (lệch 15–25), chạy dọc trôi p95 3 px [ĐO 251 quãng].
- **Khe hàng dùng khi chạy ngang**, và nên thấp **11 px** thay cho 8,5: giữa dải chịu tia hàng mình (6,2–16), bom vẫn rơi đúng hàng. Điều kiện: **hàng dưới phải sạch lúc thân ở đó** (thấp 11 px mà hàng dưới cháy là dính); hàng dưới sắp cháy thì về giữa hoặc sang khe cột.
- Giá trị lớn nhất là **biết đổi thế theo tia**: 89 % lượt ô có tia vẫn có một thế không dính. Chỉ tia dọc hoặc chỉ tia ngang thì luôn có thế thoát (100 %); hai hướng cùng lúc thì 53 % [ĐO].

## 4. Nên nghĩ thế nào: sáu luật
**Luật 1 · Khe là chỗ đứng, giữa ô là ngoại lệ.** Chạy dọc / đứng chờ thì ở khe cột; chạy ngang thì ở khe hàng (thấp 11 px); rẽ ngay tại góc, không về giữa ô.
Ví dụ H5C3 → H8C7: chạy ngang trong khe H5|H6, tới khe C7|C8 thì xuống luôn, không dừng ở giữa H5C7.

**Luật 2 · Tia tính theo giờ thân ở đó.** Chỉ hỏi một câu: "lúc thân ở chỗ này, tia nào đang có, cộng lại có đủ dính không?". Bỏ cửa sổ 0,6 s / 1,0 s.
Có một điều đơn giản đi kèm: **ô mình sạch thì khe cột của ô đó cũng sạch**, vì phần vắt sang ô bên chỉ 195–240 px², chưa đủ 316 [SUY, tính bằng công thức game].
Ví dụ: chạy C3 từ H3 lên H7 mất 0,5 s, C4 nổ sau 0,9 s → cứ ở khe C3|C4, tới lúc nổ đã qua rồi.

**Luật 3 · Dư mỏng thì chạy thẳng, không chỉnh khe.** Ô đang đứng sắp nổ mà dư dưới ~0,3 s: đang ở khe thì chạy tiếp trên khe, đang ở giữa thì chạy giữa. Không vào khe mới.
Đây là luật sửa đúng hai lần hỏng cũ (mục 6).

**Luật 4 · Không vào khe về phía đang cháy; một thước cho cả chọn lẫn bấm.** Đổi phím thân còn trôi tới 9 px. Phía đó đang có tia thì chọn khe bên kia; không có thì giữa ô.
Hiện chỗ chọn và chỗ bấm dùng hai thước: chọn xong bị chặn nên bot đứng khựng (thử ở 085603 giây 54,3: khựng 0,25 s rồi hết đường) [THỬ].

**Luật 5 · Hẹn nối chỉ lái thân khi não đang thật sự ĐI NỐI.** Đang múa, chờ, nhặt thì hẹn chỉ được tính điểm "có quay lại kịp không", không kéo thân về giữa ô.
Khi đang đi nối: vẫn đi khe; chỉ đi giữa nếu vào khe (~0,05 s) làm trễ giờ bấm.
Ví dụ: hẹn ở H10C5 còn 1,5 s, đang múa xuống H12 → đi khe bình thường.

**Luật 6 · Các đường NGẮN NHẤT bằng nhau thì lấy đường có khe** (người dùng chốt ~21:10). Đích và số ô không đổi. Mọi đường ngắn nhất đều sát thùng / bom thì đoạn đó đi giữa ô, qua rồi về khe ngay.
Ví dụ H2C3 → H4C5, có thùng ở H1C4, H3C4: đi xuống C3 trước rồi mới sang ngang, thay vì chạy ngang H2 sát thùng.

### Hẹn nối: vì sao bỏ nhiều, có nên lập ít hơn không
- Lý do bỏ trước quả 1, lô 24: **hết mục tiêu 148 (58 %)**, rút 45, việc khác chen 21, lỡ giờ 21, còn lại 20 [ĐO]. Tức là hẹn lập theo chỗ địch đứng bây giờ, tới lúc bấm địch đã đi.
- Hẹn càng xa càng ảo. Lập khi còn trên 1 s thì cuối cùng chỉ 3–6 % bấm được quả 1 ở lô 24, 4–13 % ở lô 21. Khi còn 0,3 s mà hẹn còn sống: 17 % và 33 % [ĐO phát lại, quỹ đạo cố định nên chỉ xem chiều hướng].
- **Không cần cấm lập hẹn sớm.** Hẹn sớm rẻ và giúp não ở gần gốc. Cái sai là để nó lái thân. Luật 5 đủ; đặt thêm ngưỡng "chắc bao nhiêu mới hẹn" là thêm một số phải vặn.

### Đường theo ô rồi mới lệch: còn đúng không?
**Còn đúng cho việc chọn đích và giờ tới, sai ở chỗ chọn đường.** Không cần tìm đường trên mạng điểm nửa ô.
- Vật cản, lô 24, 47,5 s não bỏ vì `het_lan` / `cho_hep` [ĐO]:

| Trường hợp | Giây | Phần |
|---|---|---|
| (a) ngay ô đó vẫn có khe (bên kia, hoặc não đòi trống xa quá) | 20,7 | 44 % |
| (b) đường khác cùng độ dài có khe suốt (5,0) hoặc bớt đoạn hẹp (1,7) | 6,7 | 14 % |
| (d) mọi đường ngắn nhất đều bị chặn: được đi giữa | 20,1 | 42 % |

- Cách làm đơn giản: tìm đường như cũ → có đích và số bước → trong các đường **cùng số bước** tới đích đó, đếm bước không có khe, lấy đường ít nhất; bằng nhau thì giữ hướng đang chạy. Mỗi ô vẫn kiểm theo giờ nổ. Chỉ quét vùng nhỏ giữa mình và đích, một lần mỗi nhịp.
- Thử trong trận giả [THỬ]: luật này đổi đường ở ~5 % số nhịp, nhịp não không chậm thêm. **Nhưng không thấy % tăng**: lô 24 từ 61,4 xuống 60,4, lô 21 từ 57,2 lên 57,9 (trong mức nhiễu).
  Lần thử đầu lô 24 còn thêm 2 lần hết đường. Cho đổi đường chỉ khi ô đang đứng sạch hoặc dư ≥ 0,3 s, cùng với khe hàng 11 px, thì không còn. Tôi chưa lần vết hai lần đó, nên chưa chắc nguyên nhân.
- Vậy luật 6 đúng ý người dùng, nhưng làm **sau cùng** và đừng trông nó kéo %.

## 5. Đưa % lên bao nhiêu, có tới 75 % không
Trận giả, cùng cảnh, cùng thước dòng 0 [THỬ; mỗi cảnh 5 s, từ giây 40]:

| Nhóm trận (số cảnh) | Nửa ô: hiện tại → đủ 6 luật | Dính | Hết đường | Quả nối được bấm | Vòng nối đủ 2 quả | Trúng máy |
|---|---|---|---|---|---|---|
| Lô 24 (79) | 33,0 → **59,8 %** | 0 → 0 | 1 → 1 | 15 → 21 % | 11 → 15 | 55 → 36 |
| Lô 21 (76) | 30,7 → **57,9 %** | 0 → 0 | 0 → 0 | 31 → 28 % | 21 → 19 | 55 → 42 |
| Lô 22 + 23 (79) | 25,8 → **54,1 %** | 0 → 0 | 1 → 1 | 35 → 31 % | 21 → 18 | 77 → 70 |
| 060434 + 060749 (51) | 29,5 → **58,6 %** | 0 → 0 | 0 → 0 | 30 → 26 % | 16 → 14 | 40 → 41 |
| **Cả 285 cảnh** | **~30 → ~57 %** | 0 → 0 | 2 → 2 | 27 → 27 % | 69 → 66 | **227 → 189** |

"Quả nối được bấm" = số hẹn nối bấm được quả 1 / tổng hẹn đã kết thúc. Hai lần hết đường trùng đúng giây với bản hiện tại (152905 giây 95,2 và 125856 giây 91,2).
Nhịp não chậm nhất (p99): 7,2–8,7 ms, bản hiện tại 7,4–8,6 ms đo ở lô 24.

**Từng luật đóng góp bao nhiêu (lô 24)** [THỬ]:

| Bật | Nửa ô |
|---|---|
| Hiện tại | 33,0 % |
| Chỉ luật 2 (tia theo giờ thân) | 46,4 % (+13) |
| Chỉ luật 5 (hẹn nối) | 42,8 % (+10) |
| Luật 2 + 5 | 61,4 % (+28, hai cái chặn chồng lên nhau nên cộng hơn từng cái) |
| Thêm luật 3 (dư mỏng chạy thẳng) | 59,5 % (−2, đổi lấy an toàn) |
| Thêm luật 4 (một thước) | 61,4 % (+2) |
| Thêm luật 6 + khe hàng 11 px | 59,8 % (chênh trong mức nhiễu; hai cái này không kéo %) |

Luật 1 không đo riêng được: nó là kết quả của các luật kia.

**Không tới 75 %.** Phần còn đi giữa ô ở lô 24, tính trên cả pha đánh [THỬ, bản đủ luật]:
- 10,0 %: đang trên đường VÀO khe, do đổi hướng liên tục. Đây là chặn lớn nhất.
- 8,9 %: thùng / bom chặn khe. Phần nào là trường hợp đặc biệt thì được bỏ khỏi mẫu số.
- 3,1 % phía đó đang cháy; 3,1 % dư mỏng. Hai phần này là an toàn, không nên đòi.
- 2,2 % sát giờ bấm quả nối; 2,1 % + 0,9 % đứng canh ở ô nối / ô bắn (việc B).
- Còn lại là các lý do nhỏ.

Nếu coi hết phần thùng / bom là đặc biệt thì được ~66 % (trần). Bỏ thêm được cả 10 % "đang vào khe" thì mới ~76 % [SUY]. Vậy **muốn tới 75 % phải giảm số lần đổi hướng**, sáu luật này chưa đủ.
Trận thật thường thấp hơn trận giả (lô 24: thật 28,6, giả 33,0), nên ước **50–57 %** ở trận thật [SUY].

## 6. BỎ được gì, GIỮ gì
**Bỏ (thay bằng luật 2, 3, 4):** cửa sổ 0,6 / 1,0 s; `hai_tia`, `lich_no` kiểu cũ; `tia_that`, `tia_gan`, `het_gan`; `mot_cot`, `mot_hang`; `dy_san`; giới hạn px đi thêm lúc sạch.
**Bỏ (thay bằng luật 5):** `noi_giua` và `co_vong` khi không đi nối; `noi_du`, `re_lan`, `ve_noi`.
**Giữ nguyên:**
- Ngưỡng dính 316 của game; hai cột / hai hàng cùng cháy là dính.
- Biên giờ nổ và nổ lây trong lịch tia; cửa duyệt hướng đi; kiểm trượt làn; quét phím cuối.
- Pha farm như cũ; tốc vừa đổi hoặc nhịp đọc dài thì không vào khe mới; ô có món cần nhặt thì về giữa cột.
- Đinh, ném, kíp, chạm, khoan: việc B lo.

**Hai lần hỏng cũ, chạy lại đúng cảnh** [THỬ]:
- **060749 giây 152.** Luật 2 + 5 mà thiếu luật 3 thì **dính lại**, trễ phím 2 nhịp: đang chạy khỏi H9C14 với dư 0,11 s, não vừa chạy vừa chỉnh sang khe, đổi hướng 7 lần trong 0,1 s, dư còn 0,02 s, máy thả bom chặn đầu. Thêm luật 3 thì hết.
  Lần dính 156,288 (trễ 1 nhịp) là ca khác: đang lao tới chạm Ghost, thân ở **giữa ô** cạnh bom sắp nổ. Bản hiện tại cũng dính đúng chỗ đó khi bắt đầu lệch nửa giây, nên đây là lỗi của việc "chạm", sửa riêng.
- **060434.** Thiếu luật 3: hết đường giây 142,83. Có luật 3: hết.
- **Lưới rộng hơn quanh cảnh 060749:** 7 giây bắt đầu (150–154) × trễ phím 1, 2, 3 nhịp = 21 lần chạy mỗi bản [THỬ]. Bản hiện tại dính **7/21**, đủ sáu luật dính **4/21**, bỏ luật 6 và khe 11 px dính 3/21.
  Mọi lần dính đều đang làm việc "chạm Ghost". Lần dính 153,46 của luật cửa sổ cũ không quay lại. Riêng đúng cảnh giây 152 trễ 3 nhịp thì bản hiện tại sạch còn bản đủ luật dính: vẫn là ca "chạm" đó.
- Mẫu này nhỏ và chỉ quanh một cảnh: đủ để nói "không thấy tệ hơn", chưa đủ để nói "an toàn hơn".

## 7. Rủi ro và cách kiểm rẻ nhất
1. **Trận giả dễ hơn trận thật.** Máy không phản ứng, không mô phỏng trượt làn. Số % chỉ để so hai bản.
2. **Đánh có thể nhẹ đi.** Trận giả: trúng máy 227 → 189 lần (−17 %), giảm rõ ở lô 24 (55 → 36) và lô 21 (55 → 42), gần như không đổi ở hai nhóm kia. Quả nối cuối bấm sát giờ 61 → 58 %, vòng đủ 2 quả 69 → 66. Máy trong trận giả không phản ứng nên chưa biết trận thật giảm bao nhiêu; chưa rõ vì sao giảm. Phải có dòng này trong thước lô.
3. **Khe hàng 11 px sát ranh bom hơn** (16 px): trôi quá tay thì bom rơi hàng dưới. Cửa bấm bom hiện có phải giữ.
4. **Bom máy bị kích nổ sớm** thì không lịch nào biết trước; khe không an toàn hơn giữa ô ở ca đó.

Kiểm theo thứ tự rẻ → đắt: (1) ba cảnh 060749 giây 152 với trễ phím 1, 2, 3 và 060434; (2) bàn tay: 6 ca cũ viết theo luật cửa sổ phải viết lại theo giờ; (3) trận giả 11 trận như bảng trên; (4) lô 3–4 trận thật xen kẽ với bản hiện tại trên cùng máy.

## 8. Thứ tự làm
1. Luật 2 + 3 + 4 cùng lúc (một thước, một chỗ hỏi). Làm rời luật 2 thì dính như lần trước.
2. Luật 5. Chỉ vài dòng, nhưng làm sau bước 1 vì riêng nó chỉ thêm ~10 điểm.
3. Khe hàng 11 px.
4. Luật 6.
5. Giảm số lần đổi hướng (đang 7,5 lần mỗi giây): cần phân tích riêng, chưa có đề xuất.

## 9. Thước chấm: đề xuất (không tự sửa)
Dòng 0 của `cham/do_buoc2.py` đang bỏ mọi lúc sát vật cản khỏi mẫu số. Theo luật mới:
- Chỉ bỏ khi **mọi đường ngắn nhất tới đích đều không có khe**, hoặc hai ô cùng cháy.
- Có khe ngay ô đó (a) hoặc đường cùng độ dài có khe (b) mà đi giữa: tính là lỗi.
- Lô 24: phải thêm 18,2 s đang bị bỏ oan, và bớt 20,1 s "được đi giữa" đang bị tính → 109,5 / 379,4 s = **28,9 %** so với 28,6 % hiện nay [ĐO, ước]. Con số gần như không đổi.
- Thước cần đích của não ở từng lúc (`qd` trong bản ghi có, nhưng ghi thưa) nên phần (b) chỉ gần đúng.

## 10. Câu hỏi cho người dùng
1. **Lúc múa chờ trên khe mà không bị đe doạ, nên chạy kiểu nào?** (não đang đổi hướng ~7,5 lần mỗi giây; đây là chỗ quyết định có tới 75 % không)
   (a) Chạy quãng dài hơn, ít nhất 1 ô rồi mới đổi, vẫn giữ phím hướng — **khuyên**. (b) Giữ lắc nhanh như bây giờ cho khó đoán, chấp nhận % thấp hơn. (c) Quãng dài khi địch xa, lắc nhanh khi địch trong ~3 ô.
2. **Đang ở giữa ô, ô sắp nổ, chỉ dư dưới ~0,3 s: chạy thế nào?**
   (a) Chạy thẳng ra giữa ô, thoát rồi mới vào khe — **khuyên** (đã thử: cố vào khe là dính lại ca cũ). (b) Vẫn cố vào khe.
3. **Đang đứng khe cột, sắp có cả tia dọc lẫn tia ngang (khe cột không chịu được tia ngang):**
   (a) Đủ giờ thì đổi sang thế chịu được ngay tại đó, không có thế nào thì rời ô — **khuyên**. (b) Luôn rời ô cho chắc. (c) Luôn ở lại đổi thế, chỉ rời khi hết cách.

## 11. Chỗ code phải đổi
| Luật | File : hàm | Đổi gì |
|---|---|---|
| 2 | `nao_pro/duong_nc.py` : `lan_doc_diem`, `lan_ngang_diem`, `diem_dung` | thay `_vet_lan` / `_vet_gio` / `_cung_luc` / `mot_lan` bằng một hàm: đi từng 4 px, cộng diện tích với tia có mặt lúc đó (lịch `san.khoang`), xê 1,5 px trục lệch, so 316. Gần giống `San.doan` nhưng không dùng `o_trung` |
| 2 | như trên | khe chỉ đòi trống ở ô đang đứng + ô kế |
| 3 | như trên + `NaoPro._huong_diem` | truyền dư `kq.du(dich)`; chưa sạch và phải căn: đòi dư ≥ giờ vào khe + 0,3 s; đã trên khe thì không đòi |
| 4 | như trên | thử thêm điểm quá đà 9 px (`tre_p95`) khi vào khe, để không trái với `quet_phim` trong `_diem_chot_huong` |
| 5 | `NaoPro._huong_diem`, `_tra_vong` | việc khác `noi` thì bỏ qua `self.kh`; việc `noi`: giờ bấm − giờ tới mép ô nối ≥ giờ vào khe + 0,03 s. Bỏ `tre_viec` |
| 1 | `duong_nc.MAC_DINH["dy"]` | 8,5 → 11 |
| 6 | `NaoPro._huong0`, trước khi gọi `_huong_diem` | quét các đường cùng số bước (quy hoạch theo lớp), đổi `duong`; `San.tim` không đổi |

Script thử: `/private/tmp/claude-501/s/072625228524/scratchpad/viec_a/` (`khep_kin6.py` bản cuối, chạy `DYS=11 ... ca7`, luật vá trong bộ nhớ; `g152_luoi.txt` lưới 21 lần; `the_dung3.py` bảng thế đứng; `vat_can2.py` vật cản; `luat_gio.py` nhóm tia; `hen.py`, `hen2.py` hẹn nối; `vet152.py` lần theo ca). Thư mục tạm có thể bị dọn: muốn giữ thì chép vào dự án.

### Chưa làm được
- Chưa có trận thật nào. Mọi số [THỬ] là trận giả: máy không phản ứng, không mô phỏng trượt làn.
- Chưa có cách giảm số lần đổi hướng (chặn lớn nhất), chưa biết giảm thì múa có dễ bị bắt bài hơn không.
- Chưa rõ vì sao trúng máy giảm 17 %.
- Chưa sửa được ca dính khi "chạm Ghost" (có ở cả bản hiện tại).
- Chưa chạy bàn tay `test_nao.py`; 6 ca cũ viết theo cửa sổ giây sẽ phải viết lại.
- Luật "đổi thế theo tia" lúc đứng chờ mới có số trên giấy (bảng mục 3), chưa thử trong trận giả.
- 2 trong 4 chỗ dính thêm ở phép dịch quỹ đạo (mục 2) chưa rõ nguyên nhân.
