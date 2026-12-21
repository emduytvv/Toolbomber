# Bước 3 gói B – Bóng điều khiển, sửa lần 2
Chỉ xử lý phát hiện 7 đã chốt. Mốc so là ec89586. Đầu phiên HEAD ff1e7d0 không khác mốc ở phần não.
Giữ mốc kích tối thiểu 120 ms, các cửa an toàn và cách đặt quả lẻ.

## Thay đổi
- `nao_pro/thong_so_pro.json` chỉ đổi `cum.giu_kich` từ 0,45 về 0, thêm `cum.cum_bom_dich=false` và giải thích trong `cum._`.
- `nao_pro/lap_don.py`, `MAC_DINH`, `LapDon.giu` bỏ giữ ngay trước khi xét P khi thời gian giữ bằng 0. Nhánh kích sẵn có vẫn gọi `kq_kich_nhip` để ghi P.
- `cum_tai` chỉ lấy `b[4] is True`. `mo_kip` đếm số quả này khi ghi điểm cụm. `danh_dau` dùng cùng bộ lọc. Nếu bật lại giữ, chỉ bom đúng chủ mới được tính để giữ.
- Không có cụm thì `mo_kip` trả về ngay để `MonDanh._mo` xét quả lẻ y như cũ. Giữ toàn bộ ID và vùng nổ lây, kể cả bom địch. Không sửa mon_danh.py.
- `nao_pro/kiem_pro.py`, `kiem_cum` thêm 5 ca. Cả 5 sai trên ec89586, đạt trên bản sửa. Kiểm 119 ms chưa đủ, 125 ms cửa bác, 140 ms cửa cho thì kích và ghi P = 0. Kiểm bom địch, hỗn hợp, chưa rõ chủ và đặt lẻ.

## Tự kiểm
PY là `~/SacNuocAutoClick/.venv/bin/python`. D là `/private/tmp/kip3b.j5SxD3Xi`. Chạy từ Bot_auto.
- `do_dac/nang.sh "$PY" nao_pro/kiem_pro.py --ban-tay` đạt 176/181. Năm ca cũ dat_cum, kich_giu, kich_khong_giu, keo_bo, cum_som cần cấu hình trước khi đổi luật. Chưa sửa các ca này vì đề chỉ cho thêm ca.
- `do_dac/nang.sh "$PY" -I "$D/tay_kip_hlm.py" TAG` chạy toàn bộ bàn tay. TAG cu (ec89586) đạt 176/176. TAG cauhinhcu dùng bản sửa với hai giá trị cũ trong bộ nhớ đạt 181/181. Năm ca mới vẫn dùng luật mới. Lệnh mặc định ở trên vẫn trả mã 1.
- `do_dac/nang.sh "$PY" -I "$D/thu_cum_hlm.py" TAG` với TAG cu đạt 32/37. TAG cauhinhcu chạy bản sửa với cấu hình cũ riêng trong bộ nhớ đạt 37/37. Các ca mới tự chọn luật mới.
- `do_dac/nang.sh "$PY" nao_pro/vong_pro.py --xem do_dac/ban_ghi/20261221_GIO_pro.jsonl.gz` thoát 0 cả hai. p50/p99 khi chạy song song ở 182502 là 2,94/6,63 ms, 183131 là 3,43/7,79 ms.

## Phát lại
Lô 17d gồm 170501, 170815, 171132. Lô 18 gồm 182502, 182816, 183131. Mọi so sánh dùng cùng bản ghi và đồng hồ giả 25 µs mỗi lần đọc.
- `do_dac/nang.sh "$PY" -I "$D/gio_kip_hlm.py" TAG GIO` với cu/moi. Cố định 18 lần đặt thật, suy giờ gửi từ mẫu kích trừ dat_kich. Khôi phục cờ điều khiển từ byte 0x5c của tho_bong. Tính lại cụm mỗi bản. Chạy lại cửa kích trên đường đi đã ghi. Không dự đoán trận thật sẽ rẽ ra sao.

| Lô | Có kích | Đặt tới kích trung vị (s) | Lâu nhất (s) |
|---|---:|---:|---:|
| 17d | 8/9 → 9/9 | 0,150 → 0,166 | 0,438 → 0,438 |
| 18 | 9/9 → 9/9 | 0,205 → 0,192 | 0,681 → 0,286 |
| Chung | 17/18 → 18/18 | 0,176 → 0,1765 | 0,681 → 0,438 |

Ở 170501, bản nền không kích kịp một quả trước khi nó mất khỏi mẫu. Bản sửa kích sau 0,269 s. Hai cú ở 182502 giảm từ 0,681/0,642 xuống 0,213/0,192 s.
Chỉ so 17 cặp đều kích được thì trung vị chung vẫn 0,176 s. Cả 18 cú bản sửa có P, sớm nhất 0,121 s. Ở 171132 một cú ghi thật 0,482 s nhưng cả hai bản phát lại là 0,123 s.
- `do_dac/nang.sh "$PY" -I "$D/dem_kip_hlm.py" TAG 183131` so theo nhịp (giờ mẫu, quyết định, món). TAG bat0 bật riêng cum_bom_dich và bat khôi phục cả giu_kich=0,45. Cả hai khác cu 0/14.540 nhịp. Phép này thiếu cờ nhận bóng điều khiển nên chỉ kiểm được phần đặt.
- `do_dac/nang.sh "$PY" -I "$D/gio_kip_hlm.py" bat 182502` phục hồi cả hai thông số, giờ kích trùng nền 3/3, kể cả hai cú giữ. Bật riêng quyền tính bom địch không tự bật giữ.

### Để não tự chọn chỗ đặt
`PYTHONHASHSEED=0 do_dac/nang.sh "$PY" -I "$D/day_kip_hlm.py" TAG GIO` với cu/moi, khôi phục cờ 0x5c theo ID. Đếm pro_cum_kip trên 86.904 nhịp mỗi bản. Phát lại bat ở 182502 khác nền 0/14.526 quyết định, giữ 0,468 s như nền.

| Lô | Mở cụm theo thứ tự trận | Tổng | Lần đặt mọi kiểu | Có dat_kich | Trung vị / lâu nhất (s) |
|---|---|---:|---:|---:|---|
| 17d | 3/2/3 → 5/2/2 | 8 → 9 | 12 → 13 | 5 → 8 | 0,182 / 0,514 → 0,285 / 0,514 |
| 18 | 0/2/4 → 0/0/1 | 6 → 1 | 12 → 8 | 5 → 6 | 0,250 / 0,688 → 0,2475 / 0,581 |
| Chung | | 14 → 10 | 24 → 21 | 10 → 14 | 0,2185 / 0,688 → 0,277 / 0,581 |

Trung vị tự chọn tăng trên hai tập cú khác nhau. Bản ghi vẫn hiện bóng và trừ món theo trận thật nên có thể đặt lại hoặc kích bóng khác lần dự định. Chỉ tính thời gian khi có dat_kich. Dùng bảng cố định 18 lần đặt để tách tác động của bỏ giữ.
Việc còn dở là thống nhất cấu hình cho năm ca cũ. Đề xuất ghim riêng cum_bom_dich=true, giu_kich=0,45 ở hàm dựng của nhóm cũ, giữ nguyên phép kiểm.
Không thay đổi ngoài đề. Không chạy bộ lọc, không vào game, không commit.
<!-- DU -->
