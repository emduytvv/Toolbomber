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

## LÔ 4 (19/12/2026 09:25–10:21, não `0f53171b189a`): 19 trận tính được, hạ 15, hoà 4, không nick nào gục
Trận 100102 không tính: 2 nick rời trận ở giây 35–37 mà bot không bấm, game chưa báo xong (nhiều khả năng người dùng THOÁT RA để đổi pet).
**Vàng = số trên bảng kết quả.** Pet đổi lúc ~10:02: trước BLUEE Pet051 (Thủy Long) + xyztt Pet023; sau cả 2 nick Pet054 (hút vàng).

| Bản ghi | Pet | Boss | Hạ giây | Vàng BLUEE / xyztt |
|---|---|---|---|---|
| 092602 | cũ | SF 02 | 10,4 | 45.275 / ? |
| 092703 | cũ | DH | hoà (nhốt 4) | 6.180 / ? |
| 092918 | cũ | DH | 55,4 | ~11.760 (suy từ số dư) / ? |
| 094636 | cũ | DH | 80,8 | 33.885 / 3.110 |
| 094826 | cũ | DH | 68,1 | 16.275 / 3.410 |
| 095121 | cũ | DH | hoà (nhốt 2) | 3.577 / 30 |
| 095341 | cũ | DH | 70,5 | 10.440 / 3.460 |
| 095533 | cũ | DH | 119,7 | 10.860 / 1.320 |
| 095809 | cũ | SF 05 | 18,4 | 22.715 / 4.970 |
| 095854 | cũ | SF 05 | 65,4 | 20.667 / 5.560 |
| 100022 | cũ | SF 03 | 13,0 | 17.762 / 3.860 |
| 100659 | hút | SF 04 | 29,1 | 8.605 / 7.110 |
| 100746 | hút | SF 02 | 9,7 | 14.290 / 6.120 |
| 100814 | hút | SF 03 | 20,8 | 12.280 / 5.560 |
| 100854 | hút | DH | 110,9 | 8.580 / 5.110 |
| 101237 | hút | DH | 52,4 | 5.355 / 6.170 |
| 101345 | hút | DH | 104,4 | 4.665 / 6.440 |
| 101614 | hút | DH | hoà (nhốt 4) | ? / ? |
| 101840 | hút | DH | hoà (nhốt 2) | 795 / 530 |

4 trận thêm để đo đường nhặt mới (10:22–10:28, pet hút, cùng não): hạ 4 / 4. 102311 SF 04 giây 12,0 (13.555 / 5.010); 102348 DH 89,2 (9.090 / 4.220); 102553 DH 69,4 (11.490 / 2.370);
102732 SF 06 17,3 (12.955 / 5.410). Cộng lại đúng bằng số dư tăng của từng nick (47.090 và 17.010) → bảng kết quả là vàng thật.

## PET HÚT VÀNG Pet054 (đo bằng `san_boss/do_hut.py`, 19/12/2026)
- **Tầm hút 120 px = 3 ô, theo đường thẳng (hình tròn) quanh tâm người**, 4 hướng và chéo như nhau (mất xa nhất 117–126 px). **Xuyên khối cứng / thùng.** Món vào tầm mất sau 0–0,25 s (trung vị 0,11).
- Hút được mã 30, 31, 32, 33, 34, 35 (map thưởng sạch cả 288 món, gồm 96). **Không hút món farm.** Chìa khoá 99: chưa rõ (lần duy nhất đo được, người đứng cách 19 px) → vẫn đi tới tận ô.
- **Nhặt nhanh hơn hẳn:** 5 s sau khi boss gục còn sót 40–59 trong 75–78 món (pet cũ) → 5–15 (pet hút, đường cũ, 6 trận, trung bình 9,8) → 3–9 (đường mới `nhat_hut.py`, 4 trận, trung bình 5,0).
  Map thưởng: 288 món trong **24,2 s** (pet cũ 74–75 s, còn sót 1). Đường mới ở map thưởng mới chỉ mô phỏng: 8 lần, trung bình 16,3 s so với cách cũ 18,7 s; chưa chạy thật vì hết lượt.
- **NHƯNG vàng mỗi trận hạ THẤP HƠN** (BLUEE + xyztt): SF 25.178 (3 trận pet cũ) → 18.179 (5 trận pet hút); DH 20.690 (4) → 12.698 (5). Vàng chia số món: BLUEE 1.426 → 260, xyztt 273 → 171.
  Nguyên nhân: xem mục "Vàng mỗi trận tính ra sao" ngay dưới. Người dùng chốt 19/12: CẢ 2 NICK giữ pet hút, không xét dòng "bonus vàng %" của pet.
- Code: `nick.py` đọc mã pet ở phòng chờ. Pet051 → chờ pet cứu 0,12 s trước khi bấm Kim; pet khác → Kim ngay. Pet054 → `NhatHut` (sau khi boss gục) + `NhatThuong(hut=True)` (map thưởng).

## Vàng mỗi trận tính ra sao (19/12/2026, 30 trận có bảng kết quả, chưa tính map thưởng)
- **Bảng kết quả gồm ĐỦ vàng, kể cả món pet hút:** 14 trận liền sau 10:22, số dư tăng đúng bằng tổng bảng từng đồng (BLUEE 47.090 + 105.035, xyztt 17.010 + 42.420).
- Số món rơi lúc gục như nhau mọi trận (75–78 món); trận pet cũ và pet hút không khác. BLUEE nhặt NHIỀU món hơn khi có pet hút, số túi đỏ ngang trước → xyztt không phải lý do BLUEE ít vàng.
- **Trận hoà cho thấy công thức:** vàng gốc = 30 + 500 × số túi đỏ. xyztt nhận đúng gốc (30, 530). BLUEE nhận gốc × hệ số:
  pet hút 530 → 795 và 1.030 → 1.545 (**× 1,5**); trước khi đổi pet 530 → 3.577 hai lần (**× 6,75**) và 1.030 → 6.180 (**× 6**; số túi suy từ chính phép chia).
- Trận hạ boss: mọi trận Dark Hero của BLUEE với pet hút đều chia hết cho 1,5; so với giá gốc ước từ món nhặt, hệ số của BLUEE là 1,2–1,9 (pet hút) và 2,9–6,5 (trước khi đổi pet). xyztt không đổi.
  → BLUEE được ít vàng hơn vì **hệ số của riêng BLUEE giảm từ ~3–6,75 xuống 1,5, trùng lúc đổi pet**. Chưa có phép thử tách riêng pet (vd 1 trận chỉ đổi pet BLUEE). Số này LỆCH với lời chốt
  "bonus vàng không tính khi đánh boss" nên đã báo lại main; quyết định pet vẫn theo người dùng.

## LÔ 5 = MỐC để so với não mới (10:30–10:46, não `0f53171b189a`, pet hút cả 2 nick, đường nhặt `nhat_hut.py`): hạ 9 / 10
| Bản ghi `20261219_…` | Boss | Hạ giây | Boss nhốt (giây) | BLUEE / xyztt bị nhốt | Món sót sau 5 s | Vàng BLUEE / xyztt |
|---|---|---|---|---|---|---|
| 103030 | DH | 39,5 | 17,9 25,7 27,8 34,5 36,8 | 0 / 0 | 6 | 11.670 / 2.680 |
| 103129 | DH | **hoà** | 5,8 8,9 18,6 | 1 / 0 | – | 1.545 / 530 |
| 103344 | SF 03 | **176,1**, BLUEE gục 171,4 | 165,3 168,6 172,1 | 2 / 0 | 35 | 2.590 / 8.920 |
| 103738 | SF 02 | 128,4 | 2,2 24,9 124,6 | 0 / 1 | 6 | 11.755 / 9.260 |
| 104007 | SF 04 | 26,3 | 15,9 18,9 22,5 | 1 / 1 | 7 | 13.930 / 4.210 |
| 104054 | DH | 61,4 | 6,8 10,0 13,2 53,6 57,3 | 0 / 0 | 0 | 14.265 / 1.920 |
| 104212 | SF 06 | 12,0 | 2,5 5,6 9,1 | 0 / 0 | 3 | 13.780 / 4.060 |
| 104310 | SF 04 | 10,4 | 3,8 6,8 9,9 | 0 / 1 | 2 | 14.530 / 4.410 |
| 104338 | DH | 41,9 | 3,2 11,4 14,8 17,3 40,0 | 0 / 0 | 1 | 11.115 / 2.770 |
| 104438 | DH | 100,0 | 23,5 27,2 49,2 59,2 98,3 | 0 / 0 | 10 | 9.855 / 3.660 |
- **Bỏ trống sân:** sau giây 15, 271 / 573 s không có quả bom nào của BLUEE, trong đó 233 s còn cách boss > 4 ô; lúc đó não chủ yếu ở việc `cho` (đứng chờ) và `chan`. 103344: 99 / 161 s; 103129: 54 / 105 s.
- **Bom thường: 383 quả, 11 quả trúng (3 %)**, có thể có quả trùng bom boss. Nối sát gốc còn < 0,5 s: 2 quả, không trúng. Boss ra khỏi vùng nổ sau trung vị 0,17–0,19 s.
- **Boss dính nhờ (38 lần):** bom / chiêu của chính nó 13, Đinh 12, bom thường đủ giờ 5, Bóng điều khiển 2, nối 2, bom xyztt 1, không rõ 3.
- **Món xịt:** Đinh 23 lần bấm, 12 lần nhốt được (2 lần không ra cái nào). Keo 21 lần, boss dính 9. Bóng điều khiển 20 lần, trúng 2.
- **103344, BLUEE gục:** hết Kim từ giây 111, hết mọi khiên, dính chiêu ở giây 168,7, nằm 2,7 s rồi boss tới chạm. xyztt đứng cách 2–6 ô suốt 2,7 s mà không tới (chưa biết chạm vào có cứu được không).

## LÔ 6 (11:13–11:29, não MỚI `nao_boss_moi/` `5ba59ccd7be8`, pet + đường nhặt như lô 5): hạ 9 / 10, hoà 1, BLUEE không gục
| Bản ghi `20261219_…` | Boss | Hạ giây | Boss nhốt (giây) | Vàng BLUEE / xyztt |
|---|---|---|---|---|
| 111336 | DH | **hoà** | 16,3 39,2 82,2 113,9 | 1.620 / 530 |
| 111610 | DH | 44,4 | 6,8 11,9 23,9 35,5 40,0 | 11.805 / 2.460 |
| 111817 | SF 04 | 35,5 | 1,5 28,8 31,8 | 14.230 / 4.210 |
| 111929 | SF 03 | 16,9 | 1,9 13,6 16,4 | 10.555 / 4.760 |
| 112007 | DH | 85,6 | 15,9 22,5 24,2 26,0 81,7 | 11.055 / 3.660 |
| 112155 | DH | 98,7 | 5,1 14,7 69,0 72,8 96,4 | 7.290 / 4.470 |
| 112416 | DH | 102,8 | 6,0 14,9 17,9 75,3 101,2 | 10.455 / 3.460 |
| 112623 | DH | 61,1 | 24,4 27,8 32,7 36,5 59,0 | 14.355 / 1.310 |
| 112742 | DH | 65,7 | 6,2 16,4 26,7 54,5 64,4 | 8.580 / 4.810 |
| 112918 | SF 05 | 15,4 | 6,9 10,6 13,6 | 13.030 / 4.660 |

| Cùng thước (mỗi lô 10 trận) | Lô 5 (não cũ) | Lô 6 (não mới) |
|---|---|---|
| Dark Hero: hạ, trung vị giây hạ | 4 / 5, 51,7 | 6 / 7, 75,6 |
| Super Fighter: hạ, trung vị giây hạ | 5 / 5, 26,3 (2 trận 128 và 176) | 3 / 3, 16,9 |
| Sân trống sau giây 15 (boss và BLUEE còn sống) | 266 / 569 s, vừa trống vừa xa > 4 ô 233 s | 65 / 496 s, 44 s |
| Cách boss trung bình | 6,8 ô | 6,1 ô |
| Bom thường trúng | 11 / 383 | 17 / 473 |
| Nối gốc còn < 0,5 s | 2 quả, trúng 0 | 5 quả, trúng 0 |
| Đinh lên sàn / nổ / nhốt (`mon/do_mon.py`) | 21 / 17 / 12 | 23 / 19 / 13 |
| Bóng điều khiển nổ / nhốt (`mon/do_mon.py`) | 20 / 1 | 25 / 4 |
| Keo lên sàn / boss dính / nick mình dính | 21 / 9 / 0 | 24 / 10 / 0 |
| BLUEE / xyztt bị nhốt | 4 / 3 | 1 / 0 |
- **Mắc ranh ô lúc boss nằm nhốt:** 112007 giây 82,6–85,3 BLUEE ở x = 439,5 (ranh cột 10 / 11), não tưởng ở cột 11 nên giữ ↑, mà ô trên của cột 10 là bom mình → đứng im 2,7 s rồi tự dính bom, tốn 1 Kim.
  Não cũ cũng có: 104054 giây 58,2, 2,8 s.
- 5 s nhặt sau khi boss gục sót trung bình 10 món (lô 5: 4,4): `nhat_hut.py` đổi qua lại giữa 2 đường ngang điểm (111817 mất ~1 s). Đã sửa sau lô, mới mô phỏng (2,6 → 0,7 món).

## LÔ 7 A/B (11:39–12:09, xen kẽ từng trận não cũ `0f53171b` / não mới `5ba59ccd`, pet + đường nhặt như nhau), bảng: `san_boss/bang_ab.py 20261219_113800 20261219_120900`
| 10 trận mỗi bên | Não cũ | Não mới |
|---|---|---|
| BLUEE gục / dính (xyztt dính) | 2 / 6 (2) | 0 / 1 (0) |
| Dark Hero: giây HẠ | 3 / 4: 71,5 86,6 103,0, hoà 1 | 5 / 5: 51,5 64,5 67,6 85,9 107,4 |
| Super Fighter: giây HẠ | 6 / 6: 14,0 14,2 23,6 40,2 69,3 125,2 | 5 / 5: 8,4 8,8 9,5 11,5 15,5 |
| Giây tới lần nhốt thứ 3 (trung vị) DH / SF | 22,0 / 30,1 | 30,1 / 8,2 |
| Lúc boss đánh được: bom BLUEE phủ nó / sân không có bom BLUEE | 10 % / 33 % | 10 % / 12 % |
| Đinh bấm / lên / nổ ngay / nhốt | 20 / 19 / 15 / 10 | 19 / 19 / 15 / 13 |
| Bóng điều khiển nổ / nhốt | 18 / 1 | 18 / 7 |
| Keo lên / boss dính | 27 / 4 | 17 / 8 |
- Super Fighter: não mới nhanh hơn (hoán vị 2 phía p = 0,017, riêng lô 7). Dark Hero: chưa kết luận (lô 7 p = 0,19; gộp lô 5–7 p = 0,75).
- An toàn, gộp lô 5 + 6 + 7 (20 trận mỗi bên): gục 3 so với 0, dính 10 so với 2. **1 trong 3 lần gục của não cũ (115418) không phải do não:** bảng V bị mở bằng tay ở giây 57,8 nên BLUEE đứng im
  8 s rồi chết. Bỏ trận đó: gục 2 / 19 so với 0 / 20 (p = 0,23, chưa chắc về mặt thống kê), dính 8 so với 2.
- **Mang mà KHÔNG BAO GIỜ dùng (cả 2 não, 40 / 40 trận): Phi tiêu 3, Lò xo 3, Bóng tàng hình 3.** Kim thừa ở phần lớn trận.
- Vàng 20 trận: BLUEE +210.180, xyztt +93.390.

## LÔ 8 (12:09–12:38, não `5ba59ccd` đóng băng, 20 trận): hạ 17 / 20, BLUEE không gục
**Trận HOÀ Dark Hero (cho người review): `20261219_121402`, `20261219_121625`, `20261219_123608`.** Lô 7 hoà 1: `20261219_115124` (não cũ). Super Fighter kéo dài: `122544` (72,4 s), `122829` (50,5), `123451` (40,4).
Não của từng trận ở trường "nao" trong `san_boss/nhat_ky.jsonl`. Bảng đủ cột: `python san_boss/bang_ab.py 20261219_120910 20261219_123830`.

| `20261219_…` | Boss | Hạ giây | Boss nhốt (giây) | BLUEE / xyztt dính | Bom phủ / sân trống / boss đánh được (s) |
|---|---|---|---|---|---|
| 120929 | SF | 13,4 | 8,4 11,6 | 0 / 1 | 0 / 0 / 5 |
| 121026 | DH | 95,9 | 20,3 27,6 29,0 63,6 94,3 | 0 / 0 | 8 / 8 / 77 |
| 121255 | SF | 25,1 | 12,4 15,5 19,1 | 0 / 0 | 1 / 4 / 11 |
| 121402 | DH | **hoà** | 5,0 18,1 20,3 29,1 | 0 / 0 | 10 / 13 / 110 |
| 121625 | DH | **hoà** | 12,8 20,1 98,9 111,8 | 1 / 0 | 8 / 2 / 104 |
| 121950 | SF | 23,1 | 1,4 7,1 22,4 | 0 / 0 | 1 / 4 / 15 |
| 122042 | DH | 22,8 | 3,3 6,4 14,2 17,3 20,5 | 0 / 0 | 2 / 0 / 14 |
| 122140 | SF | 8,4 | 1,4 4,5 8,0 | 0 / 0 | 0 / 0 / 1 |
| 122209 | SF | 20,0 | 2,4 15,8 19,0 | 2 / 0 | 2 / 6 / 12 |
| 122254 | DH | 49,5 | 15,3 16,8 21,5 36,8 45,4 | 0 / 0 | 1 / 2 / 35 |
| 122440 | SF | 11,9 | 1,5 4,6 8,1 | 0 / 0 | 0 / 1 / 1 |
| 122544 | SF | 72,4 | 3,2 65,7 69,0 | 2 / 0 | 1 / 37 / 61 |
| 122714 | DH | 38,2 | 6,9 10,4 13,5 28,6 35,9 | 0 / 0 | 0 / 0 / 25 |
| 122829 | SF | 50,5 | 42,8 46,0 49,2 | 0 / 0 | 3 / 13 / 45 |
| 122945 | SF | 14,2 | 1,7 6,9 10,6 | 0 / 0 | 2 / 0 / 6 |
| 123021 | DH | 85,5 | 18,0 24,7 31,5 68,2 83,7 | 0 / 0 | 6 / 17 / 77 |
| 123208 | DH | 44,1 | 24,0 30,5 38,1 39,2 42,2 | 0 / 0 | 2 / 2 / 26 |
| 123309 | DH | 76,6 | 21,6 26,7 55,3 69,7 74,1 | 0 / 0 | 3 / 5 / 66 |
| 123451 | SF | 40,4 | 2,2 8,2 36,8 | 0 / 0 | 3 / 10 / 30 |
| 123608 | DH | **hoà** | 25,7 31,3 110,8 | 1 / 0 | 7 / 15 / 111 |
- Gộp lô 5–8, giây hạ trung vị: Super Fighter não mới 15,5 (18 trận) so với não cũ 26,3 (11), p = 0,085; Dark Hero 81 (22) so với 87 (9), p = 0,71. **Sửa lại kết luận ở lô 7:** "Super Fighter nhanh hơn" chưa chắc.
- Món vàng sót sau khi boss gục: lô 7 trung bình 9,3, nửa đầu lô 8 12,8 món / 75, do giật qua lại ở ranh 2 ô (đã sửa, cụm 12:52 bắt đầu dùng; bộ thử `san_boss/thu_nhat.py`).

## LÔ 9 (13:02–13:20, não `1ceffab7` đóng băng ở `san_boss/ban_ghi/dong_bang_1ceffab7/`, commit 0ee0404)
**Từ 13:24: `1ceffab7` + bộ ô mới là MẶC ĐỊNH** (main quyết: BLUEE gục 0, dính 1 trong 12 trận). Dark Hero hoà 3 / 8 (gồm 2 trận ô cũ), đang chờ Codex review.
- **9a, bộ ô cũ, 2 trận** (`20261219_130313`, `130421`): Dark Hero hạ 2 / 2 (48,3 và 18,5 s).
- **9b, BỘ Ô MỚI, 10 trận:** hạ 7 / 10, BLUEE gục 0, dính 1. **Hoà 3 / 6 Dark Hero: `130544`, `131433`, `131718`** (131718 tới giây 90,4 mới nhốt được lần đầu).

| `20261219_…` | Boss | Hạ giây | Boss nhốt (giây) | BLUEE / xyztt dính | Bom phủ / sân trống / boss đánh được (s) |
|---|---|---|---|---|---|
| 130544 | DH | **hoà** | 9,0 16,5 39,4 | 0 / 0 | 9 / 7 / 112 |
| 130816 | SF | 10,5 | 3,4 6,5 9,5 | 0 / 0 | 0 / 0 / 3 |
| 130845 | DH | 112,8 | 10,5 11,5 20,1 21,7 112,0 | 0 / 0 | 5 / 6 / 101 |
| 131100 | DH | 57,8 | 7,5 12,6 13,6 21,9 56,9 | 0 / 0 | 2 / 2 / 47 |
| 131237 | DH | 19,5 | 5,8 9,8 12,8 14,2 18,2 | 0 / 0 | 0 / 0 / 11 |
| 131327 | SF | 11,0 | 3,7 6,7 10,2 | 0 / 0 | 0 / 2 / 4 |
| 131356 | SF | 16,3 | 9,3 12,4 15,5 | 0 / 0 | 0 / 1 / 9 |
| 131433 | DH | **hoà** | 11,9 24,8 33,2 103,5 | 0 / 0 | 9 / 7 / 108 |
| 131718 | DH | **hoà** | 90,4 | 1 / 0 | 11 / 8 / 111 |
| 131937 | SF | 15,5 | 2,1 11,4 15,0 | 0 / 0 | 2 / 2 / 7 |

| Cùng thước | `5ba59ccd`, bộ ô cũ (59 trận, lô 6–8) | `1ceffab7`, bộ ô mới (10 trận) |
|---|---|---|
| Gục / dính mỗi trận | 0 / 0,15 | 0 / 0,10 |
| Dark Hero hạ; trung vị giây hạ | 25 / 30; 67,6 | 3 / 6; 57,8 (p = 0,11 về tỉ lệ hạ, chưa chắc) |
| Super Fighter hạ; trung vị | 29 / 29; 16,9 | 4 / 4; 13,3 |
| Bom phủ boss / sân trống | 9 % / 15 % | 7 % / 7 % |
| Đinh bấm → nổ ngay → nhốt | 116 → 86 → 67 | 20 → **20** → 13 |
| Bóng điều khiển nổ → nhốt | 124 → 30 | 22 → 4 |
| Keo lên → boss dính | 116 → 39 | 20 → 2 |
- Bộ ô mới: mù Radar 0,65–1,12 s đầu trận, sau đó nhiều nhất 0,63 s; mỗi lần mở bảng V 0,22–0,32 s; Sâm ăn ở giây 0,46–0,85 (bộ ô cũ 0,18). Không dính lần nào lúc mở bảng.
- Phi tiêu: 10 trận ném 4 lần, bom nổ sau 0,18–0,27 s. Ít vì `duyet_no` coi bom nổ ngay (phát lại 130544: từ chối 234 / 234). Lò xo, Bóng tàng hình: 0 lần.
- Món vàng sót thật sau khi sửa đường nhặt (18 trận từ 12:52): trung bình 5,3, trung vị 3 / 75 (lô 7–8: 9–13). 2 trận còn sót 20 (125256, 130313) chưa rõ vì sao.

### Tổng 23 trận `1ceffab7` + bộ ô mới (13:05–14:48; lô 9 10 trận + 13 trận sau, trận bị cắt 13:30 không tính)

| | `1ceffab7` + ô mới, 23 trận | `5ba59ccd` + ô cũ, 59 trận |
|---|---|---|
| Dark Hero hạ | 6 / 10 | 25 / 30 |
| Super Fighter hạ | 13 / 13 | 29 / 29 |
| BLUEE gục / dính | 0 / 4 | 0 / 9 |

- 13 trận sau: Dark Hero 3 / 4 (31,0 · 39,2 · 43,3 s; hoà 132317), Super Fighter 9 / 9 trung vị 16,6 s; Đinh bấm 21, lên 20, nổ ngay 19, nhốt 16; Bóng điều khiển nổ 23, nhốt 1; Phi tiêu hầu như không ném.
- Dark Hero 6 / 10 so 25 / 30: mẫu nhỏ, hai bộ ô khác nhau, chưa kết luận được bản mới tệ hơn; cũng KHÔNG có bằng chứng nó tốt hơn. Đã ngừng săn bằng bản này.
- Vàng còn sót 5 s sau khi boss chết, 12 trận đo được từ 13:22: 7 · 0 · 1 · 2 · 2 · 5 · 4 · 2 · 2 · 0 · 0 · 8, trung bình 2,8 trên ~75 món (đường nhặt CŨ).
- Bảng V nuốt Space: 35 / 904 lệnh đặt của BLUEE, tất cả đúng lúc bảng V mở. HLM36: 8 lệnh trong các trận có Radar ở bảng V. Đã sửa ở `mon/bang_v.py` `noi_vong`, chưa đánh thật.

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

