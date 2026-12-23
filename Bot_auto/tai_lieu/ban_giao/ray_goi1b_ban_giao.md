# Bàn giao GÓI 1b "đi theo ray" · 23/12/2026 ~15:45 · agent Opus high

Đề: `tai_lieu/de_bai/agent_ray_goi1b.md` + 3 tin bổ sung của Claude chính (soi vòng 2 #45, #46; bảng luật va vật; ghim thước). Code ở cây `di-ray`, CHƯA commit, CHƯA nối vào não, CHƯA Codex soi.

## Kết quả một câu
Giờ tính và chuyện nhả phím đã xong; dính vì lỗi của ray giảm nhưng **`--biet` chưa bằng 0** (2 ca / 15 lượt). Đổi lại **bot đổi hướng nhiều hơn hẳn (6,4 → 10,4 lần / giây)** vì đợi mà không được nhả phím thì phải chạy qua chạy lại. Chỗ này cần người dùng / Claude chính quyết (mục "Cần quyết").

## Bảng số TRƯỚC / SAU
5 hạt × 3 trận, số đếm là trung bình mỗi hạt (3 trận, 370 s). **Cả hai cột chạy trên mô phỏng ĐÃ SỬA theo luật va vật mới**, nên cột TRƯỚC khác bàn giao gói 1. Thước: `do_ray_nhap.py` bản ghim **46abea9** ("ray-nhap-20261223-sua1") cho cả hai cột.

| | TRƯỚC (gói 1) | SAU (gói 1b) | SAU `--biet` |
|---|---|---|---|
| giờ tính p50 / p99 (ms) | 0,27 / **12,3** | 0,18 / **1,91** | 0,20 / 1,95 |
| giờ tính p99,9 / lớn nhất (ms) | 28,5 / 89,6 | 4,0 / **11,9** | 3,9 / 10,9 |
| nhịp > 5 ms | 3.565 / 161.875 | 80 / 161.875 | 71 / 161.875 |
| giây nhả hết phím | **65,2** | **0,4** | 0,6 |
| ở liền một ô > 0,3 s (giây · lượt) | 61,9 · 101 | **34,5 · 70** | 35,5 · 69 |
| **đổi hướng / giây** | **6,4** | **10,4** | 10,4 |
| **đoạn thẳng mức giữa (px)** | **30,6** | **18,8** | 19,0 |
| % đoạn ≥ 1 ô | 35,4 | 21,7 | 22,0 |
| % quãng sát đường: chung · dọc · ngang | 76,3 · 81,3 · 69,7 | 74,5 · 80,3 · 65,8 | 72,9 · 77,5 · 66,2 |
| **quay đầu A → B → A** (cặp) | **280** | **1.521** | 1.512 |
| – trong đó lúc đang đợi / đang đi | 186 / 94 | 1.288 / 233 | 1.295 / 217 |
| cắt một ô (lần) | 113 | 108 | 113 |
| đi thẳng giữa ô: kẹp hai bên / đường cụt | 26 / 92 | 30 / 60 | 29 / 65 |
| lên đường từ ngoài (lần · px) | 79 · 1.804 | 104 · **5.625** | 102 · 5.747 |
| rời "không lý do" theo thước (/ phút, còn báo oan) | 24,2 | 28,9 | 29,7 |
| không có tuyến tới đích / bí (nhịp trên 32.375) | 61 / 57 | 67 / 65 | 55 / 53 |
| nhích bám vạch / nhích để sống (lần) | 244 / – | 232 / 105 | 230 / 110 |
| ca chồng ≥ 316 px², cộng 15 lượt | 16 | 12 | 2 (trước: 2) |

Bot thật lô 27 cùng khoảng giờ: 18,3 lần đổi hướng / giây, đoạn giữa 8,6 px, ở liền một ô 59,8 s.

### Giây đợi (thay con số 72 / 371 s)
| Loại | TRƯỚC | SAU |
|---|---|---|
| chờ khe tia ≤ 0,3 s (hợp lệ) | 29,7 | 13,4 |
| trú cạnh ô cháy tới khi tan | 17,5 | 8,7 |
| bị tia vây, không giao điểm nào cách 60–130 px chạy tới được ngay | 8,6 | 14,2 |
| **đứng / lắc còn lại > 0,3 s, không lý do** | **18,1** | **9,7** |
| nhích quanh đích, chưa có việc mới | 1,8 | 27,0 |
| (trong các loại trên) lắc tại chỗ vì không có quãng ≥ 12 px | 0 | 13,0 |

Đợi vì đích đang cháy / không tới được: 3,8 → 7,3 s. Đợi thật trên đường: 69,6 → 68,1 s, **gần như không giảm**. Chạy vòng thay cho đợi (ý ii) đã làm thử rồi bỏ: ở điểm phải đợi, chỉ 6 / 268 lần có vòng về kịp. Giá đợi 2,5 thay cho 1,5 (ý i) cũng không giảm được giây đợi. Hai phép thử này làm ở bản giữa chừng, hạt 1, không chạy lại trên bản cuối.

## Từng việc
1. **Giờ tính** (`ray.py`: `Mang.tim_dan`, `TheoRay._chay`, `_doi_dich`, `_tim_tu_cho`, `_doan_chay`). Tìm đường thành bộ sinh, mỗi nhịp mở tối đa NGAN = 4 lượt × 8 nút, dở thì nhịp sau tiếp; vật cản đổi / đợt tia mới / lịch xê > 20 ms thì bỏ kết quả dở. Mỗi nhịp vẫn kiểm sống tuyến đang chạy; tuyến chết thì tìm chỗ sạch ngay trong nhịp, không giữ. Đếm nút chứ không bấm giờ nên chạy lại ra y hệt. **p99 đạt; lớn nhất 11,9 ms KHÔNG đạt mức 5 ms** (80 nhịp, 0,05 %; đo lúc game đang mở, một phần là máy bận, chưa tách được).
2. **Bảng luật** (`ray.py`: `LUAT_CU`, `dat_luat`, `o_khung`). Gom xong, chạy lại ra đúng từng điểm vệt của gói 1 (3 trận hạt 1) rồi mới sửa tiếp. **Đã áp luật đo 23/12**: bảng giữ nguyên; miễn bom theo khung 40 × 40 (cả bom máy), bỏ "còn dính bom chỉ chạy thẳng". Bom lăn / bay: chưa tách được trong dữ liệu mô phỏng, coi như chặn. Mô phỏng: kéo cả khi lệch lên, trượt xuống từ 1 px, thời gian kéo = lệch / tốc. `KEO` giữ 27 ms.
   Ảnh hưởng của luật tới cắt / đi thẳng không tách riêng được khỏi các sửa khác: cắt 113 → 108, đường cụt 92 → 60, kẹp 26 → 30.
3. **Hai ca dính.** (a) 38,29: ca này lặp lại ở code cũ (336 px²), code mới hạt 5 không còn. Nguyên nhân là kiểm sống không xét trôi lúc rẽ; nay `kiem` bác tuyến khi trôi p95 (5,6 px) là dính. (b) 173,73: **lỗi của cách chạy thử**: ba mặt của hốc bị bịt bằng bom do chính bot thật thả; bỏ các quả nó thả sau đó thì 0 / 160 lượt dính, để nguyên thì vẫn dính (từ bốn chỗ xuất phát: 0, 4, 0, 14 trên 40; code cũ 1, 5, 0, 33).
4. **Đợi** (`lai_ray.py`: `_nhich_doi`, `_lac_tai_cho`; `ray.py`: `lui`, `yen_quanh`). Biết phải đợi là lui ngay nửa quãng dư rồi chạy tới, ≥ 12 px. Chỉ nhả khi cả hai phía đều vào tia. Tới đích: chạy quá 20 px rồi quay lại; ≥ 0,3 s không có việc mới chạy vòng.
5. **Sửa lệch**: tách hai loại theo tin bổ sung. Để sống: `Mang.sua_song`, lệch > 1,5 px về hàng sắp cháy hoặc sai bên cột, sửa ngay, không giới hạn; bỏ qua khi cả hai hàng / cột cùng cháy.
   Đổi hướng do nhích: không đo riêng; mỗi lần nhích thêm khoảng 2 lần đổi hướng → ước 670 trên ~3.850 lần mỗi hạt.
6. Bảng ở trên. 7. **Video** `tai_lieu/di_ray/goi1b_20giay.mp4` + `.png` (đã mở PNG xem): 20 giây 100307, đổi hướng 379 → 189, trên đường 49 → 77 %, không ca dính.

### Khúc cắt (gói 1 còn nợ)
541 lần cắt / 5 hạt. **Thân đè ô chéo bị chặn: 0 lần**, nhưng mô phỏng không cho khung lấn nên con số này không chứng minh gì cho game thật. Ngoài đường thật, tính từ lúc cách vạch > 3,5 px: ca 1, 3 giữa 22–23 px; **ca 2, 4 giữa 45–47 px**, p90 56–58, dài nhất 89 (theo hình là 48,5).

## Ca dính còn lại
Thường, 12 ca:
- 7 ca Đinh / kích của bot thật, lịch không báo trước: 36,96 · 48,49 (×2) · 68,30 (×2) · 72,42 · 52,97.
- 121,59 (hạt 3): bot thật thả hai quả ngay chỗ bot ray đang đợi.
- 100621 hạt 1, giây 55,14 / 55,71 / 55,89: một lần kẹt, lịch bị kéo sớm từ 1,33 còn 0,25 s lúc đang ở trong hốc.
- 83,03: bom máy hiện ngay trước mặt, game trượt thân sang cột đang cháy.

`--biet`, 2 ca, đều hạt 4 trận 095952: 121,57 (hai quả của bot thật như trên) và 49,09 (Đinh của bot thật kích nổ dây chuyền, báo trước 0,06 s).
Nhãn này lấy từ script so lịch + bom mới quanh thân, chưa ai soi lại.

## Ca tay: 24 ĐẠT, 3 SAI (`catay_moi.txt`)
18 ca cũ: **15 đạt, 3 sai**, không sửa kỳ vọng.
- **4.4 (hai chiều)**: ca đặt thân đang đè sẵn quả bom bịt đường; theo luật mới quả đó được miễn nên rẽ thẳng, không cần cắt. Thêm 4.4b (bom không bị đè): đạt.
- **2**: 6 / 40 hạt lệch luật (cho phép 2). Chồng tia vẫn dưới ngưỡng (211). Lệch xảy ra lúc chạy vòng SAU khi đã thoát; chỉ chấm tới lúc thoát (2b) thì 2 / 40, đạt.

Ca mới: 11, 11b, 12, 2b, 4.4b (×2), 13, 14, 15. Ca 11 và 12 code cũ cũng đạt nên không bắt được hồi quy; 11b thì code cũ sai, code mới đạt. Mỗi ca giả 5 "bom hiện trước mặt" nay quay đầu 5–10 lần (trước 0–4), cùng lý do nhích đợi.

## Cần quyết
1. **Không nhả phím ↔ ít đổi hướng.** Luật giữ ≥ 1 phím làm cặp quay đầu tăng 5 lần, 85 % là lúc đợi. Người dùng cũng không muốn lắc một chỗ. Các lối: (A) giữ như nay; (B) đợi dưới ~0,1 s hoặc bị vây sát tia thì cho nhả phím; (C) chọn đích tránh chỗ đang bị tia vây, việc của não ở gói sau. Đề xuất hỏi kèm video.
2. Vòng 2 × 2 sau 0,3 s: cỡ vòng vẫn tạm, chờ gói nối.

## Khác thiết kế / điều cần biết
- Đợi rất ngắn (≤ 12 ms) coi như không đợi. Đợi ngắn hơn ~0,09 s được làm tròn lên cho đủ một lượt nhích, nên có thể tới muộn hơn vài chục ms.
- Mô phỏng dừng khi đồng hồ trận đứng (hết trận): bỏ ~1,2 s cuối của 100621, áp cho cả hai cột.
- Lúc đầu gói có một lần sửa máy móc bằng `sed` (tách biến ở 3 dòng `ray.py`); còn lại dùng Edit / Write.
- Mọi thông số (TROI_DAO 15, TROI_LAC 20, QUANH 20, NGAN 4 / 10...) chỉnh qua khoảng 16 vòng trên ĐÚNG ba trận này: **chưa chứng minh cho trận khác.** Số ca dính nhảy 0–4 mỗi hạt giữa các bản, nên 16 → 12 chưa chắc là khác biệt thật.

## Còn nợ
- Lớn nhất ≤ 5 ms; đổi hướng khi đợi; kịp nối, sớm / muộn so với `San` (B3) chưa đo.
- "Lên đường từ ngoài" tăng 3 lần px: do trôi quá tay lúc đảo phím nhiều, chưa sửa.
- Mô phỏng vẫn dùng bom của bot thật; muốn `--biet` có nghĩa thì phải để bot ray tự thả bom.
- `ray.py` dài hơn trước và vẫn nhiều dòng dài; cần Codex soi trước khi nối.

## File
Sửa (cây `di-ray`): `nao_pro/ray.py`, `nao_pro/lai_ray.py`, `do_dac/thu_nua_o/di_ray/{mo_phong,do_goi1,kiem_ray}.py`.
Tạm: `/private/tmp/claude-501/s/072625228524/scratchpad/ray_goi1b/`: `can.sh NHÃN` (10 lượt × 3 trận), `b16/` (kết quả SAU), `cu_moi/` (TRƯỚC), `bang_cuoi.txt` (bảng đủ), `bommoi.py` (gán nguyên nhân ca dính), `go.py` (soi từng nhịp), `thuoc/` (thước ghim; đặt `THUOC=` khi chạy `do_goi1.py THƯ_MỤC 1,2,3,4,5 -|_biet gon`).
