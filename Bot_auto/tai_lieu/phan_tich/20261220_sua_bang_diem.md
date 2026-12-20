# Sửa bảng điểm vòng 2b · 20/12/2026

Đã chấm ngoại tuyến 6 bản ghi. Không chạy game, không sửa bộ ghi, không commit.
Ngoài bốn tệp trong `cham/`, chỉ thêm báo cáo này theo yêu cầu.

## Việc 1–6

1. Xong phần đếm. Tách chủ bóng, người kích và tranh chấp. Gộp ô tia, lọc nt và giây còn. Ghép túi, nhốt, gục, nối và chạm. Có nguồn BN/GH/TK. Chủ bóng và bên chạm vẫn là suy luận.
2. Xong quy tắc. Chỉ sửa khối `ket_luan`. Giữ nguyên `truoc_tran`, ngưỡng sạch và tối thiểu 10 lần nhốt mỗi bên.
   GIỮ khi tổng dính và hết đường BN (nếu có) không tăng, nhốt do bom mình/phút tăng ≥15% và hơn ≥2/3 số cặp.
   BỎ khi dính tăng ít nhất 1 lần ở từng cặp trong ≥2 cặp. Còn lại chưa kết luận. Lô bổ sung phải đảo bên đầu.
3. Xong danh sách mọi ô và túi. Chỉ liệt kê món không dùng ở trận sạch. Keo, bẫy, chuối, bóng ẩn để trống ích/phí.
4. Xong chặn tệp trùng, giờ mơ hồ, tệp hỏng, trận lỗi, người lạ, lô dở, cùng bản và cờ chẩn đoán. Không gọi tiến trình con hay ghi pkl.
5. Xong `cham/kiem_bang_diem.py`. **110/110 ĐẠT**, mã 0. Gồm 87 ca từ bản ghi và 23 ca giả.
6. Xong `cham/README.md`. Có nguồn, cách tính, mẫu số, lệnh thử và dữ liệu cần khoá.

## Trước → sau

Cột nhốt trước là dòng chính cũ, có cả chung và mồi. Sau chỉ tính bom mình.
Ba cột món ghi số lần có ích / số đã dùng. Dấu — là không dùng. Trận bẩn chỉ để soi.

| Trận | Sạch | Nhốt/phút | Dính | Đinh | Phi tiêu | Bóng điều khiển |
|---|---|---:|---:|---:|---:|---:|
| 060434 | Có | 2,33 → 2,33 | 0 → 0 | 2/3 → 2/3 | 1/3 → 1/3 | 2/3 → 2/3 |
| 060749 | Có | 4,20 → 3,81 | 0 → 0 | 3/3 → 3/3 | 0/3 → 0/3 | 1/3 → 1/3 |
| 232433 | Không | 2,33 → 2,33 | 0 → 0 | 2/3 → 1/3 | 0/1 → 0/1 | 2/3 → 2/3 |
| 232748 | Có | 3,99 → 2,54 | 0 → 0 | 3/3 → 2/3 | 0/1 → 0/1 | 3/3 → 2/3 |
| 091251 | Không | 1,11 → 0,00 | 5 → 5 | 1/1 → 0/1 | — → — | 0/1 → 0/1 |
| 153556 | Có | 3,06 → 2,72 | 0 → 0 | 3/3 → 2/3 | 1/2 → 1/2 | 0/3 → 0/3 |

## Đối chiếu và giới hạn

- 060749 có 10 lần nhốt do bom mình trong 157,312 s. Còn 3 do máy, 2 chung, 0 mồi, 1 chưa rõ. Tia lúc 20,177 / 20,231 / 28,018 lần lượt 177 / 391,5 / 480 px².
- 060434 Đinh 37,63 có ích nhưng chủ nguồn nhốt chưa rõ. Phi tiêu #199 bào hai khiên, tính một món. Chủ bóng là máy.
- 232748 tách tranh chấp lúc 25,000 và 48,884. #108 lệch một ô, nổ cùng #105. Sát 17/27. Phủ mới đúng ô 10/34, thêm #108 thành 11/35. Nhốt → gục 4/17, mình chạm 3, chưa rõ 1.
- 091251 nhốt 51,950 rồi gục 54,084 trước Kim. Hai lần Kim cứu không cộng thêm pet. Dính gồm 2 mình, 1 máy và 2 chưa rõ (9,267 và 49,309).
- Không thể chắc nguồn nhốt máy 11,434 ở trận lag vì thiếu tâm tia còn hiệu lực. Đinh 47,81 không đủ bằng chứng tia nối đến #111, đưa vào tranh chấp.
- Không có ID người hạ. Chỉ ước lượng bằng vị trí trong 32 px lúc gục. Chưa xác minh được hết đường BN, chuyển pha, pet, lý do nhảy và hiệu quả bẫy.
- Cần khoá dấu bản thực và cờ chẩn đoán ở lô. Nhãn cũ/mới ghi đè dấu con. Thiếu dấu khi dùng cây làm việc thì chỉ in bảng. Chưa có lô thật đủ điều kiện để thử GIỮ/BỎ.
- Lệnh mẫu ra sạch 2–1, **CHƯA KẾT LUẬN**, mã 2. Nhập cùng trận bằng giờ và đường dẫn cũng bị chặn, mã 2.
- Đã chạy từng lệnh nặng qua `nang.sh`. Hệ thống báo không đổi được mức nice. Khóa chờ trận vẫn hoạt động.
<!-- DU -->
