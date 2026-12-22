# HLM36 · Nới luật nửa ô trước lô 22 · 69a8198 → b54e207
## 1. An toàn và tắt công tắc
1. duong_nc.py:473–480, nao_pro.py:1366–1390 | NẶNG | Chờ ngay ô 97. mot_cot chấp nhận dải lắc cũ. Phanh cắt căn ngang rồi dòng 1387 đổi LÊN thành XUỐNG. Không quét lại quãng này. Cửa nao/cua.py:76–79 chỉ nhìn 30 ms.
Dựng qua quyet như kiem_pro.py:1436–1454, không ép đích. Sân trống, máy (14,12), hết bom, tốc 10. Tia 112 từ −100 ms, 82 và 96 từ +20, 98 từ +1.090, mỗi đợt 500 ms. Nhịp +25,1 ms tại (307,255), đang xuống. Não chọn chờ ở 97 rồi đi 112 tới 133.
Bật cả ba giữ xuống thêm 25 ms rồi mới đổi lên. Cộng trôi 28,5 ms, y tới 272,86. Thân chồng 353,32 px² ở 112. Tắt riêng mot_cot hoặc tắt cả ba thì lên ngay, tối đa 136,35. Sửa bằng cách quét lại phím cuối tới hết nhịp và trôi, kể cả khi phanh đổi hướng.
2. nao_pro.py:229–232,1080 | VỪA | Hạt 1012. Bật riêng từng cờ đều 0 bí. ca_duong + vong_mem đổi quỹ đạo. Tắt cả ba từ +4,70 s vẫn bí 1 nhịp. Ném +5,395, giữ mặt sang phải, +5,445 ô 52 còn 46 ms tới tia. Đi xuống thoát, dính 0. Kiểm lại dư khi giữ mặt.
Tắt cả ba (thong_so_pro.json:59, nao_pro.py:1334–1348). Phát lại 012959, hạt 20261222, đồng hồ cố định. Hai bản trùng SHA-256 quyết định a4e275d66e667464… trên 7.746 nhịp, 114 Space, 7 vòng xong.
## 2. Biên 1 px
duong_nc.py:373–390. Đứng đúng +19,5 px là 247,5 px², xê vào 1 px là 262,5. +17 xê vào 1 là 300. Ca #1 đổi mot_e từ 1 lên 4 vẫn chồng 353,32. Lỗi nằm ở quãng dọc sau phanh.
Tại trôi p95, tốc thật 333,8 px/s, nhịp 12,5 / 20 / 22 / 25 ms cho đỉnh 244,83 / 309,92 / 327,28 / 353,32 px². Giữ tốc như não 319,68 vẫn đạt 333,67 ở nhịp 25 ms, không cần đổi tốc.
## GẠT RA NGOÀI
Chưa có trận thật của bản này. Ca #1 là lịch tia dựng, chưa đo được tần suất.
## KẾT LUẬN
(B) Phải sửa #1 trước lô 22.
<!-- DU -->

## Phán quyết Claude chính (22/12/2026 ~12:00) — phiên soi HẾT LƯỢT giữa chừng (câu 3, 4 chưa trả lời)
1. ĐÚNG, NẶNG. mot_cot nhận dải lắc cũ, phanh đổi LÊN thành XUỐNG ở nao_pro.py ~1387 mà không quét lại quãng sau phanh + trôi; ca dựng chồng 353,32 px² > 316 (tắt mot_cot: 136,35). Sửa trước lô 22.
2. ĐÚNG, VỪA. Khớp với bộ lọc 20261222_1140: diễn tập hạt 1012 hết đường 1 (tắt ba công tắc: sạch). Sửa trước lô 22.
Biên 1 px (mục 2): ĐÚNG — mot_e không phải gốc lỗi; gốc ở quãng dọc sau phanh (#1).
Bộ lọc 20261222_1140 còn: bàn tay 1 SAI "C sửa 1 · Máy áp sát lúc chờ 120 ms, bỏ góc ngay" (máy bận; chạy rảnh 281/281: kiểm lại), cảnh 060749 g62 pt1 (ca biết trước).
Gạt ra ngoài: Phán: giữ ngoài — chỉ lô thật trả lời — giá nếu sai: lô 22 bắt.
