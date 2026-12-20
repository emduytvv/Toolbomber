# Đề bài bước 0, vòng sửa 2/3 · Sửa 2 lỗi sau soi lô 8 + lô 9 · viết 20/12/2026 ~20:55

Thuộc [ke_hoach_pro_v2.md](ke_hoach_pro_v2.md). Người làm: 1 agent Fable 5.2 high. Người soi: Codex. Người dùng chốt ~17:00: **GIỮ bản `074e5fa`, CHỈ SỬA 2 LỖI NHỎ dưới đây; ba mục về cách đánh (dồn máy đã tự cứu 2 lần, giữ mục tiêu chạm, tính trúng Bóng điều khiển) dời vào bước 3, 4, 5: KHÔNG làm ở vòng này.**

```
Mục tiêu: sửa 2 lỗi thật của não HLM36 (mục 4 và mục 5 trong bảng "Ưu tiên sửa và kiểm" của báo cáo soi), không đổi gì khác.
Bản gốc: commit fbbc6f8 (não giống hệt 074e5fa; cây làm việc = fbbc6f8). Bản để so khi đánh lô: fbbc6f8.
Đọc trước (ĐỌC HẾT báo cáo soi, đó là danh sách việc): Bot_auto/tai_lieu/phan_tich/20261220_pro_lo8.md (mục 1 đoạn "Chỉ hai lần huỷ vì khoá…",
  mục 3, mục 5 dòng 4 và 5), Bot_auto/tai_lieu/ban_giao/hlm36.md mục 10–13, Bot_auto/CHOT.md mục 4, 8, 11.

LỖI A (mục 4 · của bản mới) · HUỶ VÒNG LẶP LẠI vì "máy khoá" trên cùng một gốc
  Bằng chứng: trận 20261220_160507 ô 147, gốc 164, bị huỷ BA lần trong 145,87–146,16; trận 20261220_163130 ô 144, gốc 161, hai lần trong 67,78–67,89.
  Chỗ code: nao_pro/nao_pro.py hàm _rut_chac (đoạn giữ hướng rút: `self._rut_buoc = dau(j)` đang ghi TRƯỚC nhánh `if giu and r >= r0: return tot`,
    tức ghi hướng rút cả khi không nhận đường rút) và hàm _khoa_that (nhánh "re:" thêm ở 074e5fa; chiếm 21/102 và 20/65 lần huỷ của bản mới).
  Hướng sửa (của phiên soi): nhớ dãy / gốc vừa bị khoá cho tới khi nguy cơ đổi (máy đó đi khỏi, gốc nổ, bàn đổi) để không dựng lại rồi huỷ lại cùng một vòng;
    chỉ ghi hướng rút SAU khi thật sự nhận đường rút. KHÔNG bỏ cửa an toàn: mọi ca "máy khoá thật" đang bắt được vẫn phải bắt được.
LỖI B (mục 5 · nguy cơ giữ mạng, có ở cả bản cũ lẫn mới) · TỰ NÉM PHI TIÊU kích bom máy rồi BÍ
  Bằng chứng: trận 20261220_161448 (bản cũ), mình ở ô 71: giây 77,45 ném Phi tiêu kích bom máy #150 ở ô 73; 77,53 bot còn chọn NỐI ở ô 71; nổ 77,609; bí và bấm
    khiên 77,65; mất khiên tự động 77,717. Phiên soi thử riêng hàm ném trên mẫu 77,451: bản mới VẪN duyệt (p = 0,8).
  Chỗ code: nao_pro/mon_danh.py đoạn ném Phi tiêu (gọi `n.cua.duyet_no(...)` rồi `_bam("dart")`, đặt `n.giu_mat`), nao_pro/cua_pro.py hàm duyet_no (chỉ cần
    TỒN TẠI lối sống, không buộc nhịp sau đi theo lối đó), nao_pro/nao_pro.py chỗ dùng giu_mat (~dòng 180).
  Hướng sửa: sau khi ném, cho tới lúc quả bị kích nổ xong, mình phải ĐI THEO lối đã duyệt (không nhận việc nối / chờ / múa nằm trong vùng quả đó); duyệt theo giờ nổ
    SỚM nhất (t1) và có tính lúc đang giữ mặt đứng yên; không đủ dư thì KHÔNG ném. Ngưỡng mới (nếu có) để trong thong_so_pro.json.

Được sửa: Bot_auto/nao_pro/nao_pro.py, nao_pro/mon_danh.py, nao_pro/cua_pro.py; nao_pro/kiem_pro.py CHỈ được THÊM ca bàn tay mới cho 2 lỗi này (không sửa / xoá ca cũ).
Được đổi thông số: Bot_auto/nao_pro/thong_so_pro.json khoá "rut" (thêm khoá con được) và khoá ném Phi tiêu trong khối món đánh (thêm khoá con được).
  Ngoài danh sách = KHÔNG đụng; buộc phải đụng thì dừng và báo. Cây làm việc sạch (mọi thứ đã commit ở fbbc6f8): không revert, không đụng file của người khác.
CẤM sửa (thước chấm + hạ tầng, Claude chính giữ): Bot_auto/cham/, nao_pro/dat_lo.py, nao_pro/dem_*.py, nao_pro/mo_tran.py, nao_pro/do/, nao_pro/an_toan.py,
  truoc_tran.py, danh_lo.py, phong_lo.py, phong_khoa.py, dieu_phong.py, choi_lo.py, kiem_ha_tang.py, nao_pro/vong_pro.py, nao_pro/vong_noi.py, tin_pro.py, dich_pro.py,
  bộ kiểm có sẵn (kiem_canh, dien_tap*), san_boss/, nao_boss_moi/, nao/, mon/, do_dac/, CLAUDE.md, CHOT.md, TIEN_DO.md, NOI_TIEP.md.
KHÔNG làm: bất cứ thứ gì của bước 2–7; ba mục "chung" 1, 2, 3 của báo cáo soi; đổi cách chọn mục tiêu, cách nối, cách dùng Đinh / Bóng điều khiển.

Số phải đạt: KHÔNG có ngưỡng tuyệt đối. Bản sau sửa so với bản fbbc6f8 trên CÙNG thước, đánh xen kẽ cùng buổi (cham/bang_diem.py chấm, Claude chính đọc).
  Agent TỰ KIỂM được (báo số thật, kèm lệnh đã chạy):
   1. Bàn tay: `~/SacNuocAutoClick/.venv/bin/python nao_pro/kiem_pro.py --ban-tay` đạt hết (kể cả ca mới bạn thêm; ca mới phải SAI trên bản fbbc6f8 và ĐÚNG sau sửa).
   2. Lỗi A, phát lại bằng `nao_pro/vong_pro.py --xem FILE` hoặc bàn cảnh `nao_pro/do/canh.py` quanh đúng các giây trên: số lần huỷ vòng lặp cùng gốc trong
      0,5 s: trước sửa (3 và 2) → sau sửa (≤ 1 mỗi ca); đếm thêm trên cả 6 trận bản mới của lô 8 + lô 9 (160507, 161135, 161802, 163130, 163707, 164315):
      tổng số "rút huỷ vòng vì máy khoá" trước → sau, và số ca khoá THẬT còn bắt được (không được giảm).
   3. Lỗi B, phát chín mốc của trận 161448 bằng do/canh.py (76,80 / 77,10 / 77,25 / 77,38 / 77,43 / 77,45 / 77,48 / 77,52 / 77,57): trước sửa dính mấy mốc → sau sửa;
      và đếm trên 12 trận lô 8 + lô 9: số lần ném Phi tiêu bản sau sửa còn duyệt / bị từ chối (để biết có làm mất quá nhiều phát ném không).
   4. Phát lại `vong_pro.py --xem` cả 6 trận bản mới không văng; thời gian tính p99 mỗi nhịp không tăng quá 10 % so với fbbc6f8.
  Agent KHÔNG tự chấm: bàn cảnh 187 cảnh / diễn tập / bàn có trễ (cham/kiem_nhanh.sh, Claude chính chạy), trận thật (danh_lo + bang_diem), Codex soi.
  Phép kiểm mới tự viết: ghi "chưa thẩm định", KHÔNG dùng làm số phải đạt.

Kiểm dài: KHÔNG tự chạy 40 / 160 lượt. Muốn chạy kiem_nhanh thì chạy rời rồi DỪNG, báo PID:
  python3 do_dac/chay_roi.py do_dac/ban_ghi/kiem_nhanh_<giờ>.log bash cham/kiem_nhanh.sh do_dac/ban_ghi/kiem_nhanh/<giờ> 4
  KHÔNG ngồi chờ bằng sleep / vòng lặp ghé xem (mỗi lần ghé tốn token đọc lại cả ngữ cảnh). Claude chính đặt lệnh chờ và gửi kết quả lại sau.
Lệnh nặng (phát lại, bàn cảnh) chạy TỪNG CÁI MỘT qua do_dac/nang.sh. nang.sh đứng chờ quá 2 phút = đang có trận thật: làm việc khác, không tự bỏ qua.
Bản ghi: Bot_auto/do_dac/ban_ghi/<tên>_pro.jsonl.gz (chỉ của HLM36; danh sách lô ở lo_lo8.json, lo_lo9.json). Python: ~/SacNuocAutoClick/.venv/bin/python.

Ngân sách: ~90 phút, tối đa 2 giờ. Hết giờ: DỪNG, bàn giao chỗ dở theo thứ tự ưu tiên (lỗi B trước vì là giữ mạng, rồi lỗi A), không cố chạy tiếp.
Cách sửa file: dùng công cụ sửa file (Edit / Write). KHÔNG sửa code bằng heredoc `python -` hay `cat >`.
Thư mục tạm: /private/tmp/claude-501/s/756992140192/scratchpad/buoc0_v2/ (tự tạo, riêng của bạn). Chạy script tạm bằng `python -I`,
  script tạm có `if __name__ == "__main__":`, không đặt tên trùng module dự án (phong.py, ghi.py, phim.py, choi.py, canh.py...).
An toàn: KHÔNG chạy / mở game, không gửi phím / chuột, không đọc bộ nhớ game đang chạy (không chạy vong_pro.py --choi, danh_lo.py, phong_lo.py, truoc_tran.py,
  choi_lo.py), không mở socket /tmp/sacnuoc_*, không commit git, không tạo .bak, không in mật khẩu, không đụng các nick cày vàng và san_boss/.

Báo lại (ngắn, tiếng Việt có dấu): diff theo file : hàm; mọi thay đổi NGOÀI đề (kể cả thông số); bảng 4 phép tự kiểm với số thật trước → sau và lệnh đã chạy;
  điều còn lo (nhất là: sửa lỗi A có làm sót ca khoá thật không; sửa lỗi B có làm bot bỏ nối sát sau khi ném không); việc còn dở.
```

## Sau khi agent nộp (Claude chính)
1. `git diff --stat fbbc6f8 -- Bot_auto/cham Bot_auto/nao_pro/dat_lo.py Bot_auto/nao_pro/dem_*.py Bot_auto/nao_pro/mo_tran.py Bot_auto/nao_pro/do Bot_auto/nao_pro/vong_pro.py` phải RỖNG.
2. `cham/kiem_nhanh.sh` (40 lượt, 4 luồng) → commit bản sửa → Codex soi diff so với đề (ngắn) → `truoc_tran.py` → **lô 10**: `danh_lo.py --cu fbbc6f8 --moi <commit sửa> --ten lo10` (cùng hạ tầng ở cả hai bên) → `bang_diem.py --lo`.
3. Báo người dùng số trước / sau.
