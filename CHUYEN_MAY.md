# Chuyển sang máy Mac khác và TRAIN TIẾP (viết 15/12/2026)

Đọc file này trước tiên trên máy mới. Dựng máy theo [SETUP.md](SETUP.md); file này bổ sung phần chuyển file, trí nhớ
của Claude, và **đang train tới đâu, làm tiếp thế nào**.

## 1. Lấy tool (1 file zip qua drive – người dùng chọn, KHÔNG dùng GitHub)

File `~/Desktop/BomberTool_chuyen_may.zip` (máy cũ, ~1,2 GB) gồm `BomberTool/`, `SacNuocAutoClick/`, `SacNuocOnline.app`.
Đặt vào chỗ theo [SETUP.md](SETUP.md) phần 1 (2 thư mục vào thư mục nhà, game vào Applications), cài theo phần 2, rồi:
```
chmod 600 ~/BomberTool/treo/tai_khoan.json
```
| Thư mục | Ghi chú |
|---|---|
| `~/BomberTool` | tool mới. Có **`treo/tai_khoan.json` (mật khẩu nick)** – người dùng chọn gửi nguyên tool; đừng chia sẻ file zip. Có ảnh ghi `train/du_lieu/ghi` (~2 GB, 16 trận / 32 nick-trận 15/12) |
| `~/SacNuocAutoClick` | tool cũ: BomberTool vẫn dùng `key`, `macro.py`, `tao_phong_mau.npz`, app SacNuocTool. **Phải đúng tên và chỗ này** (đường dẫn ghi cứng) |

Không có trong zip: `.venv` cả 2 thư mục (tạo lại: SETUP.md mục 2.4); `bot2000/log` (18 GB, bỏ lại). Mỗi thư mục có sẵn
`.git` (lịch sử, commit đầu 15/12) – dùng `git diff` xem đã sửa gì; không bắt buộc.

## 2. Trí nhớ của Claude (cách trả lời, mục tiêu lâu dài)

Trí nhớ nằm ngoài thư mục tool, đã chép vào `claude_nho/`. Trên máy mới (thư mục theo đường dẫn, `/` đổi thành `-`):
```
D=~/.claude/projects/$(echo "$HOME/BomberTool" | tr '/' '-')/memory
mkdir -p "$D" && cp ~/BomberTool/claude_nho/*.md "$D/"
```
Lịch sử chat KHÔNG theo sang: mọi tiến độ đã ghi trong `train/DANG_LAM.md`, `train/tai_lieu/nhat_ky/` và các file .md.

## 3. Ảnh ghi trận

**Từ 16/12/2026: dữ liệu trận (`train/du_lieu/ghi`, `nd_bong`, `cache_mon`) nằm ở ổ ngoài Samsung T5 (`/Volumes/Samsung_T5/BomberTool/du_lieu/`, trên máy là symlink); cắm ổ trước khi chạy tool / phân tích, không nằm trong zip.** (GHI_CHU.md mục "Lưu ảnh")

Có sẵn trong zip (`train/du_lieu/ghi/`, ~14.800 file ảnh). Cần cho: `cong_cu/phat_lai.py`, `cong_cu/cham_diem.py` (bảng điểm cũ),
`cong_cu/do_co_che.py`, `kiem_tra/kiem_thoi_gian.py`. Bộ ảnh có đáp án: `train/kiem_tra/anh`.

## 4. Kiểm máy mới chạy đúng (không cần game)

```
cd ~/BomberTool/train && PY=~/SacNuocAutoClick/.venv/bin/python
$PY kiem_tra/kiem.py          # bảng đúng / thừa / sót không được TỆ ĐI so mốc (xem GHI_CHU.md); OpenCV báo WARN thiếu 11 mẫu vp_* / so_* là bình thường
$PY cong_cu/cham_diem.py      # (nếu đã giải nén ảnh ghi) viết lại tai_lieu/BANG_DIEM.md
```

## 5. Đang train tới đâu

**Đọc [train/DANG_LAM.md](train/DANG_LAM.md)**: bản hiện tại, điểm các bản, việc tiếp, lệnh chạy + PID, nhịp mỗi trận (file đó là nguồn
duy nhất, được cập nhật sau mỗi trận; không chép trạng thái vào đây). Sổ tay kỹ thuật: [train/GHI_CHU.md](train/GHI_CHU.md).
Mục tiêu lâu dài: bot **đánh người (PvP)**; tập từng kỹ năng: **NÉ** (đang làm) → NHẶT ĐỒ → GÂY DAME → Dark Hero / người.
Số đo game: [CO_CHE.md](CO_CHE.md).

## 6. Train tiếp trên máy mới – chỉ phần riêng của máy mới

1. Mở 2 tab game (`dylib/mo_game.sh`), đăng nhập **BLUEE** (nhân vật MxD) và **HLM36** (xHyo). Cả 2: chỉ đội **mũ đỏ
   Mũ Bóng Chày** + nhân vật cơ bản; ô vật phẩm bộ "darkhero" (ô 4 = **Kim thường**).
2. Lấy PID mới: `ps -axo pid,comm | grep SacNuocOnline`; sửa `TEN_PID` trong `train/chay.py` và mục 4 của `train/DANG_LAM.md`.
3. Mẫu tên bạn để mời qua TIN NHẮN (`train/mau/ten_ban_*.png`, `*__1200.png`) cắt trên máy cũ; nếu mời hỏng: cắt lại mẫu trên máy mới.
4. Hỏi người dùng rồi mới chạy trận (lệnh: `train/DANG_LAM.md` mục 4).

## 7. Việc còn lại

Việc tiếp của bot né: `train/DANG_LAM.md` mục 3. Việc dài hạn cần đo trong game (cần phòng ít máy): **đứng lệch nửa ô có dính dame
không** (người dùng: không dính, người giỏi đứng lệch 1/2, 1/4 ô), tốc độ đi chính xác, đẩy thùng, độ trễ phím, mảnh tia vỡ có dame
không; nhận máy / người (đang 25%); bị chặn 4 phía thì đẩy thùng (người dùng: đẩy được); nhận đồ rơi + biết món nào (kỹ năng 2).
