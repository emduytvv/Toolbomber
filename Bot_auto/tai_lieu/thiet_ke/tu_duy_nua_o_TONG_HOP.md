# Tư duy nửa ô: bản GỘP (22/12/2026 ~22:00, Claude chính) · NGƯỜI DÙNG ĐÃ DUYỆT ~22:20, đang code gói 1
Nguồn: [đi + né](tu_duy_nua_o_di_ne.md), [đánh](tu_duy_nua_o_danh.md) (hai agent Opus, chưa ai soi độc lập). Script thử: `do_dac/thu_nua_o/`. Hình: `tai_lieu/tu_duy_nua_o_hinh.png`, `tai_lieu/chon_duong_nua_o_3_vi_du.png`.

## Tư duy
1. Khe (vắt giữa 2 ô) là chỗ đứng, giữa ô là ngoại lệ. Chạy dọc / chờ: khe cột. Chạy ngang: khe hàng. Rẽ và THẢ BOM: đi ngang qua góc.
2. Tia tính theo giờ thân có mặt ở đó, không nhìn xa 0,6–1 s.
3. Dư mỏng (< ~0,3 s) thì chạy thẳng, thoát rồi mới vào khe. Không vào khe về phía đang cháy.
4. Hẹn nối chỉ lái thân khi thật sự đang đi nối.
5. Đường ngắn nhất bằng nhau thì lấy đường có khe (đã duyệt, CHOT mục 4).
6. "Trốn được" = có điểm thân không dính kịp tới (gồm nửa ô), không phải "có ô sạch"; quả nối cuối bấm theo đồng hồ (gốc còn ~0,30–0,33 s). Hai vế phải bật cùng nhau (tách ra từng làm vòng xong 6 → 2).
7. Vòng 2 quả = chạy thẳng một khe, bấm hai lần. Chấm địch bằng diện tích thân, không bằng ô.

## Số
Trận giả 285 cảnh: nửa ô ~30 → ~57 % (chưa tới 75 %), dính 0 → 0, hết đường 2 → 2, trúng máy 227 → 189 (CHƯA RÕ VÌ SAO, phải tìm trước khi đánh thật). Mới thử ý 1–5; ý 6–7 chưa có code nên chưa có số.
Còn chặn: đổi hướng ~7,5 lần / giây (10 % đang vào khe), thùng / bom chặn hai bên 8,9 %.

## Thứ tự
Gói 1: ý 2 + 3 → 4 → 1 + 5; tìm vì sao trúng máy giảm. Gói 2: ý 6 → 7. Mỗi gói: bàn tay, phòng giả, soi, rồi lô xen kẽ với 201a5d6 trên máy mới.

## Claude tự chọn theo khuyên của agent (người dùng nói khác thì đổi)
- Khe cột mà sắp có cả tia dọc lẫn ngang: đủ giờ thì đổi thế, không thì rời ô.
- Ô nối có góc được ưu tiên, trừ khi ô kia phủ thêm hẳn một địch.
- Xếp 2 quả đánh người đứng góc: để lúc đánh người mới bàn.
- Đinh: không bật khiên đứng chịu tia, chỉ Đinh lướt (người dùng ~22:20).
- Múa chờ: giữ lắc nhanh (người dùng chọn B), không thêm luật chạy dài.
