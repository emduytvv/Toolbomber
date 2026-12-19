# Video tool người khác: "auto fam hero 1 tiếng 6 triệu vàng" (xem 18/12/2026)

Nguồn: `~/Downloads/auto fam hero 1 tiếng 6 triệu vàng.mp4` (37 s, 1280x720, quay 15/12/2026 17:18). Khung tách + ảnh log
phóng to: `/private/tmp/claude-501/s/108735232485/scratchpad/video_hero/` (tạm, có thể mất).

## Tool của họ
- Tên: **SanBossHero 1.1.0: "Săn Boss Chiến binh truyền thuyết (Võ sĩ huyền thoại): 2 cửa sổ (kênh Tự do)"**. Windows, game
  **3.0.8** bản Windows, 2 cửa sổ game (2 acc). Góc dưới phải còn 1 tool khác của họ (farm PangLand 16: "chạy tới ô boss,
  Đinh + Khiên + bom", tự mua vật phẩm, "Đọc túi đồ", F10 / F11 dừng tất cả).
- Cài đặt: Acc Chính / Acc Phụ (kèm PID + số Sâm), Kênh 3 (Tự do), chế độ **Đấu thường FFA chỉ 2 acc**, map **Rừng 1**,
  **số máy 0**, "Chờ nhận diện (s) 2.0", "Nhặt vàng tối đa 45 s", "Acc Chính dùng Nhân Sâm + nhặt vàng sau khi hạ Boss".

## Cách chơi (đọc log)
1. Acc Chính tạo phòng FFA (log ghi số phòng + mật khẩu), mời Acc Phụ, chọn Rừng 1, vào trận. **Không có boss → cả 2 thoát
   ngay, tạo phòng mới.** Thống kê: vào 44 trận, 43 trận thoát, gặp boss 1 lần.
2. Gặp boss ("Chiến binh truyền thuyết", log ghi mã `p1160`, map `Forest00`):
   - Pha 1: **Acc Phụ dùng Nhân Sâm (tầm nổ 2 → 7)**, bật **Khiên áp sát boss (cách 1–2 ô)**, rải bom + **Đinh** (`pin`),
     **Keo** (`glue`, làm chậm), **Bẫy** (`trap`); bị nhốt thì **Kim** (`needle` / `needleplus`).
   - Acc Chính chạy né; **boss dùng Kim → cả map sắp nổ ~2,7–3,0 s sau → bật Khiên trước (2 đợt)**; "đang chạy né nhưng bị
     kẹt sắp nổ" → bật khiên.
   - Acc Phụ hết Sâm → đổi vai, Acc Chính dùng Sâm áp sát. **Hạ boss sau 24,5 s**, rồi "phát hiện 75 túi vàng (túi to 5) →
     lướt nhặt ngay", "vật phẩm rơi: loại [31, 32, 33, 34, 35]".
3. Kho đồ cực lớn: tshield còn ~2136 / ~1008, shield ~234, pin ~280, glue ~5064 / ~994, trap ~1562.

## Họ lấy trạng thái game bằng gì
Kết luận: **rất có thể đọc bộ nhớ tiến trình game** (hoặc gói tin), không phải nhận diện ảnh như mình. Bằng chứng:
- Log dùng **tên nội bộ tiếng Anh** của vật phẩm (`tshield`, `shield`, `pin`, `glue`, `trap`, `needle`, `needleplus`),
  **mã số** đồ rơi `[31..35]`, mã boss `p1160`, tên map nội bộ `Forest00`: những thứ này không hiện trên màn.
- Biết số chính xác: **tầm nổ 2 → 7**, "Nhân Sâm hết hiệu lực (tầm nổ về 2)", **đếm 75 túi vàng cả map** trong 1 khung.
- Bắt **sự kiện** "boss vừa dùng Kim lần 1 / 2", thời gian "sau 2,7 s / 3,0 s".
- Gắn tool theo **PID** từng game (21260, 18924); game Windows dễ đọc bộ nhớ (kiểu Cheat Engine).
- Vẫn có ô "Chờ nhận diện" → có thể dùng ảnh cho phần phụ (màn hình sảnh / phòng), còn trong trận thì đọc dữ liệu.
Mức chắc: cao là KHÔNG thuần ảnh; đọc bộ nhớ hay gói tin thì chưa phân biệt được (bộ nhớ khả năng cao hơn).

## Vì sao trông "ổn hơn" mình
1. **Thấy đúng 100 %, không trễ**: không sót bóng / bóng bị che / tia lệch (lỗi lớn nhất của mình).
2. **Không cần né giỏi**: Khiên + Kim + Sâm là lưới an toàn; log của họ cũng ghi "chạy né nhưng bị kẹt → bật khiên".
3. **Bài dễ hơn nhiều**: 1 boss mẫu cố định, 2 acc phối hợp, **0 máy**, map nhỏ; mình là Đấu trường **4 máy Cực khó, không
   khiên** (luật NÉ ở LO_TRINH).
4. **Kịch bản theo sự kiện** (boss dùng Kim → khiên đúng lúc), không phải não tổng quát.

## Bài học cho mình (chưa quyết, người dùng chọn)
- Vật phẩm làm lưới an toàn (khiên khi kẹt / khi biết sắp nổ toàn map) cho chặng farm / Dark Hero (sau NÉ).
- Kịch bản sự kiện riêng cho boss (Dark Hero / Chiến binh truyền thuyết), cuộn phòng tới khi gặp boss.
- Đọc bộ nhớ: mạnh nhất nhưng là can thiệp tiến trình game (rủi ro khoá nick cao hơn, trái ghi chú "không hack / không bẻ
  khoá"); trên macOS đọc bộ nhớ app khác cần quyền `task_for_pid` (khó hơn Windows nhiều). Chỉ làm nếu người dùng chốt.
