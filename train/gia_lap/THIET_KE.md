# Sân tập giả lập: thiết kế + danh sách phải ĐO TỪ GAME THẬT trước

15/12/2026 · game 2.9.6 · Thuyền chiến 15 (Đấu trường, 4 máy Siêu khó) · ảnh 800×632.

Người dùng chốt (15/12 đêm): **"phải lấy từ game thật trước rồi mới tạo sân tập, tự làm không giống thì train sai"**.
File game bị mã hoá (`train/du_lieu/game_goc/TOM_TAT.md`, không bẻ khoá), nên mọi luật phải đo trên ảnh ghi hoặc trong trận đo riêng.
**Chưa viết lõi giả lập.** Chỉ viết lõi khi các mục ĐO ở §2 đã đủ, và giả lập phải qua TIÊU CHÍ GIỐNG THẬT ở §4 thì mới dùng để train.

## 1. Hướng làm khi đủ số đo (để sau, ghi lại cho khỏi nghĩ lại)

- **Lõi**: chạy không cần màn hình, bước thời gian cố định 1/60 s, có seed để chạy lại ra đúng như cũ. Gồm lưới, khối, bóng, tia, đồ rơi, người chơi, máy. Mọi số lấy từ 1 file JSON thông số, sinh ra từ §2, không gán cứng trong code.
- **Nối với não mà KHÔNG sửa não**: `nao/nao.py` gọi hàm nhìn qua tên nhập vào module (`toi_o`, `cac_mu`, `bong_va_nuoc`, `ke_dich`, `khoi`, `bong_bong_xy`, `thanh_vat_pham`, `do_roi`, `lan_radar`; và `tim_bang` / `tim_kinh_soi` / `con_tro` trong `nao/kinh_soi.py`).
  Trong tiến trình giả lập, **thay các tên đó lúc chạy** bằng hàm đọc trạng thái giả lập. Đầu vào `a` là mảng 632×800 rỗng (não chỉ cắt lát `a` để lấy nền Radar).
  Giữ nguyên các hàm thuần như `keo_dai_tia`. Như vậy chạy đúng `NaoNe.buoc` thật, không cần dựng ảnh, và não nhanh hơn nhiều vì phần chậm (~46 ms/khung) là nhìn ảnh.
  Đổi lại, **không kiểm được lỗi nhận diện**. Bù bằng chế độ "nhiễu nhận diện" tuỳ chọn, tham số lấy từ thống kê thật:
  bóng sau buồm / cột buồm thấy muộn 1–3 s, bóng lego của BLUEE không thấy (0/38 khung), máy chỉ nhận 25–46% khung, mất mũi tên ở hàng 0–1, `p` nhấp nhô ±0,05–0,1 ô, khung 0,08–0,11 s.
- **Nhịp**: mỗi nick 1 `NaoNe`, gọi mỗi 0,08–0,11 s (phân bố khung thật); phím giữ / bấm áp vào nhân vật sau trễ `PHAN_HOI` (phải đo, §2 D6).
- **Cửa sổ XEM** (người dùng yêu cầu 15/12/2026 tối; chỉ mở khi người dùng tự bật, không đụng game / chuột / phím):
  vẽ bàn (ô, khối, thùng, đồ, bóng + đồng hồ nổ, tia, 2 nick, 4 máy); xem trận đang chạy ở tốc độ thật, xem lại trận đã
  chạy ngầm (nhất là trận chết); chạy chậm / dừng / tua từng khung; lớp phủ "não nghĩ gì": ô nguy hiểm + giờ nổ, đường
  định đi, ô đích, lý do việc (né / đặt / nhặt / chờ). Dùng cv2 (không có Pillow).
- Chạy song song bằng multiprocessing; ghi `quyet_dinh.txt` cùng dạng để `cong_cu/cham_diem.py` chấm như trận thật.

## 2. ĐO TỪ GAME THẬT TRƯỚC (đủ mọi thông số giả lập cần)

Độ chắc: **Chắc** = nhiều ca, khớp nhiều nguồn. **Vừa** = đo gián tiếp hoặc ít ca. **Chưa** = chưa có số, hoặc chỉ là đoán.
Cột "Đo nốt": **ẢNH** = làm được bằng script chỉ đọc trên 28 trận ảnh ghi (`train/du_lieu/ghi/*_tap_boss`); **TRẬN ĐO** = cần trận đo riêng (§5), chỉ chạy khi người dùng cho phép.

### A. Bàn Thuyền chiến 15

| # | Cần gì | Đã có | Nguồn | Độ chắc | Đo nốt |
|---|---|---|---|---|---|
| A1 | Bố cục đầu trận từng ô | Bảng §3 (đo hôm nay, 21 lượt + xem tay ảnh vùng tàu) | `do_anh/do_ban_do.py`, `do_anh/do_tau_som.py` | **Chắc** ở 183/195 ô; còn 4 ô dưới buồm / cột buồm + 8 ô ít phiếu | ẢNH: xem tay các ô ít phiếu ở khung đã có người rời đi |
| A2 | Bố cục có cố định không | Lệch ≤ 13 ô giữa 28 trận, đúng chỗ người đứng | thiết kế Claude 1.7, đo lại hôm nay | **Chắc** | – |
| A3 | Loại khối: vàng (V) / thùng X; cái nào vỡ, cái nào đẩy được | Màu đáy ô phân được V/X. Tia dừng ở khối, khối vỡ khi trúng; ≥ 100 s gần hết khối | CO_CHE.md | Vỡ: **Vừa**. Đẩy: **Chưa** | ẢNH: theo dõi từng ô V / X: có bị tia phá không, mất mấy lần trúng. TRẬN ĐO: đi vào thùng X giữ 2 s xem có đẩy |
| A4 | Vùng tàu: ô nào đi được, ô nào chặn tia | **Hôm nay**: tàu chỉ là hình vẽ đè lên các khối vàng. Đầu trận cả vùng (5..9, 3..6) là KHỐI (ảnh `214545_hlm36/0001.65`), lần đầu có người đứng ở đó đều ≥ 32 s (sau khi phá). Thân tàu (6,6) (7,6) (8,6): không ai từng đứng = không đi được. Phá xong thì (7,4) (7,5) đi được | `do_tau_som.py`, `do_spawn_tau_vuot.py` | Đi: **Chắc**. Ô dưới buồm có khối không: **Vừa**. Thân tàu chặn tia: **Chưa** | ẢNH: tìm tia đi ngang hàng 6 / dọc cột 6–8 qua thân tàu |
| A5 | Trụ đá | (1,1) (13,1) (1,11) (13,11): không đi, chặn tia, không vỡ | hang_so `TUONG_THUYEN` | **Chắc** | – |
| A6 | Điểm xuất phát | 8 điểm đối xứng: (1,5) (13,5) (4,7) (10,7) (2,12) (12,12) (5,0) (9,0). Nick mình đã ra ở 6 điểm đầu; (5,0) (9,0) thấy máy | `do_spawn_tau_vuot.py`, `ke_dich` khung đầu | **Vừa** (gán ngẫu nhiên?) | ẢNH: đếm 28 trận, ai ra ở đâu, có lặp mẫu không |
| A7 | Hàng 0–1 | Đi được (thanh trên chỉ che mũi tên); não cấm hàng 0–1 | nhin_ban, GHI_CHU | **Chắc** | – |

### B. Bóng

| # | Cần gì | Đã có | Nguồn | Độ chắc | Đo nốt |
|---|---|---|---|---|---|
| B1 | Giờ nổ | ~3,0 s. Từ lúc tool thấy: trung vị 2,75 s, 90% ≤ 3,01 s. Hôm nay đo vệt bóng ≥ 1 s: trung vị 2,82 s, 90% ≤ 2,95 s, 99% ≤ 3,38 s | CO_CHE.md, `do_toc_bong.py` | **Chắc** ±0,1 s. Độ lệch giữa các bóng: **Chưa** | TRẬN ĐO D-1: lệnh Space → khung đầu thấy bóng → khung đầu có nước, quay ≥ 30 khung/s |
| B2 | Số bóng cùng lúc | Đầu trận 2, tối đa 9 (+1 mỗi món Bom) | CHARACTERS.md (Siêu Lucy) | Mặc định: **Chắc**. +1 mỗi món: **Chưa** | TRẬN ĐO D-2: đặt 2 rồi 3 quả liền |
| B3 | Bóng chặn đường: chặn ai, lúc nào; chủ bóng đứng trên bóng mình | Bóng là vật cản (não coi vậy). Chủ có đi tiếp được khi còn đứng trên bóng không thì chưa biết | – | **Chưa** | TRẬN ĐO D-2 |
| B4 | Ô bóng rơi khi đang chạy | 4/9 lần BLUEE ghi lệch 1 ô (Space lúc đang chạy) | thiết kế Claude E1 | **Vừa** | ẢNH: so ô `dat_bong` với vệt bóng HLM36 (quả cầu) trong 0,6 s sau |
| B5 | Nổ dây chuyền: có, trễ bao nhiêu | Có (CO_CHE "kể cả dây chuyền"). Trễ chưa đo | CO_CHE.md | Có: **Chắc**. Trễ: **Chưa** | ẢNH: cặp bóng trong tầm nhau, so giờ thấy nước 2 ô gốc |
| B6 | Bóng bạn (HLM36 ↔ BLUEE) gây trúng | Có (BLUEE ăn tia bóng HLM36 45,79 s) | thiết kế Claude 1.1 | **Chắc** | – |

### C. Tia nước

| # | Cần gì | Đã có | Nguồn | Độ chắc | Đo nốt |
|---|---|---|---|---|---|
| C1 | Tia còn trên ô | Trung vị 0,48 s, 90% ≤ 0,64 s, có pha "vỡ mảnh băng" | CO_CHE.md | **Chắc** ±0,1 s | – |
| C2 | Tia gây dame suốt thời gian còn trên ô | Người dùng xác nhận là luật. Ca B: 4/6 đi vào tia đang hiện thì trúng | luật người dùng 12, 13b; CO_CHE.md | **Chắc** (luật). Pha mảnh tan còn dame không: **Chưa** | TRẬN ĐO D-4 |
| C3 | Tầm theo Sức nước, từng nấc | BLUEE 2 ô (Sức 2). HLM36 1 ô, có thể do nhân vật khác (Lucy thường). +1 ô mỗi bình Nước: chưa xác nhận | thiết kế Claude 1.3, codex_1 §1.3 | Nấc 2: **Vừa**. Nấc khác: **Chưa** | ẢNH: đo tầm mỗi bóng mình theo số Nước đã nhặt. TRẬN ĐO D-2: kiểm nhân vật từng nick trước |
| C4 | Tầm máy theo thời gian | 1–4 ô đầu trận; dài nhất 5 (≤ 20 s), 8, 9, 12, 14 = cả hàng từ ~50 s | CO_CHE.md | **Vừa** (gồm cả dây chuyền) | ẢNH: tầm từng bóng máy đơn lẻ (tay tia dừng ở ô trống) |
| C5 | Tia dừng ở đâu: khối (phá khối đầu), trụ, người, đồ, tàu | Dừng ở khối + phá khối. Đồ bị tia phá (Giày (3,10) mất lúc 31,07). Người / tàu: chưa | CO_CHE.md, thiết kế Claude 1.6 | Khối: **Chắc**. Còn lại: **Chưa** | ẢNH |
| C6 | Hai tia cùng phá 1 khối / tia qua khối vừa vỡ | – | – | **Chưa** | ẢNH (hiếm) |

### D. Di chuyển

| # | Cần gì | Đã có | Nguồn | Độ chắc | Đo nốt |
|---|---|---|---|---|---|
| D1 | Tốc độ ở Tốc 6 | **Hôm nay**: tốc tức thời khi đi thẳng đều, trung vị **5,0 ô/s** ở CẢ HAI nick (BLUEE 1.167 mẫu: 10–90% 4,2–6,5; HLM36 919 mẫu: 4,1–6,5). Số cũ "HLM36 6,5 ô/s" chỉ là đoạn ngắn | `do_toc_bong.py`, CO_CHE.md | **Vừa** (mũi tên nhấp nhô, khung ~0,1 s) | TRẬN ĐO D-1: giữ phím 1 / 2 / 3 s |
| D2 | Tốc theo từng nấc Giày (6 → 10) | – | – | **Chưa** | TRẬN ĐO D-2: nhặt từng Giày rồi đo lại D1 |
| D3 | Tốc khi có huy hiệu S / cưỡi thú | S: 0,153–0,167 s/ô (~6,3 ô/s). Đĩa bay: 0,57 s/ô (1,76 ô/s) | thiết kế Claude 1.2, codex_1 §1.3 | **Vừa** | ẢNH thêm ca |
| D4 | Quán tính: còn trôi bao xa sau khi thả phím | **Hôm nay** (50 lần dừng, lẫn trễ tool): đứng yên lệch tâm ô đích trung vị 0,35 ô, 75% ≤ 0,65, 90% ≤ 1,05; từ khung thả tới lúc đứng 0,08 s (90% ≤ 0,24 s) | `do_dung_lech.py` | **Chưa tách được** game trôi hay tool thả muộn | TRẬN ĐO D-1 (bắt buộc) |
| D5 | Căn góc khi rẽ lệch trục (game tự trượt vào làn?) | Có trượt 0,8 ô khi rẽ gấp (phân tích), cơ chế chưa rõ | thiết kế Claude B4 | **Chưa** | TRẬN ĐO D-1 |
| D6 | Trễ từ lúc gửi phím tới lúc nhúc nhích | Giả định `PHAN_HOI` 0,1 s | hang_so | **Chưa** | TRẬN ĐO D-1 (ghi giờ gửi phím + quay nhanh) |
| D7 | Mốc vị trí `toi_o` so với thân | Đứng yên giữa ô: x = k + 0,52–0,55, y = k + 0,40–0,53 (điểm xuất phát) | `do_ban_do.py` (khung đầu) | **Chắc** | – |
| D8 | Đi vào ô đồ hại / thú cưỡi | Đĩa bay làm chậm ~3 lần, trúng tia thì rơi khỏi thú (mất "mạng phụ") | thiết kế Claude 1.2 | **Vừa** | ẢNH |

### E. Trúng tia (hitbox), bị nhốt, được cứu

| # | Cần gì | Đã có | Nguồn | Độ chắc | Đo nốt |
|---|---|---|---|---|---|
| E1 | Trúng theo vị trí thân (đứng lệch) | Theo luật người dùng: đứng nửa ô (vắt 2 ô) thì tia ở 1 trong 2 ô KHÔNG trúng. Ảnh: A 1 trúng / 1 không / 2 chưa chắc; C 0/8 trúng; B trúng khi tâm vào sâu 0,10–0,20 ô | CO_CHE.md mục "Luật trúng tia", luật người dùng 13a | Luật: **Chắc**. Ngưỡng (bao nhiêu % thân): **Chưa** | TRẬN ĐO D-4 (như CO_CHE đề xuất) |
| E2 | Bọt nhốt: vỡ (chết) sau bao lâu | ~1,7 s (ghi chú hang_so `NHOT_BEN`) | hang_so | **Vừa** | ẢNH: bb > 0,3 tới lúc mất dấu, trên các lần chết |
| E3 | Kim | 1 cây / trận, thoát ngay | ITEMS.md | **Chắc** | – |
| E4 | Khiên tự động | AUTO ×2 (+ khiên đôi ×1), bật 3 s khi sắp bị nhốt, để lại huy hiệu S 4–12 s, có S chạy nhanh hơn | ITEMS.md, thiết kế Claude 1.2 | **Vừa** | ẢNH: đếm số lần / trận |
| E5 | Pet cứu | Bọt 0,1–0,3 s → cầu vàng + tim. Số lần / trận, điều kiện: chưa biết | thiết kế Claude 1.2 | **Chưa** (luật) | Hỏi người dùng pet nào, cứu mấy lần |
| E6 | Người / máy chạm bọt | – (Boom gốc: bạn chạm thì cứu, địch chạm thì nổ) | – | **Chưa** | TRẬN ĐO hoặc hỏi người dùng |
| E7 | Mốc so sánh | 17 lần trúng / 364 s sống = 1 lần / 21 s; **trúng lần đầu trung bình 46,2 s**; 13 lần được cứu (Kim 4, khiên tự động 4, pet 4, thú 1) | thiết kế Claude 1.1 (4 lượt nhin7) | **Vừa** (4 lượt) | ẢNH: mở rộng ra các trận nhin2–nhin6 |

### F. Đồ rơi

| # | Cần gì | Đã có | Nguồn | Độ chắc | Đo nốt |
|---|---|---|---|---|---|
| F1 | Tỷ lệ khối vỡ ra đồ, theo loại V / X | – | – | **Chưa** | ẢNH: script ghép "ô khối → sàn" (khoi theo thời gian) với `do_roi` + mẫu đồ khác trong 1 s sau. Có thể làm ngay |
| F2 | Danh sách loại + tỷ lệ từng loại | Tốt: Giày, Bom, Nước. Khác: đĩa bay, găng đỏ, phi tiêu đỏ, đồng xu bạc, rùa / ếch xanh, nhím tím đầu lâu, quạt, mặt quỷ tím | ITEMS.md, CO_CHE.md, thiết kế Claude 1.6 | Loại: **Vừa**. Tỷ lệ: **Chưa** | ẢNH (cần mẫu đồ khác, đợt 0b thiết kế Claude) |
| F3 | Đồ đặt sẵn trong khối hay ngẫu nhiên lúc vỡ | Kính soi thấy đồ trên khối còn nguyên, rồi rơi đúng chỗ (BLUEE 20,67–21,29 s) → đặt sẵn từ đầu | codex_1 §1.2 | **Vừa** | ẢNH: lần soi khác |
| F4 | Đồ bị tia phá; máy nhặt đồ | Tia phá đồ: có. Máy nhặt: suy từ tầm máy tăng | thiết kế Claude 1.6, CO_CHE.md | **Vừa** | ẢNH |
| F5 | Hiệu ứng khi nhặt (Bom +1, Nước +1 ô, Giày +? ô/s) | – | – | **Chưa** | TRẬN ĐO D-2 |

### G. Máy Siêu khó

| # | Cần gì | Đã có | Nguồn | Độ chắc | Đo nốt |
|---|---|---|---|---|---|
| G1 | Nhịp đặt bóng | **Hôm nay**: vệt bóng ≥ 1 s thấy trên cả bàn (gồm bóng HLM36, thiếu bóng lego BLUEE): ~32 quả / 30 s đầu trận, 25 (30–60 s), 22 (60–90 s), 10 (90–120 s), ~0 sau 120 s (lẫn yếu tố nick mình chết) | `do_toc_bong.py` | **Vừa** | ẢNH: tách bóng máy (trừ bóng nick mình theo `dat_bong`) |
| G2 | Tốc máy, cách đuổi người, cách chọn ô đặt, cách né | Cực khó né ~2 ô / 0,3 s. Siêu khó: chưa. `ke_dich` chỉ nhận 25–46% khung → chưa theo vết được | BOTS.md | **Chưa** | ẢNH cần nhận máy tốt hơn (mẫu thân 4 máy). TRẬN ĐO D-5 |
| G3 | Máy có khiên / kim không, chết sau mấy dame | Thường 1 dame, Cực khó 4–6. Siêu khó: chưa biết | BOTS.md | **Chưa** | Hỏi người dùng / TRẬN ĐO D-5 |
| G4 | Máy giết nhau, máy trúng bóng máy | – | – | **Chưa** | ẢNH |
| G5 | Tầm máy tăng theo thời gian | Như C4 | CO_CHE.md | **Vừa** | – |

### H. Trận, HUD, nhịp tool

| # | Cần gì | Đã có | Độ chắc |
|---|---|---|---|
| H1 | Thời gian trận | Đồng hồ "GIỚI HẠN 02:59"; trận ghi kéo dài 120–171 s | **Chắc** (giới hạn). Luật kết thúc sớm: **Chưa** |
| H2 | Đồ mang vào | Kim ×1 (ô 4), Radar ×6 (30 s / lần), Kính soi ×1 (chỉ BLUEE, bán kính 2 ô, 12 s), khiên tự động, ô 6 Bóng điều khiển ×3 | **Chắc** |
| H3 | Nhịp khung của tool | **Hôm nay**: trung vị 0,08 s, 90% ≤ 0,11 s (26 lượt); nhin7 0,106–0,112 s | **Chắc** |

## 3. Bố cục Thuyền chiến 15 lúc đầu trận (đo 15/12/2026)

Có 21 lượt bản đồ đầu trận đúng (bỏ 5 trận sáng lệch 44–105 ô). Lấy `khoi()` ở khung 1,4–2,6 s, bỏ ô quanh người, rồi bỏ phiếu.
Ô quanh điểm xuất phát lấy theo điểm xuất phát (người đứng được thì là sàn). Bàn **đối xứng trái–phải** qua cột 7: mọi hàng đều khớp, trừ 2 ô suy theo đối xứng.

Ký hiệu: `V` khối vàng · `X` thùng gỗ chữ X · `.` sàn · `T` trụ đá · `B` thân tàu (không đi được, chặn tia hay không thì chưa biết) ·
`v` khối nằm dưới buồm / chân cột buồm (bị che, suy là khối) · `*` điểm xuất phát (sàn).

```
     cột 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4
hàng  0    V X V V . * . V . * . V V X V
      1    V T V . X X X . X X X . V T V
      2    V V . X . V . X . V . X . V V
      3    V . X . V V V V V V V . X . V
      4    V . X V V V V v V V V V X . V
      5    V * X . V V v v v V V . X * V
      6    V . X V V V B B B V V V X . V
      7    V V . X * V V V V V * X . V V
      8    V V V . X V V V V V X . V V V
      9    V V V V . X . V . X . V V V V
     10    V X . V V . X X X . V V . X V
     11    V T . V V V . . . V V V . T V
     12    V . * V V V V V V V V V * . V
```

- Đếm: 104 V + 4 v + 30 X = **138 khối**; 42 ô sàn + 8 điểm xuất phát; 4 trụ; 3 ô thân tàu. Đối xứng trái–phải đúng 100%.
- `khoi()` của não xoá cả vùng (5..9, 3..6), vì vậy vùng tàu lấy từ ảnh xem tay (`214545_hlm36/0001.65`, chữ "ĐẤU" che một phần) và từ giờ có người đứng lần đầu (`do_tau_som.py`).
- Ô ít phiếu (cần xem tay): (5,0) (9,0) (máy xuất phát, suy là sàn theo đối xứng), (1,4) (13,4) (phiếu khối 0,2–0,3), (4,6) (10,6) (phiếu 0,5–0,7, xếp V), (2,12) (12,12) (điểm xuất phát nick), 4 ô `v`.
- Phân V / X theo màu dải đáy ô (CO_CHE.md); ô bị người đứng che có thể sai loại. Chưa biết V và X khác nhau về luật gì (A3).

## 4. Tiêu chí giống thật (qua hết mới dùng giả lập để train)

Kiểm theo 3 tầng. Qua tầng 1–2 mới được dùng để **kiểm hồi quy né** (bản sửa có làm tệ đi không). Qua cả tầng 3 mới được dùng để **train hoặc chỉnh tham số theo điểm**.

**Tầng 1. Từng luật, so với số đo §2** (`gia_lap/hieu_chinh.py` sau này, in bảng sai lệch):
| Luật | Ngưỡng |
|---|---|
| Bố cục | 0 ô khác §3 (sau khi xem tay hết ô `?`) |
| Giờ nổ | Trung vị lệch < 0,05 s, 90% lệch < 0,1 s; cùng cách đo "từ lúc thấy" như B1 |
| Tia còn trên ô | Trung vị lệch < 0,05 s, 90% < 0,1 s |
| Tầm theo nấc | Đúng 100% các ca đo (C3) |
| Tốc từng nấc | Trung vị lệch < 5% (D1, D2) |
| Trôi sau thả phím, căn góc | Trung vị lệch < 0,1 ô, 90% < 0,15 ô (D4, D5) |
| Hitbox | Khớp ≥ 16/18 ca bảng CO_CHE (ca chắc phải khớp hết) + ca TRẬN ĐO D-4 |

**Tầng 2. Phát lại từng tình huống (đơn vị: khoảng 3 s)**: lấy trạng thái thật ở mốc t (vị trí 2 nick, bóng + t0, khối, nước), áp đúng chuỗi phím đã gửi, chạy 1–3 s rồi so với ảnh ghi.
- Vị trí nick sau 1 s: lệch trung vị < 0,2 ô, 90% < 0,3 ô.
- Ô có tia: đúng ≥ 98% ô, giờ nổ lệch < 0,1 s.
- Trúng / không trúng: khớp ≥ 95% các ca có tia chạm thân.
- **Thiếu dữ liệu**: `quyet_dinh.txt` không ghi phím giữ (`huong`), cũng không ghi giờ gửi phím. Chỉ suy được từ `duong`, mà `_huong_di` còn căn trục, nhả 1 khung. **Đề xuất**: `tran.py` ghi thêm `"huong"` và giờ gửi phím vào dòng JSON mỗi khung. Đây là việc của agent code, cần người dùng duyệt.

**Tầng 3. Cả trận, theo thống kê** (não nhin7 chạy ≥ 100 trận giả lập, so với các trận thật cùng bản):
- Máy: số bóng / 30 s theo từng đoạn thời gian lệch ±20% (G1). Phân bố khoảng cách máy–mình (khi đã nhận máy được) khớp.
- Não: trúng lần đầu, trung vị trong ±30% của thật (thật 46 s, cần ≥ 10 lượt thật). `dat` / phút, `yen`, `dung`, `nhat` lệch ±30%.
- Kiểu chết: các kiểu thật (trượt / rẽ muộn vào tia, nhốt sau khi hết Kim) phải xuất hiện với tỷ lệ cùng bậc. Giả lập mà "dễ hơn" thì vô dụng.

## 5. Trận đo riêng đề xuất (KHÔNG tự chạy; cần người dùng cho phép, dùng 1 nick, không máy nếu được)

Mỗi trận đo cần một **tool chụp nhanh**: chỉ chụp cửa sổ, ≥ 30 khung/s, không chạy não. Mỗi khung ghi kèm giờ gửi phím. Phím gửi bằng `postToPid` như tool hiện có.
- **D-1 Đi lại** (Thuyền chiến 15, đứng hàng 7–8 hoặc hành lang dài nhất):
  - Giữ phím 0,1 / 0,2 / 0,5 / 1 / 2 s, mỗi mức ×5: tốc, trễ bắt đầu, quãng trôi sau thả (D1, D4, D6).
  - Rẽ khi lệch trục 0,1 / 0,2 / 0,3 / 0,45 ô (D5).
  - Đặt 1 bóng: giờ nổ từ lúc nhấn Space (B1).
- **D-2 Chỉ số + nhặt**: kiểm tên nhân vật của từng nick ở phòng chờ.
  - Đặt 1 bóng ở ô thoáng, đếm tầm (C3). Đặt liền 3 quả (B2). Đứng trên bóng mình rồi đi ra (B3).
  - Nhặt Nước / Bom / Giày rồi đo lại tầm, số bóng, tốc (D2, F5).
- **D-4 Hitbox + dame tia**: theo đề xuất trong CO_CHE.md.
  - Dừng ≥ 1 s cách ranh ±2 / 4 / 6 / 8 / 12 px, cả ngang lẫn dọc. Bước vào tia sau khi tia hiện 0,1 / 0,2 / 0,3 s và lúc tia đang tan (C2, E1).
  - Nên **gỡ khiên tự động / pet** cho trận này. Phải hỏi người dùng (đổi trang bị).
- **D-5 Máy Siêu khó**: phòng 1 máy, mình đứng chỗ an toàn ở xa. Ghi vết máy: tốc, khoảng cách đặt bóng, phản ứng khi có bóng (G2, G3). Cần nhận thân máy tốt hơn `ke_dich`.

Làm được ngay **không cần game**, bằng script chỉ đọc trên ảnh ghi: A1 (xem tay ô `?`), A3 (khối nào vỡ), A4 (tia qua thân tàu), A6, B4, B5, C3 (tầm theo số Nước nhặt), C4, C5, E2, E4, E7 mở rộng, F1–F4, G1 (tách bóng máy), G4.

## 6. Script đo (chỉ đọc, `train/gia_lap/do_anh/`)

| Script | Đo |
|---|---|
| `do_ban_do.py` | Bố cục đầu trận (§3), bỏ phiếu `khoi()` qua các trận |
| `do_spawn_tau_vuot.py` | Điểm xuất phát, số lần đứng từng ô vùng tàu, tốc đoạn thẳng |
| `do_toc_bong.py` | Tốc tức thời, vệt bóng theo 30 s, độ dài vệt bóng (B1, D1, G1) |
| `do_dung_lech.py` | Dừng lệch tâm ô đích sau khi thả phím (D4) |
| `do_tau_som.py` | Giờ lần đầu có người đứng ở từng ô vùng tàu (A4) |

Chạy: `~/SacNuocAutoClick/.venv/bin/python train/gia_lap/do_anh/<file>.py` (đọc `train/du_lieu/ghi/`, bỏ 5 trận sáng có bản đồ lệch).
