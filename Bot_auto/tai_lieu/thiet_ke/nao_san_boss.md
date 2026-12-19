# Não săn boss (Dark Hero / Super Fighter): NGƯỜI DÙNG ĐÃ DUYỆT 19/12/2026
19/12/2026. Nền: [boss_tong_hop.md](boss_tong_hop.md), luật chốt: [CHOT.md](../../CHOT.md) mục 11.

## Ý chính
Xả đồ để hạ nhanh; có khiên thì áp sát đánh, hết khiên thì về não né đang có (10 trận 0 dính). Dùng lại nguyên phần đọc bộ nhớ,
bản đồ nguy hiểm, tìm đường, cửa an toàn. Cửa an toàn thêm 1 điều: khiên đang bật (đọc được số ms còn lại) thì tia tắt trước khi
hết khiên, trừ biên, không tính là dính.

## Tìm boss
BLUEE chủ phòng Đại chiến, mời xyztt, vào trận → nhận boss bằng bộ nhớ ngay lúc đếm ngược. Chắc chắn bàn thường: 2 nick thoát, tạo
lại. Chưa rõ: ở lại, coi như có boss. Ghi số lần vào và loại boss gặp.

## Bài đánh
1. Boss ở cùng hàng / cột, tia không bị chắn, không đang khiên / bất tử, mình còn đường → mở đợt.
2. **Sâm bấm NGAY khi trận bắt đầu chạy** (người dùng 19/12), rồi lao vào đánh luôn trong 15 s đó; mỗi trận chỉ 1 Sâm.
3. **Đòn 1:** khiên bật (xác nhận trong bộ nhớ) → đặt Đinh dưới chân → thả bóng lên ô có Đinh: nổ ngay, boss không kịp né.
4. **Đòn 2:** Bóng điều khiển kiểu NHANH: boss đang (hoặc trong ~0,2–0,5 s nữa) nằm trong tia thì đặt, bước ra khỏi tia rồi Space ngay; có khiên thì
   Space luôn. KHÔNG đặt sẵn rồi chờ (người dùng 19/12).
5. Giữa hai đòn: nối bóng thường chặn lối boss.
6. Boss vừa dính → thoát nhốt → ra chiêu: nước phủ gần cả bàn **2,98 s sau** (đo 19/12, 1 trận). Khiên chỉ 2,97 s nên **không bật ngay,
   bật sao cho phủ đúng lúc nổ tới khi tia tan**; hoặc chạy ra ô cách > 10 cột. Boss đang khiên trứng / mờ: không phí đồ.
7. **Boss bị nhốt: lao tới CHẠM là giết ngay** (người dùng 19/12). Hai lần đầu nó tự thoát sau ~0,55 s nên phải đang ở sát mới kịp; khiên đang bật
   thì chạy xuyên tia tới chạm. Mình bị nhốt: Kim. Hết đồ: né + nối bóng thường.
8. Boss chết: vẫn né tia; **túi vàng ĐỎ (100k, mỗi người 1 túi) lấy trước**, 2 nick chia 2 túi khác nhau; có túi rồi thì nhặt
   vàng lẻ tới hết giờ.

Số món tối đa 1 trận (ITEMS.md): Khiên 2 + Khiên Plus 3 (3 s mỗi cái), Khiên đội 1 (5 s), Đinh 3, Bóng điều khiển 3, Sâm 1, Kim 1.
Vậy có ~20 s miễn nước và 6 đòn nổ chủ động; Dark Hero trong video chết sau 4–5 lần trúng, Super Fighter chưa biết.

## Chưa biết, phải đo
- Boss nằm ở đâu trong bộ nhớ (danh sách người hay ô boss riêng): ghi thô ngay trận boss đầu.
- Đinh + bóng nổ trễ bao lâu; trễ bấm kích Bóng điều khiển; khiên nối khiên có hở không.
- Keo, Bẫy có ăn boss không. Số lần trúng để Super Fighter chết.

## Người dùng chốt (19/12/2026)
- xyztt **chỉ né** trước, BLUEE đánh; ổn rồi mới cho xyztt đánh cùng.
- **Săn boss luôn**, gặp con nào tập trên con đó (không tập trên máy Cực khó trước).
- Đòn áp sát đúng thứ tự **khiên → Đinh → bóng**.
- Cho xếp 8 ô BLUEE: Khiên, Khiên Plus, Khiên đội, Đinh, Bóng điều khiển, Sâm, Kim, Radar; Lò xo sang ô góc. Món thiếu: báo số
  lượng + giá rồi mới mua.

## Chia việc
- `san_boss/` (agent 1): xếp đồ, đăng nhập xyztt, vòng tìm boss 2 nick, nhận boss, ghi thô trận boss.
- `nao_boss/` (agent 2): não đánh boss, kế thừa `nao/`. **Không sửa `nao/`** (bản khoá 10 trận 0 dính).
- Gặp boss khi não đánh chưa xong: 2 nick chơi não né sẵn có + ghi thô, để có dữ liệu boss.

## Đo được sau 6 trận có não đánh (19/12): sửa lại bài đánh
- **Chạm chỉ giết ở LẦN NHỐT CUỐI:** Dark Hero lần 5 (3 / 3 trận hạ; chạm ở lần 1–4 không chết, thử 3 lần), Super Fighter lần 3 (1 trận).
- **Keo rất mạnh:** boss ~315 → ~65 px/s trong 2,3–12 s → thành đòn mở chính.
- **Bóng điều khiển nổ khi bấm SPACE** (người dùng xác nhận 19/12; Codex: 12 / 13 quả nổ sau Space, 5 / 5 lần tự dính đều do vậy).
- Đinh là đòn tốt nhất: 13 cái, 6–7 lần nhốt. Boss dính Keo mà không bám đánh thì phí (mất ~10 s / 21,6 s).
- Dark Hero rơi **chìa khoá (mã 99)** → nhặt thì 2 nick vào map thưởng 75 s; có giới hạn lượt mỗi ngày (có vẻ 5).
- **Túi đỏ: nhặt càng nhiều càng tốt** (đo lô 2, 6 trận): BLUEE ~5.600 vàng mỗi túi, 7 túi = 51.210. "Mỗi người 1 cái" là của RƯƠNG, không phải túi đỏ.

## Đánh boss quá chậm (người dùng 19/12/2026 ~10:15): NỐI SÁT GIỜ NỔ, thôi thả hết bom rồi chạy
"Dùng bị xịt, hay kiểu đặt full bom rồi chạy đi, nó né dễ quá, phải nối sát nó mới không né được."

**Đo (Claude, `san_boss/mo_bom.py`, 36 trận 19/12, nhiều bản code lẫn nhau):**
- Boss đang trong vùng nổ lúc bóng hiện thì rời ra sau: trung vị **0,17 s (Super Fighter), 0,19 s (Dark Hero)**; p75 ~0,35 s; p90 0,59 / 0,73 s.
- Bom chờ đủ ~3 s: Dark Hero 487 quả trúng 12 (2 %), Super Fighter 177 quả trúng 14 (8 %). Lô 4 (9 trận): Dark Hero 201 quả trúng 2.
- Nối khi gốc còn < 0,5 s, boss trong vùng: 5 / 19 trúng. Nối còn 0,8–1,5 s: Dark Hero 0 / 25, Super Fighter 7 / 21 → với Dark Hero coi như vô ích.
- Dark Hero dính nhờ: bom của CHÍNH NÓ 31, Đinh 19, bom đủ giờ của mình 11, Bóng điều khiển 5, nối 2. Khoảng cách 2 lần dính: trung vị 7,6 s, dài nhất 82 s.
- Món xịt: 31 / 80 lần bấm Keo không thấy Keo trên sàn sau 0,3 s (5 lần vì ô đã có bẫy). Trận 095341 giây 14,9: bấm Đinh lên ô đang có Keo → từ chối, phí luôn 1 khiên.

**Cách đánh mới:**
1. Bom thường là GỐC, không phải đòn: rải gốc lệch giờ quanh boss, **luôn giữ 1–2 suất để nối**; cấm thả hết suất rồi bỏ đi.
2. Nối khi gốc còn ~0,3–0,5 s, đúng lúc boss trong vùng; chấm bằng **giờ boss cần để ra hết vùng nổ từ chỗ nó đứng** so với giờ còn lại, không chấm bằng đoán vị trí.
3. Ưu tiên chỗ boss khó ra: hành lang, sát tường, hai bom chéo hàng + cột bịt cả lối bước ngang.
4. Keo trước rồi nối: boss còn ~65 px/s thì ra vùng mất lâu hơn nhiều lần. Không đặt Đinh / Keo lên ô đã có bẫy; món hụt thì đổi ô, không bấm lại chỗ cũ.
5. Gài để boss dính bom của chính nó (nguồn dính số 1): khi nó vừa thả, bịt lối ra của nó.
