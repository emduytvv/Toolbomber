# Đề bài: LÕI ĐI NỬA Ô viết lại (23/12/2026 ~04:20)
Người dùng (~04:15): "sao % nửa ô vẫn quá thấp sau bao nhiêu lần, rõ ràng là nói rất cụ thể khi thảo luận rồi mà". Lời đã nói từ 22/12 06:10: **"giờ mình đi nửa ô chỉ khác điểm đứng của ô thôi mà vẫn ở ô đó, vẫn move kiểu bình thường"**. Đích tạm: 50 % ở trận thật (`cham/do_buoc2.py` dòng 0), đang 27 %.

## Vì sao mọi vòng trước không lên (Claude chính đo lại)
1. **Mặc định vẫn là GIỮA Ô.** `nao/giu_phim.py` `chon_huong`: lệch quá `lech_re` = 6 px là LÁI VỀ TÂM rồi mới rẽ. `_huong_diem` chỉ là lớp xin phép: hàng chục chỗ `return None` = thả về `chon_huong` = kéo về giữa. Các vòng chỉ nới từng điều kiện, không đổi mặc định.
2. **Không phải tại lắc nhanh.** 6 trận lô 25 (`do_dac/thu_nua_o/chinh/ve_giua.py`): quãng chạy thẳng ≥ 80 px chiếm 39 % thời gian mà chỉ 23 % ở trên khe, còn thấp hơn quãng ngắn (25–30 %). 74 % số quãng bắt đầu không ở khe, trong đó chỉ 10–15 % sau đó lên được.
3. **Bỏ khe vì tia là gần như vô ích.** Khe CỘT lệch 17 px: chỉ cột bên cháy = 195 px² (trôi 3 px 240, dính từ 316) nên ô mình sạch thì khe cột cũng sạch; cột mình cháy thì giữa ô dính chắc còn khe (19–20 px) không. Tức khe cột KHÔNG BAO GIỜ tệ hơn giữa ô trong cùng ô, trừ vật cản. Hãy tự chứng minh / bác lại điều này bằng `nao_pro/nua_o.py` (kể cả tia ngang, trôi khi đổi phím). Khe HÀNG 8,5 px thì khác: hàng dưới cháy + trôi 3 px = 336, dính.

## Việc: viết lõi mới, đơn giản, trong file mới `nao_pro/di_khe.py`
Thay `chon_huong` / `huong_dung` + `_huong_diem` cho pha đánh bằng MỘT hàm. Tìm đường theo ô, đích, việc, mọi cửa an toàn (duyet_di, duyet_dat, quét phím cuối, trượt) GIỮ NGUYÊN.
- Mỗi ô có ĐIỂM ĐỨNG thay cho tâm: chạy dọc / đứng chờ = khe cột; chạy ngang = khe hàng (hàng dưới sạch lúc thân ở đó; không thì giữ y đang có, không cố về tâm). Bom vẫn rơi đúng ô.
- Chọn phía: phía đang đứng → phía rẽ tới của đường → phía trống. Một bên có thùng / bom thì phía kia. Cả hai bên bị chặn mới về giữa, đúng đoạn đó.
- **Mặc định khi không chắc = GIỮ ĐỘ LỆCH ĐANG CÓ và chạy tiếp**, không phải về tâm. Về tâm chỉ khi: hai bên bị chặn; ô có món phải nhặt; việc đặc biệt (Đinh, ném, kíp, chạm, khoan) hoặc cửa bấm bom của ô nối đòi (`gói 2` đang cho bấm từ khe).
- Rẽ tại góc: đang ở khe cột thì chạy tới đúng độ lệch hàng rồi rẽ, và ngược lại: vào khe mới không tốn quãng thừa.
- Dư mỏng (< ~0,3 s): chạy thẳng, giữ nguyên độ lệch.
- Hẹn nối không đổi chỗ đứng; chỉ tính giờ tới theo đúng quãng đường khe.
- Các đường ngắn nhất bằng nhau: lấy đường có khe (3 hình đã duyệt, `duong_co_khe` có sẵn).
- Múa vẫn lắc nhanh. Pha farm như cũ.
Một công tắc `nua_o.di_khe`; tắt = y hệt bd03e2f (mã băm 2 trận). Ghi sự kiện mỗi ~10 s: giây trên khe / giữa ô vì gì (vài lý do thôi).

## Tham khảo + tránh vết xe cũ
`tai_lieu/thiet_ke/tu_duy_nua_o_TONG_HOP.md`, `tu_duy_nua_o_di_ne.md`, `tai_lieu/ban_giao/nua_o_goi1_ban_giao.md`, `tai_lieu/phan_tich/20261222_tu_duy_nua_o_soi1.md`, CHOT.md mục 4 (22/12 tối + 23/12). Bản thử `ca7` từng được 57 % nhưng bỏ biên px: KHÔNG bỏ biên ở chỗ nó thật sự có nghĩa. Ca dễ hỏng: 060749 g150–154 (trễ phím 1–3), 060434 g142,83, 152551 g139,73 / g151,24, 152905 g95,21.

## Luật
Làm trong git worktree của bạn, nhánh từ bot-auto mới nhất. Được sửa: `nao_pro/di_khe.py` (mới), `nao_pro/nao_pro.py` (chỉ chỗ gọi, càng ít càng tốt: agent gói 2 đang sửa cùng file), khối `nua_o` của `thong_so_pro.json`, THÊM ca vào `kiem_pro.py`. Danh sách CẤM + luật chung: `tai_lieu/thiet_ke/mau_de_bai.md`.
Đo bằng `do_dac/thu_nua_o/goi1/ks2.py` (code thật, `GOC_BA=`): sàng lô 24 + 21, hai mốc giờ; bản cuối 285 cảnh; ca bắt buộc ± 50 ms. Báo cho từng bản: nửa ô, dính, hết đường, vòng 2 quả, lỡ giờ, trúng, quãng ≥ 80 px trên khe bao nhiêu %, p99.
Không đạt: có ca từ sạch sang dính, hoặc nối tụt rõ ở CẢ hai mốc giờ. Trận giả phải lên ít nhất ~50 % mới đáng đánh thật; không tới thì nói RÕ cái gì còn kéo về giữa (bằng giây), đừng vặn thông số.
1 tiến trình Python nặng, qua `do_dac/nang.sh` (chờ lô thật thì đợi). Mỗi lệnh ngắn (< ~5 phút) để lô thật chen vào được. Được commit trong nhánh (không push, không gộp). Không mở game, không codex, không sinh agent con.
Bàn giao: `tai_lieu/ban_giao/di_khe_ban_giao.md`. Ngân sách ~2,5 giờ. Thư mục tạm: `/private/tmp/claude-501/s/072625228524/scratchpad/di_khe/`.
