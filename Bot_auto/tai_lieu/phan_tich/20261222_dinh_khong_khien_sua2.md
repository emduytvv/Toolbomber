# HLM36 · Sửa Đinh vòng 2 · 23/12/2026

W là `~/BomberTool/.claude/worktrees/agent-a099c8f3639f616ab/Bot_auto`. HEAD trước sửa là `6f152dec4af55ed6a5c471de809f4870a33b4fce`. W sạch trước sửa. Mốc cũ `d54584d`. Giữ ngoài #7 theo phán quyết Claude chính.

## Diff theo file và hàm

- `mon/don_no.py` · `Dinh.mo_luot`, `doi_huong`, `_nhip_luot`. #2 và #3. Chỉ khi bật `chong_dao`, đã lỡ cửa Space và quay về thì giữ lùi tới lệch ≤ 5 px theo hướng chạy. Cần hai mẫu phím ra liền nhau, mẫu mới phải đi ra hơn 0,3 px. Giữ cửa 20 ms và các điều kiện Space cũ. Mở lại hoặc đổi hướng thì quên phím cũ và trạng thái lùi.
- `nao_pro/mon_danh.py` · `duyet_lui` và `nao_pro/nao_pro.py` · `_nhip_luot`. #2 và #3. Trước khi trả phím lùi, phải qua duyệt hướng ra, `xet_luot` phía lùi và `san.doan` từ chỗ đứng tới mốc 5 px. Gọi lại `cua.duyet_luot` với điểm vào là mốc lùi, thời gian 20 ms và đường chạy ra. Nếu bị bác thì nhả phím. Không sửa cửa.
- `nao_pro/mon_danh.py` · `duyet_luot`. #9. Xét lại hướng chính bằng `xet_luot` tới tận nhịp Space. Kể cả Đinh mới hiện, đã bấm, đang chờ hoặc đang dọn. Đổi hướng phải qua `xet_luot` và cửa sống.
- `mon/don_no.py` · `Dinh.t_pin`, `mo_luot`, `bo`, `_nhip_luot`. `nao_pro/mon_danh.py` · `_don_dinh`, `_duyet_luot`, `_nhan_dinh` (chú thích). #7a. Giờ bấm thật là `t_bam_pin`. Giờ mở dọn là `t_don`. Đòn dọn không sinh bản ghi bấm. Giữ giao diện `t_pin` làm mốc tính hạn, vì ca C1 cũ yêu cầu mốc này bằng giờ mở dọn. Khi Đinh mất trước Space thì huỷ dọn. Đã Space thì tiếp tục thoát tia như cũ.
- `nao_pro/nao_pro.py` · chỉ `_nhip_luot`. #5 và #7a. Dùng chung hàm con `xong` cho các nhánh kết thúc, kể cả trễ mạng, ngắt và quá hạn. Đã thấy sàn hoặc đã bấm thì khoá chung theo công thức cũ. Xoá dấu dọn khi xong. `nao_pro/mon_danh.py` · tách `dinh_tren_san` từ `doc` để nhánh ngắt thấy Đinh ngay cả khi chưa dựng sân.
- `mon/don_no.py` · `xet_luot`. `nao_pro/mon_danh.py` · `_don_dinh`, `duyet_luot`, `duyet_lui`. #8. Bỏ qua `o_vua_hut` riêng khi dọn Đinh mình đã xác nhận và Đinh còn trên ô. Không xoá dấu hụt. Lần thử thường vẫn bị chặn.
- `nao_pro/kiem_pro.py` · chỉ thêm `kiem_dinh_sua2` và lời gọi. Có 9 ca. #11 kiểm cả `LapDon._p_nhe` và mở thật ở 1,84 / 1,85 / 1,86 s sau khi bỏ vì trễ. #12 thử kíp ô 98 ở 0,59 / 0,61 s sau khi bỏ ở 1,31 s, trễ mạng và ngắt. Các ca khác kiểm lùi hai hướng, phím ra hai mẫu, cửa bác lùi, bẫy trước Space, huỷ dọn và dọn Đinh hiện trễ.

## Lưới vật lý

| Lưới | Bản | An toàn | Bỏ | Hao | Dính |
|---|---|---:|---:|---:|---:|
| 900 | d54584d | 786 | 104 | 1 | 9 |
| 900 | 6f152de | 778 | 104 | 17 | 1 |
| 900 | W mới | 795 | 104 | 1 | 0 |
| 3.600 | d54584d | 3.187 | 383 | 0 | 30 |
| 3.600 | 6f152de | 3.135 | 383 | 81 | 1 |
| 3.600 | W mới | 3.217 | 383 | 0 | 0 |
| 1.800 | d54584d | 1.543 | 197 | 2 | 58 |
| 1.800 | 6f152de | 1.596 | 197 | 6 | 1 |
| 1.800 | W mới | 1.601 | 197 | 2 | 0 |

Dùng cùng `kiem_luot.choi`. Hai bản cũ lấy `mon/don_no.py` và JSON bằng `git show` trong bộ nhớ. Cờ chống đảo theo cấu hình từng bản. Không bật đợi nhịp. Cách lấy nhịp đúng như phiên soi 2.

- 900 ca lấy 13.548 mẫu `nguoi` trận 122046. Đoạn 160 khoảng nhịp bắt đầu tại `j*101 % (len(dt)-160)`.
- 3.600 ca lấy 450 đoạn mỗi trận 085603, 085916, 122353, 122709, 125856, 130210, 152905 và 153220. Chọn trong khoảng giây 5–150 với hạt 673. Hai hướng đối xứng.
- 1.800 ca dùng lại 900 đoạn với thời gian nổ 35 ms, phím trễ 1 và 2 nhịp.

## Các kiểm khác

- Bàn tay pro nền đạt 328 ca, sai 0. W đạt 337 ca, sai 0. Cả hai trả mã 0. Đếm cả dòng tổng `ĐẠT HẾT` là 329 và 338 dòng ĐẠT.
- 9 ca mới chạy riêng trên mã 6f152de nạp trong bộ nhớ đều SAI, không có ngoại lệ. Trên W đạt cả 9. Hai phần đã đúng ở bản cũ là ngưỡng 1,85 s và khoá khi quá hạn sau bấm. Hai ca ghép còn thử cả nhánh trễ mạng và ngắt, nơi bản cũ sai.
- Thử đột biến trong bộ nhớ, mỗi lần một lỗi. Hạ riêng ngưỡng ở `LapDon._p_nhe` xuống 1,1 s thì ca #11 SAI. Cho khoá riêng khi đã bấm và thấy sàn thì ca #12 SAI. Không sửa file bộ chọn món.
- Bàn tay boss đạt 59 ca, sai 0. Mã thoát 0.
- Phát lại trọn 122046 qua `--xem`, mã thoát 0, không có Traceback. Dòng cuối ghi p50 2,77 ms, p99 5,21 ms. Không có `pro_luot_mo` trong log, nên chỉ kết luận không văng.
- Máy báo `nice: setpriority: Operation not permitted` khi chạy qua `nang.sh`. Các lệnh vẫn chạy lần lượt. Không dùng số thời gian để chấm.
- Dựng thêm máy ngõ cụt (5,2), mình (5,5), nối bàn vật lý với `NaoPro._nhip_luot` và cửa pro. Thử đúng 16 ca hao mới của 6f152de và j674. Cả 17 nổ đúng ô, không dính. Các chỉ số j là 12, 31, 38, 113, 212, 217, 253, 274, 368, 399, 400, 552, 554, 562, 571, 757, 674. Bàn tự dựng chỉ kiểm bổ sung.
- `git diff --check` sạch. Đối chiếu nội dung cho thấy `nao_pro.py` chỉ thay trong `_nhip_luot`. Bỏ phần thêm mới khỏi bản đọc trong bộ nhớ thì `kiem_pro.py` trùng nguyên văn 6f152de. JSON không đổi.

## Lệnh đã dùng

Từ W. Chạy từng lệnh nặng qua `nang.sh`. Các script tạm nằm trong thư mục con mới dưới `/private/tmp`.

```sh
PY=~/SacNuocAutoClick/.venv/bin/python
D=/private/tmp/hlm36-sua2.i72qBTNU
G=~/BomberTool/Bot_auto/do_dac/ban_ghi
export PYTHONDONTWRITEBYTECODE=1
do_dac/nang.sh "$PY" nao_pro/kiem_pro.py --ban-tay
do_dac/nang.sh "$PY" -I -B "$D/hlm36s2_tay.py" cu
do_dac/nang.sh "$PY" -I -B "$D/hlm36s2_tay.py"
do_dac/nang.sh "$PY" -I -B "$D/hlm36s2_luoi.py" "$G"
do_dac/nang.sh "$PY" nao_boss_moi/kiem_boss.py --ban-tay
do_dac/nang.sh "$PY" -I -B "$D/hlm36s2_cua.py" "$G"
do_dac/nang.sh "$PY" -I -B "$D/hlm36s2_xacminh.py"
do_dac/nang.sh "$PY" nao_pro/vong_pro.py --xem "$G/20261222_122046_pro.jsonl.gz"
git diff --check
```

## Điều còn lo và việc còn dở

- Các lưới chỉ mượn nhịp bản ghi. Chưa đo số dính, hao, sót thật. Ca hao còn ở j0 của lưới 900 và j0, j1 của lưới 1.800. Các bản cũ cũng hao ở đó.
- Duyệt phía lùi dùng đủ điều kiện `xet_luot` hướng ngược, kể cả ô chéo. Bảo thủ khi chỉ lùi trong một ô. Có thể phải nhả và đợi nếu phía sau chật.
- #7 giữ nguyên theo phán quyết. Khi có hai lệnh mà túi trừ rất trễ, vẫn có thể gán sai chủ Đinh.
- Không thay đổi ngoài đề. Không đổi thông số, không nới ngưỡng, không bật `luot_doi_nhip`, không thêm đường bật khiên. Không sửa mã cây chính. Không commit. Không tự chạy thước chấm, diễn tập, trễ, trận thật hay soi độc lập.
<!-- DU -->
