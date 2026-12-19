# Bot_auto · Đang ở đâu (đọc file này TRƯỚC khi làm tiếp)

Cập nhật: 19/12/2026 ~07:00. File này chỉ giữ TRẠNG THÁI HIỆN TẠI, ngắn; xong việc thì sửa lại, chuyện cũ chuyển sang [NHAT_KY.md](NHAT_KY.md).
Luật người dùng chốt: [CHOT.md](CHOT.md). Mục 2 có quyền chủ động làm tiếp.

## Tóm tắt
| Phần | Thư mục | Trạng thái |
|---|---|---|
| Đọc bộ nhớ | `bo_nho/` | XONG, chỉ đọc |
| Não né + farm | `nao/` | XONG, **BẢN KHOÁ** (10 trận 0 dính, commit `1ed8d52`); 19/12 sửa 1 dòng `nguy.py` (thùng bị 2 quả với tới), chưa đánh lại chuỗi |
| Tìm boss 2 nick | `san_boss/` | XONG: ~1,7 s / vòng, 54 vòng liền không hỏng; gặp boss ~12 % số lần vào; có nhặt map thưởng (`nhat_thuong.py`) |
| Não săn boss | `nao_boss/` | **CHẠY TỐT**, bản `0f53171b189a`. Lô 2 + 3: hạ 14 / 15 (Super Fighter 11 / 11, Dark Hero 3 / 4), BLUEE ~1 triệu vàng / giờ. Bản mới viết ở `nao_boss_moi/` |
| Não chuyên nghiệp | `nao_pro/` | BƯỚC 1 (múa bom + nối sát nút): 8 trận, nhốt máy nhiều nhưng còn dính 4; đang sửa theo Codex, kế tiếp lô 4 trận |

## Nick (PID đổi khi mở lại game)
| Nick | Việc | PID | Ghi nhớ |
|---|---|---|---|
| BLUEE (tên trận `MxD`) | đánh boss | 26282 | Siêu Lucy, pet Thủy Long; 8 ô: Radar, Keo, Đinh, Kim, Sâm, Bóng điều khiển, Khiên đội, Khiên |
| xyztt | đi cùng, chỉ né | 54943 | Lucy, pet Cún Mali (không phải Thủy Long), không Radar; Rương Hero để nguyên, không mở |
| HLM36 (`xHyo`) | não chuyên nghiệp | 64142 | 8 ô: Radar, Khoan, Khiên, Kim, Phi tiêu, Bóng điều khiển, Đinh, Sâm; 1.077 Radar, 1.172 Khoan |

## Việc tiếp theo
**Não săn boss** (tư duy: [tai_lieu/thiet_ke/nao_san_boss.md](tai_lieu/thiet_ke/nao_san_boss.md), số đo: [bo_nho/BOSS.md](bo_nho/BOSS.md))
1. **Đang săn lô 4 = 20 trận** bằng bản `0f53171b189a` (lấy lại bản này: `git checkout 210048c -- Bot_auto/nao_boss`). Đã 3 trận: hạ 2, hoà 1 (Dark Hero). Dừng giữa chừng lúc
   09:31 vì người dùng mở cửa sổ xem; chạy tiếp 17 trận với `--cho-xem`. Log: `san_boss/ban_ghi/lo4.log`.
2. Bản mới (`nao_boss_moi/`, không sửa `nao_boss/` khi đang săn): chịu mạng giật, mạnh hơn sau khi hết Sâm (Dark Hero mới hạ 4 / 6), tránh ngõ cụt sát boss.
3. Ổn rồi mới cho xyztt đánh cùng.

**Não chuyên nghiệp** (tư duy v1 + mọi ý người dùng: [tai_lieu/thiet_ke/nao_chuyen_nghiep.md](tai_lieu/thiet_ke/nao_chuyen_nghiep.md))
1. Bước 1 đã đánh 8 trận (07:02–07:53): mình dính 4 (khiên tự động đỡ), máy dính có bom mình 99 lần, máy chết 4, đều hoà. [Phân tích Codex](tai_lieu/phan_tich/20261219_pro_lo1.md).
   **Đang gộp sửa rồi đánh lô 4 trận đóng băng code.** Đạt bước 1 khi: mình dính ≤ 1 cả lô, máy dính > 8 / trận, p99 ≤ 6 ms.
2. Bước 2–5: Bóng điều khiển → Phi tiêu, Đinh + khiên → đếm đồ cứu, chạm kết liễu → đổi kiểu, đòn giả. Rồi bot đấu bot, rồi người thật 1 đấu 1.

**Rương Hero: KHÔNG mở, không cần quan tâm, cứ train** (người dùng 19/12).
**Git:** người dùng cho commit riêng `Bot_auto/` mỗi mốc ổn (nhánh `bot-auto`, không đẩy lên mạng; bản ghi trận không vào git).

## Cách chạy (từ `Bot_auto/`, python = `~/SacNuocAutoClick/.venv/bin/python`)
- Mở game: `../dylib/mo_game.sh N`. Đăng nhập xyztt: chỉ dùng `san_boss/mo_nick.py` (mật khẩu có chữ hoa, `treo/dang_nhap.py` gõ sai).
- Xem não né chơi: `nao/choi.py --choi PID --so 2 --cho-xem` (`--cho-xem`: người dùng mở cửa sổ game mà bot không dừng).
- Săn boss: `cd san_boss && tim_boss.py --chu PID_BLUEE --khach PID_XYZTT --so 60 --boss 3`; dừng êm: tạo file `DUNG` trong `san_boss/`.
- Mổ xẻ: `nao/mo_xe.py FILE` (né), `nao_boss/mo_don.py FILE` (đòn boss), `do_dac/kiem_o_moi.py` (ô nhớ mới).

## Cần nhớ
- Socket game chỉ phục vụ 1 khách: 1 tiến trình / 1 nick. Phím món bị từ chối trong lúc đếm ngược.
- Chia việc: Codex phân tích, Claude tư duy + code; Codex hết usage thì Claude làm tiếp và báo người dùng.
- Bản ghi trận nằm ở `do_dac/ban_ghi/`, `san_boss/ban_ghi/`.
