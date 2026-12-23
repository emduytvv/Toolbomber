# Bàn giao: sửa sau `di_khe` (chạm Ghost, 125856) + vì sao gốc nối tụt ở bộ lọc (23/12/2026 ~08:55, agent Opus)

Code chốt: e3651dc, nhánh `di-khe-loi-moi`. Phiên Codex sửa tiếp từ đây (`di-khe-sua`); sau e3651dc tôi không sửa code.
**Trận giả đổi giữa chừng (bom rơi theo (x, y + 4), 281fa57).** Mục 2 và 3 đo trên bàn TRƯỚC khi đổi; mục 4 đo trên bàn MỚI. Phép đo tự viết, CHƯA THẨM ĐỊNH. Máy có bộ giữ CPU nên không đọc p99 của đợt này.

## 1. Đã sửa gì
- **Chạm máy nhốt: công tắc RIÊNG `cham.duyet_duong`, mặc định TẮT** (`NaoPro._cham_duoc`). Hai ca 060749 g156,37 và g156,53 cùng một gốc (đã lần vết cả hai): đường bảo đứng chờ ô máy nhốt tắt tia, nhánh nhắm vẫn giữ phím lao vào.
  Luật: chỉ bỏ đường theo ô để nhắm thẳng khi đi tới tầm chạm không gặp tia (kể cả phím chậm 28,5 ms và trôi quá mép) VÀ tới đó còn lối ra; có khiên che đủ lâu thì băng qua như cũ. Bật thì thay `cham_thoat`.
- **125856 g91,2: DO `di_khe`.** Nhân vật đang bị chậm (~65 px/s) mà vẫn căn ngang 21 px, mất 0,35 s, rồi máy thả bịt. Sửa trong `di_khe`: căn lâu hơn 0,15 s thì giữ độ lệch. Cả ba mốc đều sạch.
- **Mất đòn "thả lệch" (4 ca bàn tay): KHÔNG sửa.** Quỹ đạo khác làm não chọn vòng HAI quả (H8C8 → H9C8); thả lệch chỉ áp cho quả cuối, mà quả cuối bị cửa đặt trả `o_ke_het_loi`. Trùng mục 6a của Codex.
- **Quả múa cạnh ô sắp nổ (g153,52, nền b): rõ gốc, CHƯA sửa.** `_duyet_mot_o` với quả còn > 1,2 s mới nổ chỉ hỏi `_bit_sau_tha`, không giả sử máy thả sát bên; và `san_them` không cho bom máy nổ lây tiếp sang quả vừa đặt.

## 2. Ca bắt buộc (123 lần; dính / hết đường / sạch) và số cú chạm
| Bản | Kết quả | Nhắm | Vào tầm chạm |
|---|---|---|---|
| Gốc | 1 / 11 / 111 | 91 | 45 |
| Chỉ bật `duyet_duong` | 0 / 10 / 113 | 91 | 46 |
| `di_khe` (4a0ebf0) | 2 / 11 / 110 | 94 | 45 |
| `di_khe` + `duyet_duong` (e3651dc) | **0 / 5 / 118** | 94 | 44 |

- Không ca nào xấu đi so với gốc hay 4a0ebf0. Cú chạm duy nhất mất là cú trước đây kết thúc bằng DÍNH (060749 từ 150,0, trễ 3 nhịp).
- "Vào tầm" = lệch ngang ≤ 16, dọc ≤ 12 px. Trận giả không cho biết máy có chết không.
- Vòng 2 quả trong bộ này 22 → 16 (4a0ebf0 → e3651dc), gốc 15. Các cảnh chồng nhau nhiều nên không kết luận.

## 3. Hai mốc giờ, nền (a), 304 cảnh (gốc → e3651dc)
| Mốc | Nửa ô % | Dính | Hết đường | Vòng 2 quả | Lỡ giờ | Trúng | Gốc nối |
|---|---|---|---|---|---|---|---|
| 0 | 31,8 → 58,6 | 0 → 0 | 2 → 1 | 32 → 37 | 29 → 33 | 121 → 109 | 49/217 → 54/208 |
| +2,05 s | 30,3 → 56,9 | 0 → 0 | 2 → 2 | 33 → 24 | 22 → 28 | 97 → 116 | 62/192 → 57/190 |
| Gộp | 31,0 → 57,7 | 0 → 0 | 4 → 3 | 65 → 61 | 51 → 61 | 218 → 225 | 111/409 → 111/398 |

Trên 5 trận chung (trừ 152905), vòng 2 quả của e3651dc bằng 4a0ebf0 ở từng mốc (33 và 21). Mốc +2,05 s vẫn có chiều tụt so với gốc, như đã báo.

## 4. Gốc nối tụt ở bộ lọc: NHIỄU
Tái lập đúng y số bộ lọc trên bàn mới (74/210 → 53/214), rồi lấy mẫu thứ hai: cùng 4 trận, chỉ dời giờ bắt đầu 1,5 s.

| Trận | Mẫu 1 (như bộ lọc) | Mẫu 2 (+1,5 s) | Gộp |
|---|---|---|---|
| 232433 | 21/54 → 11/47 | 18/56 → 26/61 | 39/110 → 37/108 |
| 232748 | 22/48 → 12/46 | 16/43 → 20/48 | 38/91 → 32/94 |
| 060434 | 13/58 → 16/66 | 19/65 → 25/60 | 32/123 → 41/126 |
| 060749 | 18/50 → 14/55 | 12/52 → 13/56 | 30/102 → 27/111 |
| **Cả bốn** | **74/210 → 53/214** (z −2,0) | **65/216 → 84/225** (z +1,7) | **139/426 → 137/439** (z −0,1) |

- Hai trận tụt nặng nhất lại TĂNG ở mẫu 2. Mẫu 2 có 186 cảnh. Trúng 271 → 275. Dính 1 → 1, cùng một ca có sẵn ở pha farm (060434 từ giây 21,5).
- Vòng nối không kém: số lần báo làm xong 137 → 133, quả nối vong2 243 → 248, lý do bỏ hẹn phân bố như nhau.
- z ghép cặp theo cảnh; cảnh cùng trận không hẳn độc lập nên độ chắc thật thấp hơn con số.

**8 gốc mất đã lần vết (mẫu 1):**
| Gốc | Vì sao bản mới không nối |
|---|---|
| 232433 đặt g50,46 | Đổi mục tiêu; máy ở sát, rút vì `may_khoa_lung` |
| 232433 g54,14 | Đổi mục tiêu: máy tới cách 16 px, hẹn cũ bỏ. Nền nối bằng quả chen, không phải hẹn |
| 232433 g75,22 | TỚI MUỘN ~0,1 s: quả múa bấm lúc gốc còn 0,09 s. Nền cũng không có hẹn, chỉ là múa tình cờ |
| 232433 g78,51 | Nối xong đủ 2 quả ở cụm KHÁC |
| 060434 g104,17 | Đổi ô nối, tới nơi cửa đóng (`khong_co_o_tru`) |
| 232748 g71,68 | Đích đổi qua lại mỗi 10–20 ms lúc ở góc ô, không tới kịp |
| 232748 g80,32 | Lật ô ở góc bốn ô ~0,1 s, rồi rút vì `may_khoa_lung` |
| 232748 g149,57 | Đi chỗ khác; máy cách 50 px, rút vì `may_khoa_lung` |

Hai giả thuyết của tôi bị số bác: "kẹt ở góc bốn ô" chỉ 0,7 % thời gian (nền 0,1 %); "quả rơi xa / lệch hàng với gốc" có ở mẫu 1 (cách 4,0 → 4,8 ô) nhưng gộp lại gần như mất (4,2 → 4,4).
Đáng để ý sau: đứng ở ranh ô làm não đổi ô nhiều hơn (6,9 → 8,3 lần / giây) và đổi đích nhiều hơn (7,7 → 8,6), đo 68 cảnh.

## 5. Bàn tay
TẮT: 367 đạt, 0 sai; mã băm trùng nền. BẬT cả hai công tắc: 320 đạt, 47 sai (nhóm ca luật cũ, chưa lần vết từng ca). Thêm 6 ca chạm + 1 ca bị chậm, đều đạt.

## 6. Chưa chạy
- Mục 2 và 3 trên bàn mới (bom rơi theo y + 4). Bộ lọc đủ bàn trên e3651dc. Nền (b).
- `duyet_duong` trên 285 cảnh; máy nhốt trong trận thật.
- Nợ soi lô 25 mục 2, 2.2, 2.3: cùng luật mới, nhưng chỉ kiểm qua 123 lần chạy, chưa dựng riêng từng ca. Ca 2.4 (từ 151,05 trễ 2 nhịp) nay sạch.

## 7. Script + dữ liệu
`do_dac/thu_nua_o/di_khe/`: `g6.py` (từng gốc trên 187 cảnh), `soi6.py`, `loai.py`, `xa.py` (đọc), `g7.py` + `g8.py` (lần vết hẹn nối), `g9.py` + `dich.py` (dịch chuyển), `chd.py` (cú chạm), `ks7.py`.
Dữ liệu tạm: `/private/tmp/claude-501/s/072625228524/scratchpad/di_khe/` (`g6m`, `g6n`, `s_cd`, `s_goc`, `ca_goc`, `ca_c`, `ca_dk`, `ca_cd` .jsonl; `v1.txt`, `v2.txt`).
