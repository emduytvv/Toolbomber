# Túi đồ, ô vật phẩm, trang phục – Sặc Nước Online

Cửa sổ 800×632, bản 2.9.6, ngày 15/12/2026. Mới xem, **chưa bấm nút TRANG BỊ / CHỌN NHIỀU / kéo thả**.
**Không bao giờ bấm `XÓA`.**

## Mở

Thanh dưới **CÁ NHÂN (660, 615)** → bảng "Cá Nhân". Thẻ phải: THÔNG TIN ~(530, 104), **VẬT PHẨM ~(620, 100)** (mở sẵn),
HỘI NHÓM ~(710, 104). Thẻ con của VẬT PHẨM (y 137): Thẻ ~(442), **Vật dụng ~(497)**, Trang bị ~(559), Biểu cảm
~(640), Ô chứa ~(710). Đóng: ĐÓNG LẠI ~(306, 553).

Bên trái: CHỌN NHÂN VẬT ▼ ~(306, 138), ảnh nhân vật, VÀNG (số đèn 7 đoạn ~(306, 357)), Tên, Sinh nhật, Giới tính,
Cấp, Bang hội.

## Vật dụng (đồ mang vào trận)

Nhân vật ở giữa ~(585, 282); xung quanh là các ô đồ đang mang:
- **8 ô có số** (góc trên-trái mỗi ô có số 1–8). Lúc xem: 1 Lò xo ~(585, 222), 5 Khiên ~(585, 184),
  6 Khiên Plus ~(466, 282), 2 Đinh bẫy ~(505, 282), 4 Khiên tự động ~(663, 282), 8 trống ~(702, 282),
  3 Nhân sâm ~(585, 341), 7 Bóng điều khiển ~(585, 377).
- 4 cụm 2×2 ô không số ở 4 góc (Cờ lê, Cá hộp, Thuốc, Kim đôi; Khoan, Khiên đội, Kim, trống; Keo dính, Radar,
  Phi tiêu, Kính soi; Khiên tự động đôi, Bình oxy, trống, Bóng tàng hình).

Túi đồ bên dưới: lưới 4 × 2 món, mỗi món có số lượng "x…" (vd. Khiên tự động x727, Phi tiêu x5472, Khoan x2434), trang
01–05 ở y ~541; nút CHỌN NHIỀU ~(556, 409), TRANG BỊ ~(620, 409), **XÓA ~(716, 409): không bấm**.

**Ô có số 1–6 ở đây = phím 1–6 trong trận** (người dùng xác nhận 15/12/2026). Thanh "CÁ NHÂN" trong trận lấy đúng theo
các ô này. Muốn đổi món ở phím nào thì xếp lại ô ở đây. Mỗi kiểu treo cần một cách xếp riêng (tool tự xếp trước khi
treo). Lúc BOT 2000 chạy (04:06) ô là 1 Bóng điều khiển, 2 Đinh, 3 Khiên tự động đôi, 4 Khiên tự động, 5 Khiên,
6 Khiên Plus; sau đó (04:18) đã bị đổi thành cách xếp ở trên.

## Xếp ô (làm được 15/12/2026): `treo/xep_do.py PID bot2000|bot800|darkhero [--thu]`

- **Kéo thả** món vào ô số (người dùng xác nhận; bấm trái / phải vào ô không làm gì). Kéo vào ô đang có món: **hai
  món đổi chỗ**. Kéo từ cụm ô góc vào ô số cũng đổi chỗ. Dylib BomberTool lệnh `keo X1 Y1 X2 Y2` (`chuot.keo`).
- **Khung 24 ô** (dò khung xám, mỗi ô 31×29, góc trên-trái): ô số 5 (570,173), 1 (570,208), 6 (451,268), 2 (490,268),
  4 (650,268), 8 (689,268), 3 (570,328), 7 (570,363); cụm góc: (455|494, 177|211), (646|685, 177|211),
  (455|494, 325|359), (646|685, 325|359). Toạ độ ước lượng ở mục trên lệch 4–7 px, đừng dùng.
- Nhận món: mẫu phần dưới-phải lòng ô (`mau_o`: y+9..27, x+9..29) vì ô số có chữ số đè góc trên-trái; ô số và ô góc vẽ
  hơi khác nên mỗi món có thể có 2 mẫu (`ten.png`, `ten__so.png`, `ten__goc.png` ở `treo/mau/do/`). Món đúng khớp
  1,00, món sai ≤ 0,64 (ngưỡng 0,8). Tool **tự học mẫu**: kéo xong mà món đổi chỗ không nhận ra thì lưu ảnh ô đó.
- Rê chuột vào ô: chú thích có **số món đang có** ("có 66"), giá, "Đã đặt lên ô vật phẩm".
- Cách xếp: BOT 2000 = 1 Bóng điều khiển, 2 Đinh, 3 Khiên tự động đôi, 4 Khiên tự động, 5 Khiên, 6 Khiên Plus;
  BOT 800 = 1 Khoan, 2 Lò xo, 3 Đinh, 5 Nhân sâm; **Dark Hero** (người dùng chốt 15/12) = 1 Radar, 2 Khiên Plus,
  3 Khiên, 4 Kim Plus, 5 Đinh, 6 Bóng điều khiển, 7 Khiên đội, 8 Nhân sâm + 2 món AUTO (Khiên tự động, Khiên tự động
  đôi) ở **ô góc** bất kỳ (`GOC` trong `xep_do.py`: ưu tiên ô góc trống, rồi ô góc có món kiểu này không cần). Đổi qua
  lại 7–8 s. BOT 2000 tự gọi bước này lúc bật.
- **Ô góc bị khoá** (nick chưa mở, HLM36 15/12/2026): cả 16 ô góc là nền xanh có hoa văn (không phải ô xám). Nhận bằng
  mẫu `treo/mau/o_goc_khoa.png` (phần `mau_o`, lệch trung bình < 10). Tool không đặt món AUTO được, báo THIẾU. Có lẽ
  mở bằng "Slot mở rộng" (shop trang 04, 9.000 vàng; BLUEE có 4) – **chưa thử, phải hỏi người dùng**.
- Ô trống (xám phẳng): độ lệch màu `mau_o` ~3; ô có món ≥ 20 (Kim nhỏ ~23).
- Kéo món từ túi vào ô số đang có món khác: món cũ **về túi** (không đổi chỗ sang ô khác).
- Chạy thật Dark Hero 15/12/2026 11:12–11:16: BLUEE xếp đủ 8 ô + Khiên tự động ở góc 5 (685,177), Khiên tự động đôi
  ở góc 6 (646,211); HLM36 xếp đủ 8 ô (kéo 7 món từ túi), 2 món AUTO **không đặt được** (ô góc khoá).
- Mẫu mới: `mau/do/radar__goc|__so`, `kim_plus__so`, `khien_doi__goc|__so`, `khien_tu_dong__goc`;
  `mau/tui/radar`, `kim_plus`, `khien_doi` (cắt `a[y+10:y+38, x+6:x+34]` của ô túi góc (x, y), giống mẫu cũ).
- **Món chỉ có trong túi** (không nằm trong 24 ô): lật túi (5 trang, nút trang y 541, x 488/524/558/592/626) tìm bằng
  mẫu `treo/mau/tui/` (ngưỡng 0,85), **kéo thẳng từ ô túi vào ô số** là được. Túi: 8 ô / trang, góc trên-trái
  (443|515|587|659, 415|474), mỗi ô 67×56; mẫu lấy phần giữa-trái (tránh NEW, dấu ✓, số lượng). Món đang mang có ✓.
- **Game vẽ trang túi chậm:** bấm trang rồi đọc ngay là ra trang cũ (đã tìm sai trang). Chờ vùng túi đổi rồi đứng yên
  2 khung (`lat_trang`). Đọc ô thì dời chuột ra chỗ trống (765, 300) trước, đọc 2 lần khớp nhau mới tin.
- Thử thật 15/12/2026 trên nick maingx (đang sai đồ, 3 món chỉ có trong túi): xếp đủ 6 ô BOT 2000.
- Chưa làm: món chưa có (không có cả trong túi) thì báo THIẾU; phải mua (`treo/mua_do.py`, SHOP.md) rồi chạy lại.
- **Cửa sổ 1200×932 (thử thật 15/12/2026, cả 2 nick, `xep_do.py PID darkhero --thu` rồi xếp thật):** `xep_do` đi qua
  `dylib/cua_so.CuaSo` (chụp thu về 800, bấm / kéo thả nhân toạ độ 1,5, con trỏ dời về góc trời sau mỗi cú bấm). Mẫu `mau/do/*.png`
  (cắt ở 800) ở 1200 chỉ khớp 0,81–0,94 (bóng điều khiển 0,82, Khiên Plus 0,81, ô Kim 0,36 = không nhận) nên cắt mẫu 1200 từ ảnh
  thật: `mau/do/<món>__so__1200.png` (radar, khien_plus, khien, dinh, bong_dieu_khien, khien_doi, nhan_sam, kim) và `__goc__1200.png`
  (khien_tu_dong, khien_tu_dong_doi); kiểm chéo sang nick kia: 0,96–1,00 (món lạ 0,75 = Lò xo ở ô 2 BLUEE, không phải món kit).
  Xếp thật BLUEE 12,6 s: kéo Khiên Plus ô 7→2, Kim từ túi (trang 2, ô 4) → ô 4 (mẫu `tui/kim` nhận được ở 1200), Khiên đội từ
  ô góc 4 → ô 7; sau đó `--thu` báo "ô đã đúng kiểu darkhero". HLM36 vốn đã đúng kiểu (Kim ở ô 4, chỉ thiếu mẫu 1200), Khiên tự
  động ở góc 12 + Khiên tự động đôi ở góc 13 — **ô góc HLM36 KHÔNG còn khoá** (cả 16 ô góc là ô xám; khác ghi chú 15/12 sáng).
  Tự học mẫu ở 1200 lưu `ten__loai__1200.png` (không đè mẫu 800).

## Xếp lại BLUEE về darkhero (17/12/2026 09:51)

BLUEE đang mang bộ BOT 2000 (xem LOI_HAY_GAP.md). `xep_do.py 29349 darkhero` chạy ở **phòng chờ** (CÁ NHÂN mở được, không phải về sảnh), 8 cú kéo đổi chỗ ~15 s: ô 1 Radar (từ ô góc 9), 2 Khiên Plus, 3 Khiên, 4 Kim, 5 Đinh, 6 Bóng điều khiển, 7 Khiên đội, 8 Nhân sâm (từ ô góc 5); Khiên tự động ở góc 5, Khiên tự động đôi ở góc 9. Không thiếu món nào, không mua gì. Học thêm 1 mẫu `khien_tu_dong_doi__so__1200.png`. Chạy `--thu` sau đó: đã đúng kiểu darkhero.

## Kiểu xếp `tap_ne` (16/12/2026, người dùng chốt): để đọc SỐ khiên tự động trong trận

`xep_do.py PID tap_ne [--thu]`: như darkhero nhưng **ô 5 = Khiên tự động, ô 6 = Khiên tự động đôi** (số giảm trên thanh vật phẩm
= khiên tự bật = vừa ăn dame); Đinh bẫy + Bóng điều khiển về ô góc (`GOC["tap_ne"]`). Xếp thật 13:21 (HLM36) và 13:22 (BLUEE) bằng 2
cú kéo đổi chỗ (ô góc → ô số), mỗi nick ~4 s, `--thu` sau đó báo "đã đúng kiểu tap_ne". HLM36: Đinh ở góc 12, Bóng ở góc 13;
BLUEE: Đinh ở góc 5, Bóng ở góc 6. Số có (tooltip "có N", đọc 16/12): **HLM36 Khiên tự động 957, đôi 1100; BLUEE Khiên tự động 8256, đôi 9057**
(thừa mọi trận). Tooltip: mỗi trận mang vào tối đa **2** (Khiên tự động) / **1** (đôi) => số trên thanh 2→1→0 và 1→0. Muốn về kiểu cũ:
`xep_do.py PID darkhero`. Ngoài lề: bỏ phòng chờ ~vài phút không bấm BẮT ĐẦU thì chủ phòng tự chuyển cho người kia (13:2x chuyển HLM36 → BLUEE; khôi
phục bằng BLUEE `ve_sanh` rồi HLM36 mời lại, `phong.moi`, rồi tick TỰ ĐỘNG).

## Radar vào ô 1 (BLUEE, 18/12/2026 21:57)

`Bot_auto/do_dac/xep_radar.py PID doc|xep`, 2 cú kéo: Khoan ô 1 → ô góc trống (685, 211), rồi Radar từ túi (trang 3, ô 1) → ô 1. Ô giờ là 1 Radar,
2 Lò xo, 3 Đinh, 4 Kim, 5 Nhân sâm, 6 Bóng điều khiển, 7 Khiên đội, 8 trống; không mất món nào, còn 2 ô góc trống.
- **Muốn món cũ không về túi: kéo nó sang ô góc trống trước**, rồi mới kéo món mới từ túi vào.
- Nhân vật đội mũ to che nửa dưới ô 1: xem ô 1 trống hay không chỉ nhìn nửa trên (y+5..16).
- Danh sách ô trong bộ nhớ (0x7bd430) **chỉ cập nhật khi vào trận**, ở sảnh vẫn là trận trước: ngoài trận phải xem ảnh.

## Bộ săn boss của BLUEE (19/12/2026 05:16)

`Bot_auto/san_boss/xep_boss.py PID xep`, 3 cú kéo: 1 Radar, **2 Khiên Plus**, 3 Đinh, 4 Kim, 5 Nhân sâm, 6 Bóng điều khiển, 7 Khiên đội, **8 Khiên**; Lò xo
sang ô góc 12 (trái-trên cụm phải dưới); các ô góc khác giữ nguyên, còn trống góc 4, 5, 14. Số đang có: Radar 878, Khiên Plus 9.699, Đinh 9.408, Kim 699,
Sâm 8.229, Bóng điều khiển 5.211, Khiên đội 688, Khiên 9.483.
**Đổi 19/12/2026 06:50:** ô 2 = **Keo dính** (từ ô góc 8), Khiên Plus ra ô góc 8 (`xep_boss.py PID keo2`, 1 cú kéo đổi chỗ, không mất món nào), vì Khiên Plus
không mang vào phòng Đại chiến được. 8 ô giờ: 1 Radar, 2 Keo dính, 3 Đinh, 4 Kim, 5 Nhân sâm, 6 Bóng điều khiển, 7 Khiên đội, 8 Khiên. Keo có 1.285.
**xyztt mua 999 Khiên 19/12/2026 09:24** (50 vàng / cái, `MON=khien do_dac/mua_radar.py`): Khiên 18 → 1.017, vàng 212.486 → 162.536. Dùng ~1,6 Khiên mỗi trận boss.
**Đổi thêm 19/12/2026 15:05:** Sâm sang ô 9, Kính soi sang ô 13 (đổi chỗ với Kim tự động đôi, Khiên tự động); hai món cách con trỏ bảng V 2 mũi tên, mở nhanh hơn 0,08 và 0,04 s. Đặt lại: `xep_boss.py PID bo moi2`.
**Đổi 19/12/2026 13:05 (người dùng: món bấm gấp ở ô số, Radar ra bảng V):** 1 **Lò xo**, 2 **Khiên đội**, 3 **Khiên**, 4 **Keo**, 5 **Bóng điều khiển**, 6 **Đinh**, 7 **Phi tiêu**, 8 **Kim**. Bảng V (ô góc):
Radar, Nhân sâm, Khoan, Kính soi, Khiên tự động, Khiên tự động đôi, Khiên Plus, Kim đôi, Thuốc, Cá hộp, Cờ lê, Bình oxy, Bóng tàng hình. `san_boss/xep_boss.py PID bo moi` (8 cú kéo, đúng cả 8, không mất món);
trả lại: `… bo cu`; thêm `thu` để chạy khô. **Não `5ba59ccd` không biết bấm bảng V: muốn chạy lại nó thì phải trả bộ ô cũ.**
**19/12/2026 17:26: BLUEE lại bị về bộ BOT 2000** (trong khoảng 14:48–17:15, chưa rõ ai đổi; nhân vật cũng thành **Thiên Sứ**, chỉ số 2-1-6 thay 2-2-6; đúng kiểu tool Windows BOT 2000, mới là đoán).
Đã trả về bộ `moi` bằng `xep_boss.py 26282 bo moi` (6 cú kéo, đúng cả 6). 17:33 đổi nhân vật về **Siêu Lucy** (người dùng chốt; bấm ô (521, 263) ở phòng chờ, chỉ số về 2-2-6, ô đồ và pet không đổi; mẫu `o_lucy` chỉ khớp 0,69 < 0,75 nên `phong.chon_lucy` không tự nhận ra ô). Ô góc giờ: Khoan, Thuốc, Cá hộp, Cờ lê, Kính soi, Khiên Plus, trống, trống, Khiên tự động đôi, Sâm, Khiên tự động, Kim đôi, Radar, Bình oxy, trống, Bóng tàng hình (thứ tự bộ nhớ).
Số lúc đó: Lò xo 11.287, Khiên đội 559, Khiên 9.208, Keo 985, Bóng điều khiển 4.890, Đinh 9.063, Phi tiêu 5.465, Kim 675, Radar 491, Sâm 8.063, Khoan 9.209, Kính soi 1.650. Trước mỗi lô nên xem `o_do` của trận đầu.
Nick **xyztt** (cấp 91): 16 ô góc khoá; 1 Khoan 110, 2 Kim Plus 48, 3 Kim 47, 4 Khiên Plus 53, 5 Khiên 44, 6 Lò xo 153, ô 7–8 trống; không Radar.

## Bộ não chuyên nghiệp của HLM36 (19/12/2026 06:50, người dùng cho phép)

`Bot_auto/nao_pro/chuan_bi_do.py PID thu|mua|xep`.
- **Ô cũ:** 1 Radar, 2 Khiên Plus, 3 Khiên, 4 Kim, 5 Khiên tự động, 6 trống, 7 Khiên đội, 8 Nhân sâm; góc 8 Khiên tự động đôi, 9 Kính soi, 12 Đinh, 13 Bóng điều khiển.
- **Ô mới:** 1 Radar, **2 Khoan**, 3 Khiên, 4 Kim, **5 Phi tiêu, 6 Bóng điều khiển, 7 Đinh**, 8 Nhân sâm; góc 0 Khiên Plus, 1 Khiên tự động (vẫn tự bật),
  2 Khiên đội, 8 Khiên tự động đôi, 9 Kính soi. Không mất món nào.
- **Mua bằng vàng, 25 vàng / cái:** Radar 78 → 1.077, Khoan 173 → 1.172; vàng 3.040.196 → 2.990.246 (−49.950). Trang 04 shop: Radar MUA (225, 300), Khoan MUA (453, 220).
- Số khác lúc đó: Sâm 1.093, Kim 460, Khiên 1.203, Khiên Plus 1.070, Khiên đội 1.074, Khiên tự động 687, đôi 1.100, Bóng điều khiển 1.098, Đinh 1.199, Phi tiêu 516, Kính soi 322.

## Bộ HLM36 người dùng chốt lại (19/12/2026 10:02)

`Bot_auto/nao_pro/chuan_bi_do.py PID xep`, 9 cú kéo, không mua, không mất món.
- **Ô số:** 1 Lò xo, 2 Khiên Plus, 3 Khiên, 4 Kim, 5 Bóng điều khiển, 6 Đinh, 7 Phi tiêu, 8 Nhân sâm.
- **Ô góc (bảng V):** 0 Khoan, 1 Khiên tự động, 2 Khiên đội, 3 Radar, 4 Keo, 5 Bẫy chuột, 6 Bóng tàng hình, 7 Vỏ chuối, 8 Khiên tự động đôi, 9 Kính soi.
- Ô cũ (06:50): 1 Radar, 2 Khoan, 3 Khiên, 4 Kim, 5 Phi tiêu, 6 Bóng điều khiển, 7 Đinh, 8 Sâm.
- Đang có: Radar 1.000, Khoan 1.139, Sâm 1.080, Kim 460, Khiên 1.203, Khiên Plus 1.070, Khiên đội 1.074, Khiên tự động 680, đôi 1.100, Bóng điều khiển 1.098, Đinh 1.199, Phi tiêu 516,
  Lò xo 539, Keo 331, Bẫy chuột 307, Vỏ chuối 338, Kính soi 322, **Bóng tàng hình 21 (chỉ ~7 trận)**. Vàng 2.990.246.

## Bộ HLM36 không Khiên Plus (19/12/2026 11:59, người dùng chốt ~12:00)

`Bot_auto/nao_pro/chuan_bi_do.py PID xep_1200`, 3 cú kéo ở phòng chờ, kiểm từng cú, không mua, không mất món.
- **Ô số:** 1 Lò xo, 2 Khiên đội, 3 Khiên, 4 Keo, 5 Bóng điều khiển, 6 Đinh, 7 Phi tiêu, 8 Nhân sâm.
- **Ô góc (bảng V):** 0 Khoan, 1 Khiên tự động, 2 trống, 3 Radar, 4 Kim, 5 Bẫy chuột, 6 trống (Bóng tàng hình HẾT), 7 Vỏ chuối, 8 Khiên tự động đôi, 9 Kính soi.
- **Kéo món từ ô góc xuống ô túi đầu tiên (476, 443): món rời ô, về túi** (không hỏi gì). Nút XÓA ở (716, 409): không kéo ngang qua.
- Vàng lúc đó 3.000.446.

## Trong trận: bảng V (15/12/2026)

Bấm V trong trận hiện đủ 24 ô (cách xếp giống ô vật phẩm ở đây, xem KEYS.md mục "Bảng vật phẩm V"). Đọc từ ảnh trận
18:55 (bảng 5×5, (cột, hàng) của bảng, ô X ở (2,2)):
- **BLUEE**: 8 ô số như bộ darkhero; cụm góc: (0,0) Cờ lê x01, (1,0) Cá hộp x01, (0,1) Thuốc x03, (1,1) Kim đôi x02,
  (3,0) Lò xo x03, (4,0) Khiên tự động x02, (3,1) Khiên tự động đôi x01, (0,3) Keo dính x03, (1,3) Khoan x03,
  (0,4) Phi tiêu x03, **(1,4) Kính soi x01**, (4,3) Bình oxy x01, (4,4) Bóng tàng hình x03.
- **HLM36**: chỉ 8 ô số + Khiên tự động x02 (3,3) + Khiên tự động đôi x01 (4,3). **KHÔNG có Kính soi** (muốn có phải
  đặt lên ô góc ở bảng Cá Nhân: TRANG BỊ / kéo thả → phải hỏi người dùng).

## Trang bị (trang phục)

Thẻ con "Trang bị": ô Biểu hiện, Tóc giả, Mũ, Mặt nạ, Y phục, Túi xách, Đôi cánh, Đặc biệt, Bom nước, Bóng mờ; túi
trang phục bên dưới. Không liên quan ô vật phẩm.

## Ghi chú

- Vàng tăng đúng 6.000 sau 3 trận thắng máy Cực khó (4.535.021 → 4.541.021): khớp 2.000 vàng / trận (BOTS.md).
