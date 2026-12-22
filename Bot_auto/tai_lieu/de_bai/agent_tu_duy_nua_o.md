# Đề bài: TƯ DUY LẠI phần nửa ô (22/12/2026 ~20:45) — CHỈ phân tích + đề xuất, KHÔNG code

## Người dùng muốn gì
Lời gốc: "tôi muốn chỉnh tư duy thuật toán các đoạn này chứ không phải bắt ép phải tăng % đi nửa ô. Đi nửa ô quá lợi: vừa tiện dame bằng các item, vừa né cũng dễ, địch phải dame kéo dài chiếm 2 ô, mình đứng giữa mới dame được."
Tức nửa ô là THẾ ĐỨNG GỐC mà các quyết định khác xây lên. Đừng đề xuất kiểu "vặn số X để % tăng". Nhưng % VẪN LÀ ĐÍCH (người dùng ~20:50: "có đích vì nếu % quá thấp là có vấn đề về cách move"; đích đã chốt > 75 % pha đánh, lúc đi nửa ô được): mỗi luật đề xuất ước nó đưa % lên khoảng bao nhiêu, và cộng lại có tới đích không; không tới thì nói còn gì chặn. Đề xuất cách não nên NGHĨ, rồi mới tới chỗ code phải đổi. Đơn giản hơn là tốt hơn: thay được nhiều luật vá bằng một luật rõ thì nói.

## Đọc trước
- `CLAUDE.md`; `Bot_auto/CHOT.md` mục 4 (mọi dòng nửa ô), 5, 8, 11. Điều đã chốt thì không hỏi lại; thấy điều chốt chọi nhau thì nêu.
- `Bot_auto/tai_lieu/thiet_ke/pro_nen_tang.md` mục A (luật một phần ba), `do_dac/SO_DO.md` mục L, `nao_pro/nua_o.py` (thước dính).
- `tai_lieu/phan_tich/20261222_noi_luat_thoi_gian_bo.md`, nhất là mục BỔ SUNG cuối (hai gốc đang chặn); `20261222_noi_tut_chan_doan.md` (cả mục 7); `tai_lieu/ban_giao/buoc2_noi_luat_nua_o_ban_giao.md` mục VÒNG 3 (cái đã thử, cái đã làm dính).
- Code: `nao_pro/nao_pro.py` (`_huong0`, `_huong_diem`, `_tra_vong`, `_diem_chot_huong`), `nao_pro/duong_nc.py`, `nao_pro/vong_noi.py`, `nao_pro/mon_danh.py`, `nao_pro/cua_pro.py`.

## Số nền (não 201a5d6 / lô 24, 3 trận)
Đi nửa ô 28,6 %; gốc nối 15,1 % (7 lô trước 21–31 %); vòng 2 quả xong 10; quả cuối ≤ 0,35 s 35 %; dính 0, hết đường 3; Đinh 9·8·0·1, Bóng điều khiển 9·3·2·4, Phi tiêu 0 (dùng · trúng · khiên · hụt). Bấm lúc thân trên đường nửa ô: Đinh 3/9, Bóng 1/9, quả cuối vòng nối 2/49.
Trận: 152551 152905 153220 (`do_dac/ban_ghi/20261222_*_pro.jsonl.gz`), lô 21: 085249 085603 085916.

## Luật làm việc
- KHÔNG sửa file nào của dự án trừ file kết quả của mình. Không mở game, không gửi phím / chuột, không chạy trận, không commit, không chạy codex, không sinh agent con.
- Được đọc bản ghi và chạy script đo của mình ở thư mục tạm riêng `/private/tmp/claude-501/s/072625228524/scratchpad/<ten viec>/` (đừng đặt tên trùng module dự án: vong.py, phim.py, ghi.py...). Python: `~/SacNuocAutoClick/.venv/bin/python`. Mỗi script ~1 phút, tối đa 4 luồng (2 agent chạy cùng lúc).
- Mẫu phát lại có sẵn: `cham/do_chan_nua_o.py`, `cham/do_buoc2.py`, `cham/bang_diem.py` (chỉ gọi, không sửa).
- Mỗi khẳng định ghi rõ [ĐO] (kèm số, cỡ mẫu), [CODE] (file:dòng) hay [SUY]. Phát lại giữ quỹ đạo cũ nên chỉ cho chiều hướng: nói rõ giới hạn. Số chọi với ghi chú cũ hoặc với đề bài này thì nói thẳng.
- Ngân sách ~45 phút. Hết giờ thì viết phần đã có, ghi chỗ chưa làm.

## File kết quả (tiếng Việt, người dùng là người chơi pro đọc được; tên hàm để ở phần cuối)
1. Tóm tắt 5–8 dòng. 2. Hiện não nghĩ thế nào, sai ở đâu (số + ca thật có giây trận). 3. Nên nghĩ thế nào: các luật mới, mỗi luật 1–2 câu + ví dụ ô cụ thể (H1–H13, C1–C15).
4. Cái gì BỎ được, cái gì phải GIỮ (luật an toàn). 5. Rủi ro + cách kiểm rẻ nhất. 6. Thứ tự làm. 7. Câu hỏi cho người dùng: tối đa 4, chỉ về lối chơi, chưa có trong CHOT, mỗi câu 2–4 đáp án + đáp án bạn khuyên. 8. Chỗ code phải đổi.

## VIỆC A · ĐI + NÉ + HẸN NỐI → `tai_lieu/thiet_ke/tu_duy_nua_o_di_ne.md`
- Nửa ô làm thế gốc: khi nào đứng khe hai CỘT, khe hai HÀNG, hay GÓC (lệch cả hai trục). Kiểm bằng thước: mỗi thế chịu được tia nào, thế nào bị tia nào bắt. Lời người dùng "địch phải chiếm 2 ô mới dame được" đúng cho thế nào, tia hướng nào? GÓC có phải thế tốt nhất không, có giữ được không (bản trước bảo dải lắc quá hẹp, ~5 px)?
- Né: coi tia theo GIỜ thân thật sự ở mỗi ô thay cho cửa sổ 0,6–1,0 s; làm sao không lặp lại lần dính 060749 g152 và hết đường 060434.
- Hẹn nối: 84 % hẹn bị bỏ trước quả 1 mà vẫn kéo thân về giữa ô. Hẹn nên ảnh hưởng tới cách đi lúc nào? Có nên lập ít hẹn hơn nhưng chắc hơn không? Vì sao hẹn bị bỏ nhiều?
- Tìm đường theo ô rồi mới lệch có còn đúng, hay đích / giờ tới nên tính thẳng bằng điểm nửa ô? Người dùng thích cách đơn giản.

## VIỆC B · ĐÁNH TỪ NỬA Ô (Đinh, Phi tiêu, Bóng điều khiển, nối bom) → `tai_lieu/thiet_ke/tu_duy_nua_o_danh.md`
- Từng món: từ thế nửa ô bấm được không, thân cần ở đâu, mình có dính không, sau đó đi đâu. Đinh đòi lệch ≤ 12 px, kíp ≤ 15 px: giới hạn thật của game hay do code đặt? Bóng: đặt → sang ô kề ở thế nửa ô → nổ ngay (đã chốt).
- Nối bom từ thế nửa ô: quả 1 và quả cuối đặt từ lệch 17 px được không, bom rơi ô nào, sát được bao nhiêu. Vì sao chỉ 2/49 quả cuối bấm trên đường.
- Đứng nửa ô sẵn thì mở ra cơ hội đánh nào đang bị bỏ lỡ? Đếm trên bản ghi: lúc nào có đòn trúng mà mình không dính nếu đang ở nửa ô, so với đang ở giữa ô.
- Địch cũng đứng nửa ô được (đánh người): chọn đòn thắp HAI ô kề thế nào.
