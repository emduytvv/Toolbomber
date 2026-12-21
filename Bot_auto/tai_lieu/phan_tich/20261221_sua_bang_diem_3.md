# HLM36 · Sửa thước chấm món · 21/12/2026
Cả **12 cú** mục 3 chuyển từ ích sang gặp khiên, gồm 9 Bóng điều khiển và 3 Phi tiêu (14 lượt máy). Lô 14–16 giảm **78 → 51** cú ích. Không lô nào đổi kết luận.

## Luật và phép đo
`San.doc/cum_no` giữ từng đợt tia và cả tâm thiếu ID. `kich` tách chấm món khỏi `gan_nguon` BN. Chỉ nhận cờ mới trong [0, 400] ms, thân x2,y2 chồng ≥316 px² trên tia sống đúng cụm. Cùng mẫu ghi `cung_mau`. Cụm khác cũng đủ thì chưa rõ.
`doc_tho` lưu các khoảng được che. `gap_khien` cần khiên hoặc bất tử có trước và còn ở mẫu nổ. Riêng nhãn này xét cả vị trí được che từ −350 ms trên các ô thực cháy, vì 133726 giây 118,42 đã ra khỏi tia khi nổ. Không tính ích hay phí.
Lô 11–16 có 280 lượt bật mới, bỏ gia hạn. Lấy giờ bật trừ giờ tâm gần nhất đủ 316 px² ngay lúc bật trên tia sống. Có 37 lượt. Các khoảng 0 / (0,50] / (50,100] / (100,200] / (200,400] / >400 ms lần lượt có 2 / 1 / 8 / 14 / 7 / 5.
Để dò phía âm, xét thêm tâm kế trong 350 ms khi máy vẫn được che và chồng đủ ngay mẫu tâm. Trong 92 lượt, chỉ 5 sớm ≤50 ms (14,82 / 20,24 / 32,31 / 35,23 / 39,96 ms). Có 51 sớm 200–300 ms. Không thấy cụm rõ ở một nhịp sớm. Giữ mốc 0. Chưa biết thứ tự trên máy chủ trong cùng mẫu.
`tach_doi_do` loại giảm không ghép được nút bấm khi món khác tăng cùng mẫu. Có 4 lần đổi Kim/Kính ở lô 12, 13, 16. Khiên tự động không cần bấm (091251 giây 11,908 vẫn trừ thật). `mon_tran/dong_mon` tách số nổ và nổ do tiêu. 021408 lô 10 ném 2, có nổ 1, do tiêu 0 vì #145 đã 2,899 s.

## Chấm trước → sau, cộng hai bên
Mỗi ô ghi dùng / có nổ / ích / gặp khiên / chưa rõ. Riêng Phi tiêu chèn số nổ do tiêu ngay sau có nổ. Dấu – là chưa tách ở bản cũ. Số nổ cũ của tiêu đã lọc tuổi <2,85 s.
|Lô|Đinh|Phi tiêu|Bóng điều khiển|Kết luận cả hai lần|
|---|---|---|---|---|
|11|18/16/13/–/4 → 18/16/13/1/2|4/4/–/1/–/0 → 4/4/4/0/1/0|18/18/6/–/1 → 18/18/6/5/0|GIỮ|
|12|18/18/16/–/0 → 18/18/16/1/0|10/10/–/7/–/0 → 10/10/10/2/5/0|18/18/7/–/0 → 18/18/1/7/0|CHƯA KẾT LUẬN|
|13|18/18/16/–/0 → 18/18/15/1/0|5/5/–/3/–/0 → 5/5/5/0/3/0|18/18/6/–/4 → 18/18/3/8/0|CHƯA KẾT LUẬN|
|14|18/18/13/–/2 → 18/18/14/0/0|9/9/–/5/–/1 → 9/9/9/4/3/0|18/17/9/–/2 → 18/17/3/8/2|GIỮ|
|15|18/18/11/–/2 → 18/18/11/0/1|9/9/–/6/–/0 → 9/9/9/1/5/0|18/17/11/–/1 → 18/17/3/11/1|CHƯA KẾT LUẬN|
|16 tay|15/14/10/–/1 → 15/14/10/0/1|6/6/–/4/–/0 → 6/6/6/2/2/0|14/14/9/–/0 → 14/14/3/6/0|CHƯA KẾT LUẬN|

Lô 14 / 15 / 16 lần lượt 27→21 / 28→15 / 23→15. So với ước tính chỉ loại bào sớm, 120613 giây 28,66 thêm một Đinh (480 px², tâm 193 chỉ 291,2). 135051 giây 76,46 bớt một Bóng điều khiển (N03 bật khiên lúc còn bất tử, N02 đã có khiên).
Sáu trận mới lô 15–16 có ích Đinh 12/18, tiêu 3/7, điều khiển 4/17. Có 9 cú cùng mẫu. So JSON 35/35 trận, dính, hết đường, nhốt do bom mình/phút, gốc nối, quả cuối, máy chết và thắng y nguyên. Dòng tranh đòn GH 41→2 vì chỉ tính nguồn đủ đồng thời.

## Hồi quy và lệnh từ Bot_auto
`PY=~/SacNuocAutoClick/.venv/bin/python` rồi `do_dac/nang.sh "$PY" -I -B cham/kiem_bang_diem.py`. Cũ 150/150. Cả 30 ca mới sai trên mã cũ. Sau sửa 180/180.
- 060434 #199 và 161802 #109 có khiên trước nổ. Hai ca đổi từ ích sang gặp khiên. 232748 #54/#55 không phủ cờ 25,000 và #101 ngoài cửa ở 48,884. Hai ca vẫn không nhận đòn, bỏ cảnh báo tranh.
- Ca cộng đủ số dùng thêm gặp khiên ở cả 8 trận. Công thức cũ thiếu ở 060434, 232433, 232748, 153556, 161802, 161135. Không đổi kết quả ở 060749, 091251.
- Chạy từng N từ 11 đến 16 bằng `do_dac/nang.sh "$PY" -I -B cham/bang_diem.py --lo do_dac/ban_ghi/lo_lo${N}.json --json "$T/${ban}$N.json"`. Dùng `T=$(mktemp -d /private/tmp/diem3.XXXXXXXX)`, tiền tố `ban=cu` rồi `ban=moi`.
- Lô 16 bị từ chối vì con thứ sáu mã 7. Chọn đúng 5 trận sạch mã 0 bằng cách thay `--lo …` bằng `--cu 134422 135051 --moi 134115 134737 135408`. Chỉ so số.
- SHA-256 `bang_diem.py` đổi từ `48f6eeaaf0ac1ac0b05f531043451cea79eb63a1e643ad823c9d0a02f125a39a` sang `cd51b9ffef6f3c80a00c751477310fa0cb1a3e81160c8d0b4d3eb732d3b86d8b`. Bốn dấu còn lại không đổi.
<!-- DU -->
