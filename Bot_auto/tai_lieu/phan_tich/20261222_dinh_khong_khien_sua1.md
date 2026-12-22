# HLM36 · Sửa Đinh lướt · 22/12/2026

W là `~/BomberTool/.claude/worktrees/agent-a099c8f3639f616ab/Bot_auto`. HEAD lúc bắt đầu là `aceb00047564406d3e79c02ddec77f9e3ec33d44`. W sạch trước khi sửa. Mốc so lưới là `d54584d`.

**Kết quả chính.** Bàn tay pro có 329 dòng ĐẠT, 0 SAI. Boss đạt 59/59. Trên 900 ca, dính giảm từ 9 xuống 1. Nổ an toàn giảm 8 ca. Hao tăng 16 ca. Chưa biết mức hao trong trận thật.

## Diff theo file và hàm

| File trong W | Hàm hoặc khoá | Thay đổi |
|---|---|---|
| `mon/don_no.py` | `Dinh.mo_luot`, `doi_huong`, `_nhip_luot` | #8. Cờ `chong_dao` mặc định tắt cho boss. Pro chỉ giữ `t_x` nếu mẫu mới đi ra hơn 0,3 px và giữ đúng phím. Thân lùi hoặc phím ngược thì xoá mốc. Dùng lại `LUOT["yen"]` 20 ms để chờ hết trớn ngược. Đổi hướng cũng quên mốc cũ. #9a. Nhớ riêng `thay_san` theo từng đòn. |
| `nao_pro/thong_so_pro.json` | `mon.luot_chong_dao` | Chỉ thêm khoá này, giá trị `true`. Giữ `luot_doi_nhip=false`. |
| `nao_pro/mon_danh.py` | `MonDanh.xoa`, `duyet_luot` | #8. Gắn cờ cho đối tượng Đinh của pro. #6a. Khi chưa bấm và chưa thấy Đinh, gọi lại `xet_luot` cho hướng chính bằng cách loại hướng đối diện. Hướng chính bị bác thì thử hướng kia theo `dinh_doi_huong`. Phải qua cả `xet_luot` và cửa sống. |
| `nao_pro/nao_pro.py` | Chỉ `NaoPro._nhip_luot` | #6a. Nhịp đổi hướng chưa bấm. Nhịp sau duyệt lại trước khi bấm. #9a. Ghi nhận sàn trước khi có thể bị bác đường. Đã thấy Đinh thì dùng khoá chung cũ khi bỏ. Không gán giờ bấm cho Đinh bất ngờ hiện. Nếu nó mất trước khi tự bấm thì bỏ đòn. #12. Chuyển thông tin bỏ đòn cho bộ nhận Đinh ngay trong nhịp. |
| `nao_pro/mon_danh.py` | `_bam_khien`, `_bam`, `lao`, `nhip`, `_mo`, `cuu` | #2a. Mỗi lệnh khiên đã vào `nao.bam` ghi đúng một `pro_bam_khien` với `mon`, `ly_do`, `gio`. Các lý do là `dinh`, `kip_ket`, `lao`, `cuu`, `khac`. Lệnh bị từ chối không ghi. Giữ các sự kiện cũ. |
| `nao_pro/mon_danh.py` | `xoa`, `_bam`, `doc`, `_nhan_dinh`, `_dinh` | #9a và #12. Lưu riêng ô, giờ lệnh và số Đinh trước khi túi trừ. Khi đòn bỏ, chỉ nhận Đinh vừa xếp nếu túi giảm và sàn khớp ô. Cho phép hai tín hiệu đến ngược thứ tự. Nhớ đến 1,5 s sau bỏ, cả lướt lẫn khiên sẵn. Đinh đã thấy rồi mất thì quên. Khi có lệnh mới, bỏ yêu cầu cũ chưa có bằng chứng trừ túi để tránh nhận hai ô cho một lần trừ. |
| `nao_pro/kiem_pro.py` | `kiem_dinh_sua1` và chỗ gọi trong `--ban-tay` | Chỉ thêm 12 ca. Không sửa hay xoá ca cũ. |

## Bàn tay mới

- 2 ca #8 kiểm thân quay lại sau 24,9 ms ở hai hướng, đứng yên, phím đảo, hết trớn, lướt lại và mặc định boss.
- 2 ca #6a kiểm Keo dưới chân, hai lối bị chặn, Keo ô bên, Bẫy ô chéo, đổi hướng và bàn trống.
- 4 ca #9a, #12, #15 kiểm khoá 0,59 và 0,61 s, có khiên sẵn, Đinh lạ, Đinh cũ hiện ở đòn mới, túi đến trước hoặc sau sàn, không trừ túi, nhận sau 1,10 và 1,49 s, hết hạn sau 1,51 s.
- 4 ca #13 và #2a kiểm 1,84 / 1,85 / 1,86 s với P do não tính, bỏ sau bấm, cứu khi hết đường và tia tới sau 0,20 s, kíp kẹt, lao, nhánh Đinh cũ khi tắt cấm và lý do mặc định.
- Đối chiếu trên HEAD, cả 12 ca đều SAI. Bản cũ mở đúng ở 1,86 s. Ca này sai ở bước nhận trễ sau bỏ. Bản cũ vẫn cứu nhưng thiếu lý do tại lệnh. Ca khoá sai ở nhánh thấy sàn. Không hạ ngưỡng để làm ca sai.

## Số đo và lệnh

Chạy từ W. Các script tạm dùng `-I -B`, có chốt `__main__`. Từng lệnh nặng chạy riêng qua `nang.sh`.

```sh
PY=~/SacNuocAutoClick/.venv/bin/python
D=/private/tmp/hlm36-sua1.thazuvnH
F=~/BomberTool/Bot_auto/do_dac/ban_ghi/20261222_122046_pro.jsonl.gz
export PYTHONDONTWRITEBYTECODE=1
do_dac/nang.sh "$PY" nao_pro/kiem_pro.py --ban-tay
do_dac/nang.sh "$PY" -I -B "$D/doi_chieu_hlm36.py"
do_dac/nang.sh "$PY" -I -B "$D/thu_hlm36_sua.py"
do_dac/nang.sh "$PY" nao_boss_moi/kiem_boss.py --ban-tay
do_dac/nang.sh "$PY" -I -B "$D/luoi_hlm36_sua.py" "$F"
do_dac/nang.sh "$PY" -I -B "$D/so_lai_hlm36.py" "$F" 674
do_dac/nang.sh "$PY" -I -B "$D/so_lai_hlm36.py" "$F" 12 113
do_dac/nang.sh "$PY" nao_pro/vong_pro.py --xem "$F"
do_dac/nang.sh "$PY" -I -B "$D/pham_vi_hlm36.py"
git diff --check
```

- Bàn tay pro theo cách đếm của đề, trước sửa 317 ĐẠT, 0 SAI, sau sửa 329 ĐẠT, 0 SAI. Cả hai có một dòng tổng riêng `ĐẠT HẾT` ở dòng 35. Bỏ dòng này thì có 316 và 328 dòng ca. Chênh đúng 12 ca. Mã thoát 0.
- Chạy riêng 12 ca mới trên mã và JSON HEAD nạp trong bộ nhớ, 0 đạt và 12 sai. Trên W đạt 12, sai 0.
- Bàn tay boss đạt 59, sai 0. Không tính dòng tổng ĐẠT HẾT. Mã thoát 0.
- Phát lại trọn trận 122046 qua `--xem`, mã thoát 0, không có Traceback. Dòng cuối báo p50 2,80 ms và p99 5,09 ms. Không thấy `pro_luot_mo` hay `pro_bam_khien` trong log phát lại. Lượt này chỉ kiểm không văng.
- `git diff --check` sạch. Kiểm riêng JSON chỉ thêm một khoá. Bỏ hàm và lời gọi mới khỏi bản đọc trong bộ nhớ thì `kiem_pro.py` khớp nguyên văn HEAD. Ngoài `_nhip_luot`, `nao_pro.py` khớp HEAD.
- Lưới #8 dùng 13.548 mẫu `nguoi` của trận 122046. Cùng `kiem_luot.choi`, cùng cách lấy đoạn 160 khoảng nhịp của phiên soi. Mỗi ca j từ 0 tới 899 bắt đầu ở `j*101 % (len(dt)-160)`. Đọc `mon/don_no.py` của hai bản cũ bằng `git show` trong bộ nhớ. W dùng cờ pro theo JSON. Không bật đợi nhịp.

| Bản | Nổ an toàn | Bỏ trước khi tiêu | Dính | Hao |
|---|---:|---:|---:|---:|
| d54584d | 786 | 104 | 9 | 1 |
| HEAD aceb000 | 786 | 104 | 9 | 1 |
| W sau sửa | 778 | 104 | 1 | 17 |

Từng cặp ca có 770 an toàn ở cả hai bản, 104 cùng bỏ, 1 cùng dính, 1 cùng hao. Có 8 ca dính chuyển sang an toàn. Có 16 ca an toàn chuyển sang hao do hết hạn `qua_lau`. Tỷ lệ nổ an toàn trên toàn lưới giảm 0,89 điểm phần trăm. Không chỉnh thông số để bù.

## Điều còn lo và việc còn dở

- Ca j = 674 vẫn dính ở cả ba bản. Tốc 333 px/s, lệch ngang −10 px, lệch dọc 13,5 px, phím trễ 2 nhịp, nổ 39 ms. Space tại 107,4 ms khi thân đang ra, phím phải, lệch 6,76 px. Mẫu 124,7 ms thân vẫn ở 6,76 px. Không có phím ngược. Chỉ ghi nhận.
- Các ca hao mới có thể làm tăng Đinh nằm sàn. Bộ nhận trễ chỉ nhớ ô để dọn khi có dịp. Không thêm đường quay lại dọn. Túi và ô là bằng chứng gián tiếp, không có mã chủ Đinh.
- `pro_bam_khien` đếm lệnh của não. Muốn biết số khiên tiêu thật cần đối chiếu túi. Khoá chung cũ khi có khiên sẵn vẫn có hạn chế #10.
- Cần lưu ý khi phát lại. `MonDanh.doc` nhận cả `tho_bay`, còn `theo_bay` dựng `o_bay` chỉ từ `tho.bay`. Nếu chỉ có `tho_bay`, tình thế lướt có thể thiếu bẫy. Giữ nguyên phần đọc này theo phạm vi.
- Ngoài đề không sửa gì. Không nới ngưỡng, không bật đợi nhịp, không thêm đường bật khiên. Không sửa mã cây chính. Không commit. Không tự chạy thước chấm, diễn tập, trễ, trận thật hay soi lại độc lập.
<!-- DU -->
