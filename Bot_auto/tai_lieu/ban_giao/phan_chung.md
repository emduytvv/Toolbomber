# Bàn giao phần chung `mon/` + `san_boss/` (19/12/2026, viết sau khi bị ngắt lúc 15:16)

Viết từ trí nhớ, không chạy lại gì. **[ĐO]** = có số từ bản ghi / phát lại / trận thật. **[ĐOÁN]** = chưa kiểm.
Chưa có sửa đổi nào dưới đây được đánh trận thật. Nháp: `N` = `/private/tmp/claude-501/s/756992140192/scratchpad/boss` (có thể bị dọn).

## 1. Lúc bị ngắt

Đang chạy lại bộ kiểm của 2 não (`--ban-tay`) với `mon/` mới và vừa ghi xong ghi chú.

**Đã ghi đĩa, đã kiểm offline**
- `mon/bang_v.py`: `noi_vong(v, dang_don)`, `duoc_mo`, `duoc_thu`, `theo`. `kiem_bang_v.py` đúng hết.
- `mon/don_no.py`: lớp `Kim` (số ở `thong_so_mon.json["kim"]`), `kiem_kim.py` đúng hết.
- `mon/loi_thoat.py`, `kiem_loi.py`, `do_loi.py`.
- `mon/tinh_the.py`: sửa lỗi của tôi. Từ 13:11 tôi chèn `hien`, `cho_space` vào giữa `TinhThe` nên `DocTinhThe` báo lỗi, mọi bộ phát lại dùng nó đều hỏng. `nen_mon.py`: đã dời 2 trường về cuối.
- Sau khi dời trường: 8 bộ kiểm trong `mon/` đúng hết; `nao_boss_moi/kiem_boss.py --ban-tay` và `nao_pro/kiem_pro.py --ban-tay` in "ĐẠT HẾT".
- `san_boss/nick.py`: đường nhặt vàng mới (giữ đích đi vòng) và 1 dòng gọi `bang_v.noi_vong` trong `_vong`.
- `san_boss/xep_boss.py`: bộ `moi2`. **Đã xếp thật cho BLUEE lúc 15:05**: Sâm sang ô 9, Kính sang ô 13; ảnh từng cú kéo đúng, chưa đối chiếu `o_do` của trận kế.

**Đã ghi đĩa, CHƯA kiểm đủ**
- `nick.py` có cả hai sửa trên: mới `py_compile`, và chạy khô `thu_kho.py` 1 bản ghi (144747), kết quả giống bản cũ.
- Bộ kiểm của não đóng băng `1ceffab7` với `mon/` mới: chưa chạy được (thiếu đường dẫn bản ghi trong bản chép ở `N/thu_v`). Đã phát lại 3 trận boss với cặp này thì chạy bình thường.
- `nao_boss/kiem_boss.py`: chưa có kết quả. `N/bo.sh` viết rồi, chưa chạy.

**Chưa viết / chưa làm**
- 2 não CHƯA nối `Kim`, `loi_thoat`. Pro CHƯA gọi `noi_vong`. Tôi chưa nhắn cho agent não nào. Boss được nối từ `nick.py`.
- Gom Sâm + Kính + Radar vào 1 lần mở bảng: chưa làm, vì Ctrl dùng món xong là bảng đóng [ĐOÁN, theo bảng giả trong bộ kiểm]. Mới rút ngắn đường mũi tên: Sâm 4 còn 2, Kính 3 còn 2, tính ra bớt ~0,13 s trên ~0,8 s.
- Phần 4 (gộp thước đo): chưa bắt đầu.

## 2. Kết quả đã đo

**Vàng sót sau khi boss chết (~75 món)**
- [ĐO, thật, đường CŨ] 12 trận từ 13:22: 7 0 1 2 2 5 4 2 2 0 0 8, trung bình 2,8. Trước đó 18 trận từ 12:52 trung bình 5,3 (có trùng vài trận với 12 trận này).
- [ĐO, mô phỏng] 125256 / 130313 / 130845 / 122254: cũ 13 / 18 / 8 / 0, mới 5 / 1 / 3 / 0; số lần đổi hướng của bản mới 2 / 1 / 3 / 0. Ba trận đầu cũng là trận dùng để chỉnh.
- [ĐO, mô phỏng] 5 trận không dùng để chỉnh: cũ 2,8, mới 2,4; đổi hướng 4,8 và 5,6. Gần như ngang: bản mới chủ yếu cứu ca xấu hiếm.
- Nguyên nhân ca xấu: đích là ô kế trên đường đang chờ tia tan nên đứng đợi 2–3 s. Mô phỏng sót ít hơn thật (thật 20 và 20): chỉ dùng để so hai bản. **Số THẬT của bản mới: chưa có.**

**Bảng V nuốt Space**
- [ĐO] BLUEE từ 130544: 35 / 904 lệnh `dat` mất Space, cả 35 lúc bảng V mở. HLM36 12:07–14:50: 13 / 2.341, trong đó 8 lúc bảng V mở; 5 lệnh kia chưa rõ vì sao. 144738: 0; 145019: 2.
- [ĐO, phát lại đúng giờ, phím giả] boss 144412 / 132756 / 131433 (8 s đầu): mất 5 / 4 / 3 còn 0 / 0 / 0; pro 145019 (70 s đầu): 3 còn 0. p99 không đổi (boss ~5,2 ms, pro 5,9 ms).

**Không mở V lúc dở đòn**: chặn 0,12 s sau Space, 0,45 s sau Bóng điều khiển, 0,2 s sau Đinh / Phi tiêu / Keo, và khi `dang_don()` đúng. Kim luôn được mở. Các mốc giây là tôi chọn [ĐOÁN], ca gốc là 131718 giây 86,53.

**Radar**: [ĐO] 131100 sau khi hạ bấm Ctrl 13 lần trong 4,2 s, túi vẫn 4. Nay giãn 0,7 / 1,4 / 2,8 s, đồng hồ giả còn 4 lần. Vì sao game từ chối: chưa rõ.

**Kính soi**: [ĐO] dữ liệu soi về ~0,01–0,06 s sau khi bảng đóng (144412, 132756, 131433), rồi còn đổi thêm. Cửa nhận đã mở, đúng trong bộ kiểm; phát lại trận thật vẫn ra 0 ô vì giờ bấm lệch giờ ghi. **Chưa chứng minh được trên dữ liệu thật.**

**Kim / pet**: [ĐO] 39 lần Kim khớp 39; 4 lần pet khớp 4 khi coi BLUEE mang Pet051 trước 10:02 (bản ghi cũ không có mã pet). Lúc không có pet, Kim ăn trong ~0,05–0,13 s.

**Lối thoát** (333 bản ghi; bảng đủ ở `tai_lieu/thiet_ke/mon_chung.md`): [ĐO] AUC đếm ô cũ / `tre` / `bit`: pro 0,561 / 0,572 / 0,544 (13 lần dính, quá ít); boss 0,685 / 0,718 / 0,768. Báo được khi còn lối: pro 6 / 13, boss 6 / 56. Ở boss, 34 / 56 lần chỉ thấy khi đã hết lối, nguyên nhân chưa mổ.

**Não `1ceffab7` + ô mới, 23 trận** [ĐO]: Dark Hero 6 / 10, Super Fighter 13 / 13, gục 0, dính 4. `5ba59ccd` + ô cũ: 25 / 30 và 29 / 29. Mẫu nhỏ, khác bộ ô, chưa kết luận bản nào hơn.

## 3. Đã thử mà hỏng
- Đường nhặt đi vòng mà không giữ đích: sót 4 / 2 / 8 nhưng đổi hướng 9 / 15 / **101** lần.
- Luật quán tính 0,07 s cho Đinh: bắt 3 / 33 ca rời ô, chặn oan 16 / 104 đòn tốt.
- Đòn "bịt lối" địch bằng bom nằm lâu: dính 1 / 28.
- `bit()` mỗi nhịp ở pro: p99 6,5 ms, quá nặng. Chỉ gọi cho ô sắp thả, làm điểm trừ, không làm cửa cấm.
- Khiên Plus ở phòng boss: túi báo 0, không dùng được. Kim Plus: người dùng chốt là không dùng được.

## 4. Bẫy và lệnh
- `TinhThe`: chỉ thêm trường ở CUỐI. Não `1ceffab7` gọi theo thứ tự, thêm giữa là lỗi `'list' object has no attribute 'get'`.
- `nick.py` dùng `mon/` nằm cạnh não đóng băng. `dong_bang_1ceffab7/mon` KHÔNG có `noi_vong`: chạy bản đó thì lỗi nuốt Space vẫn còn. Đóng băng não mới phải kèm `mon/` + `nao/` cùng commit.
- `kiem_boss.py`, `kiem_pro.py` không có `--ban-tay` thì không in gì mà vẫn trả mã 0: đừng tưởng là đạt.
- Mỗi game chỉ 1 kết nối đọc bộ nhớ. Lúc 15:05 PID BLUEE 26282, xyztt 54943; HLM36 64142.
- Túi trong bản ghi cập nhật chậm ~0,1–0,3 s. `thu_nhat_2.py` (so 2 bản `nick.py` qua biến `NICK`) chỉ có ở `N`.
- Săn, trong `san_boss/`: `MOI=1 ./san_cum.sh roi SO_CUM [NÃO]` (10 trận / cụm, chạy rời). Có file `DUNG` thì dừng; main tạo 14:48, lúc tôi bị ngắt vẫn còn. Main dặn chỉ xoá khi main chuyển mã não boss mới: 2 trận, ổn thì đủ 10, rồi dừng báo.
- Bảng kết quả: `bang_ab.py 20261219_132200`. Chạy khô: `NAO_BOSS=<não> thu_kho.py <bản ghi> MxD <o_do>`. Xếp ô: `xep_boss.py 26282 bo moi2 thu` (bỏ `thu` là kéo thật). Việc nặng qua `do_dac/nang.sh`.

## 5. Việc kế, theo thứ tự tôi đề nghị
1. Chạy lại đủ bộ kiểm với mã hiện tại, gồm `nao_boss/` và não boss sắp đóng băng kèm `mon/` mới.
2. Nối `noi_vong(self, dang_don)` vào cuối `__init__` của `nao_pro/vong_pro.py` (chủ não pro làm), rồi lớp `Kim` vào 2 não.
3. Khi có lô thật theo lệnh main: đo vàng sót thật, số `dat` mất Space (phải 0), Kính có ra ô không, giờ Sâm / Radar ăn, `o_do` có khớp `moi2` không.
4. Mổ 34 lần mất lối đột ngột ở boss trước khi nối `loi_thoat` vào não boss; ở pro thử `bit` cho ô sắp thả khi có thêm trận.
5. Phần 4 gộp thước đo. Cửa an toàn (`duyet_*`, `_lich`, `_san`) gộp sau cùng, phải có main duyệt.
