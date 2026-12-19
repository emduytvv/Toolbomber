# Boss trong bộ nhớ: nhận bàn + diễn biến (đo 19/12/2026, game 3.0.1)

Nguồn: 1 trận **Chiến binh truyền thuyết (Super Fighter)** 05:38 (`san_boss/ban_ghi/20261219_053810_*`), 2 nick chơi não né, THẮNG.
Phân tích lại: `python san_boss/xem_boss.py ban_ghi/<giờ>_MxD.jsonl.gz`. Và 1 trận **Dark Hero** 05:46 (`20261219_054643_*`), hết giờ, HOÀ. **Mỗi con mới 1 trận**: chưa phải quy luật.

## Nhận bàn (có đủ ngay trong gói dựng trận, lúc đếm ngược còn 3 s)
| | Bàn thường (phòng Đại chiến, map để mặc định) | Super Fighter | Dark Hero |
|---|---|---|---|
| Người 0x7bb408 | đúng 2 nick mình | thêm 1 người: **mã `N18`** (+0x30), Tốc 8, id riêng (`p3683352`) | thêm 1 người: **mã `N07`**, Tốc 8 |
| Tên | – | `ten` = **None** (tên > 22 byte nằm ở heap, `doc_game` không đọc) → nhận bằng mã, đừng bằng tên | `ten` = "Dark Hero" |
| Nhãn map 0x7bb668 / mã map 0x7bb698 | **rỗng / rỗng** | `Võ sĩ huyền thoại 4` / `FighterOfLegend04` | `Dark Hero` / `DarkKnight01` |
| Chế độ 0x7bb3d8 | FFA | FFA (không phân biệt được) | FFA |
| Vùng 0x7bb308, 0x7be640, 0x7bfaa8, 0x7c14c0, 0x7c1520 | 0 | **0 suốt trận**: Super Fighter KHÔNG dùng vùng nào trong số này | 0 suốt trận |
→ **Boss là một NGƯỜI trong danh sách người**: vị trí x2, y2, nhốt +0xa1, bất tử +0xa6, khiên +0xa7, gục +0xa3 đọc như người thường. Không có thanh
máu; đếm số lần nhốt ở 0x7bb550 theo id. Bóng máy xyztt nhìn từ BLUEE có Tốc = 1 (số thật 5): đừng tin Tốc của đồng đội.

## Dark Hero: diễn biến (2 nick chơi não né, không đánh)
- Trận **120 giây** (không phải 180). Hết giờ mà nó còn sống = **HOÀ**, gần như không có vàng (112 và 30). BLUEE 0 lần dính, xyztt (Lucy) 1 lần (pet / Kim).
- Đặt 50 bóng, **tầm 10** (`pw`), nổ 2,97 s, kiểu `Bomb045`, cụm 2–5 quả. Chạy ~301 px/s (p90 357), cách BLUEE thường 9,7 ô.
- **Khiên thật (+0xa7, +0xdc): 1 lần**, giây 12,68–15,64 = 2,97 s.
- Dính 2 lần (54,89 và 60,68, đều lúc chỉ còn bóng của chính nó trên sàn): tự thoát sau **0,35–0,44 s**, bất tử 0,96 s, **KHÔNG ra chiêu** như Super Fighter.
  Số lần dính để chết: chưa biết (video: 4–5).
- **Trận Dark Hero thứ 2** (05:49, `20261219_054950_*`): cũng hết 120 s, HOÀ; 2 nick 0 lần dính. Nó dính 1 lần (13,14 → 13,70). Khiên 2 lần (61,59 và
  113,33), mỗi lần 2,99 s. **Nó cũng nhặt đồ**: cưỡi rùa giây 20,5–56,8 thì Tốc còn 1 (dễ đánh nhất); bị trúng nước lúc cưỡi thì chỉ mất thú + bất tử
  1,5 s, KHÔNG tính là 1 lần nhốt.
- Bàn nhiều thùng, có cụm bia mộ ở giữa; thùng rơi đồ thường và cả 1 túi đỏ (mã 35) ngay giây 3,6.

## Dark Hero: LÔ 1, não đánh, 5 trận (07:03–07:18): hạ 3 / 5
| Bản ghi `san_boss/ban_ghi/20261219_…` | Kết quả | Boss nhốt | BLUEE / xyztt bị nhốt |
|---|---|---|---|
| 070355 | hoà, BLUEE gục giây 14,5 | 3 | 2 / 0 |
| 070613 | **hạ giây 19,1** | 5 | 2 / 1 |
| 071011 | **hạ giây 68,2** | 5 | 0 / 0 |
| 071332 | hoà, BLUEE gục giây 44,1 | 4 | 3 / 1 |
| 071556 | **hạ giây 38,5** | 5 | 1 / 1 |
- **Chết ở lần nhốt thứ 5 (4 / 5 trận hạ được, kể cả lô 2) hoặc thứ 6 (1 / 5)**; 4 lần trở xuống thì không chết. Chạm lúc nhốt lần 1–4 (lệch (20, 0), (−14, 4), (9, 14) px) KHÔNG giết được. Lần thứ 5 gục
  sau 0,49 s (chạm, lệch 1 px), 0,83 s (lệch 34 px), 2,86 s (lệch (34, −50), coi như không chạm) → chạm chỉ làm nhanh hơn ở lần cuối.
- Thoát nhốt lần 1–4 có 2 kiểu: 0,32–0,56 s (9 lần) hoặc **0,03–0,04 s** (10 lần, chưa rõ vì sao): đừng tính có thời gian lao tới.
- **KEO DÍNH CÓ TÁC DỤNG:** boss giẫm vào thì người +0xd4 = 1, Tốc báo 1, chạy **63–66 px/s** (bình thường ~315), cho tới khi nó bị nhốt / hết keo: 2,3 / 2,4 / 4,9 / **12,0 s**.
  4 / 5 trận có dính. Mỗi trận mang 3 tuýp.
- **Bóng điều khiển: SPACE là nút kích** (người dùng xác nhận; đo 6 trận 06:46–07:18, 16 quả). Space đầu tiên khi quả còn trên sàn → nổ sau **84–178 ms, trung vị ~0,144 s**
  (12 lần Space, 13 quả; 2 quả khác ở 06:46 nổ lây, 1 trong đó trùng lúc có Space). Space đó **không đặt thêm bóng thường** (bóng thường chỉ hiện từ lần Space kế).
  **Nhiều quả thì nổ hết cùng lúc** (1 lần, quả 64 + 66 trận 071556). Bấm lại phím món: còn món thì đặt quả kế, hết món thì không kích (5 lần với quả 59);
  quả 38 nổ 0,13 s sau phím món, không có Space, chưa rõ vì sao. Đây là nguyên nhân 5 / 8 lần BLUEE dính: bấm Space để đặt bóng thường lúc đang đứng trong tia.
- **Đinh:** Space trên ô Đinh → Đinh biến mất + nổ sau 58–73 ms (7 / 7 lần), quả bóng không kịp hiện trong bộ nhớ. Đinh bỏ lại nằm tới hết trận: boss tự thả bóng lên là nổ (2 lần).
- **Tia đang cháy KHÔNG làm bóng mới thả nổ:** 40 quả thả vào ô còn tia (bản ghi 18–19/12), không quả nào nổ ngay. Nổ lây chỉ khi có bóng khác NỔ sau khi nó đã nằm đó.

## LÔ 2 (08:22–08:31, não `dfe8a264bda5`): hạ 5 / 5
| Bản ghi `20261219_…` | Boss (mã map) | Hạ giây | Boss nhốt | BLUEE / xyztt bị nhốt | Vàng BLUEE / xyztt |
|---|---|---|---|---|---|
| 082233 | Super Fighter (`FighterOfLegend02`) | 67,1 | 3 | 1 (pet cứu) / 0 | 27.855 / 6.520 |
| 082402 | Super Fighter (`…01`) | 11,4 | 3 | 0 / 0 | 51.210 / 4.010 |
| 082516 | Dark Hero | 78,2 | 5 | 0 / 0 | – |
| 082814 | Super Fighter (`…01`) | **8,0** | 3 | 0 / 0 | 35.320 / 6.660 |
| 082902 | Dark Hero | 69,2 | 6 | 0 / 0 | 34.650 / 2.110 |
- Super Fighter chết ở lần nhốt thứ 3 cả 5 / 5 trận. Mã map có số 01, 02, 04: nhận bằng mã người `N18`, đừng bằng số map.
- **Bóng điều khiển (Space = kích):** 7 quả, cả 7 do não chủ động kích, kích → nổ **0,12–0,19 s**, mình không ở trong tia quả nào, boss dính 2 / 7. Lô 1: 9 / 13 quả nổ ngay sau một
  phím Space ĐẶT BÓNG THƯỜNG → đúng là kích nhầm, và là nguyên nhân 5 lần BLUEE tự dính.
- **Keo:** 5 đoạn, boss chậm 64–68 px/s trong 1,3 / 5,1 / 11,9 / 4,9 / 12,0 s; hết khi nó bị nhốt, không thì đủ ~12 s. Thời gian có bóng BLUEE phủ tới lúc đó: 1,2 / 2,2 / 6,3 / 0,9 / 0 s.
- **Chiêu nổ sớm** 3 / 5 quả (1,22 / 2,68 / 2,83 s) vì tia khác chạm.

## Túi đỏ (mã 35) → vàng, 16 trận thắng (06:46 + lô 1, 2, 3)
- Vàng BLUEE ≈ **4.400 × số túi đỏ + 12.800** (tương quan 0,73): 7 túi 51.210, 6 túi 44.122, 4 túi 26.910–35.320, 2 túi 19.372–20.877. Ngoại lệ lớn: 1 túi mà được 33.997 (091449,
  chưa rõ). Vậy nhặt nhiều túi có lợi, nhưng **không phải mỗi túi một giá cố định** (sửa lại con số 5.600 ghi sau lô 2, lúc đó mới 6 trận).
- Giới hạn 1 cái / người là của RƯƠNG HERO, không phải túi đỏ. xyztt được ít hơn nhiều (2.110–7.460 mỗi trận), chưa rõ vì sao.

## LÔ 3 (09:07–09:20, não `0f53171b189a`, 10 trận): hạ 9 / 10
| Bản ghi `20261219_…` | Boss | Hạ giây | Boss nhốt (giây) | BLUEE / xyztt nhốt | Túi đỏ BLUEE / xyztt | Vàng BLUEE / xyztt |
|---|---|---|---|---|---|---|
| 090704 | SF 02 | 22,0 | 14,8 18,2 21,5 | 0 / 0 | 6 / 3 | 44.122 / 5.410 |
| 090801 | SF 02 | 20,4 | 1,5 14,3 17,9 | 0 / 0 | 4 / 4 | 26.910 / 7.460 |
| 090906 | SF 01 | 15,3 | 6,5 9,9 13,5 | 0 / 0 | 5 / 3 | ~27.380 / ? |
| 090955 | SF 04 | 22,8 | 15,3 18,6 22,0 | 0 / 0 | 3 / 1 | 16.412 / 5.420 |
| 091044 | SF 03 | **170,9** | 2,7 165,8 169,3 | 0 / 0 | 2 / 1 | 20.877 / 5.420 |
| 091358 | SF 01 | 18,8 | 11,3 14,8 18,3 | 1 / 1 (chiêu) | 3 / 5 | 19.637 / 7.260 |
| 091449 | SF 04 | **7,8** | 1,7 3,7 7,3 | 0 / 0 | 1 / 2 | 33.997 / 6.460 |
| 091523 | Dark Hero | **hoà**, BLUEE gục 50,6 | 13,2 | 1 / 0 | 1 / 0 | 3.577 / 30 |
| 091739 | SF 04 | 11,2 | 4,3 7,3 10,7 | 0 / 0 | 4 / 1 | 29.200 / 3.760 |
| 091822 | Dark Hero | 42,9 | 7,0 8,1 32,8 34,6 41,6 | 0 / 0 | 3 / 1 | 20.400 / 4.010 |
- **Trận thua 091523 là do MẠNG GIẬT:** từ giây 36 tới 50 cả 2 nick cùng mất gói server từng đợt 0,6–2,2 s (trễ mạng lên 0,6–0,7 s; trận khác không có đợt nào > 0,25 s). Đinh bấm 11 lần,
  Keo 12 lần mà server chưa nhận, Kim bấm rồi mà gục sau 0,03 s.
- **Sau khi Sâm hết (giây 15) BLUEE chỉ còn 2 bóng, tầm 2** gần như suốt trận. Boss chưa chết trước đó thì kéo dài: SF 091044 cách nhau 163 s giữa lần nhốt 1 và 2.
- Super Fighter: từ lần nhốt 1 sang 2, 2 sang 3 thường chỉ ~3,5 s, vì chính CHIÊU nó ra sau mỗi lần nhốt lại làm nó dính.
- **Hết lượt map thưởng mà vẫn hạ Dark Hero:** game VẪN đưa vào `BonusDark01`, đủ 75 s, nhặt được 287 / 288 món, nhưng báo "Hết lượt Bonus hôm nay — trận này không nhận thưởng" và
  trả 0 vàng. → thoát ngay khi vào map thưởng lúc hết lượt, đỡ mất ~85 s.
- Túi món BLUEE sau lô: Sâm 8.208, Khiên 9.453, Khiên đội 667, Đinh 9.369, Keo 1.246, Bóng điều khiển 5.182, Kim 694, Radar 824. Dùng mỗi trận: 1 / 1,4 / 1 / 1,4 / 1,6 / 0,6 / 0,1 / 1,7.

## LÔ 4 (09:26–09:31, não `0f53171b189a`): dừng sau 3 / 20 trận vì người dùng bấm vào cửa sổ xyztt
- `092602` Super Fighter 02: hạ giây 10,4. `092703` Dark Hero: **hoà** (hết 120 s, không ai gục, boss bị nhốt 4 lần; 82 giây giữa lần 2 và 3 không nhốt được). `092918` Dark Hero: hạ giây 55,4.
- 2 nick không bị nhốt lần nào. Mạng: chỉ trận 092703 có 4 khoảng hở, lớn nhất 0,48 s.

## Chìa khoá + MAP THƯỞNG (hạ Dark Hero)
- Lúc gục, **chìa khoá mã 99** rơi đúng ô boss, người đứng sát nhặt ngay. Có người nhặt thì sau bảng kết quả CẢ 2 nick vào **`BonusDark01`** (chế độ `BOSS`).
- 19 × 19 ô, 75 giây, không bóng không boss, 288 món nằm sẵn: 31 × 50, 32 × 185, 30 (xu đồng) × 13, 33 × 8, 34 × 16, 35 × 8, **96 (rương xanh) × 8** ở giữa.
  Bản đồ: `san_boss/du_lieu/bonusdark01.json`. **Giới hạn lượt mỗi ngày**: sau lần 2 game ghi "còn 3 lượt hôm nay" → 5 lượt / ngày (lô 2 dùng lượt cuối, game ghi "còn 0 lượt hôm nay"; hạ Dark Hero lúc hết lượt: xem lô 3).
- Bàn khác 15 × 13 nên não né / não boss không chạy được: dùng `san_boss/nhat_thuong.py`. Lần chạy đúng đầu tiên: 2 nick nhặt **287 / 288 món**, xyztt 11.000 vàng.

## Super Fighter: diễn biến có mốc (giây trận)
| Giây | Việc |
|---|---|
| 0–121 | đặt 50 bóng thường, **tầm 10** (`pw`, mọi quả), nổ sau 2,97 s, kiểu bóng `Bomb079`, từng cụm 2–3 quả; đặt ngay từ giây 0 |
| 121,21 | dính lần 1 (bóng của CHÍNH NÓ) → 0,55 s sau tự thoát, bất tử 0,96 s |
| 121,76 | hiệu ứng `V/Game/FighterOfLegend_Skill` (0x7bd310) + đặt 1 bóng CHIÊU dưới chân, cùng lúc thoát nhốt |
| 124,74 | bóng chiêu nổ: **135 ô**, chính nó dính lần 2, BLUEE dính (Kim pet cứu) |
| 125,29 | thoát (0,55 s), lại chiêu + bóng ở ô mới |
| 128,26 | nổ 126 ô, nó dính lần 3, BLUEE dính (pet cứu) |
| 134,27 | nhốt 6,0 s không thoát → **gục**; 76 món rơi cùng lúc |
| 139,28 | hết trận ("THẮNG"), tự về phòng sau bảng kết quả |
- **Chết sau 3 lần nhốt** (2 / 2 trận), 2 lần đầu nó tự thoát sau 0,30–0,55 s rồi ra chiêu.
- **Chiêu = HÌNH CHỮ NHẬT, không phải chữ thập**: mọi ô sàn có |cột − cột bóng| ≤ 10 (và |hàng| ≤ 10 = cả chiều dọc), đi xuyên vật cản, nổ một lúc.
  Bóng ở cột 11 → chừa cột 0; cột 12 → chừa cột 0–1. **Chỗ thoát: ô cách bóng chiêu > 10 cột**, không có thì phải có khiên bật lúc nổ.
  Trong `pw` quả này vẫn ghi 10 như bóng thường → nhận bằng: bóng của boss hiện đúng lúc nó thoát nhốt / có hiệu ứng `_Skill`.
  Có **2,98 s** từ lúc chiêu tới lúc nổ để chạy hoặc bật khiên.
- **Chiêu nổ SỚM được vì tia:** trận 06:46 hai quả chiêu bị tia khác chạm, nổ sau 1,85 và 2,35 s thay vì 2,98 s → đừng tin đủ 2,98 s khi có bóng khác gần đó.
- Chiêu làm CHÍNH NÓ dính: sau lần dính đầu, trận này nó tự chết. Cách khác chưa biết.
- Chạy ~267 px/s (p90 349); cách BLUEE thường 7,7 ô (4,5–12).
- Bàn: 15 × 13, hàng 0 và 12 tường, gần như trống (7 thùng, 3 khối cứng): chỗ nấp rất ít.

## 2 nick trận này (não né, chưa đánh)
BLUEE sống hết, dính 2 (cả 2 do chiêu). xyztt (Bé Bỏng) dính 2, gục ở giây 34 vì bóng tầm 10 (không Radar, có Kim chỉ 1 cái).
Vàng ghi ở bảng kết quả: BLUEE 17.075, xyztt 2.560 (gục vẫn có); đọc ở Siêu thị sau đó khớp: 992.043 → 1.009.118 và 91.416 → 93.976. Chưa nhặt được túi đỏ nào. Hệ thống báo "rơi 2 Rương Hero, mỗi người nhặt được 1, vào Túi đồ mở".
Radar bấm trong lúc đếm ngược bị từ chối (9 lần, không mất cái nào).

## Trận Super Fighter thứ 2: NÃO ĐÁNH, hạ sau 18,3 giây (06:46, `20261219_064603_*`), 2 nick không bị nhốt lần nào
- 3 lần nhốt: 1,16 (đòn khiên → Đinh → bóng của BLUEE), 10,73 (bóng của chính nó), 16,70 (bóng thường của BLUEE). Tự thoát sau 0,50 và 0,30 s.
- **CHẠM LÀ CHẾT, đã thấy:** lần nhốt thứ 3 BLUEE chạy tới, lệch (12, 28) px thì nó gục ngay, 1,62 s sau khi bị nhốt (trận trước tự nằm 6,0 s).
- Nó **có bật khiên**: 1,72 và 12,31 (2,97 s mỗi lần), lần đầu bật ngay sau khi ra chiêu. (Trận trước không thấy.)
- **Khiên KHÔNG nối được:** bấm khiên khác lúc khiên cũ còn (3 lần, còn 0,24–0,97 s) bị từ chối, không mất món; khiên cũ tắt rồi bấm mới ăn → hở 0,06 s.
- **Khiên Plus = 0 trong phòng Đại chiến** (cả 4 trận, dù túi có 9.699 và nằm ở ô 2): ở bàn boss chỉ có 2 Khiên + 1 Khiên đội.
- **Số món thật ở phòng Đại chiến** (đọc 0x7bcb30, giống nhau cả 4 trận): Radar 6, Sâm 1, Khiên 2, Khiên đội 1, Kim 1, Kim đôi 1, Đinh 3, Bóng điều khiển 3, Keo 3,
  Phi tiêu 3, Khoan 3, Lò xo 3, Thuốc 3, Bóng tàng hình 3, Kính soi 1. **KHÔNG có (0): Khiên Plus, Khiên tự động, Khiên tự động đôi, Kim Plus.**
- Trễ: món bấm → ăn 65–86 ms (Sâm, khiên, Khiên đội, Đinh, Bóng điều khiển); **Space trên ô Đinh → nổ 58–73 ms** (7 lần). Sâm 14,99 s: bóng / tầm / tốc thành 7 / 7 / 10.
  Khiên đội 4,97 s, che cả đồng đội.
- **Có cờ xong thì game không nhận phím hướng nữa**: chỉ nhặt được trong 5,0 s từ lúc gục.
- Pet không đọc được ở 0x7bd040 (chuỗi rỗng); có ở json phòng 0x7bca58, `players[].deco`: BLUEE `PET:Pet051@3` (Thủy Long), xyztt `PET:Pet023@3` (Cún Mali).

## Túi đỏ: 2 loại cùng mã 35 (2 trận Super Fighter)
- **Mỗi lần boss bị nhốt** rơi 1 túi mã 35 sát chỗ nó (6 / 6 lần). **Lúc gục** rơi thêm đúng 3 túi mã 35 ở chỗ khác.
- BLUEE nhặt túi rơi lúc NHỐT: không có Rương. xyztt nhặt 1 túi rơi lúc GỤC: hệ thống báo "nhặt được Rương Hero", có trong Cá nhân → Thẻ.
  → Túi có giá trị là túi **mới hiện lúc boss gục**; hệ thống ghi "rơi 2 Rương Hero" nên chưa chắc cả 3 túi đều là Rương. Byte thô 2 loại giống hệt nhau.
- Vàng trận này: BLUEE +17.387, xyztt +4.460. Chưa ai được 100.000 vàng ngay; Rương Hero chưa mở nên chưa biết có gì.

## Món rơi khi boss chết (ghép mã với ảnh từng ô)
| Mã | Món | Số ô trận này |
|---|---|---|
| **35** | **TÚI ĐỎ** (người dùng: 100k vàng, mỗi người chỉ nhặt được 1) | 4 |
| 34 | túi tím, dây trắng | 2 |
| 33 | túi xanh ngọc | 10 |
| 32 | xu vàng | 20 |
| 31 | xu bạc | 40 |
Chỉ có **5,0 s** từ lúc rơi tới lúc hết trận; BLUEE chơi não né nên nhặt rất ít → phải có việc "nhặt túi đỏ gần nhất trước, rồi túi, rồi xu".

## Thêm từ bản ghi 3 trận (agent não boss, 19/12, mẫu nhỏ)
- Mỗi lần boss bị nhốt rơi ngay 1 món mã 35 sát nó (6 / 6 lần); nó thường tự nhặt lại sau 0,4–7,7 s. Có đúng túi 100k không: chưa biết.
- Túi rơi rải khắp bàn khi boss gục. Pet cứu trong 0,01–0,10 s (7 lần).
- Chạm: 9 lần nick mình bị nhốt rồi gục sớm, địch lệch ≤ 26 px ngang, ≤ 20 px dọc.
