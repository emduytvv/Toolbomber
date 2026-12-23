# Cập nhật thiết kế đi theo ray, lượt 3 (lượt cuối) · 23/12/2026

Agent Claude Opus high. Nguồn: soi vòng 3, kế hoạch dựng, ba câu trả lời trong CHOT.md, phán quyết thước vòng 3, đều ở `13dc10b`. Chỉ sửa `tai_lieu/thiet_ke/di_theo_ray.md`: 936 → 458 dòng, 157 → khoảng 61 KB. Không sửa code, không commit, không đọc `.claude/worktrees/`.

Tự kiểm: script mở lại mọi file:dòng ở `13dc10b`, không dòng nào nằm ngoài tệp. Không chạy não hay bàn kiểm.

## Đổi gì, ở dòng nào

| Việc | Dòng mới |
|---|---|
| Kiến trúc lớp con `NaoRay` + `CuaRay`, cắm ba chỗ; bỏ cắm ở lớp sân, bản đồ cả sân, sổ nháp, `_quyet_ray` | 227–244; B3 159–169; B9 338–341 |
| Phần ghi “chưa làm ở bản đầu” | 221 (chọn đích khỏi đợi), 244 (nối tiếp từ chỗ trú, #59), 255 (giờ hiện, chủ bom, kéo nổ chuỗi), 273 (tuổi mẫu), 305 (quả chen vệt liền), 306 (vòng quanh, giữ gốc), 309 (xác nhận gửi) |
| Gộp nối rồi mới đánh lô 28 | 383; A8 |
| Đợi: dưới 0,1 s đứng, lâu hơn nhích dài, phần dư đứng | A4, A5; B6 216–220 |
| Số chính là % thời gian trên đường; bỏ mốc đổi hướng, đoạn thẳng | 344–367 |
| Bốn việc thành đã chốt | A6; 108 (cụt), 244 (ô sạch), 243 (cứu nguy), B7.5 (việc game bắt giữa ô) |
| Bám vạch: ngưỡng ≤ 2,0 px, nhích thoải mái, giữ luật đợi hai mẫu | 204–213 |
| Số gói 1b | 104, 108, 130, 176, 180–186, 213, 221, 353–358 |
| Mức đạt | 353, 365: để CHỜ NGƯỜI DÙNG, có ghi bot ray ngoài não mới 74,5 % |
| Ca RAY | 394–421: sửa 04, 05, 09, 17, 18, 21, 22, 24, 27, 29; bỏ 12, 14, 15, 16, 20, 30; ca T, L, D, M, N, V trỏ sang kế hoạch |

**Bốn giả định bị số bác:** đường dài hơn để tới vừa giờ (bỏ, 175); đổi cách lái làm giảm đợi (221); nhích nhiều không có giá (213); khúc cắt dài đúng như hình (104).

**Năm chỗ mô tả sai:** `_ra_bi_khoa`, `_tui_lua` không có tác dụng ở nền (270); dòng 262 của `vong_noi.py` vốn không chạy (301); nối tiếp vẫn bị `vong_noi.py:294–296` huỷ (244); `diem_toi` gọi tiếp hàm cha đọc `self.san` (255); `cua_pro.py:401` gọi thẳng `San.tim`: câu liệt kê hai mươi nơi đã bỏ cùng kiến trúc cũ nên không còn chỗ sai.

## Chỗ các nguồn chọi nhau

1. **Quãng nhích.** Kế hoạch R2 ghi ≥ 12 px, người dùng nói từ nửa ô. Theo người dùng: từ 20 px khi có chỗ. Phải nhắn người sửa `ray.py`.
2. **Khoá `ô*16+13` của `_them_ray`** (kế hoạch mục 1, bước 2) chọi phán quyết #57. `nao/viec.py:123` sẽ đọc 13 là số khe và coi ô ấy không có hạn nổ. Theo phán quyết. Người dựng phải đổi cách đánh khoá.
3. **`_dau_ban` làm tròn giờ nổ 10 ms** (kế hoạch bước 5). #55 không còn áp dụng cho bản đồ, nhưng cùng lỗi ấy vẫn trúng chỗ này: `nao/ban.py:56` cho giờ nổ trôi theo đồng hồ trong khoảng 0,1 giây cuối. Tôi ghi: so theo giờ nổ gốc, hoặc chỉ tính khi sớm lên quá 20 ms.
4. **RAY-03, 21, 22** được kế hoạch giao cho bước 2, nhưng mục 6 của chính nó cắt phần “giờ hiện của quả giả”, “tuổi mẫu” và “vệt liền”. Tôi thu hẹp ba ca về đúng phần còn làm.
5. **“Luôn giữ ít nhất một phím”** (CHOT cũ) chọi lời mới “dưới 0,1 giây đứng”. Theo lời mới.
6. **Số trong CHOT** (45,7 % quãng, 51,4 % thời gian, bot ray 76,9) khác số của phán quyết thước (45,3 và 74,5). Lời người dùng là “% trên đường”, còn định nghĩa do phán quyết khoá. Dùng định nghĩa khoá, in kèm dòng 0 để so.

## Lỗ mới thấy trong kế hoạch, cần chuyển cho người dựng

Khi mọi phím đều bị bác mà chỗ đứng sạch, `nao/viec.py:208–217` vẫn gọi `_dat` với phím vừa bị bác và ghi `da_bam_space`. Kế hoạch chỉ sửa phím ở đuôi `quyet` (`_khong_di_bua`), lúc đó lệnh chờ ảo đã được ghi. Đã thêm luật ở dòng 252 và vào RAY-17.

## Không sửa, và vì sao

- **Mức đạt của lô 28:** không đặt số, chờ người dùng.
- **Hạn 0,30 s cho hẹn nối:** giữ, vì là lời người dùng 12:15. Lời 16:00 nói về đợi tia tắt và không đổi hạn này.
- **Thời gian chừa cho mỗi lần kéo:** giữ 27 ms, chưa ai thử hạ.
- **Số thật của tay lái:** chưa có. Báo cáo thử trong game (16:26) là 0 trận, vì chỗ sinh ra không có đoạn đường nào dài quá một ô. Đã ghi ở dòng 423.
- **Gói 1c:** chưa có bàn giao lúc viết nên không điền.
- **Bảng B8:** gộp 46 dòng thành 7 nhóm. Danh sách từng hàm ở bản cũ: `git show e4d2845:Bot_auto/tai_lieu/thiet_ke/di_theo_ray.md`.

<!-- DU -->
