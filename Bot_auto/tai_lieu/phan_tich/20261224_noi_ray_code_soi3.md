# Soi ghép ray HLM36 vòng 3 · bản ứng viên `2b114d0` (ray `4a6e3f2`) · 24/12/2026 · agent Opus high (người soi vòng 2)
Đánh số tiếp từ 51. "Phát lại" = bàn cảnh `nao_pro/do/canh.py` dựng từ bản ghi trận thật, `VA_VAT=1`, `RAY_BAT=1`; "nền" = tắt ray. Mọi bản vá dưới đây chỉ thử trên bản chép ở scratchpad, không đụng cây `noi-ray`.
**KẾT LUẬN: (B) còn một lỗi chặn lô, số 51.** Vá xong 51 thì theo tôi đánh được; nên vá luôn 52 vì sửa nhỏ mà lợi rõ.

## CHẶN LÔ
51. **NẶNG · Đợi nhầm chỗ sắp cháy** | nao_pro/ray.py:1601–1608, 1619. `_mep` trả 0.0 nghĩa là "chỉ đúng nút mới yên", nhưng dòng 1604 (`if not mep`) hiểu là "đợi ngay chỗ xuất phát". Cả ba cách lùi đều không được thì `mep` còn sót 16.0 (và `h` còn sót) từ vòng `for`: thân dừng cách nút 16 px, ở chỗ sẽ cháy.
   - Bàn ngẫu nhiên, cảnh 675 (bd 116 ms, thùng vỡ): nút (300; 108,5) yên tới 0,9 s; thân lắc ở y 127–132; dính 480 px², 29 khung.
   - Phát lại 232748 giây 107,1: đang lên nút, tới y 48 thì quay xuống y 64, mất ~0,1 s; tuyến từ bậc 0 xuống bậc 2, báo hết đường lúc 107,356 (không dính). Nền không có ca này. Tắt `camket`, `tuan`, `dong` vẫn còn.
   - Tần suất: 50 cảnh nguy có 19 nhịp đợi ở chỗ sẽ cháy, cả 19 lần nút đều yên. 40 cảnh thường: 0.
   - Vá thử (ba cách đều hỏng thì trả `mep`, `h` về giá trị trước vòng lặp): cảnh 675 hết dính; 50 cảnh nguy hết đường 4 → 3, bằng nền; 40 cảnh thường không đổi số nào; 700 cảnh ngẫu nhiên (3000–3699) × 2 cỡ bd không thêm ca dính. Bản chép: `/private/tmp/claude-501/s/072625228524/scratchpad/ng3/bot_va/nao_pro/ray.py`.

## CÒN LỖI, KHÔNG CHẶN LÔ
52. **VỪA · Hai thước cãi nhau, thân lắc tại chỗ tới 0,9 s** | nao_pro/lai_ray.py:56–57, ray.py:1530 (`BAC_LAU`), 674 (`vet_chong`), 1258 (`kiem`). `kiem` bảo tuyến sống, `vet_chong` bác phím của tuyến khi còn cách chỗ rẽ ~10 px (319–321 px², ngưỡng 316). LaiRay đổi phím ngược, vài nhịp sau phím cũ lại được cho, cứ thế lặp. Bộ đếm "bị bác quá 25 ms thì xin tuyến khác" không bao giờ đủ, vì mỗi lần phím được cho là dòng 56 xoá đếm (một đợt bác chỉ ~17 ms).
   - 97 cảnh thường: 14 đợt lắc trong khoảng dưới 20 px, tổng 4,64 s, dài nhất 0,92 s (212222 giây 53,73; 060434 giây 121,45); 12 đợt có LaiRay tự đổi phím. Không đợt nào dính.
   - Ca xấu nhất: 212222 giây 49,88–50,12, lắc ở giữa ô rồi hết đường lúc 50,116. Nền không hết đường ở cảnh này.
   - Vá thử (chỉ xoá đếm khi đã hơn 60 ms không bị bác; bản này có cả vá 51): còn 2 đợt, tổng 0,19 s; dính 0; 50 cảnh nguy hết đường 3. cảnh 675 và 700 cảnh ngẫu nhiên bd 116 ms không thêm ca dính. Không cứu được ca 212222 giây 49,9. Mặt trái: nhịp đợi ở giữa ô tăng 313 → 422 (xem 54). Bản chép: `ng3/bot_v2/nao_pro/lai_ray.py`.
53. **NHỎ · Cửa "bom bịt" đẩy lùi khi đang chạy thoát** | nao_pro/ray_nao.py:490–499. Phát lại 212222 giây 49,793: ô đang đứng cháy sau ~0,06 s, đang chạy lên thì phím 3 bị bác `ray_bit`, đổi sang phím 2; tuyến từ bậc 0 xuống bậc 2, hết đường lúc 49,831, không dính. Là cái giá của việc bỏ ngoại lệ bịt (39). Mới thấy 1 ca dẫn tới hết đường trong 97 cảnh thường.
54. **VỪA · Đợi mà lắc giữa ô dù vạch sát bên yên** | nao_pro/ray.py:1579, 1601–1608; lai_ray.py:199–213. Phải đợi ngay chỗ xuất phát thì ray lùi theo trục của tuyến từ đúng chỗ đang đứng, không hỏi chỗ đó có trên vạch không; đường về vạch (`_ve_vach`) chỉ dùng trong `_tuan`. Trái điều người dùng chốt "không vào giữa ô".
   - 212222 giây 60,39–60,94: thân lắc x 417–430 ở y 460,9 suốt ~0,55 s; vạch dưới cách 7,6 px, yên trong 0,5 s kế tiếp ở mọi nhịp đã hỏi (60,39–60,48).
11. **CÒN · code chết** | nao_pro/ray_nao.py:601. Gọi khiên khi tuyến bậc 2 dư < 30 ms chỉ nằm trong `_cuu_nguy`, tức trên sân gấp, mà sân gấp cấm bậc 2. 1.500 sân dựng: sân gấp ra bậc 2 0 lần, sân thường 10 lần. Nên đặt ở `_ray_phim` trên sân chính, kèm ca kiểm.
36. **CÒN, NHỎ** | nao_pro/ray_nao.py:175. Bộ lái cũ ra hướng trùng hướng ray thì vẫn ghi chủ = ray và không xoá tuyến ray. Khác hướng thì đúng.

## CÂU 3: LUẬT ĐỢI MỚI
| Nhịp đang đợi (> 0,12 s) | 97 cảnh thường | 50 cảnh nguy |
|---|---|---|
| Tổng | 2.695 | 2.307 |
| Đứng yên (nhả phím) | 276 (10 %) | 1.199 (52 %) |
| Ngoài vạch | 520 (19 %) | 874 (38 %) |
| Ở giữa ô | 313 (12 %) | 582 (25 %) |
| Ra khỏi ô sắp thả | 2 trên 152 | 1 trên 24 |
| Dính | 0 | 0 |

- **An toàn:** ngoài 51 không thấy ca nào lùi / đi tuần làm dính. 2 nhịp đợi rồi báo hết ngay đều ở 192420 giây 50–51, cảnh nền cũng hết đường.
- **Chưa đúng ý người dùng:** vẫn còn đứng yên và vào giữa ô, nhiều nhất lúc nguy.
- **`_cam_ket`:** có 329 nhịp giữ "múa" khi não muốn "chờ" (97 cảnh thường), chưa thấy ca nào hại.
- **Bỏ `_lam_moi`:** theo code, tuyến vẫn được kiểm sống mỗi nhịp, chỉ việc tìm tuyến nhanh hơn là 50 ms một lần (`_xem_lai`). Không gặp ca tuyến cũ sống quá lâu vì sân đổi; chưa dựng ca riêng.

## ĐÃ HẾT (dựng lại đúng ca vòng 2)
- **37:** 192420 giây 50,5: quay đầu ngay lúc 50,63, không còn hết đường.
- **38:** mọi phím trả lời giống nhau trước / sau khi xoá `tru`; ray tự xoá `m.tru` cuối nhịp.
- **39:** cửa bác đúng phím nguy ở mọi ca "bom bịt" (331,66 và 327,38 px²).
- **8:** theo code, `h_ray = -2` khi LaiRay tự đổi phím nên phím đó phải qua cửa (ray_nao.py:231).
- **RAY-19b nới: không thấy che lỗi.** 500 lượt, 3.723 phép so, 22 lần dính theo bản chặt. 20 lần được bỏ qua vì phím nào cũng dính: 14 lần đã quá ngưỡng ngay trong quãng trôi phím cũ; cả 20 lần phím cũ đã bị cửa bác; phím được cho không nặng hơn phím nhẹ nhất quá 20 px². 2 lần còn phím tránh được thì ca vẫn bắt (cùng một bàn, hạt 445: cho phím 317 px² trong khi có phím 286, tức quá ngưỡng 1 px²).
- **Bộ ca `--ray`:** `2b114d0` 60 đạt, 0 sai; bản vá 51 và bản vá 51 + 52 cũng 60 đạt, 0 sai. Tức bộ ca hiện KHÔNG bắt được 51 và 52: cần thêm ca (cảnh 675; 060434 giây 60,5).

## SỐ PHÁT LẠI SO VỚI NỀN
| | Nền | `2b114d0` |
|---|---|---|
| 50 cảnh nguy: dính / hết đường / nhịp nhả | 0 / 3 / 745 | 0 / 4 / 1.240 |
| 40 cảnh: dính / hết đường / nhịp nhả / quả múa | 0 / 0 / 548 / 106 | 0 / 0 / 350 / 69 |
| 57 cảnh: dính / hết đường / nhịp nhả / quả múa | 0 / 1 / 470 / 100 | 0 / 2 / 270 / 84 |

Quả múa giảm 35 % và 16 % so với nền: nên để ý ở lô.

## CHƯA LÀM
- Ca `--biet` 100621 giây 69,6 (480 px², 16 khung): chưa mổ.
- A→B→A 2,23 → 2,63 lần/giây: chưa tách nguyên nhân.


## Phán quyết Claude chính (24/12/2026 ~01:10)

Người soi: agent Opus `a354eafa19313158f` (Codex hết lượt tới 02:41). Bản được soi: `2b114d0` (ray `4a6e3f2`).

- 51. ĐÚNG, CHẶN LÔ. Đã mở `ray.py:1601–1608`: vòng `for h, mep in (...)` không `break` thì `mep` còn sót 16.0. Người sửa ray đã sửa ở `87cc535` (tách hai nghĩa của 0.0 bằng `Tuyen.tai_cho`, thêm `Mang.ve_kip`); cảnh 675 hết dính, 232748 giây 107,2 hết "hết đường", bảy bàn cổng 0 / 0 (số người sửa tự đo).
- 52. ĐÚNG, không chặn an toàn nhưng TRÁI cổng "không đứng yên" (người dùng: "lắc cũng giống đứng yên"). Đã mở `lai_ray.py:54–57`: phím được cho một nhịp là `t.bac_tu = None`, nên `BAC_LAU` không bao giờ đủ. Giao người sửa ray sửa (bản vá thử của người soi làm nhịp đợi giữa ô tăng 313 → 422: không lấy nguyên, phải sửa cho không tăng giữa ô).
- 53. ĐÚNG, nhỏ. Giữ (đã chọn an toàn: bỏ ngoại lệ bịt). Ghi nợ.
- 54. ĐÚNG, TRÁI điều người dùng chốt (không vào giữa ô khi đợi). Giao người sửa ray cùng 52.
- 11. ĐÚNG (code chết). Ghi nợ, không sửa trước lô 28.
- 36. ĐÚNG, nhỏ (chỉ sai nhãn chủ lái trong log). Ghi nợ.
- 37, 38, 39, 8: nhận HẾT. RAY-19b: nhận "không che lỗi thật" (3.723 phép so).
- Luật đợi mới: đứng yên 10 % nhịp đợi ở cảnh thường, 52 % ở cảnh nguy; giữa ô 12 % / 25 %: chưa đạt ý người dùng, một phần do luật lõi 25 px chưa có lúc soi (`20261224_luat_25px.md`, ray `048884e`). Đo lại trên bản ứng viên (3).
- Quả múa phát lại thấp hơn nền (69 / 106; 84 / 100): báo kèm người dùng, không chặn lô (cổng lô 28 chỉ gồm đi trên đường, không đứng yên, dính 0).
- Chưa làm (ca `--biet` 100621 giây 69,6; nguyên nhân A→B→A tăng): người sửa ray báo ca `--biet` không còn xảy ra ở `87cc535` (chưa chứng minh cùng gốc). Giữ nợ.

<!-- DU -->
