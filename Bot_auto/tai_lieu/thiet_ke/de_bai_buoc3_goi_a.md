# Đề bài bước 3, gói A · Ba món kích nổ: TÍNH RA TRÚNG mới bấm · viết 21/12/2026 ~12:00

Thuộc [ke_hoach_pro_v2.md](ke_hoach_pro_v2.md) bước 3 (người dùng cho phép sang bước 3 lúc 11:45 ngày 21/12). Người làm: 1 agent Fable 5.2 high. Người soi: Codex. Thiết kế đã có: [pro_tan_cong.md](pro_tan_cong.md) mục C. Gói B của bước 3 (sau gói này): kéo 2–3 quả rồi kích (C5), hụt thì bồi món khác (C6), chọn món (C4), bom địch làm gốc.

```
Mục tiêu: Đinh, Phi tiêu, Bóng điều khiển dùng CHUNG một phép tính trúng: trước khi bấm, tính ra địch có kịp thoát khỏi tia không (địch chạy tiếp hướng dự đoán hết quãng phản xạ
  rồi mới né); chỉ bấm khi xác suất trúng đạt ngưỡng; mỗi lần xét đều ghi lại để chấm.
  Lời người dùng (thảo luận slide 20/12): "mình có thông số nên phải dự đoán timing được là trúng hay không", "không phải dùng item bừa rồi hụt"; coi địch chạy tiếp hướng cũ ~0,15 s rồi mới né
  (số tạm, là thông số chỉnh được); phải dự đoán hướng địch sẽ chạy; Bóng điều khiển: người giỏi thấy hộp là chạy ngay → tính địch biết từ lúc HỘP HIỆN; địch đứng yên núp thì chủ động kích.
Bản gốc: commit Claude chính nêu trong lời giao việc (= nền bước 3: bản gói C của bước 2 đã vá, `mon.kip_lech` false). Cây làm việc sạch phần não ở commit đó.
Đọc trước: Bot_auto/CHOT.md (mục nói về Đinh / Phi tiêu / Bóng điều khiển và dòng "Thảo luận slide 38 trận"); Bot_auto/tai_lieu/thiet_ke/thao_luan_slide_20261220.md mục 1, 2, 5;
  Bot_auto/tai_lieu/thiet_ke/pro_tan_cong.md mục "Số dùng chung" + C1, C2, C3, C4, C7, C8 (ĐỌC KỸ: đó là thiết kế của gói này); Bot_auto/do_dac/SO_DO.md mục I, L;
  Bot_auto/tai_lieu/phan_tich/20261221_so_nua_o_tu_ban_ghi.md mục C, E (trễ thật của Bóng điều khiển, Phi tiêu); Bot_auto/tai_lieu/phan_tich/20261221_pro_lo12_13.md;
  Bot_auto/tai_lieu/ban_giao/so_dich.md (sổ địch của bước 1: đọc được địch còn khiên / Kim / đang nhốt); Bot_auto/tai_lieu/ban_giao/hlm36.md mục 10–14.
  Khi có (Claude chính sẽ nhắn): Bot_auto/tai_lieu/phan_tich/20261221_bo_mau_don_mon.md + Bot_auto/do_dac/ban_ghi/bo_mau_don_mon.json = BỘ MẪU mọi đòn món đã ghi kèm kết quả thật
  (Codex đang dựng): đó là thước để chấm phép tính của bạn; chưa có thì tự lấy mẫu nhỏ từ bản ghi lô 12 + 13 để làm trước.

HIỆN TRẠNG (đọc code để nắm trước khi sửa): nao_pro/dich_pro.py lớp TinhDon (`danh_gia`, `cho_dich`, `gio_thoat`, `vung_no`) trả (p, v) cho một đòn; nao_pro/mon_danh.py lớp KhiNao
  (`duoc`, `nem`, `dinh`, ngưỡng `p_dinh` 0,5, `p_nem` 0,6, `co_so`) quyết định bấm; sự kiện `pro_mon` ghi p, v, nham, cum, vung. Lô 10–13: Đinh ích 5–9 / 9, Bóng điều khiển ích 3–4 / 9
  (nhốt 0–3 / 9), Phi tiêu ném 0–7 cú / 3 trận. Bóng điều khiển là món hụt nhiều nhất: 18 cú mỗi bản ở lô 12 + 13 chỉ nhốt 1–2, có 3–7 cú máy rời vùng trong lúc từ kích tới nổ.

VIỆC PHẢI LÀM (thứ tự ưu tiên; hết giờ dừng ở đâu bàn giao ở đó)
  1. PHÉP TÍNH TRÚNG DÙNG CHUNG (C1), một hàm cho cả ba món: vào = món, giờ bấm dự kiến, tập ô nổ + giờ tia tới từng ô (cả nổ lây), từng địch (vị trí x2 / y2, vận tốc, trạng thái);
     ra = P trúng từng địch + lý do. Các bước như C1 mục 1–7: giờ nổ dùng trễ MUỘN của món (lấy số thật ở SO_DO mục I, L và bộ mẫu); mốc địch "thấy" theo món (Bóng điều khiển: lúc hộp HIỆN,
     không phải lúc bấm kích); trong quãng phản xạ địch đi theo các nhánh dự đoán; sau đó né theo đường tốt nhất theo px thân (dùng thước nửa ô / luật một phần ba có sẵn, vị trí máy chủ của địch);
     nhánh "dính" khi dư < biên; P = tổng xác suất nhánh dính. P = 0 nếu lúc tia tới địch còn khiên / bất tử / đang bị nhốt sẵn (đọc từ sổ địch + cờ trong bộ nhớ).
  2. DỰ ĐOÁN HƯỚNG (C2), bản đầu gồm 3 thứ: quán tính (thẳng / rẽ / quay / đứng; số lấy từ bộ mẫu, chưa có thì số tạm của thiết kế), hình bàn (hướng bị chặn = 0; chưa tới tâm ô thì chưa rẽ được),
     bom đang ép theo MẮT ĐỊCH (hướng dẫn vào ô họ thấy sắp nổ gần như 0; về chỗ trú gần nhất được nhân lên). "Ý định" và "thói quen từng người" (C2 mục 4, 5) CHƯA làm ở gói này.
  3. PHẢN XẠ là thông số (C3): một khoá JSON (mặc định 0,15 s cho người; cho máy Cực khó lấy phân vị 25 % từ bộ mẫu) + khung để sau này chỉnh theo từng đối thủ. Chưa làm phần tự học trong trận.
  4. CHỈ BẤM KHI P ĐẠT NGƯỠNG: thay / bọc cách quyết định hiện có của KhiNao bằng P mới cho cả ba món, ngưỡng trong JSON (số tạm của thiết kế: đòn giết 0,6, đòn bào bằng món 0,8; bạn chỉnh theo
     bộ mẫu sao cho số cú bấm không sụp về 0). Có CÔNG TẮC trong JSON để quay về cách cũ. Mọi cửa an toàn của MÌNH (duyet_no, du_kich, rút, khiên, thả lệch) giữ nguyên, không nới.
     Địch đứng yên núp trong vùng: P cao theo đúng phép tính, không cần luật riêng.
  5. GHI: mỗi lần XÉT một đòn món (kể cả không bấm) ghi một sự kiện (vd `pro_xet_mon`): món, giây, P từng địch, nhánh lớn nhất, lý do không bấm (P thấp / địch khiên / cửa an toàn bác / thiếu món);
     gộp các nhịp liên tiếp cùng đòn thành một dòng. Mỗi cú bấm ghi P lúc bấm; nhịp sau ghi kết quả thật từng địch (nhốt / mất khiên / thoát / gặp khiên) để chấm P.
  KHÔNG làm ở gói này: kéo 2–3 quả rồi kích (C5), bồi khi hụt (C6), đổi thứ tự chọn món (C4), đòn bào / giết theo sổ đồ (C7 chỉ dùng phần "đang khiên / đang nhốt thì P = 0"), ý định + thói quen (C2.4–5),
     tự học phản xạ trong trận, mọi thứ của bước 4–7; không đổi cách nối bom, cách múa, thả lệch, gỡ kẹt của bước 2.

Được sửa: Bot_auto/nao_pro/dich_pro.py, nao_pro/mon_danh.py, nao_pro/nao_pro.py (chỉ chỗ gọi), một module MỚI trong nao_pro/ cho phép tính trúng nếu cần (tên không trùng module có sẵn),
  nao_pro/kiem_pro.py (chỉ THÊM ca). Được đổi thông số: Bot_auto/nao_pro/thong_so_pro.json: thêm MỘT khối mới (vd "trung") + công tắc; khoá cũ trong "mon" chỉ đổi khi buộc phải đổi và nêu rõ.
  Ngoài danh sách = KHÔNG đụng; buộc phải đụng thì dừng và báo.
CẤM sửa: Bot_auto/cham/, nao_pro/dat_lo.py, nao_pro/dem_*.py, nao_pro/mo_tran.py, nao_pro/do/, nao_pro/an_toan.py, truoc_tran.py, danh_lo.py, phong_lo.py, phong_khoa.py, dieu_phong.py, choi_lo.py,
  kiem_ha_tang.py, nao_pro/vong_pro.py, nao_pro/vong_noi.py, nao_pro/cua_pro.py, nao_pro/nua_o.py (chỉ GỌI), tin_pro.py, bộ kiểm có sẵn (kiem_canh, dien_tap*), san_boss/, nao_boss_moi/, nao/, mon/ (chỉ GỌI
  so_dich), do_dac/, CLAUDE.md, CHOT.md, TIEN_DO.md, NOI_TIEP.md.

Số phải đạt: KHÔNG có ngưỡng tuyệt đối. Phép tính MỚI so với phép tính CŨ trên CÙNG bộ mẫu; rồi bản mới so với bản gốc bằng lô trận thật xen kẽ (cham/bang_diem.py, Claude chính đọc).
  Claude chính sẽ nhìn ở lô: dính KHÔNG tăng; tỉ lệ "món nổ mà máy bị nhốt hoặc mất khiên" của Bóng điều khiển và Phi tiêu TĂNG; số cú bấm món không sụp (mỗi món vẫn được dùng); nhốt do bom mình mỗi phút không giảm.
  Agent TỰ KIỂM được (báo số thật, kèm lệnh đã chạy):
   1. Bàn tay `do_dac/nang.sh ~/SacNuocAutoClick/.venv/bin/python nao_pro/kiem_pro.py --ban-tay` đạt hết ca cũ + ca mới (ca mới phải SAI trên bản gốc): ít nhất "địch đang khiên → P = 0, không bấm",
      "địch trong ngõ cụt 1 ô → P cao", "địch chạy vuông góc sát mép vùng → P thấp", "Bóng điều khiển tính từ lúc hộp hiện", "tắt công tắc thì quyết định như bản gốc".
   2. CHẤM P trên bộ mẫu (hoặc mẫu tự lấy nếu bộ mẫu chưa có): chia nhóm theo P (< 0,3 · 0,3–0,5 · 0,5–0,7 · 0,7–0,9 · ≥ 0,9): tỉ lệ dính thật từng nhóm và điểm Brier, đặt CẠNH NHAU phép tính cũ và mới,
      tách theo món. Mới phải có Brier thấp hơn cũ và tỉ lệ dính tăng dần theo nhóm P. Phép chấm tự viết: ghi "chưa thẩm định", nêu rõ cách khớp đòn với mẫu.
   3. Với ngưỡng bạn chọn: trên các trận lô 12 + 13 (phát lại), số cú bấm mỗi món cũ → mới, và trong các cú cũ đã bấm: bao nhiêu cú mới sẽ KHÔNG bấm, kết quả thật của chúng là gì (hụt hay trúng).
   4. `nao_pro/vong_pro.py --xem` 6 trận lô 13 không văng; thời gian tính p99 mỗi nhịp không tăng quá 10 % (phép tính trúng chỉ chạy khi có đòn đang xét, không chạy mỗi nhịp cho mọi ô).
  Agent KHÔNG tự chấm: bàn cảnh / diễn tập / trễ (cham/kiem_nhanh.sh, Claude chính chạy), trận thật, Codex soi.

Kiểm dài: KHÔNG tự chạy 40 / 160 lượt, không ngồi chờ bằng sleep / vòng lặp. Lệnh nặng (phát lại, bàn cảnh) qua do_dac/nang.sh, được chạy tối đa 3 cái cùng lúc.
  nang.sh đứng chờ quá 2 phút = đang có TRẬN THẬT (có thể có lô xác nhận đang đánh ~40 phút đầu của bạn): làm việc đọc / viết code trước, phát lại sau; không tự bỏ qua, không chạy lệnh nặng ngoài nang.sh.
Bản ghi: Bot_auto/do_dac/ban_ghi/<tên>_pro.jsonl.gz (chỉ của HLM36; danh sách lô: do_dac/ban_ghi/lo_lo*.json). Python: ~/SacNuocAutoClick/.venv/bin/python.

Ngân sách: ~90 phút, tối đa 2 giờ. Hết giờ: DỪNG, bàn giao theo thứ tự ưu tiên 1 → 2 → 5 → 4 → 3. Phép tính xong mà chưa kịp nối vào quyết định bấm thì để công tắc TẮT (chỉ ghi P, không đổi hành vi) và nói rõ.
Cách sửa file: dùng công cụ sửa file (Edit / Write). KHÔNG sửa bằng heredoc `python -`, `cat >`, `sed -i` (kể cả script tạm).
Thư mục tạm: /private/tmp/claude-501/s/756992140192/scratchpad/buoc3_goi_a/ (tự tạo, riêng của bạn). Chạy script tạm bằng `python -I`, có `if __name__ == "__main__":`, không đặt tên trùng module dự án.
An toàn: KHÔNG chạy / mở game, không gửi phím / chuột, không đọc bộ nhớ game đang chạy (không chạy vong_pro.py --choi, danh_lo.py, phong_lo.py, truoc_tran.py, choi_lo.py, do_dac/do_dinh_luot.py với PID),
  không mở socket /tmp/sacnuoc_*, không commit git, không tạo .bak, không in mật khẩu, không đụng các nick cày vàng và san_boss/. Thư mục do_dac/ban_ghi/ban_lo/ là bản xuất cho lô: không sửa, không đọc nhầm code ở đó.
  Không tự mở agent con.

Báo lại (ngắn, tiếng Việt có dấu): diff theo file : hàm; mọi thay đổi NGOÀI đề (kể cả thông số); bảng 4 phép tự kiểm với số thật cũ → mới và lệnh đã chạy; ngưỡng bạn chọn + vì sao;
  công tắc đang BẬT hay TẮT; điều còn lo (nhất là: chặt quá làm không bấm món; phần dự đoán hướng đúng tới đâu với máy, và với NGƯỜI thì chưa có mẫu); việc còn dở.
```

## Sau khi agent nộp (Claude chính)
1. `git diff --stat <gốc> -- Bot_auto/cham Bot_auto/nao_pro/dat_lo.py Bot_auto/nao_pro/mo_tran.py Bot_auto/nao_pro/do Bot_auto/nao_pro/vong_pro.py Bot_auto/nao_pro/vong_noi.py Bot_auto/nao_pro/cua_pro.py Bot_auto/nao_pro/nua_o.py Bot_auto/nao Bot_auto/mon Bot_auto/do_dac` phải RỖNG.
2. `cham/kiem_nhanh.sh <thư mục> 8` → commit → `truoc_tran.py` → lô 14 (`danh_lo.py --cu <nền bước 3> --moi <commit>`) + lô đảo → `bang_diem.py --lo` → Codex soi.
3. Báo người dùng số trước / sau → gói 3B.
