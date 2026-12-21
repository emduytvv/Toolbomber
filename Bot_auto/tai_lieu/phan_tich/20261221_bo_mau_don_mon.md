# HLM36 · Bộ mẫu đòn món · Bước 3 · 21/12/2026
40 trận đủ dữ liệu. Lô 5 có 2, lô 6 có 1, tính trận thử 153556 vào lô 7, lô 8–13 mỗi lô 6. Loại 154443 vì gzip đứt. Không lấy lô 14.
296 lượt trừ túi, ghép 289 đòn nổ, 618 cặp đòn × máy. 7 lượt thiếu bằng chứng nổ nằm riêng. Mốc bấm là phím thật, 11 ĐK kích lại lấy Space cuối. Một đòn chỉ chấm p một lần.
JSON gồm `tran`, `don`, `mau`, `bo_qua`. Ghép theo `ma`. Giữ cả đòn không có máy gần. Tách kiểm theo trận. Chỉ dùng thông tin có trước mốc quyết định để dự đoán.
## C. Điểm cũ so với nhốt hoặc bào khiên
277 đòn có nhãn theo cham/bang_diem.py, 12 chưa rõ. Trong bảng ghi số ích / số rõ. P là điểm gốc. 107/289 điểm >1, chặn về [0,1] riêng khi tính Brier.
|Món|<0,3|0,3–<0,5|0,5–<0,7|0,7–<0,9|≥0,9|Brier|
|---|---:|---:|---:|---:|---:|---:|
|Đinh|0/3|—|—|14/18|81/88|0,092|
|Phi tiêu|—|—|12/21|16/27|9/10|0,241|
|ĐK|11/29|—|5/19|5/9|34/53|0,351|
|Chung|11/32|—|17/40|35/54|124/151|0,226|
P ≥0,8 đạt 142/182 (78%), riêng ĐK 36/58. P <0,3 đạt 34%, vượt mức mong muốn ≤15%. Nếu lấy p kích đầu, Brier chung 0,246.
- ĐK bỏ sót cả 11 cú ích p = 0. Ví dụ 060434 giây 45,79 không nhắm ai nhưng bào khiên.
- P ≥0,9 hụt 27 lần, riêng ĐK 19. 060434 giây 32,88 p = 1,24 nhưng hai máy chỉ chồng 115 và 147 px² lúc kích.
- Máy chạy ra trước tia. 060434 giây 114,95 Phi tiêu p = 1,01, hai máy từ 480 xuống 188 và 93 px² lúc nổ. Bom nổ sau 238 ms, sớm hơn dự báo 300 ms.
<!-- DU -->
