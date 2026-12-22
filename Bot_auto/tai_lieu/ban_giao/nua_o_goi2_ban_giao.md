# Bàn giao gói 2: THẢ BOM + NỐI theo nửa ô (23/12/2026, agent Opus)

Đề: `tai_lieu/de_bai/agent_nua_o_goi2.md`. Nhánh `nua-o-goi2`, nền bot-auto 15e0b02 (gồm Đinh góc bd03e2f).
Mọi số là TRẬN GIẢ (máy đi theo bản ghi, không phản ứng, không trượt). Chưa có trận thật. Phép đo tự viết, CHƯA THẨM ĐỊNH.

## 1. Kết luận
- **Để TẮT cả bốn công tắc.** Đề nghị thử lô thật xen kẽ với BA cái bật cùng: `tron_diem` + `tha_khe` + `hen_chac`. `ra_chac` không nên bật.
- Ba cái cùng bật, ba mốc giờ gộp (458 cảnh, đúng bản nộp): vòng đủ 2 quả 93 → 131 (z +3,0); quả cuối ≤ 0,35 s 144 / 250 → 200 / 307; hết đường 6 → 4; dính 0 → 0; trúng máy 347 → 377 (z +1,5, trong nhiễu).
- Vì sao chưa bật: tiêu chuẩn là lợi rõ ở cả hai mốc giờ. Mốc 0 và +1 s rõ (z +2,5; +2,3), mốc +2,05 s cùng chiều nhưng trong nhiễu (34 → 40, z +0,7).
- Đi nửa ô KHÔNG tăng (31,1 → 30,6 %). Gói này sửa phần nối, không sửa phần đi.
- `tha_khe` không được bật một mình (vòng 66 → 50). Trong bộ ba nó cũng chưa chứng minh được phần góp riêng (mục 4).

## 2. Việc 0: chẩn đoán
**a. Vòng 2 quả đứt sau quả 1 (lô 24 thật: 28 / 38).**
- 25 / 28 lần là cửa hết chỗ trốn: `khong_co_o_tru` 11, `cua_khong_cho_qua_ke` 8, `o_ke_het_loi` 1, `rut` vì dư < 0,05 s 5. Còn lại 1 mất mục tiêu, 1 sát ranh, 1 quá muộn.
- Gốc 1, cửa chỉ biết trốn vào ô sạch và tính đường qua TÂM ô: đang ở khe thì tốn thêm ~10 px, thoát chéo ~41 px thay vì 12–18 px.
- Gốc 2, lịch chừa thiếu giờ: từ quả 1 tới lúc bấm được quả 2 thật mất 0,12–0,24 s, lịch chỉ chừa ~0,145 s. Tới nơi thì gốc còn 0,33–0,38 s, cửa cũ đòi ~0,38 s.
- Gốc 3, giữa hai quả não còn làm việc khác: căn về giữa làn mất ~40 ms (152905 giây 111,62), `_rut_chac` đổi đường (152905 giây 155,45), bỏ đi nhặt món (152551 giây 62,06).
- Phần không cứu được: địch rời vùng quả 2. Soi 20 vòng còn đứt ở bản v3 thì 13 vòng chủ yếu bị bác `mat_muc_tieu` trong lúc chờ.

**Hẹn bỏ trước quả 1.** Lô 24: 126 / 213 hẹn hai quả bỏ trước quả 1 vì `khong_muc_tieu`; 112 trong 126 là hẹn nhận lúc điểm chỉ ~0,05–0,15, mức nhận là 0,08. Tức phần lớn là hẹn yếu, dao động quanh mức nhận. Tách "địch đi thật" với "điểm dao động": xem mục 6.

**b. Vì sao `gio_than` + `hen_khi_noi` làm nối tụt.** Đọc lại số gói 1 (mốc +2,05 s, 149 cảnh): hẹn bấm được quả 1 92 → 83, nhưng vòng đủ 2 quả 34 → 20, tức mất chủ yếu SAU quả 1 (`dung_keo` 34 → 41).
- Nghi "bác `sat_ranh`" chỉ đúng một phần: trên đường 2.295 → 2.569 nhịp, tại đích lại giảm 990 → 833.
- Hợp với gốc 1: thân tới ô nối ở khe nhiều hơn, cửa tính từ khe về tâm nên dư ít hơn. Đây là suy luận từ số, chưa tách bằng phép thử riêng. Ở mốc 0 không thấy tụt (32 → 32), nên một phần là nhiễu.

**c. Các ca hết đường.**
| Ca | Nguyên nhân thấy được |
|---|---|
| 125856 g96,98 | Quả nối LẺ (`don`) bấm lúc dư 0,043 s, sau đó đường chỉ còn dư 0,01 s |
| 153220 g59,21 | Không do lối ra mỏng: thả lúc dư 0,29 s, 0,65 s sau máy thả sát bên |
| 152905 g97,91 | Quả 1 của dãy bấm muộn (gốc còn 0,48 s), quả 2 không kịp |
| 152905 g95,21 | Xảy ra 0,2 s sau khi cảnh bắt đầu: não chưa kịp quyết gì |
| 152551 g151,24 | Hết đường ngay sau khi máy thả ở (12,12); bật `ra_chac` vẫn bị |

## 3. Đã làm gì (bốn công tắc, khối `vong`)
- `tron_diem`: cửa quả nối và lúc trốn dùng CHUNG một phép hỏi chỗ trú theo điểm (`CuaPro.diem_tru`): lệch xuống, lệch ngang, ép tường, hoặc ô bên đi thẳng chữ L. Vùng đứng gồm cả lắc + trôi phải qua thước 256 / 316 tới khi tia tắt hẳn; máy thả thêm 1 quả thì xét lại trên sân đó.
  Quả cuối bấm theo đồng hồ: bom HIỆN khi gốc còn ~0,30 s, tính theo trễ mạng đang đo (mục 5). Dãy bấm sớm hơn (`som_kep` 0,03 + `som_day` 0,04 s). Đòn "thả lệch" cũ tắt khi bật cái này.
- `tha_khe`: bấm từ khe / góc khi thước `bom_chac` báo đúng ô; chạy thẳng giữa hai quả; đợi thì lắc dọc ở khe.
- `hen_chac`: hẹn đã nhận chỉ bỏ khi điểm < 0,03; đã bấm quả 1 thì làm xong quả 2 trước khi nhặt / múa.
- `ra_chac`: không thả khi dư < 0,15 s mà máy gần kịp bịt lối, hoặc dư < 0,055 s mà có máy trong 150 px. Áp cả quả nối lẻ.

## 4. Bảng số
Lô 24 + 21, hai mốc giờ 0 và +2,05 s, 304 cảnh. Ô ghi "mốc 0 / mốc +2,05 s". Vòng = đủ 2 quả. z ghép cặp theo cảnh, gộp hai mốc; |z| < 2 coi là nhiễu.

| Bật | Vòng | z vòng | Quả cuối ≤ 0,35 s | Lỡ giờ | Trúng | Hết đường | Dính | Nửa ô | Sạch → hết đường |
|---|---|---|---|---|---|---|---|---|---|
| Không (gốc) | 32 / 34 | | 47/82 / 52/86 | 28 / 22 | 122 / 98 | 1 / 2 | 0 | 31,1 % | |
| `tron_diem` | 36 / 37 | +0,8 | 57/101 / 54/87 | 34 / 24 | 118 / 111 | 2 / 1 | 0 | 30,3 % | 085603 g59,14 |
| `tha_khe` | 23 / 27 | −2,3 | 35/80 / 45/83 | 34 / 24 | 115 / 107 | 2 / 4 | 0 | 31,8 % | 153220 g64,09; 085916 g131,92 |
| `hen_chac` | 36 / 38 | +1,4 | 50/86 / 51/86 | 32 / 27 | 121 / 101 | 1 / 3 | 0 | 30,1 % | 085603 g126,49 |
| `ra_chac` | 25 / 29 | −3,2 | 37/76 / 45/84 | 28 / 24 | 112 / 103 | 1 / 3 | 0 | 31,5 % | 085603 g55,71 |
| `tron_diem` + `hen_chac` | 47 / 44 | +2,5 | 61/112 / 63/97 | 36 / 29 | 119 / 110 | 2 / 1 | 0 | 29,7 % | 085603 g59,14 |
| **ba công tắc** | **48 / 40** | +2,1 | 71/113 / 64/97 | 38 / 27 | 125 / 121 | 1 / 1 | 0 | 30,6 % | không |
| ba + `gio_than` + `hen_khi_noi` | 43 / 39 | +1,5 | 69/103 / 63/102 | 48 / 23 | 120 / 134 | 3 / 1 | 0 | 38,2 % | 153220 g126,18; 085603 g64,73 |

- Đủ bốn: CHƯA đo trên bản nộp. Bản v3 (giờ bấm khác): vòng 41 / 31, so với v3 ba công tắc 48 / 39.
- Mốc thứ ba +1 s (154 cảnh), gốc → ba công tắc: vòng 27 → 43 (z +2,3), quả cuối 45/82 → 65/97, lỡ giờ 37 → 48, trúng 127 → 131, hết đường 3 → 2 (thêm 152905 g95,22), gốc nối 36 → 32 %.
- 285 cảnh, 11 trận, mốc 0, gốc → ba công tắc: vòng 69 → 96 (z +3,1), quả cuối 104/170 → 152/225, lỡ giờ 56 → 83, trúng 251 → 271, gốc nối 27 → 38 %, hết đường 2 → 1, dính 0 → 0, nửa ô 29,7 → 30,2 %, không cảnh nào xấu đi.
  LƯU Ý: 6 trận lô 24 + 21 trong số này đo ở bản v4 (bấm khi gốc còn 0,38 s, bản nộp là 0,37 s ở mạng của bản ghi). Đo lại 6 trận đó ở bản nộp cho vòng 48 thay vì 53, nên con số 96 hơi cao, khoảng 91.
- `tha_khe` góp gì: có nó thì quả cuối ≤ 0,35 s 124/209 → 135/210, trúng 229 → 246, hết đường 3 → 2, nhưng vòng 91 → 88. Mọi chênh này đều nhỏ.
- `gio_than` + `hen_khi_noi` trên nền ba công tắc: nửa ô 30,6 → 38,2 % và nối KHÔNG còn sập (gói 1 ở mốc +2,05 s: 34 → 20; nay 39). Đổi lại hết đường 2 → 4, hai cảnh sạch thành hết đường. Chưa nên bật.

**Ca bắt buộc** (6 trận, 41 cảnh × 0 / ±50 ms = 123 lần; cảnh dài 7 s theo lời Codex):
| | Mốc chuẩn: dính / hết đường / sạch | Cả ±50 ms |
|---|---|---|
| Gốc | 0 / 4 / 37 | 1 / 11 / 111 |
| Ba công tắc | 0 / 3 / 38 | 0 / 7 / 116 |

Sạch → hết đường: 060749 từ giây 150 trễ phím 2 nhịp (g153,30: 0,1 s sau khi thả một gốc múa, không phải quả nối), 152905 từ giây 94,05 (g95,21: ngay đầu cảnh). Không ca nào sang dính. 7 lần từ hết đường / dính sang sạch.

**Nhịp não** (152905, một tiến trình, máy còn việc khác): p99 7,3 → 8,9 ms, p50 3,4 → 3,6 ms.
**Bàn tay**: xem mục 6.

## 5. Giờ bấm theo mạng
Đo từ bản ghi: khứ hồi giữa 36 ms (máy cũ), 11 ms (máy mới); Space → bom hiện giữa 68 và 45 ms (Claude chính đo). Hai điểm đó khớp "hiện ≈ 34 ms + khứ hồi"; mới có hai điểm nên là số ước.
| | Bấm khi gốc còn | Thôi bấm khi gốc còn dưới | Hiện lúc gốc còn (giữa) |
|---|---|---|---|
| Máy cũ | 0,370 s | 0,285 s | 0,30 s |
| Máy mới | 0,345 s | 0,28 s (chặn bởi `muon_nhat`) | 0,30 s |

Hiện MUỘN (99 ms ở máy mới) mà bấm đúng mốc thôi thì bom hiện lúc gốc còn 0,18 s, dưới mức 0,20 s: quả đó có thể không nổ cùng gốc (phí bom, không làm mình dính).
Biên an toàn của cửa vẫn dùng trễ máy chủ 86 ms ghim sẵn, KHÔNG hạ theo máy mới: dư ra ~50 ms, thiên về an toàn.

## 6. Còn lo, việc dở
- **Tách "địch đi thật" với "hẹn ảo"** (trận giả lô 24, code gốc, 127 lần bỏ vì `khong_muc_tieu`): lúc bỏ, điểm của CHÍNH vòng đó còn ≥ 0,08 ở 38 lần, 0,03–0,08 ở 55, < 0,03 ở 34. Chấm lại đúng giờ bấm (107 lần còn đo được): 59 lần lại ≥ 0,08, 37 lần < 0,03.
  Tức khoảng 1/3 là địch đi thật, hơn nửa là bỏ oan. `hen_chac` nhắm vào phần bỏ oan; bật một mình thì lợi còn trong nhiễu.
- Lỡ giờ tăng (ba mốc: 87 → 113): hẹn được giữ lâu hơn nên hết giờ thay vì "hết mục tiêu".
- Gốc múa nổ ít đi (637 → 597, z −2,7). Trúng máy không giảm, nhưng cần nhìn ở lô thật.
- Quả 1 của dãy bấm khi gốc còn < 0,50 s hầu như không xong quả 2 (bản v4: 1 / 6) và gây bí 152905 g97,91 ở v4. Nên thêm chốt; CHƯA làm.
- `du_ra` / `ra_chac` cần nghĩ lại: nó chặn quả đáng thả nhiều hơn chặn ca bí. Hai ca trong đề (153220 g59,21, 152551 g151,24) nó không cứu.
- Trận giả luôn trễ hiện 80 ms và bản ghi mang khứ hồi 36 ms. Mức 11 ms của máy mới CHƯA chạy trong trận giả, chỉ có ca bàn tay kiểm công thức.
- Trận giả không có trượt và trễ phím thật: thế góc lệch 15,5 px dựa nhiều vào thước ô bom. Lô đầu nên soi `pro_o_ngo` (bom rơi sai ô).
- Chưa Codex soi. Nên soi trước khi đánh: `diem_tru`, `_chon_tru`, và chỗ `_rut_chac` bị bỏ qua khi cửa vừa duyệt quả kế.

**Bàn tay.** Tắt hết: 344 đạt, 0 sai (có 10 ca mới; ở code gốc nhóm ca mới sai ngay từ ca đầu vì chưa có `SanDiem`). Ba công tắc BẬT: 338 đạt, 6 sai: 4 ca đòi đòn "thả lệch" cũ (`tron_diem` chủ ý tắt đòn này), 2 ca đòi về giữa ô khi còn < 0,4 s (`tha_khe` chủ ý bỏ luật này). Phân loại theo nội dung ca, chưa lần vết từng ca; không ca nào ghi dính.
**Tắt hết = y hệt nền**: mã băm chuỗi phím 2 trận (152551, 060434) + 6 cảnh kín mỗi trận trùng bot-auto. Bản nộp chạy lại 52 cảnh 153220 với ba công tắc bật: giống hệt bản đã đo (52 / 52).

## 7. Diff theo file
- `cua_pro.py`: `TRON`, `_vung_yen`, lớp `SanDiem`, `CuaPro._doan_diem`, `diem_tru`; `_san` gắn lớp khi `diem_bat`; `duyet_tai` thêm tham số `dung`.
- `vong_noi.py`: `_cua_diem`, `_bam_con`, `_han_bam`, `_ra_bi_khoa`, `_the_noi`, `_hoi_tai`, `_con_giu_the`, `_dung_noi`; sửa `_ke_hoach`, `_lich_hai`, `diem_cho_tha`, `_uv_noi`, `_dat_vong`.
- `nao_pro.py`: `_lac_khe`, `_thang_noi`, `_noi_tiep`, `_huong_diem_tru`, `_tron`; sửa `_chon`, `_rut_chac`, `_huong0`, `_huong_diem` (`ve_noi`), `_tim_tru`, `_them_tru`, `_chon_tru`, `_dat` (nhánh `don`, chỉ `ra_chac`), `_chen_duoc`.
- `thong_so_pro.json` khối `vong`; `kiem_pro.py` thêm `kiem_goi2_nua_o` (10 ca). KHÔNG đụng `mon/`, `nao/`, `lap_don.py`.
- Script đo: `do_dac/thu_nua_o/goi2/` (`ks3.py` = `ks2.py` + sự kiện vòng; `so.py` ghép cặp; `ca2`–`ca5.py` lần vết).

# LƯỢT SỬA (23/12/2026 ~06:20) sau bộ lọc 0425 + soi 1
Nhánh `nua-o-goi2-sua`. Bộ thử nay là BỐN công tắc: `tron_diem` + `tha_khe` + `hen_chac` + `bang_chac` (mới). Tất cả vẫn TẮT. Bảng và kết luận ở các mục trên là của bản CŨ (971c8dd), không dùng để quyết nữa.

## A. Ba ca của bộ lọc
| Ca | Công tắc gây | Gốc | Sửa |
|---|---|---|---|
| 232433 g94,94 bí, g95,05 dính | Không quy được cho một cái: `hen_chac` riêng thì bí, `tha_khe` riêng thì dính, `tron_diem` + `hen_chac` thì sạch | Lúc đó KHÔNG có vòng nối, không trốn ở điểm nửa ô. Não đang yên 1,2 s thì nhận đòn lẻ. Đòn lẻ chấm theo đường "trú chỗ khác, nổ xong quay lại" (dư 1,06 s) nhưng đi thật bằng đường sớm nhất, băng qua ô sắp nổ với dư 0,05 s; máy thả ở lối ra. Lỗi có sẵn trong nền | `bang_chac`: chỗ đứng còn yên > 0,6 s, có máy gần, thì không nhận việc phải băng qua ô sắp nổ với dư < 0,1 s, xét đúng đường sẽ đi |
| 232748 cảnh giây 62: bí g66,32, dính g66,65 | Bật đủ ba thì dính; bỏ `tha_khe` thì sạch (thử kèm `bang_chac`). Hai cặp còn lại chưa thử | Bấm quả 1 xong bước sang ô quả 2, ở đó lối trốn duy nhất là "túi lửa" (ô sạch, bốn phía cùng cháy), máy đứng cách 2 ô. Lúc bấm quả 1 vẫn còn lối khác dư 0,23 s | Hỏi cửa quả kế: mọi lối trốn đều là túi lửa có máy ≤ 140 px thì không đi tiếp (`_tui_lua`). Thêm: đã bấm quả 1 mà mất mục tiêu, dư < 0,15 s hoặc máy gần thì đi ngay |
| 060434 g29,81 (30 giây đầu) | Chỉ thử bật cả ba | Sân còn 43 thùng mà làm vòng nối trong hẻm | Mọi công tắc gói 2 chỉ có hiệu lực khi sân còn ≤ 14 thùng |

## B. Soi 1
1 (mức nhận quả cuối về 0,08), 2 (đưa phím đang giữ vào cửa), 3 (thử máy thả đòi dư ≥ 0,03, chỉ khi cửa đang hỏi cho quả nối), 4 (đè "rút đường chắc" / "rình" phải qua phép thử máy thả): đã làm.
Gợi ý: bỏ dòng né `_rut_chac` 0,3 s; `do_dang` không cộng khi đang có máy nhốt để chạm; `_bi_bit_cuoi` xét cả ô bên / dưới mà thân lấn sang; ngưỡng giữ điểm trú 0,02 → 0,05 s: đã làm, chưa đo riêng.

## C. Số (quả cuối điểm ≥ 0,08; nền → bản sửa)
| Mẫu | Vòng đủ 2 quả | Quả cuối ≤ 0,35 s | Gốc nối | Trúng | Dính | Lần hết đường |
|---|---|---|---|---|---|---|
| Mốc 0 (155 cảnh) | 32 → 46 (z +2,3) | 47/82 → 64/107 | 49/217 → 69/212 | 122 → 115 | 0 → 0 | 1 → 2 |
| Mốc +1 s (154) | 27 → 31 (+0,6) | 45/82 → 56/98 | 82/228 → 67/209 | 127 → 128 | 0 → 0 | 3 → 3 |
| Mốc +2,05 s (149) | 34 → 31 (−0,4) | 52/86 → 49/95 | 63/192 → 72/181 | 98 → 115 | 0 → 0 | 2 → 1 |
| **Ba mốc gộp (458)** | **93 → 108 (+1,3)** | 144/250 → 169/300 | 194/637 → 208/602 | 347 → 358 | 0 → 0 | 6 → 6 |
| Máy mới 013159, 014018, 040409, 041037 (105) | 19 → 21 (+0,4) | 36/69 → 39/82 | 53/141 → 65/142 | 94 → 107 | 0 → 0 | 1 → 0 |
| Bốn trận bộ lọc, lưới dời 1 s (188) | 35 → 43 (mọi điểm) | 48/83 → 64/122 | 70/224 → 97/223 | 137 → 169 | 0 → 0 | 3 → 3 |

- **Lợi về nối còn lại nằm trong nhiễu ở vòng đủ 2 quả.** Bản cũ cùng cách đếm là 93 → 119. Phần mất là giá của các chốt an toàn; chưa tách được chốt nào tốn nhất.
- Ba mốc: ba cảnh sạch → bí (153220 g137,36; 152905 g95,22; 085603 g54,59), ba cảnh bí → sạch. Chưa lần vết ba cảnh này.
- 187 cảnh đúng lưới bộ lọc: hết đường 0; **dính 1: 060749 cảnh giây 62, g65,92**. Bản ghi 20/12 không có Radar nên tầm bom 131 ghi là 0; não tính theo luật máy ra 2, `canh.py` lấy mặc định 8. Cho bàn dùng tầm 2 thì không dính. Tầm thật của quả đó chưa rõ. KHÔNG sửa `canh.py` (ngoài quyền): bộ lọc sẽ vẫn báo ca này.
- Nền trên lưới dời 1 s có hai cảnh hết đường (060434 g25,96; g41,52), bản sửa y hệt: "nền sạch" chỉ đúng trên lưới đã dùng để chỉnh.
- 30 giây đầu 060434: dính 0, hết đường 0.
- CHƯA chạy: diễn tập 40 lượt, bàn trễ, kiem_canh, từng công tắc riêng của bản sửa, nhịp p99.
- Tắt hết: bàn tay 347 đạt, 0 sai; mã băm 152551 + 060434 trùng nền. Bàn tay lúc BẬT chưa chạy lại trên bản sửa.
