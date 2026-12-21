# Đề bài bước 2, gói B · Đặt bom từ tư thế LỆCH (nửa ô) mà không dính · viết 21/12/2026 ~07:15

Thuộc [ke_hoach_pro_v2.md](ke_hoach_pro_v2.md) bước 2. Người làm: 1 agent Fable 5.2 high. Người soi: Codex. Gói A (đo) dừng ở 11 lượt đo thật vì quá chậm; người dùng đã dặn từ 20/12 "không chờ đo hết mới làm". Gói C (sau gói này): Phi tiêu / Bóng điều khiển từ tư thế lệch không phải rẽ, đứng lệch sẵn khi rình.

```
Mục tiêu: não HLM36 biết ĐỨNG LỆCH ĐỂ ĐẶT BOM: thân chỉ nằm một phần trong hàng / cột, bom bấm ra vẫn rơi đúng ô của hàng / cột đó, còn tia của hàng / cột đó
  không trúng mình; dùng việc này để thả quả nối SÁT giờ hơn; và hết cảnh đứng im vì cửa bác đặt "sat_ranh".
  Lời người dùng 21/12 ~06:45 (nguyên văn): "đứng 1 phần ở hàng, cột đó, vẫn đặt bom được ở hàng, cột đó, nhưng không dính dame". Lời cũ 19/12: "đi 1/2 rồi giẫm ở góc, move nhanh là mình không bị dính".
Bản gốc: commit hiện tại của nhánh bot-auto (xem `git log -1`; não = bản 07af325 đã chốt ở lô 10, dấu bản 08137030). Cây làm việc sạch phần não.
Đọc trước (theo thứ tự): Bot_auto/CHOT.md mục 4 (ba dòng đầu về nửa ô) và dòng "ĐINH KHÔNG ĐƯỢC ĂN DAME"; Bot_auto/tai_lieu/thiet_ke/pro_nen_tang.md mục A1, A4, A6 (thiết kế đã có:
  luật một phần ba, thả lướt, sai số; A2, A3, A5 KHÔNG thuộc gói này); Bot_auto/do_dac/SO_DO.md (số game); Bot_auto/tai_lieu/ban_giao/hlm36.md mục 10–14;
  Bot_auto/tai_lieu/phan_tich/20261221_pro_lo10.md (bản nền đang ở đâu); Bot_auto/tai_lieu/phan_tich/20261221_sua_cong_cu_do_4.md đoạn "Chẩn đoán 054445".

SỐ ĐÃ CÓ (dùng làm số tạm, để trong JSON cho dễ chỉnh)
  - Thân = hộp 32 × 15 px (y + 4 tới y + 19). Dính khi ≥ 316 / 480 px² nằm trên ô có tia. Ô 40 px. Hai hàng / hai cột kề cùng có tia thì không có khe.
  - Đo thật 21/12 (bản ghi do_dac/ban_ghi/20261221_*_luot.jsonl.gz, đọc bằng `PY do_dac/doc_do_luot.py <file…>`): tia NGANG ở hàng mình, đứng lệch xuống 6,8 / 6,9 / 8,6 / 11,7 px:
    0/4 dính (chồng 294 / 291 / 237 / 138 px²). Tia DỌC ở cột mình, lệch ngang 16,5 / 20,9 px: 0/2 dính (chồng 292 / 227).
  - Bom rơi ô nào (đứng yên, đo 21/12): bấm ở lệch (12,0 ; 13,7), (−11,6 ; 13,8), (13,3 ; 15,8) → bom vào ô đang đứng; bấm ở (13,2 ; 19,8) → bom rơi xuống ô DƯỚI.
    Đang chạy ngang tốc 10, bấm lúc lệch (15,5 ; 14,1) → bom vào ô KỀ theo hướng chạy (bom hiện sau bấm 0,054–0,087 s, trong lúc đó thân đi tiếp). Số cũ: Đinh lướt bấm lúc lệch ngang
    9,4–14,6 và lệch xuống 12,6–15 px, 10/10 đúng ô; 144 lần đặt thường: 138 đúng theo ô của vị trí vẽ lúc bấm, 6 ca lệch đều ở sát ranh. Hai công thức hàng `y // 40` và `(y + 4) // 40`
    từng cho kết quả trái nhau; 4 điểm đo mới hợp với `(y + 4) // 40` (ranh hàng ở lệch xuống 16 px): BẠN PHẢI TỰ ĐỐI CHIẾU trên bản ghi trước khi tin (xem phép tự kiểm 2).
  - Bom hiện trước lúc cụm nổ dưới 0,15 s: 0/4 nổ cùng (lô 3). Nhắm quả cuối HIỆN lúc gốc còn 0,20–0,25 s.
  - Lỗi não thấy ở trận đo 20261221_054445 (bản ghi `_luot`): từ giây 33,3 não đứng im 140 s ở ô (10,6), lệch lên 13,8 px, việc `farm` đích là chính ô đang đứng, giữ phím trái vào thùng,
    cửa bác đặt vì `sat_ranh` (nao/cua.py dòng ~97), không có lệnh nào kéo về chỗ đặt được.

VIỆC PHẢI LÀM (thứ tự ưu tiên; hết giờ thì dừng ở đâu bàn giao ở đó)
  1. THƯỚC NỬA Ô dùng chung (một chỗ, mọi nơi gọi): (a) "bấm Space ở (x, y), đang đi hướng h tốc v thì bom rơi ô nào, chắc tới đâu" (tính tại lúc bom HIỆN = vị trí lúc bấm + quãng đi trong
     trễ hiện; vùng sát ranh trả "không chắc"); (b) "đứng ở (x, y) thì tập ô sẽ có tia nào trúng mình" theo luật một phần ba, có biên an toàn theo tốc (A6). Dùng lại hàm đã có nếu có
     (tìm trong nao/, nao_pro/, mon/ trước khi viết mới), không chép hai bản.
  2. GỠ KẸT `sat_ranh`: không còn đứng im quá ~1 s vì bị bác đặt do sát ranh. Hoặc nhích tới điểm đặt được gần nhất (tâm ô, hoặc điểm lệch hợp lệ của việc 3), hoặc cho đặt khi thước (a) nói
     CHẮC bom rơi đúng ô muốn. Áp cho mọi việc đặt bom (farm, nối, đòn), không riêng farm.
  3. THẢ LỆCH CHO QUẢ NỐI (A4): khi thả quả nối vào ô P, não chọn ĐIỂM THẢ trong ô P (tâm như cũ, hoặc mép dưới / góc dưới) sao cho bom chắc rơi vào P và lúc cụm nổ thân đã ở chỗ
     không dính theo thước (b) (thường là ô chéo hoặc góc dưới ô bên). Đủ điều kiện (khối ô cần thiết trống, ô đáp không có tia trong 0,8 s sau nổ, có đường dự phòng) thì được thả MUỘN
     hơn cửa cũ: quả hiện lúc gốc còn ≥ 0,20 s (số trong JSON); không đủ thì giữ nguyên cửa cũ. Mọi cửa an toàn hiện có (duyet_no, rút chắc, khoá, khiên) vẫn phải duyệt đòn thả lệch.
     Tốc thấp vùng bấm hẹp: có giới hạn theo tốc; tốc vừa đổi (Sâm hết, Keo) thì không thả lệch.
  4. GHI để chấm: mỗi lần thả lệch ghi một sự kiện (vd `pro_tha_lech`): giờ, ô muốn, px lúc bấm, hướng + tốc, gốc còn mấy giây; nhịp sau ghi tiếp ô bom THẬT, có nổ cùng gốc không,
     mình có dính trong 1 s sau đó không. Mỗi lần gỡ kẹt sát ranh cũng ghi (vd `pro_go_ranh`).
  Công tắc: thả lệch có khoá bật / tắt trong thong_so_pro.json (mặc định BẬT); gỡ kẹt sát ranh luôn bật.

Được sửa: Bot_auto/nao_pro/nao_pro.py, nao_pro/vong_noi.py, nao_pro/cua_pro.py; một module MỚI trong nao_pro/ cho thước nửa ô (tên không trùng module có sẵn);
  nao_pro/kiem_pro.py CHỈ được THÊM ca bàn tay mới (không sửa / xoá ca cũ). nao/cua.py KHÔNG sửa (nick khác dùng chung): cần đổi luật sát ranh thì ghi đè ở lớp con trong nao_pro/.
Được đổi thông số: Bot_auto/nao_pro/thong_so_pro.json: thêm MỘT khối mới (vd "nua_o"); không đổi khoá cũ, trừ khi buộc phải đổi thì nêu rõ trong báo cáo.
  Ngoài danh sách = KHÔNG đụng; buộc phải đụng thì dừng và báo.
CẤM sửa (thước chấm + hạ tầng, Claude chính giữ): Bot_auto/cham/, nao_pro/dat_lo.py, nao_pro/dem_*.py, nao_pro/mo_tran.py, nao_pro/do/, nao_pro/an_toan.py, truoc_tran.py, danh_lo.py,
  phong_lo.py, phong_khoa.py, dieu_phong.py, choi_lo.py, kiem_ha_tang.py, nao_pro/vong_pro.py, nao_pro/mon_danh.py, tin_pro.py, dich_pro.py, bộ kiểm có sẵn (kiem_canh, dien_tap*),
  san_boss/, nao_boss_moi/, nao/, mon/, do_dac/, CLAUDE.md, CHOT.md, TIEN_DO.md, NOI_TIEP.md.
KHÔNG làm: Phi tiêu / Bóng điều khiển / Đinh từ tư thế lệch (gói C; Đinh lướt giữ nguyên như đang có); đứng lệch sẵn khi rình (A2); chạy trên ranh (A3); mọi thứ của bước 3–7;
  đổi cách chọn mục tiêu, cách dồn, cách dùng món.

Số phải đạt: KHÔNG có ngưỡng tuyệt đối. Bản sau sửa so với bản gốc trên CÙNG thước, đánh xen kẽ cùng buổi (cham/bang_diem.py chấm, Claude chính đọc).
  Claude chính sẽ nhìn ở lô: dính KHÔNG tăng; "hết đường tự khai" không tăng; tỉ lệ quả cuối sát TĂNG; "nhốt do bom mình mỗi phút" không giảm; thả lệch đúng ô ≥ 95 %;
  dính trong 1 s sau thả lệch = 0; tổng giây đứng im vì sát ranh ≈ 0.
  Agent TỰ KIỂM được (báo số thật, kèm lệnh đã chạy):
   1. Bàn tay: `~/SacNuocAutoClick/.venv/bin/python nao_pro/kiem_pro.py --ban-tay` đạt hết 91 ca cũ + ca mới (ca mới phải SAI trên bản gốc và ĐÚNG sau sửa): ít nhất các ca
      "kẹt sát ranh như 054445 thì trong 1 s có lệnh nhích / đặt", "thả lệch đủ điều kiện: bom đúng ô, lúc nổ không dính", "thiếu ô đáp thì giữ cửa cũ", "tốc thấp / tốc vừa đổi thì không thả lệch".
   2. Thước (a) đối chiếu bản ghi: mọi lần đặt bom của mình trong 6 trận lô 10 (danh sách do_dac/ban_ghi/lo_lo10.json) + các lượt `dat` / `datl` trong bản ghi `_luot` ngày 21/12:
      tỉ lệ thước đoán đúng ô (tách đứng yên / đang chạy; tách "chắc" / "không chắc"). Báo số; đây là phép tự viết: ghi "chưa thẩm định". Nếu số liệu cho thấy công thức khác
      với số tạm ở trên thì theo số liệu và nói rõ.
   3. Phát lại quanh giây 33–40 của do_dac/ban_ghi/20261221_054445_luot.jsonl.gz (bằng nao_pro/do/canh.py hoặc cách phát lại sẵn có đọc được bản ghi `_luot`): trước sửa đứng im,
      sau sửa có lệnh trong ≤ 1 s. Không phát lại được bản ghi `_luot` thì dựng ca bàn tay từ tư thế đó và nói rõ.
   4. `nao_pro/vong_pro.py --xem` cả 6 trận lô 10 không văng; thời gian tính p99 mỗi nhịp không tăng quá 10 % so với bản gốc.
  Agent KHÔNG tự chấm: bàn cảnh 187 cảnh / diễn tập / bàn có trễ (cham/kiem_nhanh.sh, Claude chính chạy), trận thật, Codex soi.

Kiểm dài: KHÔNG tự chạy 40 / 160 lượt. Muốn chạy kiem_nhanh thì chạy rời rồi DỪNG, báo PID:
  python3 do_dac/chay_roi.py do_dac/ban_ghi/kiem_nhanh_<giờ>.log bash cham/kiem_nhanh.sh do_dac/ban_ghi/kiem_nhanh/<giờ> 4
  KHÔNG ngồi chờ bằng sleep / vòng lặp ghé xem. Claude chính đặt lệnh chờ và gửi kết quả lại sau.
Lệnh nặng (phát lại, bàn cảnh) chạy TỪNG CÁI MỘT qua do_dac/nang.sh. nang.sh đứng chờ quá 2 phút = đang có trận thật: làm việc khác, không tự bỏ qua.
Bản ghi: Bot_auto/do_dac/ban_ghi/<tên>_pro.jsonl.gz và <tên>_luot.jsonl.gz (chỉ của HLM36). Python: ~/SacNuocAutoClick/.venv/bin/python.

Ngân sách: ~90 phút, tối đa 2 giờ. Hết giờ: DỪNG, bàn giao chỗ dở theo thứ tự ưu tiên 1 → 2 → 3 → 4, không cố chạy tiếp. Làm xong 1 + 2 + 4 mà 3 mới một nửa thì để 3 TẮT bằng công tắc và nói rõ.
Cách sửa file: dùng công cụ sửa file (Edit / Write). KHÔNG sửa code bằng heredoc `python -` hay `cat >`.
Thư mục tạm: /private/tmp/claude-501/s/756992140192/scratchpad/buoc2_goi_b/ (tự tạo, riêng của bạn). Chạy script tạm bằng `python -I`,
  script tạm có `if __name__ == "__main__":`, không đặt tên trùng module dự án (phong.py, ghi.py, phim.py, choi.py, canh.py...).
An toàn: KHÔNG chạy / mở game, không gửi phím / chuột, không đọc bộ nhớ game đang chạy (không chạy vong_pro.py --choi, danh_lo.py, phong_lo.py, truoc_tran.py, choi_lo.py,
  do_dac/do_dinh_luot.py với PID), không mở socket /tmp/sacnuoc_*, không commit git, không tạo .bak, không in mật khẩu, không đụng các nick cày vàng và san_boss/.

Báo lại (ngắn, tiếng Việt có dấu): diff theo file : hàm; mọi thay đổi NGOÀI đề (kể cả thông số); bảng 4 phép tự kiểm với số thật trước → sau và lệnh đã chạy;
  công thức "bom rơi ô nào" bạn chốt + số mẫu; điều còn lo (nhất là: thả lệch có làm tăng dính không, chỗ nào còn dựa vào số ít mẫu); việc còn dở.
```

## Sau khi agent nộp (Claude chính)
1. `git diff --stat <gốc> -- Bot_auto/cham Bot_auto/nao_pro/dat_lo.py Bot_auto/nao_pro/dem_*.py Bot_auto/nao_pro/mo_tran.py Bot_auto/nao_pro/do Bot_auto/nao_pro/vong_pro.py Bot_auto/nao Bot_auto/mon` phải RỖNG.
2. `cham/kiem_nhanh.sh` (40 lượt, 4 luồng) → commit → Codex soi diff so với đề (ngắn; Codex đang hết credits từ 07:02 ngày 21/12: chờ người dùng) → `truoc_tran.py` → **lô 11**: `danh_lo.py --cu <gốc> --moi <commit gói B> --ten lo11` → `bang_diem.py --lo`.
3. Báo người dùng số trước / sau.
