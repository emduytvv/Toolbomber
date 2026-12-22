f='nua_o_goi2_ban_giao.md'; s=open(f).read()
a,b=s.split('## 6. Còn lo, việc dở\n(điền ở cuối)',1)
S='''## 6. Còn lo, việc dở
- **Tách "địch đi thật" với "hẹn ảo"** (trận giả lô 24, code gốc, 127 lần bỏ vì `khong_muc_tieu`): lúc bỏ, điểm của CHÍNH vòng đó còn ≥ 0,08 ở 38 lần, 0,03–0,08 ở 55, < 0,03 ở 34. Chấm lại đúng giờ bấm (107 lần còn đo được): 59 lần lại ≥ 0,08, 37 lần < 0,03.
  Tức khoảng 1/3 là địch đi thật, hơn nửa là bỏ oan. `hen_chac` nhắm vào phần bỏ oan; bật một mình thì lợi còn trong nhiễu.
- Lỡ giờ tăng (ba mốc: 87 → 113): hẹn được giữ lâu hơn nên hết giờ thay vì "hết mục tiêu".
- Gốc múa nổ ít đi (637 → 597, z −2,7). Trúng máy không giảm, nhưng cần nhìn ở lô thật.
- Quả 1 của dãy bấm khi gốc còn < 0,50 s hầu như không xong quả 2 (bản v4: 1 / 6) và gây bí 152905 g97,91 ở v4. Nên thêm chốt; CHƯA làm.
- `du_ra` / `ra_chac` cần nghĩ lại: nó chặn quả đáng thả nhiều hơn chặn ca bí. Hai ca trong đề (153220 g59,21, 152551 g151,24) nó không cứu.
- Trận giả luôn trễ hiện 80 ms và bản ghi mang khứ hồi 36 ms. Mức 11 ms của máy mới CHƯA chạy trong trận giả, chỉ có ca bàn tay kiểm công thức.
- Trận giả không có trượt và trễ phím thật: thế góc lệch 15,5 px dựa nhiều vào thước ô bom. Lô đầu nên soi `pro_o_ngo` (bom rơi sai ô).
- Chưa Codex soi. Nên soi trước khi đánh: `diem_tru`, `_chon_tru`, và chỗ `_rut_chac` bị bỏ qua khi cửa vừa duyệt quả kế.

**Bàn tay.** Tắt hết: 344 đạt, 0 sai (có 10 ca mới; ở code gốc nhóm ca mới sai ngay từ ca đầu vì chưa có `SanDiem`). Ba công tắc BẬT: BT_BAT
**Tắt hết = y hệt nền**: mã băm chuỗi phím 2 trận (152551, 060434) + 6 cảnh kín mỗi trận trùng bot-auto. BAM_CUOI'''
open(f,'w').write(a+S+b)
