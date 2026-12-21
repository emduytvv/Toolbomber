# Đề bài bước 3, gói B · Ba món kích nổ: DỰNG CỤM RỒI KÍCH · viết 21/12/2026 ~14:15

> **ĐỔI 21/12 ~18:10 (người dùng): BỎ "hụt thì bồi" (việc 3, `boi`) và "bom địch cũng bắn Phi tiêu" (việc 1b, `tieu_cum`).** Hai công tắc để TẮT.

Thuộc [ke_hoach_pro_v2.md](ke_hoach_pro_v2.md) bước 3. Gói A (`0abbb53`) đã có phép tính trúng P dùng chung ([de_bai_buoc3_goi_a.md](de_bai_buoc3_goi_a.md)). Người làm: 1 agent Fable 5.2 high. Người soi: Codex. Thiết kế đã có: [pro_tan_cong.md](pro_tan_cong.md) mục C4, C5, C6, B3, B4.

```
Mục tiêu: ba món kích nổ (Đinh, Phi tiêu, Bóng điều khiển) thôi là ba đòn lẻ "gặp thì bấm": bot CHỦ ĐỘNG dựng một CỤM bom thường (cụm đang nằm, của mình hay của địch, cộng 0–2 quả thả thêm)
  rồi dùng MỘT món làm KÍP cho cả cụm nổ ngay, chọn món theo P, và hụt thì bồi món khác khi tính ra trúng.
  Lời người dùng (thảo luận slide 20/12, kế hoạch bước 3): "có thể kéo 2–3 quả rồi đinh tiêu kích nổ"; "kích nổ xịt rồi tiêu tiếp"; "đan xen bom với món"; "có thể nối chính bom của địch luôn"
  (bom địch cũng bắn Phi tiêu vào được); "mình có thông số nên phải dự đoán timing được là trúng hay không", "không phải dùng item bừa rồi hụt".
Bản gốc: commit Claude chính nêu trong lời giao việc (= bản gói A của bước 3 sau khi Codex soi). Cây làm việc sạch phần não ở commit đó.
Đọc trước: Bot_auto/CHOT.md (mục về Đinh / Phi tiêu / Bóng điều khiển, mục 8 "cấm Đinh xịt"); Bot_auto/tai_lieu/thiet_ke/thao_luan_slide_20261220.md mục 5;
  Bot_auto/tai_lieu/thiet_ke/pro_tan_cong.md mục "Số dùng chung" + B3, B4, C1, C4, C5, C6 (ĐỌC KỸ: C4–C6 + B4 là thiết kế của gói này); Bot_auto/do_dac/SO_DO.md mục I, L;
  Bot_auto/tai_lieu/thiet_ke/de_bai_buoc3_goi_a.md (gói trước) + báo cáo Codex soi gói A: Bot_auto/tai_lieu/phan_tich/20261221_pro_lo15_16.md
  + báo cáo Codex sửa gói A: Bot_auto/tai_lieu/phan_tich/20261221_buoc3_goi_a_sua1.md (nhãn kết quả mới, sự kiện mới, ước giờ đặt → nổ của Bóng điều khiển);
  Bot_auto/tai_lieu/phan_tich/20261221_bo_mau_don_mon.md + Bot_auto/do_dac/ban_ghi/bo_mau_don_mon.json (bộ mẫu 289 đòn món có kết quả thật: thước chấm P);
  Bot_auto/tai_lieu/phan_tich/20261221_pro_lo12_13.md (Bóng điều khiển, Phi tiêu trong trận thật); Bot_auto/tai_lieu/ban_giao/hlm36.md mục 10–14.

HIỆN TRẠNG (đọc code để nắm trước khi sửa)
  - nao_pro/tinh_trung.py: TinhTrung.tinh(td, món, các ô nổ, giờ nổ muộn, giờ nổ sớm, mốc địch thấy, ...) trả P từng địch; gio_tia đã tính cả chuỗi nổ lây; tham số `chan` = ô chặn.
  - nao_pro/mon_danh.py, MonDanh.nhip: mỗi nhịp chỉ xét MỘT loại món theo vòng xoay (`self.luot % 3`), món nào tới lượt mà qua ngưỡng thì bấm, KHÔNG so P giữa các món;
    hai đòn món cách nhau ≥ `mon.cach_don` 3,0 s (chặn luôn mọi cú bồi).
    · Bóng điều khiển: chỉ đặt ở ô ĐANG ĐỨNG như một quả lẻ (`[i0]`), ra khỏi tia rồi kích; P chỉ để ghi (`trung.chi_ghi: ["remote"]`). Còn quả điều khiển trên sàn thì MỌI Space là kích
      (không thả được bom thường). Bộ mẫu: P lúc KÍCH đoán tốt (Brier 0,351 → 0,240; 23 / 24 cú nhốt có P cao), P lúc ĐẶT đoán kém (0,296 → 0,334): ép theo P lúc đặt thì mất 23 / 26 cú nhốt.
    · Phi tiêu: `_nem_xet` ném vào quả đầu tiên trên hướng đang chạy (bom địch bị nhân 0,8 / 0,6); `_cho_nem` (chủ động đi tới chỗ ném) chỉ xét bom của MÌNH.
    · Đinh: `mo_luot` (Đinh lướt tại ô đang đứng khi máy kẹt trong tia) và đòn Đinh có khiên; không có kiểu "thả 1–2 quả rồi quả chót lên Đinh".
  - Sau vòng Codex sửa 1 (21/12 ~14:45): `TinhTrung._cham` cộng diện tích thân trên mọi ô có tia (luật một phần ba đúng nghĩa); `_nhanh` trả tổng nhánh = 1; nhãn kết quả `pro_mon_kq` chỉ nhận máy có thân
    chồng ≥ 316 px² lên ĐÚNG vùng nổ của đòn, khiên có trước nổ = `gap_khien`, thêm khoá `nguon`, `trong_vung`, `cung_mau` (đây là nhãn để biết đòn nào thật sự HỤT cho việc 3); `pro_dinh_dat` ghi P lúc đặt Đinh;
    `MonDanh._cho_kich_p` ước giờ đặt → nổ của Bóng điều khiển (sai số trung bình 277 → 35 ms trên 17 cú thật). Brier phép cũ / gói A / sau sửa: bộ mẫu 0,226 / 0,170 / 0,164; tập kiểm lô 5–11 0,208 / 0,177 / 0,167;
    Bóng điều khiển lúc ĐẶT 0,296 / 0,334 / 0,259 (sau sửa đã hơn phép cũ). Riêng 40 cú bấm của 6 trận mới lô 15 + 16 thì P CHƯA hơn phép cũ (mẫu nhỏ, lại là các cú đã được P chọn): coi P là thước tốt hơn cũ
    nhưng chưa chắc; mọi quyết định mới dựa trên P phải có công tắc và có ghi để chấm lại.
  - nao_pro/vong_noi.py: quả nối luôn bám vào một GỐC GIÀ sắp nổ (`keo_toi_da` 2); chưa có đòn "cụm tự chủ, không cần gốc già".
  - Lô 12–16 (4 máy Cực khó, mỗi bản 3 trận): Đinh ích 5–6 / 9, Bóng điều khiển ích 4–7 / 9 nhưng nhốt chỉ 0–3 / 9, Phi tiêu dùng 3–6 cú / 3 trận ích 3. Bóng điều khiển là món yếu nhất.

VIỆC PHẢI LÀM (thứ tự ưu tiên; hết giờ dừng ở đâu bàn giao ở đó; MỖI mức một công tắc riêng trong JSON, tắt hết = y bản gốc)
  Ý chung: MỘT bộ lập đòn "cụm + kíp" (đặt ở module mới): ứng viên = (cụm bom thường đang nằm ∪ 0–2 quả mình thả thêm) × (kíp là Bóng điều khiển / Đinh / Phi tiêu);
     mỗi ứng viên tính P bằng TinhTrung cho đúng lúc nổ dự kiến (trễ MUỘN của kíp, mốc địch thấy theo từng quả: quả thường thấy từ lúc hiện, kíp theo món);
     qua ngưỡng P + qua mọi cửa an toàn của mình thì làm; chọn ứng viên P cao nhất.
  1. KÍP VÀO CỤM ĐANG NẰM (0 quả thêm; C4 hàng Bóng điều khiển + B4): 
     a. Bóng điều khiển đặt vào một ô TRONG vùng tia của cụm (không cần là ô đang đứng nếu tới kịp; bản đầu cho phép chỉ ô đang đứng + ô kề trên đường đang chạy), Space sau ≥ `kich_sau_dat`: cả cụm nổ.
        Quyết định ĐẶT: theo P của CẢ CỤM tính tới lúc kích sớm nhất (không theo P quả lẻ). Tới lúc kích: tính lại P; đạt thì kích ngay; chưa đạt thì được GIỮ quả một quãng ngắn
        (thông số, gợi ý ≤ 0,6 s) chờ địch vào vùng / hết khiên rồi kích; hết quãng giữ thì kích như cũ (món đã tiêu, không để kẹt Space). Vì thế bỏ được `chi_ghi: ["remote"]` cho đòn cụm;
        quả lẻ không có cụm thì bạn chọn: giữ cách cũ hoặc siết theo P lúc kích, nêu số trên bộ mẫu.
     b. Phi tiêu ném vào quả GẦN MÌNH nhất của cụm (2–3 ô, trễ ngắn nhất), để dây chuyền mang tia tới địch (C4 "xa gần"); `_cho_nem` xét cả cụm có bom ĐỊCH khi P đạt (bỏ / giảm hệ số phạt bom địch nếu bộ mẫu cho thấy
        ném bom địch vẫn nổ như bom mình: nêu số). Cửa sổ "địch đang kéo bom" (B4): địch có ≥ 2 quả hiện trong 0,5 s gần nhất và thân còn trong vùng → xét kíp ngay vào cụm đó.
     c. CHỌN MÓN THEO P (C4 "thứ tự chọn"): trong cùng một lần xét, tính P cho mọi món khả thi rồi lấy P cao nhất; lệch < 0,1 thì đòn GIẾT lấy Đinh trước, đòn bào lấy món còn nhiều nhất
        so với giờ còn lại. Không còn "món nào tới lượt xoay thì bấm". Giữ thời gian tính: xem tự kiểm 4.
  2. THẢ THÊM 1–2 QUẢ RỒI KÍCH (C5 + B3): cụm tự chủ, không cần gốc già. Mở đòn khi P (tính cho lúc nổ dự kiến của cả dãy) đạt ngưỡng NGAY TRƯỚC quả đầu; xét lại trước quả chót / trước khi tiêu món:
     địch đã đổi nhánh (P tụt dưới ngưỡng) thì BỎ quả chót, KHÔNG tiêu món (các quả thường đã thả cứ để nổ theo giờ thường, làm gốc cho vòng nối). Ba cách chốt theo bảng C5:
     quả chót là Bóng điều khiển rồi Space · quả chót thả lên Đinh (Đinh lướt) · chạy ra 2–3 ô quay lại ném Phi tiêu. Hình cụm: ô địch đứng nằm ở cột / hàng GIỮA, hoặc phía ngoài là tường
     (2 quả + tường = 3 quả). Quả đầu chỉ thả khi nó là tường chặn cửa hoặc làm vùng dày thêm (B3), không thì kéo ít quả hơn.
     Luật cứng: lối ra của mình ở PHÍA TRƯỚC dãy (không tự xây tường sau lưng); mọi quả kế + kíp phải được cửa duyệt TRƯỚC khi thả quả đầu (lô 5: 23 / 27 dãy đứt vì cửa không cho quả hai);
     xác nhận từng quả hiện rồi mới kéo tiếp; được bỏ quả chót; không mở khi địch còn khiên / bất tử (P = 0 đã lo), không mở khi `n.tt.ngung_noi` (mạng trễ); Đinh chỉ đặt khi bom + đường lướt đã chắc (cấm Đinh xịt).
  3. HỤT THÌ BỒI (C6): ngay khi một đòn món nổ mà địch thoát (đã có `pro_mon_kq`): tia cháy 0,76 s là TƯỜNG (đưa vào `chan` tới t_nổ + 0,76); túi = các ô địch còn tới được; túi ≤ 4 ô và
     có món thứ hai đưa tia phủ túi với P ≥ ĐÚNG ngưỡng như một đòn mới → bấm ngay, riêng cú bồi bỏ qua `mon.cach_don`. Không có thì thôi, không bấm đuổi. Ghi cặp (hụt → bồi) và kết quả.
  KHÔNG làm ở gói này: dồn địch hết đường / bản đồ thoát A1–A6, nối cầu B2, nối tự do B1 (bước 4); khiên, Lò xo, thời điểm, đòn bào / giết theo sổ đồ C7 (bước 5); ý định + thói quen (C2.4–5), tự học phản xạ;
     không đổi cách múa, nối vào gốc già, thả lệch, gỡ kẹt, ném lệch / kích lệch của bước 2; không đổi phép tính P của gói A trừ khi là lỗi (nêu rõ).

Được sửa: Bot_auto/nao_pro/mon_danh.py, nao_pro/tinh_trung.py (chỉ THÊM tham số / hàm, kết quả cũ giữ nguyên khi không dùng), nao_pro/nao_pro.py (chỉ chỗ gọi + ứng viên di chuyển cho đòn mới),
  một module MỚI trong nao_pro/ cho bộ lập đòn (tên không trùng module có sẵn), nao_pro/cua_pro.py (chỉ THÊM hàm mới nếu thiếu phép duyệt cho dãy + kíp; KHÔNG đổi hàm có sẵn, không nới cửa nào),
  nao_pro/kiem_pro.py (chỉ THÊM ca). Được đổi thông số: Bot_auto/nao_pro/thong_so_pro.json: thêm khoá trong khối "trung" (hoặc một khối mới) + công tắc từng mức; khoá cũ chỉ đổi khi buộc phải đổi và nêu rõ.
  Ngoài danh sách = KHÔNG đụng; buộc phải đụng thì dừng và báo.
CẤM sửa: Bot_auto/cham/, nao_pro/dat_lo.py, nao_pro/dem_*.py, nao_pro/mo_tran.py, nao_pro/do/, nao_pro/an_toan.py, truoc_tran.py, danh_lo.py, phong_lo.py, phong_khoa.py, dieu_phong.py, choi_lo.py,
  kiem_ha_tang.py, nao_pro/vong_pro.py, nao_pro/vong_noi.py (chỉ GỌI / đọc), nao_pro/nua_o.py (chỉ GỌI), nao_pro/dich_pro.py, tin_pro.py, bộ kiểm có sẵn (kiem_canh, dien_tap*), san_boss/, nao_boss_moi/,
  nao/, mon/ (chỉ GỌI), do_dac/, CLAUDE.md, CHOT.md, TIEN_DO.md, NOI_TIEP.md. Ca bàn tay CŨ trong kiem_pro.py không được sửa / đảo (cần đổi thì dừng và báo).

Số phải đạt: KHÔNG có ngưỡng tuyệt đối. Bản mới so với bản gốc bằng lô trận thật xen kẽ (cham/bang_diem.py, Claude chính đọc).
  Claude chính sẽ nhìn ở lô: dính KHÔNG tăng; hết đường không tăng; có đòn "cụm + kíp" thật trong trận (đếm riêng, nhốt / đòn); tỉ lệ "món nổ mà máy bị nhốt hoặc mất khiên" của Bóng điều khiển TĂNG;
  nhốt do bom mình mỗi phút không giảm; số cú bấm mỗi món không sụp về 0.
  Agent TỰ KIỂM được (báo số thật, kèm lệnh đã chạy):
   1. Bàn tay `do_dac/nang.sh ~/SacNuocAutoClick/.venv/bin/python nao_pro/kiem_pro.py --ban-tay` đạt hết ca cũ + ca mới (ca mới phải SAI trên bản gốc), ít nhất: "cụm 2 quả phủ địch trong hốc + có Bóng điều khiển
      → đặt kíp vào cụm, kích khi P đạt"; "P lúc kích tụt → giữ, hết quãng giữ thì kích"; "hai món cùng khả thi → lấy P cao hơn"; "mở dãy 2 quả + kíp, địch đổi nhánh trước quả chót → bỏ quả chót, không tiêu món";
      "lối ra sau lưng bị chính dãy bịt → không mở"; "đòn hụt, túi ≤ 4 ô, có món P đạt → bồi trong 0,76 s dù chưa đủ cach_don"; "đòn hụt, P bồi thấp → không bấm"; "tắt hết công tắc → quyết định như bản gốc".
   2. CƠ HỘI trên trận đã ghi (phát lại 11 trận lô 15 + 16 và 6 trận lô 14): đếm số lúc bộ lập đòn thấy ứng viên đạt ngưỡng cho từng mức (1a, 1b, 2, 3), bản gốc đã làm gì ở lúc đó; nêu 3 ví dụ (trận, giây).
      Mục đích: biết trước mỗi trận sẽ có khoảng mấy đòn kiểu mới (0 là chặt quá; hàng chục là lỏng quá).
   3. CHẤM P trên bộ mẫu cho các đòn Bóng điều khiển: quy tắc mới (đặt theo P cả cụm, kích theo P lúc kích + quãng giữ) giữ được bao nhiêu trong 26 cú nhốt, bỏ được bao nhiêu cú hụt. Phép chấm tự viết: ghi "chưa thẩm định".
   4. `nao_pro/vong_pro.py --xem` 6 trận lô 15 không văng; thời gian tính p99 mỗi nhịp không tăng quá 10 % (bộ lập đòn chỉ chạy khi có món + có địch trong tầm, và chia nhịp nếu cần).
  Agent KHÔNG tự chấm: bàn cảnh / diễn tập / trễ (cham/kiem_nhanh.sh, Claude chính chạy), trận thật, Codex soi.

Kiểm dài: KHÔNG tự chạy 40 / 160 lượt, không ngồi chờ bằng sleep / vòng lặp. Lệnh nặng (phát lại, bàn cảnh) qua do_dac/nang.sh, được chạy tối đa 3 cái cùng lúc.
  nang.sh đứng chờ quá 2 phút = đang có TRẬN THẬT: làm việc đọc / viết code trước, phát lại sau; không tự bỏ qua, không chạy lệnh nặng ngoài nang.sh.
Bản ghi: Bot_auto/do_dac/ban_ghi/<tên>_pro.jsonl.gz (chỉ của HLM36; danh sách lô: do_dac/ban_ghi/lo_lo*.json). Python: ~/SacNuocAutoClick/.venv/bin/python.

Ngân sách: ~90 phút, tối đa 2 giờ. Hết giờ: DỪNG, bàn giao theo thứ tự ưu tiên 1a → 1c → 1b → 2 → 3. Mức nào chưa xong / chưa tự kiểm đủ thì để công tắc của mức đó TẮT và nói rõ.
Cách sửa file: dùng công cụ sửa file (Edit / Write). KHÔNG sửa bằng heredoc `python -`, `cat >`, `sed -i`, `python -c` (kể cả script tạm).
Thư mục tạm: /private/tmp/claude-501/s/756992140192/scratchpad/buoc3_goi_b/ (tự tạo, riêng của bạn). Chạy script tạm bằng `python -I`, có `if __name__ == "__main__":`, không đặt tên trùng module dự án.
An toàn: KHÔNG chạy / mở game, không gửi phím / chuột, không đọc bộ nhớ game đang chạy (không chạy vong_pro.py --choi, danh_lo.py, phong_lo.py, truoc_tran.py, choi_lo.py, do_dac/do_dinh_luot.py với PID),
  không mở socket /tmp/sacnuoc_*, không commit git, không tạo .bak, không in mật khẩu, không đụng các nick cày vàng và san_boss/. Thư mục do_dac/ban_ghi/ban_lo/ là bản xuất cho lô: không sửa, không đọc nhầm code ở đó.
  Không tự mở agent con. Sự kiện mới KHÔNG được có khoá trùng tên mà khác kiểu với sự kiện cũ (gói A từng làm văng 40 / 40 diễn tập vì khoá `vi` của `pro_xet_mon` là dict trong khi bộ kiểm nối chuỗi):
  trước khi nộp chạy thử `nao_pro/dien_tap.py` 1 lượt ngắn qua nang.sh xem có văng không.

Báo lại (ngắn, tiếng Việt có dấu): diff theo file : hàm; mọi thay đổi NGOÀI đề (kể cả thông số); bảng 4 phép tự kiểm với số thật cũ → mới và lệnh đã chạy; ngưỡng + quãng giữ bạn chọn và vì sao;
  từng công tắc đang BẬT hay TẮT; tên sự kiện mới + khoá (để Claude chính chấm); điều còn lo (nhất là: tự nhốt mình khi kéo dãy; giữ quả điều khiển làm đứng im; chặt quá không có đòn nào); việc còn dở.
```

## Sau khi agent nộp (Claude chính)
1. `git diff --stat <gốc> -- Bot_auto/cham Bot_auto/nao_pro/dat_lo.py Bot_auto/nao_pro/mo_tran.py Bot_auto/nao_pro/do Bot_auto/nao_pro/vong_pro.py Bot_auto/nao_pro/vong_noi.py Bot_auto/nao_pro/nua_o.py Bot_auto/nao_pro/dich_pro.py Bot_auto/nao Bot_auto/mon Bot_auto/do_dac` phải RỖNG; `git diff <gốc> -- Bot_auto/nao_pro/cua_pro.py Bot_auto/nao_pro/kiem_pro.py | grep "^-"` chỉ được có dòng `---`.
2. `cham/kiem_nhanh.sh <thư mục> 8` → commit → `truoc_tran.py` → lô 17 (`danh_lo.py --cu <gốc> --moi <commit>`) + lô đảo → `bang_diem.py --lo` → Codex soi → Codex khác sửa.
3. Báo người dùng số trước / sau của bước 3 → xin phép sang bước 4.
