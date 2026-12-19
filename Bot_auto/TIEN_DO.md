# Bot_auto · Đang ở đâu (đọc file này TRƯỚC khi làm tiếp)

Cập nhật: **19/12/2026 22:05**, viết để AGENT KHÁC / phiên khác làm tiếp được mà không cần trí nhớ cũ. File này chỉ giữ TRẠNG THÁI HIỆN TẠI; xong việc thì sửa lại, chuyện cũ chuyển sang [NHAT_KY.md](NHAT_KY.md).
Luật người dùng chốt: [CHOT.md](CHOT.md) (mục 2 cách làm + review; mục 8 món, ô đồ; mục 11 hai não, nối sát). `scratchpad` = `/private/tmp/claude-501/s/756992140192/scratchpad`.

## BÀN GIAO · đọc mục này là làm tiếp được
**Trạng thái 22:05: ĐANG CHẠY CẢ 5.** 3 agent Opus high mở 22:02 (đứt thì SendMessage theo mã, KHÔNG mở mới): não boss `ae52e09bfea5379ac`, HLM36 `a46e822ba82aa9654`, phần chung `a25708d8128877d3e`. Codex video 1 luồng từ 22:00 (mục 4).
Cày vàng BLUEE + xyztt: `san_boss/cay_vang.sh` (não `1ceffab7`, chạy rời; log `san_boss/ban_ghi/cay_vang.log`; dừng êm: `touch san_boss/DUNG`). Agent boss cần 2 nick này để kiểm thì tự dừng rồi bật lại.
**CHƯA bản sửa nào từ 15:10 về sau được đánh trận thật.**

**Người dùng đang muốn:**
1. Sửa xong việc dở dưới đây. Được đánh trận nhưng CHỈ để kiểm bản sửa (lô 2 trận, boss ≤ 10 trận), không đánh tràn lan.
2. Codex phân tích xong video pro → Claude tổng hợp → **hỏi người dùng dạng option kèm lời khuyên** → duyệt rồi mới đưa vào não.
3. HLM36: **nối bom CỰC SÁT** (nhắc 3 lần) và **Đinh không ăn dame vào mình**.

**TỐI NAY (người dùng chốt ~16:10): làm tiếp 3 việc trên 3 AGENT, mỗi agent 1 việc; Codex làm tiếp video.** Người dùng cho chạy 22:00.
1. **Mở 3 agent MỚI bằng `model: "opus"`, `effort: "high"`** (người dùng đổi ~16:15, Fable tốn quá). KHÔNG gọi dậy 3 agent Fable cũ: gọi dậy thì vẫn chạy bằng Fable.
   | Việc | Đọc | Agent Fable cũ (chỉ để tra bản ghi khi cần) |
   |---|---|---|
   | Não boss | mục 1 + `tai_lieu/ban_giao/nao_boss.md` | `a74959d5822e6145f` |
   | HLM36 | mục 2 + `tai_lieu/ban_giao/hlm36.md` | `ae4ed5f9a1952a8b0` |
   | Phần chung | mục 3 + `tai_lieu/ban_giao/phan_chung.md` | `a4cf6ccc8ad8453d8` |
2. Bản ghi cũ ở `~/.claude/projects/-Users-mai-ngx-BomberTool/204d1201-390b-4248-a655-cd3d270a45c0/subagents/agent-<mã>.jsonl`: chỉ lọc đoạn cuối bằng script, đừng đọc cả. Đề bài mỗi agent phải kèm: file được sửa, luật an toàn, cách kiểm, "làm tiếp, không làm lại".
3. **Codex: cũng là làm tiếp, không làm lại.** Xem mục 4. Trước khi chạy tay phải xem `pgrep -fl codex_nhom` để khỏi chạy trùng.
4. Usage sắp cạn thì dừng bớt theo thứ tự: phần chung trước, rồi HLM36; não boss gần xong nhất nên giữ lại sau cùng. Dừng là ghi chỗ dở vào đây.

### 1. Não boss · còn ~25 % · mã cũ `a74959d5822e6145f`
- **Bản nháp KHÔNG nằm trong `nao_boss_moi/`.** Nó ở `do_dac/ban_ghi/nao_dong_bang/dang_do_1556/boss2/nao_moi/` (ngoài git; `nao_goc` cạnh đó = bản để so). `nao_boss_moi/` trên đĩa vẫn gần như `1ceffab7`.
- Đã viết đủ 6 mục lô 9 ([review](tai_lieu/phan_tich/20261219_boss_lo9.md)): nối theo vòng, giới hạn số quả nối theo tốc, phá thú, chống trượt tường, tránh hốc có Keo mình, Đinh tính giờ tia tới, Phi tiêu theo giờ nổ thật + giới hạn giờ ngắm, Bóng điều khiển lây nổ.
- **Còn sai 2 bài kiểm:** "NỐI CỰC SÁT: quả nối phủ ô boss đứng, gốc còn < 0,5 s" (đo được 0,52 / 0,43, có lượt không nối); "boss bỏ chạy khỏi hàng ngay lúc đang đặt Đinh: huỷ đòn" (đang xem do não hay do bộ mô phỏng đổi).
  Mô phỏng vẫn chỉ ra 1 quả nối trong khi boss hở 153 s, phủ 25 s: **mục nối sát chưa đạt**. Nhớ sửa 1 dòng `kq.lay_dich` (bàn giao cũ: 2 → 12 quả nối).
- Làm tiếp: sửa 2 bài trên → chạy `kiem_boss.py --ban-tay` cả 2 bộ ô (`O_DO=moi`), `--giong`, `--ca-dinh` có 131718 → chép vào `nao_boss_moi/` → đóng băng, ghi mã → xoá `san_boss/DUNG`, đánh 2 rồi ≤ 10 trận → Codex review.
- Đọc thêm: [ban_giao/nao_boss.md](tai_lieu/ban_giao/nao_boss.md) (cách đã thử hỏng, lệnh kiểm).

### 2. HLM36 · mã cũ `ae4ed5f9a1952a8b0`
- **A. ĐINH LƯỚT (~50 %):** đo thật bằng `do_dac/do_dinh_luot.py 64142 1 3 - thuong` (cách dùng ở đầu file). Kết quả: lướt 1 / 1 nổ đúng ô, không dính, không khiên (tốc 6); đứng yên góc dưới 1 / 1 không dính; giữa 2 cột DÍNH 2 / 2. Cách làm + số ở cuối [mon_chung.md](tai_lieu/thiet_ke/mon_chung.md).
  Còn: đo thêm (≥ 8 lượt lướt, cả tốc 9–10), rồi viết kiểu "lướt" vào lớp `Dinh` của `mon/don_no.py` + ca kiểm. Cần ô bên và 2 ô dưới trống; không đủ thì vẫn dùng khiên. Tính trên bản ghi: từ chỗ hay bấm 0 / 23 có đường, đứng sẵn lệch góc 8 / 23.
- **B. Sửa theo [review lô 3](tai_lieu/phan_tich/20261219_pro_lo3.md) (chưa bắt đầu), đúng thứ tự:** (1) giữ lối ra sau TỪNG quả và trên đường tới ô nối, mọi nhánh dùng chung kết quả bác (3 / 4 lần dính là sau quả hai); (2) chốt mạng: sau farm chỉ 30 / 156 lần nhốt chết, rút về phía chạm được, so giờ với
  máy tới cứu; (3) quả cuối có mục tiêu THẬT lúc gốc còn 0,28–0,35 s (phủ thật mới ~32 %, thước cũ 88 % là sai; đừng nhắm dưới 0,2 s).
- Đã xong trên đĩa, chưa đánh: hoãn Space khi bảng V mở, Bóng điều khiển lây nổ, trừ điểm đường mỏng, không nối khi máy kề sát, chỗ ném Phi tiêu mới, Kim chung. Còn chưa chạy `--giong`, `--ban-ghi`, diễn tập.
- Đánh: `nao_pro/vong_pro.py --choi 64142 --so 2`. Dính / hết đường tăng thì lùi `pro_3a635f4c`. Đọc thêm: [ban_giao/hlm36.md](tai_lieu/ban_giao/hlm36.md).

### 3. Phần chung `mon/` + nhặt vàng · còn ~35 % · mã cũ `a4cf6ccc8ad8453d8`
- Xong: bảng V hoãn Space (phát lại mất 0), Radar, Kính soi, Bóng điều khiển lây nổ, lớp Kim / `TinhDon` / `loi_thoat` chung.
- **Nhặt vàng (dở):** mô phỏng 101 bàn bằng `san_boss/thu_duong.py`: đường mặc định sót trung bình 3,3 / 61 món, đường cũ trận thật 8,3; các biến thể đã thử chỉ 3,1–3,1 (không đáng). Đang định đo trần trên bằng tìm đường rộng. Cần trận thật để kiểm.
- Gắn vào não: bảng "Còn lại sau lượt 19/12" trong [mon_chung.md](tai_lieu/thiet_ke/mon_chung.md) (riêng `noi_vong` bên pro đã gắn). Gộp cửa an toàn: đề xuất đã viết ở đó, **CHƯA duyệt**, chỉ làm khi 2 não đứng yên.
- Đọc thêm: [ban_giao/phan_chung.md](tai_lieu/ban_giao/phan_chung.md).

### 4. Codex: video pro · 33 / 38 trận đã viết (28 trận thuộc nhóm đủ; nhóm 27 30 42 13 43 thiếu bảng cuối)
- **3 trận / lượt, 1 luồng** (người dùng 17:05). Đang chạy từ 22:00. Đứt thì kiểm `pgrep -fl codex_nhom` rồi chạy lại lệnh này (nhóm đã đủ tự bỏ qua, nhóm dở làm nốt):
  `cd tai_lieu/video_pro2`
  `python3 ../../do_dac/chay_roi.py /tmp/codex_roi.log bash ./codex_nhom.sh "27 30 42 13 43" "04 29 39" "21 40"`
- Chạy lại cùng lệnh là LÀM TIẾP: nhóm có `<!-- DU -->` thì bỏ qua, nhóm dở giữ các trận đã ghi. Log `scratchpad/codex_video.log`; báo cáo `tai_lieu/phan_tich/video/`. Dừng êm: tạo `tai_lieu/video_pro2/DUNG_VIDEO`.
- Hết usage nữa: báo người dùng rồi ĐỢI họ đổi tài khoản, Claude không làm thay. Việc ít ảnh (review bản ghi) bị đứt: `codex exec resume … <id> -`.
- Đủ 38 trận → tổng hợp cùng `VIDEO_PRO.md` cũ → hỏi người dùng dạng option.

### Luật chạy chung
- Việc lâu (Codex, đánh trận) mở bằng `do_dac/chay_roi.py LOG lenh…` để không chết theo phiên. 2 agent không sửa chung 1 file: `nao_boss_moi/` của boss; `nao_pro/`, `mon/vong.py`, `mon/don_no.py` của HLM36; phần `mon/` còn lại + `san_boss/` của phần chung.

## Review Codex: BẮT BUỘC sau mỗi lô, main tự làm (từng quên, người dùng nhắc 12:45)
Lô xong → Codex review độc lập → chuyển lỗi cho agent → mới đánh lô kế của bản sửa.
| Não | Đã review | Kế tiếp |
|---|---|---|
| Boss | lô 1, 4, 6, 9 (lỗi đã chuyển vào mục 1 và 3) | lô của bản não kế |
| HLM36 | lô 1; lô 2 (11 trận); lô 3 (9 trận 130044 → 150751, lỗi ở mục 2B) | lô bản kế sau `3a635f4c` |

## Kết quả mới nhất
**HLM36** (1 đấu 4 máy Cực khó, không Khiên Plus):
| Bản | Trận | Máy chết / trận | Thắng | Mình dính |
|---|---|---|---|---|
| `9dde2c68` (có Khiên Plus) | 111312, 111626 | 3,5 | 1 / 2 | 0 |
| `620f66c3` | 130044, 130312 | 3 | 1 / 2 | 0 |
| `0ca4d951` | 131158 | 4 | 1 / 1 | 0 |
| `cf952d71` (chốt mạng) | 132145 (thắng giây 120, nhanh nhất), 132359 | 3,5 | 1 / 2 | 2 |
| `3a635f4c` (nối cực sát) | 150437 (hết giờ), 150751 (thắng giây 149) | 3 | 1 / 2 | 1 (khiên đỡ) |
| `6e01ea43` (dừng kéo) | 144738 (thắng giây 146), 145019 (hết giờ, còn 1 máy) | 3,5 | 1 / 2 | 1 (khiên đỡ) |
Bản cất ở `do_dac/ban_ghi/nao_dong_bang/pro_<mã>` (ngoài git).

**Boss** (BLUEE dame một mình):
| Não | Super Fighter | Dark Hero | Ghi chú |
|---|---|---|---|
| `5ba59ccd` (commit `441dc19`) | 29 / 29, trung vị 16,9 s | 25 / 30, 67,6 s | Xịt 30 / 116 Đinh; chỉ chạy với ô CŨ (không biết bấm V) |
| `1ceffab7` (commit `0ee0404`), **đang dùng** | 4 / 4, 10–16 s | 5 / 8, hoà 3; nhanh nhất 18,5 s | Không xịt Đinh; 13:22–14:48 đánh thêm vài trận (log `lo8_1322.log`, `lo8_1443.log`, chưa tổng hợp) |

## Nick (PID đổi khi mở lại game)
| Nick | Việc | PID | Ghi nhớ |
|---|---|---|---|
| BLUEE (`MxD`) | đánh boss, dame một mình | 26282 | Siêu Lucy, pet hút vàng (Pet054); 8 ô: Lò xo, Khiên đội, Khiên, Keo, Bóng điều khiển, Đinh, Phi tiêu, Kim; bảng V: Radar, Sâm, Khoan |
| xyztt | đứng cho đủ người, chỉ né + nhặt | 54943 | Lucy, pet hút vàng; không mua đồ, không dạy thêm |
| HLM36 (`xHyo`) | chuyên nghiệp, sau này đánh rank | 64142 | Siêu Thiên Sứ, pet Thủy Long; 8 ô: Lò xo, Khiên đội, Khiên, Keo, Bóng điều khiển, Đinh, Phi tiêu, Sâm; bảng V: Kim, Radar, Khoan…; KHÔNG Khiên Plus; phòng tập phải KHOÁ |

## Thư mục code
| Phần | Ở đâu |
|---|---|
| Đọc bộ nhớ (chỉ đọc) | `bo_nho/` |
| Não né + farm, BẢN KHOÁ | `nao/` (lỗi đã biết, ghi ở dưới) |
| Phần chung 2 não | `mon/` (thiết kế + bảng gộp: `tai_lieu/thiet_ke/mon_chung.md`). **Cấm chép file giữa 2 não** |
| Não boss | `nao_boss_moi/` (đang dùng + đang sửa), `nao_boss/` (cũ, để lùi) |
| Não chuyên nghiệp | `nao_pro/` |
| Săn boss 2 nick | `san_boss/` |

## Cách chạy (từ `Bot_auto/`, python = `~/SacNuocAutoClick/.venv/bin/python`)
- Mở game: `../dylib/mo_game.sh N`. Đăng nhập xyztt: chỉ dùng `san_boss/mo_nick.py`.
- Săn boss: `cd san_boss && tim_boss.py --chu 26282 --khach 54943 --so 60 --boss 3 --nao <thư mục não>`; dừng êm: file `DUNG`. Bảng: `gop_lo.py`, `bang_ab.py`, `mo_bom.py`, `san_trong.py`.
- HLM36: `nao_pro/vong_pro.py --choi 64142 --so 2`; mổ: `nao_pro/mo_tran.py FILE --chi-tiet`, `dem_noi.py`, `dem_sat.py`.
- **Việc nặng (phân tích, phát lại, bộ kiểm) chạy qua `do_dac/nang.sh <lệnh>`**: cả máy tối đa 3 việc, để không giật bot đang đánh.

## Cần nhớ
- Map vàng Dark Hero: 5 lượt / ngày có thưởng → nhặt sạch rồi mới ra; game báo "Hết lượt Bonus" thì thoát ngay (người dùng đồng ý).
- Khiên Plus, Khiên tự động = 0 ở phòng boss (Đại chiến). Pet hút giữ cho cả 2 nick săn boss, không hỏi lại.
- Socket game phục vụ 1 khách / nick. Phím món và bảng V bị từ chối lúc đếm ngược. Bảng V mở thì nhân vật đứng im (cả 2 não đã tự đóng bảng).
- Lỗi đã biết trong `nao/` (bản khoá, không gấp): `nguy.py:92` + `cua.py:26` để quả đã nổ kéo nổ quả mới → báo nhầm; cách đúng: `_lich` trong `nao_boss_moi/cua_boss.py`. 2 não đã tự sửa ở lớp của mình.
- Git: nhánh `bot-auto`, chỉ commit `Bot_auto/`, không đẩy lên mạng. Bản ghi trận, video không vào git. CLAUDE.md và file ngoài `Bot_auto/` đã sửa nhưng KHÔNG commit.
- Báo người dùng: tiếng Việt, ngắn, có bảng so sánh, nói thẳng chỗ sai; hỏi thì dạng option.
