# Soi ĐINH GÓC (e6c5e71 → 93c9510, đã gộp bd03e2f) · Opus soi thay Codex · 23/12/2026 ~04:35
Script tự viết, CHƯA THẨM ĐỊNH: `/private/tmp/claude-501/s/072625228524/scratchpad/soi_goc/` (`that.py`, `that2.py` = bản ghi; `canh*.py` = não thật trên sân diễn tập, có nổ lây; `phu.py` = đột biến).
**Lô 26 (4 trận, câu 7): 12 cú Đinh, 0 dính, không cú nào có khiên che lúc nổ.** Lúc nổ thân đã đứng yên 106–186 ms, chồng tia 260–305 px² (dính từ 316), bom rơi đúng ô 12/12, sau khi bấm Đinh không bỏ dở cú nào.
Trúng 9, hụt 3 (040723 g45,67 và g51,73; 041037 g46,17; cả ba P báo 0,92), gặp khiên 0. Lô 25 não mới 12/12: mẫu nhỏ, chưa kết luận là tụt. Mở → Space giữa 292 ms.
Mở 35 lần, bỏ 23, đều chưa tốn Đinh: 18 `dich_di_mat` (11 lần có báo máy chắn lối), 5 `het_duong_lui`. Suýt dính lúc chờ ở góc: không thấy; chỗ đứng của các lần bỏ sớm nhất 1,06 s sau mới có tia đủ dính.
## Phát hiện
1. mon/don_no.py `_nhip_luot` (nhánh `luot_ra`, "lối ra vừa bị bịt: góc này tia không trúng") + nao_pro/kiem_pro.py ca `l2` | VỪA (thước sai) | Bom địch ở ô bên nằm trong tia Đinh nên nổ lây ngay, tia của nó phủ ô chéo. Dựng có nổ lây, bom hiện 5 / 20 / 60 / 200 ms sau Space: ở ô bên dính 4/4, ở ô dưới dính 4/4. Ca `l2` báo "không dính" vì bàn giả không cho nổ lây. | Cho `_choi_mang` nổ lây rồi viết lại ca `l2`; sửa chú thích.
2. nao_pro/mon_danh.py `_loi_chac` | VỪA | Hướng kia thoáng là cho bấm ngay, dù máy đứng sát ô bên của hướng đang nhắm. Dựng bom ở ô bên ~66 ms sau phím Đinh (đã Space, chưa nổ): 13/13 dính; hiện sớm hơn (5, 30 ms) thì đổi hướng kịp 26/26. Thật: 0/12. | Trước khi bấm Đinh, máy vào được ô bên trong ~0,12 s thì đổi góc hoặc đợi.
3. nao_pro/nao_pro.py `_nhip_luot` (dòng `san.khoang[o_cua(m.x, m.y)]`) | VỪA; hậu quả là chết nhưng ca dựng ép, có sẵn từ lướt cũ | Đã bấm Đinh mà cửa bác thì chỉ xét nguy ở Ô CHỨA TÂM. Ở góc, tia ngang hàng dưới chồng 438 px² = dính, mà ô tâm vẫn sạch. Dựng: một bên tường, bom chặn ô bên 5–40 ms sau phím Đinh, hàng dưới nổ sau 0,5–1,4 s: đứng chờ rồi dính 14/14, lướt cũ cũng 14/14. Máy ở xa nên thực tế chốt `dinh_loi_chac` gần như loại ca này; 120 bàn ngẫu nhiên không gặp. | Xét bằng thân: `san.cham(m.x, m.y, t)` với t từ 0 tới 0,45 s. Thử vá trong script: 14/14 → 0/14 (Đinh thì sót sàn).
4. mon/don_no.py nhánh `luot_ra` | GỢI Ý, có sẵn | Sau Space không hỏi lịch nguy nữa. Bàn ngẫu nhiên số 1: ô chéo bị bom chặn, dừng ở ô bên, 0,5 s sau dính bom khác (lướt cũ cũng dính). | Sau khi nổ mà lối ra bị chặn thì trả về né thường.
5. `GOC["cho_dich"]` 0,4 s | GỢI Ý | 18 lần đứng chờ rồi bỏ, mỗi lần 0,22–0,42 s. | Máy chắn lối thì thử góc kia hoặc bỏ sớm.
## Trả lời câu hỏi
1. Không có ca nào ≥ 316. Game chấm theo HÌNH: lô 25 có 7 cú hình < 316 mà vị trí máy chủ ≥ 316 (tới 365), 0 dính; 4 cú hình ≥ 316 (319–376) dính cả 4. Sau khi hình dừng, vị trí máy chủ còn trễ (40 ms: hơn nửa số lần lệch > 0,6 px; 100 ms: 1–2 %) nhưng không ảnh hưởng dính. Bom rơi đúng ô 12/12, lệch tới 19,4 ; 15,4.
2. Ca soi 3 mục 2: 0 dính, Space sau 41–116 ms. Mục 3 (tường / thùng chéo sau): 5/6 nổ đúng, 1/6 bỏ khi chưa tốn Đinh, 0 hao. 120 bàn ngẫu nhiên có máy thả bom chen: góc dính sau Space 3 (nổ sạch 54), lướt cũ 13 (nổ sạch 49).
3. Lưới dùng giờ nổ rút từ bản ghi. Lướt cũ 10 % so thật 4/18 vẫn trong mức may rủi (xác suất ~10 %). Lưới thiếu tường, máy và nổ lây; thiếu nổ lây che mất phát hiện 1–2.
4. Chạy lại lưới: tốc 9,6–10 bỏ 13–24 %, do nhích qua lại tới hết giờ. Đổi điểm nhắm, trớn, thời gian yên không giảm rõ. Lô 26 (tốc tới 9,6) 0/35 lần bỏ vì lý do này: chưa cần sửa. Đinh sót: 0.
5. `Dinh()` mặc định giống hệt bản cũ 1.200/1.200 ca, file não boss không đổi. Đột biến 6 kiểu đều có ca SAI (tich 150: 5 ca, tich 160: 4, nới mép: 3, yen 0: 3, giu 0: 2, đổi điểm nhắm: 1).
6. **KHÔNG có lỗi NẶNG chặn đánh tập tiếp.**
## GẠT RA NGOÀI
Không kiểm được: Đinh góc trên máy cũ / mạng chậm (chưa có cú thật); đánh với NGƯỜI (máy ít thả bom chặn hơn, phát hiện 1–3 có thể gặp nhiều hơn). Không soi: vì sao 3 cú P 0,92 hụt, nối bom, nửa ô. Không chạy lại bộ kiểm boss và cả bàn tay, chỉ chạy 10 ca mới.
## KẾT LUẬN (B) · Giữ, sửa thêm 1–3 trước khi đánh với người; đánh tập tiếp được.
<!-- DU -->

## Phán quyết Claude chính (23/12 ~04:29)
- Kết luận (B) nhận: giữ Đinh góc, đánh tập tiếp được. Chưa tự dựng lại các ca "dựng" của người soi.
- 1, 2, 3: nhận, sửa thành một việc riêng TRƯỚC KHI ĐÁNH NGƯỜI (không gấp hơn phần đi nửa ô + nối). 3: ưu tiên bỏ đòn khi tia chạm THÂN, chấp nhận sót Đinh hơn là dính.
- 4, 5: ghi nợ.
- Trúng 9 (sự kiện của não `pro_mon_kq`) hay 11 (`cham/bang_diem.py`, ghép bản ghi)? Bảng lô dùng số của `bang_diem.py` cho mọi lô, giữ 11; hai nguồn lệch nhau 2 cú, cần xem lại khi sửa thước món.
- Phát hiện đáng nhớ: game chấm dính theo HÌNH trên máy mình, không theo vị trí máy chủ (7 cú máy chủ ≥ 316 mà hình < 316: 0 dính; 4 cú hình ≥ 316: dính cả 4).
