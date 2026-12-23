# Bot_auto · Bot tự chơi bằng dữ liệu bộ nhớ game

Bot tự chơi "Sặc Nước Online" (macOS) chỉ dùng **dữ liệu đọc từ bộ nhớ game** (chỉ đọc, không ghi), không nhìn ảnh trong trận.
Tách hẳn khỏi `train/` (bot nhìn ảnh cũ, đã dừng).

**Làm tiếp thì đọc theo thứ tự:** [TIEN_DO.md](TIEN_DO.md) (đang ở đâu, việc kế) → [CHOT.md](CHOT.md) (luật người dùng chốt) → file tư duy của phần đang làm.

## Cây thư mục
| Đường dẫn | Nội dung |
|---|---|
| `TIEN_DO.md` | Trạng thái hiện tại, nick, việc tiếp theo, lệnh chạy |
| `CHOT.md` | Điều người dùng chốt cho não pro + luật chung (mục 11: hai não) |
| `CHOT_BOSS.md` | Điều chốt riêng về săn boss / cày vàng (tạm hoãn từ 23/12/2026) |
| `NHAT_KY.md` | Lịch sử, số liệu từng lô, sự cố |
| `bo_nho/` | `BOSS.md` (boss), `TOAN_BO.md` (mọi ô nhớ), `TAN_DUNG.md` (ô nào dùng việc gì), `NHAN_VAT.md`, `BONG_BAN.md`, `GHI_CHU.md` (cách dò), `DO_THEM.md` |
| `do_dac/` | `SO_DO.md` (số đo thật: tốc, giờ nổ, tia, tầm, Radar), bộ ghi trận, phím, dựng phòng, `ban_ghi/` |
| `nao_pro/` | Não chuyên nghiệp (HLM36): `vong_pro.py` (điểm vào), `nao_pro.py`, `dich_pro.py` (tính đòn từ chỗ địch), `cua_pro.py`, `mo_tran.py` (mổ trận: nguồn dính, đòn), `kiem_pro.py` |
| `nao/` | Não né + farm, **bản khoá** |
| `nao_boss/` | Não săn boss, kế thừa `nao/` |
| `nao_pro/` | Não chuyên nghiệp, kế thừa `nao/` |
| `mon/` | Phần CHUNG của 2 não: bấm bảng V, vòng nối sát, nối bom, dùng món, đi đứng (thiết kế `tai_lieu/thiet_ke/mon_chung.md`) |
| `san_boss/` | Đăng nhập, xếp đồ, tìm boss 2 nick, ghi trận boss |
| `tai_lieu/thiet_ke/` | Tư duy đã duyệt: `nao_tong_hop.md` (né), `nao_san_boss.md`, `nao_chuyen_nghiep.md`. Còn lại là bản nháp nền |
| `tai_lieu/phan_tich/`, `tai_lieu/de_bai/` | Review của Codex từng lô (`video/`: phân tích video pro từng cặp trận); đề bài mẫu giao Codex |
| `tai_lieu/video_pro2/` | 44 trận cắt từ 5 video pro mới (game mình, Leo hạng 1 đấu 1) + script trích, `codex_cap.sh` |
| `tai_lieu/` | `VIDEO_PRO.md` + `video_pro/` (phân tích 3 video người pro), `VIDEO_TOOL_KHAC.md` |
| `../dylib/` | Phía game: `autoclick.m` (bấm ngầm + socket chỉ đọc), `mo_game.sh` |

## Quy ước ghi chú
- Trạng thái → `TIEN_DO.md` (sửa đè, giữ ngắn). Người dùng chốt → `CHOT.md` hoặc file tư duy của não đó. Chuyện đã qua → `NHAT_KY.md`.
- Số đo → `do_dac/SO_DO.md`, `bo_nho/BOSS.md`, kèm ngày + cỡ mẫu. Một thông tin chỉ ghi ở 1 chỗ, chỗ khác trỏ tới.
