# Đi nửa ô trước lô 21 · vòng sửa 1

Mốc so là cd53e51. Đối chứng khi tắt là 94bdb85.

## Thay đổi
- #5. `nao_pro/duong_nc.py` · `lan_doc_diem` đòi làn bên trống suốt quãng nếu có tia trong cửa sổ quét. Làn sạch vẫn nhìn 3 ô.
- Dùng `di_dung.diem_truot` cho phím cũ trên sân hiện tại và cho phím dọc nếu bước tới bị bom mới bịt. Sân thử tách khỏi sân thật.
- Bản sửa dở đã bác nhầm ca cũ đi dọc ổn định +17 px khi tia còn 530 ms mới tới. Nay chỉ thử trượt trong 1 nhịp dài cộng trôi p95 (30 + 28,5 ms). Thước quét làn và kiểm vật cản xa vẫn xét cả quãng.
- #6. `duong_nc.py` · `lan_ngang_diem` dùng `dy_san_giu` 6,6–8,9 px như `_huong_diem` khi hàng dưới có lịch. Ngoài dải này thước xét thêm quãng phanh. Khi hàng dưới sạch vẫn dùng `dy_giu`.
- #7. `duong_nc.py` · `DNO` và `thong_so_pro.json` · `nua_o.dno.dung_viec` chỉ còn `["cho"]`. `nao_pro.py` · `_huong_diem` không cho `luon` bỏ qua danh sách khi đứng. Phần đi của nhặt giữ nguyên.
- `kiem_pro.py` · `kiem_diem_nua_o` chỉ thêm 6 ca. Không sửa ca cũ. Không đổi ngoài đề. Giữ `co_vong` bật, `tru` tắt.

## Tự kiểm
Chạy từ Bot_auto. `P=~/SacNuocAutoClick/.venv/bin/python`, `D=/private/tmp/hlm_dno.AUJB1mGb`, `A=/private/tmp/claude-501/s/457364351353/scratchpad/agent_td`.
Trong các lệnh dưới, `R` là mã bản gốc hoặc `sua` cho cây làm việc. Script nạp hai mô-đun não và JSON theo R, giữ bộ kiểm có ca mới.

- `do_dac/nang.sh "$P" -u nao_pro/kiem_pro.py --ban-tay` · mã 0, **244 đạt, 0 sai** (238 cũ + 6 mới).
- `do_dac/nang.sh "$P" -I "$D/nap_hlm_dno.py" "$R" tay` · cd53e51 → sửa. 6 ca mới sai cả 6 → đạt cả 6.
- Ô 143 bịt xa, tia cuối quãng ở 158. Hướng xuống → trái. Tia 98 và bom mới ở 112 sau 12,5 ms, có hoặc không chặn 143 đều xuống → trái. Nếu tiếp tục xuống, phím cũ trượt tới x = 326,11 và chồng 331,66 px². Khi tìm lại qua 82, não bỏ làn ngay.
- Tia 112 tới sau 20 ms. Ở +6,2 px não bỏ căn xuống. Ở +6,8 px vẫn đi ngang. Ca cuối kiểm đứng chờ và đi nhặt.
- `do_dac/nang.sh "$P" -I "$D/nap_hlm_dno.py" "$R" "$D/ranh_hlm_dno.py"` · từ tâm 97, phím xuống, 1 s, 3 nhịp × 14 độ trễ. Số ca sang ô kề trên 42 ca mỗi việc như sau.

| Việc | cd53e51 | Sửa |
|---|---:|---:|
| Nhặt | 21 | 0 |
| Farm | 14 | 0 |
| Chờ | 21 | 21 |

Số nhặt trước sửa khác 14/42 của phiên soi trên 967476d. Bản cd53e51 đã bật `luon` cho nhặt.

- `do_dac/nang.sh "$P" -I "$D/canh_hlm_dno.py"` · `do/canh.py` trận 060749, mỗi cảnh 5 s, trễ 1 nhịp. Từ 62,0 s và 152,0 s đều dính 0, hết đường 0.
- `MODE21=tat do_dac/nang.sh "$P" -I "$D/nap_hlm_dno.py" "$R" "$D/bam_hlm_dno.py"` · 94bdb85 và bản sửa tắt điểm nửa ô. Trận 012959, hạt 20261222, đồng hồ 100, hướng thật và byte kíp từ bản ghi.
- Trùng cả 7.746 quyết định đủ trường kèm món, 114 Space, 6 vòng xong. SHA-256 `7803fbdc1cfb2a72f86faaed9a40e3b4d0c8cbfecd4822d01b081281114aa39e`.

## Trận giả của agent
`do_dac/nang.sh "$P" -I "$D/nap_hlm_dno.py" "$R" "$A/thu_dno.py" 30 "$H" moi` với H bằng 7 và 11. Mỗi lượt 3.615 nhịp. Từ cd53e51 sang bản sửa.

| Hạt và bàn | Nhịp trên đường | Bom | Vòng xong |
|---|---:|---:|---:|
| 7 trống | 1.704 → 1.504 | 25 → 30 | 4 → 2 |
| 7 có khối | 1.500 → 1.486 | 31 → 28 | 4 → 2 |
| 11 trống | 1.701 → 1.753 | 26 → 28 | 2 → 1 |
| 11 có khối | 1.462 → 1.479 | 31 → 29 | 2 → 2 |
| Tổng 14.460 nhịp | 44,03% → 43,03% | 113 → 115 | 12 → 7 |

Cả hai bản đều dính 0 và hết đường 0 trên bốn lượt.
Đối chứng cùng lệnh với `R=chi7` (nạp riêng `duong_nc.py` của cd53e51 trong bộ nhớ, giữ JSON và não đã sửa). Chỉ áp #7 được 41,65%, 116 bom, 11 vòng xong (2/2/3/4), dính 0, hết đường 0. Khi thêm #5 và #6, chênh 4 vòng tập trung ở hạt 11. Chưa tách riêng ảnh hưởng của từng lỗi.

## Điều còn lo
- Số vòng xong giảm 5/12. Tỉ lệ đi nửa ô còn xa mong muốn trên 90%. Trận giả chưa thẩm định, máy đứng yên, không mô phỏng va chạm. Chưa thể suy ra mức giảm trong lô thật.
- Việc `cho` vẫn vượt ranh 21/42. Giữ theo đề. Biên thử trượt dùng p95 nên chưa bao hết các lần trễ lớn.
- Đã xong #5, #6, #7 và tự kiểm. `git diff --check HEAD -- nao_pro` sạch. Không chạy bộ lọc dài hoặc trận thật. Không commit.
<!-- DU -->
