# Đi nửa ô trước lô 21 · vòng sửa 2

HEAD lúc nhận việc là 53bee56. `git diff 445d98e HEAD -- nao_pro` trống. Mốc so 445d98e. Đối chứng tắt điểm 94bdb85 và vòng đầu 967476d.

## Thay đổi
- #1–2. `nao_pro/duong_nc.py` · `truot_vao_tia`, `diem_dung`, `lan_ngang_diem`. Thử bịt ô tới trên sân riêng. Dùng `di_dung.diem_truot` và thước thân kể cả lúc đang giữ làn.
- `nao_pro/nao_pro.py` · cuối `_huong0` và `_diem_chot_huong`. Xét cả hướng dự phòng từ chỗ thật và sau quãng trôi phím cũ. Ưu tiên về tâm ngược chiều trượt. Hướng thay phải qua `duyet_di`.
- Lúc rẽ, thử thêm thời gian nhả phím trước đó. Bỏ quãng này làm một ca cũ sau ném rẽ trái rồi đảo lên. Không sửa món hay ca cũ.
- #4. `_huong_diem` tính quãng còn đi trong một nhịp cộng trôi p95 (28,5 ms). Thiếu biên thì cắt phím căn ngang về tâm và đảo lắc dọc sớm. Chỉ cắt ngang vẫn còn 1/42 ca vọt lên ô 82.
- `nao_pro/thong_so_pro.json` chỉ đổi `nua_o.dno.co_vong` sang false cho lô 21. Giữ `tru` tắt. Không đổi thông số khác, đích, đường theo ô, cửa, món hay luật nối.

## Cảnh 232433 từ 92,0 s khi bật co_vong
- 445d98e bắt đầu khác bản tắt lúc 92,073 s nhưng lại gặp nhau. Lúc 92,483 s cùng đặt ở 144. Nhịp 92,491 s ở (386,26 px, 374,33 px), việc cho, còn 1,413 s tới hẹn nối. Đường qua 159 rồi rẽ trái.
- Não giữ trái để căn sang làn trái trước khi đi xuống. Số px tính cho cả quãng được bù ở chỗ rẽ sau. Riêng tới 159 chỉ có 143,7 ms. Đi thêm tới x = 364,5 rồi xuống cần khoảng 211 ms. Bản tắt rẽ xuống ngay.
- Hai vết còn gặp lại ở 173. Lúc 92,856 s bản bật tiếp tục xuống để căn hàng +8,5 thay vì rẽ trái qua 172. Sau đó đường đổi qua 188. Bỏ riêng lần căn ở 144 hoặc ở 173 vẫn dính.
- **Nhịp quyết định 92,987 s** ở 188 (346,05 px, 494,98 px). Việc múa tới 170, còn 1,609 s tới hẹn ô 156. Đường lên 173 rồi trái qua 172. Do muốn rẽ trái sau đó, não căn trái ngay tới x = 324,5. Cần khoảng 177 ms thay vì 110 ms để tới 173. Lúc 93,060 s thân đã đi trái tới (321,92 px, 494,98 px) thay vì đi lên tới (343,36 px, 473,53 px).
- Đối chứng trên bản sửa bật vòng, chỉ thay thời điểm áp dụng chốt trong bộ nhớ. Chỉ áp từ 92,98 tới 92,99 s (đúng một nhịp) thì 0 dính, 0 bí. Chỉ áp trước 92,98 s vẫn bí 94,940 s, dính 95,054 s.
- Bản bật thả ở 155 và 156. Lúc 94,940 s bom máy #187 hiện ở 159, lịch tia đổi, hết đường tại 138. Não chạy lên hàng 8 còn tia từ #180 nổ lúc 94,381 s. Tại 95,070 s thân (150,33 px, 344,50 px) chồng ô 123 và 124 tổng 295,08 + 72,82 = 367,90 px². Cụm #182 vừa nổ cùng lúc ở hàng 10. Bỏ #187 trong bộ nhớ hết dính nhưng vẫn bí lúc 95,302 s.
- Sửa `_huong_diem.tre_re` cho cả hai trục. Khi đã có hẹn nối, nếu căn qua tâm làm trễ giờ tới ô đầu theo đường đã tính và đã rẽ được thì rẽ ngay. Không giới hạn theo tên việc hay độ dài đường. Bật lại vẫn sạch, đặt ở 154 và 169.

## Tự kiểm
Từ Bot_auto, `P=~/SacNuocAutoClick/.venv/bin/python`, `D=/private/tmp/hlm21v2.6ffXTPcf`, `A=/private/tmp/claude-501/s/457364351353/scratchpad/agent_td`. R là mã commit hoặc `sua` cho cây hiện tại. Script nạp mã não và JSON theo R, giữ bộ kiểm có ca mới.

- `do_dac/nang.sh "$P" -u nao_pro/kiem_pro.py --ban-tay` · lần cuối mã 0, **256 đạt, 0 sai** (244 cũ + 12 mới). Lần đầu 254 đạt, 1 sai ở ca sau ném kể trên. Sửa xong đạt 255/255 rồi bổ sung ca 188.
- `do_dac/nang.sh "$P" -I "$D/napv2.py" "$R" tay` · riêng `kiem_diem_nua_o` trên 445d98e đạt 22, sai 12 → bản sửa đạt 34, sai 0. `nao_pro/kiem_pro.py` chỉ thêm 12 ca ở đây. Có thử đổi tốc, mẫu 36 ms, hướng dự phòng, mép trên 8,9 px, farm lệch +17, rẽ tại 144 và 188, lắc dọc và bịt 112 khi không có chặn xa ở 143. Ca 18 cũ giữ nguyên.
- Với `DO=1` đo thêm diện tích. Chờ 97, bịt 82, đổi trái sớm. Phím cũ trôi 28,5 ms có thể chồng 331,66 px². Sau sửa còn 271,72 khi đổi phím, 211,78 ở cuối. Đi 97 → 100, bịt 98, đổi lên sớm. Trước 327,38 ở 25 ms, sau 293,66 lúc đổi và 235,51 ở cuối với trễ 28,5 ms. Cả hai hướng mới qua cửa.
- Ca +17 px tại 35 xét mốc 401 / 399 ms và khi đã ở ô nối. Đường đến 65 chạy đồng hồ 12,5 ms, trễ 25 ms. Cửa đặt cho ở nhịp sau hẹn 1 ms. Đây là duyệt đặt trên bàn dựng, không gửi phím.
- `do_dac/nang.sh "$P" -I "$D/napv2.py" "$R" "$D/ranhv2.py"` · 1 s từ tâm 97, 3 chu kỳ × 14 mức trễ. Chờ vượt ranh 21/42 → 0/42. Nhặt và farm mỗi việc 0/42 → 0/42.
- `VONG=1 do_dac/nang.sh "$P" -I "$D/napv2.py" "$R" "$D/vetv2.py"` · 232433 từ 92 s trong 5 s. Dính / hết đường 445d98e bật 1/1 → sửa bật 0/0. `VONG=0` cả hai 0/0. 967476d mặc định 0/0. Đối chứng trên 445d98e với `GIU=mot`, `TURN=92.86` hoặc `BO=187`. Trên bản sửa thêm `TU=92.98 DEN=92.99` hoặc chỉ `DEN=92.98`.
- `cd nao_pro/do && DOI='{"nua_o.dno.co_vong": false}' ../../do_dac/nang.sh "$P" canh.py 232433 --buoc 3 --dai 5` · chạy với false rồi đối chiếu true. Cả hai đều 49 cảnh hợp lệ, 0 dính, 0 hết đường. Tắt có 191 quả, 35 quả nối. Bật có 180 quả, 23 quả nối.
- `do_dac/nang.sh "$P" -I "$D/canhv2.py"` · 060749 từ giây 62 và 152, mỗi cảnh 5 s, dính 0 và hết đường 0.
- `MODE21=tat do_dac/nang.sh "$P" -I "$D/napv2.py" "$R" "$D/bamv2.py"` · trận 012959, hạt 20261222, đồng hồ 100. 94bdb85 và sửa tắt điểm trùng 7.746 quyết định kèm món, 114 Space, 6 vòng xong. SHA-256 `7803fbdc1cfb2a72f86faaed9a40e3b4d0c8cbfecd4822d01b081281114aa39e`.

## Trận giả khi tắt co_vong
`VONG=0 do_dac/nang.sh "$P" -I "$D/napv2.py" "$R" "$A/thu_dno.py" 30 "$H" moi` · H bằng 7, 11. Cả hai bản cùng tắt. Mỗi lượt 3.615 nhịp.

| Hạt và bàn | Nhịp trên đường | Bom | Vòng xong |
|---|---:|---:|---:|
| 7 trống | 1.195 → 1.032 | 29 → 27 | 3 → 1 |
| 7 có khối | 958 → 770 | 30 → 29 | 1 → 2 |
| 11 trống | 1.246 → 1.219 | 29 → 26 | 2 → 1 |
| 11 có khối | 1.027 → 696 | 37 → 36 | 6 → 5 |
| Tổng 14.460 nhịp | 30,61% → 25,71% | 125 → 118 | 12 → 9 |

## Điều còn lo
- Cả hai bản dính 0, hết đường 0 trên bốn lượt. Số vòng xong giảm 3, số bom giảm 7. Trận giả chưa thẩm định, không va chạm, máy đứng yên. Chưa thể suy ra tỉ lệ trận thật.
- Mốc 28,5 ms là p95 đổi hướng, chưa đo riêng cho lúc trượt. Các ca vượt ranh dùng chu kỳ và độ trễ cố định trong từng ca.
- Xong các việc được giao. Không thay đổi ngoài đề. `git diff --check 445d98e -- nao_pro` sạch. Không chạy bộ lọc dài, diễn tập hay game. Không commit.
<!-- DU -->
