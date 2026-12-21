# Đề bài bước 2, gói C · Phi tiêu và Bóng điều khiển từ tư thế LỆCH, không phải rẽ · viết 21/12/2026 ~08:50

Thuộc [ke_hoach_pro_v2.md](ke_hoach_pro_v2.md) bước 2. Người làm: 1 agent Fable 5.2 high. Người soi: Codex. Làm SAU gói B (thước nửa ô `nao_pro/nua_o.py` đã có). Bản gốc = commit "bên mới" của lô 11 (Claude chính ghi trong lời giao việc).

```
Mục tiêu: não HLM36 ném Phi tiêu và kích Bóng điều khiển từ tư thế ĐỨNG LỆCH: quả nổ mà mình không dính, KHÔNG phải rẽ sang ô khác rồi mới bấm; và hết hụt vì bấm sai nhịp.
  Lời người dùng (thảo luận slide 20/12): "xa gần không quan trọng, KHÔNG phải rẽ khi tiêu: đứng nửa ô rồi tiêu là nổ mà mình không dính". 21/12: "đứng 1 phần ở hàng, cột đó, vẫn đặt bom được
  ở hàng, cột đó, nhưng không dính dame".
Bản gốc: commit Claude chính nêu trong lời giao việc (= bản gói B sau sửa). Cây làm việc sạch phần não ở commit đó.
Đọc trước: Bot_auto/CHOT.md mục 4 (ba dòng đầu) + mục nói về Đinh / Phi tiêu / Bóng điều khiển; Bot_auto/tai_lieu/thiet_ke/pro_nen_tang.md mục A5, A6; Bot_auto/do_dac/SO_DO.md mục I và L;
  Bot_auto/tai_lieu/phan_tich/20261221_so_nua_o_tu_ban_ghi.md mục C, E; Bot_auto/tai_lieu/phan_tich/20261221_pro_lo10.md (mục Phi tiêu: 12 quả đáng ném, cửa bác 10, ném 2; cú #128, #145);
  Bot_auto/tai_lieu/phan_tich/20261221_buoc2_goi_b_soi.md và 20261221_buoc2_goi_b_sua1.md (thước nửa ô đang ở trạng thái nào, chỗ nào còn lo); Bot_auto/tai_lieu/ban_giao/hlm36.md mục 10–14.

SỐ DÙNG (đã ghi SO_DO mục L; để trong JSON)
  - Luật một phần ba: dính khi TỔNG diện tích thân trên mọi ô có tia ≥ 316 px² (thân 32 × 15, y + 4 tới y + 19, vị trí HÌNH của mình). Tia đơn: an toàn khi lệch xuống > 6,1 px
    (tia ngang ở hàng mình) hoặc lệch ngang > 14,9 px (tia dọc ở cột mình); nhắm xuống 10–13 px hoặc ngang 19–20 px về phía sạch. Dùng thước có sẵn trong nao_pro/nua_o.py, KHÔNG viết thước thứ hai.
  - Phi tiêu (102 lần): trúng 92, hụt 9. **Rẽ dưới 10 ms sau khi bấm: trúng 12/21; rẽ sau 10–50 ms: 42/42; từ 50 ms: 38/39.** Lệch so với làn lúc ném < 4 px trúng 58/60; 4–<8 px 28/33;
    8–<10 px 6/9; CHƯA có mẫu ≥ 10 px. Trễ bấm → nổ p50 240, p90 354 ms (0,16 s + ~0,04 s mỗi ô). Ô của bom mình = ô chứa (x, y + 4) của hình: nhiều khả năng hàng của tiêu cũng tính
    như vậy (ranh hàng ở lệch xuống +16 px) nhưng CHƯA đo: coi là giả thuyết, ghi sự kiện để lô kiểm.
  - Bóng điều khiển (148 lần): đặt → hiện p50 72, p90 89 ms; Space kích → nổ p50 150, p90 182 ms, nhanh nhất 105 ms. **Kích sớm hơn 120 ms sau khi ĐẶT: 13/38 lần phải bấm lại; từ 120 ms: 0/110.**
    Bóng điều khiển còn trên sân thì Space là KÍCH chứ không đặt bom.
  - Lô 10 (bản nền): 12 quả đáng ném, cửa ném bác 10, ném 2; cú #128 hụt vì não đảo hướng 4,7 ms sau phím tiêu; `mon.giu_mat` hiện 0,05 nhưng chỉ giữ "nếu đi tiếp an toàn".

VIỆC PHẢI LÀM (thứ tự ưu tiên; hết giờ dừng ở đâu bàn giao ở đó)
  1. PHI TIÊU KHÔNG RẼ. Thêm cho cửa ném một lối sống mới bên cạnh lối "ném rồi rẽ ra ô trú" đang có: "đứng LỆCH tại chỗ". Trước khi bấm, tính tập ô sẽ nổ nếu quả đích nổ ngay
     (cả nổ lây); nếu có điểm lệch trong ô đang đứng (ném ngang: lệch xuống / lên; ném dọc: lệch ngang về phía cột sạch) mà theo thước tổng chồng dưới ngưỡng an toàn suốt từ lúc nổ sớm nhất
     tới khi tia tắt, và hàng / cột bên phía mình dựa vào không có tia nào khác trong quãng đó, thì: tới điểm lệch TRƯỚC, quay mặt về quả đích, ném, ĐỨNG YÊN. Không có điểm lệch hợp lệ thì
     dùng lối cũ (ném rồi rẽ); cả hai đều không được thì không ném như hiện nay. Mọi cửa an toàn cũ vẫn phải duyệt (du_nem, khoá, khiên, máy thả bom chặn).
  2. GIỮ HƯỚNG SAU NÉM. Sau phím tiêu, không đổi phím hướng trong ≥ 50 ms (số trong JSON), ở cả hai lối. Nếu tính ra giữ 50 ms là không còn đường sống thì KHÔNG ném (đừng ném rồi đảo ngay
     như cú #128). Lối đứng lệch thì vốn đứng yên nên luôn giữ được.
  3. BÓNG ĐIỀU KHIỂN: (a) không gửi Space kích sớm hơn 120 ms sau lúc gửi phím đặt (số trong JSON); (b) khi địa hình cho phép (như điều kiện thả lệch của gói B), đặt bóng từ góc dưới /
     mép ô rồi kích ngay khi đủ 120 ms mà thân đã ở chỗ không dính theo thước, thay vì chạy cả ô rồi mới kích. Không đủ điều kiện thì giữ cách cũ. Nhịp nối phải biết lúc bóng còn trên sân thì
     Space là kích.
  4. GHI để chấm: mỗi cú ném ghi lối đã chọn (lệch / rẽ), px lệch lúc bấm, mặt quay, khoảng cách tới quả đích, giờ phím hướng kế tiếp; nhịp sau ghi quả đích nổ lúc nào (trúng / hụt),
     mình có dính trong 1 s không. Mỗi lần kích Bóng điều khiển ghi: đặt → kích bao nhiêu ms, có phải bấm lại không, px lúc nổ, dính không.
  5. (Chỉ khi còn giờ, công tắc mặc định TẮT) ĐỨNG LỆCH SẴN KHI RÌNH / CHỜ (A2): lúc đứng chờ gần bom, chọn điểm trong ô mà mọi đợt nổ có thể tới trong 1 s đều không đạt ngưỡng.
  Công tắc trong thong_so_pro.json: ném lệch (mặc định BẬT), Bóng điều khiển lệch (BẬT), đứng lệch sẵn (TẮT).

Được sửa: Bot_auto/nao_pro/mon_danh.py, nao_pro/cua_pro.py, nao_pro/nao_pro.py, nao_pro/nua_o.py (chỉ THÊM hàm, không đổi nghĩa hàm đang có), nao_pro/kiem_pro.py (chỉ THÊM ca).
Được đổi thông số: Bot_auto/nao_pro/thong_so_pro.json khối "nua_o" (thêm khoá) và các khoá ném / Bóng điều khiển trong khối "mon" (thêm khoá; đổi khoá cũ thì nêu rõ, riêng `du_nem` GIỮ 0,0).
  Ngoài danh sách = KHÔNG đụng; buộc phải đụng thì dừng và báo.
CẤM sửa: Bot_auto/cham/, nao_pro/dat_lo.py, nao_pro/dem_*.py, nao_pro/mo_tran.py, nao_pro/do/, nao_pro/an_toan.py, truoc_tran.py, danh_lo.py, phong_lo.py, phong_khoa.py, dieu_phong.py,
  choi_lo.py, kiem_ha_tang.py, nao_pro/vong_pro.py, nao_pro/vong_noi.py, tin_pro.py, dich_pro.py, bộ kiểm có sẵn (kiem_canh, dien_tap*), san_boss/, nao_boss_moi/, nao/, mon/, do_dac/,
  CLAUDE.md, CHOT.md, TIEN_DO.md, NOI_TIEP.md.
KHÔNG làm: đổi cách thả lệch / gỡ kẹt của gói B; Đinh (giữ Đinh lướt như đang có); phép tính "có trúng ĐỊCH không", dự đoán hướng địch, kéo 2–3 quả rồi kích (bước 3); mọi thứ của bước 3–7.

Số phải đạt: KHÔNG có ngưỡng tuyệt đối. Bản sau sửa so với bản gốc trên CÙNG thước, đánh xen kẽ cùng buổi (cham/bang_diem.py chấm, Claude chính đọc).
  Claude chính sẽ nhìn ở lô: dính KHÔNG tăng; "món nổ mà mình dính" = 0; số cú ném tăng và tỉ lệ trúng không giảm; không còn cú đổi hướng dưới 50 ms sau ném; Bóng điều khiển phải bấm lại ≈ 0;
  hết đường không tăng.
  Agent TỰ KIỂM được (báo số thật, kèm lệnh đã chạy):
   1. Bàn tay `do_dac/nang.sh ~/SacNuocAutoClick/.venv/bin/python nao_pro/kiem_pro.py --ban-tay` đạt hết ca cũ + ca mới (ca mới phải SAI trên bản gốc): ít nhất "ném ngang từ điểm lệch xuống,
      quả nổ, không dính, không rẽ", "ném dọc từ điểm lệch ngang", "hàng dưới có tia thì không dùng lối lệch", "giữ 50 ms không còn đường sống thì không ném", "kích Bóng điều khiển chờ đủ 120 ms",
      "tắt công tắc thì như bản gốc".
   2. Cửa ném trên mẫu thật: phát lại 12 quả đáng ném của lô 10 (báo cáo lô 10 mục Phi tiêu, kể cả #128 và #145) và 26 cú ném thật lô 8 + 9 (danh sách lô: do_dac/ban_ghi/lo_lo8.json,
      lo_lo9.json): bản gốc duyệt mấy → bản mới duyệt mấy, tách theo lối (lệch / rẽ); với mỗi cú lối lệch in tổng chồng lớn nhất theo thước. Ca 161448 giây 77,45 (tự ném rồi bí) vẫn phải bị CHẶN.
   3. Giữ hướng: phát lại cú #128 (trận 20261221_021408 giây 54,85): bản mới hoặc không ném, hoặc ném mà phím hướng kế tiếp ≥ 50 ms sau.
   4. `nao_pro/vong_pro.py --xem` 6 trận lô 10 không văng; thời gian tính p99 mỗi nhịp không tăng quá 10 %.
  Agent KHÔNG tự chấm: bàn cảnh / diễn tập / trễ (cham/kiem_nhanh.sh, Claude chính chạy), trận thật, Codex soi. Phép kiểm tự viết: ghi "chưa thẩm định".

Kiểm dài: KHÔNG tự chạy 40 / 160 lượt, không ngồi chờ bằng sleep / vòng lặp. Lệnh nặng (phát lại, bàn cảnh) qua do_dac/nang.sh; máy đang rảnh nên được chạy tối đa 3 lệnh nặng cùng lúc.
  nang.sh đứng chờ quá 2 phút = đang có TRẬN THẬT (lô 11 đang đánh trong ~25 phút đầu của bạn): làm việc đọc / viết code trước, phát lại sau; không tự bỏ qua, không chạy lệnh nặng ngoài nang.sh.
Bản ghi: Bot_auto/do_dac/ban_ghi/<tên>_pro.jsonl.gz (chỉ của HLM36). Python: ~/SacNuocAutoClick/.venv/bin/python.

Ngân sách: ~90 phút, tối đa 2 giờ. Hết giờ: DỪNG, bàn giao theo thứ tự ưu tiên 1 → 2 → 3 → 4 (→ 5). Việc làm dở thì để TẮT bằng công tắc và nói rõ.
Cách sửa file: dùng công cụ sửa file (Edit / Write). KHÔNG sửa code bằng heredoc `python -`, `cat >`, `sed -i`.
Thư mục tạm: /private/tmp/claude-501/s/756992140192/scratchpad/buoc2_goi_c/ (tự tạo, riêng của bạn). Chạy script tạm bằng `python -I`,
  script tạm có `if __name__ == "__main__":`, không đặt tên trùng module dự án.
An toàn: KHÔNG chạy / mở game, không gửi phím / chuột, không đọc bộ nhớ game đang chạy (không chạy vong_pro.py --choi, danh_lo.py, phong_lo.py, truoc_tran.py, choi_lo.py,
  do_dac/do_dinh_luot.py với PID), không mở socket /tmp/sacnuoc_*, không commit git, không tạo .bak, không in mật khẩu, không đụng các nick cày vàng và san_boss/.
  Thư mục do_dac/ban_ghi/ban_lo/ là bản xuất cho lô đang đánh: KHÔNG đọc nhầm code ở đó, không sửa.

Báo lại (ngắn, tiếng Việt có dấu): diff theo file : hàm; mọi thay đổi NGOÀI đề (kể cả thông số); bảng 4 phép tự kiểm với số thật trước → sau và lệnh đã chạy;
  điều còn lo (nhất là: ném từ điểm lệch ≥ 10 px có trúng không khi chưa có mẫu; lối lệch có làm tăng dính không); việc còn dở.
```

## Sau khi agent nộp (Claude chính)
1. `git diff --stat <gốc> -- Bot_auto/cham Bot_auto/nao_pro/dat_lo.py Bot_auto/nao_pro/mo_tran.py Bot_auto/nao_pro/do Bot_auto/nao_pro/vong_pro.py Bot_auto/nao_pro/vong_noi.py Bot_auto/nao Bot_auto/mon Bot_auto/do_dac` phải RỖNG.
2. `cham/kiem_nhanh.sh <thư mục> 8` → commit → `truoc_tran.py` → **lô 12**: `danh_lo.py --cu <bản gói B> --moi <commit gói C> --ten lo12` (Codex soi song song lúc lô đánh) → `bang_diem.py --lo`.
3. Báo người dùng số trước / sau của cả bước 2 → xin phép sang bước 3.
