# Gói C sau lô 12 và 13

Nền 4759c22. Giữ `mon.kip_lech=false` của người điều phối. Không đổi thông số.
1. `cua_pro.py / duyet_dung` xét máy thả và đường sau tia trước khi trả `ngoai`.
2. `mon_danh.py / nhip_lech, _dung_nhip` xét lại lúc nhả, đợi yên, chờ kích và chờ nổ. Bỏ tư thế thì `NaoPro.quyet` tính đủ ngay.
3. `MonDanh._bam, gio_gui, _theo_kich` lấy giờ ngay sau gửi từ lịch nhả ô số và Space. Chờ 120/50 ms từ mốc đó. Phát lại dùng giờ mô phỏng.
4. `CuaPro.giu_nem` xét đường qua tâm rồi trượt. Tìm lại lối ra lúc được nhả và sau quãng trôi. Hết đường thì không ép.
5. `MonDanh._nem` chỉ nhận lệch trên 12 px khi ném dọc trong dải nem_x và đi qua cửa đứng lệch. Không mở lối rẽ.
6. `NaoPro._lech_chon, _lech_cho, _nhan_vong, _bo_vong` nhớ cửa xa nhất đã thử. Ghi `pro_tha_lech_khong` một lần theo giờ dựng và gốc khi chưa vào góc. Gộp cả đổi A → B → A.

| Phép kiểm | Trước | Sau |
|---|---|---|
| a. Bàn tay | 11 ca mới đều sai trên 4759c22 | JSON hiện tại 111/112 cũ + 11/11 mới, mã 1. JSON gốc 123/123, mã 0 |
| b. ĐK 97, máy ở 98 | +18,9 bác, +19,0 cho | Cả hai bác may_tha |
| c. 104651 tắt bốn công tắc | e4ed044 có 13.467 dòng quyết định | 13.467 dòng, khác 0 |
| d. 110436, 111734 | — | 2/2 mã 0, không văng |

Ca cũ `kip_lech()` dùng mặc định cho lượt bật. Khi JSON tắt, cả hai lượt đều tắt. Ca này đã sai trước khi vá. Vì chỉ được thêm ca, chưa sửa lời gọi đầu thành `kip({"kip_lech": True})`.
Ca dựng 119,04 ms chưa kích, 121 ms kích được. 49,91 ms còn giữ mặt. Ném dọc 19,4 px trúng, không dính.
Lệnh chạy từ Bot_auto với `P=~/SacNuocAutoClick/.venv/bin/python`, `D=/private/tmp/hlm36c.1FoikCEL`.
- a,b `do_dac/nang.sh "$P" nao_pro/kiem_pro.py --ban-tay`. Đối chứng `do_dac/nang.sh "$P" -I "$D/kiem_can_c.py" cu` và `goc` (JSON gốc trong tiến trình riêng).
- c `do_dac/nang.sh "$P" -I "$D/so_c_hlm.py" "$D/e4ed044" do_dac/ban_ghi/20261221_104651_pro.jsonl.gz --dong-ho --nhip 0 999`.
  Lặp với `"$PWD"` và `--doi '{"mon.nem_lech":false,"mon.kip_lech":false,"mon.giu_mat_chac":false,"mon.kich_sau_dat":0.0}'`. So các dòng NHIP bằng diff.
- d `do_dac/nang.sh "$P" nao_pro/vong_pro.py --xem do_dac/ban_ghi/20261221_${f}_pro.jsonl.gz` với f là 110436 và 111734.
Đếm bằng `do_dac/nang.sh "$P" -I "$D/do_so_vong_c.py"`. Hai lần xem có 107 và 116 sự kiện không vào góc, không trùng theo giờ dựng và gốc. Một gốc ô 177 đã mất, không có ID.
Chưa đo phím trực tiếp. Nếu lịch nhả món đã mất, lấy mẫu tiếp làm mốc chờ để tránh bấm sớm.
<!-- DU -->
