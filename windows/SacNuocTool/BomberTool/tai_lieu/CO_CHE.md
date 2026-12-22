# Cơ chế game (bóng, tia nước, đi lại): số ĐO

Game 2.9.6, tọa độ trên ảnh 800×632 (gồm thanh tiêu đề), bàn 15 cột × 13 hàng, ô 40 px (x 20–620, y 70–590).

## Bóng của mình · đo 16/12/2026 · lô tu7l · cửa sổ game 1200×900

- **Tính từ lúc BẤM đặt** (Space, 49) · bóng hiện trên ảnh ~0,4 s sau bấm (bị che thì thấy muộn hơn) →
  **nổ ~3,3 s sau bấm** → **tia còn tới bấm + 3,8 s** (p90 4,2 s).
  Tool cũ tính nổ ở bấm + 2,85 s, hết nguy ở bấm + 3,55 s nhưng 24/29 quả vẫn còn tia sau mốc đó.
  Trận 061236, BLUEE đặt ở (1,12) lúc 4,19 s, bước vào tia của mình lúc 7,9 s.
- **Tầm nước đầu trận** · BLUEE và HLM36 đều **2 ô mỗi phía**, đếm từ ô kề bóng, +1 ô mỗi bình Nước.
  HLM36 từng đo được 1 ô do chọn nhầm nhân vật, đã đổi lại. Bỏ giả định cũ 3 ô.

## Đo từ ảnh đã ghi 15/12/2026 (`train/cong_cu/do_co_che.py`, ~10.000 ảnh tập né ở Thuyền chiến 15 + Dark Hero, ~7 khung/s, sai số ~0,15 s)

| Cơ chế | Số đo | Ghi chú |
|---|---|---|
| Từ lúc thấy bóng tới lúc nổ | trung vị 2,75 s, 90% ≤ 3,01 s, 99% ≤ 3,11 s | `NO_SAU` 2,85 s tính từ lúc thấy bóng. Tính từ lúc bấm đặt thì xem số đo 16/12 ở trên |
| Tia nước còn trên ô sau khi nổ | trung vị 0,48 s, 90% ≤ 0,64 s | Cuối đời tia "vỡ" thành mảnh băng: chưa biết còn gây dame không, tool coi như còn |
| Tầm nước (máy Siêu khó) | 1–4 ô là chính; ~3,5% vụ ≥ 6 ô (có cả nổ dây chuyền) | Tầm tăng khi nhặt bình thuốc |
| Tốc độ đi | **ĐO LẠI 15/12/2026 chiều** (trận nhin2, 45 đoạn đi thẳng ≥ 1,5 ô, vị trí mũi tên mỗi 0,075 s): BLUEE (MxD) ~5 ô/s (4,4–5,3) = **0,2 s/ô**; HLM36 (xHyo) ~6,5 ô/s (5,9–8,6) = **0,15 s/ô**. Vị trí nhảy ~0,5 ô mỗi khung. | Số cũ "1,6 ô/s, 0,5 s/ô" là trung vị gồm cả lúc đứng yên: SAI. Tool dùng `BUOC` 0,2 + `PHAN_HOI` 0,1 (từ nhin3). Chưa đo bằng giữ phím có kiểm soát (cần chạy game) |
| Bóng sống | 1.559 vệt bóng, 0 vệt > 3,5 s, 96% kết thúc bằng nước tại ô | Kiểm `train/kiem_tra/kiem_thoi_gian.py` |

## Nhận biết trên ảnh (chi tiết code: `train/nhan_dien/nhin_ban.py`)

- **Bóng**: luôn nằm giữa ô. Lõi ô 32×32 có ≥ 150 điểm xanh (B > 200, G > 160, B − R > 80), R trung bình ≤ 114, điểm trắng ≤ 6%.
- **Tia nước**: R trung bình 118–126, nhiều vân trắng. Mảnh vỡ cuối đời tia R ≤ 130, nằm thành dãy.
- **Đồ rơi** (nhặt được), KHÔNG phải bóng: R trung bình 125–141, ít điểm xanh. Cần cho kỹ năng NHẶT ĐỒ.
  Người dùng (15/12): thùng vỡ rơi **3 món farm được: GIÀY (tốc độ), BOM (thêm bóng), NƯỚC (tầm nước)**; ngoài ra rơi
  **đồ BẤT LỢI** (không nên nhặt) hoặc món dùng được như **Kim**. Đoán hình (CHƯA kiểm): bóng xanh có mắt = bom,
  bình thuốc xanh = nước, xe đỏ = giày?, rùa xanh / nhím tím đầu lâu = bất lợi?, phi tiêu đỏ = Kim / Đinh?, quạt xanh = ?
  Kiểm: nhặt từng món rồi xem tầm / số bóng / tốc độ đổi thế nào (hoặc hỏi người dùng tên từng hình).
- **Tên máy** (Zom Kang, Go Ril, Kong Kong, Ghost, Dark Hero): chữ đỏ BÁN TRONG SUỐT, trên sàn gỗ R ~180, G ~120 →
  ngưỡng màu cố định không bắt được; so mẫu dính chi tiết đỏ cố định của map (cột buồm). Chưa giải được (xem dưới).

## Đo thêm 15/12/2026 tối (trận nhin3 18:34, phân tích BLUEE / HLM36)

- **Đứng lệch nửa ô CÓ dính dame**: BLUEE bị nhốt 2/3 lần khi đứng ở y ≈ k+0,0–0,15 (thân giữa 2 ô), tia chạm ô bên kia.
  Tool nhin4: ô "thân" = các ô mà p ± 0,3 phủ lên, đứng yên chỉ khi cả tập an toàn (còn phải đo nửa bề rộng hit-box).
- **Tầm nước máy Siêu khó tăng dần theo trận** (máy nhặt bình): đoạn tia dài nhất 5 ô tới 20 s, 8 (20–30 s), 9 (30–40 s),
  12 (40–50 s), **14 = cả hàng từ ~50 s**. Tool nhin4: tầm = max đo được cả trận (đoạn nước thẳng dài nhất − 1), sàn 4,
  ≥ 8 từ 30 s, 14 từ 50 s.
- **Khối Thuyền chiến 15**: gạch vàng 3D + thùng gỗ chữ X, đều có dải đáy tối; màu trung bình đáy ô `a[y+30:y+37, x+4:x+14]`:
  khối vàng R 120–158 G < 115 B < 50, thùng X R 90–110 B < 40, sàn R 164–190 G 120–145 B 42–58. Tia nước dừng ở khối, khối
  vỡ khi trúng tia (≥ 100 s gần hết). Vùng tàu giữa (cột 5–9, hàng 3–6) là sàn đi được (bóng đặt được ở (5,5)); cột buồm
  (7,4)(7,5) chưa rõ.
- **Bóng giả = mảnh tia đang tan**: số điểm xanh còn lại sau co 5×5 trong lõi 32×32 (`er5`): bóng thật 57–345, mảnh 0–17.
- Kim: 1 cây / trận Đấu trường (ITEMS.md).

## Cần đo TRONG GAME (chưa làm, cần người dùng cho phép chạy)

- Tốc độ đi chính xác: giữ 1 phím N giây, đo quãng đường; có / không giày.
- **Đứng lệch nửa ô** (người dùng 15/12): thò nửa chân vào ô bom nổ thì không dính dame; người giỏi hay đứng lệch
  1/2, 1/4 ô. Đo: lệch bao nhiêu thì an toàn, ngang và dọc, ô "của mình" tính theo tâm hay chân.
- Thùng đẩy được: đi vào thùng giữ bao lâu thì đẩy; thùng nào đẩy được. **Tool đo sẵn từ 16/12/2026** (`DAY_THUNG`, `train/nao/day_thung.py`: xuất phát bị kín thì đẩy thùng X; quyet_dinh.txt ghi `day_bat_dau` / `day_dich` / `day_xong` / `day_hut` / `day_thay`; đếm: `train/cong_cu/cham_diem.py --day`). Người dùng chốt thùng X đẩy được, khối vàng V thì không. Số đo (giây giữ phím tới khi dịch, tốc độ thùng, thùng thứ hai) điền ở đây sau lô thật đầu tiên.
- Độ trễ chụp → bấm phím → nhân vật nhúc nhích.
- Mảnh tia vỡ còn gây dame không.

## Luật trúng tia theo vị trí thân (đứng lệch ô)

15/12/2026 · Sặc Nước Online 2.9.6 · Thuyền chiến 15 · game 1200×900 thu về 800×600 (ảnh 800×632 gồm thanh tiêu đề).

**H1 sai nếu hiểu là cứ đứng vắt hai ô thì an toàn cả hai phía.** Có ca đứng sát ranh vẫn bị nhốt và có ca thoát.
Riêng **đúng 50/50** thì **chưa đủ dữ liệu**. **H2 đúng theo nghĩa có thể trúng khi đi vào tia đã hiện**.
Chưa chứng minh cứ chạm phần nước còn vẽ trên màn hình là trúng.

| Tình huống kiểm bằng chuỗi ảnh | Số ca | Trúng | Không thấy trúng | Không chắc |
|---|---:|---:|---:|---:|
| A. Đứng sát ranh trước khi tia tới từ một phía | 4 | 1 | 1 | 2 |
| B. Tia đã hiện ở ảnh trước, sau đó tọa độ thân vượt ranh vào dải tia | 6 | 4 | 1 | 1 |
| C. Đứng gần tâm ô, tia chỉ ở ô chung cạnh | 8 | 0 | 8 | 0 |

**Cách đếm.** Quét OpenCV trên 13.368 ảnh khớp đúng giây với `toi` dương, không có cờ đoán, trong 19.859 ảnh của 40 thư mục.
Bảng gồm **18 ca chọn kiểm tay** trong 12 thư mục trận tối kể từ 18:34 (5.515 ảnh khớp). Không suy tỉ lệ trúng toàn trận từ mẫu này.
Tìm dãy ô có nhiều điểm xanh và vân trắng, rồi xem ảnh trước, lúc tiếp xúc và sau đó cùng các dòng `quyet_dinh.txt` xen giữa.
Mỗi đợt tia trên một nick tính một lần. Bọt mới, khiên xanh kèm S mới, pet cứu (cầu vàng, vòng tim) hoặc rơi thú đều tính trúng.
Không suy từ `bb`, lệnh Kim hay sống sót đơn thuần. Loại ca đang được khiên che rõ, đang bị nhốt hoặc chỉ thấy mảnh tan.
Chữ S có sẵn không tính thêm lần trúng. Ví dụ H ở `0044.90.png` trận 214545 đã có S, bằng chứng trúng sau đó là bọt mới.
Tên ảnh dưới đây thuộc `train/du_lieu/ghi/20261215_<giờ>_<nick>_tap_boss/`. B = `bluee` (MxD), H = `hlm36` (xHyo).

**Đọc tọa độ.** Ô đếm từ 0. `toi_o` lấy tâm mũi tên đỏ cộng 78 px theo chiều dọc để ước lượng vị trí chân,
trừ gốc (20, 70) rồi chia 40 px/ô. Tâm ô là `k + 0,5`, ranh là `k`. Vì vậy phần lẻ 0,3–0,7 của cả hai trục
thuộc nhóm C nếu tia ở ô kề. Để xét 30–70% **quãng đường giữa hai tâm**, lấy khoảng cách tới ranh ≤ 0,2 ô.
Nhóm A giữ vị trí ít nhất 0,4 s trước tia, bỏ qua dao động mũi tên. Ví dụ đứng yên x = 13,05 mà y vẫn dao động 12,40–12,53.

### A. Đứng sát ranh

- **Trúng** · 201231 B đi lên từ hàng 7 rồi dừng, x = 3,55 và y = 7,03–7,15 từ 119,06 s.
  `0119.65.png` → `0119.84.png` tia cột 3 từ dưới tới (3,7), y = 7,05 → `0120.05.png` bọt.
  Góc H `0120.03.png` thấy MxD bắt đầu bị nhốt trước khi tia ngang hàng 7 phủ thêm. Đầu tia bị chân che một phần.
- **Không thấy trúng** · 183418 H từ x = 13,55 đi trái, dừng x = 13,05 từ `0032.06.png`. Tia dọc cột 12,
  cột 13 khô ở hàng 12, x giữ nguyên suốt `0034.14.png` → `0034.32.png` → `0034.70.png`. Sau đó đi tiếp.
- **Không chắc** · 183418 B đứng y = 5,97–6,10, tia hàng 5 ở `0070.97.png`. Hai nick chồng nhau.
  So B `0071.17.png`, `0071.32.png` với H `0071.00.png`, `0071.44.png` thấy bọt ở xHyo phía trên, MxD còn hiện bên dưới.
  Kim của B không giảm. Ca B thứ hai trong nhận xét “2/3” phía trên vừa chạy từ y = 4,25 lên 3,88 khi tia hàng 4 tới
  (`0088.74.png` → `0088.95.png`). **Không dùng con số 2/3 làm bằng chứng đứng yên**.
- **Không chắc** · 205602 B y ≈ 2,08, tia hàng 2 ở `0098.73.png`, vòng hồng ở `0098.94.png`. Không xác định được hiệu ứng bảo vệ.

Một ca dừng muộn, ngoài bảng, cho thấy vì sao cần xem cả đoạn trước. 214545 B còn đi ngang tới 111,78 s,
rồi giữ x = 4,30 và y = 4,90–5,03 trong lúc tia hàng 4 hiện (`0111.87.png` → `0112.11.png` → `0112.29.png`).
Không thấy trúng, nhưng chưa đứng yên đủ lâu trước tia để xếp vào A.

Đối chiếu ngoài bảng ở cỡ 800 gốc cũng cho hai kết quả khác nhau. 113341 B đi lên từ hàng 7, dừng y ≈ 6,90
(`0053.24.jpg`), tia hàng 7 rồi bọt (`0053.40.jpg` → `0053.56.jpg`). 150204 H đi lên từ hàng 9, dừng y ≈ 8,85,
tia hàng 8 đi qua mà không thấy trúng (`0061.40.jpg` → `0061.72.jpg`). Các ca này phù hợp với giả thuyết KR13
về ô xuất phát, nhưng chưa có cặp cùng vị trí, cùng phía tia và đảo hướng tiếp cận để tách ảnh hưởng của hướng đi.

### B. Đi vào tia đang hiện

| Trận, nick | Ảnh trước → tiếp xúc → kết quả | Tọa độ theo trục cắt tia |
|---|---|---|
| 214545 H | `0044.90.png` → `0045.12.png` → `0045.32.png` bọt | Cột 1, x 2,70 → 1,90 |
| 205602 H | `0026.52.png` → `0026.73.png` bọt → `0026.99.png`, `0027.44.png` pet cứu | Cột 1, x 2,50 → 1,80 |
| 205602 H | `0065.38.png` → `0065.59.png` → `0065.83.png` bọt | Hàng 10, y 11,15 → 10,55 |
| 214545 H | `0039.37.png` → `0039.59.png` → `0040.03.png` khiên xanh và S mới | Cột 1, x 0,55 → 1,12 → 1,85, có đổi hàng |
| 192654 H | `0094.35.png` → `0094.57.png` → `0094.99.png` không thấy trúng | Cột 3, x 2,55 → 3,12 rồi dừng, tia tan |
| 214545 B | `0043.50.png` → `0043.69.png` → `0043.83.png` vòng hồng, không chắc | Cột 2, x 3,70 → 2,88 |

**Ước lượng.** Hai lần đi trái vào cột 1 đã thấy dấu trúng khi điểm đo vào sâu 0,10 và 0,20 ô (4 và 8 px).
Nếu giả sử thân rộng đúng 1 ô và đối xứng quanh điểm đo thì tương ứng 60% và 70% bề rộng lọt vào cột.
Đây là mức chồng ở ảnh quan sát, **không phải ngưỡng**. Đi phải vào sâu 0,12 ô vẫn có ca không thấy trúng.
Ngay cả luật chỉ xét `int(p)` cũng bỏ sót nguy cơ khi tiến sát tia từ trên xuống.

Năm ca đi xuống **chưa thấy điểm đo qua ranh** được tách khỏi B. Mức y lớn nhất ghi được sát lúc trúng còn cách ranh
0,15–0,22 ô (6–9 px), tương đương chồng khoảng 28–35% nếu giả sử thân cao 1 ô. 205602 H hàng 9, y = 8,82
(`0038.35.png` → `0038.58.png` → `0038.81.png`), 205602 B hàng 7, y = 6,80 (`0109.19.png` → `0109.42.png`, S mới),
214805 H hàng 4, y = 3,85 (`0095.56.jpg` → `0095.98.png`, S mới) và hàng 5, y = 4,85 (`0107.58.jpg` → `0107.98.png`, bọt),
214805 B hàng 7, y = 6,83 (`0076.13.png` → `0076.36.png` → `0076.61.png`, bọt, có tia khác gần bên).
Các ca này có thể bị lệch mốc chân hoặc thiếu bước giữa hai ảnh. Khoảng cách ảnh trận tối thực đo trung vị 0,20 s
(10–90% từ 0,16 đến 0,23 s), đủ đi khoảng một ô. Hiệu ứng báo trúng có thể tới muộn.

### C. Đứng trong ô, tia ở ô kề

Không thấy trúng ở 8 ca, cả khi mũ lấn sang tia. 201231 B `0021.43.png`, `0036.85.png`, `0042.56.png` ·
205602 B `0041.41.png` · 205602 H `0012.72.png` · 214805 B `0020.88.png` · 214805 H `0009.48.jpg`, `0045.59.png`.
Ca cuối cho đối chứng cùng vụ nổ. H ở (2,6) sát tia vẫn đi tiếp, B ở (4,7) trong tia bật khiên tự động
(`0045.61.jpg` → `0045.79.jpg`). Huy hiệu S ở cạnh H là của B.

**Cho bot né.** Không coi ranh là chỗ trú. Giữ biên dự phòng `p ± 0,3` trên cả hai trục như hiện tại, xét 1 ô gần tâm,
2 ô sát cạnh, tối đa 4 ô ở góc. Kiểm cả đoạn sẽ trượt qua và tránh đi vào tia còn hiện. Biên này chưa phải kích thước va chạm đã đo.

**Đề xuất đo thật, chưa chạy.** Dùng một tia đơn, không vật cản, không thú, pet hay khiên. Quay ≥ 60 hình/s, lấy mốc chân
khi đứng giữa từng ô. Dừng ≥ 1 s tại ranh và cách ranh ±2, ±4, ±6, ±8, ±12 px trên ảnh quy về 800. Giữ vị trí,
đổi phía tia rồi đổi hướng đi tới, lặp cả ngang và dọc. Thử riêng bước vào sau khi tia hiện 0,1 / 0,2 / 0,3 s và lúc tan.
Lặp mỗi điều kiện ít nhất 5 lần, ghi khung cuối bình thường và khung đầu bị nhốt để khoanh khoảng chuyển từ né được sang trúng.
