# HLM36 · Soi 3B vòng 2 · edcf153 → ec89586 · 17d → 18
- **1. Kiểm sửa** trong nao_pro/ · kiem_pro.py:1141–1552 đạt 32/32. nao_pro.py:198,851–895 giữ rút khi đảo chỉ dư 16 ms, đổi khi 250 ms hoặc bị chặn. Hạt 1002 bí 1→0. cua_pro.py:85–120,150–178 và nao_pro.py:1234–1247 duyệt riêng từng ô. Phát lại 171132 84,968, bóng #168 ô 26 xoá chờ ô 25, còn 0. Đạt #1, #3.
- **2** lap_don.py:194–211, mon_danh.py:300–310. #4 còn 125/245 ms kích, 800 ms giữ. #5 ghi nhãn không lưu nhầm sổ Kim, lần cứu thứ 3 qua P 0,653. Theo bên sửa, tắt cụm khác 0/43.221 nhịp với nền cùng vá, khác 2.445 với gốc trước lệnh cấm.
- **3** tinh_trung.py:235–318, mon_danh.py:201–310. Hai ca 97→99 đổi +25/−9.000 thành −185/+25 ms. Thiếu tâm không nhận hụt. 132741 32,37 N04 bào→không rõ do tranh nguồn. Lô 18 nhận tâm 19/19, 5 đòn trúng 8 lượt máy, 1 tranh nguồn.
- **4** mon_danh.py:336–339,562–589,978–998, lap_don.py:287 chặn cả chủ chưa rõ, kiểm lại ID và quả chen trước xếp phím. Không thấy lọt. Bên sửa phát lại 6 trận, ném bom địch 8→0. Không thấy đổi đòn ngoài ý. dieu_phong.py:88–95 ngoài đề, đọc lại khi None tối đa 4×60 ms.

| cham/bang_diem.py:553–673 | 17d | 18 |
|---|---|---|
| Dính / bí / thắng / máy chết / nhốt do mình / bào do mình |0/2/0/5/22/9|0/0/0/4/15/7|
| Gốc nối · cuối ≤350 ms · mọi quả nối ≤350 ms · vòng hai quả |49/231 · 30/56 · 30/75 · 19|50/236 · 16/47 · 16/57 · 11|
| Dùng/trúng/gặp khiên/hụt · Đinh · tiêu · điều khiển |9/8/0/1 · 4/0/1/3 · 9/2/5/2|9/3/0/6 · 1/0/1/0 · 9/2/0/7|
### 2. Đinh · giây Space, P tổng %, máy đại diện, ô máy lúc Space→nổ, px² tia sống lúc nổ/đỉnh 400 ms. + trúng, − hụt. Cũ rồi mới.
- **170501** · 21,07 83 N02 108→108 0/421+ · 30,53 97 N02 169→169 0/480+ · 44,43 95 N03 191→191 447/480+. **182502** · 21,72 92 N02 8→7 480/480− bất tử cùng mẫu · 38,77 100 N03 114→114 480/480+ · 60,17 92 N04 6→6 0/480− nhốt +26 ms, đủ 316 lúc +70 ms, tranh nguồn.
- **170815** · 11,72 99 N01 26→41 477/477+ · 26,68 100 N02 159→144 284/480+ · 36,08 99 N03 27→27 0/480+. **182816** · 27,94 92 N01 131→130 0/108− rẽ xuống · 31,47 92 N03 37→37 0/480+ · 38,98 100 N01 132→117 0/414+.
- **171132** · 23,03 92 N01 191→191 0/480+ · 36,33 79 N02 48→48 0/480+ · 66,97 92 N01 137→137 0/480− bất tử +149 ms. **183131** · 17,94 92 N01 125→125 0/0− tia từ 185 dừng ở 140 · 28,07 0 N03 108→109 0/0− lúc đặt đoán 124 · 35,19 98 N04 160→160 0/464− bất tử +30 ms, N03 157→156 0/480 bất tử +234 ms.
- **5** mon_danh.py:346,376,908–916 | NẶNG về đo. Brier theo ích cùng 18 cú, đặt 0,33321→0,33324 (chỉ 170815 26,68 đổi 0,960→0,953), Space 0,29303 cả hai. Không cú nào đổi đạt/trượt. Lô 18 đặt 9/9, Space 8/9 P trung bình 0,842. Tách mốc, 183131 28,07 đặt 0,85 rồi P về 0.
- **6** tinh_trung.py:82–95,112–130 | VỪA. P quá cao ở lô 18, chưa quy được cho mạng. Trễ p95 40–42→63–67 ms nhưng trung vị Space→nổ 87→75 ms, đặt→nổ 173→191. Tắt giữ rút không đổi ô/giờ, chỉ tái hiện 4/9 lệnh đặt. Soát tầm thật, đổi làn, cờ miễn trước chỉnh P.
- **3. Bóng điều khiển** · giây kích, P đặt→kích %, ◆ theo kip_cum. 182502 · 13,72 83→0− · 44,60◆ 32→0− · 48,67◆ 51→25+ | 182816 · 35,68 9→5− · 42,37◆ 65→57+ · 48,40◆ 71→42− | 183131 · 31,74◆ 92→15− · 43,83 3→92− · 66,41◆ 47→40−.
- **7** lap_don.py:60–63,105–134,194–211 | NẶNG. 6◆ trúng 2, 5 chỉ ghép 1 bom sẵn (4 của máy, như 72→162). Cách cũ cũng chịu đặt 2/6, phần thêm trúng 1/4. Hai cú chờ P 468/450 ms đều hụt. Hai cú trúng kích sau 179/159 ms. Giữ kip_cum, bỏ chờ P từ nhịp đầu, so lợi ích thêm với kíp lẻ trước đặt. Vẫn duyệt sống khi kích.
- **8 · 4. Nối** cua_pro.py:90–115, nao_pro.py:50–61,853–867 | GỢI Ý. Phát lại từng cửa, đồng hồ 25 µs/lần đọc. Lệnh w≤350 ms đủ cửa 6/10/4, chỉ duyệt một ô 7/10/4. Bỏ giữ rút, ép RTT ≤40 ms hoặc bỏ ngừng nối nhẹ đều giữ nguyên 20 mốc. Không nhịp nào cộng tre_cu.
  - Thật có 2 lần o_ke_het_loi cắt quả hai, 182502 117,53 ô 139 và 183131 156,47 ô 100. Dựng riêng qua cửa đơn với w≈268/326 ms. Phát lại cả trận chỉ lấy lại ô 139. Giữ cửa. vong_noi.py:93–95,170,277 huỷ du_lieu_cu 1→30, 29/30 trước quả đầu, 182816 138,89 sau quả đầu. Quả cuối sát giảm 14 gồm quả hai 19→9, quả đầu 11→7. Trên vòng nối thật, số cuối dự báo sát đã giảm 32→19.
- **9 · 5. Trận** nao_pro.py:693–757 | VỪA. 15/15 nhốt nguồn mình thoát sau 33–1.001 ms, gần nhất ≥108 px. 183131 128,20 N04 cách 113 px vẫn nối. 147,51 nhắm N03 từ 294 chỉ tới 124 px. Bốn gục nguồn khác hoặc chưa rõ. Soát chờ, farm, nhặt lặp. Đứng lâu nhất theo trận (±2 px) 1,79 s ô 176 từ 9,51 · 3,07 s ô 181 từ 14,13 · 3,40 s ô 181 từ 2,25.
- **10** mon_danh.py:519–526,972–998 | VỪA. Giây 70 cả ba hết Đinh và kíp, mỗi trận còn 3 tiêu. Sau đó 16 nhóm P thấp, 12 gặp miễn, chỉ ném 183131 178,43 bom mình ô 127 gặp khiên. Tạo đường ném từ bom mình.

| 6–7. Dòng bước 3 · cham/do_buoc3.py c31c151 | 17d | 18 | Trạng thái và cách đo lại (số dòng ở cột đầu) |
|---|---|---|---|
|11 · 1 Chỉ bấm khi P đạt · 62–72,105–110 NẶNG|17/22|10/19|MỘT PHẦN. Space sau lúc tiêu món. Dùng pro_dinh_dat, P đặt kíp và P ném. Kíp P đặt ≥0,7 có 9→3 cú, lô 18 trúng 0/3. Đếm cả tiêu không nổ theo chủ lúc bấm.|
|12 · 2 Quán tính · 41–46,73–78 NẶNG|140 ms/11|120 ms/12|MỘT PHẦN. Máy 200 ms, thiết kế tạm 150. Bỏ mẫu đứng và không đổi hướng, lẫn dừng vì dính. 183131 từ lệnh có 5 mẫu, từ tâm Đinh/hộp hiện/tiêu +20 ms còn 3 (60/60/140 ms). Đo tới lần đổi vận tốc né thật.|
|13 · 3 Hướng · 79–81 NẶNG|2/4|0/1|MỘT PHẦN. Ghép giờ đầu nhóm với giờ kích, chấp nhận ghé ô trong 450 ms. Dùng nhánh lúc đặt hoặc ném, đúng ID và cuối quán tính. Ước 13/22→12/19, riêng 183131 3/7, 31,74 đúng ô 163.|
|14 · 4 Xa gần · 73–76,114 VỪA|5/11 gần, 5/10 xa|4/12, 1/3|MỘT PHẦN. Chỉ nham đầu, mất 1→4 cú. Đo cả mình→bom và bom→từng máy, ghép trúng đúng ID.|
|15 · 5 Núp · 84–91,115 NẶNG|4/7|1/1|CHƯA. 182816 31,47 N01 yên 1,945 s, trúng N03/N02. Đúng máy 3/7→0/1. 183131 đếm 158 dịp, lọc liên tục tự do còn 156, chỉ 39 còn Đinh hoặc kíp. Đếm dịp đủ món, đường và P.|
|16 · 6 Kéo · 70,116 NẶNG|15/22|12/19|CHƯA. Nổ ≥2 tâm, trúng 8/15→2/12. 183131 có 1/2/2/2/2/3/3 tâm, 0 lần mở kéo. Ghép mã kế hoạch từ pro_keo_mo qua ID bom mình tới cum_tam, tách bom sẵn và địch. keo_kich đang tắt.|
|17 · 7 Kích nhanh · 72,117 VỪA|170 ms|200 ms|MỘT PHẦN. Đúng đặt→kích (hai cú chờ 681/642 ms), thiếu hộp hiện→nổ, trung vị 267→308 ms, 182502 44,60 tới 766 ms. Tách chờ cửa và chờ P.|
|18 · 8 Đan xen · 92–95,118–119 NẶNG|19/19|15/16|MỘT PHẦN. Có bom xen chưa đo được khó đoán. Lọc nguồn mình trước nên chỉ còn 4/11→1/8 lượt máy dính do món. Ghép don trước, tách nhốt/bào từng món và bom thường, loại farm khi đo đòn xen.|
## GẠT RA NGOÀI
- Phát lại giữ nguyên bàn. Lệnh dự báo không bảo đảm nối thật. Ba trận mỗi bên khác giờ chưa tách được dao động.
- Không xác định được nguyên nhân bật bất tử cùng tia. Không kiểm được bom chen sau mẫu chốt ném. Không thử điều phòng thật theo luật chỉ đọc.
## KẾT LUẬN · B · Giữ ec89586, phải sửa thêm
Ưu tiên sửa chọn kíp và bỏ giữ P (7/9 hụt), sửa thước theo mốc và ID, rồi hiệu chỉnh Đinh trên lô đảo thứ tự. Giữ duyệt hai ô, giữ lối rút và cấm tiêu vào bom địch. Bước 3 còn 6 dòng một phần, 2 dòng chưa làm.
<!-- DU -->

## Phán quyết Claude chính (21/12 ~19:15)
1–4. Đã hết thật (Codex kiểm lại, bàn tay 32/32): NHẬN, không việc.
5. ĐÚNG: Brier cùng 18 cú gần như không đổi (0,33321 → 0,33324), nên Đinh 8/9 → 3/9 KHÔNG do công thức mới. Số này lấy theo Codex, chưa tự dựng lại. Việc tách mốc đặt / Space gộp vào sửa script đo.
6. ĐÚNG, để sau: P Đinh quá cao ở lô 18, chủ yếu máy bật bất tử sát lúc nổ. Cần thêm mẫu, không chỉnh ngưỡng theo 9 cú.
7. ĐÚNG, giao sửa ngay. Khớp lời người dùng ~19:00 (CHOT.md): đặt → lách nửa ô → nổ NGAY; cụm chỉ tính bom mình. `cum_tai` không lọc chủ bom, `giu` chờ tới 0,45 s.
8. NHẬN: giữ duyệt hai ô (cắt 2 cú cả lô, là giá của an toàn). Nối sát tụt không do cửa mới; một phần do `du_lieu_cu` (1 → 30 lần, mạng trễ). Xem lại ở bước 2.
9, 10. ĐÚNG, để sau: giữ đích chạm (vòng 1 #6) và đường ném từ bom mình (cần kéo 2–3 quả).
11–18. ĐÚNG về script đo `cham/do_buoc3.py`: Claude chính sửa khi quay lại bước 3; tới lúc đó dòng 2–8 chỉ là số thô, không dùng để kết luận.
Gạt ra ngoài: giữ ngoài cả 3 dòng (dao động giữa các lô chỉ hết khi có thêm trận).
