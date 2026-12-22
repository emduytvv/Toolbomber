# Lộ trình train bot (người dùng chốt; sửa file này khi người dùng đổi ý)

Mục tiêu cuối: bot **đánh người (PvP)**, không chỉ boss Dark Hero. Thiết kế chung, không gắn cứng 1 map:
nhìn bàn → mô hình nguy hiểm → chọn việc (né / nhặt / dùng món / đánh) → bấm.
**Tập từng kỹ năng, xong cái này mới sang cái sau** (kỹ năng trước luôn giữ trong não, kỹ năng sau xếp ưu tiên thấp hơn).
**Tư duy trước, train sau** (người dùng 15/12/2026 tối): mỗi chặng (hoặc khi đổi cách làm giữa chừng) phải có tư duy
chơi trước (hỏi người dùng hoặc 1 Claude + 2 Codex phân tích rồi tổng hợp, người dùng duyệt) ghi ở
[tai_lieu/TU_DUY_CHOI.md](tai_lieu/TU_DUY_CHOI.md), rồi mới sửa code / chạy trận.
Trạng thái từng ngày: [DANG_LAM.md](DANG_LAM.md). Điểm: [tai_lieu/BANG_DIEM.md](tai_lieu/BANG_DIEM.md).

**ĐÍCH TẠM (người dùng 18/12/2026, NGUOI_DUNG_CHOT 51): HẠ 2 BOSS DARK HERO + SUPER FIGHTER (Chiến binh truyền thuyết) TRƯỚC**, đích xa vẫn PvP như người pro. Nhìn bàn chuyển dần sang ĐỌC BỘ NHỚ (chỉ đọc): `../Bot_auto/bo_nho/GHI_CHU.md`.

## Các chặng

| # | Kỹ năng | Trạng thái | Xong khi (đề xuất, người dùng chốt lại) |
|---|---|---|---|
| 1 | **NÉ + DI CHUYỂN** | **đang làm** (từ 15/12; bản nhin7) | **cả 2 nick sống hết trận 10/10 trận** (người dùng chốt 15/12: máy là dễ nhất, Dark Hero / người còn khó hơn), 4 máy Siêu khó, Thuyền chiến 15, **không khiên** |
| 2 | **FARM / NHẶT ĐỒ** | làm song song từ 15/12 tối (người dùng) | mỗi trận phá thùng + nhặt ≥ N món (Giày / Bom / Nước), không chết vì bóng mình |
| 3 | **DÙNG ITEM** + **GÂY DAME** (song song, người dùng chốt 15/12) | chưa | item: dùng đúng lúc từng món qua bảng V, không phí; dame: nhốt / hạ được máy Siêu khó |
| 4 | **Dark Hero** | chưa (mới né + ghi hình) | sống hết trận + gây dame boss |
| 5 | **PvP (người)** | chưa | thắng người chơi thật |

### 1. Né + di chuyển (đang làm)
- Di chuyển chủ động, liên tục quanh ô an toàn, không đứng im (đứng im sau này dễ bị người kill).
- Canh giờ nổ từng bom; vùng chưa tới giờ nổ được đi xuyên khi cần (không bắt buộc). Ô chỉ có làn Radar / bom ẩn: luôn cấm.
- **Không dùng khiên nào** (15/12 tối: "tập trung vào né, move, farm đồ trước"): công tắc `DUNG_KHIEN` tắt, não chỉ ghi
  `lẽ ra khiên` để đếm. Kim (thoát khi bị nhốt) và Radar vẫn dùng.
- Đo: `song`, `ket`, `dung`, `yen`, `le_ra_khien`, `chet_vi` (`cong_cu/cham_diem.py`).

### 2. Farm / nhặt đồ
- Đặt bóng phá thùng song song với né. **Chỉ nhặt 3 món: NƯỚC (bình thuốc xanh, tầm), BOM (bóng xanh có mắt, thêm bóng),
  GIÀY (giày trượt đỏ, tốc độ)** (mẫu `mau/do_{nuoc,bom,giay}.png`). **Mọi món rơi khác coi là HẠI: không nhặt, đi né ô
  đó** (rùa, nhím, phi tiêu, quạt… – người dùng chốt 15/12 tối). **Không đẩy thùng.**
- Kính soi ngay đầu trận (và khi hết hiệu lực) để biết thùng nào có đồ (HLM36 không có Kính soi).
- Đo: `dat`, `nhat`, `tu` (chết / nhốt vì bóng mình). Còn thiếu: đọc đồ trong thùng khi Kính soi bật.

### Việc nền (làm song song, trước chặng 3b): nhận diện bằng model học từ ảnh ghi
- Nhận diện hiện ≥ 97% cho mình / bóng / nước / thùng (bộ 47 ảnh), nhưng **máy / người chỉ ~25–46%** → chặng gây dame
  cần cái này. Cách làm: (1) nới bộ kiểm `kiem_tra/` lên vài trăm ảnh (tool đoán trước, người / AI sửa nhãn); (2) train
  model nhận vật nhỏ (máy / người / đồ rơi) từ ảnh `du_lieu/ghi/`; đích ≥ 95%. Thứ bị che (buồm, mũ) vẫn để thuật toán suy.
- Ảnh trận là dữ liệu train: **giữ lại `du_lieu/ghi/`** (ngoài git, chép lên Drive khi chuyển máy).

### 3a. Dùng item (sau khi né + farm ổn; song song với 3b)
- Dùng item qua **V (full item)**: không đổi ô 1–6, không gán cứng món vào phím (người dùng đổi ô tuỳ lúc).
- Món trong bộ "darkhero": Radar, Khiên Plus, Khiên, Kim thường (Kim Plus không dùng được trong trận), Đinh, Bóng điều
  khiển, Khiên đội, Nhân sâm, Kính soi (BLUEE). Chi tiết: [../ITEMS.md](../ITEMS.md), [../TUI_DO.md](../TUI_DO.md).
- Khiên bật lại ở chặng này (`DUNG_KHIEN=1`) khi người dùng bảo.

### 3b. Gây dame (song song với 3a)
- Đặt bóng nhốt đối thủ, Đinh, Bóng điều khiển; tập với máy Siêu khó. Cần nhận máy / người tốt hơn (`ke_dich` đang ~25%).

### 4–5. Dark Hero, PvP
- Map Dark Hero: [../DARK_HERO.md](../DARK_HERO.md). Gặp boss lần đầu: chỉ né + ghi hình.

## Luật chung (mọi chặng)
- Chạy trận thật: hỏi người dùng trước (người dùng đã cho "train tiếp" thì cứ chạy theo nhịp mỗi trận).
- Mua đồ chỉ bằng vàng; túi đồ không bao giờ bấm XÓA; TRANG BỊ / kéo thả phải hỏi trước ([../CLAUDE.md](../CLAUDE.md)).
- Mỗi thay đổi não có công tắc env trong `chung/hang_so.py` ("0" = tắt) để lùi được.
