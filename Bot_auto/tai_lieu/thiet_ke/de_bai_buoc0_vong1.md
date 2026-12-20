# Đề bài bước 0, vòng sửa 1/3 · Sửa theo review lô 6 · viết 20/12/2026 ~10:20

Thuộc [ke_hoach_pro_v2.md](ke_hoach_pro_v2.md). Người làm: 1 agent Fable 5.2 high. Người soi: Codex. **CHỈ SỬA LỖI, không thêm chiêu / tư duy mới nào của bước 2–7.**

## Bối cảnh
- Bản `89570e1` (não `96fdad45`) sửa 5 lỗi lô 5, kiểm offline đạt, nhưng đánh thật hỏng: trận `20261220_091251` thua giây 54,1, 5 lần dính (2 mất khiên tự động + 3 nhốt), 3 lần hết đường.
- Codex soi: [../phan_tich/20261220_pro_lo6.md](../phan_tich/20261220_pro_lo6.md) (ĐỌC HẾT, đây là danh sách việc). Trận đó mạng trễ p50 488 ms (bình thường ~40 ms), có lúc 1,67 s không có gói, lệch vị trí p95 153 px. Kết luận: giữ MỘT PHẦN bản sửa, không dùng nguyên.
- Đọc thêm: `../phan_tich/20261220_pro_lo5.md`, `../ban_giao/hlm36.md` mục 10–11, `CHOT.md` mục 4, 8, 11.

## Làm gì (theo mục 5 của review lô 6, làm theo thứ tự, xong việc nào đo việc đó)
1. **Trả 2 thông số về mốc cũ:** `vong.loi_min` = 0,08 và `vong.du_day` = 0,5. Thiếu suất bóng cho dãy hai quả thì chấm lại như vòng MỘT quả (ca 21,33 s: chỉ còn 1 suất mà vẫn lấy điểm của dãy rồi bấm quả tự khoá đường).
2. **Bỏ phép trừ lịch lần hai** ở `vong_noi.py` (review mục 3, dòng 127–130 → 92 → 70–71): lịch đã duyệt phải bằng lịch được dùng. Giữ phần duyệt cả hai giờ trước quả đầu; kiểm lại đường và suất khi bàn đổi.
3. **Bảo vệ khi dữ liệu cũ / mạng trễ (lỗi có từ trước, quan trọng cho đánh rank):**
   - Bom mình đã bấm mà chưa thấy hiện: giữ lịch nổ theo GIỜ BẤM cho tới khi đối chiếu được ID, không được quên sau 250 ms (ca 5,96 s: bom #4 hiện trễ 349 ms; ca 44,38 s: bom #92 hiện trễ 2,8 s).
   - Khi gói về cũ hoặc hai vị trí (hình / báo về) lệch lớn: tính cả đoạn mình có thể đang đứng, DỪNG nối sát và Đinh lướt, ưu tiên ra khỏi tia. Ngưỡng để ở JSON.
   - Phần này nằm ở `nao/` (dùng chung 2 não): sửa sao cho não boss không đổi hành vi nếu không bật (thông số mặc định giữ như cũ cho boss), hoặc làm ở lớp `nao_pro/`.
4. **Sửa script chấm `nao_pro/dat_lo.py`:** "dính" = bị nhốt + mất khiên tự động (khử trùng một vụ tính hai lần); báo "thiếu mẫu" thay vì 0/0; chặn đủ các điều kiện ở `ban_giao/hlm36.md` mục 11 (cả hết đường, phủ mới); ghép lệnh với ID bom trong cửa sổ đủ rộng khi mạng trễ và in độ trễ mạng (p50 / p95) + lệch vị trí p95 của trận để biết trận có "sạch" không.
5. **Xác nhận món riêng từng loại** (review mục 5, P1): Lò xo, Đinh, Kim, hiệu ứng pet; `nao_pro.py:136` đang truyền nhầm trạng thái mở bảng vào tham số hiệu ứng pet. Phần huỷ vòng khi máy khoá: giữ log, tạm dùng cách huỷ cũ ở nhánh chưa kiểm đủ.
6. **Thêm phép kiểm offline còn thiếu** (vì sao offline đạt mà đánh thật hỏng, review mục 4): phát lại TỪ GIÂY 0 (có pha farm); chèn chuỗi trễ và nhảy vị trí thật của trận 091251 vào 2 trận lô 5; máy có thả bom.

## Không đụng
- Không đưa gì của bước 2–7 vào. Không sửa `mon/so_dich.py`, `mon/kiem_so_dich.py` (bước 1 đang được soi). Không đụng `san_boss/`, `nao_boss_moi/`, 3 nick cày vàng.
- KHÔNG chạy game, không gửi phím / chuột, không đọc bộ nhớ game đang chạy: trận thật do Claude chính cho đánh sau khi bạn báo xong (và chỉ khi mạng sạch).
- Lệnh nặng qua `do_dac/nang.sh`, TỪNG CÁI MỘT (lần trước chạy 10 luồng diễn tập song song làm tải máy lên 38, người dùng đang dùng máy).
- Không commit, không tạo `.bak`. Python: `~/SacNuocAutoClick/.venv/bin/python`.

## Số phải đạt (ghi trước khi code)
| Việc | Đạt khi |
|---|---|
| `dat_lo.py` mới chấm trận 091251 | ra đúng 5 dính, 3 hết đường, "thiếu mẫu" cho nối / sát / phủ; in được trễ mạng ~488 / 761 ms |
| `dat_lo.py` mới chấm lô 5 (060434, 060749) | dính 0, hết đường 0, các số nối / sát / phủ như đã báo (36/145, 24 %, 22/41) |
| Ca 21,33 s của 091251 | không bấm quả tự khoá đường (#40) |
| Phát lại có trễ: ca 5,96 s (#4) | bản trước sửa dính (bắt lại được lỗi), bản sau sửa không dính |
| Phát lại có trễ: ca 44,38 s và 51,95 s | không dính, hoặc nêu rõ vì sao không tránh được (ví dụ máy chủ kéo vị trí về) |
| 187 cảnh lô 4 + 5 | dính 0; hết đường không nhiều hơn bản `be1344bc`; gốc nối ≥ 41,5 %; quả cuối ≤ 0,35 s ≥ 60 %; quả cuối phủ máy mới ≥ 54 % |
| Diễn tập 160 lượt | dính 0 |
| 2 trận lô 5 phát từ giây 0, chèn trễ của 091251 | dính không nhiều hơn khi không chèn trễ quá 1; không có lần nào nối sát / Đinh lướt lúc dữ liệu đang cũ |
| Thời gian tính | p99 mỗi nhịp không tăng quá 10 % so với bản `89570e1` |
| Sau đó (Claude chính cho đánh 3 trận, mạng sạch) | dính 0 (tính cả mất khiên tự động), hết đường ≤ 2 cả lô, gốc nối ≥ 41,5 %, quả cuối ≤ 0,35 s ≥ 60 %, phủ mới ≥ 54 % |

Số nào không đạt thì báo thẳng là không đạt, không nới ngưỡng, không đổi thước đo.

## Báo lại (ngắn)
Từng việc 1–6: sửa ở file:hàm nào; bảng "số phải đạt" với số thật; điều còn lo; lệnh để Claude chính đánh 3 trận và chấm.
