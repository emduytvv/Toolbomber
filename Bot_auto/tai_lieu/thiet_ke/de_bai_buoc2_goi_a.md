# Đề bài bước 2 (NỬA Ô), gói A · Công cụ ĐO các số còn thiếu · viết 21/12/2026 ~02:45

Thuộc [ke_hoach_pro_v2.md](ke_hoach_pro_v2.md) bước 2. Người dùng cho phép sang bước 2 lúc ~02:40 ngày 21/12. Người làm: 1 agent Fable 5.2 high. Người soi: Codex. Người CHẠY phép đo trên game: Claude chính (agent KHÔNG chạy game).

Bước 2 chia 3 gói, làm lần lượt: **A = đo số còn thiếu (gói này)** → B = món kích nổ từ tư thế lệch (Phi tiêu không phải rẽ, Bóng điều khiển lướt) + đứng lệch sẵn → C = thả bom kiểu lướt để nối sát hơn. Gói B và C dùng số của gói A, nên gói A KHÔNG đổi cách đánh của não.

```
Mục tiêu: thêm vào công cụ đo có sẵn các kiểu đo N6, N7, N8 (và kế hoạch chạy lại N1, N2, N3) của bảng phép đo "nửa ô", để Claude chính chạy trong phòng tập KHOÁ,
  máy Rất dễ, rồi có bảng số cho gói B và C. KHÔNG sửa não, KHÔNG đổi cách đánh.
Bản gốc: cây làm việc (commit 9758135 trở đi; não = 07af325).
Đọc trước:
  - Bot_auto/tai_lieu/thiet_ke/pro_nen_tang.md mục A1–A7 (luật một phần ba, thả lướt, món kích từ tư thế lệch) và mục 3.1 (bảng phép đo: N1, N2, N3, N6, N7, N8).
  - Bot_auto/tai_lieu/thiet_ke/thao_luan_slide_20261220.md mục 5 (bản người dùng chốt; chỗ nào khác thì theo bản chốt).
  - Bot_auto/do_dac/do_dinh_luot.py (ĐỌC HẾT: khung đo có sẵn, các kiểu goc / gocdinh / dat / luot / dai / bang / dinh, lớp VongDo, cách giữ phím của não bằng dk.thu,
    cách ghi sự kiện "do_luot"), Bot_auto/do_dac/SO_DO.md (mục Đinh lướt, Phi tiêu, Bóng điều khiển, thân 32 × 15 px), Bot_auto/tai_lieu/ban_giao/hlm36.md (mục Đinh lướt),
    Bot_auto/nao_pro/mon_danh.py (cách não bấm Phi tiêu / Bóng điều khiển / Đinh hiện nay: phím nào, giữ mặt bao lâu), Bot_auto/CHOT.md mục 4, 5, 8.
  - Kết quả mới nhất về Phi tiêu: Bot_auto/tai_lieu/phan_tich/20261221_pro_lo10.md mục 1B và mục 4 (cú ném hụt vì đổi hướng sớm; cửa ném bác 10 / 12 quả).

VIỆC
1. Thêm KIỂU ĐO mới vào Bot_auto/do_dac/do_dinh_luot.py (giữ nguyên các kiểu cũ và cách gọi cũ):
   a. N6 · PHI TIÊU TỪ TƯ THẾ LỆCH: mình đặt 1 bom thường làm đích, đi ra cách đích 3 ô (cùng hàng cho ném NGANG, cùng cột cho ném DỌC), đứng lệch theo tham số
      (ném ngang: lệch XUỐNG 0 / 8 / 12 / 15 / 17 / 19 px; ném dọc: lệch NGANG 0 / 10 / 15 / 17 / 19 px về phía cột sạch), quay mặt về đích, ném Phi tiêu, GIỮ NGUYÊN
      hướng mặt và đứng yên (không rẽ) tới khi quả đích nổ xong. Ghi: tiêu có bay không, quả đích có nổ không và sau bao lâu, thân lúc tia tới chồng bao nhiêu px² (theo
      hình và theo x2, y2), mình có dính không (khiên tự động bật / bị nhốt), túi Phi tiêu trừ mấy.
      Thêm biến thể "ném rồi mới giữ mặt bao lâu thì được rẽ": giữ mặt 0,05 / 0,10 / 0,15 s sau khi bấm rồi đi tiếp: quả đích còn nổ không (lô 10: đảo hướng sau 4,7 ms thì hụt).
   b. N7 · BÓNG ĐIỀU KHIỂN: (i) 30 lần "đặt → Space" lấy phân bố thời gian Space → nổ (nhỏ nhất, p50, p95), tách lần Space đầu không kích; (ii) "đặt lúc đang lướt góc dưới
      rồi Space ngay khi bóng vừa hiện" (như kiểu `luot` của Đinh): bóng rơi ô nào, mình có dính không, từ lúc bóng hiện tới lúc nổ bao lâu.
   c. N8 · QUẢ NỐI TRỄ: đặt bom gốc, rồi đặt quả thứ hai trong tầm nổ lây sao cho nó HIỆN lúc gốc còn 0,15 / 0,20 / 0,25 / 0,30 s: quả thứ hai có nổ cùng cụm không
      (hay nổ riêng sau), mình đứng ở góc dưới an toàn theo luật một phần ba.
   Mỗi lượt đo giữ đúng các chốt của khung cũ: chỉ làm khi CÒN Khiên tự động, không bom / tia lạ / máy trong vùng, đủ ô trống cần cho kiểu đó; không đủ thì bỏ lượt, trả phím cho não.
   Món không còn trong túi thì bỏ kiểu đó và ghi rõ. Không bao giờ dùng khiên tay, Kim, Lò xo trong lượt đo (để sai là lộ ra ngay).
2. KẾ HOẠCH ĐO sẵn (một hằng / một file json cạnh script) cho 3 đợt, mỗi đợt 1–2 trận, mỗi lượt ghi tên phép đo:
   đợt 1 = N1 (dai / kiểu hai cột kề), N2 (bang: lệch xuống 7 / 8 / 10 / 13), N3 (dat quét dx 13–19, dy 12–19, đứng yên và đang đi) bằng các kiểu CŨ;
   đợt 2 = N6; đợt 3 = N7 + N8. Ước số lượt mỗi trận 180 s làm được (theo log _luot cũ ngày 19/12) để biết cần mấy trận.
3. CHẾ ĐỘ THỬ KHÔNG BẤM: `--kho` (hoặc tên tương đương): in kế hoạch, điều kiện từng kiểu, phím sẽ gửi theo thứ tự + giờ, KHÔNG nối game, KHÔNG gửi phím. Và một phép tự thử
   chạy được không cần game (đối tượng giả / phát lại bản ghi _luot cũ ở do_dac/ban_ghi/20261219_22*_luot.jsonl.gz) cho phần tính điểm đứng, chọn ô, đọc kết quả.
4. SCRIPT ĐỌC KẾT QUẢ: Bot_auto/do_dac/doc_do_luot.py (mới, CHỈ ĐỌC bản ghi _luot): gom sự kiện "do_luot" thành bảng theo phép đo: số lượt, kết quả từng mốc, dính / không,
   thời gian (nhỏ nhất, p50, lớn nhất), kèm một dòng kết luận cho từng phép (ví dụ "ném ngang lệch xuống ≥ 12 px: 0 / 9 dính, đích nổ 9 / 9"). Chạy được trên 3 bản ghi _luot cũ.
5. GHI CHÚ: thêm mục "Đo nửa ô gói A" (≤ 25 dòng) vào Bot_auto/tai_lieu/ban_giao/hlm36.md: lệnh chạy từng đợt, lệnh đọc kết quả, cái gì công cụ KHÔNG đo được.

Được sửa: Bot_auto/do_dac/do_dinh_luot.py; thêm mới Bot_auto/do_dac/doc_do_luot.py và (nếu cần) Bot_auto/do_dac/ke_hoach_do_nua_o.json; Bot_auto/tai_lieu/ban_giao/hlm36.md (chỉ THÊM mục mới).
  Ngoài danh sách = KHÔNG đụng; buộc phải đụng thì dừng và báo (ví dụ nếu đường `vong_pro.choi_that(lop=..., so_may=..., level=...)` mà công cụ đo đang mượn không còn
  chạy với hạ tầng mới: KHÔNG tự sửa vong_pro.py, ghi rõ chỗ lệch để Claude chính xử lý).
CẤM sửa: mọi file não (nao_pro/nao_pro.py, mon_danh.py, cua_pro.py, vong_noi.py, tin_pro.py, dich_pro.py, thong_so_pro.json, vong_pro.py), hạ tầng đánh lô (an_toan, dieu_phong,
  choi_lo, danh_lo, phong_lo, phong_khoa, truoc_tran), Bot_auto/cham/, do_dac/ghi.py, do_dac/doc_game.py, do_dac/phim.py (dùng chung với tool cày vàng), mon/, nao/, san_boss/,
  CLAUDE.md, CHOT.md, TIEN_DO.md, NOI_TIEP.md.

An toàn (bắt buộc):
  - Agent KHÔNG chạy / mở game, không gửi phím / chuột, không đọc bộ nhớ game đang chạy, không mở socket /tmp/sacnuoc_*; KHÔNG chạy do_dinh_luot.py với PID thật
    (chỉ chạy chế độ --kho và phép tự thử giả), không chạy vong_pro.py --choi, danh_lo.py, phong_lo.py, truoc_tran.py. Không đụng các nick cày vàng và san_boss/.
  - Công cụ đo: bộ nhớ game CHỈ ĐỌC; phím gửi thẳng vào PID qua đường có sẵn của khung (không HID, không chuột thật); `finally` luôn nhả phím; dừng bằng SIGTERM được;
    mọi lượt đo có hạn thời gian, quá hạn thì nhả phím và trả quyền cho não; không bao giờ bấm nút tắt game, không bấm XÓA, không mua đồ.
  - Không commit git, không tạo .bak, không in mật khẩu.

Số phải đạt (agent TỰ KIỂM được, báo số thật + lệnh):
  1. `python do_dac/do_dinh_luot.py --kho ...` in đủ kế hoạch 3 đợt, không nối game (kiểm bằng cách chạy lúc KHÔNG truyền PID).
  2. Phép tự thử giả: mọi kiểu mới đi hết một lượt với đối tượng giả, phím gửi đúng thứ tự, nhả hết phím ở mọi nhánh (kể cả nhánh bỏ lượt và nhánh quá hạn).
  3. Các kiểu CŨ không đổi hành vi: phát lại / so kế hoạch mặc định cũ ra đúng như trước (ghi cách so).
  4. doc_do_luot.py chạy trên 3 bản ghi _luot ngày 19/12, ra bảng không văng.
  Agent KHÔNG tự chấm: chạy đo thật (Claude chính chạy, đọc log từng đợt), Codex soi.

Lệnh nặng chạy TỪNG CÁI MỘT qua do_dac/nang.sh. KHÔNG ngồi chờ bằng sleep / vòng lặp ghé xem. Ngân sách ~90 phút, tối đa 2 giờ; hết giờ thì DỪNG, bàn giao chỗ dở theo
thứ tự ưu tiên N6 → N7 → N8 → script đọc → kế hoạch N1–N3.
Cách sửa file: công cụ Edit / Write, KHÔNG heredoc. Thư mục tạm: /private/tmp/claude-501/s/756992140192/scratchpad/buoc2_a/ (tự tạo), chạy script tạm bằng `python -I`,
  có `if __name__ == "__main__":`, không đặt tên trùng module dự án (phong.py, ghi.py, phim.py, choi.py, canh.py...). Python: ~/SacNuocAutoClick/.venv/bin/python.

Báo lại (ngắn, tiếng Việt có dấu): diff theo file : hàm; từng kiểu đo mới: tham số, điều kiện làm lượt, chuỗi phím, ghi ra trường gì; 4 phép tự kiểm với số thật + lệnh;
  LỆNH CHÍNH XÁC để Claude chính chạy từng đợt đo (PID sẽ là game HLM36, phòng khoá, máy Rất dễ) và lệnh đọc kết quả; món nào cần có sẵn trong túi và mỗi đợt tốn khoảng mấy cái;
  rủi ro của từng kiểu đo (chỗ nào có thể dính / kẹt) và chốt chặn tương ứng; việc còn dở.
```

## Sau khi agent nộp (Claude chính)
1. Kiểm diff không đụng file cấm; chạy `--kho` + phép tự thử; Codex soi ngắn phần an toàn của công cụ (phím, nhả phím, hạn giờ) TRƯỚC khi chạy thật.
2. Kiểm túi đồ HLM36 (Phi tiêu, Bóng điều khiển, Đinh; thiếu thì mua bằng vàng), `truoc_tran.py`, rồi chạy từng đợt đo, đọc log sau mỗi đợt.
3. Bảng số → ghi `do_dac/SO_DO.md` + báo người dùng → đề bài gói B (Phi tiêu không rẽ + Bóng điều khiển lướt + đứng lệch sẵn) và gói C (thả lướt).
