# Chẩn đoán NỐI BOM tụt qua lô 21 → 24 (22/12/2026, agent Opus, chỉ đọc)

Script: `/private/tmp/claude-501/s/457364351353/scratchpad/agent_noi_chan/`: `rec.py`, `q1.py`–`q7.py` đọc bản ghi; `phat_noi.py` phát lại có hoãn;
`lane2.sh`–`lane6.sh` chạy `nao_pro/do/canh.py` (cảnh khép kín). Não lấy từ `git archive` (`cay_3e840e1`, `cay_69a8198`). Cây làm việc không dùng, không sửa.
Kết quả thô: `o_*.txt` (phát lại), `c_*.txt` (cảnh).

## 0. Tóm tắt
- **Khâu tụt = VÒNG 2 QUẢ**, ở cả hai bước. Vòng bắt đầu giảm 56 → 38 (`khong_muc_tieu` 82 → 126). Vòng đã bắt đầu ít xong hơn: 54 % → 26 % (bỏ sau quả 1 tăng 46 → 74 %).
  Gốc múa không ít đi (239 → 218). Giờ tới ô cũng không trễ: lỡ giờ 19 → 17, dư lúc bấm như cũ.
- **Quả cuối ≤ 0,35 s tụt chỉ là hệ quả cơ cấu.** Quả cuối của vòng 2 xong vẫn sát (93 → 80 %). Vòng 2 xong ít đi nên phần lớn quả cuối là k = 1, mà nhóm này vốn chỉ ~20 % sát.
- **Chưa tìm thấy công tắc nào gây ra.** Đã thử phát lại có hoãn, cảnh 3 s, cảnh 3 s có hoãn và cảnh 15 s. Không công tắc nào làm ít vòng một cách ổn định;
  tắt cả gói điểm nửa ô ở cảnh 15 s lô 24 vẫn chỉ 23 % gốc nối (mặc định 22 %, 69a8198 33 %).
  Não 3e840e1 so với 69a8198: phát lại ngang nhau; cảnh lô 21 não mới hơn; cảnh lô 24 ngang ở 3 s, kém ở 15 s, nhưng phần kém dồn vào 1 trận (152551).
  Tình huống trận đổi số nối tới ~45 %. Đây là thứ lớn nhất, nhưng chính nó lại sinh ra từ cả trận não đã chơi, nên không tách được bằng cảnh.
- **Ba lần hết đường của lô 24 đều xảy ra ngay sau một vòng 2 bỏ dở sau quả 1.** Trên cùng quỹ đạo, 69a8198 cũng khai hết đường đúng 3 giây đó.
  Có 2 gốc rẻ, sửa được mà không đụng nửa ô: quả 1 rơi sang ô quả 2, và nhận việc mới khi đường chỉ còn dư 0,03 s.

## 1. Bản ghi thật: khâu nào tụt

| Lô (não) | 21 (69a8198) | 22 (42370f0) | 23 (6e999b3) | 24 (3e840e1) |
|---|---|---|---|---|
| gốc múa có nổ / đã nối | 239 / 64 (26,8 %) | 181 / 39 (21,5 %) | 211 / 48 (22,7 %) | 218 / 33 (15,1 %) |
| quả múa pha đánh | 241 | 178 | 212 | 217 |
| vòng 2 quả: lên kế hoạch (pro_vong du=2) | 217 | 226 | 229 | 251 |
| vòng 2 quả: bấm quả 1 | 56 (26 % kế hoạch) | 43 (19 %) | 47 (21 %) | 38 (15 %) |
| vòng 2 quả: xong quả 2 | 30 (54 % đã bắt đầu) | 17 (40 %) | 15 (32 %) | 10 (26 %) |
| từng trận: xong 2 quả | 9 / 11 / 10 | 4 / 3 / 10 | 7 / 5 / 3 | 3 / 5 / 2 |
| vòng 1 quả bấm | 6 | 16 | 8 | 11 |
| vòng 2 bỏ trước quả 1: khong_muc_tieu / rut / lo_gio / chen | 82 / 38 / 19 / 9 | 93 / 51 / 21 / 9 | 94 / 47 / 19 / 9 | **126** / 40 / 17 / 18 |
| vòng 2 bỏ SAU quả 1 (tổng) | 26 / 56 = 46 % | 26 / 43 = 60 % | 32 / 47 = 68 % | 28 / 38 = **74 %** |
| · cua_khong_cho_qua_ke (ngay sau quả 1, ~5 ms) | 10 | 8 | 3 | 8 |
| · dung_keo / khong_co_o_tru (đã tới ô quả 2) | 10 | 10 | 20 | 11 |
| · rut (mọi bac) | 4 | 6 | 7 | 7 |
| lỡ giờ (lo_gio vòng 2 + vòng 1) | 19 + 2 | 21 + 2 | 19 + 7 | 17 + 4 |
| dư lúc bấm quả 1 / quả 2 (trung vị, s) | 0,184 / 0,059 | 0,178 / 0,063 | 0,187 / 0,060 | 0,181 / 0,065 |
| quả 1 → quả 2 (trung vị, s) | 0,129 | 0,125 | 0,126 | 0,127 |
| quả cuối vòng 2 ≤ 0,35 s | 28 / 30 (93 %) | 16 / 17 | 14 / 15 | 8 / 10 |
| quả cuối k = 1 (vòng 1 + vòng 2 bỏ dở) ≤ 0,35 s | 5 / 32 | 17 / 42 | 7 / 38 | 9 / 39 |
| nhấn phím hướng giữa quả 1 → quả 2 (vòng xong, tb) | 1,47 | 2,59 | 2,27 | 2,20 |
| máy gần nhất sau giây 60 (trung vị, ô) / % thời gian ≤ 3 ô | 4,3 / 27 % | 3,6 / 40 % | 3,4 / 50 % | 5,5 / 17 % |

- Lô 24 với tỉ lệ từng nhóm của chính nó nhưng cơ cấu nhóm của lô 21 thì quả cuối ≤ 0,35 s ra ~51 %. Vậy toàn bộ phần tụt của quả cuối là do có ít vòng 2 xong.
- Lo của soi #3 (`vong_mem` làm trễ hộp bấm) KHÔNG thấy trên bản ghi thật: lỡ giờ không tăng, dư lúc bấm như cũ.
- Vòng bỏ sau quả 1 không phải vì thân đứng lệch. Lệch vuông góc lúc bấm quả 1 và lúc bỏ không khác giữa các lô (`q3.py`). Lô 24: trong 28 vòng có quả 1 bấm ở giữa ô, chỉ 9 vòng xong (lô 21: 26 / 41).
- Sau giây 60, khoảng cách tới máy không đổi theo một chiều qua các lô: lô 22–23 đứng gần máy hơn, lô 24 lại xa hơn lô 21. Chưa có số khoảng cách nào tách được.
- 8 / 9 trận từ lô 22 tới lô 24 có số vòng 2 xong thấp hơn trận kém nhất của lô 21 (9); chỉ 122709 được 10. Vậy khó coi là may rủi thuần.

## 2. Phát lại có hoãn (`TRAN_DAT=-1`, quỹ đạo cố định nên chỉ cho chiều hướng) · `phat_noi.py`
Lô 24, cộng 3 trận. Trận thật: vòng 2 bắt đầu 38, xong 10.
| Bản / công tắc | Space | quả múa | vòng 1 | vòng 2 bắt đầu / xong | lỡ giờ | noi_giua | khong_muc_tieu v2 | hết đường |
|---|---|---|---|---|---|---|---|---|
| 3e840e1 mặc định | 401 | 220 | 9 | 29 / 9 | 41 | 680 | 116 | 3 |
| 69a8198 | 369 | 188 | 9 | 27 / 8 | 41 | 0 | 113 | 3 |
| tắt vong_mem | 389 | 208 | 9 | 31 / 9 | 43 | 0 | 117 | 3 |
| tắt tren_nhe | 357 | 179 | 9 | 29 / 9 | 43 | 679 | 115 | 3 |
| tắt giu_diem_cuu | 401 | 220 | 9 | 29 / 9 | 41 | 680 | 116 | 3 |
| tắt ca_duong | 395 | 208 | 9 | 30 / 9 | 39 | 624 | 118 | 3 |
| re_lan 1 | 403 | 221 | 9 | 30 / 9 | 42 | 627 | 113 | 3 |
| tắt mot_cot | 398 | 221 | 9 | 29 / 8 | 41 | 679 | 118 | 3 |
| tắt quet_chung | 404 | 223 | 9 | 29 / 8 | 38 | 683 | 117 | 3 |
| 3e840e1 trên quỹ đạo LÔ 21 | 477 | 244 | 8 | **46 / 27** | 34 | 709 | 92 | 0 |
| 69a8198 trên quỹ đạo LÔ 21 | 495 | 256 | 7 | 45 / 26 | 35 | 0 | 87 | 0 |

Chưa chạy (cắt để giữ ngân sách): re_lan 0, tắt diem_nua_o ở phát lại (cảnh có chạy, xem mục 3).
- Trên cùng quỹ đạo, các bản và công tắc quyết vòng gần như y hệt nhau (±2 vòng). Công tắc chỉ đổi số quả múa: `tren_nhe` thêm 44 Space.
- Quỹ đạo quyết gần hết: quỹ đạo lô 21 cho 27 / 46 vòng xong, quỹ đạo lô 24 chỉ 9 / 29, dù cùng một não.
- `noi_giua` ghi 600–700 lần nhưng lỡ giờ không tăng.

## 3. Cảnh khép kín (`canh.py`; máy và bom máy đi đúng bản ghi, mình do não lái; cảnh chồng nhau, chỉ so giữa các bản)
### 3a. Cảnh 3 s (`--buoc 2 --dai 3`), 226 cảnh lô 24 / 212 cảnh lô 21. Ở lô 24, "vòng 2 xong" = `xong::2` + `xong:sat_ranh:2`; ở lô 21 chỉ có `xong::2`.
| Bản | lô | quả | quả nối | nối ≤ 0,35 s | vòng 2 xong | bỏ sau quả 1: khong_co_o_tru / cua_khong_cho_qua_ke | hết đường | dính |
|---|---|---|---|---|---|---|---|---|
| 3e840e1 mặc định | 24 | 550 | 81 | 19 / 52 | 16 | 19 / 6 | 5 | 0 |
| 69a8198 | 24 | 580 | 82 | 14 / 46 | 19 | 15 / ≤ 3 | 5 | 0 |
| tắt quet_chung | 24 | 558 | 84 | 19 / 53 | 17 | 20 / 5 | 5 | 0 |
| tắt ca_duong | 24 | 571 | 91 | 19 / 50 | 19 | 16 / 4 | 5 | 0 |
| tắt diem_nua_o (cả gói) | 24 | 591 | 80 | 16 / 46 | 14 | 15 / 5 | 2 | 0 |
| tắt tren_nhe | 24 | = mặc định (cảnh không có nhịp hoãn) | | | | | | |
| 3e840e1, có hoãn (`tran_dat` −1) | 24 | 533 | 90 | 25 / 60 | 18 | 17 / 4 | 3 | 0 |
| 69a8198, có hoãn | 24 | 553 | 90 | 20 / 52 | 23 | 14 / 4 | 2 | 0 |
| 3e840e1 mặc định | 21 | 577 | **119** | 40 / 67 | 36 | 15 / 5 | 2 | 0 |
| 69a8198 | 21 | 573 | 102 | 35 / 60 | 31 | 18 / ≤ 3 | 3 | 0 |

### 3b. Cảnh 15 s (`--buoc 15 --dai 15`), ~31 cảnh mỗi lô; gốc nối đo được vì gốc múa nổ trong cảnh
| Bản | lô | quả | gốc múa / đã nối | quả nối | nối ≤ 0,35 s | vòng 2 xong (`xong::2`) | hết đường | dính |
|---|---|---|---|---|---|---|---|---|
| 3e840e1 mặc định | 24 | 372 | 217 / 48 (22 %) | 54 | 20 / 38 | 12 | 2 | 0 |
| 69a8198 | 24 | 401 | 208 / 68 (33 %) | 67 | 30 / 47 | 16 | 2 | 0 |
| tắt ca_duong | 24 | 377 | 205 / 48 (23 %) | 53 | | | 1 | 0 |
| tắt vong_mem | 24 | 368 | 212 / 45 (21 %) | 54 | | | 2 | 0 |
| tắt diem_nua_o (cả gói) | 24 | 388 | 219 / 51 (23 %) | 60 | | | 2 | 0 |
| 3e840e1 mặc định | 21 | 383 | 198 / 62 (31 %) | 74 | 32 / 50 | 20 | 0 | 0 |
| 69a8198 | 21 | 390 | 205 / 51 (25 %) | 69 | 31 / 48 | 18 | 1 | 0 |

Ở lô 24, phần kém của 3e840e1 dồn vào trận 152551: gốc nối 12 / 75 so với 31 / 69. Hai trận còn lại ngang nhau (23 / 73 so 24 / 70; 13 / 69 so 13 / 69).
**Tắt từng công tắc, kể cả tắt cả gói điểm nửa ô, đều KHÔNG kéo lô 24 về mức 69a8198** (21–23 % so 33 %). Vậy phần hơn của 69a8198 ở cảnh 15 s lô 24
không do gói nửa ô. Có thể do những sửa luôn bật (`mon.giu_mat_bo`, `giu_diem_cuu` đọc cả khi tắt diem_nua_o, sửa trong `quyet`), hoặc do cảnh dài phân kỳ (nhiễu).
- Cộng hai lô ở cảnh 15 s: não mới 110 / 415 gốc nối (26,5 %), 128 quả nối; 69a8198 119 / 413 (28,8 %), 136 quả nối. Tức kém ~6 %, trong khi trận thật kém ~45 %.
- Cảnh chỉ cho thấy não mới, ĐẶT VÀO CÙNG TÌNH HUỐNG, không nối kém hơn rõ rệt. Cái khác giữa lô 21 và lô 24 là bản thân tình huống.
  Cùng não 3e840e1, cảnh 3 s ở tình huống lô 21 cho 119 quả nối / 36 vòng xong; ở tình huống lô 24 chỉ 81 / 16.
  Tình huống này do cả trận não đã chơi tạo ra (chỗ đứng, farm, máy còn sống, bom mình trên sân), nên cảnh bắt đầu từ bản ghi không tách được nó.
  Muốn tách thì phải đánh trận thật xen kẽ (mục 5.1).

## 4. Ba lần hết đường lô 24 (dính 0)
Điểm chung: cả ba xảy ra 0,2–0,45 s sau khi **vòng 2 bỏ dở sau quả 1**, lúc thân còn trong vùng bom mình và đường thoát chỉ dư 0,01–0,03 s.
Phát lại cùng quỹ đạo: 69a8198 cũng khai hết đường đúng 139,73; 151,24; 95,21. Nghĩa là nhịp quyết định không do gói nửa ô; chỗ cần sửa là chuỗi việc dẫn tới đó.
| Lần | Diễn biến (bản ghi) | Do nửa ô? |
|---|---|---|
| 152551 g139,73 | Vòng 2, quả 1 định ở 159 (9,10). Bấm Space lúc 139,392 khi thân lệch dọc +8,3 và đang chạy xuống. Phím xuống giữ từ 139,36; nhịp bấm đổi sang lên, 8 ms sau lại xuống để tới quả 2 ở 174. **Bom 230 (của mình, sức 8) rơi ở 174 (9,11)**, đúng ô quả 2. `pro_o_ngo` không ghi gì vì não tưởng chắc. Vòng `rut` lúc 139,54 → chạy 173 → 188 giữa bom mình và bom máy 231 (6,12) vừa hiện → hết đường | Không trực tiếp. `cua_pro.do_bom` giả định thân giữ hướng h trong `quyet[1]` 30 ms sau khi bấm, nhưng nhịp kế não đã chạy sang ô quả 2. Trước khi bấm có 4 lần nhấn T/P/X/L trong 70 ms |
| 152551 g151,24 | Vòng 2, quả 1 ở 159 (150,79, dư 0,168). Tới 174 thì `dung_keo / khong_co_o_tru` (150,99). Não chuyển sang múa ở 175 khi `qd` ghi du **0,03** (bac `hoan_nhip_sau`), bấm 151,16. Máy thả 246 (12,12) sức 2 → hết đường 151,24 | Không. Cửa múa vẫn cho đặt khi đường chỉ dư ~0,03 s, ngay sau khi quả 2 vừa bị bác vì không có chỗ trú |
| 152905 g95,21 | Vòng 2, quả 1 ở 42, bấm khi thân lệch +14 về phía ô quả 2 (43), dư **0,075**. Ngay sau đó `rut` (bac sat_ranh, `hai_tha_mot`). Việc cho → 59 với dư 0,03: đi 43 → 58 → 59, vào làn cột trái (−17,5), `pro_duong_roi sat_ranh`, vào lại (−15,4) → hết đường 95,21 | Một phần. Đoạn vào / ra làn cột trong ô 59 khi chỉ dư 0,03 (`ca_duong`) làm mất vài nhịp. Nhưng 69a8198 trên cùng quỹ đạo cũng khai hết đường đúng giây đó |

## 5. Đề xuất (xếp theo lợi cho nối; giá = ước số điểm % đi nửa ô bị mất; lô 24 đang ở 28,6 %)
1. **Đo cho đúng trước khi gỡ gì** (lợi lớn nhất: tránh gỡ nhầm thứ không gây ra). 3 trận / lô quá ít: vòng 2 xong mỗi trận từ 2 tới 11.
   Lô kế: đánh XEN KẼ cùng giờ 3e840e1 mặc định với 3e840e1 tắt `ca_duong` (hoặc với 69a8198), mỗi bên ≥ 4 trận. Chấm vòng 2 bắt đầu / xong và gốc nối. Giá: 0 % (chỉ ở trận tắt).
2. **Quả 1 của vòng rơi sang ô quả 2** (152551 g139,73). Sửa ở `vong_noi._dat_vong` (hoặc `NaoPro.quyet` ngay sau Space của vòng). Khi `k < K − 1`, chấm `cua.bom_chac` với
   h = hướng tới `kh["day"][k + 1]`, tức hướng thân sẽ đi thật. Hoặc giữ nguyên h đã chấm thêm `quyet[1]` (30 ms) rồi mới rời ô. Thân đang chạy về phía ô kế mà lệch ≥ 6 px thì không bấm ở nhịp đó.
   Lợi: vòng không đứt, và mất 1 trong 3 lần hết đường. Giá: 0 %.
3. **Sau khi vòng bỏ dở (k ≥ 1, `dung_keo` / `rut`), trong 0,5 s không nhận việc múa / farm / cho khi đường chỉ dư < 0,1 s** (152551 g151,24 và 152905 g95,21).
   Chỗ sửa: `VongNoi._bo_vong` ghi mốc giờ; chỗ chọn việc múa của `NaoPro` (`lap_don` / chấm múa) và cửa việc cho xét mốc đó. Lợi: mất 2 trong 3 lần hết đường; nối gần như không đổi. Giá: 0 %.
4. **`ca_duong` khi có vòng nối, CHỈ làm nếu mục 1 xác nhận.** Cảnh 3 s lô 24: tắt ca_duong cho 91 quả nối / 19 vòng xong so với 81 / 16. Phát lại không đổi; cảnh 15 s chỉ thấy ở 1 trận.
   Cách làm: `NaoPro._huong_diem` bỏ `ca_duong` (đứng chờ trên làn, chọn làn theo cả đường) khi có `self.kh` và `kh["tha"] − now` < ~1 s.
   Giá ước: nhịp có vòng ~55 % × lợi của ca_duong ~8–10 điểm % (phát lại lô 22: tắt ca_duong 32,8 → 25 %) × phần còn < 1 s ~1/3 ≈ **mất 1,5–3 điểm %** đi nửa ô.
5. KHÔNG đề xuất gỡ `vong_mem`, `tren_nhe`, `quet_chung`, `giu_diem_cuu`, `re_lan`. Phát lại và cảnh đều không thấy chúng làm ít vòng hay ít quả nối.
   `tren_nhe` còn thêm 37–44 Space khi phát lại có hoãn (lô 23 và 24).

## 6. Giới hạn
- Phát lại giữ quỹ đạo cũ: không đo được việc não đưa thân tới đâu.
- Cảnh: máy đi theo bản ghi, không phản ứng với mình. Cảnh 3 s không có tác dụng dài hạn. Cảnh 15 s chỉ ~31 cảnh mỗi lô nên nhiễu lớn (một trận đổi được cả kết luận).
- Phần tụt còn lại có thể do cách chơi cả trận (chỗ đứng, farm, nhịp hạ máy) hoặc do may rủi. Chưa tách được; cần mục 5.1.
<!-- DU -->

## 7. Bổ sung 22/12 ~19:30 (Claude chính, máy mới): so 8 lô thay vì chỉ so lô 21
Chấm lại bằng `cham/bang_diem.py`, đếm vòng 2 quả từ `pro_vong_tha`; 24 trận.

| Lô | 17d | 18 | 19 | 20 | 21 | 22 | 23 | 24 |
|---|---|---|---|---|---|---|---|---|
| Gốc nối % | 21,2 | 21,2 | 30,7 | 20,9 | 26,8 | 21,5 | 22,7 | **15,1** |
| Vòng 2 quả bắt đầu / xong | 46 / 19 | 41 / 11 | 44 / 15 | 36 / 13 | **56 / 30** | 43 / 17 | 47 / 15 | 38 / 10 |
| Quả cuối ≤ 0,35 s % | 54 | 34 | 52 | 58 | 53 | 56 | 40 | 35 |

- Lô 21 là lô CAO bất thường ở vòng 2 quả (xáo ngẫu nhiên 24 trận: ~2 % có một lô cao cỡ đó). Lô 22, 23 ngang các lô trước nửa ô. Câu "khó coi là may rủi thuần" ở mục 1 chỉ so với lô 21 nên yếu đi.
- Gốc nối lô 24 thấp thật so với cả 7 lô kia (xáo ngẫu nhiên: ~3 % có một lô thấp cỡ đó): nghi có thật, chưa chắc.
- Khoảng cách tới máy (giây 60–179, |dx|+|dy|, máy còn sống) KHÔNG liên quan tới % gốc nối: tương quan 0,09. Không lặp lại được số 5,5 ô / 17 % của lô 24 ở mục 1.
- Máy mới trễ mạng p50 13–15 ms (máy cũ 35–51): KHÔNG so lô máy mới với lô máy cũ, phải đánh lại bản nền trên máy mới.
- Trận 191547 (não 201a5d6, máy mới, KHÔNG SẠCH): gốc nối 12/57, vòng 2 14 / 7, quả cuối 8/18, dính 1 đúng lúc mạng im 2,12 s (giờ trận 135,8), hết đường 1 (172,75). Không tính vào chuỗi lô.
