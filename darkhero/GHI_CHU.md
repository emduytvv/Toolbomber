# Tool tìm + né Dark Hero (`darkhero/dh.py`)

Bắt đầu 15/12/2026. Thông tin chung về Dark Hero (số lần trúng, thưởng): [../DARK_HERO.md](../DARK_HERO.md).
**Nhật ký từng buổi + việc tiếp theo: [qua_trinh/](qua_trinh/)** (đọc file mới nhất trước khi làm tiếp). Phân tích từng
trận (agent): [phan_tich/](phan_tich/). Nhịp người dùng chốt: mỗi trận → 2 agent phân tích (mỗi agent 1 nick) → sửa → trận tiếp.

## Code (tách 15/12/2026 chiều) – quy trình mỗi lần sửa

| File | Việc |
|---|---|
| `hang_so.py` | phím, bàn, số đo game (`NO_SAU`, `NUOC_LAU`, `BUOC`, `TAM`) – số đo: [../CO_CHE.md](../CO_CHE.md) |
| `nhin_ban.py` | NHÌN: mình (mũi tên / mũ đỏ gần chỗ cũ), bóng (theo ô), tia nước, làn Radar, máy, hộp, bị nhốt |
| `nguy_hiem.py` | `Ban`: đồng hồ nổ, vùng nổ + dây chuyền, tìm chỗ an toàn (BFS) |
| `nao.py` | `NaoNe.buoc(ảnh, giây)` → hướng / phím / dòng ghi. Thuần, không bấm. `PHIEN_BAN` đổi mỗi lần sửa thuật toán |
| `tran.py` | 1 trận thật: chụp → não → bấm (PID) → ghi `ghi/<giờ>_<tên>/` |
| `tim.py` | vòng ngoài trận: tìm Dark Hero (`cap`, 1 nick), tập né (`tap`) |
| `dh.py` | lệnh chạy (giữ cú pháp cũ: `dh.py tap|cap|debug`) |

Sau mỗi lần sửa (không cần game):
1. `kiem_tra/kiem.py` – bộ 20 ảnh có đáp án (`kiem_tra/nhan.json`, ghi tay): bảng đúng / thừa / sót, so mốc `moc.json`.
   Tốt hơn hẳn mới `--luu-moc`. Sửa nhìn mà mục nào "TỆ ĐI" thì xem `-v`.
2. `kiem_tra/kiem_thoi_gian.py` – không cần đáp án: bóng phải sống ≤ 3,5 s và thành nước.
3. `phat_lai.py ghi/<trận>` – chạy lại não trên ảnh đã ghi → `phat_lai.txt`; `cham_diem.py FILE` chấm.
4. Trận thật xong: `cham_diem.py` (không tham số) viết lại `BANG_DIEM.md` (điểm theo bản code).
Đo cơ chế từ ảnh ghi: `do_co_che.py`.

## Cách chạy (người dùng chốt 15/12/2026)

- `dh.py cap 17848 63626`: **2 nick chung 1 phòng Đại chiến** (người dùng: 2 người chung phòng ra Dark Hero nhiều hơn;
  Đại chiến cũng ra Dark Hero, không cần chọn map; khác đội cũng được, vào Dark Hero game tự gộp đội). BLUEE làm chủ,
  tạo phòng TẠO PHÒNG → ĐẠI CHIẾN (253, 275) → XÁC NHẬN, mời HLM36 (mẫu tên bạn `mau/ten_ban_hlm36.png`, bảng TIN NHẮN),
  HLM36 SẴN SÀNG (595, 555; nút bật / tắt). F5 → nhìn bảng người chơi: dòng 3 không trống = có boss. Không có thì cả 2
  THOÁT RA, dựng lại phòng (người dùng: vào trận không gặp là out tạo phòng luôn). Lần đầu: gặp Dark Hero sau 6 lần F5 (1,5 phút).
- `dh.py tap 17848 63626`: **tập né với máy** (người dùng: tập với máy Siêu khó trước rồi mới vào Dark Hero). Phòng
  Đấu trường dựng tay sẵn (2 nick + 2 máy Siêu khó; map người dùng chọn: Thuyền chiến 15). Đầu trận Đấu trường màn tối:
  F5 xong lấy "rời phòng chờ" làm dấu vào trận; bật tool giữa trận thì né luôn.
- Boss biến thể (Super Fighter…) cũng ở lại né + ghi (người dùng). Gặp boss lần đầu: **chỉ né + ghi hình**, chưa đánh.
- Đồ (bộ "darkhero", `treo/xep_do.py`): 1 Radar, 2 Khiên Plus, 3 Khiên, 4 **Kim thường** (Kim Plus KHÔNG dùng được
  trong trận; 1 cây / trận), 5 Đinh, 6 Bóng điều khiển, 7 Khiên đội, 8 Nhân sâm; Khiên tự động + Khiên tự động đôi ở ô
  góc (HLM36 ô góc bị khoá). "Hẹn giờ" người dùng nói = Bóng điều khiển (chưa hỏi lại).

## Nhận diện (cửa sổ 800×632)

- Bàn 15 cột × 13 hàng, ô 40 px, góc (20, 70), không cuộn. Ô (c, r) = x 20+40c, y 70+40r.
- Có boss: dòng người chơi thứ 3 bên phải không khớp mẫu trống `mau/dong3_trong.png` (trận thường 1,00, Dark Hero 0,28).
  Dark Hero riêng: chữ "Dark Hero" trong bảng người chơi (`mau/ten_dark_hero.png`); góc phải trên ghi "Dark Hero · Đại chiến".
- Map Dark Hero, tường cố định: đá xám (1,1) (13,1) (1,11) (13,11); chân bia mộ (6,4) (8,4) (5,5) (9,5) (5,7) (9,7)
  (6,8) (8,8). Hộp: so mẫu `mau/hop_*.png`. Trên map có **quái giọt nước xanh** (có mắt, G ~135): không phải bóng.
- Map lạ: nền = nhóm ô giống hệt nhau ít hoa văn nhất (map Làng: nền phẳng 155/0, đá 162/31, hộp 107/27); ô khác nền =
  vật cản, chỉ bớt đi khi hộp vỡ.
- Bóng / nước / đồ rơi: xem [../CO_CHE.md](../CO_CHE.md) (chiều 15/12: xét TỪNG Ô, bóng 98% / nước 99% trên bộ ảnh).
  "Quái giọt nước xanh có mắt" ở trên thực ra là **đồ rơi** (đứng yên > 7 s, không nổ), không phải quái.
- Máy (tên chữ đỏ, `ke_dich`): còn YẾU (bộ ảnh: 46% đúng, bắt 25%). Chữ bán trong suốt nên ngưỡng màu hỏng; so mẫu
  tên dính cột buồm. Hướng sau: tên + khác ảnh nền, hoặc bộ nhận diện học từ ảnh ghi.
- **Radar**: bấm lúc đếm ngược không ăn (trận Dark Hero đầu: bấm 0 s mất lượt). Làn Radar = ô sáng hơn ảnh nền (trung vị
  khung 3,3 s đầu) > 18 ở 33–80% điểm, không phải màu xanh; làn ~44% (map Dark Hero, Thuyền chiến 15).
- Mình: mũi tên đỏ (`nhin.mui_ten`). Dark Hero: chữ tên đỏ trên đầu (chưa chắc).

## Né

- Bóng nổ 3 s sau khi đặt (người dùng): tool tính 2,85 s từ lúc thấy; tầm `TAM` 15 ô (tới tường / hộp), dây chuyền;
  1 ô đi `BUOC` 0,5 s (đo từ ảnh ghi; cũ 0,24 sai). Ô Radar mà tool không tự tính ra: coi như nổ sau 1 s.
- Mỗi khung: BFS tìm ô an toàn gần nhất (Dark Hero: ưu tiên xa ≥ 3 ô). Không có đường và còn < 0,45 s: khiên
  (Khiên Plus ×3 → Khiên ×2 → Khiên đội). Bị nhốt 3 khung liền (sau 1,5 s): Kim. Radar 3,3 s rồi 30 s / lần (tối đa 6),
  Nhân sâm 3,8 s. Né ngay từ đầu trận (máy đặt bóng ngay: HLM36 bị nhốt ở 2,7 s).
- Ghi: `darkhero/ghi/<giờ>_<tên>[_tap][_boss]/` ảnh jpg ~7 khung/s + `quyet_dinh.txt`.

## Kết quả

- Dark Hero lần 1 (11:23, bản đầu): cả 2 gục ~46–49 s. Lỗi: Radar bấm lúc đếm ngược, Kim dùng phí lúc xuất hiện,
  quái xanh bị coi là bóng (khiên phí).
- Tập lần 1 (Thuyền chiến 15): BLUEE sống ~57 s (khiên + Kim); HLM36 bị nhốt 2,7 s lúc tool chưa né. Radar bấm lặp (lỗi đã sửa).
