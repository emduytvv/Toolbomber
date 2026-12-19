# Bàn giao phần chung `mon/` + `san_boss/` (19/12/2026, viết sau khi bị ngắt lúc 15:16)

## 00. CẬP NHẬT 20/12 02:25: săn boss 1 nick đánh + 1–3 nick phụ (chạy thật với 2 nick phụ)
- Cách dùng, thay / bỏ nick, tham số: [san_boss/THEM_NICK.md](../../san_boss/THEM_NICK.md). Tên nick đọc từ bộ nhớ 0x7bce30.
- `nhat_hut.ChiaNhieu` (3 nick trở lên; 2 nick vẫn `ChiaTui`, so 1.834 nhịp y hệt bản cũ), `nick.NhatTui` (nick không có pet hút), `nick._sam_guc` (Sâm lúc boss gục), `tim_boss.Phu` (nick phụ hỏng thì để riêng).
- Kiểm: `kiem_nhat.py`, `kiem_tim.py` (điều phối bằng nick giả), `thu_tui.py` với `NICK=MxD,xyztt,xHyo:cham TUI=4`. Đo thật: `do_tui.py TU [DEN]` đọc dòng chat "Bạn nhận 1 Rương Hero" trên ảnh từng nick.
- 3 nick rơi 4 túi = 3 Rương + 1 túi thường. Vùng nhớ 0x7bd328, 0x7bd4d8 KHÔNG chứa thông báo nhận Rương (sự kiện `chu_noi` luôn rỗng): bỏ được.
- `vung_boss.nhan_ban`: người chơi lạ (mã C..) lọt vào phòng thì ra, không coi là boss.
- Sửa kết luận cũ: món bấm sau khi boss gục VẪN ăn (Radar 16 trận, Khiên đội, Sâm), không phải "15 / 15 không ăn".
- 02:18–02:46, MxD + .xHL (HLM39) + .Marcelina (MaiNgx), 7 trận hạ boss: còn sót túi đỏ 0 / 7, cả 3 nick có rương 7 / 7 (theo ảnh), món sót 0,7 / 76, Sâm ăn 0,06–0,09 s sau khi boss gục.
  Vàng trung bình mỗi trận ~11.000 / 25.800 / 22.400. Đứng 5–10 s: ~18 boss / giờ (mẫu 5 trận), thoát ngay 2 nick ~41.
- Dòng "túi theo vị trí" trong log hay ghi nhầm người khi 2 nick đứng sát nhau; dòng `RƯƠNG` (theo ảnh) mới đúng.
- Bảng quà "NHẬN KỸ NĂNG" che hộp nhập số phòng của .Marcelina: `nick._lat_the` lật thẻ giữa, CHƯA gặp lại để kiểm.
- Map thưởng: sổ `luot_thuong.json` giờ RIÊNG từng nick, theo ngày; nick hết lượt ra ngay, nick còn lượt ở lại. Rương xanh 96 pet không hút, phải đạp lên (`nhat_thuong.buoc`, chế độ `cham`): trước sót 1–7 món và đứng hết 75 s, giờ sạch trong ~25 s.
  2 lượt đo (02:54, 03:01): .xHL +12.220, +12.190; .Marcelina +6.240, +6.590 (dòng "Bonus" trên ảnh `ban_ghi/ket/*_thuong_*`).
- Còn 30 / 20 s mà boss chưa gục: nick phụ 1 / 2 vào đánh (`nick._vao_danh`, `--vao-danh 30,20`). Mốc so: não `1ceffab7`, 199 trận Dark Hero, 78 trận tới mốc còn 30 s mà boss chưa gục, về sau hạ 30, hoà / thua 48; Super Fighter 200 trận chỉ 3 trận tới mốc đó.
  Phát lại 3 trận (2 trận là hoà 025459): không lỗi, p99 5,1–5,7 ms (bình thường 3,9–4,5).
- **Bản 03:35 (mốc vào đánh 60 / 30 s):**
  - Sót túi 032003, 032645 (cả 2 là MxD không có rương, 2 nick phụ đều có): ở 032003 MxD đứng chờ ô CHÌA KHOÁ đang có tia 3,1 s rồi mới đi lấy túi, trúng túi thường, không kịp tới túi thứ hai; 032645 chưa mổ hết, chắc cùng kiểu.
    Sửa: `nick._lo_chia`, nick còn túi phải lấy thì không chờ chìa. Sau sửa 4 / 4 trận sạch túi, đủ rương.
  - Vàng lẻ dồn cho 2 nick phụ (`--vang-cho phu`, `nick._duong_uu_tien`). Vàng bảng kết quả / giá trị món: nick phụ cao hơn MxD khoảng 3–4 lần (ước chừng, hồi quy 12 trận), nên vàng lệch chủ yếu do hệ số của nick.
    Vàng TB MxD / .xHL / .Marcelina: trước 9.265 / 23.915 / 19.405 (12 trận), sau 6.870 / 24.470 / 18.270 (3 trận, mẫu quá ít).
  - Vào đánh chung, mốc 60 s: 032645 hạ, 033359 hạ, 034324 hoà. Mốc so: 116 trận Dark Hero chỉ MxD đánh mà còn 60 s boss chưa gục thì hạ 68 (59 %). Nick phụ dính 2 lần, chưa ai gục; p99 nick phụ 6–9 ms, MxD ~10 ms.
  - Chưa làm: cứu đồng đội bị nhốt khi đánh boss; đứng tản ra 3 phía lúc boss sắp gục.
- Còn lại: gặp THẮNG lúc thoát thì mất ~2,5 s (trước 9 s); 4 nick chưa thử; `mon/bang_v.py` đang khoá món thụ động sau khi boss gục theo kết luận cũ, `nick._sam_guc` tự vượt qua.

## 0. CẬP NHẬT 19/12 22:40 (agent Opus nối tiếp; các mục dưới là bản 15:16, chỗ nào khác thì theo mục này)

**Số thật của đường nhặt mới** (174 trận hạ boss 17:15–22:00, so 21 trận đường cũ cùng não `1ceffab7` 13:03–14:47; 75 món rơi mỗi trận, có đúng 5,0 s)
| | Cũ | Mới |
|---|---|---|
| Dark Hero: món sót | 5,9 (8 trận) | 2,4 (80) |
| Super Fighter: món sót | 2,5 (13 trận) | 3,7 (94), không hơn |
| Chìa khoá lỡ | 0 | 0 |

Túi đỏ nhặt lúc trung vị ~1,0 s sau khi gục; món cuối ~4,6 s, tức là dùng hết 5 s. Còn lại trung bình 43–48 món ở giây 1, 7–8 món ở giây 4.
Vàng thật cả lô: BLUEE ~10.400 + xyztt ~4.100 mỗi trận. Món lẻ sót ước 500–700 vàng / trận (4–5 %), không đáng sửa thêm.

**PHÁT HIỆN: mất Rương Hero ở nửa số trận.** Lúc boss gục rơi 3 túi mã 35, 2 trong đó là Rương Hero, mỗi người 1 cái (BOSS.md "Túi đỏ: 2 loại"). 151 trận 18:00–22:00: 76 trận bỏ lại 1 túi,
57 trận trong đó 1 nick ăn 2 túi rồi đứng lên túi thứ ba không ăn được, nick kia không tới. Lỗi có từ lúc có `NhatHut` (10:22): nó bỏ luật "nick né giữ 1 túi" của `nhat_vang.py`.
Người dùng nói túi này 100.000 vàng; CHƯA đo, vàng mỗi trận ở bảng kết quả KHÔNG có nó (nằm trong Túi đồ).
Sửa (chép đè 22:43, từ cụm mở SAU giờ đó mới có hiệu lực): `nhat_hut.ChiaTui` + `DiHut.cho(mon_ban, rieng, hen)`, gọi ở `nick.NhatHut.ung_vien`. Nick chưa có túi nào được giữ riêng 1 túi; nick đã ăn 2 túi,
hoặc đứng trong tầm 0,45 s mà không ăn, thì nhường; nick đánh bỏ qua món quanh đường nick kia chắc chắn sẽ chạy.
| Mô phỏng 39 trận (não thật, tia thật, có luật Rương) | Cũ | Mới |
|---|---|---|
| Rương lấy được | 47 / 63 (75 %, khớp trận thật) | 61 / 63 |
| Món lẻ sót | 2,8 | 3,0 |
| Đổi hướng qua lại | 14,8 | 8,3 |
**Trận thật sau sửa (7 trận hạ boss 22:46–22:53, não `48d21383`):** bỏ lại túi 0 / 7 trận (trước: 76 / 151); món sót 3,4; không lỗi. Mẫu ít. 1 trận xyztt được ghi ăn cả 3 túi (trước đó 6 / 151 trận cũng vậy): luật "mỗi người 1 Rương" chưa chắc tuyệt đối.
Kiểm: `kiem_nhat.py` (bàn tay), `thu_tui.py` (mô phỏng), `thu_kho.py` 4 bản ghi không lỗi, giờ tính p99 3,2 → 4,1 ms (mức ưu tiên thấp). Đo trận thật: `do_tui.py ban_ghi/…_MxD.jsonl.gz`. Lùi: `git checkout san_boss/nick.py san_boss/nhat_hut.py`.

**Bảng V, Kính, Sâm, Radar ở trận thật; cách gắn Kim / TinhDon:** `tai_lieu/thiet_ke/mon_chung.md` mục "Bảng V" và "GẮN VÀO NÃO". `kiem_bang_v.py` đo theo giờ thật: chạy thẳng, qua `nang.sh` lúc máy bận thì báo HỎNG oan.

**Còn lại:** (1) đo `do_tui.py` trên lô mới; (2) người dùng mở thử 1 Rương Hero xem được gì (quyết định `GIA_TUI`); (3) vì sao Radar bấm Ctrl bị từ chối liền 24–28 lần ở 4 / 201 trận; (4) gộp cửa an toàn: chưa duyệt.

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
