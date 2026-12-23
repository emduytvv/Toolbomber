# cham/: kiểm máy, đánh lô xen kẽ, chấm bản não (Claude chính giữ)

Lập 20/12/2026 theo báo cáo soát [../tai_lieu/phan_tich/20261220_soat_quy_trinh.md](../tai_lieu/phan_tich/20261220_soat_quy_trinh.md) và điều người dùng chốt ~14:45
(6 trận xen kẽ cũ / mới, kiểm máy trước, thước nhiều thông số, phòng giả chỉ là bộ lọc ~15 phút).

**Thư mục này và `quy_tac.json` chỉ Claude chính sửa. Agent viết code não KHÔNG sửa `cham/`, `nao_pro/dat_lo.py`, `nao_pro/dem_*.py`, `nao_pro/mo_tran.py`, `nao_pro/do/loai_goc.py`, `nao_pro/do/gon.py`.**
`bang_diem.py` in dấu các tệp trực tiếp dùng để chấm ở cuối bảng.

Chạy từ `Bot_auto/`, python = `~/SacNuocAutoClick/.venv/bin/python` (gọi tắt `PY`).

## 1. Kiểm trước khi đánh: `nao_pro/truoc_tran.py` (chỉ đọc)
`PY nao_pro/truoc_tran.py` → từng dòng `ĐẠT` / `KHÔNG` / `LƯU Ý` + lý do. Mã 0 = nên đánh, 1 = không (đọc dòng `KHÔNG`, báo người dùng tắt bớt).
Kiểm: tải máy, League of Legends / Riot (chỉ in TÊN ứng dụng), ping máy chủ game, game HLM36 (tìm PID qua `command3.txt`) đúng nick `xHyo` + đúng kênh
`free6` (Tự do · Kênh 6, đọc bộ nhớ 0x7bca38) + ở sảnh sạch, không hộp thoại, không việc nặng / bàn kiểm nào đang chạy, không lô khác đang đánh.
Chỉ in: ô đồ 1-8, trễ game tự đo (ở sảnh là số cũ), file não sửa dở.

## 2. Đánh 1 lô 6 trận xen kẽ: `nao_pro/danh_lo.py`
```
python3 do_dac/chay_roi.py do_dac/ban_ghi/lo8.log PY -u nao_pro/danh_lo.py --cu d6f8b83 --moi cay --ten lo8
```
- `--cu` commit bản cũ (xuất ra `do_dac/ban_ghi/ban_lo/<commit>/`, không đụng cây làm việc); `--moi cay` = cây làm việc (hoặc 1 commit).
- Vòng 3 giữ khoá flock `/tmp/sacnuoc_dang_danh` TRƯỚC mọi việc (bận → mã 10); hồ sơ cố định xHyo / command3.txt / free6, đúng 1 PID cho tệp lệnh.
- Cha dựng + xác minh phòng KHOÁ bằng `nao_pro/dieu_phong.py`; mỗi trận 1 con `nao_pro/choi_lo.py --goc <bản>` chỉ chơi trong ĐÚNG phòng đó (đã về sảnh → mã 8, sai phòng hoặc không đọc được → mã 7).
- Chỉ dựng từ sảnh sạch. Mất phiên thì dừng. Không tự đăng nhập. Trước từng cú bấm, kể cả bấm lại, kiểm PID, nick, kênh, màn, hộp và cờ dừng. Trong phòng cần đúng mã, chủ và người. Trước mỗi F5 còn kiểm đủ mình và bốn máy, ảnh máy, cấp và bản đồ. Khi gửi Space, chỉ chấp nhận máy vắng nếu đã thấy đúng ID gục và hết sống. Không dùng giá trị đúng/sai làm ID chủ.
- Một lượt đọc phòng có hạn 3 giây và 2.048 vùng đọc. Cây có địa chỉ lặp hoặc quá hạn làm khoá cổng.
- Chỉ huỷ bản đồ khi có lệnh mở của lô và ảnh, hộp, phòng đều khớp. Chờ ảnh hết bảng và hộp về 0. Khi dọn, chỉ gửi VỀ một lần. Nếu phòng vừa tạo có thể còn mở không khoá, xem mã cảnh báo trong log và trường `phong_co_the_mo` của JSON lô.
- Sau XÁC NHẬN phải nhận được mã phòng. Nếu đang dừng thì vẫn chờ kết quả đến trễ. Chỉ đóng bảng tạo do lô mở. Không xác minh được thì báo cần người. Chỉ nhả phím đã giữ. Huỷ và chờ luồng V trước khi đóng phím. Nếu bị ngắt sau V, xem cảnh báo trong log và trường `canh_bao` của trận.
- Trận đầu không sạch → dừng lô (cả 2 bản). Sau đó không sạch → bù cùng bản, tối đa 2. Dừng khi gục 2 trận liền, mình bị nhốt từ 2 lần trong một trận, có người thật, thiếu bản ghi, tệp cụt hoặc con trả lỗi. Con chỉ nhận `--so 1`. Con mã 7 thì cha không bấm dọn. Hạn chờ một con là 330 giây, thêm 8 giây sau TERM rồi buộc dừng nếu treo.
- Dừng êm: `kill -TERM <PID danh_lo>`: dừng + chờ con, rời ĐÚNG phòng của lô (đang trận thì chờ hết trận), XÁC NHẬN sảnh + không hộp thoại; không xác nhận được → mã 9.
- Cờ nhường quyền `/tmp/sacnuoc_nhuong_<PID>` (người dùng cầm game: tool tự ghi khi thấy người giữ phím / rời trận / bấm vào cửa sổ trong suốt lô, kể cả game đã ở trước lúc bắt đầu). Trả quyền: `PY nao_pro/an_toan.py --tra-quyen <PID>`.
- Mã: 0 xong · 1 máy chưa sạch · 2 lỗi chuẩn bị · 3 dừng giữa lô · 7 cần người · 8 mất phòng · 9 dọn không xác nhận · 10 bận · 11 phòng có thể đang mở không khoá, cần người xử lý · 143 SIGTERM.
- Thử giả bằng `do_dac/nang.sh "$PY" -I -B nao_pro/kiem_ha_tang.py`. Bộ thử chặn mở socket và chạy tiến trình ngoài. Mỗi ca in ĐẠT hoặc KHÔNG.
- Thử từng chốt theo thứ tự an toàn: `PY nao_pro/phong_lo.py kho` (chỉ đọc) → `PY nao_pro/danh_lo.py --cu d6f8b83 --thu-kho --thu-xem do_dac/ban_ghi/20261220_091251_pro.jsonl.gz`
  (không bấm) → `PY nao_pro/phong_lo.py dung_roi` (dựng phòng khoá + rời + xác nhận, không đánh) → `PY nao_pro/vong_pro.py --choi <PID> --so 1` (1 trận) → lô 6 trận.

## 3. Chấm bản ghi ngoại tuyến

Từ `Bot_auto/`, chạy từng lệnh qua bộ giữ khóa. Bộ này đợi khi đang có trận thật.

```sh
PY=~/SacNuocAutoClick/.venv/bin/python
do_dac/nang.sh "$PY" -B cham/kiem_bang_diem.py
do_dac/nang.sh "$PY" -B cham/bang_diem.py --lo do_dac/ban_ghi/lo_A.json
do_dac/nang.sh "$PY" -B cham/bang_diem.py --lo do_dac/ban_ghi/lo_A.json --lo do_dac/ban_ghi/lo_B.json
do_dac/nang.sh "$PY" -B cham/bang_diem.py --cu 060434 060749 --moi 232433 232748 091251 --tung-tran
do_dac/nang.sh "$PY" -B cham/bang_diem.py do_dac/ban_ghi/20261220_153556_pro.jsonl.gz
```

- Một nhóm chỉ in số. Hai nhóm chọn tay dùng để đối chiếu. Cần `--lo` mới biết thứ tự chơi, trạng thái lô, mã con và bản.
- Chọn bằng sáu số giờ chỉ khi khớp đúng một tệp. Nếu cùng giờ ở nhiều ngày, ghi cả đường dẫn. Từ nhật ký lô, tên tệp tương đối tính từ `do_dac/ban_ghi/`. Không tìm lại theo giờ.
- `--tung-tran` hiện cả trận bẩn để kiểm tra. `--ca-khong-sach` gộp cả trận bẩn để chẩn đoán, khóa quyết định. `--json RA.json` xuất số và `_vet` gồm bóng theo ID, từng lần dính, gục, trừ túi, vòng và gốc. Thời gian `gio` là giây trận, `t` là đồng hồ máy. Ô số i có cột i % 15 và hàng i // 15, đánh từ 0.
- Kiểm hồi quy in ĐẠT hoặc KHÔNG từng ca, trả khác 0 nếu sai. Các ca giả chỉ chạy trong RAM.

### Cách quyết định

Một lô đủ 6 trận sạch, xen kẽ 3 cặp. Ghép hai trận sạch liền nhau theo lượt chơi. Nếu có trận bẩn thì chỉ nhận trận bù cùng bên, tối đa 2 lần theo khối `danh_lo`. Trận đầu bẩn thì dừng. Khi đối chiếu nhiều lô, từng lô kế tiếp phải đảo bên mở đầu và giữ nguyên hai não. Phần **gộp có điều kiện** chỉ để so số, luôn trả 2. Mỗi lô in dấu bản của cả hai bên.

1. Tệp trùng đường dẫn hoặc trùng nội dung giải nén, tệp hỏng, thiếu cặp, lô dở, mã con khác 0, có người lạ, cùng bản hoặc chẩn đoán đều trả **2 · CHƯA KẾT LUẬN**. Phòng cần đúng mình và 4 máy mã N, cùng danh sách suốt trận. Đối chiếu thêm thông tin người thật trong lô.
2. **1 · BỎ** nếu bản mới dính nhiều hơn ít nhất 1 lần ở từng cặp trong ít nhất 2 cặp. Xét an toàn trước khi xét mẫu tấn công.
3. **0 · GIỮ** khi tổng dính không tăng, tổng hết đường BN không tăng nếu đo được, và số nhốt do bom mình mỗi phút tăng ít nhất 15%. Mỗi bên cần ít nhất 10 lần nhốt do bom mình. Bản mới phải hơn ở ít nhất 2/3 số cặp (2/3 hoặc 4/6). Tính tổng số lần chia tổng phút, so trước khi làm tròn. Chỉ tiêu này là số tấn công duy nhất quyết định.
4. Còn lại trả **2**. Nếu cần thêm số đối chiếu, dùng lô đảo bên mở đầu. Số tự khai không quyết định. Chạy một nhóm đọc được thì trả 0, mã này chỉ báo đã in bảng.

### Cách đọc số

BN là cờ, đồng hồ, túi, vị trí, bóng, tia và suy luận từ những dữ liệu bộ nhớ đó. `vao_tran` sao lại ô đồ và kiểu bóng. GH ghép lệnh với bằng chứng BN. TK là lời bot ghi. Mã con, dấu bản và tải đầu/cuối lấy riêng từ nhật ký lô. Số đếm in tổng và trung bình mỗi trận. Tỉ lệ gộp tử và mẫu. Các dãy thời gian in trung vị cùng số mẫu. Dấu — là thiếu dữ liệu hoặc không có mẫu số.

| Nhóm | Ý nghĩa |
|---|---|
| Điều kiện BN | `sach_mang.py` đo trễ p50/p95, lệch vị trí p95, im gói dài nhất, số lần máy chủ sửa vị trí và khoảng đứt mẫu trên 60 ms. Sạch khi p95 trễ dưới 100 ms, lệch dưới 50 px và im gói dưới 1 s. Mặc định chỉ gộp trận sạch. |
| Kết quả BN | Thắng suy từ đủ 4 máy gục và mình chưa gục. Giây thắng là mốc cuối trước cờ xong. Máy chết tính mọi nguồn. Ghi cả gục trước và ngay mẫu xong. Giây hạ đầu chỉ lấy lần mình chạm hạ. |
| Chạm BN | Ghép một lần gục với lần nhốt còn mở của đúng ID. Thoát thì đóng ngay. Trong bán kính 32 px theo x2,y2 lúc gục, chỉ một bên còn sống và tự do thì ghi bên đó. Cả hai bên hoặc không bên nào thì chưa rõ. Đây là ước lượng. Mẫu số của nhốt → gục và nhốt → mình chạm là mọi lần máy bị nhốt. Khoảng giây chỉ tính các lần ghép được. Chạm TK chỉ đếm chết trong những lần đã nhắm. |
| Tấn công BN | Tách lần lên cờ nhốt và lần bật hoặc gia hạn khiên máy. Tính theo phút của toàn trận. Chỉ lấy nguồn riêng mình cho nhốt và bào. Chủ bóng khác người kích. Khi đấu máy, máy có kiểu bóng rỗng, mình có thể xen kẽ hai kiểu. |
| Nguồn BN | Lần theo tâm, hướng, tầm, lưới và tia đã thấy. So vị trí khi đổi cờ với từng nguồn chồng hơn 100 px². Dùng x,y cho mình và x2,y2 cho máy. Phép gán chủ bom vẫn cho phép khiên báo trước tia 0,35 s, nhốt 0,10 s. Cửa này không dùng để chấm ích của món. Hai bên cùng góp là chung. Bóng máy nổ sớm dưới 2,85 s có đường tia từ bóng mình cũ hơn là mồi. Thiếu bằng chứng thì chưa rõ. Tâm tức thì thiếu ID chỉ quy về mình khi có kiểu và cụm có ID toàn bóng mình. |
| Nối GH | Lệnh ghép một lần với ID bóng mình hiện đúng ô trong −0,02 đến +0,25 s. Khi p95 ≥ 0,1 s nới đến p95 + 0,35 s, tối đa 1,5 s. Chỉ nhận lệch một ô nếu có tia nối đúng gốc. Đường nối cần các tâm nổ cách dưới 0,05 s và tia tới tâm kế. Gốc múa của mình được nối khi có bóng mình khác trong chuỗi, tuổi 0,03–0,9 s. |
| Vòng GH và TK | Ghi lệnh rơi, đã hiện nhưng chưa xác nhận nối, và quả nối vào gốc máy. Quả cuối là lệnh thả cuối vòng, kể cả rút sớm. So riêng quả cuối và mọi quả nối xác nhận được. Dòng phủ mới đúng ô loại riêng lệnh ghép lệch. Sát là từ hiện đến mất ≤ 0,35 s theo t. Phủ mới lúc hiện là có máy sống không nhốt, khiên, bất tử ở ô phủ ngoài tia và vùng mọi bóng cũ. Tầm thiếu tạm lấy 8. Số vòng 1/2/≥3 quả lấy từ TK. |
| Giữ mạng BN | DÍNH theo `dat_lo.bang` ở 0,05 ≤ giờ < 179,9 s trước mẫu xong. Cộng nhốt với số lớn hơn giữa lượt bật đã lọc và số Khiên tự động thường bị trừ. Tính cả gia hạn trên 500 ms. Loại lượt bật có giảm tổng khiên tay từ −1 đến +1,5 s hoặc nhốt trong 0,5 s sau đó. Dòng ghép từng lượt tính riêng, gồm khiên đôi. Ba nguồn mình, máy và chưa rõ thuộc dòng ghép. Hết đường và pet TK chỉ để xem. |
| Nhịp BN và TK | Bỏ khoảng giữa mẫu ≥ 0,5 s. In thời lượng hợp lệ, phần trăm có bóng mình hiện, tổng đứng yên và chuỗi dài nhất khi tự do (dịch dưới 0,5 px mỗi mẫu). Giây máy dính bom mình đầu tiên là BN. Giây ra đòn đầu ngoài farm là TK. Hai mốc này chưa xác nhận chuyển pha. |

### Từng món

**Cập nhật 21/12/2026.** Dùng là số đơn vị túi giảm sau khi trừ đổi đồ. Túi được lấy khoảng 0,3 s một lần. Nếu trong cùng mẫu có món khác tăng và không ghép được lệnh `pro_bam` đúng món giảm thì ghi `_vet.doi_do`. Ghép mỗi lệnh một lần, từ 0,1 s trước đến 1,5 s sau lệnh. Khiên tự động thường và đôi tự trừ nên không xét đổi theo cách này. Liệt kê mọi ô có tên và món có số lượng dương. Chỉ liệt kê món không dùng ở trận sạch. Tỉ lệ ích chia cho số dùng.

- Đinh, Phi tiêu và Bóng điều khiển cần cờ máy vừa bật khiên hoặc vừa bị nhốt trong **[0, 400] ms** kể từ mẫu thấy tâm nổ, theo đồng hồ `t`. Cờ cùng mẫu được tính và đánh dấu `cung_mau`. Chưa rõ thứ tự xử lý trên máy chủ. Gia hạn khiên hoặc bật khi còn được bảo vệ không được tính bào.
- Tại mẫu đổi cờ, thân máy ở x2,y2 phải chồng ít nhất 316 px² lên các ô tia sống của đúng cụm. Mỗi ô chỉ cộng một lần. Tia còn trên 0,25 s và byte nt bằng 0. Nếu cụm khác cũng phủ đủ hoặc hai đòn cùng khớp thì cờ đó tranh nguồn. Không gộp diện tích giữa các cụm. Trong `_vet.dinh`, `px_mon` là diện tích lúc ghi công, `tranh` là tranh đòn GH. `px` và `tranh_bn` thuộc phép gán chủ bom.
- Gặp khiên khi máy có khiên hoặc bất tử từ trước và còn được che ở mẫu nổ. Để nhận ra cả máy đã chạy ra, so thân lúc được che trong 350 ms trước đến mẫu nổ với các ô thực sự cháy của cụm. Sau mẫu nổ chỉ xét tia sống tới +400 ms. Vẫn cần 316 px². Các ID này ở `may_da_che`. Phép nhìn lại chỉ dùng để nhận diện bảo vệ.
- Mỗi đòn tính một lần. Ưu tiên nhốt, rồi chỉ bào. Nếu không có lần trúng chắc, tranh nguồn hoặc thiếu xác nhận thì chưa rõ, kế đến là gặp khiên, còn lại là phí. **Dùng = ích + gặp khiên + phí + chưa rõ.** Một đòn ích vẫn có thể tranh nguồn ở máy khác.

| Món | Cách tính |
|---|---|
| Đinh, Phi tiêu, Bóng điều khiển GH | Ghép một lần trừ với một lần bấm và lệnh kích đúng loại. Trong khoảng −0,03 đến +0,9 s từ lệnh cần đúng một tâm tại ô Đinh, hoặc đúng ID và ô Phi tiêu, hoặc ID bóng mình có cờ điều khiển. Theo tia thực của cụm, nhịp lan khoảng 1/30 s mỗi ô. Chỉ dùng đầu mút để giới hạn tầm chưa biết khi còn một tâm phù hợp. Phi tiêu in ném / có nổ / nổ do tiêu. Quả đúng ID và ô, tuổi ≥2,85 s vẫn ghi có nổ nhưng chưa rõ do tiêu, không nhận ích. |
| Khiên tay, đội, Plus BN | Có ích khi đang bật và tia còn trên 0,25 s với byte nt bằng 0, mỗi ô tính một lần. Cộng diện tích chồng hộp [x−16,x+16] × [y+4,y+19] đạt 316 px². Phí nếu không đỡ. Hết trong tia chỉ xét mẫu đầu hết khiên. Tự động theo dõi riêng ở dính. |
| Kim, Kim đôi, Kim Plus BN | Ghép đúng một lần trừ với một lần nhốt, thoát thì có ích. Gục chưa trừ là chết trước khi kịp Kim, kể cả khi đã hết Kim. Thoát không trừ Kim ghi riêng. Không cộng pet TK lần nữa. |
| Lò xo BN | Không dính trong 2 s từ lúc thấy trừ thì có ích. Vẫn dính là phí. Thiếu đoạn sau thì chưa rõ. |
| Sâm, Siêu sâm, Khoan, Radar, Kính BN | In giây thấy trừ và số trận dùng trước giây 5. Chưa đo ích và phí. |
| Keo, Bẫy chuột, Vỏ chuối, Bóng tàng hình BN | Chưa đo ích, phí, tự dính. Tụt tốc không đủ chứng minh tự giẫm Keo. |

### Dấu bản và giới hạn

- `dau_ban` là BAN gốc. `dau_nao` băm tên và nội dung Python/JSON ngay dưới ba thư mục não, bỏ các tệp hạ tầng liệt kê trong `choi_lo.dau_nao`. Ghi cả hai vào `vao_tran` và JSON lô. Dấu não có thể đổi cả khi sửa phần khởi động trong `vong_pro.py`.
- Khi có nhật ký `A.log` cùng thư mục với `lo_A.json`, đối chiếu KQ_TRAN theo đúng tên tệp và thứ tự. Lô 8 dùng log để đối chiếu. Muốn GIỮ hoặc BỎ, từng trận phải có cả dấu bản và dấu não trong `vao_tran` và JSON lô, khớp từng dấu. Thiếu thì chỉ in bảng và CHƯA KẾT LUẬN (thiếu dấu). Cặp dấu cũ `bee6fff4` và `c93cf7ee` dùng chung nhóm đối chiếu theo `gop_tham_khao`. Lô thiếu `ma_ra` hoặc `bo_kiem_may` không đủ điều kiện quyết định.
- Bảng chỉ hiện món có tên trong `TEN_MON`. Mẫu túi thiếu khoá được báo theo giây. Không tự suy món bị trừ từ khoá biến mất. Tệp thiếu đầu, cuối, gói, vị trí hoặc lỗi gzip bị loại. Từ giây 0,5 đến mốc sớm hơn giữa giây 179 và kết thúc trận, khoảng trống mẫu từ 1 giây (`sach.im_goi_max_s`) kể cả hai biên là THIẾU DỮ LIỆU. Dừng lô và không chấm tệp này.
- Cần khoá ID người hạ, kết quả chính thức, chủ và ID tâm nổ tức thì, lần kích được máy chủ nhận, sự kiện pet, lý do nhảy và liên kết đặt bẫy với hiệu ứng từng người. Cần bộ đo hết đường độc lập từ BN và mốc chuyển pha đáng tin.
- Bảng đọc thẳng gzip. Không chạy tiến trình con, không tạo pkl, không nhập não. Cuối bảng in SHA-256 của quy tắc, mã chấm, mã sạch mạng và hai tệp định dạng. Cần khoá bản chuẩn chỉ đọc ngoài cây sửa để đối chiếu các dấu này.

## 4. Kiểm nhanh (phòng giả = bộ lọc): `cham/kiem_nhanh.sh`
```
python3 do_dac/chay_roi.py do_dac/ban_ghi/kiem_nhanh_<giờ>.log bash cham/kiem_nhanh.sh do_dac/ban_ghi/kiem_nhanh/<giờ> 4
```
Số cuối = số việc nặng cùng lúc (4; 2 khi người dùng đang mở game khác). Chạy: bàn tay, diễn tập 40 lượt (chia luồng), bàn cảnh 187 cảnh, bàn trễ, kiem_canh, 30 giây đầu.
Xong: `<thư mục>/tom_tat.txt`, dòng cuối `XONG ma N` (0 không thấy lỗi, 1 có lỗi, 2 có bàn không xong). Đầu `kiem_nhanh.sh` ghi rõ bàn nào bắt được gì / không bắt được gì.
Đợi khi đang có trận thật (khoá). Bản cũ: `NAO_CU=<thư mục chứa nao_pro + mon> bash cham/kiem_nhanh.sh ...`.

`do_dac/nang.sh` (thêm 20/12, mặc định như cũ): `NANG_SO=4` cho tối đa 4 chỗ; đợi khi có khoá "đang đánh".

## do_buoc3.py (21/12/2026)
Đo từng dòng của bước 3 (ba món kích nổ) từ bản ghi: `PY cham/do_buoc3.py --cu <trận> --moi <trận> [--tung-cu]`. Kết quả từng cú lấy của `bang_diem.kich`; các phép đo thêm (dòng 2–8) chưa thẩm định, chỉ để so hai bản.

## do_ray.py (23/12/2026): thước "đi theo đường nâng cao", SỐ CHÍNH của lô 28
`do_dac/nang.sh PY cham/do_ray.py --tran <trận> ...` (hoặc `--lo 27`, `--tu-kiem`). Chỉ đọc bản ghi trận.
- **SỐ CHÍNH = "% thời gian trên đường nâng cao"** (người dùng chốt 23/12 ~16:00): giây ở đúng trên đường ÷ MỌI giây pha đánh (còn tối đa 14 thùng). Đứng trên đường tính, băng ngang không tính.
- Luôn đọc kèm hai dòng chặn gian (% giờ ở liền một ô > 0,3 s; số ô khác nhau mỗi 10 s), vì đứng yên hay lắc trên vạch vẫn được 100 %.
- **Số nền:** lô 26 = 24,5 %; lô 27 = 45,3 %; bot ray chạy riêng ngoài não (gói 1b, 5 hạt) = 74,5 % (72,6–77,3).
- Dải đường đã KHOÁ (`DAI_COT`, `DAI_HANG`): lấp khe 1 px đã đổi 0,8–2,9 điểm, nên đổi dải là phải đổi `PHIEN_BAN` và đo lại mọi số nền.
- Đổi hướng mỗi giây và đoạn thẳng chỉ in ở cuối bảng để tham khảo (người dùng bỏ hai mốc này). Số "không lý do" từng khúc còn báo oan vài chỗ: không dùng để chấm.
- Chưa rõ: 100621 giây 120,25 có khúc khung 40 lấn 4,2 px vào ô có bom nằm sẵn (trái luật va vật đã đo); số chính không dùng phép này.
- Lịch sử soi: `tai_lieu/phan_tich/20261223_thuoc_ray_soi2.md`, `..._soi3.md`, `..._sua3.md`. Tự kiểm 113 dòng.

## dung_yen.py (24/12/2026)
% thời gian ĐỨNG YÊN theo vị trí trong bản ghi trận thật: mẫu không dịch quá 1 px trong ±40 ms, tính từ lúc `ray_bat` tới hết trận (chưa trừ lúc bị nhốt).
`python cham/dung_yen.py do_dac/ban_ghi/<trận>_pro.jsonl.gz ...` in: % đứng yên, số đợt ≥ 0,3 s, 5 đợt dài nhất (giây dài, giây bắt đầu).
Đối chiếu 24/12: trận 231154 ra 5,2 %, trận 001646 ra 10,5 %, khớp script phát lại của người dựng (`yent5.py`). Số nền các trận tập: 192420 6,1 · 202908 6,6 · 212222 2,4 · 231154 5,2 · 001646 10,5.
Thêm 24/12 ~03:20: `dung_yen.py` in thêm dòng LAC (lắc tại chỗ, định nghĩa của Codex soi #67: ba lượt liền cùng trục, đảo chiều hai lần, mỗi lượt ≥ 2 px và ≤ 0,5 s, nghỉ ≤ 60 ms, cả ba trong khung 20 px). Đối chiếu lô 28: 9,11 / 5,78 / 6,40 s (Codex: 9,13 / 6,04 / 6,46). `tep.gz:GIAY` = tính từ giây đó (trận không có `ray_bat`).
Số nền đứng yên · lắc (% pha đánh): lô 26 gộp 4,9 · 7,1; lô 27 gộp 1,9 · 12,8; tập 4 (231154) 5,2 · 2,8; tập 5 (001646) 10,5 · 6,7; tập 6 (015659) 1,2 · 6,0; lô 28 gộp 2,3 · 5,6 (từng trận lắc 6,4 / 5,6 / 4,7).

## do_ray.py bản sua4 (24/12/2026 ~07:00)
Sửa lỗi số thực ở mép dải (người soi lô 28, phát hiện 87 trong `tai_lieu/phan_tich/20261224_lo28_ngoai_duong.md`): thân đứng đúng mép 6,2 px tính ra 6,1999999 nên bị coi là ngoài đường. Nay mọi mép cộng / trừ 0,01 (`SAI`); định nghĩa dải KHÔNG đổi (dọc 14,5–20; ngang 6,2–10,8). Tự kiểm vẫn đúng hết.
Số nền đo lại (cũ → mới, % thời gian trên đường): lô 26: 24,5 → 24,8 · lô 27: 45,3 → 45,5 · lô 28: 68,7 → 69,7 (từng trận 72,4 / 63,2 / 71,6) · tập 4 / 5 / 6: 73,4 / 69,6 / 65,9 → 73,7 / 70,2 / 66,6. File: `do_dac/ban_ghi/lo2627_thuoc_sua4.txt`, `lo28_thuoc_sua4.txt`, `tap456_thuoc_sua4.txt`. Slide lô 28 (in trước khi sửa) ghi số cũ 68,7.
