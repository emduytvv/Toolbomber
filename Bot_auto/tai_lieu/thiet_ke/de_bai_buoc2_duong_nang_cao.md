# Đề bài bước 2 (mở lại) · ĐƯỜNG MOVE NÂNG CAO làm đường đi mặc định · viết 21/12/2026 ~21:58

Thuộc [ke_hoach_pro_v2.md](ke_hoach_pro_v2.md) bước 2. Người làm: 1 agent Claude Fable 5.2, effort high (tư duy + code; người dùng đổi 21/12 ~22:10, việc 0 do agent Opus bắt đầu rồi bàn giao: `tai_lieu/ban_giao/buoc2_viec0_ban_giao.md`). Người soi: Codex. Người dùng đã bàn và duyệt tư duy ngày 21/12 ~21:30–21:57 ([CHOT.md](../../CHOT.md) mục 4, khối "BÀN LẠI BƯỚC 2").
Ảnh minh hoạ: [duong_move_nang_cao.png](../duong_move_nang_cao.png), [nua_o_cot_c2.png](../nua_o_cot_c2.png), [nua_o_hang_h5.png](../nua_o_hang_h5.png).

```
Mục tiêu: não HLM36 ĐI và ĐỨNG trên "đường move nâng cao" làm tư thế mặc định gần như cả trận, ở mọi chỗ địa hình cho phép; chỗ hẹp thì đi giữa ô như hiện nay.
  Không dính thêm, không farm chậm đi, không làm hỏng nối bom / món đang có.
Bản gốc: commit Claude chính nêu trong lời giao việc (não = e6ca429). Cây làm việc sạch phần não ở commit đó.

LỜI NGƯỜI DÙNG (nguyên văn, 21/12)
  - Nửa ô: "đứng 1 phần ở hàng, cột đó, vẫn đặt bom được ở hàng, cột đó, nhưng không dính dame".
  - Lúc nào đi nửa ô: "gần như cả trận vì chả mất gì lại vừa dễ dame và bom và vừa khiến địch khó dame".
  - Chỗ hẹp: "thì đứng giữa bình thường thôi".
  - Ý tưởng: "chủ động cho nhân vật move xung quanh các đường nâng cao thôi, vừa an toàn vừa dễ dame và nối bom".
  - Duyệt: "phần đầu game nên tập trung farm, lúc nào đi được đường nâng cao thì đi, chủ động phần này ... còn về phần 2px hẹp như bạn nói thì kiếm cách xử lý".

ĐỊNH NGHĨA (theo ĐIỂM ĐỨNG x, y của hình mình; ô của mình = ô bom sẽ rơi = (x // 40, (y + 4) // 40); thân = hộp 32 × 15 px từ y + 4 tới y + 19; dính khi tổng diện tích thân trên các ô
có tia >= 316 px² trong 480)
  - Đường CỘT: |dx| 15–20 px so với giữa cột (mỗi cột 2 đường, trái và phải). Đi DỌC trên đó: bom vẫn rơi vào cột mình, tia dọc của RIÊNG cột mình không trúng, tia dọc của RIÊNG cột bên
    cũng không trúng (tới |dx| 25). Hai cột kề CÙNG có tia thì dính. Cần ô bên đi được (thân lấn sang 11–16 px), nếu không game kéo về giữa làn còn trống.
  - Đường HÀNG: dy 6,2–16 px XUỐNG so với giữa hàng (mỗi hàng chỉ 1 đường; lệch lên phải ~30 px thì bom đã rơi sang hàng trên). Đi NGANG trên đó: bom vẫn rơi vào hàng mình, tia ngang của
    riêng hàng mình không trúng. Tia ngang của riêng hàng DƯỚI chỉ không trúng khi dy <= 10,8 → vùng né được cả hai hàng (từng hàng nổ riêng) chỉ là dy 6,2–10,8 (4,6 px). Cần ô dưới đi được.
  - GÓC: chỗ đường cột gặp đường hàng. Chữ thập của quả bom ngay dưới chân chỉ không trúng khi (|dx| − 4) × (dy − 1) > 164.
  - Tia CẮT NGANG đường đang đi (tia ngang khi đang ở đường cột, tia dọc khi đang ở đường hàng) vẫn trúng như đứng giữa ô: đường nâng cao KHÔNG thay việc tính từng đợt nổ.
  Số gốc: Bot_auto/do_dac/SO_DO.md mục 7 và L; tai_lieu/phan_tich/20261221_so_nua_o_tu_ban_ghi.md; tai_lieu/thiet_ke/pro_nen_tang.md mục A1–A3, A6. Thước có sẵn: nao_pro/nua_o.py (KHÔNG viết thước thứ hai).

Đọc trước: Bot_auto/NOI_TIEP.md; Bot_auto/CHOT.md mục 4 (khối NỬA Ô và BÀN LẠI BƯỚC 2), mục 5 (né + di chuyển: luôn giữ >= 1 phím hướng), mục 6 (farm);
  tai_lieu/thiet_ke/pro_nen_tang.md mục A1–A3, A6 (rủi ro trượt làn, bị kéo về tâm làn); mon/di_dung.py (đoán trượt); nao_pro/nua_o.py; tai_lieu/phan_tich/20261221_buoc2_goi_b_soi.md,
  20261221_buoc2_goi_b_sua1.md, 20261221_buoc2_goi_c_sua1.md, 20261221_pro_lo12_13.md (nửa ô đã làm tới đâu, chỗ nào từng gây lo); 20261221_buoc3_goi_b_soi3.md mục 4 (lỗi của VIỆC 0).

SỐ NỀN (đo 21/12 ~21:55 bằng cham/do_buoc2.py; "bản trước" = lô 17d + 18, 6 trận; "bản gốc" = lô 19, 3 trận 191851 192205 192520, não e6ca429; 4 máy Cực khó, Thuyền Chiến 15, mạng sạch)
  | Dòng                                                         | Lô 17d + 18 (6 trận)        | Lô 19 = BẢN GỐC (3 trận)   |
  | 1. Thời gian ĐI THEO đường / thời gian có đường              | 67,4 / 980,9 s = 6,9 %      | 28,6 / 483,6 s = 5,9 %     |
  |    lúc đang đi DỌC (đường cột)                               | 2,8 / 412,5 s = 0,7 %       | 1,4 / 218,6 s = 0,6 %      |
  |    lúc đang đi NGANG (đường hàng)                            | 53,1 / 451,8 s = 11,7 %     | 22,7 / 208,5 s = 10,9 %    |
  |    lúc ĐỨNG YÊN                                              | 11,5 / 116,6 s = 9,9 %      | 4,5 / 56,6 s = 8,0 %       |
  |    pha farm (còn hơn 14 thùng)                               | 13,1 / 202,1 s = 6,5 %      | 4,2 / 108,4 s = 3,9 %      |
  |    pha đánh (sân thoáng)                                     | 54,3 / 778,8 s = 7,0 %      | 24,4 / 375,2 s = 6,5 %     |
  | 2. Chạy DỌC trên đường cột >= 1 ô                            | 1 quãng                     | 0 quãng                    |
  |    Chạy NGANG trên đường hàng >= 1 ô                         | 117 quãng, trôi giữa 0,0 px, lớn nhất 8,4 | 44 quãng, trôi giữa 0,0, lớn nhất 8,3 |
  |    Chạy ngang >= 2 ô                                         | 43 quãng                    | 12 quãng                   |
  | 3. Bom mình bấm lúc thân trên đường / mọi quả                | 51 / 900 = 6 %              | 27 / 501 = 5 %             |
  |    quả CUỐI của vòng nối                                     | 5 / 106 = 5 %               | 3 / 58 = 5 %               |
  | 4. Đinh / Phi tiêu / Bóng điều khiển bấm lúc thân trên đường | 9/18 · 0/5 · 3/19           | 3/9 · 0/1 · 1/9            |
  | 5. Quả cuối hiện lúc gốc còn <= 0,35 s / <= 0,25 s / giữa    | 46/103 · 3/103 · 0,368 s    | 30/58 · 2/58 · 0,336 s     |
  | 6. Tia sượt thân không dính: lúc trên đường / lúc giữa ô     | 27 / 270 đợt                | 11 / 145 đợt               |
  | 7. Dính / hết đường (bot tự khai)                            | 0 / 2                       | 0 / 3                      |
  | 8. Giây sân còn <= 14 thùng (từng trận)                      | 52, 33, 41, 41, 31, 34      | 37, 42, 41                 |
  "Đi theo đường" = thân ở trên đường VÀ đang đi dọc theo nó hoặc đứng yên; chạy cắt ngang qua đường không tính (đi kiểu nào cũng mất ~25 % thời gian ở đó).
  "Có đường" = ô bên (khi đi dọc) / ô dưới (khi đi ngang) / một trong ba (khi đứng yên) đi được. Bảng chung + từng món của lô 19: Bot_auto/NOI_TIEP.md mục 3.
  Đọc số nền: hiện bot gần như KHÔNG BAO GIỜ đi dọc trên đường cột (0,6 %); 11 % lúc đi ngang là tình cờ. Khi chạy ngang, độ lệch dọc tự giữ (trôi giữa 0 px).

ĐO TỪNG DÒNG (thước cham/do_buoc2.py, Claude chính giữ; code mới chỉ cần đi đúng, không cần tự chấm)
  | Điều người dùng chốt                              | Con số                                                   | Nền (lô 19)      |
  | Đi đường nâng cao gần như cả trận                 | dòng 1 (cả 5 dòng con), dòng 2                           | 5,9 %; 0 quãng dọc |
  | Vừa an toàn                                       | dòng 7 (dính, hết đường), dòng 6                         | 0 / 3; 11 / 145  |
  | Dễ dame và nối bom                                | dòng 3, 4, 5 (gói này chỉ cần KHÔNG xấu đi)              | 5 %; 52 %        |
  | Đầu game tập trung farm                           | dòng 8, và dòng 1 pha farm                               | 37–42 s; 3,9 %   |
  | Chỗ hẹp đứng giữa bình thường                     | sự kiện não ghi lý do không đi đường (xem việc 1g)       | chưa có          |
Số phải đạt: KHÔNG có ngưỡng tuyệt đối. Hướng: dòng 1 và 2 tăng RÕ (người dùng muốn "gần như cả trận"); dính không tăng (0); hết đường không tăng; dòng 5 và 8 không xấu đi;
  nhịp tính của não (mẫu → phím, hiện ~4 / 8–10 ms) không tăng rõ. Claude chính chấm bằng lô 3 trận bản mới so với số nền trên.
  Người dùng 21/12 ~22:50: đánh máy có thể không thấy lợi nhiều (máy nối kém), đánh người mới khác; pro đều đi kiểu này. → Gói được GIỮ khi bot đi trên đường nhiều lên rõ và KHÔNG hại
  (dính, hết đường, farm, nối sát); không đòi né / tấn công tốt lên rõ với 4 máy.

VIỆC 0 (làm TRƯỚC, nhỏ; xong thì DỪNG và báo riêng để Claude chính commit, rồi mới được giao việc 1)
  Sửa lỗi "bot tự thả chen làm mất lối của mình": trận 192205 giây 153,16–153,41 (Codex soi vòng 3 mục 4; nao_pro.py quanh dòng 789, 819–823, 869–880, 1185–1198).
  Đang nối gốc ô 104 lại thả thêm quả ở 102 sát 101; cửa còn lối 117 → 116 → 115 nhưng bot vẫn đuổi 104 rồi đảo hướng ở 103; lối gấp qua 118 hết lúc 153,37; phải bật khiên cứu.
  Yêu cầu: sau một đòn chen (thả quả ngoài kế hoạch vòng đang chạy) phải xét lại vòng và GIỮ lối ra, kể cả khi _rut_chac không thấy máy gần. Không thả quả chen nếu thả xong mình không còn lối.
  Kiểm: thêm ca bàn tay dựng lại đúng cảnh 153,16 (SAI trên bản gốc, ĐÚNG trên bản sửa); kiem_pro --ban-tay đạt hết; phát lại 192205 quanh giây 150–156 không còn báo hết đường vì quả chen.
  Không nới cửa nối, không đổi gì khác.

VIỆC 1 · ĐƯỜNG NÂNG CAO (sau khi việc 0 đã được nhận)
  1a. CHỌN LÀN KHI ĐI. Mọi lúc não cho nhân vật đi (farm, nhặt, tới chỗ rình, áp sát, rút) và đứng chờ: đi DỌC thì giữ |dx| mục tiêu ~17–18 px về một phía; đi NGANG thì giữ dy mục tiêu
      trong dải đường hàng; đứng chờ thì chọn điểm trên đường (ưu tiên góc khi cả hai chiều đều có đường). Vào làn bằng cách lệch dần trong lúc đang đi, KHÔNG dừng lại để căn.
      Vẫn theo CHOT mục 5: luôn giữ >= 1 phím hướng.
  1b. CHỌN PHÍA BẰNG LỊCH NỔ. Não đã biết ô nào sẽ có tia lúc nào: phía và điểm lệch phải qua thước nua_o cho mọi đợt nổ sẽ tới trong lúc mình còn ở đó (tổng chồng < 316 trừ biên an toàn).
      Hai cột / hai hàng kề sẽ cùng có tia thì đổi sang đường phía bên kia, hoặc về giữa ô, hoặc rời, cái nào an toàn nhất. Đường nâng cao là tư thế MẶC ĐỊNH, không phải lý do để bỏ qua cửa an toàn.
  1c. CHỖ HẸP VÀ CHỖ LÀN BỊ CHẶN. Ô bên (đường cột) / ô dưới (đường hàng) không đi được thì đi giữa ô như hiện nay. Phải nhìn TRƯỚC dọc đường: tới chỗ một làn bị chặn game tự kéo về tâm làn
      còn trống (25–78 ms) hoặc làm trượt xuống hàng dưới (đo 82 / 83 khi ép phím ngang lúc lệch xuống, ô bên chặn, ô chéo trống). Trước chỗ đó phải chủ động về giữa làn đúng; làn còn trống mà
      có tia thì cấm đi kiểu này qua đoạn đó. Dùng mon/di_dung.py để đoán, không viết bộ đoán thứ hai.
  1d. PHA FARM. Còn thùng thì farm là chính (CHOT mục 6: farm chậm là lỗi nặng nhất). Đi được đường nâng cao thì đi, nhưng không đi vòng, không chờ căn làn làm chậm việc đặt bóng / nhặt đồ.
      Nhặt đồ phải vẫn nhặt được (kiểm: thân lệch 17 px có còn chạm món ở ô mình không; không chắc thì về giữa khi tới ô có món).
  1e. DẢI HẸP CỦA ĐƯỜNG HÀNG (người dùng: "kiếm cách xử lý"). Hướng Claude chính đề xuất, agent được chọn cách tốt hơn nếu có số chứng minh:
      - Không cố giữ vùng 4,6 px khi không cần. Theo lịch nổ: chỉ hàng mình sắp có tia → nhắm dy ~10–13 (dải rộng 9,8 px); hàng dưới sắp có tia → về dy <= 6 (giữa hàng) hoặc lên hẳn;
        cả hai hàng sẽ nổ lần lượt → mới nhắm dy ~8,5 và kiểm bằng thước từng nhịp, sai quá biên thì sửa bằng nhịp bấm một khung hoặc rời.
      - Khi chạy ngang độ lệch dọc tự giữ (số nền: trôi giữa 0 px, 161 quãng), nên khó là lúc VÀO đúng dy: đo từ bản ghi sai số dy sau khi nhả phím dọc ở từng tốc (6–10) trước khi chọn biên.
      - Tốc vừa đổi (Sâm hết, Keo, Superman bật) trong 0,3 s đầu: không dùng dải hẹp.
  1f. BOM VÀ MÓN. Gói này KHÔNG đổi logic nối bom, thả lệch, kíp, ném (giữ nguyên công tắc tha_lech, kip_lech, nem_lech, dung_lech_san như bản gốc; nếu dung_lech_san trùng việc thì nêu rõ
      dùng lại hay thay). Nhưng mọi lần bấm Space / Đinh / Bóng điều khiển khi đang ở trên đường phải rơi ĐÚNG ô não định (luật (x, y + 4); đi ngang lệch về trước 15–18 px đã từng đổi cột 3/11
      lần) và mọi cửa an toàn cũ vẫn phải duyệt với vị trí px thật. Chỗ nào code cũ ngầm coi mình đứng giữa ô thì sửa cho đúng với px thật.
  1g. GHI ĐỂ CHẤM (thưa, không ghi mỗi nhịp): vào đường (loại cột / hàng / góc, phía, ô, lý do chọn phía); rời đường (lý do: het_lan | hai_tia | lich_no | cho_hep | lay_mon | dat_bom | toc_doi | ...);
      mỗi lần muốn mà không đi được ghi lý do, mỗi lý do mỗi ô tối đa 1 lần / 0,5 s. Tên sự kiện bắt đầu bằng pro_duong_.
  Công tắc: thong_so_pro.json khối "nua_o", khoá mới "duong_nang_cao" (mặc định BẬT) + các số mục tiêu / biên. TẮT thì hành vi y hệt bản sau việc 0 (bàn tay phải có ca chứng minh).

Được sửa: Bot_auto/nao_pro/nao_pro.py, nao_pro/cua_pro.py, nao_pro/nua_o.py (chỉ THÊM hàm, không đổi nghĩa hàm đang có), nao_pro/mon_danh.py và nao_pro/vong_noi.py (chỉ chỗ ngầm coi mình
  đứng giữa ô, nêu rõ từng chỗ), nao_pro/kiem_pro.py (chỉ THÊM ca). Được thêm file mới trong nao_pro/ nếu cần (ví dụ nao_pro/duong_nc.py).
Được đổi thông số: Bot_auto/nao_pro/thong_so_pro.json khối "nua_o" (thêm khoá). Đổi khoá cũ thì dừng và báo. Ngoài danh sách = KHÔNG đụng; buộc phải đụng (nhất là nao/ và mon/) thì DỪNG và báo.
CẤM sửa (thước chấm, Claude chính giữ): Bot_auto/cham/ (cả do_buoc2.py, quy_tac.json, kiem_nhanh.sh), nao_pro/dat_lo.py, nao_pro/dem_*.py, nao_pro/mo_tran.py, nao_pro/do/, nao_pro/an_toan.py,
  truoc_tran.py, danh_lo.py, phong_lo.py, phong_khoa.py, dieu_phong.py, choi_lo.py, bang_theo_doi.py, kiem_ha_tang.py, nao_pro/vong_pro.py, bộ kiểm có sẵn (kiem_canh, dien_tap*),
  san_boss/, nao_boss_moi/, nao/, mon/, do_dac/, CLAUDE.md, CHOT.md, TIEN_DO.md, NOI_TIEP.md.
KHÔNG làm trong gói này: Bóng điều khiển kiểu "đặt → sang ô kề → nổ", nối sát hơn bằng đường nâng cao, Phi tiêu đứng lệch, kéo 2–3 quả rồi kích (đó là gói GỘP bước 2 + 3 làm ngay sau gói này);
  mọi thứ của bước 4–7; đổi cách farm / chọn mục tiêu; thêm luật cấm lẻ từng ca.

Agent TỰ KIỂM được: kiem_pro --ban-tay đạt hết (đang 181/181) + ca mới của mình; phát lại vài trận nền bằng vong_pro.py --xem không văng; ca nhỏ dựng tay cho từng nhánh 1a–1e
  (trong đó: hai cột kề cùng nổ → không ở trên đường giữa hai cột đó; làn bị chặn phía trước → về giữa kịp; tắt công tắc → như cũ).
Agent KHÔNG tự chấm: cham/kiem_nhanh.sh (Claude chính chạy), trận thật (danh_lo + bang_diem + do_buoc2), Codex soi. Phép kiểm mới tự viết: ghi "chưa thẩm định".
Kiểm dài: KHÔNG tự chạy; KHÔNG ngồi chờ bằng sleep / vòng lặp. Việc nặng (phát lại, bộ kiểm) chạy qua do_dac/nang.sh.
Ngân sách: việc 0 ~30 phút; việc 1 ~90 phút, tối đa 2 giờ. Hết giờ: DỪNG, bàn giao chỗ dở theo thứ tự 1a → 1g, không cố chạy tiếp.
Cách sửa file: dùng công cụ sửa file (Edit / Write). KHÔNG sửa code bằng heredoc `python -` hay `cat >`.
Thư mục tạm: /private/tmp/claude-501/s/457364351353/scratchpad/<tên agent>/ (tự tạo). Chạy script tạm bằng `python -I`, có `if __name__ == "__main__":`, không đặt tên trùng module dự án.
Python: ~/SacNuocAutoClick/.venv/bin/python (không có Pillow). Lệnh nhiều bước viết script bash (zsh không tách chữ).
Không chạy / mở game, không gửi phím / chuột, không commit git, không tạo .bak, không in mật khẩu, không gọi Codex, không mở agent con.

Báo lại (ngắn): diff theo file : hàm; mọi thay đổi NGOÀI đề (kể cả thông số); số tự kiểm được (số thật, chạy lệnh gì); cách đã chọn cho 1e và số chứng minh; điều còn lo; việc còn dở.
```

## Ghi chú cho Claude chính
- Sau khi agent nộp: `git diff --stat HEAD -- cham nao mon do_dac nao_pro/dat_lo.py nao_pro/mo_tran.py nao_pro/do nao_pro/vong_pro.py nao_pro/dien_tap.py` phải rỗng.
- Rồi: `cham/kiem_nhanh.sh` (lọc) → Codex soi diff so với đề (gọi skill `codex-soi` trước) → `truoc_tran.py` → `danh_lo.py` 3 trận chỉ bản mới → `bang_diem.py` + `do_buoc2.py --cu 191851 192205 192520 --moi …`.
- Báo người dùng 2 bảng: chung + từng món (trước / sau), và bảng từng dòng ở trên.
- Sau gói này: gộp bước 2 + 3 (Bóng điều khiển đặt → sang ô kề → nổ; nối sát từ đường; Phi tiêu; kéo 2–3 quả rồi kích).
