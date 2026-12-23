# Sửa thước nháp đi theo ray HLM36 · 23/12/2026

**Chưa thẩm định.** Cùng bảy bản ghi, cùng pha đánh. Chỉ đổi cách đo. Chưa có đích đạt.

| Vạch b | Ô trên đường / lần vô cớ | Lần vô cớ | Lần/phút | % giờ ngoài vô cớ |
|---|---:|---:|---:|---:|
| Lô 26 trước → sau | 1,902 → 1,554 | 488 → 594 | 50,5 → 61,5 | 54,2 → 69,8 |
| Lô 27 trước → sau | 3,685 → 2,823 | 341 → 444 | 55,2 → 71,9 | 34,1 → 45,7 |

Nguyên nhân lớn nhất là những khúc trước đây gọi là cắt quá dù chưa xác định được góc cắt. Nguyên nhân kế là một sự kiện từng miễn trọn khúc dài. Bảng chuyển nhóm bên dưới tách hai phần này. Lệch nhỏ có nhóm riêng, không cộng vào số lần vô cớ.

## Phạm vi và bản chạy

- Trước sửa là `541265e`. Mã Git của tệp thước là `9e4625aea253aac020d3b1fd2cb0f992335d7c87`. Đã chạy và lưu đầu ra trước khi sửa.
- Sau sửa là `PHIEN_BAN = "ray-nhap-20261223-sua1"`. Mã Git của tệp là `f3ecb9d72717d7910f7e8d0e6e0df43ef50e3371`.
- Chỉ sửa `do_dac/thu_nua_o/di_ray/do_ray_nhap.py` và viết báo cáo này. Thước thêm 456 dòng, bỏ 162 dòng so với bản trước. Không đổi thông số dự án. Không thêm đích hay số kết quả trận. Không đổi dải đo. Không sửa não, thiết kế, bộ chấm hoặc ca bàn tay.
- Không có thay đổi ngoài đề. Tệp kiểm chéo và đầu ra tạm nằm trong thư mục mới dưới `/private/tmp`. Không mở game, phát lại, gọi não, chạy kiểm dài hay tạo commit.

## Kiểm đã chạy

Từ `~/BomberTool/Bot_auto`, cùng hai lệnh cho trước và sau.

```sh
PY=~/SacNuocAutoClick/.venv/bin/python
F=do_dac/thu_nua_o/di_ray/do_ray_nhap.py
"$PY" "$F" --tu-kiem
do_dac/nang.sh "$PY" "$F"
```

| Phép kiểm | Trước | Sau |
|---|---:|---:|
| 42 dòng gốc theo luật của từng bản | 42 đúng | 42 đúng |
| 28 dòng mới, cùng kỳ vọng | 28 sai | 28 đúng |
| Tổng tự kiểm của bản sửa | — | **70/70 đúng** |

Để chạy ngược, lấy mã bằng `git show 541265e:Bot_auto/do_dac/thu_nua_o/di_ray/do_ray_nhap.py`. Nạp vào bộ nhớ với đường dẫn tệp thật. Chỉ thêm hàm `kiem_sua` của bản mới vào không gian tên cũ rồi gọi hàm. Dùng Python `-I -B` cho các script tạm. Cả 28 dòng đều chạy tới so sánh. Không có lỗi nạp hàm. Hai dòng đầu thử cách hiển thị thiếu mẫu và 0 lỗi. Dòng 1c thử thương số 117 / 40 / 1.

Các lệnh nặng đều qua `do_dac/nang.sh`. Có cảnh báo `nice: setpriority: Operation not permitted`. Hai lượt đo chính đều thoát mã 0, đủ bảy trận và bảng đối chiếu cuối. Khi kiểm chéo, lần đầu biến `D` bị trình bọc dùng lại. Đã lấy thư mục tạm theo `__file__` rồi chạy xong. `git diff --check` sạch.

### Chín dòng gốc phải đổi kết quả

Không đổi đầu vào. Giữ nguyên bảng ca và kỳ vọng gốc. Bảng `doi_nhom` ghi đè đúng chín dòng này cho cả a và b.

| Dòng | Trước → sau | Vì sao |
|---|---|---|
| 4.5 | iv → vi | Hai đường dọc cùng trục. |
| 4.6 | iv, v → vi, vi | Hai góc gãy ở x = 225 và 212. B1 cần x = 220 ± 2,5. Chưa có hai lần cắt đúng để xét cắt liền. |
| 3b | i → cụt | Có ô bên trống, thiếu đường nối tiếp. |
| 3d | v → vi | Lắc giữa ô, về cùng trục. |
| 3c | v → vi | Cùng trục, một bên còn nối được. |
| 5 | v → vi | Đi quá một ô nhưng vào lại đường dọc. Thiếu cặp D và N chung Q. |
| 7d | bỏ → lệch nhỏ | Ngoài mép dưới 3 px. |
| 10b | vi → mất vệt | Hết vệt trước khi lên lại. Chỉ có ý định Đinh. |
| 12b | v → vi | Thiếu hai ô và không có Q chung. |

Giữ đủ tám vệt chuẩn của bốn ca B1 và các ảnh lật. Ca 2h mới có cả cùng mã đoạn nhưng đã qua G và khác mã đoạn mà chưa qua G. Ca 2f kiểm hai hành lang ngang, tiến 80 px theo x, 0 px theo y. Bản cũ đã tính tiến theo x đúng. Dòng này sai trên bản cũ vì trả i cho cả hai hành lang. Không tái hiện được nhận xét rằng mã cũ luôn đòi tiến dọc.

## Thay đổi theo tệp và hàm

Tất cả hàm dưới đây thuộc `do_dac/thu_nua_o/di_ray/do_ray_nhap.py`.

| Mục | Hàm | Cách làm |
|---|---|---|
| #24, #25 | `main`, `gop`, `roi_duong` | In phiên bản đầu tiên. Số chính bằng tổng px trên vạch b chia 40 rồi chia số lần vi. Lô dùng tổng tử và tổng mẫu. Báo cả giây vô cớ, % giờ pha đánh, số lần và lần/phút. Dải a để đối chiếu. |
| 2a | `dut_cap`, `dut_mang`, `doc`, `buoc`, `tinh` | Cặp liền cách quá 0,1 s hoặc có trục nhảy quá 12 px làm đứt mảng. Bỏ cả giây lẫn px của cặp. Giữ đúng 12. Không nối lượt đứng, quay lại hay cắt qua chỗ đứt. |
| 2b, 2j | `roi_duong`, `xep`, `tinh` | Giữ xác nhận lên và về 6 px. Nhích đổi vạch cùng biên và rẽ đủ bốn ô hở ≤12 px vẫn không là lần rời. Sau đó xét ngắn <6 px trước, nông <3 px sau. Chỉ đếm một lần nếu trùng. |
| 2c | `doc` | Chủ bom theo `bool(b[6])` của `cham/bang_diem.py`. Đúng ID mới của mình, không bay, ô đang bị thân đè. Dứt miễn khi thân hết đè, bom mất hoặc đổi ô. Không miễn sẵn ở mẫu đầu. |
| 2d | `co_duong`, `duong_cua`, `trung_tinh`, `do_sau` | Kiểm chính ô đang xét và ô kề. Giữ nguyên quy ước đo px theo trục chạy. |
| 2e, 2f | `di_thang`, `noi_lien` | Đo tiến theo trục vào. Giữ các mốc 20, 8, 42, 8 px của bản cũ. Nếu có ô bị kẹp thật thì ghi i. Nếu chỉ thiếu nối tiếp hai phía thì ghi cụt. |
| 2g, 2i | `goc_chung`, `trong_q`, `cat_o`, `roi_duong` | Bỏ cách đoán theo hai ô trước mặt của `phia_truoc`. Hai đường khác trục phải cùng kề Q, đúng chiều B1. Lúc rời chỉ ô chéo bị chặn. Kiểm từng P, cả mẫu trung tính, đứng và lướt vạch khác. |
| 2h | `qua_g`, `tinh` | Nhớ lần cắt gần nhất trong mảng. Dò từng cặp mẫu tới lần cắt kế. Nội suy lúc cắt x = 40c ± 3 hoặc y hình = 40r − 11,5. Kiểm tọa độ còn lại và đủ bốn ô ở thời điểm đó. Không dựa vào mã đoạn. |
| 3a | `minh_nhat`, `doc`, `chia_quang` | Xét lúc món mất, kể cả khi nhặt xa điểm rời. Mình đang sống, tự do, P hoặc thân 32 × 15 đè ô món. Loại tia và ca có máy cùng đè theo x2, y2. Chỉ xét phần món đã có mặt. Giữ trễ mất món ≤0,3 s sau khúc. |
| 3b, 3c | `moc_viec`, `noi_suy`, `quang_viec`, `chia_quang`, `xep`, `in_ca` | Tính khoảng có việc trên quãng tích lũy. Mỗi mốc nhặt, chạm, Đinh lấy tối đa 40 px trước và sau. Mốc mở và xong Đinh lướt xét riêng. Tách Bóng điều khiển vào gi. In số khúc có quãng Bóng kể cả còn dư. |
| 3d | `dem_o`, `gop` | Giữ toàn bộ thời lượng của lượt ở một ô >0,3 s. Với hai ô chung cạnh, A → B → A trong ≤0,5 s từ lúc vào B ghi một lần và số giây ở B. A → B → A → B có thể tính hai lần, mỗi khoảng thời gian chỉ tính một lần. |
| 4 | `tu_kiem`, `kiem_sua` | Giữ ca cũ. Thêm tự kiểm bằng vệt tay và tệp giả có chủ bom, người và món. |

### Quyết định khi đo

- Không đặt ngưỡng đạt mới. Dùng chính điều kiện xác nhận lên đường sẵn có. Chưa có một chuỗi đủ 6 px hoặc tổng dưới 6 px thì ghi **THIẾU MẪU**. Đủ mẫu, không có vi thì ghi **0 lỗi vô cớ**. Lỗi cắt quá vẫn có dòng riêng.
- Tính giờ theo thời gian mẫu `t`. Dùng `gio` để tìm cảnh trong trận. Tử số là giây của nhóm vi sau khi trừ quãng có việc. Mẫu số là toàn bộ giây pha đánh hợp lệ. Chưa lên lần đầu, lệch nhỏ và mất vệt không vào tử số. Đây là giới hạn khi đọc % giờ.
- 40 px là một ô đi tới và một ô để trở về. Tính cả khi đi rồi quay ngược. Không lấy khoảng cách thẳng hay 0,5 s trước chạm. Nội suy hai đầu theo giờ. Chồng mốc thì ưu tiên nhặt, tiếp đến chạm / Đinh, cuối cùng gi. Bóng lấy từ `pro_kip_bam` tới `pro_kip_xong`. Khoan, đẩy, Lò xo và `ra_kip` theo `qd` tới lần đổi tiếp hoặc hết mảng.
- Một lần ra rồi về có một nhãn. Sau lệch nhỏ và đi thẳng, nếu các quãng có việc phủ hết thì ghi nhóm thực hiện. Nếu cần gi mới phủ đủ thì ghi gi. Nếu dư, xét mất vệt, hình học cắt rồi vi. Dư trước và sau một sự kiện vẫn là một lần. Giữ từng phần trong `phan` để soi. Không xếp Bóng vào bốn lý do.
- Dung sai hai đầu và điểm gãy B1 là ±2,5 px theo x, ±2,3 px theo y. Đây là sai số vạch b có sẵn. Không nới vạch để khớp ca thật. Khi đi từ N, lấy điểm cuối chạy dọc N để không mất nhịp trung tính đầu tiên. Ở ca tay 4, dải a coi 5,28 px đầu là nhích trong dải.
- Ca 1 và 3 giữ P trong Q. Ca 2 và 4 chỉ cho sang hàng trên tối đa 7,5 + 2 = 9,5 px. Tính cả quãng lướt qua vạch khác trước khi xác nhận về. Khi có đúng góc và hướng nhưng quá 40 px hoặc vượt Q thì ghi v. Có hai lần cắt chưa qua G đủ cũng ghi v cho lần sau. Nếu trong giới hạn nhưng sai điểm B1 thì ghi vi.

## Giải thích chênh lệch

**Giờ và đoạn thẳng giữ nguyên.** Bảy trận không có cặp nhảy trên 12 px trong pha đo. Cả hai bản cùng 579,77936 s ở lô 26 và 370,64528 s ở lô 27. Mỗi trận một mảng. Tổng quãng là 156 355,7 và 117 068,0 px. Không đổi thời gian ở một ô. Lắc qua biên là số bổ sung, có thể trùng với một phần lượt ở một ô. Không cộng hai số này với nhau.

**Đường tồn tại ít hơn do 2c và 2d.** Số mẫu đổi trạng thái miễn bom lần lượt là 355 và 190. Quãng có đường giảm từ 142 926,5 xuống 142 484,6 px và từ 109 804,5 xuống 109 574,2 px. Riêng vạch b mất 193,8 và 119,9 px. Vì cả tử lẫn mẫu thay đổi, một số tỷ lệ vẫn trùng ở một chữ số thập phân. Cùng lý do này, có khúc đổi giờ bắt đầu, tách ra hoặc nhập lại.

**Tổng lần rời tăng do đưa lệch nhỏ vào bảng.** Trừ nhóm này, vạch b còn 608 và 468 lần, trước là 606 và 468. Số rẽ đủ ô tăng vì giờ đây các khúc dưới 6 px cũng qua bước xét rẽ. Những lần rẽ này vẫn nằm ngoài tổng. Các nhóm con của vi đổi theo nhãn cuối và điểm bắt đầu mới.

### Nguồn của từng lần vi sau sửa

Ghép đúng trận, đúng dải và cùng thời điểm bắt đầu `t0`. Cột “mới” gồm cả khúc đổi mốc đầu. Chỉ dùng bảng này để giải thích số vi sau sửa. Không suy số lần mới theo hành vi của não.

| Lô và dải | vi cũ giữ vi | ii → vi | iii → vi | gi → vi | iv → vi | v → vi | Mới | Tổng vi sau |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 26 b | 480 | 1 | 42 | 6 | 5 | 50 | 10 | 594 |
| 27 b | 332 | 3 | 28 | 3 | 11 | 59 | 8 | 444 |
| 26 a | 479 | 1 | 36 | 6 | 7 | 58 | 10 | 597 |
| 27 a | 345 | 4 | 24 | 3 | 13 | 52 | 10 | 451 |

- Lô 26 b có 8 vi cũ không còn cùng mốc. Lô 27 b cũng có 8, thêm 1 chuyển sang mất vệt. Lần mất vệt ở 100621 từ 126,841 tới 128,158, dài 403,2 px ngoài đường. Hết bản ghi khi chưa xác nhận lên lại.
- Kẹp thật ở lô 27 b vẫn là 1. Trong 6 lần cụt cũ, 5 giữ mốc, 1 đổi mốc. Có 3 mốc cụt mới kể cả mốc đổi. Kết quả là 8 lần cụt. Lô 26 giữ 3 và thêm 1.
- Ở vạch b, có quãng nhặt trong 10 và 9 khúc. Chỉ 2 và 1 khúc được ghi trọn nhóm ii. Có quãng chạm / Đinh trong 55 và 42 khúc. Chỉ 6 và 8 khúc được ghi trọn nhóm iii. Có quãng gi trong 7 và 4 khúc. Bóng chiếm một phần của 6 và 4 khúc, lần lượt 1,463 và 1,274 s. Không có khúc nào được gi phủ trọn. Các con số có quãng không cộng vào tổng lần rời.
- **100621, 125,584–126,725.** Thời gian mẫu là 1,141210 s. Có 340 px bước ngoài trên 382,2 px vệt đầy đủ. `pro_cham` ở +0,802380 s. Cửa sổ từ +0,686828 tới +0,926207 s dài 80 px vệt, chứa 71,9 px bước ngoài. Còn 268,1 px bước ngoài và 0,901831 s vô cớ. Tính một vi. Bản cũ miễn cả khúc.
- Kiểm từng trận và cả hai dải. Không có khúc rời chồng giờ. Mỗi khúc có một trong mười nhãn. Tổng giây trong các phần có việc cộng giây dư khớp thời lượng khúc. Tổng nhóm bằng tổng lần rời. Thương số và % giờ khớp số chưa làm tròn.

### Các góc cắt cần soi lại

Vạch b lô 27 không còn ca iv nào trong 12 ca cũ. Ba ca cùng trục là 100307 ở 148,508 và 155,883, cùng 100621 ở 46,858. Cả ba sang vi. Chín ca khác trục đều lệch ít nhất một đầu B1.

| Trận | Giây | Kết quả b và bằng chứng theo tọa độ hình |
|---|---|---|
| 095952 | 35,666 | v. Ngoài 38,7 px nhưng cả vệt cắt 41,4 px. Rời ở y = 444,5, cần 460. |
| 095952 | 39,375 và 68,433 | vi. Rời tại y = 334,6 và 171,6, cần 340 và 180. |
| 100307 | 65,375 và 93,892 | vi. Rời tại y = 44,9 và 416,4, cần 60 và 420. |
| 100307 | 154,267 | vi. Rời tại x = 216,6, cần 220. Lên tại y = 212, cần 220. |
| 100307 | 154,692 | vi. Rời tại y = 170,3, cần 180. |
| 100621 | 110,875 và 120,000 | vi. Rời tại y = 375,4 và 370,4, cùng cần 380. |

Bốn v còn lại của lô 27 b có quãng cắt 63,6 px ở 095952 giây 140,248, 42,2 và 43,1 px ở 100307 giây 77,958 và 93,626, 41,5 px ở 100621 giây 119,133. Lô 26 b có 2 v. Ở 040409 giây 160,857, P lên vạch tại x = 244,7 ngoài Q có mép phải 240. Ở 040723 giây 110,649, x = 202,1 ngoài Q có mép phải 200. Bản cũ bỏ qua cả hai điểm vì đã chạm vạch.

### Đối chiếu phụ từ đầu ra

| Số đo | Lô 26 trước → sau | Lô 27 trước → sau |
|---|---|---|
| Dòng 0 cũ theo giờ | 28,0% → 28,0% | 51,4% → 51,4% |
| Bậc thang cũ | 179 → 179 | 217 → 217 |
| Bậc thang khớp vi | 136 → 159 | 126 → 175 |
| Lần vi chứa bậc thang | 129 → 151 | 114 → 161 |
| Trung vị khúc vi, px · giây cả khúc | 97 · 0,37 → 109 · 0,44 | 73 · 0,25 → 80 · 0,28 |
| vi kết thúc vì đứt vệt | 0 → 0 | 1 → 0 |
| Sáu việc nhiều nhất ở vi, theo thứ tự mua, cho, noi, nhat, farm, don | 231, 197, 35, 12, 5, 7 → 279, 232, 41, 13, 9, 8 | 126, 133, 53, 10, 13, 4 → 173, 172, 59, 15, 14, 5 |

Bậc thang dùng luật cũ, chỉ đổi khúc mà nó khớp. Ghi theo thứ tự i, cụt, ii, iii, gi, iv, v, vi, nông hoặc nhỏ, rẽ đủ ô, không thấy. Cột nông của bản cũ chỉ gồm các khúc đã bỏ vì sát mép.

| Lô | Trước | Sau |
|---|---|---|
| 26 | 0, 0, 2, 16, 2, 3, 5, 136, 9, 1, 5 | 0, 0, 1, 1, 0, 0, 3, 159, 9, 1, 5 |
| 27 | 4, 0, 2, 13, 3, 7, 31, 126, 20, 4, 7 | 0, 5, 0, 1, 0, 0, 4, 175, 21, 4, 7 |

Năm ca vi lô 27 đã in sau sửa bằng hạt giống 27 là 095952 giây 151,92 và 157,42, 100307 giây 102,02 và 169,08, 100621 giây 63,77. Danh sách lấy mẫu thay đổi theo nhóm vi.

## Bảng đầy đủ trước và sau

Dải a để so với thước cũ. Vạch b là đường cố định. Dòng “% px có đường” dùng mẫu số là quãng có đường cho trục đang chạy. Dòng “% mọi px” dùng cả quãng không có đường.

Các dòng nhóm ghi **lần · lần/phút**. Dòng chi tiết chỉ ghi lần nếu không nêu đơn vị. Dòng kẹp và cụt gộp giúp đối chiếu i cũ. Không cộng lại dòng đó. Trước sửa, dùng số gốc chưa làm tròn để hiện ba số lẻ cho ô/lần và giây. Kẹp thật và cụt trước sửa lấy từ hai dòng con của i. Dấu — nghĩa là bản cũ chưa báo số này. Trong bảng từng trận, số đơn là trước và sau bằng nhau ở độ chính xác hiển thị. Số khác nhau ghi trước → sau.

### Gộp lô

| Số đo | 26 trước | 26 sau | 27 trước | 27 sau |
|---|---:|---:|---:|---:|
| Giây pha đánh | 580 | 580 | 371 | 371 |
| Đoạn bắt đầu/s | 14,0 | 14,0 | 18,4 | 18,4 |
| Hướng khác trước/s | 13,9 | 13,9 | 18,3 | 18,3 |
| Trung vị đoạn | 10,9 px | 10,9 px | 8,6 px | 8,6 px |
| Đoạn ≥40 px | 10,9% | 10,9% | 9,7% | 9,7% |
| Quãng trong đoạn ≥80 px | 17,1% | 17,1% | 17,7% | 17,7% |
| a · % px có đường | 28,0% | 27,9% | 51,1% | 51,1% |
| a · dọc | 29,5% | 29,4% | 56,1% | 56,1% |
| a · ngang | 26,4% | 26,4% | 44,5% | 44,5% |
| a · % mọi px | 25,6% | 25,4% | 47,9% | 47,8% |
| b · % px có đường | 26,0% | 25,9% | 45,8% | 45,8% |
| b · dọc | 28,4% | 28,3% | 57,7% | 57,7% |
| b · ngang | 23,4% | 23,4% | 29,8% | 29,8% |
| b · % mọi px | 23,7% | 23,6% | 42,9% | 42,8% |
| b · Mọi nhóm | 606 · 62,7 | 667 · 69,0 | 468 · 75,8 | 623 · 100,9 |
| b · Ô/lần vô cớ | 1,902 ô | 1,554 ô | 3,685 ô | 2,823 ô |
| b · Px trên đường | 37123,5 | 36929,7 | 50257,9 | 50138,0 |
| b · Ngoài vô cớ, s · % giờ | 314,409 · 54,2% | 404,463 · 69,8% | 126,307 · 34,1% | 169,210 · 45,7% |
| b · vi · vô cớ | 488 · 50,5 | 594 · 61,5 | 341 · 55,2 | 444 · 71,9 |
| b · Kẹp và cụt gộp | 3 · 0,3 | 4 · 0,4 | 7 · 1,1 | 9 · 1,5 |
| b · i · thực sự bị kẹp | 0 · 0,0 | 0 · 0,0 | 1 · 0,2 | 1 · 0,2 |
| b · Đường cụt | 3 · 0,3 | 4 · 0,4 | 6 · 1,0 | 8 · 1,3 |
| b · ii · nhặt | 3 · 0,3 | 2 · 0,2 | 4 · 0,6 | 1 · 0,2 |
| b · iii · chạm / Đinh | 49 · 5,1 | 6 · 0,6 | 38 · 6,2 | 8 · 1,3 |
| b · gi · việc giữa ô | 6 · 0,6 | 0 · 0,0 | 3 · 0,5 | 0 · 0,0 |
| b · Bóng trong gi | 3 | 0 | 3 | 0 |
| b · Có quãng Bóng | — | 6 | — | 4 |
| b · iv · cắt đúng | 7 · 0,7 | 0 · 0,0 | 12 · 1,9 | 0 · 0,0 |
| b · iv cùng trục | 1 | 0 | 3 | 0 |
| b · Giây ngoài của iv | 0,8 | 0,0 | 1,3 | 0,0 |
| b · v · cắt quá | 50 · 5,2 | 2 · 0,2 | 63 · 10,2 | 5 · 0,8 |
| b · v cắt liền | 0 | 0 | 0 | 0 |
| b · v thiếu hai ô | 1 | 0 | 7 | 0 |
| b · Lệch nhỏ | — | 59 · 6,1 | — | 155 · 25,1 |
| b · Ngắn <6 px | — | 4 | — | 11 |
| b · Nông <3 px, dài ≥6 px | 54 | 55 | 145 | 144 |
| b · Mất vệt | — | 0 · 0,0 | — | 1 · 0,2 |
| b · vi về đoạn cũ | 46 | 46 | 41 | 37 |
| b · vi cắt góc đủ ô | 44 | 43 | 49 | 53 |
| b · vi bỏ đường | 398 | 505 | 251 | 354 |
| b · vi định chạm / Đinh, thiếu sự kiện | 1 | 0 | 2 | 0 |
| b · Rẽ đủ ô, hở ≤12 px | 21 | 35 | 35 | 50 |
| a · Mọi nhóm | 614 · 63,5 | 674 · 69,8 | 473 · 76,6 | 625 · 101,2 |
| a · Ô/lần vô cớ | 2,051 ô | 1,665 ô | 3,964 ô | 3,103 ô |
| a · Px trên đường | 39954,9 | 39756,0 | 56126,8 | 55981,7 |
| a · Ngoài vô cớ, s · % giờ | 304,536 · 52,5% | 394,622 · 68,1% | 118,113 · 31,9% | 155,445 · 41,9% |
| a · vi · vô cớ | 487 · 50,4 | 597 · 61,8 | 354 · 57,3 | 451 · 73,0 |
| a · Kẹp và cụt gộp | 5 · 0,5 | 6 · 0,6 | 5 · 0,8 | 6 · 1,0 |
| a · i · thực sự bị kẹp | 1 · 0,1 | 1 · 0,1 | 1 · 0,2 | 1 · 0,2 |
| a · Đường cụt | 4 · 0,4 | 5 · 0,5 | 4 · 0,6 | 5 · 0,8 |
| a · ii · nhặt | 2 · 0,2 | 1 · 0,1 | 5 · 0,8 | 1 · 0,2 |
| a · iii · chạm / Đinh | 46 · 4,8 | 9 · 0,9 | 34 · 5,5 | 8 · 1,3 |
| a · gi · việc giữa ô | 6 · 0,6 | 0 · 0,0 | 3 · 0,5 | 0 · 0,0 |
| a · Bóng trong gi | 3 | 0 | 3 | 0 |
| a · Có quãng Bóng | — | 6 | — | 4 |
| a · iv · cắt đúng | 9 · 0,9 | 0 · 0,0 | 16 · 2,6 | 1 · 0,2 |
| a · iv cùng trục | 1 | 0 | 5 | 0 |
| a · Giây ngoài của iv | 0,9 | 0,0 | 1,7 | 0,1 |
| a · v · cắt quá | 59 · 6,1 | 3 · 0,3 | 56 · 9,1 | 7 · 1,1 |
| a · v cắt liền | 0 | 0 | 0 | 0 |
| a · v thiếu hai ô | 1 | 0 | 5 | 0 |
| a · Lệch nhỏ | — | 58 · 6,0 | — | 150 · 24,3 |
| a · Ngắn <6 px | — | 4 | — | 8 |
| a · Nông <3 px, dài ≥6 px | 55 | 54 | 145 | 142 |
| a · Mất vệt | — | 0 · 0,0 | — | 1 · 0,2 |
| a · vi về đoạn cũ | 43 | 43 | 46 | 45 |
| a · vi cắt góc đủ ô | 48 | 52 | 58 | 62 |
| a · vi bỏ đường | 396 | 502 | 250 | 344 |
| a · vi định chạm / Đinh, thiếu sự kiện | 1 | 0 | 2 | 1 |
| a · Rẽ đủ ô, hở ≤12 px | 27 | 37 | 54 | 71 |
| Một ô >0,3 s · giây, % giờ, lượt | 136,4 · 23,5% · 249 | 136,4 · 23,5% · 249 | 64,7 · 17,5% · 133 | 64,7 · 17,5% · 133 |
| Quay lại hai ô · lần, giây | — | 930 · 90,118 | — | 927 · 63,857 |

### Bốn trận lô 26

| Số đo | 040054 | 040409 | 040723 | 041037 |
|---|---:|---:|---:|---:|
| Giây pha đánh | 145 | 150 | 140 | 144 |
| Đoạn bắt đầu/s | 14,9 | 15,2 | 14,2 | 11,7 |
| Hướng khác trước/s | 14,8 | 15,2 | 14,1 | 11,6 |
| Trung vị đoạn | 10,2 px | 11,1 px | 11,0 px | 11,1 px |
| Đoạn ≥40 px | 11,6% | 11,3% | 9,3% | 11,5% |
| Quãng trong đoạn ≥80 px | 17,7% | 16,7% | 15,6% | 18,4% |
| a · % px có đường | 28,4% | 25,7% → 25,6% | 28,3% → 28,2% | 30,0% |
| a · dọc | 30,2% → 30,1% | 27,7% → 27,5% | 27,4% → 27,3% | 33,2% |
| a · ngang | 26,5% | 23,8% | 29,3% → 29,2% | 26,7% |
| a · % mọi px | 25,8% → 25,7% | 23,5% → 23,4% | 25,5% → 25,3% | 28,1% |
| b · % px có đường | 26,7% | 23,9% → 23,8% | 26,1% → 26,0% | 27,7% |
| b · dọc | 29,3% → 29,2% | 26,7% → 26,4% | 26,5% → 26,4% | 31,6% |
| b · ngang | 23,9% → 24,0% | 21,1% | 25,7% → 25,6% | 23,7% |
| b · % mọi px | 24,3% → 24,2% | 21,9% → 21,7% | 23,5% → 23,3% | 26,0% |
| b · Mọi nhóm | 160 · 66,1 → 173 · 71,4 | 162 · 64,6 → 175 · 69,8 | 144 · 61,8 → 165 · 70,8 | 140 · 58,3 → 154 · 64,1 |
| b · Ô/lần vô cớ | 1,880 ô → 1,586 ô | 2,002 ô → 1,571 ô | 1,790 ô → 1,477 ô | 1,934 ô → 1,579 ô |
| b · Px trên đường | 9999,7 → 9958,6 | 10011,5 → 9926,2 | 8448,6 → 8389,6 | 8663,7 → 8655,3 |
| b · Ngoài vô cớ, s · % giờ | 79,518 · 54,7% → 101,318 · 69,7% | 82,637 · 54,9% → 109,431 · 72,7% | 79,100 · 56,5% → 96,149 · 68,7% | 73,154 · 50,8% → 97,565 · 67,7% |
| b · vi · vô cớ | 133 · 54,9 → 157 · 64,8 | 125 · 49,9 → 158 · 63,0 | 118 · 50,6 → 142 · 60,9 | 112 · 46,6 → 137 · 57,0 |
| b · Kẹp và cụt gộp | 1 · 0,4 | 0 · 0,0 → 1 · 0,4 | 2 · 0,9 | 0 · 0,0 |
| b · i · thực sự bị kẹp | 0 · 0,0 | 0 · 0,0 | 0 · 0,0 | 0 · 0,0 |
| b · Đường cụt | 1 · 0,4 | 0 · 0,0 → 1 · 0,4 | 2 · 0,9 | 0 · 0,0 |
| b · ii · nhặt | 0 · 0,0 | 1 · 0,4 → 0 · 0,0 | 0 · 0,0 | 2 · 0,8 |
| b · iii · chạm / Đinh | 13 · 5,4 → 2 · 0,8 | 13 · 5,2 → 2 · 0,8 | 12 · 5,1 → 1 · 0,4 | 11 · 4,6 → 1 · 0,4 |
| b · gi · việc giữa ô | 2 · 0,8 → 0 · 0,0 | 2 · 0,8 → 0 · 0,0 | 1 · 0,4 → 0 · 0,0 | 1 · 0,4 → 0 · 0,0 |
| b · Bóng trong gi | 2 → 0 | 1 → 0 | 0 | 0 |
| b · Có quãng Bóng | — → 2 | — → 2 | — → 1 | — → 1 |
| b · iv · cắt đúng | 0 · 0,0 | 5 · 2,0 → 0 · 0,0 | 1 · 0,4 → 0 · 0,0 | 1 · 0,4 → 0 · 0,0 |
| b · iv cùng trục | 0 | 1 → 0 | 0 | 0 |
| b · Giây ngoài của iv | 0,0 | 0,5 → 0,0 | 0,1 → 0,0 | 0,2 → 0,0 |
| b · v · cắt quá | 11 · 4,5 → 0 · 0,0 | 16 · 6,4 → 1 · 0,4 | 10 · 4,3 → 1 · 0,4 | 13 · 5,4 → 0 · 0,0 |
| b · v cắt liền | 0 | 0 | 0 | 0 |
| b · v thiếu hai ô | 0 | 0 | 0 | 1 → 0 |
| b · Lệch nhỏ | — → 13 · 5,4 | — → 13 · 5,2 | — → 19 · 8,1 | — → 14 · 5,8 |
| b · Ngắn <6 px | — → 1 | — → 0 | — → 1 | — → 2 |
| b · Nông <3 px, dài ≥6 px | 12 | 12 → 13 | 18 | 12 |
| b · Mất vệt | — → 0 · 0,0 | — → 0 · 0,0 | — → 0 · 0,0 | — → 0 · 0,0 |
| b · vi về đoạn cũ | 15 | 12 | 9 | 10 |
| b · vi cắt góc đủ ô | 15 | 9 → 8 | 10 | 10 |
| b · vi bỏ đường | 103 → 127 | 104 → 138 | 99 → 123 | 92 → 117 |
| b · vi định chạm / Đinh, thiếu sự kiện | 0 | 0 | 1 → 0 | 0 |
| b · Rẽ đủ ô, hở ≤12 px | 3 → 5 | 7 → 9 | 4 → 10 | 7 → 11 |
| a · Mọi nhóm | 160 · 66,1 → 175 · 72,3 | 163 · 65,0 → 176 · 70,2 | 146 · 62,6 → 163 · 69,9 | 145 · 60,4 → 160 · 66,6 |
| a · Ô/lần vô cớ | 2,029 ô → 1,674 ô | 2,173 ô → 1,716 ô | 1,960 ô → 1,602 ô | 2,038 ô → 1,661 ô |
| a · Px trên đường | 10631,1 → 10582,2 | 10778,6 → 10707,1 | 9171,4 → 9101,3 | 9373,8 → 9365,4 |
| a · Ngoài vô cớ, s · % giờ | 76,173 · 52,4% → 99,281 · 68,3% | 79,833 · 53,1% → 105,910 · 70,4% | 76,670 · 54,8% → 94,297 · 67,4% | 71,860 · 49,9% → 95,134 · 66,0% |
| a · vi · vô cớ | 131 · 54,1 → 158 · 65,2 | 124 · 49,5 → 156 · 62,2 | 117 · 50,2 → 142 · 60,9 | 115 · 47,9 → 141 · 58,7 |
| a · Kẹp và cụt gộp | 0 · 0,0 | 2 · 0,8 → 3 · 1,2 | 2 · 0,9 | 1 · 0,4 |
| a · i · thực sự bị kẹp | 0 · 0,0 | 1 · 0,4 | 0 · 0,0 | 0 · 0,0 |
| a · Đường cụt | 0 · 0,0 | 1 · 0,4 → 2 · 0,8 | 2 · 0,9 | 1 · 0,4 |
| a · ii · nhặt | 0 · 0,0 | 1 · 0,4 → 0 · 0,0 | 0 · 0,0 | 1 · 0,4 |
| a · iii · chạm / Đinh | 11 · 4,5 → 2 · 0,8 | 12 · 4,8 → 2 · 0,8 | 13 · 5,6 → 3 · 1,3 | 10 · 4,2 → 2 · 0,8 |
| a · gi · việc giữa ô | 2 · 0,8 → 0 · 0,0 | 2 · 0,8 → 0 · 0,0 | 1 · 0,4 → 0 · 0,0 | 1 · 0,4 → 0 · 0,0 |
| a · Bóng trong gi | 2 → 0 | 1 → 0 | 0 | 0 |
| a · Có quãng Bóng | — → 2 | — → 2 | — → 1 | — → 1 |
| a · iv · cắt đúng | 1 · 0,4 → 0 · 0,0 | 6 · 2,4 → 0 · 0,0 | 1 · 0,4 → 0 · 0,0 | 1 · 0,4 → 0 · 0,0 |
| a · iv cùng trục | 0 | 1 → 0 | 0 | 0 |
| a · Giây ngoài của iv | 0,1 → 0,0 | 0,6 → 0,0 | 0,1 → 0,0 | 0,1 → 0,0 |
| a · v · cắt quá | 15 · 6,2 → 0 · 0,0 | 16 · 6,4 → 2 · 0,8 | 12 · 5,1 → 1 · 0,4 | 16 · 6,7 → 0 · 0,0 |
| a · v cắt liền | 0 | 0 | 0 | 0 |
| a · v thiếu hai ô | 0 | 0 | 0 | 1 → 0 |
| a · Lệch nhỏ | — → 15 · 6,2 | — → 13 · 5,2 | — → 15 · 6,4 | — → 15 · 6,2 |
| a · Ngắn <6 px | — → 0 | — → 0 | — → 1 | — → 3 |
| a · Nông <3 px, dài ≥6 px | 15 | 14 → 13 | 14 | 12 |
| a · Mất vệt | — → 0 · 0,0 | — → 0 · 0,0 | — → 0 · 0,0 | — → 0 · 0,0 |
| a · vi về đoạn cũ | 14 | 14 | 7 | 8 |
| a · vi cắt góc đủ ô | 14 | 7 → 8 | 10 → 11 | 17 → 19 |
| a · vi bỏ đường | 103 → 130 | 103 → 134 | 100 → 124 | 90 → 114 |
| a · vi định chạm / Đinh, thiếu sự kiện | 0 | 0 | 1 → 0 | 0 |
| a · Rẽ đủ ô, hở ≤12 px | 6 → 9 | 10 → 13 | 5 → 8 | 6 → 7 |
| Một ô >0,3 s · giây, % giờ, lượt | 23,9 · 16,5% · 46 | 26,0 · 17,3% · 53 | 52,7 · 37,7% · 88 | 33,7 · 23,4% · 62 |
| Quay lại hai ô · lần, giây | — → 271 · 23,267 | — → 287 · 25,589 | — → 194 · 19,940 | — → 178 · 21,323 |

### Ba trận lô 27

| Số đo | 095952 | 100307 | 100621 |
|---|---:|---:|---:|
| Giây pha đánh | 148 | 139 | 84 |
| Đoạn bắt đầu/s | 17,0 | 19,2 | 19,5 |
| Hướng khác trước/s | 17,0 | 19,1 | 19,4 |
| Trung vị đoạn | 8,9 px | 8,4 px | 8,6 px |
| Đoạn ≥40 px | 11,8% | 8,7% | 8,0% |
| Quãng trong đoạn ≥80 px | 18,8% | 17,2% | 16,5% |
| a · % px có đường | 52,0% → 51,9% | 50,8% | 50,2% → 50,1% |
| a · dọc | 57,5% → 57,4% | 53,0% | 58,2% |
| a · ngang | 44,3% | 48,0% | 39,0% |
| a · % mọi px | 48,7% → 48,5% | 47,0% → 46,9% | 48,1% |
| b · % px có đường | 47,5% | 45,7% → 45,8% | 42,8% |
| b · dọc | 59,2% → 59,1% | 57,1% → 57,2% | 56,1% |
| b · ngang | 31,3% | 31,6% → 31,7% | 24,3% |
| b · % mọi px | 44,5% → 44,4% | 42,3% → 42,2% | 41,1% → 41,0% |
| b · Mọi nhóm | 189 · 76,7 → 251 · 101,9 | 170 · 73,6 → 214 · 92,6 | 109 · 77,6 → 158 · 112,5 |
| b · Ô/lần vô cớ | 3,818 ô → 2,935 ô | 3,596 ô → 2,830 ô | 3,590 ô → 2,619 ô |
| b · Px trên đường | 21075,4 → 21016,5 | 18268,9 → 18227,9 | 10913,6 → 10893,6 |
| b · Ngoài vô cớ, s · % giờ | 49,055 · 33,2% → 67,071 · 45,4% | 52,355 · 37,8% → 67,976 · 49,0% | 24,897 · 29,5% → 34,162 · 40,5% |
| b · vi · vô cớ | 138 · 56,0 → 179 · 72,7 | 127 · 55,0 → 161 · 69,7 | 76 · 54,1 → 104 · 74,1 |
| b · Kẹp và cụt gộp | 4 · 1,6 → 5 · 2,0 | 3 · 1,3 → 4 · 1,7 | 0 · 0,0 |
| b · i · thực sự bị kẹp | 1 · 0,4 | 0 · 0,0 | 0 · 0,0 |
| b · Đường cụt | 3 · 1,2 → 4 · 1,6 | 3 · 1,3 → 4 · 1,7 | 0 · 0,0 |
| b · ii · nhặt | 1 · 0,4 | 2 · 0,9 → 0 · 0,0 | 1 · 0,7 → 0 · 0,0 |
| b · iii · chạm / Đinh | 7 · 2,8 → 2 · 0,8 | 13 · 5,6 → 3 · 1,3 | 18 · 12,8 → 3 · 2,1 |
| b · gi · việc giữa ô | 3 · 1,2 → 0 · 0,0 | 0 · 0,0 | 0 · 0,0 |
| b · Bóng trong gi | 3 → 0 | 0 | 0 |
| b · Có quãng Bóng | — → 3 | — → 1 | — → 0 |
| b · iv · cắt đúng | 3 · 1,2 → 0 · 0,0 | 6 · 2,6 → 0 · 0,0 | 3 · 2,1 → 0 · 0,0 |
| b · iv cùng trục | 0 | 2 → 0 | 1 → 0 |
| b · Giây ngoài của iv | 0,3 → 0,0 | 0,7 → 0,0 | 0,3 → 0,0 |
| b · v · cắt quá | 33 · 13,4 → 2 · 0,8 | 19 · 8,2 → 2 · 0,9 | 11 · 7,8 → 1 · 0,7 |
| b · v cắt liền | 0 | 0 | 0 |
| b · v thiếu hai ô | 4 → 0 | 1 → 0 | 2 → 0 |
| b · Lệch nhỏ | — → 62 · 25,2 | — → 44 · 19,0 | — → 49 · 34,9 |
| b · Ngắn <6 px | — → 6 | — → 2 | — → 3 |
| b · Nông <3 px, dài ≥6 px | 56 | 43 → 42 | 46 |
| b · Mất vệt | — → 0 · 0,0 | — → 0 · 0,0 | — → 1 · 0,7 |
| b · vi về đoạn cũ | 19 → 18 | 13 → 10 | 9 |
| b · vi cắt góc đủ ô | 18 → 19 | 21 → 22 | 10 → 12 |
| b · vi bỏ đường | 101 → 142 | 93 → 129 | 57 → 83 |
| b · vi định chạm / Đinh, thiếu sự kiện | 1 → 0 | 0 | 1 → 0 |
| b · Rẽ đủ ô, hở ≤12 px | 13 → 21 | 15 → 17 | 7 → 12 |
| a · Mọi nhóm | 197 · 80,0 → 254 · 103,1 | 172 · 74,5 → 218 · 94,4 | 104 · 74,1 → 153 · 108,9 |
| a · Ô/lần vô cớ | 3,816 ô → 3,088 ô | 3,963 ô → 3,047 ô | 4,264 ô → 3,225 ô |
| a · Px trên đường | 23046,1 → 22975,8 | 20289,2 → 20234,4 | 12791,5 → 12771,5 |
| a · Ngoài vô cớ, s · % giờ | 46,675 · 31,6% → 61,864 · 41,9% | 45,977 · 33,2% → 62,243 · 44,9% | 25,460 · 30,2% → 31,338 · 37,2% |
| a · vi · vô cớ | 151 · 61,3 → 186 · 75,5 | 128 · 55,4 → 166 · 71,9 | 75 · 53,4 → 99 · 70,5 |
| a · Kẹp và cụt gộp | 4 · 1,6 → 5 · 2,0 | 0 · 0,0 | 1 · 0,7 |
| a · i · thực sự bị kẹp | 1 · 0,4 | 0 · 0,0 | 0 · 0,0 |
| a · Đường cụt | 3 · 1,2 → 4 · 1,6 | 0 · 0,0 | 1 · 0,7 |
| a · ii · nhặt | 1 · 0,4 | 3 · 1,3 → 0 · 0,0 | 1 · 0,7 → 0 · 0,0 |
| a · iii · chạm / Đinh | 7 · 2,8 → 2 · 0,8 | 13 · 5,6 → 4 · 1,7 | 14 · 10,0 → 2 · 1,4 |
| a · gi · việc giữa ô | 3 · 1,2 → 0 · 0,0 | 0 · 0,0 | 0 · 0,0 |
| a · Bóng trong gi | 3 → 0 | 0 | 0 |
| a · Có quãng Bóng | — → 3 | — → 1 | — → 0 |
| a · iv · cắt đúng | 5 · 2,0 → 1 · 0,4 | 6 · 2,6 → 0 · 0,0 | 5 · 3,6 → 0 · 0,0 |
| a · iv cùng trục | 1 → 0 | 1 → 0 | 3 → 0 |
| a · Giây ngoài của iv | 0,5 → 0,1 | 0,6 → 0,0 | 0,6 → 0,0 |
| a · v · cắt quá | 26 · 10,6 → 3 · 1,2 | 22 · 9,5 → 3 · 1,3 | 8 · 5,7 → 1 · 0,7 |
| a · v cắt liền | 0 | 0 | 0 |
| a · v thiếu hai ô | 3 → 0 | 1 → 0 | 1 → 0 |
| a · Lệch nhỏ | — → 56 · 22,7 | — → 45 · 19,5 | — → 49 · 34,9 |
| a · Ngắn <6 px | — → 5 | — → 2 | — → 1 |
| a · Nông <3 px, dài ≥6 px | 51 | 45 → 43 | 49 → 48 |
| a · Mất vệt | — → 0 · 0,0 | — → 0 · 0,0 | — → 1 · 0,7 |
| a · vi về đoạn cũ | 25 → 24 | 9 | 12 |
| a · vi cắt góc đủ ô | 22 | 24 → 27 | 12 → 13 |
| a · vi bỏ đường | 104 → 140 | 95 → 130 | 51 → 74 |
| a · vi định chạm / Đinh, thiếu sự kiện | 1 | 0 | 1 → 0 |
| a · Rẽ đủ ô, hở ≤12 px | 20 → 26 | 22 → 28 | 12 → 17 |
| Một ô >0,3 s · giây, % giờ, lượt | 20,3 · 13,7% · 41 | 28,4 · 20,5% · 57 | 15,9 · 18,9% · 35 |
| Quay lại hai ô · lần, giây | — → 344 · 22,999 | — → 374 · 22,221 | — → 209 · 18,637 |

## Điều còn lo và việc còn dở

- Bản ghi không định danh trực tiếp người làm mất món. Dùng vị trí hình của mình, vị trí máy chủ của máy và trạng thái tia. Nếu hai bên đều có thể nhặt thì không miễn. Có thể bỏ sót lượt thật. Nhãn `qd` thưa cũng không cho biết chính xác lúc kết thúc việc giữa ô.
- B1 là bảng hình học. Số 0 cắt đúng ở vạch b chỉ nói về mức khớp của bảy bản ghi. Chưa xác minh trong game. Không nới dung sai để tăng số ca.
- Một mảng không lên đường sẽ không phát sinh lần rời. Mảng có mẫu ít vẫn cần xem cùng tổng px. Không suy “0 lỗi vô cớ” thành không có lỗi cắt. Nhóm cụt, việc giữa ô, lệch nhỏ và mất vệt được giữ riêng để người duyệt quyết định cách chấm.
- Ngoài đề, thấy `do_sau` dùng 99 khi không tìm thấy vạch gần. `in_ca` in số này như khoảng cách thật, ví dụ 040409 giây 143,20. Chưa sửa cách hiển thị này.
- Đã xong phần thước và chạy đối chiếu. Còn Codex soi lại và Claude chính duyệt việc đưa vào `cham/`. Không tự chấm đạt.

<!-- DU -->
