# Bot_auto · Đang ở đâu (đọc file này TRƯỚC khi làm tiếp)

Cập nhật: **19/12/2026 ~13:30**. File này chỉ giữ TRẠNG THÁI HIỆN TẠI, ngắn; xong việc thì sửa lại, chuyện cũ chuyển sang [NHAT_KY.md](NHAT_KY.md).
Luật người dùng chốt: [CHOT.md](CHOT.md) (mục 2: cứ chủ động làm tiếp, không cần xin phép; mục 8: món; mục 11: hai não).

## TẠM DỪNG 13:30 (Claude hết usage, người dùng: 14:40 làm tiếp; trong lúc đó CHỈ Codex phân tích video)
- **4 agent Claude đã dừng**, nối lại bằng SendMessage theo mã (bảng dưới; agent cắt video: `ab648567404bfc672`). 3 nick đứng yên, KHÔNG có tiến trình đánh nào chạy. Sửa dở chưa commit: `nao_boss_moi/nao_boss.py`,
  `nao_pro/vong_noi.py`, `thong_so_pro.json`, `san_boss/thu_nhat.py`, `do_dac/doc_game.py` → chủ từng phần tự xem lại trước khi chạy.
- **Codex đang chạy một mình:** `tai_lieu/video_pro2/codex_cap.sh` (44 trận trong 5 video; mỗi lượt 2 trận, 19 cặp trận dài / đủ đầu đuôi), log `scratchpad/codex_video.log`, báo cáo `tai_lieu/phan_tich/video/tran_XX_YY.md`.
  Dừng êm: tạo `tai_lieu/video_pro2/DUNG_VIDEO`. Chạy lại cùng lệnh thì tự bỏ qua cặp đã xong.
- **Phải làm khi quay lại:** (1) Codex review lô 9 boss (đề bài `scratchpad/codex_lo9.txt`, bị dừng giữa chừng); (2) não boss: gắn vòng nối, Phi tiêu; (3) HLM36: 2 trận bản chốt mạng (132145, 132359) chưa mổ;
  (4) săn boss tiếp 20 trận não `1ceffab7` để đủ mẫu Dark Hero.

## Tóm tắt
| Phần | Thư mục | Trạng thái |
|---|---|---|
| Đọc bộ nhớ | `bo_nho/` | XONG, chỉ đọc |
| Não né + farm | `nao/` | XONG, **BẢN KHOÁ** (10 trận 0 dính, commit `1ed8d52`); 19/12 sửa 1 dòng `nguy.py`, chưa đánh lại chuỗi |
| Tìm boss 2 nick | `san_boss/` | XONG: ~1,6 s / vòng, > 190 vòng liền không hỏng, gặp boss ~11 % số lần vào |
| Não săn boss | `nao_boss/` | **CHẠY TỐT**, bản `0f53171b189a` (commit `210048c`): lô 2 + 3 hạ 14 / 15, BLUEE ~1 triệu vàng / giờ |
| Não boss bản mới | `nao_boss_moi/` | `5ba59ccd`, đang đánh thử lô 6 |
| Não chuyên nghiệp | `nao_pro/` | Né ổn; đang thêm nối bom có kế hoạch + món tấn công |

## Nick (PID đổi khi mở lại game)
| Nick | Việc | PID | Ghi nhớ |
|---|---|---|---|
| BLUEE (tên trận `MxD`) | đánh boss | 26282 | Siêu Lucy, **pet hút vàng (từ 19/12 ~10:02, không còn Thủy Long cứu)**; 8 ô (mới 13:07): Lò xo, Khiên đội, Khiên, Keo, Bóng điều khiển, Đinh, Phi tiêu, Kim; bảng V: Radar, Sâm, Khoan |
| xyztt | đi cùng, chỉ né | 54943 | Lucy, **pet hút vàng (Pet054, từ 19/12)**, không Radar; ~1.015 Khiên; Rương Hero để nguyên, không mở |
| HLM36 (`xHyo`) | não chuyên nghiệp | 64142 | Siêu Thiên Sứ, pet Thủy Long; 8 ô: Lò xo, Khiên đội, Khiên, Keo, Bóng điều khiển, Đinh, Phi tiêu, Sâm; bảng V: Kim (bị nhốt → Ctrl), Radar, Khoan…; **không Khiên Plus** (rank cấm) |

## Đang chạy: 3 agent (tiếp tục bằng SendMessage theo mã, mất thì giao agent mới đọc file này)
| Agent | Mã | Đang làm | Xong thì |
|---|---|---|---|
| Săn boss | `ad13f3a853b6d0687` | **Lô 9 (12 trận, não `1ceffab7`):** Đinh hết xịt, Super Fighter 4 / 4 (10–16 s), **Dark Hero 5 / 8, hoà 3** (bản `5ba59ccd`: 25 / 30, trung vị 67,6 s). BLUEE đã xếp ô mới (13:07). Đang săn nền 2 cụm 10 trận cho đủ mẫu, log `lo8_1322.log`. Lùi về `5ba59ccd` phải trả ô cũ: `xep_boss.py 26282 bo cu` (bản đó không biết bấm V) | Gộp phần chung `mon/`: Kim / pet, chống bịt lối |
| Não boss mới | `a843a28e5978d7b94` | Bản kế: gắn `mon/vong.py` (nối sát, chưa thả được quả nào), Phi tiêu (cửa `duyet_no` từ chối 234 / 234), tránh Keo, `di_dung` | Đạt kiểm → đánh, review |
| Não chuyên nghiệp | `a3e30df975f4bbcf0` | **3 trận gần nhất (130044, 130312, 131158): 10 máy chết, thắng 2 / 3, 0 dính**, bộ đồ mới. Đang đánh bản chốt mạng (máy Cực khó chỉ tự thoát nhanh 3 lần đầu, từ lần nhốt thứ 4 lao tới chạm ngay). Mỗi bản tự cất ở `do_dac/ban_ghi/nao_dong_bang/` | Lô 2 trận lặp lại; Codex review sau ~6 trận |
| Cắt video pro | agent mới 12:55 | 5 video mới trên Desktop (11.49.27, 11.58.25, 12.03.34, 12.12.01, 12.22.10): đúng game mình, phòng Leo hạng 1 đấu 1. Cắt từng trận + trích món / bom / ca nhốt ra `tai_lieu/video_pro2/` | Codex phân tích 2 trận / lượt → `tai_lieu/phan_tich/`, xong hết thì gộp vào `VIDEO_PRO.md` (3 video kia đã phân tích sáng nay). **Tổng hợp xong PHẢI hỏi lại người dùng dạng option kèm lời khuyên của Claude, duyệt rồi mới đưa vào não** |

**Bước BẮT BUỘC sau mỗi lô, main tự làm, không đợi nhắc** (19/12 ~12:45 main đã quên: HLM36 đánh 5 lô sau sáng mà không có review Codex):
lô xong → Codex review độc lập NGAY → chuyển lỗi cho agent → mới đánh lô kế của bản sửa.
| Não | Đã Codex review tới | Chưa review |
|---|---|---|
| Boss | lô 1, 4, 6 | lô 9 (`1ceffab7`): đang chạy, ra `20261219_boss_lo9.md`. Lô 7, 8 bỏ qua (não đã bị thay) |
| HLM36 | lô 1, lô 2 (11 trận 111312 → 124610) | Lô kế, sau khi sửa Keo + mục tiêu nối |
| Video pro | – | 2 trận / lượt khi agent cắt xong từng cặp |

## Việc tiếp theo
**Thứ tự người dùng chốt (19/12 ~13:05): làm xong các việc đang dở TRƯỚC, rồi mới cập nhật não theo phân tích video pro.** Các việc dở:
1. Não boss `1ceffab7` đánh thử → đổi ô BLUEE (khiên ô 2–3, Radar ra V) → 10 trận → Codex review.
2. HLM36: Keo / thú không tự hại, quả nối phải có mục tiêu, chốt mạng, Phi tiêu.
3. Gắn `mon/vong.py` (nối sát) + `mon/di_dung.py` vào não boss; Đinh lên bom có sẵn (đòn B, C).
4. Đo Kim bằng Ctrl; nhặt vàng hết sót; gộp nốt phần chung 2 não.
Song song (không đụng não): cắt video + Codex phân tích 2 trận / lượt. Xong cả hai thì tổng hợp → hỏi người dùng dạng option → mới sửa não.

**Não săn boss** (tư duy: [tai_lieu/thiet_ke/nao_san_boss.md](tai_lieu/thiet_ke/nao_san_boss.md), số đo: [bo_nho/BOSS.md](bo_nho/BOSS.md))
- Tổng từ lô 2: Super Fighter 12 / 12, Dark Hero 4 / 6 (hoà vì thiếu sức đánh sau khi hết Sâm, hoặc mạng giật). Trọng tâm: Dark Hero.
- Chỉ BLUEE dame, xyztt chỉ né + nhặt (người dùng 19/12 ~11:00).
- Map vàng sau Dark Hero: còn lượt thì nhặt sạch (287 / 288 món), hết 5 lượt / ngày thì game trả 0 vàng → thoát ngay (đã báo người dùng, chưa thấy phản đối).

**Não chuyên nghiệp** (tư duy v1 + mọi ý người dùng: [tai_lieu/thiet_ke/nao_chuyen_nghiep.md](tai_lieu/thiet_ke/nao_chuyen_nghiep.md))
- 8 trận đầu: mình dính 4, máy dính có bom mình 99 lần, máy chết 4, đều hoà. [Phân tích Codex](tai_lieu/phan_tich/20261219_pro_lo1.md).
- Bước 2–5: Bóng điều khiển (kiểu nhanh, Space) → Phi tiêu bắn bom mình, Đinh + khiên → đếm đồ cứu, chạm kết liễu → đổi kiểu, đòn giả. Rồi bot đấu bot, rồi người thật 1 đấu 1.

**Phân tích của Codex** nằm ở `tai_lieu/phan_tich/`. Lô 2 và 3 săn boss chưa cho Codex phân tích sâu (mới có số của agent).

## Cách chạy (từ `Bot_auto/`, python = `~/SacNuocAutoClick/.venv/bin/python`)
- Mở game: `../dylib/mo_game.sh N`. Đăng nhập xyztt: chỉ dùng `san_boss/mo_nick.py` (mật khẩu có chữ hoa, `treo/dang_nhap.py` gõ sai).
- Săn boss: `cd san_boss && tim_boss.py --chu PID_BLUEE --khach PID_XYZTT --so 60 --boss 3`; dừng êm: tạo file `DUNG` trong `san_boss/`. Bảng: `bang_lo.py`, `gop_lo.py FILE…`.
- Não chuyên nghiệp: `nao_pro/vong_pro.py --choi PID --so 2 --cho-xem`; mổ trận `nao_pro/mo_tran.py FILE --chi-tiet`.
- Xem não né: `nao/choi.py --choi PID --so 2 --cho-xem`. Mổ xẻ: `nao/mo_xe.py`, `nao_boss/mo_don.py`.
- Codex: xem mục "Cách làm việc" trong `../CLAUDE.md` (đề bài đưa qua stdin, kiểm log sau ~30 s).

## Cần nhớ
- **Không sửa `nao_boss/` khi đang săn** (đổi `.json` là lô tự dừng); bản mới viết ở thư mục riêng.
- Chưa có `--cho-xem` trong `tim_boss.py` thì người dùng mở cửa sổ game lên là bot dừng, 2 nick đứng im.
- Socket game chỉ phục vụ 1 khách: 1 tiến trình / 1 nick. Phím món bị từ chối trong lúc đếm ngược.
- Chia việc: Codex phân tích, Claude tư duy + code; Codex hết usage thì Claude làm tiếp và báo người dùng.
- Git: nhánh `bot-auto`, chỉ commit thư mục `Bot_auto/` mỗi mốc ổn, không đẩy lên mạng; bản ghi trận không vào git.
- Báo cáo cho người dùng: tiếng Việt, ngắn, có bảng so sánh; hỏi thì dùng dạng option.
- **Lỗi đã biết trong `nao/` (bản khoá, chưa sửa, không gấp):** `nguy.py:92` + `cua.py:26` để quả ĐÃ nổ kéo nổ quả mới thả sau nó → báo nhầm "nổ ngay" (26 trận: 66 quả, 0 nổ thật).
  Sửa đúng = tính riêng bóng đã nổ và bóng đang nằm như `_lich` trong `nao_boss_moi/cua_boss.py`; thêm 1 điều kiện ở dòng 92 KHÔNG đủ (còn 6 / 14 ca). Dùng chung với `nao_pro/cua_pro.py:86`.
- Sau lô 6: áp `sua_sau.py` (chỉ sửa bàn thử `kiem_boss.py`) ở scratchpad `nao_choi/ban_sau/`; hỏi agent não boss nếu mất file.
- **Bot đang đánh mà bảng V bị mở thì nhân vật đứng im** (115418: 8 s rồi chết). Bot săn boss đã tự đóng bảng; não chuyên nghiệp chưa có.
- **Việc nặng (phân tích, phát lại, bộ kiểm) phải chạy qua `do_dac/nang.sh <lệnh>`** khi có nick đang đánh: cả máy tối đa 3 việc một lúc. 19/12 12:42 tải máy lên 46 trên 10 nhân, HLM36 trận 123628 đứt mẫu 0,1 s và dính.
