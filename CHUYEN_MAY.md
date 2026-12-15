# Chuyển sang máy Mac khác và TRAIN TIẾP (viết 15/12/2026)

Đọc file này trước tiên trên máy mới. Dựng máy theo [SETUP.md](SETUP.md); file này bổ sung phần git, trí nhớ của
Claude, ảnh ghi, và **đang train tới đâu, làm tiếp thế nào**.

## 1. Lấy code (2 repo git, private)

| Repo | Đặt ở | Ghi chú |
|---|---|---|
| BomberTool | `~/BomberTool` | tool mới (tool này) |
| SacNuocAutoClick | `~/SacNuocAutoClick` | tool cũ: BomberTool vẫn dùng `key`, `macro.py`, `tao_phong_mau.npz`, app SacNuocTool. **Phải đúng tên và chỗ này** (đường dẫn ghi cứng) |

```
cd ~ && git clone <link BomberTool> BomberTool && git clone <link SacNuocAutoClick> SacNuocAutoClick
```
- **`treo/tai_khoan.json` (mật khẩu nick) CÓ trong git** – người dùng chọn 15/12/2026 để chuyển nguyên tool. Repo phải
  **Private**. Clone xong: `chmod 600 ~/BomberTool/treo/tai_khoan.json`. Vẫn không ghi mật khẩu vào .md / log.

Không có trong git (tự làm lại): `.venv` cả 2 thư mục (SETUP.md mục 2.4); log; ảnh ghi trận (mục 3).

## 2. Trí nhớ của Claude (cách trả lời, mục tiêu lâu dài)

Trí nhớ nằm ngoài repo, đã chép vào `claude_nho/`. Trên máy mới (thư mục theo đường dẫn repo, `/` đổi thành `-`):
```
D=~/.claude/projects/$(echo "$HOME/BomberTool" | tr '/' '-')/memory
mkdir -p "$D" && cp ~/BomberTool/claude_nho/*.md "$D/"
```
Lịch sử chat KHÔNG theo sang: mọi tiến độ đã ghi trong `darkhero/qua_trinh/` và các file .md.

## 3. Ảnh ghi trận Dark Hero / tập né (không có trong git)

Người dùng chép tay qua drive file `BomberTool_darkhero_ghi_20261215.tar` (~1 GB, 30 thư mục trận 15/12). Trên máy mới:
```
cd ~/BomberTool/darkhero && tar -xf ~/Downloads/BomberTool_darkhero_ghi_20261215.tar   # ra darkhero/ghi/
```
Cần cho: `phat_lai.py`, `cham_diem.py` (bảng điểm cũ), `do_co_che.py`, `kiem_tra/kiem_thoi_gian.py`. Bộ 20 ảnh kiểm tra
có đáp án (`darkhero/kiem_tra/anh`) đã nằm trong git. `bot2000/log` (18 GB) bỏ lại.

## 4. Kiểm máy mới chạy đúng (không cần game)

```
cd ~/BomberTool/darkhero && PY=~/SacNuocAutoClick/.venv/bin/python
$PY kiem_tra/kiem.py          # phải ra "=" ở mọi dòng so mốc (bóng 52/1/2, nước 165/2/1, mình 20/0/0 ...)
$PY cham_diem.py              # (nếu đã giải nén ảnh ghi) viết lại BANG_DIEM.md
```

## 5. Đang train tới đâu (15/12/2026 chiều)

- Mục tiêu lâu dài: bot **đánh người (PvP)**; tập từng kỹ năng: **NÉ** (đang làm) → NHẶT ĐỒ (giày, bom, nước; tránh đồ
  bất lợi) → GÂY DAME → … rồi mới đánh Dark Hero / người.
- Code né: `darkhero/` (xem [darkhero/GHI_CHU.md](darkhero/GHI_CHU.md) – bảng file + quy trình kiểm sau mỗi lần sửa).
  Bản hiện tại `PHIEN_BAN = "nhin2"` (nhìn bóng / nước mới + `BUOC` 0,5 s): **CHƯA chạy trận thật nào**.
- Số đo game: [CO_CHE.md](CO_CHE.md). Nhật ký chi tiết + việc còn lại: `darkhero/qua_trinh/20261215_sang.md` (đọc mục
  cuối "Chiều 15/12 – đã làm").

## 6. Train tiếp – từng bước

1. Mở 2 tab game (`dylib/mo_game.sh`), đăng nhập **BLUEE** (nhân vật MxD) và **HLM36** (xHyo). Cả 2: chỉ đội **mũ đỏ
   Mũ Bóng Chày** + nhân vật cơ bản (người dùng đã tháo hết đồ khác); ô vật phẩm bộ "darkhero" (ô 4 = **Kim thường**).
2. Lấy PID mới: `ps -axo pid,comm | grep SacNuocOnline`; sửa `TEN_PID` cuối `darkhero/dh.py` (đang là
   `{17848: "bluee", 63626: "hlm36"}` của máy cũ).
3. Người dùng dựng phòng **Đấu trường** bằng HLM36 làm chủ: map **Thuyền chiến 15**, thêm 4 máy **Siêu khó** (ô dưới
   (75|181|287|395, 318); LEVEL lên 2 lần ở (x+32, 307)). BLUEE ở sảnh (tool tự mời qua bảng TIN NHẮN – mẫu tên bạn
   `darkhero/mau/ten_ban_*.png` cắt trên máy cũ; nếu mời hỏng: cắt lại mẫu trên máy mới).
4. Hỏi người dùng rồi mới chạy (nền):
   `cd ~/SacNuocAutoClick && .venv/bin/python ~/BomberTool/darkhero/dh.py tap <PID_HLM36> <PID_BLUEE> --mot`
   (chủ phòng đứng trước). Hết trận nick khách ra sảnh, tool dừng.
5. Sau MỖI trận (nhịp người dùng chốt): `cham_diem.py` → 2 agent phân tích (mỗi agent 1 nick, chỉ đọc, ghi
   `darkhero/phan_tich/<nick>.md`) → sửa code → `kiem_tra/kiem.py` không TỆ ĐI → đổi `PHIEN_BAN` → trận tiếp.

## 7. Việc còn lại (theo thứ tự đề xuất)

1. Chạy trận thật bản `nhin2`, so bảng điểm với bản cũ (điểm trung bình bản cũ 21 trận: xem `BANG_DIEM.md`).
2. Đo TRONG GAME (cần phòng ít máy): **đứng lệch nửa ô có dính dame không** (người dùng: không dính, người giỏi đứng
   lệch 1/2, 1/4 ô), tốc độ đi chính xác, đẩy thùng, độ trễ phím, mảnh tia vỡ có dame không.
3. Nhận máy / người (đang 25%): tên chữ đỏ bán trong suốt; hướng: tên + khác ảnh nền, hoặc bộ nhận diện học từ ảnh ghi.
4. Bị chặn 4 phía: đẩy thùng (người dùng: đẩy được). Nhận đồ rơi + biết món nào (kỹ năng 2).
