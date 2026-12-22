# Đi nửa ô và chỗ trú · vòng sửa 3

Mốc nhận việc a24d414. Cấu hình lô 21 bật điểm, lượn và trú. Tắt co_vong. Đối chứng tắt điểm với 94bdb85.

HEAD khi nối phiên là ec85a02. `git diff a24d414 HEAD -- nao_pro nao mon` trống. Không sửa thông số, cửa, đường theo ô, đích, cách nối hay món. Không đổi ngoài đề.

## Mã sửa và nguyên nhân
1. `nao_pro/duong_nc.py` · `lan_doc_diem`, `truot_vao_tia`. Sau khi tới tâm, thử quãng trượt còn lại bằng v × (30 + 28,5 ms) trừ quãng đã đi. Khi rẽ vẫn thử thêm vị trí sau nhả phím cũ. Giữ nguyên nhánh tắt.
2. `nao_pro/nao_pro.py` · `_huong_diem`. Cả hai lần bí đều đi lên rồi rẽ phải. Lớp chọn làn trả None, chốt giữ hướng dự phòng. San tính bước sau từ tâm ô rẽ. Thân còn lệch trái gần 5 px. Lúc sang ô kế, dư không đủ bù quãng này.
   - Hạt 1004 đặt ở 69 lúc 44,5993 s. Lúc 44,6076 s thân (374,93 / 187,83), qua 54 rồi 55. Thiếu 5,07 px ≈ 15,9 ms, dư 5,0 ms. Lúc 44,6657 s cửa đi bác hết hướng.
   - Hạt 1018 đặt ở 56 lúc 9,6480 s. Lúc 9,6563 s thân (455,08 / 148,29), qua 41 rồi 42. Thiếu 4,92 px ≈ 15,4 ms, dư 11,9 ms. Lúc 9,7808 s hết lối.
   - Khi tắt co_vong, việc cho đang rời ô chưa sạch có lệnh chờ hiện, phải rẽ tại ô kế và quãng lệch ngược ăn hết dư, căn về tâm theo hướng rẽ nếu qua cửa. Ghim riêng đúng một nhịp trên mỗi vết cũ, cả hai chuyển lên → phải và hết bí trong đoạn thử. Sửa trượt cũng làm đường đổi từ trước nên kiểm riêng như vậy.
3. `_tim_tru` dùng x2, y2 từ ban.may của mẫu hiện tại. Lọc máy sống, chưa gục, chưa nhốt như khi lập danh sách địch. Máy cách điểm trú 121 → 116 px thì rút nút và đổi đích ngay dưới ngưỡng 120 px.
4. `_diem_chot_huong`, `_diem_gio_tha` tính lại giờ tới hộp đặt sau trôi phím cũ và một nhịp bẻ, theo đường đã có. Với việc xen giữa, ước tiếp theo số bước có sẵn của vòng. Ưu tiên hướng tránh ít trễ hẹn hơn. Vẫn thử trượt và duyệt đi.
   - `_huong_diem` cắt phím ngang ở ranh. Nếu còn trong hộp đặt và đủ biên trôi, căn dọc ngay và tính đủ khi còn lệch dọc. Hạt 7 trống, ô 36 (250,56 / 106,83) lúc 4,4903 s đổi trái → lên thay cho đảo phải. Space lúc 4,5401 s đã trở lại. Không ép cửa đặt.
5. `nao_pro/kiem_pro.py` chỉ thêm 7 ca vào `kiem_diem_nua_o` và `kiem_tru_nua_o`. Có đồng hồ, hai đường lui, phanh, ép giữ trú, rút khoá 1535, duyệt lại hướng, đổi đích và cùng lịch tia trên sân chính lẫn sân gấp.

## Tự kiểm
Từ Bot_auto, `P=~/SacNuocAutoClick/.venv/bin/python`, `D=/private/tmp/hlm21v3.3GNtQpiO`, `A=/private/tmp/claude-501/s/457364351353/scratchpad/agent_td`. R là mã bản cũ hoặc sua cho cây làm việc. napv3 nạp nao_pro, duong_nc và JSON theo R, giữ ca kiểm mới.
- `do_dac/nang.sh "$P" -u nao_pro/kiem_pro.py --ban-tay` · mã 0, **269 đạt, 0 sai** gồm 262 ca cũ và 7 ca mới.
- `do_dac/nang.sh "$P" -I "$D/napv3.py" "$R" tay` · riêng hai hàm, a24d414 đạt 40, sai cả 7 ca thêm → sửa đạt 47, sai 0. Để in số của ca dựng, thay `tay` bằng `"$D/sonhip3.py"`.
- Ô 97 (310 / 260) giữ xuống, bịt 112 sau 2 ms. Lúc 25 ms chồng 200,29 px². Tối đa ở các mốc đo 336,95 → 217,07 px², đổi trái ngay và vào 96 sau 150 ms. Tắt điểm vẫn 336,95, chưa tới 96 thì hết đường. Ca 33/34 trôi trái 12,5 ms, vào 159 / 173 sau 100 / 62,5 ms ở cả hai bản.
- Ép mẫu ở (220 / 272) qua tia hàng 6. Ca (a) có 55 mẫu và (e) có 50 mẫu đang cháy, giữ đúng khoá. Bản cũ không đổi đích ngay khi máy áp.
- `cd nao_pro/do && ../../do_dac/nang.sh "$P" dien_tap_dinh.py 1004 1005`, rồi `1018 1019`. Mỗi hạt 60 s, dính / bí / văng đều 0/1/0 → 0/0/0.
- Ghim nhịp từ Bot_auto bằng `GHIM=1039.606 do_dac/nang.sh "$P" -I "$D/napv3.py" a24d414 "$D/dau3.py" nao_pro/do/dien_tap_dinh.py 1004 1005 40`. Hạt kia dùng GHIM=1004.655 và 1018 1019 5. Đo nền bỏ GHIM, bỏ giới hạn giây.
- `do_dac/nang.sh "$P" -I "$D/canhv3.py"` · Canh.chay, dài 5 s, trễ 1 nhịp. 232433 từ 92 s và 060749 từ 62 / 152 s. Cả ba dính 0, hết đường 0.
- `do_dac/nang.sh "$P" -I "$D/napv3.py" sua "$D/ranhv3.py"` · chờ, nhặt, farm từ tâm 97 trong 1 s, 3 chu kỳ × 14 độ trễ. Mỗi việc vượt ranh 0/42.
- `MODE21=tat do_dac/nang.sh "$P" -I "$D/napv3.py" "$R" "$D/bamv3.py"` · 012959, hạt 20261222, đồng hồ 100. Tắt điểm trùng 94bdb85 cả 7.746 quyết định kèm món, 114 Space, 6 vòng xong. SHA-256 `7803fbdc1cfb2a72f86faaed9a40e3b4d0c8cbfecd4822d01b081281114aa39e`.

## Trận giả và điều còn lo
`VONG=0 do_dac/nang.sh "$P" -I "$D/napv3.py" "$R" "$A/thu_dno.py" 30 "$H" moi` · R là a24d414 → sua, H là 7 hoặc 11. Cả hai tắt co_vong, bật trú. Mỗi lượt 3.615 nhịp. Xem đoạn phanh bằng `TI=7.64 do_dac/nang.sh "$P" -I "$D/napv3.py" "$R" "$D/dau3.py" "$A/thu_dno.py" 7.84 7 moi` (trừ 3,2 s dựng bàn).

| Hạt và bàn | Nhịp trên đường | Bom | Vòng xong |
|---|---:|---:|---:|
| 7 trống | 1.032 → 980 | 27 → 25 | 1 → 0 |
| 7 có khối | 770 → 943 | 29 → 26 | 2 → 1 |
| 11 trống | 1.219 → 1.021 | 26 → 31 | 1 → 3 |
| 11 có khối | 696 → 869 | 36 → 28 | 5 → 2 |
| Tổng 14.460 nhịp | 25,71% → 26,37% | 118 → 110 | 9 → 6 |

- Dính 0, bí 0 cả hai bản. Thêm 96 nhịp trên đường, giảm 8 bom và 3 vòng xong. Hạt 7 trống có 2 → 7 lần lỡ giờ. Chưa lấy lại mức trước vòng 2. Chốt an toàn vẫn ưu tiên. Trận giả chưa thẩm định, máy đứng yên, không va chạm, không trễ phím.
- **Soi #2 vẫn dính** trên bàn bơm tia không biên. Ô 95 lệch (+7, −8), nhịp 12,5 ms, trễ 28,5 ms, tia 91–99 tới 85 ms. Khi máy áp, bản sửa chọn trú 94 ở 25,2 ms, chuyển sân gấp lúc 50,2 ms. Máy xa thì chọn 95. Cả hai trường hợp chồng tối đa theo mẫu 367,44 px² khi bật trú và 480 khi tắt, đều vượt 316. Ca kiểm so sánh hai chế độ và thử máy áp. Theo phán quyết chỉ thêm kiểm, giữ cách xử lý khi mất trú.
- Hoàn tất 5 việc. `git diff --check` sạch trong phạm vi sửa. Không chạy kiểm dài, trận thật hay sửa bản ghi. Không commit.
<!-- DU -->
