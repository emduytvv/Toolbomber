# Dùng món: PHẦN CHUNG của 2 não (người dùng 19/12/2026 ~11:10)

"Dùng item thì đồng bộ 2 bản, vì đều là kinh nghiệm dùng item. Chỉ khác tư duy: đánh boss là đánh nhanh, chuyên nghiệp là cẩn thận."

| | Phần CHUNG (`mon/`) | Phần RIÊNG của từng não |
|---|---|---|
| Nội dung | Số đo món, điều kiện đặt được, các bước thao tác, nhận biết ăn / xịt, tính địch có kịp thoát không | Khi nào đáng xả, liều tới đâu, chừa lại mấy cái |
| Boss | như nhau | Đánh NHANH: ngưỡng thấp, xả thoải mái, chỉ chừa đồ cứu mạng |
| Chuyên nghiệp | như nhau | CẨN THẬN: ngưỡng cao, đợi thời điểm, đổi kiểu cho khó đoán |

**Đối thủ khác nhau thì là THAM SỐ, không phải code riêng:** giờ phản ứng (boss ~0,18 s, máy Cực khó ~0,23 s, người: đo sau), tốc, khiên, số lần nhốt để chết. Không chép tỉ lệ trúng
từ loại đối thủ này sang loại khác.

**Món trong phần chung:** Đinh (khiên → Đinh → bóng), Bóng điều khiển kiểu nhanh, Phi tiêu bắn bom mình, Keo, Bẫy chuột, Lò xo, các loại khiên, Vỏ chuối, Bóng tàng hình; đường bấm (phím 1–8, bảng V).

**Quy tắc:** sửa cách dùng 1 món = sửa 1 chỗ, cả 2 não cùng hưởng và cùng phải qua bộ kiểm. Số đo món ghi ở `do_dac/SO_DO.md` mục H, I.

**Số lúc bắt đầu gộp (mẫu ít, đối thủ khác nhau):** Đinh: BLUEE 12 / 23 nhốt boss, HLM36 phí 4 / 6. Bóng điều khiển: hai số cũ (2 / 20 và 5 / 6) dùng 2 thước khác nhau, KHÔNG so được; cùng thước "địch bị nhốt": HLM36 3 / 12, BLUEE 8 / 93 (75 bản ghi trước lô 6).

## Mở rộng: cái nào đồng bộ được thì đồng bộ hết (người dùng 19/12/2026 ~11:20)
| Phần | Giờ đang ở | Đích |
|---|---|---|
| Né, đi, farm, nhặt, đọc bộ nhớ | `nao/` | Đã chung |
| Dùng món | `nao_boss/don.py`, `nao_pro/mon_danh.py` | `mon/` |
| Nối bom sát giờ nổ, tính địch kịp thoát không | `nao_boss_moi/tinh_don.py`, `nao_pro/dich_pro.py` | chung 1 chỗ |
| Chống bị bịt lối / ép góc, kiểm ô thoát sau khi thả | mỗi não 1 kiểu | chung 1 chỗ |
| Mổ trận, đếm đòn trúng, món xịt | `mo_bom.py`, `mo_don.py`, `mo_tran.py` | cùng 1 thước đo |
| Tư duy: khi nào xả, liều, giữ đồ, chọn đòn, khó đoán; riêng boss: chiêu, số lần nhốt, thú, nhặt vàng | từng não | GIỮ RIÊNG |

Thứ tự: món → nối bom + giờ thoát → chống bịt lối → thước đo. Nối từng phần, mỗi lần nối phải qua bộ kiểm của CẢ 2 não và không làm tăng số lần dính.
