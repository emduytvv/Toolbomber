# Bot_auto · Đang ở đâu (đọc file này TRƯỚC khi làm tiếp)

Cập nhật: **19/12/2026 ~15:00**. File này chỉ giữ TRẠNG THÁI HIỆN TẠI; xong việc thì sửa lại, chuyện cũ chuyển sang [NHAT_KY.md](NHAT_KY.md).
Luật người dùng chốt: [CHOT.md](CHOT.md) (mục 2 cách làm + review; mục 8 món, ô đồ; mục 11 hai não, nối sát). `scratchpad` = `/private/tmp/claude-501/s/756992140192/scratchpad`.

## Người dùng đang muốn gì (theo thứ tự)
1. **Sửa xong các việc dở** (danh sách dưới). Được đánh trận, nhưng CHỈ để kiểm bản sửa: không săn nền dài, không đánh tràn lan.
2. **Chờ Codex phân tích xong video pro** (5 trận / lượt), Claude tổng hợp → **hỏi người dùng dạng option kèm lời khuyên** → duyệt rồi mới đưa vào não. Video là cho não CHUYÊN NGHIỆP; phần nào sang boss Claude tự quyết.
3. HLM36 **nối bom CỰC SÁT** là trọng tâm (nhắc 3 lần).

## Việc dở phải xong
| # | Việc | Ai | Tình trạng |
|---|---|---|---|
| 1 | HLM36 nối cực sát: quả cuối hiện lúc gốc còn 0,28–0,35 s (đang trung vị ~0,47 s), quả nối phải phủ ô địch, rút ngay nếu trễ | `ae4e…` | Vừa giao 14:53. Đo: `nao_pro/dem_sat.py`, `dem_noi.py` |
| 1b | **ĐINH LƯỚT**: dùng Đinh mà mình không ăn tia, không tốn khiên (người dùng 15:05; CHOT mục 8, `mon_chung.md` cuối) | `ae4e…` | Đo thật rồi mới code |
| 2 | HLM36 dừng kéo đúng lúc (2 lần dính ở 132145 giây 78,3; 132359 giây 86,2), chốt mạng từ lần nhốt thứ 4 | `ae4e…` | Bản `6e01ea43` đánh xong 144738, 145019: nối theo vòng phủ địch 136 / 154 quả (88 %), nhưng quả cuối còn sớm (~0,5 s) |
| 3 | Phi tiêu: giữ hướng ≥ 0,05 s sau khi bấm; kiểu "ném cho nổ" (ném rồi bước ngang) | `ae4e…` + `a749…` | Boss: cửa an toàn từ chối 234 / 234 vì coi bom nổ ngay (thật 0,18–0,27 s) |
| 4 | Kim bằng ô Ctrl lúc bị nhốt (người dùng: ô Ctrl tự hiện Kim) | `ae4e…` | Chưa đo được, đang dự phòng qua bảng V |
| 5 | Não boss: gắn `mon/vong.py` (nối sát), tránh Keo mình (cờ `"bay"` trong `nao/` đang tắt), Phi tiêu | `a749…` | Bản nháp thả 0 quả nối; đạt kiểm thì báo mã → main cho đánh ≤ 10 trận |
| 6 | Nhặt vàng sau khi boss chết hết sót (đang ~5 / 75 món) | `a4cf…` | Sửa offline bằng `san_boss/thu_nhat.py`, kiểm thật chung lô boss kế |
| 7 | Gộp phần chung 2 não vào `mon/`: Kim / pet, chống bịt lối, TinhDon (cửa an toàn để cuối, main duyệt mới gộp) | `a4cf…` | Đã chung: bảng V, vòng nối, dùng món (lớp tính), di_dung. Não chưa gắn hết (bảng ở cuối `mon_chung.md`) |

## TẠM DỪNG 15:56 (người dùng: sắp hết usage, fable tốn)
**Không gọi agent dậy tới khi người dùng cho.** Nối lại bằng SendMessage đúng mã (trí nhớ còn), không mở agent mới. Cho chạy TỪNG agent một để đỡ tốn.
| Agent | Xong (ước lượng) | Còn lại | Bản nháp ngoài git |
|---|---|---|---|
| HLM36 `ae4ed5f9a1952a8b0` | Đinh lướt ~50 %: đo thật 1 / 1 lượt lướt nổ đúng ô mà KHÔNG dính, không khiên (155450_luot, tốc 6); đứng yên góc dưới 1 / 1 không dính; giữa 2 cột dính 2 / 2. Đã gắn noi_vong, sửa lây nổ | đo thêm, code kiểu lướt vào `mon/don_no.py`; giữ lối ra sau từng quả; chốt mạng; quả cuối có mục tiêu thật; lô 2 trận | `nao_dong_bang/dang_do_1556/dl` |
| Não boss `a74959d5822e6145f` | ~75 %: 6 mục lô 9 đã viết trong bản nháp `nao_moi`, đang thêm bài kiểm lô 9 | chạy đủ bộ kiểm 2 bộ ô, đưa vào `nao_boss_moi/`, đóng băng, đánh thật | `nao_dong_bang/dang_do_1556/boss2/nao_moi` (gốc: `scratchpad/boss2/`) |
| Phần chung `a4cf6ccc8ad8453d8` | ~65 %: bảng V, Radar, Kính, lây nổ xong; đề xuất cửa an toàn đã viết | nhặt vàng (đang thử biến thể đường nhặt, `san_boss/thu_duong.py`), gộp Kim / lối thoát / TinhDon vào 2 não | `nao_dong_bang/dang_do_1556/chung` |

## Đang chạy
| Cái gì | Mã / lệnh | Xong thì |
|---|---|---|
| Agent săn boss + `mon/` | `a4cf6ccc8ad8453d8` | Chờ main chuyển mã não boss mới → xoá `san_boss/DUNG`, đánh 2 rồi ≤ 10 trận |
| Agent não boss | `a74959d5822e6145f` | Báo mã bản đạt kiểm |
| Agent HLM36 | `ae4ed5f9a1952a8b0` | Lô 2 trận → mổ → sửa, tới hết danh sách thì dừng |
| **Codex: video pro** | HẾT USAGE 15:55, mở lại 20:25. `scratchpad/cho_2026.sh` (PID 30910) tự chạy tiếp lúc 20:27; người dùng đổi tài khoản sớm hơn thì giết script đó rồi chạy 2 dòng `codex_nhom.sh` trong nó ngay | Log `scratchpad/codex_video.log`, báo cáo `tai_lieu/phan_tich/video/`. 38 trận: xong 11 (02 09, 15 14, nhóm 36, và 37 + 18 của nhóm 37); còn 27. Báo cáo đủ = có dòng `<!-- DU -->` |

- Nối agent bằng SendMessage theo mã; mất thì giao agent mới đọc file này.
- **Agent tư duy / viết code: luôn `model: "fable"`, `effort: "high"`** (người dùng 19/12 ~15:15). Phiên khởi động lại lúc 15:16 làm mất 3 agent cũ; 3 agent trên là bản mới, đúng luật này.
- **Phiên mở lại / reset: nối tiếp trước, đừng mở mới** (luật ở CLAUDE.md). 3 agent cũ bị ngắt 15:16 (`a3e30df975f4bbcf0` HLM36, `a843a28e5978d7b94` não boss, `ad13f3a853b6d0687` phần chung) đã được gọi dậy chỉ để bàn giao vào `tai_lieu/ban_giao/`; 3 agent fable làm tiếp.
- Việc chạy lâu (Codex, đánh trận): mở bằng `do_dac/chay_roi.py LOG lenh…` để không chết theo phiên.
- **Codex đứt giữa chừng thì LÀM TIẾP, đừng chạy lại từ đầu.** Video: chạy lại cùng lệnh `codex_nhom.sh` (báo cáo ghi dần sau từng trận, dùng lại ảnh đã cắt; `codex exec resume` không dùng được cho video vì phiên toàn ảnh 27 MB bị cắt kết nối). Việc ít ảnh (review bản ghi): `codex exec resume … <id> -`, id ở dòng `session id:` đầu log.
- **Codex hết usage** ("out of credits") thì script tự dừng → báo người dùng; người dùng 15:24: ĐỢI họ đổi tài khoản, Claude KHÔNG làm thay phần phân tích. Người dùng báo đổi tài khoản → chạy lại (tự bỏ qua cặp đã có báo cáo):
  `cd tai_lieu/video_pro2`, rồi mỗi dòng 1 luồng chạy rời:
  `python3 ../../do_dac/chay_roi.py /tmp/codex_roi.log bash ./codex_nhom.sh "36 08 20 34 38" "37 18 32 28 33" "35 03 05 22 19" "16 24 01 12"`
  `python3 ../../do_dac/chay_roi.py /tmp/codex_roi.log bash ./codex_nhom.sh "31 06 26 41 23" "27 30 42 13 43" "04 29 39 21 40"`
  Dừng êm: tạo `tai_lieu/video_pro2/DUNG_VIDEO`. Đề bài review mẫu: `tai_lieu/de_bai/`.

## Review Codex: BẮT BUỘC sau mỗi lô, main tự làm (từng quên, người dùng nhắc 12:45)
Lô xong → Codex review độc lập → chuyển lỗi cho agent → mới đánh lô kế của bản sửa.
| Não | Đã review | Kế tiếp |
|---|---|---|
| Boss | lô 1, 4, 6, 9 (đã chuyển lỗi: 6 mục cho `a749…`, bảng V nuốt Space + Radar + Kính cho `a4cf…`) | lô của bản não kế |
| HLM36 | lô 1; lô 2 (11 trận); lô 3 (9 trận 130044 → 150751, đã chuyển lỗi cho `ae4e…`) | lô bản kế sau `3a635f4c` |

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
