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

**NGƯỜI DÙNG 23:30: não boss làm nốt việc đang dở (lượt Codex review lô 10) rồi TẠM DỪNG; dồn sức vào não chuyên nghiệp HLM36.** Cày vàng vẫn chạy.

**CODEX HẾT USAGE 23:38 (mở lại 3:01 sáng 20/12 hoặc khi người dùng đổi tài khoản).** Hai bài soi dở, NỐI TIẾP, không làm lại; chạy HLM36 trước:
- HLM36 lô 4: `codex exec resume -m gpt-6.3-astra -c model_reasoning_effort="high" --skip-git-repo-check 01a28f28-aadc-7292-95df-abef21ac4cb4 -` (báo cáo mới có phần mở đầu; dữ liệu đã tính ở `scratchpad/rvp4/`; đề `scratchpad/de_rv_pro4.txt`).
- Boss lô 10: cùng lệnh, id `01a28f20-c61a-70c1-b97c-c9b1b2af3b7d` (báo cáo đã có 69 dòng; đề `scratchpad/de_review_boss10.txt`).
Đã hẹn tự nối lúc 03:02 (`scratchpad/hen3h.sh`).
**CÀY VÀNG 3 NICK, ĐANG CHẠY từ 02:46 20/12:** MxD (26282) đánh, HLM39 = `.xHL` (43297) + MaiNgx = `.Marcelina` (43484) phụ: né, boss gục thì bấm Sâm, lấy rương, nhặt hết túi đỏ rồi vàng lẻ. Người dùng chốt: đứng ngẫu nhiên 5–10 s ở trận thường, 3 màu đội khác nhau, ở phòng chờ quá 3 s thì khoá ô trống, KHÔNG mua đồ cho 2 nick phụ. Đích: hết trận không còn túi đỏ (8/8 trận đạt). Lệnh, thay nick: [THEM_NICK.md](san_boss/THEM_NICK.md); log `san_boss/ban_ghi/cay_vang.log`. xyztt, HLM36 đã tắt game.

### 1. Não boss · mã agent `ae52e09bfea5379ac` (đã báo xong 23:15, gọi lại bằng SendMessage)
- `48d21383` đánh thật 10 trận (224304 → 225304): Dark Hero 6/6, trung bình 47 s (bản cũ 93/115, 73 s); Super Fighter 4/4. Mình dính 2, không gục. Mẫu ít.
- `09019810` = `nao_boss_moi/` hiện tại, sửa lỗi sau 10 trận, CHƯA đánh. Cả 2 đóng băng ở `san_boss/ban_ghi/dong_bang_<mã>/moi_<mã>`.
- **Đang chờ Codex review** (`tai_lieu/phan_tich/20261219_boss_lo10.md`, log `scratchpad/rv10.log`), gồm câu "nối sát < 0,5 s có kém 0,5–1,0 s không" (2/44 so với 18/76). Review xong: chuyển lỗi cho agent → đánh thử → đạt thì đổi não mặc định trong `san_boss/tim_boss.py` (agent phần chung nói bản mới không mất Space: 0/232).
- `bang_ab.py`, `bang_lo.py` chỉ nhận bom `Bomb271`, MxD giờ là `Bomb648`: cột phủ / hở sai, cần sửa.

### 2. HLM36 · ƯU TIÊN SỐ 1 · mã agent `a46e822ba82aa9654` (gọi lại bằng SendMessage)
- Đánh thật gần nhất: `9bab793c` (f6d4e46), 232433 + 232748: thắng 1/2, dính 0, quả cuối trung vị 0,32 s. Đinh lướt XONG (phòng tập 10/10, trận 6/7 rồi 4/4).
- Bản trên đĩa `89d8ada2`, CHƯA đánh, chỉ đo offline: quả cuối chấm theo giây dư để địch ra khỏi cụm (phủ thật 41 → 59 %), chỗ thả gốc chấm theo lợi ích cả vòng (giá trị gốc +40 %, gốc được nối ở diễn tập 29 → 35 %), sửa đứng im + lỗi văng, hệ số chốt mạng. Cần để ý: 1 lần dính + 1 lần hết đường trong ~165 lượt diễn tập, chưa rõ gốc; p99 tới 6,7 ms.
- **Codex soi lô 4 XONG** (03:15, [20261219_pro_lo4.md](tai_lieu/phan_tich/20261219_pro_lo4.md)): chưa đánh 89d8ada2; agent đang sửa 5 mục (khoá lối sau lưng, hao Đinh, quả trung gian, Phi tiêu nhắm ô cũ, chốt mạng) rồi mới đánh 2 trận. HLM36 đang tắt game, mở lại bằng `mo_nick.py 1 HLM36`.
- Sau đó mới tới các chiêu video người dùng duyệt (mục 4), từng chiêu một.
- Chi tiết: [ban_giao/hlm36.md](tai_lieu/ban_giao/hlm36.md) mục 6–8.

### 3. Phần chung `mon/` + nhặt vàng · còn ~35 % · mã cũ `a4cf6ccc8ad8453d8`
- Xong: bảng V hoãn Space (phát lại mất 0), Radar, Kính soi, Bóng điều khiển lây nổ, lớp Kim / `TinhDon` / `loi_thoat` chung.
- **Nhặt vàng (dở):** mô phỏng 101 bàn bằng `san_boss/thu_duong.py`: đường mặc định sót trung bình 3,3 / 61 món, đường cũ trận thật 8,3; các biến thể đã thử chỉ 3,1–3,1 (không đáng). Đang định đo trần trên bằng tìm đường rộng. Cần trận thật để kiểm.
- Gắn vào não: bảng "Còn lại sau lượt 19/12" trong [mon_chung.md](tai_lieu/thiet_ke/mon_chung.md) (riêng `noi_vong` bên pro đã gắn). Gộp cửa an toàn: đề xuất đã viết ở đó, **CHƯA duyệt**, chỉ làm khi 2 não đứng yên.
- Đọc thêm: [ban_giao/phan_chung.md](tai_lieu/ban_giao/phan_chung.md).

### 4. Video pro · XONG 38 / 38 (22:57)
- Tổng hợp đầy đủ: [TONG_HOP_38.md](tai_lieu/phan_tich/video/TONG_HOP_38.md) (mục 9 = bảng 28 chiêu), bản rút [VIDEO_PRO2.md](tai_lieu/VIDEO_PRO2.md). Slide 23 trang có ảnh (14 câu, đáp án A / B / C): https://claude.ai/artifact/CGySPJaC948RFiZJKZNTco (nguồn `scratchpad/slide/dung.py`). Người dùng muốn xem slide, thảo luận xong RỒI mới hỏi option. Đừng hỏi lại điều đã chốt. CHƯA duyệt thì chưa đưa vào não. Codex rảnh, dành để review lô.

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
| HLM36 (`xHyo`) | chuyên nghiệp, sau này đánh rank; tạm làm nick phụ cày vàng | 34889 (mở 01:44) | Siêu Thiên Sứ, pet Thủy Long; 8 ô: Lò xo, Khiên đội, Khiên, Keo, Bóng điều khiển, Đinh, Phi tiêu, Sâm; bảng V: Kim, Radar, Khoan…; KHÔNG Khiên Plus; phòng tập phải KHOÁ |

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
