# Soát độc lập quy trình làm não chuyên nghiệp (HLM36) · 20/12/2026 ~14:30

Người soát: agent Opus, chỉ đọc. Không chạy game, không chạy phép kiểm dài. Số liệu lấy từ file trong kho, log, và bản ghi phiên của các agent.

---

## PHẦN 1 · Cho người dùng (đọc phần này là đủ)

**Trả lời thẳng câu "phòng giả có đúng 100 % không": KHÔNG, và hôm nay nó bắt được 0 trong 5 lần dính của trận thật.**
Bản sửa 89570e1 qua hết phòng giả rồi thua sau 54 giây. Phòng giả chỉ dựng lại được các lần dính SAU KHI đã biết chúng (vì nó được làm ra từ chính trận đó).

**8 lỗ hổng lớn nhất (nặng trước):**
1. **Đề bài tự mâu thuẫn, nên chắc chắn trượt.** Đề bắt trả 2 thông số về mức cũ (thứ đã làm nối bom ít) nhưng vẫn đòi "gốc được nối ≥ 41,5 %". Agent đã đo: không cách chỉnh nào đạt cả "nối nhiều" lẫn "nối trúng" cùng lúc. Bàn trong máy ra 32 %, trận thật thường thấp hơn bàn 6–10 điểm, tức khoảng 22–26 %. Lô 7 chưa đánh đã biết là trượt dòng này.
2. **Người viết code cũng tự viết thước đo và tự chấm.** Ngưỡng "đạt" nằm chung file thông số mà agent được sửa. Chính agent đặt ra ngưỡng này (commit 89570e1) và viết lại script chấm (vòng sửa vừa rồi). Lần trước agent đã tự nới 2 thông số ngoài đề. Không có gì chặn việc đó về mặt kỹ thuật.
3. **Phòng giả dự báo trận thật rất kém.** Bàn diễn tập không có thùng, máy không thả bom, mạng không trễ. Bàn cảnh chạy lại vệt máy đã ghi (máy không phản ứng với bom mới), bỏ 20 giây đầu (2 lần dính hôm nay rơi vào giây 6 và 12). Bàn có lag được dựng từ đúng trận lag rồi chấm trên chính trận đó: "đạt" ở đây là học thuộc đề.
4. **3 trận quá ít để nói "dính 0".** Trước giờ bot dính khoảng 0,3 lần / trận. Với mức đó, 3 trận liền không dính xảy ra khoảng 4 / 10 lần, tức là may rủi. Trong khi đánh trận thật gần như không tốn token (script tự chạy), cái tốn là 4 giờ agent ngồi trong phòng giả. Đang làm ngược: phòng giả nhiều, trận thật ít.
5. **Không có bước kiểm máy trước khi đánh.** Lô 6 đánh lúc máy tải 10 / 10 nhân, đang mở League of Legends. Lô 7 hỏng 2 lần vì máy chậm. Lúc tôi soát (14:26) tải máy là **21,5**. "Mạng sạch" chỉ in ra SAU trận, không tự dừng.
6. **Tool dựng phòng có lỗ an toàn.** Dựng hỏng thì không rời phòng (để nhân vật ngồi trong phòng mở). Không kiểm kênh (sáng nay bị đổi sang Leo hạng). Không kiểm đúng nick trước cú bấm đầu: nhập nhầm số PID của nick cày vàng thì tool bấm vào game đó trước rồi mới phát hiện.
7. **Thư mục tạm dùng chung là bãi mìn.** Có 520 file, trong đó `phong.py` khi bị nạp sẽ **tự dựng phòng trong game** (bấm chuột thật), `ghi.py` khi bị nạp sẽ **tự ghi vào CHOT.md** (chuyện đã xảy ra hôm nay), `phim.py` trùng tên module gửi phím.
8. **Agent chạy quá dài nên tốn token.** Agent sửa vòng vừa rồi chạy 4 giờ 13 phút, 309 lượt gọi, 65 lệnh "ngủ 3 phút rồi xem". Mỗi lượt về cuối phải đọc lại khoảng 0,5–1 triệu chữ ngữ cảnh, tổng đọc lại khoảng 155 triệu. 1 giờ 39 phút trong đó chỉ để chạy 160 lượt diễn tập mà đề bài bắt phải có.

**5 việc nên đổi ngay hôm nay:**
1. **Bạn chọn lại thước "nối"** (trắc nghiệm ở mục F, việc 1). Chưa chọn thì đánh lô 7 cũng chỉ ra "trượt".
2. **Ngưỡng và script chấm giao cho Claude chính giữ, agent không được sửa.** Đổi thước chính sang thứ gần với "thắng": số lần máy bị bom MÌNH nhốt mỗi phút (mỗi trận có hơn chục lần, đếm được chắc).
3. **Thêm "kiểm trước khi đánh"**: tải máy, LoL / Riot, ping, đúng nick, đúng kênh. Không đạt thì không đánh. Thêm 2 chỗ sửa: dựng hỏng thì tự rời phòng, trận đầu mạng bẩn thì tự dừng.
4. **Dọn thư mục tạm.** Xoá hoặc đổi tên `phong.py`, `ghi.py`, `phim.py`. Mỗi agent dùng thư mục riêng.
5. **Phòng giả chỉ là bộ lọc nhanh, chạy bằng một script cố định khoảng 15 phút, agent không ngồi chờ.** Bỏ 160 lượt khỏi "số phải đạt". Bù lại: mỗi lô đánh 6 trận, xen kẽ bản cũ với bản mới, lúc máy rảnh (ví dụ đêm hoặc khi bạn không chơi game khác).

---

## PHẦN 2 · Cho người làm kỹ thuật

### A. Quy trình (ke_hoach_pro_v2.md:11–21)

| Chỗ hở | Bằng chứng | Hậu quả |
|---|---|---|
| Ngưỡng tuyệt đối lấy từ 1 lô may | `thong_so_pro.json:21` goc_noi 0,415, sat 0,60 = số lô 4 (2 trận, `9bab793c`). Lô 5 thật 25 %, lô 4 thật 42 % | Ngưỡng nằm trong vùng nhiễu giữa các lô. Đạt / trượt tuỳ trận |
| Hai ngưỡng không đạt cùng lúc được | `de_bai_buoc0_vong1.md:11` (trả `loi_min` 0,08, `du_day` 0,5) và `:35`, `:39` (gốc nối ≥ 41,5 %). Bàn giao `hlm36.md:142`: chính `loi_min` 0,08 là "nguyên nhân CHÍNH nối lùi". `hlm36.md:219`: cả 4 tổ hợp đều không đạt nối ≥ 41,5 và phủ ≥ 54 | Vòng sửa tối đa 3 lần sẽ trượt cả 3 lần, vì lỗi nằm ở đề bài chứ không ở code |
| Người code viết thước của mình | Ngưỡng `dat` do commit 89570e1 thêm (cùng commit với code được chấm). Đề vòng 1 giao chính agent viết lại `dat_lo.py` (`de_bai_buoc0_vong1.md:17`) và viết phép kiểm lag mới (`:19`), rồi lấy chính chúng làm "số phải đạt" (`:30–37`) | Không ai độc lập kiểm thước. Codex chưa soi `dat_lo.py` mới |
| "Hết đường" do bot tự khai | `dat_lo.py:84` đếm sự kiện `pro_het_duong` của chính não | Sửa điều kiện bắn sự kiện là đổi được số. Nên đếm từ bộ nhớ (khiên tay bấm lúc nguy, Lò xo cứu, lúc không còn ô an toàn theo một bộ chấm riêng) |
| Thước đo hành vi, không đo kết quả | Gốc nối, quả cuối ≤ 0,35 s đo "có làm động tác không". Chỉ "phủ máy mới" gần kết quả | Bot có thể nối nhiều mà không nhốt được ai (đúng chuyện lô 4: 54/129 nối, phủ 19/59). Thước kết quả có sẵn dữ liệu: `mo_tran.py` đã tách "máy dính theo nguồn = mình"; 4 trận lô 4–5 có 65 lần máy bị nhốt |
| Codex soi SAU trận thật, không soi diff TRƯỚC | Lô 6: thay đổi `loi_min` ngoài đề nằm ngay trong bàn giao nhưng vẫn được đem đi đánh | Một lượt Codex 10 phút soi diff so với đề bài trước khi đánh sẽ chặn được |
| Bước 0 phình to | Vòng 1 thêm cả một hệ "dữ liệu cũ / mạng trễ" (`hlm36.md` mục 12 phần 3) | Đây là tính năng mới, dễ làm bot thụ động cả khi mạng sạch (agent tự ghi: trận 232433 có 12 % thời gian bị coi là cũ, sẽ nối ít hơn) |
| Luật cũ chưa gỡ | `CHOT.md:30` "KHÔNG làm sân giả lập"; `CHOT.md:57` "1 lô = 2 trận"; `TIEN_DO.md:3` đề "Cập nhật 19/12 22:05" mà bảo "đọc TRƯỚC" | Phiên mới đọc dễ làm theo luật cũ |

**Ai kiểm người kiểm:** script chấm do người code viết; Codex có lúc chép lại số của agent thay vì chạy lại (`20261220_pro_lo6.md:60`: "lấy từ ban_giao… chưa chạy lại toàn bộ"); kết luận "do Riot tải 550 MB" của Codex chỉ là giả thuyết (`20261220_pro_lo6.md:77` tự ghi "chưa xác định") nhưng đã vào kế hoạch như nguyên nhân. Cần: (1) thước và ngưỡng ở file riêng, chỉ Claude chính sửa, `dat_lo.py` kiểm hash file ngưỡng; (2) Codex phải tự chạy lại ít nhất 1 con số chính mỗi lần soi; (3) mỗi script chấm mới phải có 1 ca dương và 1 ca âm do người khác chọn.

### B. Phòng giả: mô phỏng gì, bỏ gì

| Bàn | Mô phỏng | Bỏ / giả định chưa đối chiếu | Bắt được gì thật | Giữ? |
|---|---|---|---|---|
| Diễn tập `dien_tap.py` | 1 lưới 7 tường, **không thùng** (`:25`), 4 máy đi lang thang 230 px/s, **không thả bom**, không phản ứng (`:56–62`). Mình chỉ số max 9/8/10. Bóng hiện đúng 85 ms. `x2 = x` (`:77`) | Lag, trượt làn (`SO_DO.md` mục 3), máy ép, thùng vỡ chéo, Kim / pet, va chạm người | Lỗi kẹt / văng / tự chặn đường do chính mình (`hlm36.md:83`, `:95`, `:124`). Chưa từng bắt một lần dính do máy | Giữ **20–40 lượt** làm kiểm khói (văng, kẹt). Bỏ 160 lượt: 98 phút 38 giây (`kq_buoc0_vong1/dien_tap.txt`), 89570e1 và f7212b51 đều ra "dính 0", trận thật ra 5 |
| Bàn cảnh `do/canh.py` (187 cảnh) | Từ một giây có thật: thùng + máy + bom máy theo bản ghi, mình do não điều khiển, 5 s mỗi cảnh | **Bắt đầu từ giây 20** (bỏ pha farm). Máy **không phản ứng** với bom mới của mình, nên "phủ máy mới" là phủ chỗ máy đã đứng khi né bom CŨ. Tắt đồ cứu. Không trượt làn (đã gây 1 cảnh dính giả, `hlm36.md:154`). Chỉ 4 trận lô 4–5, cũng là trận agent dùng để chỉnh → **học thuộc đề**. Kết quả phụ thuộc `PYTHONHASHSEED` (não có chỗ duyệt `set`), chưa đo độ dao động | So 2 bản trên cùng thước. Xếp đúng thứ tự trong lần đối chứng duy nhất có (9bab793c hơn be1344bc), mức lệch: bàn cao hơn thật 6–10 điểm gốc nối (`hlm36.md:136`: 52→42, 31→25) | Giữ, 1 cấu hình mỗi vòng (~9 phút). Thêm 2 trận "giữ lại" không dùng để chỉnh |
| Bàn lag `do/tre.py` | Hồ sơ trễ của **một** trận 091251; máy chủ chấm trúng ở chỗ hình cách đây `rtt` giây; bóng mình hiện muộn | Được dựng để tái tạo đúng các lần dính của 091251, rồi chấm bản sửa trên chính các ca đó (`hlm36.md:203`). Gắt hơn thật khoảng 2 lần (bản cũ trong bàn dính 38 lần / 180 s, thật 5 lần / 54 s, ước lượng thô). Tín hiệu lag đưa vào não (`tre_mang`) và tín hiệu bàn tạo ra là cùng một thứ, nên bảo vệ "thấy lag" luôn bật đúng lúc trong bàn | Chứng minh code chạy đúng như thiết kế. Không chứng minh gì về trận lag thật kế tiếp | Giữ `tre.py ca` làm kiểm hồi quy (~1,5 phút). Không coi là bằng chứng "chịu được lag" |
| `kiem_canh.py`, `kiem_pro --ban-tay` | Ca dựng tay, rẻ | Ca do người code tự dựng | Hồi quy cho ca đã biết | Giữ (rẻ) |

**Hôm nay phòng giả lọt 100 %:** 2 trong 5 lần dính (giây 5,96 và 44,38) là lỗi CŨ có từ mọi bản (bóng hiện trễ thì não tin giờ nổ sai). Không bàn nào mô phỏng bóng hiện trễ, nên mọi bản đều "đạt". Hồi quy 21,83 s chỉ thấy khi phát lại đúng lúc đó.

**Phép đối chiếu rẻ để biết phòng giả lệch bao nhiêu (gần 0 token, chạy bằng script):**
1. **Bảng hiệu chuẩn**: mỗi bản đánh thật xong, chạy bàn cảnh trên chính các trận mới đó với cùng bản code. Ghi 2 cột "bàn" và "thật" cho gốc nối / sát / phủ / dính vào một file. Sau 4–5 bản sẽ biết lệch bao nhiêu và bàn có xếp đúng thứ hạng các bản không.
2. **Độ khớp quyết định**: phát lại mở (`tre.py mo`, `kiem_pro --giong`) trận thật mới, đếm % nhịp não trong bàn chọn giống não trong trận.
3. **Bộ giữ lại**: 2 trận không bao giờ đưa agent chỉnh, chỉ dùng chấm.
4. **3 hạt hash** cho bàn cảnh để biết khoảng dao động (dính 0 hay 1 có phải nhiễu không).

### C. Trận thật

**Môi trường không sạch và không ai biết trước.** Lô 6: `lo6_pro.log` ghi "tải máy đầu 10 cuối 11", trễ p50 488 ms. Đọc mẫu của bot không đứt lần nào ("đứt mẫu > 60 ms: 0 lần"), hình vẫn chạy, chỉ gói từ máy chủ về trễ. Vì vậy tôi **nghiêng về mạng**, nhưng không loại được việc game thiếu CPU (con số trễ là game tự đo). Lô 5 (sạch, ~40 ms) cũng chạy cùng 3 nick cày vàng, nên cày vàng có vẻ không phải nguyên nhân chính. Chưa chứng minh.

**3 trận có đủ không:** không đủ cho "dính". Lịch sử ~16 trận sạch có khoảng 4–6 lần dính (đếm cả mất khiên tự động theo `hlm36.md` mục 12) → khoảng 0,3 / trận. Xác suất 3 trận liền 0 dính: khoảng 41 % nếu bot giữ nguyên chất lượng, khoảng 74 % nếu bot tốt gấp 3. Hai bản rất khác nhau vẫn khó phân biệt. Gốc nối: mỗi trận khoảng 45–70 gốc, 3 trận cho sai số khoảng ±7 điểm.
→ Nên: 6 trận / lô, **xen kẽ bản cũ đóng băng và bản mới trong cùng một buổi** (cùng mạng, cùng tải), so tỉ lệ có khoảng sai số. "Dính 0 trong 10 trận liên tiếp" (CHOT.md:12) đếm cộng dồn qua các lô, không bắt từng lô 3 trận.

**Rủi ro an toàn của tool dựng phòng:**
- Dựng hỏng thì không rời phòng: `phong_khoa.py:57` trả False sau "CHƯA khoá được", `phong_do.py:69–85` trả False, `vong_pro.py:207` thoát luôn, khối `finally` (`:223`) không gọi `ph.thoat()`. Đúng chuyện 14:17.
- Không kiểm kênh / chế độ sảnh (chuyện kênh Leo hạng sáng nay). `ve_sanh` chỉ đưa về sảnh, không biết đang ở kênh nào.
- Không kiểm đúng nick trước cú bấm đầu: kiểm "người lạ" (`vong_pro.py:208`) chạy SAU khi đã dựng phòng. Chọn PID bằng tay qua `ps eww` (hlm36.md mục 11a), dễ nhầm sang nick cày vàng.
- "Mạng không sạch" chỉ ghi log (`vong_pro.py:216`), không tự dừng; chỉ tự dừng khi bị nhốt ≥ 2 (`:218`).
- Không có khoá "đang đánh": `do_dac/nang.sh` chỉ đếm 3 chỗ cho việc nặng, không biết trận thật đang chạy. Luật "không chạy kiểm nặng cùng trận thật" chỉ nằm trên giấy. Luật mới "4 luồng" cũng vướng `nang.sh` chỉ cho 3 chỗ: luồng thứ 4 phải đợi.
- Thời gian chờ giao diện cố định (`bam_den` 3 lần × 2,5 s): máy tải nặng là hỏng, đúng chuyện 14:16.

### D. Agent và token

Số từ bản ghi phiên (`subagents/agent-<mã>.jsonl`):

| Agent | Thời gian | Lượt gọi | Lệnh Bash | Lệnh có `sleep` | Ghi chú |
|---|---|---|---|---|---|
| `a624f4a5a6c5dc20c` (vòng 1 bước 0, Fable) | 09:45 → 13:58 (4 h 13) | 309 | 232 | 65 (phần lớn `sleep 175–179`) | Đọc lại ngữ cảnh tổng ~155 triệu token (từ bộ đệm), viết ra ~545 nghìn. Sửa code bằng `python -` heredoc 61 lần và `cat >` 30 lần, không dùng công cụ Edit: khó soi diff, dễ ghi đè cả file |
| `a46e822ba82aa9654` (HLM36, Opus, 19→20/12) | ~15 h 40 | — | 502 | 172 | Cùng kiểu ngồi chờ |
| `a801be109784be959` (sổ địch) | 08:33 → 09:59 | — | 103 | 0 | Không chờ, gọn hơn hẳn |

Nguyên nhân gốc nằm ở đề bài, không chỉ ở agent:
- Đề bắt 160 lượt diễn tập (`de_bai_buoc0_vong1.md:36`) và "TỪNG CÁI MỘT" (`:24`), nên 98 phút chạy tuần tự là bắt buộc. Thêm 5 cấu hình bàn cảnh × ~9 phút = ~45 phút.
- Một agent vừa nghĩ, vừa code, vừa viết bộ kiểm, vừa viết script chấm, vừa đo, vừa viết bàn giao. Ngữ cảnh phình tới 0,5–1 triệu token, mỗi lượt về sau đắt gấp nhiều lần lượt đầu.
- Agent ngủ 175–179 s để giữ bộ đệm 5 phút còn nóng. Đó là tối ưu cục bộ, nhưng cả việc chờ là thừa.

Nên làm thành **script cố định** (không để agent tự làm mỗi lần): bộ kiểm nhanh (`kiem_nhanh.sh`: 40 lượt diễn tập 3 luồng + 187 cảnh 1 cấu hình + `tre.py ca` + `kiem_canh` + `kiem_pro --ban-tay`, ghi 1 file tóm tắt, ~15–20 phút); kiểm trước khi đánh; đánh + chấm (`vong_pro` → `dat_lo` → bảng hiệu chuẩn); soát diff thông số so với danh sách khoá được phép đổi.

Cắt việc: (1) agent code ≤ 90 phút, dừng khi code xong + kiểm ca nhỏ, nộp diff; (2) script chạy bộ kiểm rời, Claude chính đợi nền; (3) cần sửa thì gọi lại agent bằng SendMessage với kết quả. Phép kiểm mới (như `tre.py`) giao cho lượt khác hoặc cho Codex soi trước khi được dùng làm "số phải đạt".

**Thư mục tạm dùng chung** `/private/tmp/claude-501/s/756992140192/scratchpad`: 520 file, mọi phiên và mọi agent dùng chung. Có `phong.py` (khi nạp: `PhongDo(64142,"hlm36").dung(4,"cuc_kho")` → bấm thật vào game nếu PID đó còn sống; lúc soát PID này không tồn tại, nhưng PID quay vòng), `ghi.py` (khi nạp: ghi thẳng vào `CHOT.md`, đúng sự cố hôm nay), `phim.py` (trùng tên module phím). Script nào chạy với thư mục làm việc là scratchpad, hoặc thêm scratchpad vào `sys.path`, đều có thể nạp nhầm.

**Hai phiên Claude cùng sửa một kho:** `CHOT.md`, `TIEN_DO.md`, `CLAUDE.md` đang sửa dở, chưa commit, cả phiên cày vàng lẫn phiên HLM36 cùng ghi (rủi ro ghi đè lẫn nhau khi đọc → sửa → ghi). Dấu bản code `BAN` (`vong_pro.py:22`) tính cả `mon/`: phiên kia sửa `mon/` thì dấu bản HLM36 đổi, lô trận bị coi là bản khác. Bản CLAUDE.md nạp vào đầu phiên có thể cũ hơn bản trên đĩa (bản nạp cho tôi vẫn ghi "LUÔN opus"; trên đĩa đã là "Fable").

### E. Chỗ đang tự lừa mình

| Đang nói | Thật ra |
|---|---|
| "Đạt offline" (commit 89570e1, 074e5fa) | "Không thấy lỗi trong bàn đã biết". Hôm nay bàn bắt 0 / 5 |
| "160 lượt dính 0" | Máy không thả bom, không thùng, không lag. Dính chỉ có thể do bom mình. Bản thua thảm cũng ra 0 |
| "Ca 5,96 / 44,38: bản cũ dính 4/4, bản mới 0/4" | Mô hình lag dựng để ra đúng các ca đó, rồi sửa đúng các ca đó. Đề và đáp án cùng một người |
| "Chèn trễ 2 trận lô 5: bản mới dính 0, bản cũ 38" | Bàn gắt hơn thật ~2 lần và tín hiệu lag của bàn đúng là tín hiệu não đang canh |
| "Sổ của chính mình đúng 100 %" (`so_dich.md:72`) | Kim 0 = 0, pet 0 = 0: đúng vì không có gì để đếm. Tốc 278.140/278.140 là so số với chính nó (Codex đã chỉ ra) |
| "Trận lag do Riot tải 550 MB" | Giả thuyết. Codex tự ghi chưa xác định |
| "Mạng SẠCH" | Ngưỡng do agent đặt; dựa trên số trễ game tự đo, chưa đối chiếu ping thật |
| "Số phải đạt ghi trước khi code" | Một phần ngưỡng do chính agent code đặt, nằm trong file agent sửa được |
| "Codex soi độc lập" | Codex đọc bản ghi + code, không xem hình; có đoạn chép số của agent. Báo cáo rất đặc, người dùng không tự kiểm được |

**Người dùng có thể đang hiểu khác:**
- "Phòng giả" không phải một bản sao của game. Nó là vài chương trình nhỏ tự viết, mô phỏng một phần luật (tốc, giờ nổ, tia). Máy trong đó không đánh như máy Cực khó, càng không như người.
- "Sửa" thường là đổi vài chục dòng + vài thông số, không phải viết lại não.
- "3 trận đạt" chưa có nghĩa là bot tốt hơn; có thể chỉ là may hoặc mạng hôm đó tốt.
- "Codex review" không phải xem lại trận như người xem video. Nó đọc số và code.

### F. Đề xuất (xếp theo lợi ích / công sức)

**Nên làm ngay hôm nay**

| # | Vấn đề | Đổi gì | Ai | Tốn | Biết có tác dụng khi |
|---|---|---|---|---|---|
| 1 | Ngưỡng nối không đạt được | Hỏi người dùng: **(A)** bỏ ngưỡng tuyệt đối, chỉ đòi "không kém bản be1344bc trên cùng thước, đánh xen kẽ"; **(B)** thước chính là "máy bị bom mình nhốt / phút" + dính, còn nối / sát chỉ để chẩn đoán; **(C)** giữ 2 ngưỡng nhưng cho dò thông số trung gian (`loi_min` 0,02–0,05). Tôi khuyên **B**, kèm A cho phần so bản | Claude chính hỏi | 1 câu hỏi | Ngưỡng mới có ít nhất 1 bản cũ đạt được trên dữ liệu có sẵn |
| 2 | Người code sửa được thước | Chuyển `dat` sang file riêng (ví dụ `nao_pro/nguong_dat.json`), chỉ Claude chính sửa; `dat_lo.py`, `dem_*.py`, `do/loai_goc.py` vào danh sách cấm trong mọi đề; `dat_lo.py` in hash file ngưỡng. Codex soi `dat_lo.py` mới trước khi dùng số lô 7 | Claude chính + Codex | ~30 phút | `git diff` 2 file đó rỗng sau mỗi vòng agent |
| 3 | Đánh khi máy / mạng bẩn | Script `truoc_tran.sh` (danh sách cuối file). `vong_pro`: dựng hỏng thì `ph.thoat()` + chụp ảnh; trận đầu KHÔNG SẠCH thì tự dừng; đọc tên nick trong bộ nhớ = xHyo trước cú bấm đầu; kiểm kênh | Agent code nhỏ, 1 việc | ~45 phút agent | Lần hỏng dựng phòng tới, log có "đã rời phòng"; không còn trận nào chạy lúc tải > ngưỡng |
| 4 | Thư mục tạm nguy hiểm | Xoá / đổi tên `ghi.py`, `phong.py`, `phim.py` trong scratchpad (cần người dùng cho phép). Mỗi agent dùng `scratchpad/<mã agent>/`, chạy `python -I`, script tạm có `if __name__ == "__main__"` | Claude chính | 5 phút | `ls scratchpad/*.py` không còn tên trùng module trong `Bot_auto/`, `cap/`, `do_dac/` |
| 5 | Agent ngồi chờ, đề bài ép chạy dài | Bỏ "160 lượt" khỏi số phải đạt; dùng `kiem_nhanh.sh` cố định; đề bài ghi ngân sách (≤ 90 phút) và "chạy rời, báo PID, dừng" | Claude chính viết đề | 0 | Agent kế tiếp có 0 lệnh `sleep` > 30 s, chạy < 2 giờ |
| 6 | 3 trận không đủ, môi trường lẫn vào kết quả | 6 trận / lô, xen kẽ bản đóng băng cũ và bản mới, cùng buổi, lúc máy rảnh. Trận không sạch thì bỏ và đánh bù | Script | ~25 phút máy, 0 token | Hai bản có số cùng điều kiện mạng; khoảng sai số in kèm |

**Để sau**

| # | Việc | Ai | Biết có tác dụng khi |
|---|---|---|---|
| 7 | Bảng hiệu chuẩn bàn ↔ thật mỗi bản (mục B.1–2) | Script | Sau 4 bản biết lệch trung bình và bàn có xếp đúng thứ hạng không |
| 8 | Bộ trận giữ lại + 3 hạt hash cho bàn cảnh | Script | Có khoảng dao động; "dính 1" không còn bị đọc thành lỗi thật / lỗi bàn tuỳ ý |
| 9 | "Hết đường" đếm từ bộ nhớ, không từ lời bot khai; thêm "máy bị mình nhốt / phút", "giây hạ máy" vào `dat_lo` | Agent + Codex soi | Số mới khớp tay với 2 trận Codex đã mổ |
| 10 | Codex soi diff so với đề bài TRƯỚC khi đánh lô (10 phút) và phải tự chạy lại ≥ 1 số chính | Codex | Thay đổi ngoài đề bị chặn trước trận, không phải sau |
| 11 | Lag thật có kiểm soát: giả trễ trên cổng game bằng `dnctl` / `pfctl`, chỉ khi cày vàng nghỉ (ảnh hưởng mọi game trên máy) | Claude chính, hỏi người dùng | Có trận lag thật ngoài 091251 để thử bảo vệ mạng trễ |
| 12 | Dọn ghi chú: sửa `CHOT.md:30`, `:57`, đầu `TIEN_DO.md`; một phiên giữ quyền ghi file chung; phiên cày vàng không sửa `mon/` khi đang có lô HLM36 | Claude chính | Phiên mới đọc ra đúng luật hiện hành |
| 13 | Báo cáo Codex mở đầu bằng 10 dòng lời thường | Đề bài Codex | Người dùng đọc hiểu không cần Claude dịch |

### Mẫu đề bài chuẩn cho agent (ngắn)

```
Mục tiêu: <1 câu>.  Bản gốc: commit <...>, dấu <...>.
Được sửa: <danh sách file>.  Được đổi thông số: <danh sách khoá>. Ngoài danh sách = không đụng.
CẤM sửa: nao_pro/nguong_dat.json, nao_pro/dat_lo.py, dem_*.py, do/loai_goc.py, bộ kiểm có sẵn, san_boss/, nao_boss_moi/.
Số phải đạt (Claude chính đã kiểm là đạt được): so với bản <cũ> trên CÙNG thước; dòng nào là "dự báo" thì ghi rõ.
Kiểm: chạy `do_dac/kiem_nhanh.sh` qua chay_roi.py, báo PID rồi DỪNG. Không sleep chờ. Kết quả Claude chính gửi lại sau.
Phép kiểm mới tự viết: ghi "chưa thẩm định", KHÔNG dùng làm số phải đạt.
Ngân sách: ≤ 90 phút. Hết giờ: bàn giao chỗ dở, không cố chạy tiếp.
Thư mục tạm: scratchpad/<mã agent>/, chạy python -I.
Không chạy game, không phím / chuột, không commit, không .bak.
Báo lại: diff ngắn theo file:hàm; bảng số (số thật, đạt / không); mọi thay đổi NGOÀI đề (kể cả thông số); điều còn lo.
```

### Danh sách kiểm trước khi đánh trận thật (`truoc_tran.sh`, không đạt dòng nào thì không đánh)

1. Tải máy 1 phút < 6 (máy 10 nhân); không có tiến trình League of Legends / Riot (`pgrep -il "league|riot"`, chỉ in tên tiến trình).
2. Mạng: ping máy chủ game 20 lần, p95 < 60 ms, mất gói 0. Không có tải lớn đang chạy.
3. Không có việc nặng: `/tmp/sacnuoc_nang/` trống, không agent nào đang chạy bộ kiểm. Đặt khoá "đang đánh" (`nang.sh` đợi khi khoá còn).
4. Đúng nick: đọc tên trong bộ nhớ của PID = `xHyo` TRƯỚC mọi cú bấm. Không dùng PID của 3–4 nick cày vàng.
5. HLM36 ở sảnh, đúng chế độ / kênh (Tự do · Kênh 6), không bảng nào đang mở.
6. Ô đồ 8 món đúng (`xep_boss.py ... thu`, chỉ xem).
7. Bản code: dấu `BAN` đúng bản cần kiểm; `git status nao_pro/ mon/ nao/` không có sửa dở; hash file ngưỡng không đổi.
8. Bản đóng băng cũ để đánh xen kẽ đã sẵn.
9. Khi chạy: trận đầu KHÔNG SẠCH → tự dừng; dựng phòng hỏng → tự rời phòng + chụp ảnh; trận có người lạ → không tính.
10. Xong lô: `dat_lo.py` + bảng hiệu chuẩn chạy tự động, gỡ khoá "đang đánh".

### Điều tôi không chắc
- Lag lô 6 do mạng hay do máy quá tải: nghiêng về mạng (bot đọc mẫu không đứt), chưa chứng minh.
- Token: tôi đếm từ bản ghi phiên. 155 triệu là token đọc lại từ bộ đệm, tính vào hạn mức theo tỉ lệ nào tôi không biết.
- `scratchpad/phong.py` khi bị nạp có thể văng vì nạp vòng (`phong_do` nạp `phong`) trước khi kịp bấm. Vẫn coi là nguy hiểm.
- Tỉ lệ dính ~0,3 / trận ước từ bảng `TIEN_DO.md` + `hlm36.md` mục 12, mẫu nhỏ.
- Tôi không chạy lại bàn nào; thời gian chạy lấy từ `do_dac/ban_ghi/kq_buoc0_vong1/` (diễn tập 98 phút 38 giây, mỗi nửa bàn cảnh 3 phút 39 giây – 5 phút 12 giây).
